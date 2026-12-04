"""Exercise the research cycle on an isolated, synthetic archive."""
import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import dashboard
import evolver
import monitor
import organism
import research
from verify_ledgers import verify
from integrity import digest

DAY = "2024-01-13"


def signed(row):
    return dict(row, sha256=digest(row))


class ResearchCycleTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        (self.root / "data").mkdir()
        (self.root / "ledger").mkdir()
        self.write("policy.json", {"generation": 1, "promotion_enabled": True})
        self.write("data/generations.json", [])
        self.previous = (json.dumps(signed({"kind": "rollback_completed", "generation": 1})) + "\n").encode()
        (self.root / "ledger/rollback.jsonl").write_bytes(self.previous)
        self.races, self.predictions, self.evaluations = [], [], []
        for module in (monitor, dashboard):
            patcher = patch.object(module, "ROOT", self.root)
            patcher.start()
            self.addCleanup(patcher.stop)

    def write(self, path, value):
        (self.root / path).write_text(json.dumps(value, ensure_ascii=False) + "\n",
                                      encoding="utf-8")

    def add(self, suffix, *, present=True, loss=0.7, brier=0.4, generation=1):
        rid = f"202405{suffix:06d}"
        if present:
            self.races.append({"race_id": rid, "date": DAY, "grade": "G1"})
        pred = signed({"kind": "retrospective_benchmark", "race_id": rid,
                       "date": DAY, "generation": generation})
        self.predictions.append(pred)
        try:
            row = signed({"kind": "historical_evaluation", "race_id": rid, "date": DAY,
                          "generation": generation, "prediction_sha256": pred["sha256"],
                          "log_loss": loss, "brier_score": brier})
        except ValueError:
            row = dict(race_id=rid, date=DAY, generation=generation,
                       prediction_sha256=pred["sha256"], log_loss=loss, brier_score=brier)
        self.evaluations.append(row)
        return rid

    def save_inputs(self):
        for name in ("races", "predictions", "evaluations"):
            self.write(f"data/{name}.json", getattr(self, name))

    def inputs(self):
        return {name: (self.root / name).read_bytes() for name in (
            "data/races.json", "data/predictions.json", "data/evaluations.json",
            "data/generations.json", "policy.json", "ledger/rollback.jsonl")}

    def cycle(self, run, attempt=1):
        before = self.inputs()
        with patch.dict(os.environ, {"GITHUB_RUN_ID": str(run), "GITHUB_RUN_ATTEMPT": str(attempt)}):
            organism.main()
        self.assertEqual(before, self.inputs())
        return research.load_evaluation_history(self.root / research.HISTORY_PATH)

    def test_baseline_increment_retry_and_stagnant_shadow_registration(self):
        first = self.add(1)
        orphan = self.add(99, present=False, loss=0.0, brier=0.0)
        self.save_inputs()
        rows = self.cycle(100)
        self.assertTrue(rows[0]["baseline"])
        self.assertEqual(rows[0]["eligible_ids"], [first])
        self.assertEqual(rows[0]["new_evaluated_count"], 0)
        self.assertFalse((self.root / research.CANDIDATES_PATH).exists())

        original = (self.root / research.HISTORY_PATH).read_bytes()
        second = self.add(2)
        self.save_inputs()
        rows = self.cycle(101)
        self.assertEqual(rows[-1]["new_evaluated_ids"], [second])
        self.assertTrue((self.root / research.HISTORY_PATH).read_bytes().startswith(original))
        self.assertEqual(self.cycle(101), rows)
        self.assertEqual(len(list((self.root / "ledger").glob("101-1.json"))), 1)
        rows = self.cycle(101, 2)
        self.assertEqual(rows[-1]["new_evaluated_count"], 0)
        self.add(3)
        self.save_inputs()
        self.cycle(102)
        self.assertFalse((self.root / research.CANDIDATES_PATH).exists())
        self.add(4)
        self.save_inputs()
        rows = self.cycle(103)
        self.assertNotIn(orphan, {rid for row in rows for rid in row["eligible_ids"]})
        summary = monitor.collect_status()
        self.assertEqual(summary["eligible_count"], 4)
        self.assertEqual(summary["isolated_ids"], [orphan])
        self.assertEqual(summary["current_log_loss"], 0.7)
        self.assertTrue(summary["stagnation"]["stagnant"])
        candidates = json.loads((self.root / research.CANDIDATES_PATH).read_text())
        self.assertEqual(len(candidates), 1)
        self.assertEqual(candidates[0]["status"], "shadow_only")
        self.assertEqual(candidates[0]["features"], ["weight"])
        self.assertEqual(candidates[0]["metrics"], {})
        self.add(5)
        self.save_inputs()
        self.cycle(104)
        self.assertEqual(json.loads((self.root / research.CANDIDATES_PATH).read_text()), candidates)

        before = self.inputs()
        monitor.main()
        dashboard.render()
        self.assertEqual(before, self.inputs())
        for path in ("MONITOR.md", "DASHBOARD.md", "docs/index.html", "docs/monitor.html"):
            rendered = (self.root / path).read_text(encoding="utf-8")
            self.assertIn("0.700000", rendered, path)
            self.assertIn("(n=5)", rendered, path)

    def test_missing_and_invalid_metrics_remain_unmeasured(self):
        for suffix, loss in enumerate((None, "0.0", float("nan"), float("inf"), True), 1):
            self.add(suffix, loss=loss)
        self.save_inputs()
        row = self.cycle(110)[0]
        self.assertIsNone(row["log_loss"])
        self.assertIsNone(row["brier_score"])
        self.assertEqual(row["eligible_ids"], [])
        self.assertEqual(monitor.collect_status()["eligible_count"], 0)
        monitor.main()
        dashboard.render()
        for path in ("MONITOR.md", "DASHBOARD.md", "docs/index.html", "docs/monitor.html"):
            self.assertIn("未計測", (self.root / path).read_text(encoding="utf-8"))

    def test_preexisting_baseline_not_double_counted_after_temporarily_ineligible(self):
        first = self.add(1)
        self.save_inputs()
        self.cycle(111)
        race = self.races.pop()
        self.save_inputs()
        self.assertFalse(self.cycle(112)[-1]["metric_comparison_valid"])
        self.races.append(race)
        self.save_inputs()
        again = self.cycle(113)[-1]
        self.assertEqual(again["eligible_ids"], [first])
        self.assertEqual(again["new_evaluated_count"], 0)

    def test_retry_recovers_history_saved_before_heartbeat(self):
        self.add(1)
        self.save_inputs()
        with patch.dict(os.environ, {"GITHUB_RUN_ID": "200", "GITHUB_RUN_ATTEMPT": "1"}):
            real_write = research.atomic_write_text
            def fail_status(path, value):
                if path.name == "status.json":
                    raise OSError("fixture interruption")
                real_write(path, value)
            with patch.object(research, "atomic_write_text", side_effect=fail_status):
                with self.assertRaises(OSError):
                    organism.main()
        self.assertEqual(len(self.cycle(200)), 1)
        self.assertTrue((self.root / "ledger/200-1.json").exists())

    def test_evaluate_only_does_not_restore_formal_policy_on_error(self):
        with patch.object(evolver, "run", side_effect=ValueError("fixture")) as execute, \
             patch.object(evolver.rollback, "audit"), patch.object(evolver.rollback, "restore") as restore:
            with self.assertRaises(ValueError):
                evolver.main(["--evaluate-only"])
        execute.assert_called_once_with(evaluate_only=True)
        restore.assert_not_called()

    def test_persistence_guard_allows_additions_but_never_edits_old_rows(self):
        self.assertTrue(verify(b'[{"id": 1}]', b'[{"id": 2}, {"id": 1}]', "rows"))
        self.assertFalse(verify(b'[{"id": 1}, {"id": 1}]', b'[{"id": 1}]', "rows"))
        self.assertFalse(verify(b'[{"id": 1}]', b'[{"id": 2}]', "rows"))
        self.assertTrue(verify(b'first\n', b'first\nsecond\n', "append"))
        self.assertFalse(verify(b'first\n', b'edited\n', "append"))
        self.assertFalse(verify(b'first\n', b'first\nsecond\n', "unchanged"))
