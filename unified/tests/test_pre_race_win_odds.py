import datetime as dt
import unittest

from unified import core as c, jra, nar
from unified.pre_race_win_odds import all_active_quotes, inspect_active_quotes, pre_start_record, quote


class QuoteDiagnosticsTests(unittest.TestCase):
    def test_bounded_distinct_reason_without_disclosing_weights_or_text(self):
        for observed, reason in [
            ([(1,"2.0")],"missing_quote"),
            ([(1,"unsupported"),(2,"4.0")],"unrecognized_quote"),
            ([(1,"2.0"),(1,"3.0"),(2,"4.0")],"duplicate_quote"),
        ]:
            quotes, diag=inspect_active_quotes([1,2],observed)
            self.assertIsNone(quotes)
            self.assertEqual(diag["reason"],reason)
            self.assertEqual(set(diag),{"reason","active","accepted","missing","unrecognized","duplicate"})
        quotes,diag=inspect_active_quotes([1,2],[(1,"2.0 (2番人気)"),(2,"4.0")])
        self.assertEqual(quotes,{"1":"2.0","2":"4.0"})
        self.assertEqual(diag["accepted"],2)
from unified.tests.test_jra_source import DAY, Fetch
from unified.tests.test_nar_source import NarSourceTests


class PreRaceWinOddsTests(unittest.TestCase):
    def test_exact_quote_parser_and_complete_field(self):
        self.assertEqual(quote("１０．２ (１人気)"),"10.2")
        for raw in ("55.0 kg", "   ", "確定 3.0", "3.0～4.6", "取消", "0.9", "払戻 230円"):
            self.assertIsNone(quote(raw))
        self.assertEqual(all_active_quotes([1,3],[(1,"2.0"),(2,"取消"),(3,"4.0")]),{"1":"2.0","3":"4.0"})
        self.assertIsNone(all_active_quotes([1,2],[(1,"2.0")]))
        self.assertIsNone(all_active_quotes([1,2],[(1,"2.0"),(1,"3.0"),(2,"4.0")]))

    def test_both_official_card_fixtures_isolate_odds_from_features(self):
        fetch=Fetch()
        row=next(r for r in jra.plan(fetch,[DAY]) if r["race_number"]==1)
        got=[]
        runners=jra.snapshot(fetch,row,odds_sink=got.append)
        self.assertEqual(got,[{"1":"99.0","2":"99.0"}])
        self.assertTrue(all("odds" not in str(r) for r in runners))
        fixture=NarSourceTests();fixture.setUp()
        got=[]
        runners=nar.snapshot(fixture.fetch,fixture.rows[0],odds_sink=got.append)
        self.assertEqual(got,[{"1":"10.2","2":"10.2"}])
        self.assertTrue(all("odds" not in str(r) for r in runners))

    def test_jra_card_accepts_official_ban_ninki_label_for_complete_field(self):
        # JRA renders labels such as 27.7(9番人気), not only the older 9人気 form.
        class JraOfficialLabelFetch(Fetch):
            def __call__(self, url):
                value = super().__call__(url)
                return value.replace('99.0</div>', '27.7(9番人気)</div>')

        fetch = JraOfficialLabelFetch()
        race = next(r for r in jra.plan(fetch, [DAY]) if r["race_number"] == 1)
        got = []
        runners = jra.snapshot(fetch, race, odds_sink=got.append)
        self.assertEqual(got, [{"1": "27.7", "2": "27.7"}])
        self.assertTrue(all("odds" not in str(row) for row in runners))
        self.assertEqual(quote("２７．７（９ 番人気）"), "27.7")
        self.assertIsNone(quote("確定 27.7(9番人気)"))
        self.assertIsNone(quote("27.7(9番人気) 払戻"))

    def test_source_availability_and_ordering(self):
        at=dt.datetime(2026,12,6,6,tzinfo=c.UTC)
        race={"domain":"jra","race_id":"race123","scheduled_start_utc":c.iso(at),
              "pre_race_snapshot_window":[c.iso(at-dt.timedelta(minutes=35)),c.iso(at-dt.timedelta(minutes=5))]}
        seen=at-dt.timedelta(minutes=20)
        snapshot=c.signed({"domain":"jra","race_id":"race123","scheduled_start_utc":c.iso(at),
                           "captured_utc":c.iso(seen+dt.timedelta(seconds=1)),"pre_race_valid":True,"runners":[{"number":1},{"number":2}]})
        quotes={"1":"2.0","2":"4.0"}
        self.assertEqual(pre_start_record(race,snapshot,seen,quotes)["win_odds"],quotes)
        self.assertIsNone(pre_start_record(race,snapshot,at,quotes))
        self.assertIsNone(pre_start_record(race,snapshot,at-dt.timedelta(hours=1),quotes))
        self.assertIsNone(pre_start_record(race,snapshot,seen,{"1":"2.0"}))


class S6IntegrationTests(unittest.TestCase):
    def test_dispatch_locks_settles_and_keeps_quotes_out_of_model(self):
        import tempfile
        from pathlib import Path
        from unittest.mock import patch
        from unified import pipeline
        from unified.pre_race_win_odds import PARTITION, STRATEGY
        from unified.tests.test_pipeline import START, Provider, race
        from unified.tests.test_paper_flow import RUNNERS, FINISH, EVIDENCE
        from unified.budget_metrics import evaluate_budget
        from unified.dashboard_data import build_dashboard_data

        before=START-dt.timedelta(minutes=20)
        after=START+dt.timedelta(minutes=35)
        class StagedProvider(Provider):
            __name__="unified.jra"
            def snapshot_live(self, fetch, task, *, odds_sink, odds_diagnostics_sink):
                values, status=inspect_active_quotes(range(1,6),enumerate(
                    ["2.0","4.0","4.0","8.0","8.0"],1))
                odds_sink(values)
                odds_diagnostics_sink(status)
                return RUNNERS
        j=StagedProvider([race("jra")])
        n=Provider([race("nar",key="nar-1")])
        n.runners=RUNNERS
        sources={"jra":j,"nar":n}
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            def run(phase, at):
                self.assertTrue(pipeline.transaction(root,phase,sources,None,lambda:at,raise_errors=True))
            run("plan",before)
            def predict(snapshot,*a,**k):
                self.assertNotIn("odds",str(snapshot))
                return {"baseline":{"model_id":"fake","training_count":12,
                                    "probabilities":dict(zip(map(str,range(1,6)),[.4,.25,.16,.11,.08]))},
                        "shadow":None},None
            with patch("unified.autonomous.infer",side_effect=predict):
                run("capture",before)
            state=c.inspect(root)
            self.assertEqual(len(state[PARTITION]),1)
            locks=[r for r in state["paper_tickets"] if r.get("strategy_id")==STRATEGY]
            self.assertEqual(len(locks),1)
            row=locks[0]
            self.assertEqual(row["odds_sha256"],state[PARTITION][0]["sha256"])
            self.assertEqual(sum(t["stake_jpy"] for t in row["tickets"]),10000)
            capture=next(r for r in c.read_rows(root/pipeline.CAPTURE_STATUS) if r["domain"]=="jra")
            self.assertEqual(capture["s6"]["reason"],"locked")
            self.assertEqual(capture["s6"]["accepted"],5)
            self.assertEqual(capture["s6"]["locked_roles"],["baseline"])
            self.assertEqual(capture["s6"]["quote_read_utc"],c.iso(before))
            stakes=[t["stake_jpy"] for t in row["tickets"]]
            self.assertTrue(all(v%100==0 and v>0 for v in stakes))
            self.assertGreater(stakes[0],stakes[1])
            for provider in sources.values():
                provider.result=lambda _f,_r:{"finish":FINISH,"paper":EVIDENCE}
            run("settle",after)
            state=c.inspect(root)
            settle=next(r for r in state["paper_settlements"] if r.get("strategy_id")==STRATEGY)
            self.assertEqual(settle["outcomes"][0]["payout_jpy"],250*(stakes[0]//100))
            self.assertEqual(settle["outcomes"][0]["refund_jpy"],stakes[4])
            report=evaluate_budget(state["paper_tickets"],state["paper_settlements"])
            metric=next(r for r in report["metrics"] if r["strategy_id"]==STRATEGY and r["scope"]=="jra")
            self.assertEqual(metric["eligible_races"],1)
            payload=build_dashboard_data(root,state=state)
            self.assertTrue(any(p["strategy_id"]==STRATEGY and p["settlement"]
                               for r in payload["races"] for p in r["portfolios"]))
