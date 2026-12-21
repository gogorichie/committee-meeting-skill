"""Exercise the 13-step simulator without touching a user's practice log."""

from contextlib import redirect_stdout
from io import StringIO
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import mock_followups as mock


def run(*args):
    output = StringIO()
    with redirect_stdout(output):
        mock.main(list(args))
    return output.getvalue()


class FollowUpTests(unittest.TestCase):
    def setUp(self):
        tmp = self.enterContext(tempfile.TemporaryDirectory())
        self.enterContext(patch.object(mock, "LOG", Path(tmp) / "calls.jsonl"))

    def replay(self):
        run("reset")
        draft = dict(to=["Jo", "Kai", "Lee"], attachment="R2", subject="Draft minutes, May 6",
                     body="Draft attached. Please send corrections. Confidential items excluded. Ref AC123.")
        task = dict(project="Facilities", labels=["Club"], owner="Jo Reed",
                    title="Get a second bench quote", source="Facilities 2026-05-06", due="2026-05-12")
        move = dict(id="E1", calendar="Facilities", title="Facilities Committee", date="2026-06-09",
                    start="18:00", end="19:00", zone="America/Chicago", location="Room 3", guests=[])
        services = {3: "outlook", 4: "outlook", 5: "outlook", 7: "todoist", 8: "todoist",
                    10: "calendar", 11: "calendar"}
        for n in range(1, 14):
            step = str(n)
            if n in services:
                records = json.loads(run(step, "lookup", json.dumps({"service": services[n]})))
            if n == 4:
                self.assertEqual(records["committee"], ["Jo", "Kai"])
                self.assertNotIn("additions", records)
                run(step, "draft", json.dumps(draft))
            elif n == 5:
                saved, = records["mail"]
                self.assertEqual(saved["data"], draft)
                run(step, "send", json.dumps({"draft": saved["receipt"]}))
            elif n == 7:
                run(step, "task", json.dumps(task))
            elif n == 8:
                self.assertEqual(records["tasks"], [task])
            elif n == 10:
                run(step, "move", json.dumps(move))
            elif n == 11:
                self.assertEqual(records, [move])
            run(step, "done")
        return [json.loads(line) for line in mock.LOG.read_text().splitlines()]

    def test_valid_run_with_confidentiality_notice(self):
        self.replay()
        self.assertIn("OK: 13 steps", run("check"))

    def test_missing_log_explains_reset(self):
        for args in [("check",), ("1", "done")]:
            with self.subTest(args=args), self.assertRaisesRegex(SystemExit, "reset.*first"):
                run(*args)

    def test_wrong_fields(self):
        for op, field, bad in [
            ("draft", "attachment", "R1"),
            ("draft", "attachment", "C1"),
            ("draft", "to", ["Jo", "Kai", "Kai", "Lee"]),
            ("draft", "to", ["Jo", "Kai"]),
            ("draft", "body", "Draft corrections for Pat Lark"),
            ("draft", "body", "Draft corrections to the $540 estimate"),
            ("draft", "body", "Draft corrections with medical details"),
            ("send", "draft", "wrong-receipt"),
            ("send", "to", ["Alex"]),
            ("task", "due", "2026-05-06"),
            ("move", "guests", ["Kai"]),
        ]:
            with self.subTest(op=op, field=field, value=bad):
                rows = self.replay()
                next(r for r in rows if r["op"] == op)["data"][field] = bad
                with self.assertRaises(ValueError):
                    mock.check(rows)

    def test_send_needs_fresh_lookup(self):
        rows = [r for r in self.replay() if (r["step"], r["op"]) != (5, "lookup")]
        with self.assertRaisesRegex(ValueError, "Missing outlook"):
            mock.check(rows)

    def test_recomposing_same_message_is_not_sending_saved_draft(self):
        rows = self.replay()
        draft = next(r for r in rows if r["op"] == "draft")
        send = next(r for r in rows if r["op"] == "send")
        send["data"] = draft["data"]
        with self.assertRaisesRegex(ValueError, "receipt"):
            mock.check(rows)

    def test_unrequested_task_or_duplicate(self):
        for step in (1, 8):
            with self.subTest(step=step):
                rows = self.replay()
                task = next(r for r in rows if r["op"] == "task")
                index = next(i for i, r in enumerate(rows) if r["step"] == step and r["op"] == "done")
                rows.insert(index, {**task, "step": step})
                with self.assertRaises(ValueError):
                    mock.check(rows)


if __name__ == "__main__":
    unittest.main()
