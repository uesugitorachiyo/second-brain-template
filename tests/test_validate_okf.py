from __future__ import annotations

import re
import tempfile
import unittest
from pathlib import Path

from tools.validate_okf import parse_mapping, split_frontmatter, validate_bundle


REPOSITORY_ROOT = Path(__file__).resolve().parents[1]


class ValidateOkfTests(unittest.TestCase):
    def test_empty_template_bundle_is_conformant(self) -> None:
        report = validate_bundle(REPOSITORY_ROOT / "brain")
        self.assertEqual([], report.errors)

    def test_fictional_example_is_conformant(self) -> None:
        report = validate_bundle(
            REPOSITORY_ROOT
            / "examples"
            / "fictional-civil-engineering-company"
            / "brain"
        )
        self.assertEqual([], report.errors)
        self.assertGreaterEqual(report.concept_count, 10)

    def test_concept_without_frontmatter_fails(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            bundle = Path(directory)
            (bundle / "concept.md").write_text("# Missing\n", encoding="utf-8")

            report = validate_bundle(bundle)

        self.assertTrue(
            any("must begin with YAML frontmatter" in item.message for item in report.errors)
        )

    def test_missing_type_fails(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            bundle = Path(directory)
            (bundle / "concept.md").write_text(
                "---\ntitle: Missing type\n---\n\n# Body\n", encoding="utf-8"
            )

            report = validate_bundle(bundle)

        self.assertTrue(
            any("requires a non-empty type" in item.message for item in report.errors)
        )

    def test_broken_link_is_only_a_warning(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            bundle = Path(directory)
            (bundle / "concept.md").write_text(
                "---\n"
                "type: Fact\n"
                "title: Example\n"
                "description: Example concept.\n"
                "---\n\n"
                "See [future concept](/future.md).\n",
                encoding="utf-8",
            )

            report = validate_bundle(bundle)

        self.assertEqual([], report.errors)
        self.assertTrue(
            any("broken link tolerated by OKF" in item.message for item in report.warnings)
        )

    def test_nested_index_frontmatter_fails(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            bundle = Path(directory)
            nested = bundle / "nested"
            nested.mkdir()
            (nested / "index.md").write_text(
                "---\nokf_version: \"0.2\"\n---\n\n# Nested\n",
                encoding="utf-8",
            )

            report = validate_bundle(bundle)

        self.assertTrue(
            any("must not use frontmatter" in item.message for item in report.errors)
        )

    def test_every_concept_template_has_valid_frontmatter_and_type(self) -> None:
        templates = sorted((REPOSITORY_ROOT / "templates").glob("*.md"))
        self.assertGreaterEqual(len(templates), 10)

        for template in templates:
            with self.subTest(template=template.name):
                raw, _ = split_frontmatter(template.read_text(encoding="utf-8"))
                self.assertIsNotNone(raw)
                metadata = parse_mapping(raw or "")
                self.assertIsInstance(metadata.get("type"), str)
                self.assertTrue(metadata["type"].strip())

    def test_prompt_workflow_references_exist(self) -> None:
        for prompt in sorted((REPOSITORY_ROOT / "prompts").glob("*.md")):
            text = prompt.read_text(encoding="utf-8")
            references = re.findall(r"workflows/[a-z0-9-]+\.md", text)
            with self.subTest(prompt=prompt.name):
                self.assertTrue(references, "prompt should name a workflow")
                for reference in references:
                    self.assertTrue(
                        (REPOSITORY_ROOT / reference).is_file(),
                        f"missing workflow: {reference}",
                    )


if __name__ == "__main__":
    unittest.main()
