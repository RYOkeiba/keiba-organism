import datetime as dt
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from unified import core as c, pipeline, public_predictions, result_preview
from unified.tests.test_paper_flow import EVIDENCE, FINISH, RUNNERS
from unified.tests.test_pipeline import Provider, race

START = dt.datetime(2026, 12, 7, 1, 35, tzinfo=c.UTC)
EARLY = START + dt.timedelta(minutes=12)
FORMAL = START + dt.timedelta(minutes=30)


class ResultPreviewTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.provider = Provider([race("nar", start=START, key="nar-live-1")])
        self.provider.runners = RUNNERS
        self.sources = {"jra": Provider([]), "nar": self.provider}
        self.calls = 0
        self.answer = {"finish": FINISH, "paper": EVIDENCE}
        def get(_fetch, _race):
            self.calls += 1
            return self.answer
        self.provider.result = get
        self.run_at("plan", START - dt.timedelta(hours=1))
        self.run_at("capture", START - dt.timedelta(minutes=20))

    def run_at(self, stage, tick):
        with patch.object(c, "now", return_value=tick):
            return pipeline.transaction(self.root,stage,self.sources,None,lambda:tick,raise_errors=True)

    def test_fast_once_feed_only_then_formal_settlement(self):
        pre = EARLY - dt.timedelta(seconds=1)
        self.run_at("settle", pre)
        self.assertFalse(result_preview.due(self.root,c.validated_plan(self.root),[],pre))
        self.assertEqual(self.calls, 0)
        self.assertTrue(pipeline.due(self.root,EARLY,phase="settle"))
        self.run_at("settle", EARLY)
        self.assertEqual(self.calls, 1)
        preview=c.read_json(self.root/result_preview.CACHE)
        self.assertEqual(preview["rows"][0]["status"],"verified")
        self.assertNotIn("amount_jpy", repr(preview))
        live=c.read_json(self.root/public_predictions.FEED)
        archive=self.root/public_predictions.ARCHIVE/"2026-12-07.json"
        self.assertEqual([x["number"] for x in live["races"][0]["finish"]],[1,2,3])
        self.assertEqual(c.read_json(archive)["races"][0]["finish"],[])
        self.assertEqual(c.all_rows(self.root,"results"),[])
        self.assertEqual(c.all_rows(self.root,"paper_settlements"),[])
        self.run_at("settle", EARLY + dt.timedelta(minutes=2))
        self.assertEqual(self.calls, 1)
        self.run_at("settle", FORMAL)
        self.assertEqual(self.calls, 2)
        self.assertEqual(len(c.inspect(self.root)["results"]),1)
        self.assertTrue(c.all_rows(self.root,"paper_settlements"))
        self.assertEqual(len(c.read_json(archive)["races"][0]["finish"]),3)

    def test_partial_or_inconsistent_data_never_becomes_fast_result(self):
        cases=({"finish":FINISH}, {"finish":FINISH,"paper":{"payouts":{}}},
               {"finish":[{**r,"place":(2 if r["number"]==1 else 1 if r["number"]==2 else r["place"])}
                           for r in FINISH], "paper":EVIDENCE})
        for answer in cases:
            with self.subTest(answer=answer):
                path=self.root/result_preview.CACHE
                path.unlink(missing_ok=True)
                self.answer=answer
                self.run_at("settle", EARLY)
                self.assertEqual(c.read_json(self.root/public_predictions.FEED)["races"][0]["finish"],[])
                self.assertNotEqual(c.read_json(path)["rows"][0]["status"],"verified")
                self.assertEqual(c.all_rows(self.root,"results"),[])

    def test_preview_cannot_attach_to_shifted_or_cancelled_race(self):
        self.run_at("settle", EARLY)
        plan=c.validated_plan(self.root)
        for changes in ({"cancelled":True},{"status":"unconfirmed"},
                        {"scheduled_start_utc":c.iso(START+dt.timedelta(minutes=20))}):
            shifted={"races":[plan["races"][0]|changes]}
            self.assertEqual(result_preview.visible(self.root,shifted,EARLY),{})

    def test_throttled_official_venue_does_not_poll_other_race_in_same_run(self):
        self.provider.rows.append(race("nar", start=START+dt.timedelta(minutes=1),key="nar-live-2"))
        self.run_at("plan", START-dt.timedelta(minutes=50))
        from urllib.error import HTTPError
        def throttle(_fetch, _race):
            self.calls+=1
            raise HTTPError("https://www.keiba.go.jp/",429,"limited",{},None)
        self.provider.result=throttle
        self.run_at("settle", EARLY+dt.timedelta(minutes=2))
        rows=c.read_json(self.root/result_preview.CACHE)["rows"]
        self.assertEqual(self.calls,1)
        self.assertEqual([r["status"] for r in rows],["source_error"])
        self.assertEqual(c.all_rows(self.root,"results"),[])
