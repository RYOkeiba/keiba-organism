"""Offline leakage, calibration and hard gate regression fixtures."""

from datetime import datetime, timedelta, timezone
import json
import math
import unittest

from unified.learning import _summarize, build_point_in_time_rows, evaluate


BASE = datetime(2025, 1, 1, 5, tzinfo=timezone.utc)


def ts(offset):
    return (BASE + timedelta(minutes=offset)).isoformat()


def snapshot(race, start, capture, domain="JRA"):
    return {"domain": domain, "race_id": race, "scheduled_start_utc": ts(start), "captured_utc": ts(capture),
            "pre_race_valid": True, "venue_code": "05", "surface": "dirt", "distance": 1600, "grade": "listed",
            "runners": [
                {"number": n, "frame": n, "weight_carried": 52.0 + n, "horse_weight": 460 + n,
                 "horse_weight_diff": n, "horse_id": f"horse{n}", "jockey_id": f"jockey{n}",
                 "trainer_id": f"trainer{n}"}
                for n in (1, 2, 3, 4)
            ]}


def result(race, start, capture, domain="JRA", win=1):
    return {"domain": domain, "race_id": race, "scheduled_start_utc": ts(start), "captured_utc": ts(capture),
            "finish": [{"number": n, "place": 1 if win == n else n + 1} for n in (1, 2, 3, 4)]}


class LearningTests(unittest.TestCase):

    def test_strict_finalization_and_domain_boundary(self):
        cards = [snapshot("history", 20, 10), snapshot("at-publication", 40, 30),
                 snapshot("after-publication", 45, 31), snapshot("local-card", 45, 31, "NAR")]
        results = [result("history", 20, 30)]
        examples, _, quality = build_point_in_time_rows(cards, results)
        cards = {r["key"][1]: r for group in examples.values() for r in group}
        self.assertEqual(cards["at-publication"]["features"][0]["horse_starts_log"], 0)
        self.assertEqual(cards["after-publication"]["features"][0]["horse_starts_log"], math.log(2))
        self.assertEqual(cards["local-card"]["features"][0]["horse_starts_log"], 0)
        self.assertEqual(quality["invalid_snapshot_rows"], 0)

    def test_result_revision_removes_prior_contribution(self):
        cards = [snapshot("history", 20, 10), snapshot("before", 32, 29),
                 snapshot("on-correction", 50, 35), snapshot("after", 50, 36)]
        results = [result("history", 20, 25, win=1), result("history", 20, 35, win=2)]
        examples, versions, _ = build_point_in_time_rows(cards, results)
        f = {r["key"][1]: r["features"][0] for r in examples["JRA"]}
        self.assertEqual(f["before"]["horse_win_rate"], 2 / 9)
        self.assertEqual(f["on-correction"]["horse_win_rate"], 2 / 9)
        self.assertEqual(f["after"]["horse_win_rate"], 1 / 9)
        self.assertEqual(f["after"]["horse_starts_log"], math.log(2))
        self.assertEqual(len(versions[("JRA", "history")]), 2)

    def test_fail_closed_for_tampered_start_and_same_time_conflict(self):
        original = snapshot("history", 20, 10)
        conflicting = snapshot("history", 20, 10)
        conflicting["runners"][0]["horse_id"] = "other"
        latest = snapshot("latest", 20, 10)
        outcomes = [result("history", 20, 23), result("latest", 12, 25)]
        rows, accepted, quality = build_point_in_time_rows(
            [original, conflicting, latest, snapshot("target", 40, 30),
             {**snapshot("bad", 50, 49), "pre_race_valid": False}], outcomes)
        self.assertEqual(quality["ambiguous_snapshot_races"], 1)
        self.assertEqual(quality["invalid_snapshot_rows"], 1)
        self.assertEqual(accepted, {})
        self.assertEqual(rows["JRA"][-1]["features"][0]["horse_starts_log"], 0)

    def test_gate_requires_paired_both_and_real_blocks(self):
        def report(n, challenger, single=False):
            sample = [(i // 20 if not single else 0, (1.1, 0.9), challenger) for i in range(n)]
            return _summarize(sample, min_gate_races=300, bootstrap_reps=250, bootstrap_block_days=4, seed=4)
        metrics, gate = report(299, (0.7, 0.5))
        self.assertFalse(gate["shadow_candidate"])
        self.assertIsNone(metrics["brier"]["upper_95"])
        _, gate = report(300, (0.7, 0.5), single=True)
        self.assertFalse(gate["shadow_candidate"])
        _, gate = report(300, (0.7, 0.95))
        self.assertFalse(gate["shadow_candidate"])
        metrics, gate = report(300, (0.7, 0.5))
        self.assertTrue(gate["shadow_candidate"])
        self.assertFalse(gate["production_promotion"])
        self.assertLess(metrics["brier"]["upper_95"], 0)

    def test_model_walk_forward_finite_probabilities_and_receipts(self):
        cards, outcomes = [], []
        for day in range(12):
            for race in range(3):
                start = day * 24 * 60 + race * 45
                for domain in ("JRA", "NAR"):
                    rid = f"{day}-{race}"
                    cards.append(snapshot(rid, start, start - 10, domain))
                    if not (day == 11 and race == 2):
                        outcomes.append(result(rid, start, start + 20, domain, win=(day + race) % 4 + 1))
        report = evaluate(cards, outcomes, min_train_races=4, test_days_per_fold=2,
                          bootstrap_reps=200, bootstrap_block_days=2, min_gate_races=2)
        json.dumps(report, allow_nan=False)
        self.assertFalse(report["production_promotion"])
        for domain in ("JRA", "NAR"):
            d = report[domain]
            self.assertEqual(d["status"], "evaluated")
            self.assertEqual(d["gate"]["min_races"], 300)
            self.assertFalse(d["gate"]["shadow_candidate"])
            self.assertGreater(d["coverage"]["scored_races"], 0)
            self.assertEqual(d["coverage"]["predicted_races"], d["coverage"]["scored_races"] + 1)
            for row in d["predictions"]:
                self.assertEqual(row["domain"], domain)
                self.assertEqual(row["provenance"], "offline_walk_forward_reconstruction")
                self.assertFalse(row["pre_start_publication_verified"])
                self.assertLessEqual(row["training_label_cutoff_utc"], row["feature_cutoff_utc"])
                self.assertLess(row["feature_cutoff_utc"], row["scheduled_start_utc"])
                self.assertRegex(row["feature_sha256"], r"^[0-9a-f]{64}$")
                for kind in ("baseline_probabilities", "challenger_probabilities"):
                    self.assertEqual(set(row[kind]), {"1", "2", "3", "4"})
                    self.assertAlmostEqual(math.fsum(row[kind].values()), 1)

    def test_delayed_result_cannot_train_next_fold(self):
        day = 24 * 60
        cards = [snapshot("previous", 1, 0), snapshot("current", day, day - 10)]
        # Publication exactly equals the held-out snapshot: not available.
        rows = [result("previous", 1, day - 10), result("current", day, day + 20)]
        out = evaluate(cards, rows, min_train_races=1, test_days_per_fold=1, bootstrap_reps=200)
        self.assertEqual(out["JRA"]["coverage"]["predicted_races"], 0)
        self.assertIsNone(out["JRA"]["metrics"]["log_loss"]["baseline"])


if __name__ == "__main__":
    unittest.main()
