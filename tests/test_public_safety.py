from __future__ import annotations

import subprocess
import unittest
from pathlib import Path, PurePosixPath

from tools.check_public_safety import (
    REPOSITORY_ROOT,
    find_secret_markers,
    forbidden_path_reason,
)


class PublicSafetyTests(unittest.TestCase):
    def test_sensitive_directories_are_forbidden_when_tracked(self) -> None:
        for path in (
            "private/client.md",
            "brain/confidential/client.md",
            "restricted/identity.md",
            "projects/acme/secrets/token.txt",
            "credentials/service-account.json",
            "local-only/notes.md",
        ):
            with self.subTest(path=path):
                self.assertIsNotNone(forbidden_path_reason(PurePosixPath(path)))

    def test_sensitive_file_types_are_forbidden_when_tracked(self) -> None:
        for path in (
            "credentials.json",
            "service-account-prod.json",
            "client-list.csv",
            "contract.pdf",
            "meeting.m4a",
            "survey.dwg",
            "memory.sqlite",
            "passwords.kdbx",
        ):
            with self.subTest(path=path):
                self.assertIsNotNone(forbidden_path_reason(PurePosixPath(path)))

    def test_example_secret_templates_are_allowed(self) -> None:
        self.assertIsNone(
            forbidden_path_reason(PurePosixPath("config/secrets.example.yaml"))
        )
        self.assertIsNone(
            forbidden_path_reason(PurePosixPath("config/credentials.example.json"))
        )

    def test_common_secret_markers_are_detected(self) -> None:
        fake_marker = "-----BEGIN " + "PRIVATE KEY-----"
        self.assertIn("private key", find_secret_markers(fake_marker))

    def test_safe_text_has_no_secret_markers(self) -> None:
        self.assertEqual([], find_secret_markers("Use reviewed OKF concepts only."))

    def test_gitignore_covers_sensitive_examples(self) -> None:
        paths = (
            "private/client.md",
            "sensitive/notes.md",
            "confidential/project.md",
            "restricted/identity.md",
            "secrets/token.txt",
            "credentials.json",
            "service-account-prod.json",
            "client-list.csv",
            "contract.pdf",
            "meeting.m4a",
            "survey.dwg",
            "memory.sqlite",
        )
        for path in paths:
            with self.subTest(path=path):
                result = subprocess.run(
                    ["git", "check-ignore", "--quiet", "--", path],
                    cwd=REPOSITORY_ROOT,
                    check=False,
                )
                self.assertEqual(0, result.returncode, f"not ignored: {path}")


if __name__ == "__main__":
    unittest.main()
