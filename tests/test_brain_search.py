from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from tools.brain_search import (
    canonical_brain,
    collection_path_from_output,
    default_collection_name,
    qmd_add_command,
    rg_search_command,
)


class BrainSearchTests(unittest.TestCase):
    def test_collection_name_is_repository_specific(self) -> None:
        with tempfile.TemporaryDirectory(prefix="Civil CEO Brain ") as directory:
            root = Path(directory)
            name = default_collection_name(root)

        self.assertTrue(name.endswith("-brain"))
        self.assertNotIn(" ", name)

    def test_qmd_setup_indexes_only_canonical_brain(self) -> None:
        root = Path("/tmp/example-company")
        command = qmd_add_command(root, "example-company-brain")

        self.assertEqual("qmd", command[0])
        self.assertIn(str(canonical_brain(root)), command)
        self.assertNotIn(str((root / "working").resolve()), command)
        self.assertNotIn(str((root / "inbox").resolve()), command)

    def test_collection_path_parser_does_not_depend_on_spacing(self) -> None:
        output = "Collection: example\n Path:   /tmp/example-company/brain\n"

        self.assertEqual(
            Path("/tmp/example-company/brain"),
            collection_path_from_output(output),
        )

    def test_rg_fallback_searches_only_canonical_brain(self) -> None:
        root = Path("/tmp/example-company")
        command = rg_search_command(root, "survey risk")

        self.assertEqual("rg", command[0])
        self.assertEqual(str(canonical_brain(root)), command[-1])
        self.assertNotIn(str((root / "working").resolve()), command)
        self.assertNotIn(str((root / "inbox").resolve()), command)


if __name__ == "__main__":
    unittest.main()
