"""Fixtures for trusted origin, one-way fallback, and heartbeat provenance."""
from contextlib import redirect_stdout
from copy import deepcopy
from datetime import datetime, timedelta, timezone
import io
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from unified.scheduler_health import CRON, REPO, RUNNER, UPSTREAM, main, rate_gate, source_gate

NOW = datetime(2026, 12, 5, 3, tzinfo=timezone.utc)
PARENT = {"action": "completed", "workflow_run": {
    "id": 888, "run_attempt": 1, "path": UPSTREAM, "event": "push",
    "head_repository": {"full_name": REPO}, "head_branch": "main",
    "conclusion": "success", "status": "completed", "updated_at": NOW.isoformat(),
}}


def prior(event, *, status="completed", conclusion="success", number=99, minutes=8):
    return {"id": 999, "run_attempt": 1, "path": RUNNER, "head_branch": "main",
            "run_number": number, "created_at": (NOW - timedelta(minutes=minutes)).isoformat(),
            "event": event, "status": status, "conclusion": conclusion}


class SchedulerHealthTests(unittest.TestCase):
    def test_explicit_native_manual_and_rerun(self):
        self.assertEqual(source_gate("schedule", {"schedule": CRON}, 1, NOW)["source"], "native_schedule")
        self.assertEqual(source_gate("schedule", {"schedule": CRON}, 2, NOW)["source"], "schedule_rerun")
        self.assertFalse(source_gate("schedule", {"schedule": "0 * * * *"}, 1, NOW)["allowed"])
        self.assertEqual(source_gate("workflow_dispatch", {}, 1, NOW)["source"], "manual_dispatch")

    def test_only_fresh_trusted_successful_one_way_parent(self):
        ok = source_gate("workflow_run", PARENT, 1, NOW)
        self.assertEqual((ok["source"], ok["upstream_event"], ok["allowed"]),
                         ("workflow_run_fallback", "push", True))
        schedule = deepcopy(PARENT)
        schedule["workflow_run"]["event"] = "schedule"
        self.assertEqual(source_gate("workflow_run", schedule, 1, NOW)["upstream_event"], "schedule")
        for key, value in {
            "head_repository": {"full_name": "fork/example"}, "event": "pull_request",
            "path": ".github/workflows/unified_pages.yml", "head_branch": "other",
            "conclusion": "failure", "status": "in_progress", "run_attempt": 2,
            "updated_at": (NOW - timedelta(minutes=26)).isoformat(),
        }.items():
            with self.subTest(key=key):
                denied = deepcopy(PARENT)
                denied["workflow_run"][key] = value
                self.assertFalse(source_gate("workflow_run", denied, 1, NOW)["allowed"])
        self.assertFalse(source_gate("workflow_run", PARENT, 2, NOW)["allowed"])

    def test_fallback_rate_cap_ignores_skips_but_blocks_pending_writer_and_native(self):
        fb = source_gate("workflow_run", PARENT, 1, NOW)
        decide = lambda rows, check: rate_gate(fb, rows, NOW, 100, check)
        self.assertFalse(decide(None, lambda *args: False)["allowed"])
        self.assertEqual(decide([prior("schedule")], lambda *args: False)["reason"], "recent_native_schedule")
        self.assertEqual(decide([prior("workflow_dispatch")], lambda *args: False)["reason"], "recent_manual_run")
        self.assertEqual(decide([prior("workflow_run", status="queued")], lambda *args: False)["reason"], "earlier_fallback_pending")
        self.assertEqual(decide([prior("workflow_run")], lambda *args: True)["reason"], "fallback_rate_cap")
        self.assertTrue(decide([prior("workflow_run")], lambda *args: False)["allowed"])
        self.assertTrue(decide([prior("workflow_run", number=101)], lambda *args: True)["allowed"])
        self.assertTrue(decide([prior("workflow_run", minutes=31)], lambda *args: True)["allowed"])
        self.assertTrue(rate_gate(source_gate("schedule", {"schedule": CRON}, 1, NOW),
                                  None, NOW, 100, lambda *args: True)["allowed"])

    def test_no_due_native_has_explicit_nonpublication_pulse(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "event.json").write_text(json.dumps({"schedule": CRON}))
            env = {
                "GITHUB_REPOSITORY": REPO, "GITHUB_REF": "refs/heads/main",
                "GITHUB_RUN_ATTEMPT": "1", "GITHUB_RUN_NUMBER": "99",
                "GITHUB_RUN_ID": "123", "GITHUB_EVENT_NAME": "schedule",
                "GITHUB_EVENT_PATH": str(root / "event.json"), "RUNNER_TEMP": tmp,
                "GITHUB_OUTPUT": str(root / "output"), "GITHUB_STEP_SUMMARY": str(root / "summary"),
                "PULSE_SOURCE": "native_schedule", "PULSE_DUE": "no",
                "PULSE_RUNTIME": "skipped", "PULSE_PUBLISH": "skipped",
            }
            with patch.dict(os.environ, env), patch("sys.argv", ["scheduler_health", "gate"]), redirect_stdout(io.StringIO()):
                main()
            with patch.dict(os.environ, env), patch("sys.argv", ["scheduler_health", "finish"]), redirect_stdout(io.StringIO()):
                main()
            self.assertEqual((root / "output").read_text(), "allowed=yes\nsource=native_schedule\n")
            pulse = json.loads((root / "unified-scheduler-finish.json").read_text())
            self.assertEqual((pulse["due"], pulse["publish_step"], pulse["github_event"]), ("no", "skipped", "schedule"))


if __name__ == "__main__":
    unittest.main()
