#!/usr/bin/env python3
"""Search only the canonical OKF brain with QMD or an rg fallback."""

from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path


REPOSITORY_ROOT = Path(__file__).resolve().parents[1]


def canonical_brain(root: Path) -> Path:
    return (root / "brain").resolve()


def default_collection_name(root: Path) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", root.resolve().name.lower()).strip("-")
    return f"{slug or 'second-brain'}-brain"


def qmd_add_command(root: Path, name: str) -> list[str]:
    return [
        "qmd",
        "collection",
        "add",
        str(canonical_brain(root)),
        "--name",
        name,
    ]


def rg_search_command(root: Path, query: str) -> list[str]:
    return [
        "rg",
        "-n",
        "-i",
        "-F",
        "--glob",
        "*.md",
        "--",
        query,
        str(canonical_brain(root)),
    ]


def inspect_collection(name: str) -> tuple[int, str]:
    result = subprocess.run(
        ["qmd", "collection", "show", name],
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        check=False,
    )
    return result.returncode, result.stdout


def collection_path_from_output(output: str) -> Path | None:
    for line in output.splitlines():
        label, separator, value = line.strip().partition(":")
        if separator and label == "Path" and value.strip():
            return Path(value.strip()).resolve()
    return None


def collection_matches(root: Path, name: str) -> tuple[bool, str]:
    code, output = inspect_collection(name)
    if code != 0:
        return False, output
    return collection_path_from_output(output) == canonical_brain(root), output


def setup(root: Path, name: str) -> int:
    if shutil.which("qmd") is None:
        print("QMD is not installed. Canonical search can still fall back to rg.")
        return 2

    code, output = inspect_collection(name)
    if code == 0:
        matches = collection_path_from_output(output) == canonical_brain(root)
        if matches:
            print(f"QMD collection '{name}' already indexes {canonical_brain(root)}")
            return 0
        print(
            f"QMD collection '{name}' already exists but does not index "
            f"{canonical_brain(root)}.",
            file=sys.stderr,
        )
        print(output.strip(), file=sys.stderr)
        return 1

    return subprocess.run(qmd_add_command(root, name), check=False).returncode


def refresh(root: Path, name: str) -> int:
    if shutil.which("qmd") is None:
        print("QMD is not installed.", file=sys.stderr)
        return 2
    matches, output = collection_matches(root, name)
    if not matches:
        print(
            f"QMD collection '{name}' is missing or points somewhere else. "
            "Run the setup command first.",
            file=sys.stderr,
        )
        if output.strip():
            print(output.strip(), file=sys.stderr)
        return 1
    return subprocess.run(["qmd", "update"], check=False).returncode


def fallback_search(root: Path, query: str) -> int:
    if shutil.which("rg") is None:
        print("Neither a configured QMD collection nor rg is available.", file=sys.stderr)
        return 2
    result = subprocess.run(rg_search_command(root, query), check=False)
    if result.returncode == 1:
        print("No canonical brain matches found.")
        return 0
    return result.returncode


def search(root: Path, name: str, query: str) -> int:
    if shutil.which("qmd") is None:
        print("QMD unavailable; using canonical-only rg search.", file=sys.stderr)
        return fallback_search(root, query)

    matches, output = collection_matches(root, name)
    if not matches:
        if output and "not found" not in output.lower():
            print(
                f"Refusing to query collection '{name}' because it does not point to "
                f"{canonical_brain(root)}.",
                file=sys.stderr,
            )
            return 1
        print(
            f"QMD collection '{name}' is not configured; using canonical-only rg. "
            "Run `make search-setup` to configure it.",
            file=sys.stderr,
        )
        return fallback_search(root, query)

    return subprocess.run(
        ["qmd", "search", query, "-c", name],
        check=False,
    ).returncode


def status(root: Path, name: str) -> int:
    if shutil.which("qmd") is None:
        print("QMD is not installed.")
        return 2
    matches, output = collection_matches(root, name)
    print(output.strip())
    return 0 if matches else 1


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--collection",
        default=default_collection_name(REPOSITORY_ROOT),
        help="QMD collection name",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)
    subparsers.add_parser("setup", help="Index only brain/ in QMD")
    subparsers.add_parser("refresh", help="Refresh configured QMD collections")
    subparsers.add_parser("status", help="Show and verify the canonical collection")
    search_parser = subparsers.add_parser("search", help="Search canonical brain/")
    search_parser.add_argument("query")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    name = args.collection
    if args.command == "setup":
        return setup(REPOSITORY_ROOT, name)
    if args.command == "refresh":
        return refresh(REPOSITORY_ROOT, name)
    if args.command == "status":
        return status(REPOSITORY_ROOT, name)
    if args.command == "search":
        return search(REPOSITORY_ROOT, name, args.query)
    raise AssertionError(f"Unhandled command: {args.command}")


if __name__ == "__main__":
    sys.exit(main())
