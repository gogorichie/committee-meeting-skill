#!/usr/bin/env python3
"""Prove check_cross_org.py passes clean drafts and catches a leaked name."""
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import check_cross_org  # noqa: E402


class CrossOrg(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def test_every_scenario_lists_terms(self):
        terms = check_cross_org.unique_terms()
        self.assertEqual(len(terms), len(list(check_cross_org.EXPECTED.glob("*.md"))))
        self.assertTrue(all(terms.values()))

    def test_expected_files_do_not_overlap(self):
        # Each expected file names only its own organization, so it passes as a draft.
        for path in check_cross_org.EXPECTED.glob("*.md"):
            shutil.copy(path, self.tmp / path.name)
        drafts, found = check_cross_org.leaks(self.tmp)
        self.assertEqual(len(drafts), 5)
        self.assertEqual(found, [])

    def test_leak_is_reported(self):
        (self.tmp / "hoa-board.md").write_text("Pastor Helen Marsh gave the closing blessing.")
        _, found = check_cross_org.leaks(self.tmp)
        self.assertIn("hoa-board.md: contains 'Helen Marsh' from church-building-committee", found)


if __name__ == "__main__":
    unittest.main()
