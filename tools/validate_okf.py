#!/usr/bin/env python3
"""Validate an Open Knowledge Format v0.2 bundle.

The validator fails on the hard conformance requirements and reports the
specification's recommended conventions as warnings.
"""

from __future__ import annotations

import argparse
import dataclasses
import datetime as dt
import re
import sys
from pathlib import Path
from typing import Any
from urllib.parse import unquote

import yaml


FRONTMATTER_DELIMITER = "---"
ALLOWED_STATUSES = {"draft", "stable", "deprecated"}
ACTOR_PATTERN = re.compile(
    r"^(?:human:[a-zA-Z0-9._-]+|process:[a-zA-Z0-9._-]+|[^/\s]+/[^/\s]+)$"
)
MARKDOWN_LINK_PATTERN = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")


@dataclasses.dataclass(frozen=True)
class Finding:
    severity: str
    path: Path
    message: str


@dataclasses.dataclass
class Report:
    bundle: Path
    findings: list[Finding] = dataclasses.field(default_factory=list)
    concept_count: int = 0
    index_count: int = 0
    log_count: int = 0

    @property
    def errors(self) -> list[Finding]:
        return [item for item in self.findings if item.severity == "ERROR"]

    @property
    def warnings(self) -> list[Finding]:
        return [item for item in self.findings if item.severity == "WARN"]

    def add(self, severity: str, path: Path, message: str) -> None:
        self.findings.append(Finding(severity, path, message))


def split_frontmatter(text: str) -> tuple[str | None, str]:
    """Return raw YAML frontmatter and body.

    ``None`` means the document did not begin with a frontmatter block.
    """

    lines = text.splitlines(keepends=True)
    if not lines or lines[0].strip() != FRONTMATTER_DELIMITER:
        return None, text

    for index, line in enumerate(lines[1:], start=1):
        if line.strip() == FRONTMATTER_DELIMITER:
            return "".join(lines[1:index]), "".join(lines[index + 1 :])

    raise ValueError("frontmatter opens with '---' but has no closing delimiter")


def parse_mapping(raw: str) -> dict[str, Any]:
    data = yaml.safe_load(raw)
    if data is None:
        return {}
    if not isinstance(data, dict):
        raise TypeError("frontmatter must parse to a YAML mapping")
    return data


def is_iso_date(value: Any) -> bool:
    if isinstance(value, dt.datetime):
        return False
    if isinstance(value, dt.date):
        return True
    if not isinstance(value, str):
        return False
    try:
        dt.date.fromisoformat(value)
    except ValueError:
        return False
    return bool(re.fullmatch(r"\d{4}-\d{2}-\d{2}", value))


def is_iso_datetime(value: Any) -> bool:
    if isinstance(value, dt.datetime):
        return True
    if not isinstance(value, str):
        return False
    try:
        dt.datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return False
    return "T" in value


def validate_actor(
    report: Report, path: Path, actor: Any, field_name: str
) -> None:
    if not isinstance(actor, str) or not ACTOR_PATTERN.fullmatch(actor):
        report.add(
            "WARN",
            path,
            f"{field_name} should use human:<id>, process:<id>, or <producer>/<version>",
        )


def validate_optional_fields(
    report: Report, path: Path, metadata: dict[str, Any]
) -> None:
    status = metadata.get("status")
    if status is not None and status not in ALLOWED_STATUSES:
        report.add(
            "WARN",
            path,
            "status should be one of draft, stable, or deprecated",
        )

    stale_after = metadata.get("stale_after")
    if stale_after is not None and not is_iso_date(stale_after):
        report.add("WARN", path, "stale_after should be an ISO YYYY-MM-DD date")

    generated = metadata.get("generated")
    if generated is not None:
        if not isinstance(generated, dict):
            report.add("WARN", path, "generated should be a mapping")
        else:
            validate_actor(report, path, generated.get("by"), "generated.by")
            if "at" in generated and not is_iso_datetime(generated["at"]):
                report.add(
                    "WARN", path, "generated.at should be an ISO 8601 datetime"
                )

    verified = metadata.get("verified")
    if verified is not None:
        events = verified if isinstance(verified, list) else [verified]
        if not events:
            report.add("WARN", path, "verified should not be an empty list")
        for index, event in enumerate(events):
            if not isinstance(event, dict):
                report.add(
                    "WARN", path, f"verified[{index}] should be a mapping"
                )
                continue
            validate_actor(report, path, event.get("by"), f"verified[{index}].by")
            if "at" in event and not is_iso_datetime(event["at"]):
                report.add(
                    "WARN",
                    path,
                    f"verified[{index}].at should be an ISO 8601 datetime",
                )

    sources = metadata.get("sources")
    if sources is not None:
        if not isinstance(sources, list):
            report.add("WARN", path, "sources should be a list")
        else:
            for index, source in enumerate(sources):
                if not isinstance(source, dict) or not source.get("resource"):
                    report.add(
                        "WARN",
                        path,
                        f"sources[{index}] should be a mapping with resource",
                    )

    for recommended in ("title", "description"):
        if not metadata.get(recommended):
            report.add("WARN", path, f"recommended field {recommended} is missing")


def validate_index(report: Report, relative_path: Path, text: str) -> None:
    report.index_count += 1
    try:
        raw, body = split_frontmatter(text)
    except ValueError as exc:
        report.add("ERROR", relative_path, str(exc))
        return

    if relative_path == Path("index.md"):
        if raw is None:
            report.add(
                "WARN",
                relative_path,
                'root index.md should declare okf_version: "0.2"',
            )
        else:
            try:
                metadata = parse_mapping(raw)
            except (yaml.YAMLError, TypeError) as exc:
                report.add("ERROR", relative_path, f"invalid YAML: {exc}")
                return
            if metadata.get("okf_version") != "0.2":
                report.add(
                    "ERROR",
                    relative_path,
                    'root index.md must declare okf_version: "0.2" for this profile',
                )
            unexpected = set(metadata) - {"okf_version"}
            if unexpected:
                report.add(
                    "ERROR",
                    relative_path,
                    "root index.md frontmatter may contain only okf_version",
                )
    elif raw is not None:
        report.add("ERROR", relative_path, "nested index.md must not use frontmatter")

    if not re.search(r"^#\s+\S", body, re.MULTILINE):
        report.add("ERROR", relative_path, "index.md must contain a section heading")


def validate_log(report: Report, relative_path: Path, text: str) -> None:
    report.log_count += 1
    try:
        raw, body = split_frontmatter(text)
    except ValueError as exc:
        report.add("ERROR", relative_path, str(exc))
        return

    if raw is not None:
        report.add("ERROR", relative_path, "log.md must not use frontmatter")

    if not re.search(r"^#\s+\S", body, re.MULTILINE):
        report.add("ERROR", relative_path, "log.md must contain a title heading")

    for heading in re.findall(r"^##\s+(.+?)\s*$", body, re.MULTILINE):
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", heading):
            report.add(
                "ERROR",
                relative_path,
                f"log date heading is not ISO YYYY-MM-DD: {heading}",
            )
            continue
        try:
            dt.date.fromisoformat(heading)
        except ValueError:
            report.add(
                "ERROR", relative_path, f"log date heading is invalid: {heading}"
            )


def validate_concept(
    report: Report, relative_path: Path, text: str
) -> None:
    report.concept_count += 1
    try:
        raw, body = split_frontmatter(text)
    except ValueError as exc:
        report.add("ERROR", relative_path, str(exc))
        return

    if raw is None:
        report.add(
            "ERROR", relative_path, "concept must begin with YAML frontmatter"
        )
        return

    try:
        metadata = parse_mapping(raw)
    except (yaml.YAMLError, TypeError) as exc:
        report.add("ERROR", relative_path, f"invalid YAML: {exc}")
        return

    concept_type = metadata.get("type")
    if not isinstance(concept_type, str) or not concept_type.strip():
        report.add("ERROR", relative_path, "concept requires a non-empty type")

    if not body.strip():
        report.add("WARN", relative_path, "concept body is empty")

    validate_optional_fields(report, relative_path, metadata)


def validate_links(report: Report, bundle: Path, path: Path, text: str) -> None:
    relative_path = path.relative_to(bundle)
    for raw_target in MARKDOWN_LINK_PATTERN.findall(text):
        target = raw_target.strip().split(maxsplit=1)[0].strip("<>")
        target = unquote(target.split("#", 1)[0].split("?", 1)[0])
        if not target or re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", target):
            continue

        if target.startswith("/"):
            resolved = bundle / target.lstrip("/")
        else:
            resolved = path.parent / target

        if not resolved.exists():
            report.add(
                "WARN",
                relative_path,
                f"broken link tolerated by OKF: {raw_target}",
            )


def validate_bundle(bundle_path: Path | str) -> Report:
    bundle = Path(bundle_path).resolve()
    report = Report(bundle=bundle)

    if not bundle.is_dir():
        report.add("ERROR", Path("."), f"bundle directory does not exist: {bundle}")
        return report

    markdown_files = sorted(bundle.rglob("*.md"))
    if not markdown_files:
        report.add("WARN", Path("."), "bundle contains no Markdown files")
        return report

    for path in markdown_files:
        relative_path = path.relative_to(bundle)
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            report.add("ERROR", relative_path, "file is not valid UTF-8")
            continue

        if path.name == "index.md":
            validate_index(report, relative_path, text)
        elif path.name == "log.md":
            validate_log(report, relative_path, text)
        else:
            validate_concept(report, relative_path, text)

        validate_links(report, bundle, path, text)

    if not (bundle / "index.md").exists():
        report.add("WARN", Path("."), "bundle has no root index.md")

    return report


def print_report(report: Report) -> None:
    for finding in report.findings:
        print(f"{finding.severity} {finding.path}: {finding.message}")

    print(
        f"{report.bundle}: {report.concept_count} concepts, "
        f"{report.index_count} indexes, {report.log_count} logs, "
        f"{len(report.errors)} errors, {len(report.warnings)} warnings"
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bundle", type=Path, help="Path to an OKF bundle")
    args = parser.parse_args()

    report = validate_bundle(args.bundle)
    print_report(report)
    return 1 if report.errors else 0


if __name__ == "__main__":
    sys.exit(main())
