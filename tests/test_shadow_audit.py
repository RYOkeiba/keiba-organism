"""Prospective shadow and fail-closed audit regressions, no real ledgers touched."""
import datetime as dt
import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from integrity import digest
from predictor import probabilities
from evolver import scores
import research
import research_audit
import shadow

DAY = dt.date(2025, 7, 7)
RID = "202505010111"
DATE = "2025-07-06"
FEATURES = [{"frame": 1., "number": 1., "weight": 54.},
            {"frame": 2., "number": 2., "weight": 57.}]
BASELINE = {"frame": 0, "number": 0, "weight": 0}


def signed(row):
    return dict(row, sha256=digest(row))


class ShadowAuditTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        (self.root / "data").mkdir()
        (self.root / "ledger").mkdir()
        self.write("policy.json", {"generation": 1, "weights": BASELINE, "effective_after_date": None})
        self.write("data/generations.json", [])
        self.write("legacy_orphans.json", {"rows": {}})
        self.race = {"race_id": RID, "date": DATE, "grade": "G1", "horses": [
            dict(FEATURES[0], finish=1, final_win_odds=4.0), dict(FEATURES[1], finish=2, final_win_odds=1.6)]}
        self.prediction = signed({"kind": "retrospective_benchmark", "race_id": RID, "date": DATE,
                                  "generation": 1, "effective_after_date": None, "weights": BASELINE,
                                  "features": FEATURES, "input_sha256": digest(FEATURES),
                                  "probabilities": probabilities(FEATURES, BASELINE)})
        ll, bs = scores(self.prediction["probabilities"], {1})
        self.evaluation = signed({"kind": "historical_evaluation", "race_id": RID, "date": DATE,
                                  "generation": 1, "prediction_sha256": self.prediction["sha256"],
                                  "winners": [1], "log_loss": ll, "brier_score": bs})
        self.write("data/races.json", [self.race])
        self.write("data/predictions.json", [self.prediction])
        self.write("data/evaluations.json", [self.evaluation])
        self.snapshot = signed({"race_id": RID, "date": DATE, "source": "https://www.jra.go.jp/example",
                                "features": FEATURES})
        self.ref = {"race_id": RID, "commit": "a" * 40}
        self.write(shadow.INDEX, [self.ref])
        self.proof = dt.datetime(2025, 7, 4, 20, tzinfo=dt.timezone.utc)
        self.candidate = research.build_candidate_experiment(
            ["weight"], {"weight": 0.05}, "registered_features_pre_race")

    def write(self, name, data):
        (self.root / name).write_text(json.dumps(data) + "\n", encoding="utf-8")

    def register(self, date="2025-07-05T10:00:00+09:00"):
        import dataclasses
        research.save_candidate_record(dataclasses.replace(self.candidate, created_at=date),
                                       self.root / research.CANDIDATES_PATH)

    def lookup(self, commit, path):
        self.assertEqual(commit, "a" * 40)
        self.assertEqual(path, "data/prestart/" + RID + ".json")
        return self.snapshot, self.proof

    def evaluate(self):
        return shadow.evaluate(self.root, lookup=self.lookup, today=DAY)

    def test_paired_evaluation_is_idempotent_and_does_not_touch_inputs(self):
        self.register()
        known = ("data/races.json", "data/predictions.json", "data/evaluations.json",
                 "data/generations.json", "policy.json")
        protected = {f: (self.root / f).read_bytes() for f in known}
        row = self.evaluate()[0]
        self.assertEqual(row["sample_count"], 1)
        self.assertEqual(row["status"], "collecting_held_out")
        self.assertGreater(row["delta_log_loss"], 0)
        before = (self.root / shadow.REPORT).read_bytes()
        self.assertEqual(self.evaluate()[0], row)
        self.assertEqual((self.root / shadow.REPORT).read_bytes(), before)
        self.assertEqual(protected, {f: (self.root / f).read_bytes() for f in known})
        self.assertEqual(research_audit.validate(self.root, today=DAY)["orphan_missing_archive"], 0)
        candidate = json.loads((self.root / research.CANDIDATES_PATH).read_bytes())[0]
        self.assertEqual(candidate["status"], "shadow_only")
        self.assertEqual(candidate["evaluation"]["evaluation_sha256"], row["evaluation_sha256"])

    def test_no_same_day_or_policy_cutoff_and_missing_not_zero(self):
        self.register("2025-07-06T00:01:00+09:00")
        row = self.evaluate()[0]
        self.assertEqual(row["sample_count"], 0)
        self.assertIsNone(row["delta_log_loss"])
        self.assertIsNone(row["delta_brier"])
        self.register()  # Same identity remains frozen; replace only the synthetic fixture below.
        self.write("policy.json", {"generation": 1, "weights": BASELINE, "effective_after_date": DATE})
        self.assertEqual(self.evaluate()[0]["sample_count"], 0)

    def test_no_archive_fallback_and_no_empty_metrics(self):
        self.register()
        self.write(shadow.INDEX, [])
        self.assertEqual(self.evaluate()[0]["status"], "waiting_for_verified_prestart")

    def test_refuses_late_proof_unregistered_features_and_source(self):
        self.register()
        self.proof = dt.datetime(2025, 7, 6, tzinfo=research_audit.JST)
        with self.assertRaisesRegex(ValueError, "not attested"):
            self.evaluate()
        self.proof = dt.datetime(2025, 7, 5, tzinfo=research_audit.JST)
        self.snapshot = signed({**{k: v for k, v in self.snapshot.items() if k != "sha256"},
                                "features": [dict(FEATURES[0], final_win_odds=4.0), FEATURES[1]]})
        with self.assertRaisesRegex(ValueError, "Unregistered"):
            self.evaluate()
        self.snapshot = signed({**{k: v for k, v in self.snapshot.items() if k != "sha256"},
                                "source": "https://www.jra.go.jp.example/foo", "features": FEATURES})
        with self.assertRaisesRegex(ValueError, "source/date"):
            self.evaluate()
        self.assertFalse((self.root / shadow.REPORT).exists())

    def test_pin_legacy_orphan_and_reject_new_or_changed_orphans(self):
        self.write("data/races.json", [])
        with self.assertRaisesRegex(ValueError, "New or changed orphan"):
            research_audit.validate(self.root, today=DAY)
        self.write("legacy_orphans.json", {"rows": {RID: {"prediction": self.prediction["sha256"],
                                                        "evaluation": self.evaluation["sha256"]}}})
        self.assertEqual(research_audit.validate(self.root, today=DAY)["orphan_missing_archive"], 1)
        self.write("data/evaluations.json", [])
        with self.assertRaisesRegex(ValueError, "New or changed orphan"):
            research_audit.validate(self.root, today=DAY)

    def test_future_and_bad_metrics_stop_and_incident_is_append_only(self):
        with self.assertRaisesRegex(ValueError, "Future"):
            research_audit.validate(self.root, today=dt.date.fromisoformat(DATE))
        payload = {k: v for k, v in self.evaluation.items() if k != "sha256"}
        self.write("data/evaluations.json", [signed(dict(payload, log_loss=None))])
        with self.assertRaisesRegex(ValueError, "metric mismatch"):
            research_audit.validate(self.root, today=DAY)
        with patch.dict(os.environ, {"GITHUB_RUN_ID": "10001", "GITHUB_RUN_ATTEMPT": "1"}):
            research_audit.incident(self.root, "preflight", "ValueError")
            path = self.root / "ledger/incidents.jsonl"
            previous = path.read_bytes()
            research_audit.incident(self.root, "shadow", "TimeoutError")
        self.assertTrue(path.read_bytes().startswith(previous))
        self.assertEqual(len(path.read_bytes().splitlines()), 2)

    def test_audit_rejects_corrupt_history_and_signed_bad_features(self):
        (self.root / research.HISTORY_PATH).write_text("not json", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Invalid evaluation history"):
            research_audit.validate(self.root, today=DAY)
        (self.root / research.HISTORY_PATH).write_text("", encoding="utf-8")
        payload = {k: v for k, v in self.prediction.items() if k != "sha256"}
        self.write("data/predictions.json", [signed(dict(payload,
            features=[dict(FEATURES[0], finish=1), FEATURES[1]]))])
        with self.assertRaisesRegex(ValueError, "Unregistered"):
            research_audit.validate(self.root, today=DAY)
