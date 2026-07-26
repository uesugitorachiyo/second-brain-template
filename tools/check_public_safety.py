#!/usr/bin/env python3
"""Fail when tracked files look like sensitive artifacts or contain key markers."""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path, PurePosixPath


REPOSITORY_ROOT = Path(__file__).resolve().parents[1]

FORBIDDEN_DIRECTORY_NAMES = {
    "private",
    "sensitive",
    "confidential",
    "restricted",
    "secrets",
    "credentials",
    "local-only",
}

FORBIDDEN_SUFFIXES = {
    ".secret",
    ".secrets",
    ".pem",
    ".key",
    ".p12",
    ".pfx",
    ".kdbx",
    ".age",
    ".gpg",
    ".csv",
    ".tsv",
    ".xls",
    ".xlsx",
    ".doc",
    ".docx",
    ".pdf",
    ".eml",
    ".msg",
    ".vcf",
    ".zip",
    ".7z",
    ".tar",
    ".gz",
    ".mp3",
    ".m4a",
    ".wav",
    ".mp4",
    ".mov",
    ".db",
    ".sqlite",
    ".sqlite3",
    ".dwg",
    ".dxf",
    ".rvt",
    ".shp",
    ".shx",
    ".dbf",
}

SECRET_MARKERS = {
    "GitHub token": re.compile(r"\b(?:github_pat_|gh[pousr]_)[A-Za-z0-9_]{20,}\b"),
    "OpenAI-style key": re.compile(r"\bsk-[A-Za-z0-9_-]{20,}\b"),
    "AWS access key": re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    "private key": re.compile(
        r"-----BEGIN (?:RSA |OPENSSH |EC |DSA )?PRIVATE KEY-----"
    ),
}


def is_example_name(name: str) -> bool:
    lower = name.lower()
    return ".example." in lower or lower.endswith(".example")


def forbidden_path_reason(path: PurePosixPath) -> str | None:
    lower_parts = [part.lower() for part in path.parts]
    for part in lower_parts[:-1]:
        if part in FORBIDDEN_DIRECTORY_NAMES:
            return f"tracked file is inside sensitive directory '{part}/'"

    name = path.name.lower()
    if is_example_name(name):
        return None
    if name == "credentials.json" or (
        name.startswith("credentials.") and name.endswith(".json")
    ):
        return "tracked credentials JSON"
    if name.startswith("service-account") and name.endswith(".json"):
        return "tracked service-account JSON"
    if name.startswith("secrets."):
        return "tracked secrets file"

    suffixes = [suffix.lower() for suffix in path.suffixes]
    if any(suffix in FORBIDDEN_SUFFIXES for suffix in suffixes):
        return f"tracked sensitive or raw artifact type '{''.join(path.suffixes)}'"
    return None


def find_secret_markers(text: str) -> list[str]:
    return [label for label, pattern in SECRET_MARKERS.items() if pattern.search(text)]


def tracked_paths(root: Path) -> list[PurePosixPath]:
    result = subprocess.run(
        ["git", "ls-files", "-z"],
        cwd=root,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if result.returncode != 0:
        raise RuntimeError(result.stderr.decode("utf-8", errors="replace").strip())
    return [
        PurePosixPath(item.decode("utf-8", errors="surrogateescape"))
        for item in result.stdout.split(b"\0")
        if item
    ]


def check_repository(root: Path) -> list[str]:
    issues: list[str] = []
    for relative_path in tracked_paths(root):
        reason = forbidden_path_reason(relative_path)
        if reason:
            issues.append(f"{relative_path}: {reason}")
            continue

        path = root / relative_path
        try:
            text = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        for marker in find_secret_markers(text):
            issues.append(f"{relative_path}: possible {marker}")
    return issues


def main() -> int:
    try:
        issues = check_repository(REPOSITORY_ROOT)
    except RuntimeError as exc:
        print(f"Safety check could not inspect tracked files: {exc}", file=sys.stderr)
        return 2

    if issues:
        print("FAIL: tracked-file safety check")
        for issue in issues:
            print(f"- {issue}")
        return 1

    print("PASS: no tracked sensitive paths or common secret markers found")
    return 0


if __name__ == "__main__":
    sys.exit(main())
