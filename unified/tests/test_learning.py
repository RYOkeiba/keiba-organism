"""Offline leakage, calibration and hard gate regression fixtures."""

from datetime import datetime, timedelta, timezone
import json
import math
from pathlib import Path
import unittest
from unittest import mock

from unified.learning import DIAGNOSTIC_SHADOW, _summarize, build_point_in_time_rows, evaluate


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

    def test_same_start_and_unconfirmed_or_reconstructed_labels_are_not_history(self):
        previous = snapshot("previous", 20, 10)
        same_start = snapshot("same-start", 20, 15)
        target = snapshot("target", 40, 30)
        future_result = result("previous", 20, 32)
        self.assertEqual(build_point_in_time_rows(
            [previous, same_start, target], [future_result])[0]["JRA"][-1]["features"][0]["horse_starts_log"], 0)
        for pending in (
            {"status": "審議中"}, {"final_status": "pending"}, {"official_confirmed": False},
            {"retrospective_capture": True}, {"backtest_only": True}, {"provisional": True},
            {"captured_utc": None, "official_published_utc": ts(25)}, {"final_status": []},
        ):
            with self.subTest(pending=pending):
                cards, labels, quality = build_point_in_time_rows(
                    [previous, same_start, target], [{**result("previous", 20, 25), **pending}])
                self.assertEqual([r["features"][0]["horse_starts_log"] for r in cards["JRA"]], [0, 0, 0])
                self.assertFalse(labels)
                self.assertEqual(quality["invalid_result_rows"], 1)
        rows, _, quality = build_point_in_time_rows(
            [{**previous, "backtest_only": True}, target], [result("previous", 20, 25)])
        self.assertEqual(rows["JRA"][-1]["features"][0]["horse_starts_log"], 0)
        self.assertEqual(quality["invalid_snapshot_rows"], 1)

    def test_conflicting_result_versions_block_only_as_of_interval(self):
        cards = [snapshot("history", 20, 10), snapshot("before", 40, 32),
                 snapshot("on-conflict", 47, 35), snapshot("after-conflict", 49, 37),
                 snapshot("after-resolution", 52, 43)]
        outcomes = [result("history", 20, 25, win=1), result("history", 20, 35, win=2),
                    result("history", 20, 35, win=3), result("history", 20, 42, win=4)]
        examples, revisions, quality = build_point_in_time_rows(cards, outcomes)
        f = {r["key"][1]: r["features"][0] for r in examples["JRA"]}
        self.assertEqual(f["before"]["horse_starts_log"], math.log(2))
        self.assertEqual(f["on-conflict"]["horse_starts_log"], math.log(2))
        self.assertEqual(f["after-conflict"]["horse_starts_log"], 0)
        self.assertEqual(f["after-resolution"]["horse_starts_log"], math.log(2))
        self.assertEqual(f["after-resolution"]["horse_win_rate"], 1 / 9)
        self.assertIsNone(revisions[("JRA", "history")][1]["places"])
        self.assertEqual(quality["conflicting_result_timestamps"], 1)
        alternate = build_point_in_time_rows(list(reversed(cards)), list(reversed(outcomes)))
        self.assertEqual((examples, revisions, quality), alternate)

    def test_opt_in_regularized_blend_never_sets_shadow_candidate(self):
        cards, outcomes = [], []
        for day in range(4):
            t = day * 24 * 60
            cards.append(snapshot(str(day), t, t-8))
            outcomes.append(result(str(day), t, t+30, win=(day % 4) + 1))
        report = evaluate(cards, outcomes, min_train_races=1, test_days_per_fold=1,
                          bootstrap_reps=200, challenger_model=DIAGNOSTIC_SHADOW)
        self.assertEqual(report["diagnostic_only_challenger"], DIAGNOSTIC_SHADOW)
        self.assertFalse(report["JRA"]["gate"]["shadow_candidate"])
        self.assertEqual(report["JRA"]["gate"]["reason"], "diagnostic_only_requires_preregistration")
        self.assertFalse(report["production_promotion"])
        self.assertEqual(report["JRA"]["coverage"]["scored_races"], 3)
        for pred in report["JRA"]["predictions"]:
            for key in ("baseline_probabilities", "challenger_probabilities"):
                self.assertAlmostEqual(sum(pred[key].values()), 1.0)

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

    def test_runner_uses_post_read_capture_and_rejects_clock_reversal(self):
        from unified import core, pipeline
        row = core.task({"domain":"jra", "venue_code":"05","race_number":1,
                         "race_id":"race-01","distance":1600,"grade":"listed","surface":"dirt",
                         "scheduled_start_utc":ts(0),
                         "scheduled_start_jst":BASE.astimezone(core.JST).isoformat()})
        before, read_at, after = (BASE + timedelta(minutes=x) for x in (40, 41, 42))
        state = {"snapshots":[row], "results":[], "paper_tickets":[], "paper_settlements":[]}
        provider = mock.Mock()
        provider.result.return_value = {"finish":[{"number":1,"place":1}]}
        with mock.patch.object(core,"validated_plan",return_value={"races":[row]}), \
             mock.patch.object(core,"inspect",return_value=state), \
             mock.patch.object(core,"read_json",return_value={}), \
             mock.patch.object(core,"write_json"), mock.patch.object(pipeline,"new_paper_view",return_value=False), \
             mock.patch("unified.autonomous.previous",return_value=None), \
             mock.patch("unified.autonomous.bootstrap",return_value=([],[])), \
             mock.patch("unified.autonomous.refresh"), mock.patch.object(pipeline,"policy",return_value={"auto_promote":"gated"}), \
             mock.patch.object(core,"append_rows") as app:
            with self.assertRaisesRegex(ValueError, "observation time"):
                pipeline.operate(Path("/tmp/fixture"), {"jra":provider}, None, mock.Mock(side_effect=[before,after,read_at]))
            app.assert_not_called()
            pipeline.operate(Path("/tmp/fixture"), {"jra":provider}, None,
                             mock.Mock(side_effect=[before,read_at,after,after,after]))
            target = app.call_args.args[1][0]
            self.assertEqual(target["captured_utc"], core.iso(after))
            self.assertNotEqual(target["captured_utc"], core.iso(read_at))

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
