#!/usr/bin/env python3
"""Prove validate_repo.py catches each kind of mistake and names the file."""
import contextlib
import io
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import validate_repo  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SKILL = "skills/committee-meeting-skill"


class BrokenRepo(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        shutil.copytree(ROOT, self.tmp, dirs_exist_ok=True, ignore=shutil.ignore_patterns(".git", "node_modules"))

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def run_check(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = validate_repo.main(self.tmp)
        return code, out.getvalue()

    def edit(self, rel, old, new):
        p = self.tmp / rel
        text = p.read_text(encoding="utf-8")
        self.assertIn(old, text)
        p.write_text(text.replace(old, new, 1), encoding="utf-8")

    def test_clean_copy_passes(self):
        self.assertEqual(self.run_check()[0], 0)

    def test_invalid_name(self):
        self.edit(f"{SKILL}/SKILL.md", "name: committee-meeting-skill", "name: Committee Minutes")
        code, out = self.run_check()
        self.assertEqual(code, 1)
        self.assertIn(f"{SKILL}/SKILL.md: name 'Committee Minutes' must be", out)
        self.assertIn("does not match folder", out)

    def test_malformed_yaml(self):
        self.edit(f"{SKILL}/agents/openai.yaml", 'display_name: "Committee Meeting Minutes"', 'display_name: "unclosed')
        code, out = self.run_check()
        self.assertEqual(code, 1)
        self.assertIn(f"{SKILL}/agents/openai.yaml: not valid YAML", out)

    def test_wrong_default_prompt(self):
        self.edit(f"{SKILL}/agents/openai.yaml", "$committee-meeting-skill", "$other-skill")
        code, out = self.run_check()
        self.assertEqual(code, 1)
        self.assertIn("default_prompt must mention $committee-meeting-skill", out)

    def test_broken_link_relative_to_skill(self):
        self.edit(f"{SKILL}/SKILL.md", "(references/format.md)", "(references/layout.md)")
        code, out = self.run_check()
        self.assertEqual(code, 1)
        self.assertIn(f"{SKILL}/SKILL.md:", out)
        self.assertIn("broken link 'references/layout.md'", out)

    def test_broken_anchor(self):
        self.edit(f"{SKILL}/SKILL.md", "format.md#document-and-layout-checks", "format.md#layout")
        code, out = self.run_check()
        self.assertEqual(code, 1)
        self.assertIn("no heading '#layout'", out)


if __name__ == "__main__":
    unittest.main()
