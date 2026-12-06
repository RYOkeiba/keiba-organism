import datetime as dt
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from unified import core as c, paper, pipeline
from unified.learning import evaluate
from unified.tests.test_pipeline import START, Provider, race

RUNNERS=[{"number":n,"frame":n,"weight_carried":54+n,"horse_name":f"競走馬{n}"} for n in range(1,6)]
FINISH=[{"number":n,"place":n} for n in range(1,5)]
EVIDENCE={
    "payouts":{k:[{"numbers":numbers,"amount_jpy":amt} for numbers,amt in v] for k,v in {
      "win":[([1],250)],"place":[([1],120),([2],150),([3],180)],"quinella":[([1,2],750)],
      "wide":[([1,2],200),([1,3],300),([2,3],400)],"trio":[([1,2,3],800)]}.items()},
    "refunds":{k:[5] for k in paper.KINDS},"void_types":[]}


class PaperWorld(unittest.TestCase):
    def setUp(self):
        t=tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.root=Path(t.name)
        self.sources={"jra":Provider([race("jra")]),"nar":Provider([race("nar",key="nar-1")])}
        for provider in self.sources.values():
            provider.runners=RUNNERS
        self.before=START-dt.timedelta(minutes=20)
        self.after=START+dt.timedelta(minutes=35)

    def run_at(self,stage,at):
        return pipeline.transaction(self.root,stage,self.sources,None,lambda:at,raise_errors=True)

    def test_entire_paper_flow_pending_refund_roi_and_idempotence(self):
        self.run_at("plan",self.before)
        self.run_at("run",self.before)
        all_tickets=c.all_rows(self.root,"paper_tickets")
        tickets=[t for t in all_tickets if "strategy_id" not in t]
        self.assertEqual(len(tickets),2)
        self.assertEqual(len(all_tickets),12)
        self.assertEqual([r["number"] for r in tickets[0]["marks"]],[1,2,3,4,5])
        self.assertEqual(sum(r["stake_jpy"] for r in tickets[0]["tickets"]),1000)
        for provider in self.sources.values():
            provider.finish=FINISH
        self.run_at("run",self.after)
        self.assertEqual(c.all_rows(self.root,"paper_settlements"),[])
        for provider in self.sources.values():
            provider.result=lambda _f,_r:{"finish":FINISH,"paper":EVIDENCE}
        self.run_at("run",self.after+dt.timedelta(minutes=30))
        state=c.inspect(self.root)
        self.assertEqual(len(state["results"]),2)
        self.assertEqual(len(c.all_rows(self.root,"results")),4)
        self.assertEqual(len(state["paper_settlements"]),12)
        self.assertTrue(all(set(row)==set(paper.LABEL_FIELDS) for row in state["result_labels"]))
        fixed=next(s for s in state["paper_settlements"] if "strategy_id" not in s)
        trio=next(x for x in fixed["outcomes"] if x["kind"]=="trio")
        self.assertEqual((trio["stake_jpy"],trio["payout_jpy"],trio["refund_jpy"],trio["hits"]),(300,800,100,1))
        summary=paper.summary(state["paper_tickets"],state["paper_settlements"])
        pair=next(row for row in summary if row["cohort"]=="paired")
        self.assertEqual(pair["eligible_races"],0)
        row=next(x for x in summary if (x["cohort"],x["scope"],x["kind"])==("baseline_only","total","trio"))
        self.assertEqual(row["roi_pct"],300)
        budget=__import__("unified.budget_metrics",fromlist=["evaluate_budget"]).evaluate_budget(
            all_tickets,state["paper_settlements"])
        b=next(m for m in budget["metrics"] if (m["scope"],m["regime"],m["model_role"],m["strategy_id"])==
               ("total","all","baseline","S5_adaptive_allocator"))
        self.assertEqual((b["eligible_races"],b["bet_races"],b["roi_pct"]),(2,2,85.0))
        self.assertTrue((self.root/"docs/unified_tips_roi.html").exists())
        self.assertIn("精算済みの仮想買い目はまだありません。",(self.root/"UNIFIED_TIPS_ROI.md").read_text())
        self.assertNotIn("◎1 競走馬1",(self.root/"UNIFIED_TIPS_ROI.md").read_text())
        saved=state["paper_settlements"]
        self.run_at("run",self.after+dt.timedelta(minutes=50))
        self.assertEqual(c.inspect(self.root)["paper_settlements"],saved)

    def test_legacy_zero_stake_lock_is_preserved_and_settles(self):
        orig=paper.budget_locks
        with patch.object(paper,"budget_locks",side_effect=lambda *a,**kw:
                          orig(*a,**({"allocation_version":None}|kw))):
            self.run_at("plan",self.before)
            self.run_at("run",self.before)
        old=c.all_rows(self.root,"paper_tickets")
        legacy=[row for row in old if row.get("strategy_id")=="S5_adaptive_allocator"]
        self.assertEqual(len(legacy),2)
        self.assertTrue(all(not row["tickets"] and row["unspent_cash_jpy"]==10_000 for row in legacy))
        for provider in self.sources.values():
            provider.result=lambda _f,_r:{"finish":FINISH,"paper":EVIDENCE}
        self.run_at("run",self.after)
        self.assertEqual(c.inspect(self.root)["paper_tickets"],old)
        old_s5=[s for s in c.inspect(self.root)["paper_settlements"]
                if s.get("strategy_id")=="S5_adaptive_allocator"]
        self.assertEqual([s["outcomes"] for s in old_s5],[[],[]])

    def test_missed_race_and_infinite_probability_cannot_lock(self):
        self.run_at("plan",self.before)
        self.run_at("run",START)
        self.assertEqual(c.all_rows(self.root,"paper_tickets"),[])
        self.assertTrue(all(r["pre_race_valid"] is False for r in c.all_rows(self.root,"snapshots")))
        task=c.task(race("jra"))
        good=c.signed(c.snapshot_record(task,self.before,RUNNERS))
        self.assertIsNone(paper.lock(good,"mock","baseline",{},0,START))
        with self.assertRaises(ValueError):
            paper.lock(good,"mock","baseline",{str(n):float("nan") for n in range(1,6)},0,self.before)

    def test_explicit_void_returns_stake_and_labels_do_not_train(self):
        self.run_at("plan",self.before)
        self.run_at("run",self.before)
        for domain,provider in self.sources.items():
            provider.rows=[dict(provider.rows[0],cancelled=True,status="cancelled")]
        self.run_at("plan",self.before+dt.timedelta(minutes=1))
        self.run_at("run",self.after)
        state=c.inspect(self.root)
        self.assertEqual(state["result_labels"],[])
        self.assertTrue(all(x["stake_jpy"]==x["refund_jpy"] and not x["payout_jpy"]
                       for s in state["paper_settlements"] for x in s["outcomes"]))

    def test_missing_settlement_recovers_only_missing_sha_without_requery(self):
        self.run_at("plan",self.before)
        self.run_at("run",self.before)
        for provider in self.sources.values():
            provider.result=lambda _f,_r:{"finish":FINISH,"paper":EVIDENCE}
        self.run_at("settle",self.after)
        original=c.inspect(self.root)
        target=next(r for r in original["paper_settlements"] if r["domain"]=="nar")
        path=c.partition(self.root,target,"paper_settlements")
        prefix=b"".join(line for line in path.read_bytes().splitlines(keepends=True)
                        if c.decode(line)["sha256"]!=target["sha256"])
        path.write_bytes(prefix)  # Simulate an incomplete journal in this temporary fixture.
        plan=c.validated_plan(self.root)
        plan.pop("sha256")
        plan.update(races=[],retained_pending=[])
        c.write_json(self.root/c.PLAN,c.signed(plan))
        for provider in self.sources.values():
            provider.result=lambda *_:self.fail("recovery must use signed official evidence already stored")
        self.assertTrue(pipeline.due(self.root,self.after,phase="settle"))
        self.run_at("settle",self.after)
        actual=c.inspect(self.root)
        self.assertEqual(actual["paper_tickets"],original["paper_tickets"])
        self.assertEqual(actual["results"],original["results"])
        self.assertEqual({r["sha256"] for r in actual["paper_settlements"]},
                         {r["sha256"] for r in original["paper_settlements"]})
        self.assertTrue(path.read_bytes().startswith(prefix))
        repaired=path.read_bytes()
        self.assertFalse(pipeline.due(self.root,self.after,phase="settle"))
        self.run_at("settle",self.after)
        self.assertEqual(path.read_bytes(),repaired)

    def test_missing_settlement_never_borrows_future_or_different_start_evidence(self):
        task=c.task(race("jra"))
        t=c.base_record(task,self.before)|{"sha256":"test-ticket"}
        result=c.base_record(task,self.after)|{"paper":EVIDENCE}
        state={"paper_tickets":[t],"paper_settlements":[],"results":[result]}
        self.assertEqual(pipeline.missing_paper_settlements(state,self.before),[])
        self.assertEqual(pipeline.missing_paper_settlements(state,self.after),[(t,result)])
        moved={**result,"scheduled_start_utc":c.iso(START+dt.timedelta(minutes=2))}
        self.assertEqual(pipeline.missing_paper_settlements({**state,"results":[moved]},self.after),[])

    def test_error_does_not_publish_results_or_change_monitor(self):
        self.run_at("plan",self.before)
        self.run_at("run",self.before)
        prior=(self.root/"UNIFIED_TIPS_ROI.md").read_bytes()
        self.sources["nar"].result=lambda _f,_r:{"finish":FINISH,"paper":{"misspecified":True}}
        with self.assertRaisesRegex(ValueError,"Unrecognized settlement"):
            self.run_at("run",self.after)
        self.assertEqual((self.root/"UNIFIED_TIPS_ROI.md").read_bytes(),prior)
        self.assertEqual(c.all_rows(self.root,"results"),[])
        self.assertTrue((self.root/c.INCIDENTS).exists())

    def test_offline_label_consumers_reject_paper(self):
        row={"domain":"JRA","race_id":"fixture","scheduled_start_utc":c.iso(START),
             "captured_utc":c.iso(self.after),"finish":FINISH,"paper":EVIDENCE}
        with self.assertRaisesRegex(ValueError,"label-only"):
            evaluate([], [row])

    def test_paired_cohort_keeps_both_models_distinct(self):
        self.run_at("plan",self.before)
        p={str(n):0.2 for n in range(1,6)}
        with patch("unified.autonomous.infer",return_value=({
            "baseline":{"model_id":"base","training_count":50,"probabilities":p},
            "shadow":{"model_id":"candidate","training_count":50,"probabilities":p}},None)):
            self.run_at("run",self.before)
        for prov in self.sources.values():
            prov.result=lambda _f,_r:{"finish":FINISH,"paper":EVIDENCE}
        self.run_at("run",self.after)
        state=c.inspect(self.root)
        rows=paper.summary(state["paper_tickets"],state["paper_settlements"])
        rows=[r for r in rows if r["cohort"]=="paired" and r["scope"]=="total" and r["kind"]=="win"]
        self.assertEqual({(r["model_role"],r["eligible_races"]) for r in rows},{("baseline",2),("shadow",2)})

    def test_phase1_prefix_and_same_forecast_are_preserved(self):
        self.run_at("plan",self.before)
        later=START+dt.timedelta(minutes=18)
        self.sources["jra"].rows.append(race("jra",start=later,key="later"))
        self.run_at("plan",self.before)
        self.run_at("run",self.before)
        path=self.root/"data/jra/2026-12/paper_tickets.jsonl"
        prior=path.read_bytes()
        target=self.before+dt.timedelta(minutes=4)
        self.run_at("run",target)
        self.assertTrue(path.read_bytes().startswith(prior))
        rows=[r for r in c.inspect(self.root)["paper_tickets"] if r["race_id"]=="later"]
        self.assertEqual(len(rows),6)
        same=[(r["snapshot_sha256"],r["captured_utc"],r["marks"]) for r in rows]
        self.assertTrue(all(x==same[0] for x in same))
