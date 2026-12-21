"""Offline release checks. All tags and test files live in temporary repositories."""

import json
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
from zipfile import ZipFile

import yaml

from scripts import release as tool


class ReleaseTest(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        repo = Path.cwd()
        self.addCleanup(os.chdir, repo)
        os.chdir(tmp.name)
        tool.git("init", "-q", "-b", "main")
        tool.git("config", "user.name", "Test")
        tool.git("config", "user.email", "test@example.invalid")
        # Read only public paths from Git. Never copy a contributor's local folder.
        for path in [Path("LICENSE"), *(tool.ROOT / f for f in tool.FILES)]:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(subprocess.check_output(["git", "-C", repo, "show", f"HEAD:{path}"]))
        self.commit("feat: first feature")
        self.sha = tool.git("rev-parse", "HEAD")
        tool.git("tag", "v1.0.0")
        tool.git("update-ref", "refs/remotes/origin/main", self.sha)
        self.gh = self.enterContext(patch.object(tool, "gh"))

    def commit(self, message):
        tool.git("add", "-A")
        tool.git("commit", "-qm", message, "--allow-empty")

    def run_cli(self, *args):
        with patch("sys.argv", ["release.py", *args]), patch("builtins.print"):
            tool.main()

    def test_first_release_dry_run_and_clean_install(self):
        roster = tool.ROOT / "references/local/roster.md"
        roster.write_text("Fictional member")
        (tool.ROOT / "SKILL.md").write_text("Uncommitted change")
        self.run_cli("v1.0.0-rc.1")
        archive = Path("output") / f"{tool.NAME}-v1.0.0-rc.1.zip"
        original = archive.read_bytes()
        with ZipFile(archive) as z:
            self.assertEqual(set(z.namelist()), {f"{tool.NAME}/{f}" for f in tool.FILES})
            self.assertFalse(any("roster" in f for f in z.namelist()))
            z.extractall("installed")
        tool.validate(Path("installed") / tool.NAME, Path("LICENSE").read_bytes())
        notes = archive.with_suffix(".md").read_text()
        self.assertIn("First release.", notes)
        self.assertIn("first feature", notes)
        self.run_cli("v1.0.0-rc.1")
        self.assertEqual(archive.read_bytes(), original)
        self.gh.assert_not_called()

    def test_only_example_profile_ships(self):
        local = tool.ROOT / "references/local/grounds.yaml"
        local.write_text("organization: Private example")
        self.run_cli("v1.0.0")
        with ZipFile(Path("output") / f"{tool.NAME}-v1.0.0.zip") as archive:
            self.assertNotIn(f"{tool.NAME}/references/local/grounds.yaml", archive.namelist())
            for guide in ("profiles", "continuity", "follow-ups"):
                self.assertIn(f"{tool.NAME}/references/{guide}.md", archive.namelist())
            profile = yaml.safe_load(archive.read(f"{tool.NAME}/assets/profile.example.yaml"))
        self.assertEqual(
            set(profile),
            {"organization", "committee", "minutes", "agenda_order", "document", "providers"},
        )
        self.assertEqual(set(profile["providers"]), {"email", "tasks"})
        self.assertEqual(profile["agenda_order"][1:4], ["Decisions", "Work updates", "New proposals"])
        stem = profile["document"]["filename"].format(
            date="2026-05-04", committee=profile["committee"].replace(" ", "-"), kind="minutes"
        )
        self.assertEqual(stem, "2026-05-04-Grounds-Committee-minutes")

    def test_notes_since_last_published_release(self):
        self.commit("fix(votes): check totals")
        self.commit("feat: record quorum")
        self.commit("feat!: change output")
        self.commit("refactor: new key\n\nBREAKING CHANGE: rename a setting")
        tool.git("tag", "v1.1.0-rc.1")
        tool.git("update-ref", "refs/remotes/origin/main", "HEAD")
        self.gh.side_effect = [json.dumps([
            {"draft": False, "tag_name": "v1.0.0", "published_at": "2026-01-01"},
            {"draft": True, "tag_name": "v1.0.1"},
        ]), "draft"]
        self.run_cli("v1.1.0-rc.1", "--draft")
        args = self.gh.call_args.args
        self.assertEqual(args[:3], ("release", "create", "v1.1.0-rc.1"))
        for flag in ("--draft", "--prerelease", "--verify-tag"):
            self.assertIn(flag, args)
        notes = Path(args[args.index("--notes-file") + 1]).read_text()
        self.assertNotIn("first feature", notes)
        self.assertIn("## Fixes\n\n- fix(votes)", notes)
        self.assertIn("## New features\n\n- feat: record quorum", notes)
        self.assertIn("## Breaking changes\n\n- refactor: new key", notes)
        self.assertIn("feat!: change output", notes)
        self.assertIn("/compare/v1.0.0...", notes)

    def test_no_duplicate_release_or_overwrite(self):
        existing = dict(tag_name="v1.0.0", target_commitish=self.sha, draft=True,
                        assets=[{"name": f"{tool.NAME}-v1.0.0.zip", "state": "uploaded"}])
        for is_draft in (False, True):
            self.gh.reset_mock()
            self.gh.return_value = json.dumps([dict(existing, draft=is_draft)])
            self.run_cli("v1.0.0", "--draft")
            self.assertEqual(self.gh.call_count, 1)
            self.assertEqual(self.gh.call_args.args[0], "api")
        self.gh.return_value = json.dumps([dict(existing, assets=[])])
        self.run_cli("v1.0.0", "--draft")
        self.assertEqual(self.gh.call_args.args[:3], ("release", "upload", "v1.0.0"))
        self.gh.reset_mock()
        self.gh.return_value = json.dumps([existing])
        self.run_cli("v1.0.0", "--publish")
        self.assertEqual(self.gh.call_args.args[:2], ("release", "edit"))
        self.assertIn("--draft=false", self.gh.call_args.args)

    def test_publish_creates_a_public_release(self):
        self.gh.side_effect = [json.dumps([]), "published"]
        self.run_cli("v1.0.0", "--publish")
        args = self.gh.call_args.args
        self.assertEqual(args[:3], ("release", "create", "v1.0.0"))
        self.assertNotIn("--draft", args)

    def test_unreviewed_files_fail_closed(self):
        (tool.ROOT / "references/local/roster.md").write_text("Fictional")
        tool.git("add", "-f", str(tool.ROOT / "references/local/roster.md"))
        self.commit("test: simulate an accidental addition")
        with self.assertRaisesRegex(ValueError, "reviewed list"):
            self.run_cli("v1.0.0")
        self.assertFalse(list(Path("output").glob("*.zip")))

    def test_invalid_packages(self):
        for file, value, error in [
            ("LICENSE", "Different terms", "license"),
            ("SKILL.md", "---\nname: other\n---\nTest", "skill name"),
            ("agents/openai.yaml", "interface: {}", "metadata"),
            ("PRIVACY.md", "[missing](unknown.md)", "package link"),
        ]:
            with self.subTest(file=file):
                tool.git("reset", "--hard", self.sha)
                (tool.ROOT / file).write_text(value)
                self.commit("test: invalid package")
                with self.assertRaisesRegex(ValueError, error):
                    self.run_cli("v1.0.0")
                self.assertFalse(list(Path("output").glob("*.zip")))

    def test_next_scheduled_tag(self):
        self.assertIsNone(tool.next_tag(self.sha))
        self.commit("fix: later change")
        head = tool.git("rev-parse", "HEAD")
        self.assertEqual(tool.next_tag(head), "v1.0.1")
        for tag in ("v1.0.9", "v1.0.10", "v1.1.0-rc.1"):
            tool.git("tag", tag, self.sha)
        self.assertEqual(tool.next_tag(head), "v1.0.11")
        tool.git("tag", "-d", "v1.0.0", "v1.0.9", "v1.0.10")
        self.assertEqual(tool.next_tag(head), "v1.0.0")

    def test_only_supported_versions(self):
        for tag in ("v1", "v1.0", "v01.0.0", "v1.0.0-rc.0", "v1.2.3junk", "v1.2.3/foo"):
            self.assertIsNone(tool.VERSION.fullmatch(tag))
        self.assertTrue(tool.VERSION.fullmatch("v10.12.13-rc.2"))


if __name__ == "__main__":
    unittest.main()
