import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from unified import autonomous, core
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

    def test_plan_day_attestation_counts_cancellations_and_uses_jst(self):
        self.plan["races"].append({
            **self.race,"domain":"nar","venue_code":"31","race_id":"cancelled",
            "scheduled_start_utc":"2026-12-05T15:30:00+00:00","cancelled":True})
        view=self.project()
        self.assertEqual(view["operations"]["schedule_day_counts"],{"2026-12-06":{"jra":1,"nar":1}})
        self.assertEqual(view["operations"]["coverage"]["day_close"]["counts"],
                         view["operations"]["schedule_day_counts"])
        self.assertNotIn("coverage",self.plan)
        self.assertEqual([r["status"] for r in view["races"] if r["race_id"]=="cancelled"],["cancelled"])

    def test_official_finish_attestation_requires_winner_and_post_start_result_hash(self):
        row = {**self.version,"captured_utc":"2026-12-06T00:40:00+00:00",
               "sha256":"b"*64,"finish":[{"number":1,"place":1}]}
        for replacement, expected in (
            ({},True),({"sha256":None},False),({"finish":[]},False),
            ({"captured_utc":"2026-12-06T00:20:00+00:00"},False),
        ):
            self.state["results"]=[row | replacement]
            self.assertIs(self.project()["races"][0]["official_finish_confirmed"],expected)

    def test_kairi_data_exports_observed_counts_and_no_live_predictions(self):
        row = self.project()["kairi_research"]
        self.assertEqual(row["domain"], "jra")
        self.assertEqual(row["status"], "waiting_for_verified_pre_race_odds")
        self.assertEqual(row["signed_quote_races"], 0)
        self.assertEqual(row["paired_races"], 0)
        self.assertFalse(row["live_predictions"])
        self.assertFalse(row["production_promotion"])
        self.assertNotIn("scores", row)

    def test_kairi_collection_projects_only_signed_safe_counts(self):
        p = self.root / "kairi_data/status.json"
        p.parent.mkdir()
        self.assertIsNone(self.project()["kairi_research"]["collection"])
        row = core.signed({"domain":"jra","created_utc":self.start,"collection":{
            "status":"partial","known":{"official_fan_vote":2,"retirement_notice_review":0,
            "race_change_notice_review":True,"unexpected":90},"added":2,"errors":["private error"]},
            "intake":{"private":True}})
        p.write_text(json.dumps(row),encoding="utf-8")
        self.assertEqual(self.project()["kairi_research"]["collection"], {
            "created_utc":self.start,"status":"partial","known":{
            "official_fan_vote":2,"retirement_notice_review":0},"added":2})
        row["collection"]["known"]["official_fan_vote"] = 50
        p.write_text(json.dumps(row),encoding="utf-8")
        self.assertIsNone(self.project()["kairi_research"]["collection"])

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

    def test_public_finance_excludes_uniform_even_if_internal_summary_has_it(self):
        self.set_snapshot(True)
        self.set_ticket()
        baseline=self.state["paper_tickets"][0]
        baseline["model_id"]="uniform_no_training_v1"
        shadow=baseline | {"sha256":"f"*64,"model_role":"shadow","model_id":"race_relative_calibrated_v4",
                           "probabilities":{"1":0.8,"2":0.2}}
        self.state["paper_tickets"].append(shadow)
        outcome={"kind":"win","stake_jpy":100,"refund_jpy":0,"payout_jpy":300,"hits":1}
        self.state["paper_settlements"]=[
            {**self.version,"ticket_sha256":row["sha256"],"captured_utc":"2026-12-06T01:05:00+00:00",
             "result_sha256":"e"*64,"sha256":code*64,"outcomes":[outcome | {"payout_jpy":amount}]}
            for row,code,amount in [(baseline,"a",1200),(shadow,"b",300)]]
        core.write_json(self.root/"ledger/paper_roi_summary.json",core.signed(
            {"budget_efficiency":{"metrics":[{"model_id":"uniform_no_training_v1","net_profit_jpy":1100}]}}))
        view=self.project()
        actual=view["races"][0]["portfolios"]
        self.assertEqual([x["model_id"] for x in actual],["race_relative_calibrated_v4"])
        self.assertEqual(actual[0]["marks"][0]["number"],1)
        public_total=next(x for x in view["fixed100"] if x["scope"]=="total")
        self.assertEqual((public_total["model_role"],public_total["net_profit_jpy"]),("shadow",200))
        points=next(x["points"] for x in view["analytics"] if x["scope"]=="total")
        self.assertEqual(points[-1]["equity_jpy"],200)
        self.assertNotIn("uniform_no_training_v1",json.dumps(view))
        self.assertEqual(len(self.state["paper_settlements"]),2)
        self.assertEqual(self.state["paper_tickets"][0]["tickets"][0]["numbers"],[1])

    def test_generation_counts_only_verified_production_activations_by_domain(self):
        self.assertNotIn("generation", self.project()["models"]["jra"])
        state = {"domains": {
            "jra": {"active_model": autonomous.UNIFORM, "activation_history": [],
                    "candidate_model": autonomous.CANDIDATE_V4},
            "nar": {"active_model": autonomous.CANDIDATE_V4, "activation_history": [
                {"model": autonomous.CANDIDATE}, {"model": autonomous.CANDIDATE_V4}]},
        }}
        with patch.object(autonomous, "previous", return_value=state):
            models = self.project()["models"]
        self.assertEqual(models["jra"]["generation"], 1)
        self.assertIsNone(models["jra"]["active_model"])
        self.assertEqual(models["nar"]["generation"], 3)
        self.assertNotIn("activation_history", models["nar"])

    def test_equal_probabilities_of_any_model_are_not_a_public_ranking(self):
        self.set_snapshot(True)
        self.set_ticket()
        self.state["paper_tickets"][0]["probabilities"]={"1":0.5,"2":0.5}
        self.assertEqual(self.project()["races"][0]["portfolios"],[])
        self.assertEqual(self.project()["operations"]["captured_races"],1)

    def test_calendar_card_projects_only_verified_race_links_and_roster_fields(self):
        url = "https://www.jra.go.jp/JRADB/accessD.html?CNAME=pw01dde0107202604010120261206/47"
        self.race.update(race_id="202607040101", scheduled_start_jst="2026-12-06T09:30:00+09:00",
                         card_url=url, result_url="https://not-jra.example/secret")
        view = self.project()["races"][0]
        self.assertEqual(view["card_url"], url)
        self.assertNotIn("result_url", view)
        self.race["card_url"] = url.replace("20261206", "20261205")
        self.assertNotIn("card_url", self.project()["races"][0])
        self.version["race_id"] = self.race["race_id"]
        self.set_snapshot(True)
        self.state["snapshots"][0]["runners"][0].update(
            horse_name="テスト馬", horse_weight=484, weight_carried=56, horse_id="not-shown")
        shown = self.project()["races"][0]["runners"][0]
        self.assertEqual(shown, {"number": 1, "frame": 2, "horse_name": "テスト馬",
                                 "horse_weight": 484, "weight_carried": 56})
