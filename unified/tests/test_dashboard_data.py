import json
from pathlib import Path
import tempfile
import unittest

from unified import core
from unified.dashboard_data import build_dashboard_data


class DashboardDataTests(unittest.TestCase):
    def setUp(self):
        workspace = tempfile.TemporaryDirectory()
        self.addCleanup(workspace.cleanup)
        self.root = Path(workspace.name)
        self.start = "2026-12-06T00:30:00+00:00"
        self.race = {"domain": "jra", "race_id": "example", "venue_code": "07", "race_number": 1,
                     "scheduled_start_utc": self.start, "cancelled": False}
        self.now = core.stamp("2026-12-06T00:45:00+00:00")
        self.state = {kind: [] for kind in ("results", "schedule", "snapshots",
                                           "paper_tickets", "paper_settlements")}
        self.plan = {"races": [self.race]}
        self.version = {key: self.race[key] for key in ("domain", "race_id", "scheduled_start_utc")}

    def project(self):
        return build_dashboard_data(self.root, plan=self.plan, state=self.state, now=self.now,
                                    source_commit="a"*40)

    def set_snapshot(self, eligible):
        self.state["snapshots"] = [{
            **self.version, "sha256": "b"*64, "pre_race_valid": eligible,
            "captured_utc": "2026-12-06T00:20:00+00:00", "runners": [{"number": 1, "frame": 2}],
        }]

    def set_ticket(self):
        self.state["paper_tickets"] = [{
            **self.version, "sha256": "c"*64, "snapshot_sha256": "b"*64, "model_id": "uniform",
            "model_role": "baseline", "captured_utc": "2026-12-06T00:20:01+00:00",
            "marks": [{"number": 1, "mark": "◎", "horse_name": "テスト馬", "probability": 1.0}],
            "tickets": [{"kind": "win", "numbers": [1], "stake_jpy": 100}],
        }]

    def test_race_stages_settlement_and_frame(self):
        self.assertEqual(self.project()["races"][0]["status"], "pending")
        self.set_snapshot(False)
        self.assertEqual(self.project()["races"][0]["status"], "missed_window")
        self.set_snapshot(True)
        self.assertEqual(self.project()["races"][0]["status"], "captured_incomplete")
        self.set_ticket()
        self.assertEqual(self.project()["races"][0]["status"], "locked")
        settlement = {
            **self.version, "captured_utc": "2026-12-06T01:05:00+00:00", "sha256": "d"*64,
            "ticket_sha256": "c"*64, "result_sha256": "e"*64,
            "outcomes": [{"kind": "win", "stake_jpy": 100, "refund_jpy": 0, "payout_jpy": 310, "hits": 1}],
        }
        self.state["paper_settlements"] = [settlement]
        self.state["results"] = [{
            **self.version, "captured_utc": "2026-12-06T01:04:00+00:00", "sha256": "e"*64,
            "finish": [{"place": 1, "number": 1}, {"place": 4, "number": 2}],
        }]
        view = self.project()
        race = view["races"][0]
        self.assertEqual((race["status"], race["venue"], race["net_jpy"]), ("settled", "中京", 210))
        self.assertEqual(race["marks"][0]["frame"], 2)
        self.assertEqual(race["top_finish"], [{"place": 1, "number": 1, "frame": 2}])
        series=next(x for x in view["analytics"] if x["scope"]=="jra")
        self.assertEqual(series["points"][-1]["equity_jpy"],210)
        self.assertEqual(series["points"][-1]["rolling_roi_pct"],210)
        self.assertEqual(race["scheduled_start_jst"], "2026-12-06T09:30:00+09:00")
        self.assertEqual(race["locked_utc"], "2026-12-06T00:20:01+00:00")
        self.assertEqual(view["source_commit"], "a"*40)
        json.dumps(view, allow_nan=False)

    def test_schedule_revisions_and_event_evidence(self):
        self.set_snapshot(True)
        self.set_ticket()
        self.state["schedule"] = [{**self.race, "captured_utc": "2026-12-06T00:00:00+00:00"}]
        self.plan["races"] = [{**self.race, "scheduled_start_utc": "2026-12-06T01:30:00+00:00"}]
        incident = {
            "captured_utc": self.now.isoformat(), "stage": "capture", "type": "http_429",
            "run_id": "12345", "message": "never publish an adapter exception",
            "url": "https://example.com/?secret=hidden",
        }
        core.append_rows(self.root / core.INCIDENTS, [incident])
        view = self.project()
        self.assertEqual(len(view["races"]), 1)
        self.assertEqual(view["races"][0]["status"], "pending")
        self.assertIsNone(view["races"][0]["stake_jpy"])
        public = view["operations"]["incidents"][0]
        self.assertTrue(public["run_url"].endswith("/12345"))
        self.assertNotIn("message", public)
        self.assertNotIn("url", public)

    def test_summary_cohorts_unmixed_and_malformed_summary_rejected(self):
        path = self.root / "ledger/paper_roi_summary.json"
        split = {"allocation_version": "full_budget_v2", "model_id": "uniform",
                 "strategy_id": "S5_adaptive_allocator", "roi_pct": None}
        combined = {"strategy_id": "S5_adaptive_allocator", "mixed_cohorts": True, "roi_pct": 1}
        summary = {"budget_efficiency": {"cohort_metrics": [split], "metrics": [combined]}}
        core.write_json(path, core.signed(summary))
        result = self.project()
        self.assertEqual(result["strategies"], [split])
        self.assertEqual(result["strategy_totals"], [combined])
        core.write_json(path, summary)
        with self.assertRaisesRegex(ValueError, "SHA-256"):
            self.project()

    def test_uniform_ranking_and_stakes_stay_off_public_payload(self):
        self.set_snapshot(True)
        self.set_ticket()
        row=self.state["paper_tickets"][0]
        row["model_id"]="uniform_no_training_v1"
        row["allocation_reason"]="Do not show a horse-number order as a recommendation"
        view=self.project()
        public=view["races"][0]["portfolios"][0]
        self.assertEqual(public["forecast_status"],"withheld_uniform")
        self.assertEqual(public["marks"],[])
        self.assertEqual(public["tickets"],[])
        self.assertIsNone(public["allocation_reason"])
        self.assertEqual(self.state["paper_tickets"][0]["tickets"][0]["numbers"],[1])
        # A non-uniform model is not hidden merely because its first pick is #1.
        row.update(model_id="race_relative_calibrated_v4",model_role="shadow",
                   probabilities={"1":0.65,"2":0.35})
        self.assertEqual(self.project()["races"][0]["portfolios"][0]["marks"][0]["number"],1)
