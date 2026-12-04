from __future__ import annotations

import json
import tempfile
import unittest

from pathlib import Path
from unittest.mock import patch

import research


def cycle(
    log_loss=2.70,
    brier_score=0.93,
    new_evaluated_count=10,
    generation=2,
    **extra,
):
    return {
        "log_loss": log_loss,
        "brier_score": brier_score,
        "new_evaluated_count": new_evaluated_count,
        "generation": generation,
        **extra,
    }


class StagnationTests(unittest.TestCase):

    def test_stagnant_metrics(self):
        history = [
            cycle(2.7000, 0.9300),
            cycle(2.6990, 0.9298),
            cycle(2.6980, 0.9295),
        ]

        result = research.detect_stagnation(history)

        self.assertTrue(result["stagnant"])
        self.assertEqual(result["reason"], "metric_plateau")
        self.assertEqual(result["observed_cycles"], 3)

    def test_improving_metrics(self):
        history = [
            cycle(2.70, 0.93),
            cycle(2.68, 0.92),
            cycle(2.65, 0.91),
        ]

        result = research.detect_stagnation(history)

        self.assertFalse(result["stagnant"])
        self.assertEqual(
            result["reason"],
            "improving_or_active",
        )

    def test_one_metric_improves(self):
        history = [
            cycle(2.70, 0.93),
            cycle(2.70, 0.92),
            cycle(2.70, 0.91),
        ]

        result = research.detect_stagnation(history)

        self.assertFalse(result["stagnant"])

    def test_worsening_metrics_detected(self):
        history = [
            cycle(2.70, 0.93),
            cycle(2.71, 0.94),
            cycle(2.72, 0.95),
        ]

        result = research.detect_stagnation(history)

        self.assertTrue(result["stagnant"])
        self.assertLess(result["log_loss_gain"], 0)
        self.assertLess(result["brier_gain"], 0)

    def test_insufficient_cycles(self):
        history = [
            cycle(),
            cycle(),
        ]

        result = research.detect_stagnation(history)

        self.assertFalse(result["stagnant"])
        self.assertEqual(result["observed_cycles"], 2)
        self.assertEqual(
            result["reason"],
            "insufficient_valid_evaluation_cycles",
        )
        self.assertIsNone(result["log_loss_gain"])
        self.assertIsNone(result["brier_gain"])

    def test_zero_new_evaluations_excluded(self):
        history = [
            cycle(new_evaluated_count=10),
            cycle(new_evaluated_count=0),
            cycle(new_evaluated_count=-1),
            cycle(new_evaluated_count=10),
        ]

        result = research.detect_stagnation(history)

        self.assertEqual(result["observed_cycles"], 2)
        self.assertEqual(result["excluded_cycles"], 2)
        self.assertFalse(result["stagnant"])

    def test_missing_metrics_excluded(self):
        history = [
            cycle(),
            {
                "new_evaluated_count": 10,
                "brier_score": 0.93,
                "generation": 2,
            },
            cycle(brier_score=None),
            cycle(),
        ]

        result = research.detect_stagnation(history)

        self.assertEqual(result["observed_cycles"], 2)
        self.assertEqual(result["excluded_cycles"], 2)
        self.assertFalse(result["stagnant"])

    def test_nan_inf_and_nonnumeric_excluded(self):
        invalid_values = [
            float("nan"),
            float("inf"),
            float("-inf"),
            "invalid",
            "2.70",
            None,
            True,
            -1,
        ]

        for value in invalid_values:
            for metric in ("log_loss", "brier_score"):
                with self.subTest(value=value, metric=metric):
                    invalid_cycle = cycle()
                    invalid_cycle[metric] = value

                    history = [
                        cycle(),
                        invalid_cycle,
                        cycle(),
                    ]

                    result = research.detect_stagnation(
                        history
                    )

                    self.assertEqual(
                        result["observed_cycles"],
                        2,
                    )
                    self.assertEqual(
                        result["excluded_cycles"],
                        1,
                    )
                    self.assertFalse(
                        result["stagnant"]
                    )

    def test_invalid_new_evaluation_counts(self):
        invalid_counts = [
            None,
            "10",
            True,
            1.5,
            float("nan"),
            float("inf"),
        ]

        for value in invalid_counts:
            with self.subTest(value=value):
                result = research.detect_stagnation([
                    cycle(new_evaluated_count=value),
                ])

                self.assertEqual(
                    result["observed_cycles"],
                    0,
                )

    def test_duplicate_run_attempt_excluded(self):
        history = [
            cycle(run_id="100", attempt=1),
            cycle(run_id="100", attempt=1),
            cycle(run_id="101", attempt=1),
        ]

        result = research.detect_stagnation(history)

        self.assertEqual(result["observed_cycles"], 2)
        self.assertEqual(result["excluded_cycles"], 1)

    def test_generations_not_mixed(self):
        history = [
            cycle(generation=1),
            cycle(generation=1),
            cycle(generation=1),
            cycle(generation=2),
            cycle(generation=2),
        ]

        result = research.detect_stagnation(history)

        self.assertEqual(result["generation"], 2)
        self.assertEqual(result["observed_cycles"], 2)
        self.assertFalse(result["stagnant"])

    def test_invalid_window(self):
        for value in (0, 1, -1, True, 2.5):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    research.detect_stagnation(
                        [],
                        window_cycles=value,
                    )


class EvaluationHistoryTests(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)

        self.root = Path(self.temp.name)

        self.history_path = (
            self.root
            / "ledger"
            / "evaluation_history.jsonl"
        )

        self.history_path.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

    def test_missing_history(self):
        self.assertEqual(
            research.load_evaluation_history(
                self.history_path
            ),
            [],
        )

    def test_load_jsonl_history(self):
        expected = [
            cycle(2.70, 0.93),
            cycle(2.69, 0.92),
        ]

        original = "\n".join(
            json.dumps(entry)
            for entry in expected
        ) + "\n"

        self.history_path.write_text(
            original,
            encoding="utf-8",
        )

        actual = research.load_evaluation_history(
            self.history_path
        )

        self.assertEqual(actual, expected)

        self.assertEqual(
            self.history_path.read_text(
                encoding="utf-8"
            ),
            original,
        )

    def test_corrupt_history_not_modified(self):
        original = b'{"invalid":\n'

        self.history_path.write_bytes(original)

        with self.assertRaises(ValueError):
            research.load_evaluation_history(
                self.history_path
            )

        self.assertEqual(
            self.history_path.read_bytes(),
            original,
        )

    def test_invalid_history_record_type(self):
        self.history_path.write_text(
            "[]\n",
            encoding="utf-8",
        )

        with self.assertRaises(ValueError):
            research.load_evaluation_history(
                self.history_path
            )


class CandidateFeatureTests(unittest.TestCase):

    def test_registered_features(self):
        valid, reason = research.validate_candidate_spec(
            ["frame", "number", "weight"],
            "registered_features_pre_race",
        )

        self.assertTrue(valid)
        self.assertEqual(reason, "ok")

    def test_forbidden_features_rejected(self):
        for feature in research.FORBIDDEN_FIELDS:
            with self.subTest(feature=feature):
                valid, reason = (
                    research.validate_candidate_spec(
                        ["frame", feature],
                        "registered_features_pre_race",
                    )
                )

                self.assertFalse(valid)
                self.assertEqual(
                    reason,
                    "forbidden_feature_detected",
                )

    def test_unregistered_feature_rejected(self):
        for feature in (
            "weight_carry",
            "days_since_prev_race",
            "unknown_feature",
            "future_rating",
        ):
            with self.subTest(feature=feature):
                valid, reason = (
                    research.validate_candidate_spec(
                        ["frame", feature],
                        "registered_features_pre_race",
                    )
                )

                self.assertFalse(valid)
                self.assertEqual(
                    reason,
                    "unregistered_feature_detected",
                )

    def test_allowlist_cannot_be_expanded(self):
        valid, _ = research.validate_candidate_spec(
            ["frame", "future_rating"],
            "registered_features_pre_race",
            allowed_features={
                "frame",
                "future_rating",
            },
        )

        self.assertFalse(valid)

    def test_unknown_source_rejected(self):
        for source in ("", "unknown", "unverified"):
            with self.subTest(source=source):
                valid, reason = (
                    research.validate_candidate_spec(
                        ["frame"],
                        source,
                    )
                )

                self.assertFalse(valid)
                self.assertEqual(
                    reason,
                    "unverified_feature_source",
                )

    def test_forbidden_payload_rejected(self):
        valid, reason = research.validate_candidate_spec(
            ["frame", "number"],
            "registered_features_pre_race",
            payload_keys={
                "frame",
                "number",
                "final_win_odds",
                "finish",
            },
        )

        self.assertFalse(valid)
        self.assertEqual(
            reason,
            "forbidden_field_in_payload",
        )

    def test_invalid_candidate_not_created(self):
        with self.assertRaises(ValueError):
            research.build_candidate_experiment(
                ["frame", "finish_status"],
                {"frame": 0.01},
                "registered_features_pre_race",
            )

    def test_unregistered_weight_delta_rejected(self):
        with self.assertRaises(ValueError):
            research.build_candidate_experiment(
                ["frame"],
                {
                    "frame": 0.01,
                    "final_win_odds": 0.05,
                },
                "registered_features_pre_race",
            )

    def test_invalid_weight_deltas_rejected(self):
        invalid_values = [
            float("nan"),
            float("inf"),
            float("-inf"),
            "0.01",
            True,
            None,
            0.11,
            -0.11,
            0,
        ]

        for value in invalid_values:
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    research.build_candidate_experiment(
                        ["frame"],
                        {"frame": value},
                        "registered_features_pre_race",
                    )

    def test_candidate_identity_deterministic(self):
        first = research.build_candidate_experiment(
            ["frame", "number", "weight"],
            {"frame": 0.01, "weight": -0.02},
            "registered_features_pre_race",
        )

        second = research.build_candidate_experiment(
            ["weight", "number", "frame"],
            {"weight": -0.02, "frame": 0.01},
            "registered_features_pre_race",
        )

        self.assertEqual(
            first.candidate_id,
            second.candidate_id,
        )

        self.assertEqual(
            first.status,
            "shadow_only",
        )


class CandidateLedgerTests(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)

        self.root = Path(self.temp.name)

        self.data_dir = self.root / "data"

        self.data_dir.mkdir(
            parents=True,
            exist_ok=True,
        )

        self.output_path = (
            self.data_dir
            / "research_candidates.json"
        )

        # 既存台帳を模した保全確認用ファイル。
        self.protected_files = {
            self.root / "policy.json":
                b'{"generation":2}',
            self.data_dir / "races.json":
                b'[{"race_id":"archive"}]',
            self.data_dir / "predictions.json":
                b'[{"race_id":"prediction"}]',
            self.data_dir / "evaluations.json":
                b'[{"race_id":"evaluation"}]',
            self.data_dir / "generations.json":
                b'[{"generation":1}]',
        }

        for path, content in self.protected_files.items():
            path.write_bytes(content)

        self.addCleanup(self.assert_protected_files)

        self.experiment = research.build_candidate_experiment(
            ["frame", "number", "weight"],
            {
                "frame": 0.01,
                "number": -0.01,
                "weight": 0.02,
            },
            "registered_features_pre_race",
        )

    def assert_protected_files(self):
        for path, original in self.protected_files.items():
            self.assertTrue(path.exists())
            self.assertEqual(path.read_bytes(), original)

    def test_save_candidate(self):
        record = research.save_candidate_record(
            self.experiment,
            self.output_path,
        )

        saved = json.loads(
            self.output_path.read_text(
                encoding="utf-8"
            )
        )

        self.assertEqual(len(saved), 1)
        self.assertEqual(saved[0], record)
        self.assertEqual(
            record["status"],
            "shadow_only",
        )

    def test_atomic_replace_called(self):
        with patch(
            "research.os.replace",
            wraps=research.os.replace,
        ) as replace_mock:

            research.save_candidate_record(
                self.experiment,
                self.output_path,
            )

            replace_mock.assert_called_once()

            source, destination = (
                replace_mock.call_args.args
            )

            self.assertEqual(
                Path(destination),
                self.output_path,
            )

            self.assertEqual(
                Path(source).parent,
                self.output_path.parent,
            )

            self.assertNotEqual(
                Path(source),
                self.output_path,
            )

        temporary_files = list(
            self.data_dir.glob(
                ".research_candidates.json.*.tmp"
            )
        )

        self.assertEqual(temporary_files, [])

    def test_duplicate_candidate_prevented(self):
        first = research.save_candidate_record(
            self.experiment,
            self.output_path,
        )

        before = self.output_path.read_bytes()

        second = research.save_candidate_record(
            self.experiment,
            self.output_path,
        )

        self.assertEqual(first, second)
        self.assertEqual(
            before,
            self.output_path.read_bytes(),
        )

        records = json.loads(
            self.output_path.read_text(
                encoding="utf-8"
            )
        )

        self.assertEqual(len(records), 1)

    def test_distinct_candidate_appended(self):
        first = research.save_candidate_record(
            self.experiment,
            self.output_path,
        )

        other = research.build_candidate_experiment(
            ["frame", "number", "weight"],
            {"weight": -0.02},
            "registered_features_pre_race",
        )

        second = research.save_candidate_record(
            other,
            self.output_path,
        )

        records = json.loads(
            self.output_path.read_text(
                encoding="utf-8"
            )
        )

        self.assertEqual(len(records), 2)
        self.assertEqual(records[0], first)
        self.assertEqual(records[1], second)

    def test_corrupt_ledger_quarantined(self):
        original = b'{"broken":'

        self.output_path.write_bytes(original)

        with self.assertRaises(
            research.CandidateLedgerError
        ):
            research.save_candidate_record(
                self.experiment,
                self.output_path,
            )

        self.assertEqual(
            self.output_path.read_bytes(),
            original,
        )

        quarantine_files = list(
            self.data_dir.glob(
                "research_candidates.corrupt.*.json"
            )
        )

        self.assertEqual(len(quarantine_files), 1)

        self.assertEqual(
            quarantine_files[0].read_bytes(),
            original,
        )

    def test_invalid_type_quarantined(self):
        original = b'{"unexpected":"object"}'

        self.output_path.write_bytes(original)

        with self.assertRaises(
            research.CandidateLedgerError
        ):
            research.save_candidate_record(
                self.experiment,
                self.output_path,
            )

        self.assertEqual(
            self.output_path.read_bytes(),
            original,
        )

        quarantine_files = list(
            self.data_dir.glob(
                "research_candidates.invalid_type.*.json"
            )
        )

        self.assertEqual(len(quarantine_files), 1)

        self.assertEqual(
            quarantine_files[0].read_bytes(),
            original,
        )

    def test_invalid_record_quarantined(self):
        original = b'[{"candidate_id":"invalid"}]'

        self.output_path.write_bytes(original)

        with self.assertRaises(
            research.CandidateLedgerError
        ):
            research.save_candidate_record(
                self.experiment,
                self.output_path,
            )

        self.assertEqual(
            self.output_path.read_bytes(),
            original,
        )

        quarantine_files = list(
            self.data_dir.glob(
                "research_candidates.invalid_record.*.json"
            )
        )

        self.assertEqual(len(quarantine_files), 1)

        self.assertEqual(
            quarantine_files[0].read_bytes(),
            original,
        )

    def test_atomic_failure_preserves_original(self):
        research.save_candidate_record(
            self.experiment,
            self.output_path,
        )

        original = self.output_path.read_bytes()

        other = research.build_candidate_experiment(
            ["weight"],
            {"weight": 0.03},
            "registered_features_pre_race",
        )

        with patch(
            "research.os.replace",
            side_effect=OSError("simulated replace failure"),
        ):
            with self.assertRaises(OSError):
                research.save_candidate_record(
                    other,
                    self.output_path,
                )

        self.assertEqual(
            self.output_path.read_bytes(),
            original,
        )

        temporary_files = list(
            self.data_dir.glob(
                ".research_candidates.json.*.tmp"
            )
        )

        self.assertEqual(temporary_files, [])

    def test_protected_output_paths_rejected(self):
        for path in self.protected_files:
            with self.subTest(path=path):
                with self.assertRaises(ValueError):
                    research.save_candidate_record(
                        self.experiment,
                        path,
                    )

    def test_candidate_mutation_rejected(self):
        self.experiment.weight_delta["finish"] = 0.01

        with self.assertRaises(ValueError):
            research.save_candidate_record(
                self.experiment,
                self.output_path,
            )

        self.assertFalse(self.output_path.exists())

    def test_no_formal_generation_update(self):
        research.save_candidate_record(
            self.experiment,
            self.output_path,
        )

        self.assert_protected_files()


if __name__ == "__main__":
    unittest.main(verbosity=2)
