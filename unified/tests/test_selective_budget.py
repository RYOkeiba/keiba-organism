import datetime as dt
import tempfile
import unittest
from collections import defaultdict
from pathlib import Path

from unified import budget, core as c, paper, pipeline
from unified.tests.test_pipeline import Provider, race
from unified.tests.test_paper_flow import EVIDENCE, FINISH, RUNNERS


def probs(*p):
    return {str(i): v for i,v in enumerate(p,1)}


def amounts(x):
    out=defaultdict(int)
    for ticket in x["tickets"]:
        out[ticket["kind"]]+=ticket["stake_jpy"]
    return dict(out)


class SelectiveBudgetTests(unittest.TestCase):
    def test_pure_math_matches_approved_ratios_and_exact_wide_pairs(self):
        p=probs(.07,.60,.10,.15,.08)
        portfolio=budget.recommend(p,allocation_version=budget.SELECTIVE_VERSION)
        s1,s2,s3,s4,s5=[portfolio["strategies"][name] for name in budget.STRATEGIES]
        self.assertEqual(amounts(s1),{"win":2000,"place":3000,"quinella":2000,"wide":3000})
        self.assertEqual(amounts(s4),{"win":2000,"place":4000,"wide":4000})
        self.assertEqual([x for x in s4["tickets"] if x["kind"]=="wide"],[
            {"kind":"wide","numbers":[2,4],"stake_jpy":3000},
            {"kind":"wide","numbers":[2,3],"stake_jpy":1000}])
        self.assertEqual(amounts(s5),{"win":5000,"quinella":3000,"place":2000})
        all_old=budget.recommend(p)["strategies"]
        self.assertEqual((s2,s3),tuple(all_old[s] for s in budget.STRATEGIES[1:3]))
        for p,r,k in [
            (probs(.20,.20,.20,.20,.20),"uniform_or_flat",{"place":6000,"wide":3000,"win":1000}),
            (probs(.28,.20,.18,.12,.12,.10),"high_entropy",{"wide":8000,"quinella":2000}),
            (probs(.40,.32,.16,.08,.04),"balanced",{"wide":6000,"quinella":4000}),
        ]:
            select=budget.recommend(p,allocation_version=budget.SELECTIVE_VERSION)
            self.assertEqual(select["diagnostics"]["regime"],r)
            self.assertEqual(amounts(select["strategies"][budget.STRATEGIES[4]]),k)

    def test_selective_seal_preserves_complete_s2_s3_receipt_hashes_not_just_amounts(self):
        when=budget.SELECTIVE_FROM_UTC
        self.assertEqual(when.astimezone(c.JST).strftime("%H:%M"),"18:20")
        row=c.task(race("jra",start=when+dt.timedelta(minutes=25)))
        snap=c.signed(c.snapshot_record(row,when-dt.timedelta(seconds=4),RUNNERS))
        args=(snap,"same-forecast","shadow",probs(.6,.15,.1,.08,.07),10,when)
        old=paper.budget_locks(*args)
        new=paper.budget_locks(*args,allocation_version=budget.SELECTIVE_VERSION)
        self.assertEqual(new[1:3],old[1:3])
        self.assertEqual([x["diagnostics"]["allocation_version"] for x in new],[
            budget.SELECTIVE_VERSION,budget.ALLOCATION_VERSION,budget.ALLOCATION_VERSION,
            budget.SELECTIVE_VERSION,budget.SELECTIVE_VERSION])
        self.assertNotEqual(new[0]["sha256"],old[0]["sha256"])
        with self.assertRaisesRegex(ValueError,"predates authorized activation"):
            paper.budget_locks(*args[:-1],when-dt.timedelta(microseconds=1),allocation_version=budget.SELECTIVE_VERSION)
        self.assertEqual(budget.live_allocation_version(when-dt.timedelta(microseconds=1)),budget.ALLOCATION_VERSION)
        self.assertEqual(budget.live_allocation_version(when),budget.SELECTIVE_VERSION)

    def test_live_transition_retains_old_bytes_and_rejects_partial_selective_cohort(self):
        t=tempfile.TemporaryDirectory();self.addCleanup(t.cleanup)
        root=Path(t.name)
        cutoff=budget.SELECTIVE_FROM_UTC
        first=cutoff+dt.timedelta(minutes=21)
        second=cutoff+dt.timedelta(minutes=61)
        src={"jra":Provider([race("jra",start=first,key="before"),race("jra",start=second,key="after")]),
             "nar":Provider([])}
        src["jra"].runners=RUNNERS
        src["jra"].result=lambda _f,_r:{"finish":FINISH,"paper":EVIDENCE}
        def tick(stage,at):
            return pipeline.transaction(root,stage,src,None,lambda:at,raise_errors=True)
        before=cutoff-dt.timedelta(minutes=1)
        tick("plan",before);tick("capture",before)
        path=next(root.glob("data/jra/*/paper_tickets.jsonl"))
        prior=path.read_bytes()
        old=c.inspect(root)["paper_tickets"]
        self.assertEqual(len(old),6)
        self.assertEqual({row["diagnostics"]["allocation_version"] for row in old if "diagnostics" in row},
                         {budget.ALLOCATION_VERSION})
        tick("capture",cutoff+dt.timedelta(minutes=20))
        self.assertTrue(path.read_bytes().startswith(prior))
        new=[x for x in c.inspect(root)["paper_tickets"] if x["race_id"]=="after"]
        self.assertEqual(len(new),6)
        v3=[x for x in new if x.get("diagnostics",{}).get("allocation_version")==budget.SELECTIVE_VERSION]
        self.assertEqual({x["strategy_id"] for x in v3},budget.SELECTIVE_STRATEGIES)
        tick("settle",second+dt.timedelta(minutes=35))
        aud=c.inspect(root)
        self.assertEqual(len(aud["paper_settlements"]),12)
        row=v3[0]; fixed=next(x for x in new if "strategy_id" not in x)
        snap=next(x for x in aud["snapshots"] if x["sha256"]==fixed["snapshot_sha256"])
        v2=paper.budget_locks(snap,row["model_id"],row["model_role"],row["probabilities"],row["training_count"],
                             c.stamp(row["captured_utc"]))[0]
        raw=path.read_text()
        changed=[v2 if x["sha256"]==row["sha256"] else x for x in aud["paper_tickets"]]
        path.write_text("".join(c.canonical(x)+"\n" for x in changed))
        with self.assertRaisesRegex(ValueError,"Changed or forged paper allocation"):
            c.inspect(root)
        path.write_text(raw)
        self.assertEqual(len(c.inspect(root)["paper_settlements"]),12)
