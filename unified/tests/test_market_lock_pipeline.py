from datetime import timedelta
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from unified import core, paper_publish, pipeline
from unified.tests.test_paper_flow import RUNNERS
from unified.tests.test_pipeline import START, Provider, race


class ActualOddsProvider(Provider):
    __name__ = "unified.jra"

    def snapshot_live(self, fetch, task, *, odds_sink, odds_diagnostics_sink):
        quotes = {str(r["number"]):"2.5" for r in RUNNERS}
        odds_sink(quotes)
        odds_diagnostics_sink({"active":len(quotes),"accepted":len(quotes),
                               "missing":0,"unrecognized":0,"duplicate":0,"reason":"complete"})
        return RUNNERS


class MarketLocks(unittest.TestCase):
    def test_independent_capture_and_exact_audit(self):
        at=START-timedelta(minutes=20)
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            source={"jra":ActualOddsProvider([race("jra")]),"nar":Provider([race("nar",key="nar-1")])}
            def run(mode, now):
                self.assertTrue(pipeline.transaction(root,mode,source,None,lambda:now,raise_errors=True))
            run("plan",at)
            with patch("unified.autonomous.infer",return_value=({"baseline":None,"shadow":None},None)):
                run("capture",at)
                run("capture",at+timedelta(minutes=1))
            state=core.inspect(root)
            self.assertEqual(len(state["market_locks"]),1)
            self.assertFalse(state["paper_tickets"],"no S/model lock is required")
            row=state["market_locks"][0]
            odds=state["pre_race_win_odds"][0]
            snapshot=next(s for s in state["snapshots"] if s["sha256"]==row["snapshot_sha256"])
            self.assertEqual(row["odds_sha256"],odds["sha256"])
            self.assertEqual(core.market_lock(snapshot,odds,at),row)
            self.assertIsNone(core.market_lock(snapshot,odds,START-timedelta(seconds=45)))
            self.assertIsNone(core.market_lock(snapshot,odds,at-timedelta(seconds=1)))
            path=core.partition(root,row,"market_locks")
            forged={k:v for k,v in row.items() if k!="sha256"}
            forged["odds_sha256"]="0"*64
            core.atomic(path,(core.canonical(core.signed(forged))+"\n").encode())
            with self.assertRaisesRegex(ValueError,"market lock"):
                core.inspect(root)
            core.atomic(path,b"")
            self.assertFalse(core.inspect(root)["market_locks"],"odds alone never imply live")

    def test_publish_guard_rejects_late_market_receipt(self):
        path="unified/data/jra/2026-12/market_locks.jsonl"
        record=core.signed({"scheduled_start_utc":core.iso(START),
                            "captured_utc":core.iso(START-timedelta(minutes=12))})
        def git(action,*args):
            if action=="diff":
                return (path+"\0").encode()
            return (core.canonical(record)+"\n").encode()
        with patch.object(paper_publish,"git",side_effect=git),patch.object(
                 paper_publish.subprocess,"run") as old:
            old.return_value.returncode=128
            with patch.object(core,"now",return_value=START-timedelta(seconds=30)):
                paper_publish.main()
            with patch.object(core,"now",return_value=START-timedelta(seconds=15)):
                with self.assertRaisesRegex(ValueError,"near or past"):
                    paper_publish.main()
