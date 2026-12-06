import datetime as dt
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from urllib.error import HTTPError

from unified import core as c, jra, nar, pipeline as p, scheduler_health as sh
from unified.source import SourceError
from unified.tests.test_jra_source import DAY, Fetch as JraFetch, card_url
from unified.tests.test_nar_source import dispatch, index, meeting, runner
from unified.tests.test_pipeline import START, Provider, race

MIN=dt.timedelta(minutes=1)
RUNNERS=[{"number":1,"frame":1,"horse_name":"One","weight_carried":55},
         {"number":2,"frame":2,"horse_name":"Two","weight_carried":56}]


class CapturePriorityTest(unittest.TestCase):
    def setUp(self):
        folder=tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root=Path(folder.name)
        self.jra=Provider([race("jra",key="jra1",start=START+MIN)])
        self.nar=Provider([race("nar",key="nar1",venue="31"),race("nar",key="nar2",venue="31",start=START+MIN),
                           race("nar",key="nar3",venue="32",start=START+2*MIN)])
        for source in self.jra,self.nar:
            source.runners=RUNNERS
        self.sources={"jra":self.jra,"nar":self.nar}

    def run_phase(self,phase,at,**kwargs):
        return p.transaction(self.root,phase,self.sources,None,lambda:at,raise_errors=True,**kwargs)

    def test_blocks_only_rate_limited_venue_and_push_precedes_any_result_or_training(self):
        self.run_phase("plan",START-3*60*MIN)
        actual=[]
        def snapshot(fetch,row):
            actual.append(row["race_id"])
            if row["venue_code"]=="31":
                raise HTTPError("https://www.keiba.go.jp/fixture",429,"fixture",None,None)
            return RUNNERS
        self.nar.snapshot=snapshot
        self.jra.snapshot=snapshot
        def no_results(*args):
            self.fail("capture attempted results")
        self.jra.result=self.nar.result=no_results
        old_view=(self.root/p.PAPER_MD).read_bytes()
        with patch.object(p.autonomous,"refresh",side_effect=AssertionError("capture trained")):
            self.assertTrue(self.run_phase("capture",START-12*MIN))
        self.assertEqual(actual,["nar1","jra1","nar3"])
        self.assertEqual((self.root/p.PAPER_MD).read_bytes(),old_view)
        self.assertEqual(c.all_rows(self.root,"results"),[])
        tickets=c.all_rows(self.root,"paper_tickets")
        self.assertEqual({t["race_id"] for t in tickets},{"jra1","nar3"})
        self.assertEqual(len(tickets),12)
        self.assertEqual([r["type"] for r in c.read_rows(self.root/c.INCIDENTS)],["http_429"])
        self.assertTrue(p.due(self.root,START-12*MIN,phase="settle"))
        self.jra.result=Provider.result.__get__(self.jra)
        self.nar.result=Provider.result.__get__(self.nar)
        with patch.object(p.autonomous,"refresh",side_effect=ValueError("simulated late learning failure")):
            with self.assertRaisesRegex(ValueError,"simulated late"):
                self.run_phase("settle",START+38*MIN)
        self.assertEqual(c.all_rows(self.root,"paper_tickets"),tickets)

    def test_capture_view_exposes_marks_before_failing_settlement(self):
        self.nar.rows=[]
        self.run_phase("plan",START-3*60*MIN)
        with patch.object(p.autonomous,"infer",return_value=({"shadow":{
            "model_id":"fixture_nonuniform","training_count":10,
            "probabilities":{"1":0.6,"2":0.4},
        }},None)):
            self.run_phase("capture",START-12*MIN)
        summary=(self.root/p.PAPER_SUMMARY).read_bytes()
        old_view=(self.root/"docs/dashboard_data.json").read_bytes()
        with patch.object(p,"operate",side_effect=AssertionError("publication must not settle or train")):
            self.run_phase("capture-view",START-12*MIN)
            published=(self.root/"docs/dashboard_data.json").read_bytes()
            self.run_phase("capture-view",START-11*MIN)
        self.assertNotEqual(old_view,published)
        self.assertEqual(published,(self.root/"docs/dashboard_data.json").read_bytes())
        self.assertEqual(summary,(self.root/p.PAPER_SUMMARY).read_bytes())
        card=next(r for r in json.loads(published)["races"] if r["race_id"]=="jra1")
        self.assertEqual((card["status"],card["portfolios"][0]["marks"][0]["number"]),("locked",1))
        self.assertEqual(c.all_rows(self.root,"results"),[])
        with patch.object(p.autonomous,"refresh",side_effect=ValueError("late settlement failed")):
            with self.assertRaisesRegex(ValueError,"late settlement failed"):
                self.run_phase("settle",START+38*MIN)
        self.assertEqual(published,(self.root/"docs/dashboard_data.json").read_bytes())

    def test_retry_incomplete_race_before_deadline(self):
        self.nar.rows=[]
        self.run_phase("plan",START-3*60*MIN)
        self.jra.runners=[dict(RUNNERS[0],horse_name=" "),RUNNERS[1]]
        self.run_phase("capture",START-28*MIN)
        self.assertEqual(c.all_rows(self.root,"snapshots"),[])
        self.assertTrue(p.due(self.root,START-13*MIN,phase="capture"))
        self.jra.runners=RUNNERS
        self.run_phase("capture",START-13*MIN)
        self.assertEqual([r["status"] for r in c.read_rows(self.root/p.CAPTURE_STATUS)],
                         ["captured_incomplete","captured_with_tickets"])
        self.assertEqual(len(c.all_rows(self.root,"snapshots")),1)

    def test_live_adapters_reject_empty_horse_names(self):
        class Blank(JraFetch):
            def __call__(self,url):
                text=super().__call__(url)
                return text.replace(">馬</a>",">　</a>") if url.endswith(card_url(1)) else text
        jf=Blank()
        with self.assertRaisesRegex(SourceError,"horse_name"):
            jra.snapshot(jf,jra.plan(jf,[DAY])[0])
        card='<h4>2026年12月5日（土） 高　知　第1競走 11:00発走</h4><table><tbody>'+runner(1,1,56,"490 (+2)")+runner(2,None,54,"")+"</tbody></table>"
        nf=dispatch({"TodayRaceInfoTop":index(),"RaceList":meeting(),"DebaTable":card.replace(">horse1</a>",">　</a>")})
        with self.assertRaisesRegex(SourceError,"horse_name"):
            nar.snapshot(nf,nar.plan(nf,[DAY])[0])

    def test_overlap_is_advisory_recheck_survives_due_or_failed_peer(self):
        now=START-dt.timedelta(seconds=4)
        route={"source":"manual_dispatch","allowed":True}
        row={"event":"schedule","path":sh.RUNNER,"head_branch":"main","run_attempt":1,
             "run_number":16,"id":540,"status":"in_progress","created_at":c.iso(now-MIN)}
        self.assertEqual(sh.overlap_peer(route,[row],now,17),540)
        self.assertIsNone(sh.overlap_peer(route,[row|{"created_at":c.iso(now-7*MIN)}],now,17))
        self.assertIsNone(sh.overlap_peer(route,[row|{"status":"completed","conclusion":"failure"}],now,17))
        self.nar.rows=[]
        self.run_phase("plan",START-3*60*MIN)
        self.assertTrue(p.due(self.root,START-28*MIN,phase="capture")) # Peer present, but never skip due.
        self.run_phase("capture",START-28*MIN)
        self.assertFalse(p.due(self.root,START-27*MIN,phase="capture"))
        self.assertTrue(p.due(self.root,START-27*MIN,phase="settle")) # refresh if peer failed post-push.
        self.run_phase("settle",START-27*MIN)
        self.assertFalse(p.due(self.root,START-27*MIN,phase="settle"))

    def test_workflow_orders_capture_push_before_settle(self):
        yml=(Path(__file__).resolve().parents[2]/".github/workflows/unified_runner.yml").read_text()
        a,b,view,cidx=[yml.index(x) for x in ("pipeline capture","persist.sh capture","persist.sh capture-view","pipeline settle")]
        self.assertLess(a,b)
        self.assertLess(b,view)
        self.assertLess(view,cidx)
        self.assertIn("cache: pip",yml)
        self.assertIn("Publish changed partitions and both research monitors",yml)


    def test_combined_preflight_distinguishes_due_capture_view_and_settlement(self):
        self.nar.rows=[]
        self.run_phase("plan",START-3*60*MIN)
        self.assertEqual(p.due_phases(self.root,START-28*MIN),{"capture":True,"settle":True,"view":False})
        self.run_phase("capture",START-28*MIN)
        self.assertEqual(p.due_phases(self.root,START-27*MIN),{"capture":False,"settle":True,"view":True})
        self.run_phase("capture-view",START-26*MIN)
        self.assertFalse(p.due_phases(self.root,START-25*MIN)["view"])
        self.assertTrue(p.due_phases(self.root,START+40*MIN)["settle"])

    def test_jst_rollover_publishes_planned_races_without_capture_or_settlement(self):
        previous=dt.datetime(2026,12,6,14,59,tzinfo=c.UTC)
        rollover=previous+MIN
        self.jra.rows=[]
        self.nar.rows=[race("nar",key="tomorrow",venue="32",start=rollover+600*MIN)]
        def future_plan(fetch,dates):
            rows=Provider.plan(self.nar,fetch,dates)
            rows.coverage={d.isoformat():"published" if d==rollover.astimezone(c.JST).date() else "no_meeting" for d in dates}
            return rows
        self.nar.plan=future_plan
        with patch.object(c,"now",return_value=previous):
            self.run_phase("plan",previous)
        before=c.read_json(self.root/p.public_predictions.FEED)
        self.assertEqual(before["date"],"2026-12-06")
        self.assertFalse(p.due_phases(self.root,previous)["view"])
        due=p.due_phases(self.root,rollover)
        self.assertTrue(due["view"])
        self.assertFalse(due["capture"])
        summary=(self.root/p.PAPER_SUMMARY).read_bytes()
        with patch.object(c,"now",return_value=rollover), patch.object(p,"operate",side_effect=AssertionError("no capture, settlement, or training")):
            self.run_phase("capture-view",rollover)
        after=c.read_json(self.root/p.public_predictions.FEED)
        self.assertEqual(after["date"],"2026-12-07")
        self.assertEqual(len(after["races"]),1)
        row=after["races"][0]
        self.assertIn("tomorrow",row["id"])
        self.assertIsNone(row["prediction"])
        self.assertEqual(row["finish"],[])
        self.assertEqual((self.root/p.PAPER_SUMMARY).read_bytes(),summary)
        self.assertFalse(p.due_phases(self.root,rollover+MIN)["view"])

    def test_jst_rollover_does_not_publish_unknown_empty_day(self):
        at=dt.datetime(2026,12,7,0,tzinfo=c.JST)
        prior={"date":"2026-12-06","races":[]}
        c.write_json(self.root/p.public_predictions.FEED,prior)
        self.assertFalse(p.public_rollover_due(self.root,{"races":[]},at))
        unconfirmed={**race("nar",start=at+600*MIN),"status":"unconfirmed"}
        self.assertFalse(p.public_rollover_due(self.root,{"races":[unconfirmed]},at))
        confirmed={"races":[],"coverage":{g:{"2026-12-07":"no_meeting"} for g in c.DOMAINS}}
        self.assertTrue(p.public_rollover_due(self.root,confirmed,at))
        c.write_json(self.root/p.public_predictions.FEED,{"date":"2026-12-08","races":[]})
        self.assertFalse(p.public_rollover_due(self.root,confirmed,at))

    def test_old_result_retry_is_hourly_without_delaying_fresh_results(self):
        race={"result_fetch_after":c.iso(START+30*MIN)}
        recent=START+35*MIN
        old=START+5*60*MIN
        self.assertEqual(c.stamp(p.result_retry_at(race,recent,2)),recent+2*MIN)
        self.assertEqual(c.stamp(p.result_retry_at(race,recent,25)),recent+25*MIN)
        self.assertEqual(c.stamp(p.result_retry_at(race,old,2)),old+60*MIN)
        self.assertEqual(c.stamp(p.result_retry_at(race,old,25)),old+60*MIN)
