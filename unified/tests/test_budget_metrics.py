from datetime import datetime,timedelta,timezone
import unittest

from unified.budget import ALLOCATION_VERSION, STRATEGIES
from unified.budget_metrics import evaluate_budget
from unified.paper_dashboard import budget_tables


def fixture(i,slot=0,payout=0,refund=0,stake=100,days=8,*,model="m1",allocation=None):
    start=datetime(2026,12,1,8,tzinfo=timezone.utc)+timedelta(days=i%days,minutes=i//days)
    ids={"domain":"nar","race_id":f"race-{i}","model_id":model,"model_role":"baseline",
         "strategy_id":STRATEGIES[slot],"scheduled_start_utc":start.isoformat()}
    ticket={**ids,"captured_utc":(start-timedelta(minutes=15)).isoformat(),
            "sha256":f"{i*10+slot:064x}","diagnostics":{"regime":"balanced",
              **({"allocation_version":allocation} if allocation is not None else {})}}
    settlement={**ids,"ticket_sha256":ticket["sha256"],"captured_utc":(start+timedelta(minutes=45)).isoformat(),
        "outcomes":[{"kind":"wide","stake_jpy":stake,"refund_jpy":refund,"payout_jpy":payout,"hits":int(payout>0),"tickets":1}] if stake else []}
    return ticket,settlement


def evaluate(xs):
    return evaluate_budget([x[0] for x in xs],[x[1] for x in xs])


def key(row):
    return (row["scope"],row["regime"],row["model_role"])==("nar","balanced","baseline")


class BudgetMetricsTest(unittest.TestCase):
    def test_torigami_return_and_cash(self):
        pairs=[fixture(0,payout=80,refund=30),fixture(1,payout=60,refund=20),
               fixture(2,stake=0),fixture(3,refund=100)]
        status=evaluate(pairs)
        row=next(r for r in status["metrics"] if key(r) and r["strategy_id"]==STRATEGIES[0])
        self.assertEqual((row["eligible_races"],row["at_risk_races"],row["torigami_races"],row["skip_rate_pct"]),(4,2,2,25))
        self.assertEqual(row["torigami_after_refund_races"],1)
        self.assertEqual((row["net_profit_jpy"],row["max_drawdown_jpy"]),( -10,20))
        self.assertIsNone(row["roi_ci95_pct"])
        self.assertIsNotNone(row["return_volatility"])

    def test_common_cohort_risk_order_and_ci(self):
        pairs=[fixture(i,s,payout=(180+i%3 if s==1 else 100+s+(i%3)*2))
               for i in range(32) for s in range(5)]
        status=evaluate(pairs)
        row=next(r for r in status["recommendations"] if key(r))
        self.assertEqual(row["best_strategy_id"],STRATEGIES[1])
        self.assertEqual(row["common_eligible_races"],32)
        self.assertEqual(row["status"],"supported_paper_leader")
        metric=next(r for r in status["metrics"] if key(r) and r["strategy_id"]==STRATEGIES[1])
        self.assertGreater(metric["roi_ci95_pct"]["lower"],75)
        sparse=next(r for r in evaluate(pairs[:100])["recommendations"] if key(r))
        self.assertEqual(sparse["status"],"insufficient_sample")

    def test_wrong_timing_and_result_revision_are_refused(self):
        t,s=fixture(0)
        with self.assertRaises(ValueError):
            evaluate([(t,{**s,"captured_utc":t["scheduled_start_utc"]})])
        with self.assertRaises(ValueError):
            evaluate([(t,{**s,"race_id":"not-matching"})])

    def test_cohorts_separate_old_s5_and_models_while_accounting_reconciles(self):
        pairs=[fixture(0,4,stake=0),fixture(1,4,stake=10_000,payout=12000,allocation=ALLOCATION_VERSION),
               fixture(2,4,stake=10000,model="m2",allocation=ALLOCATION_VERSION)]
        report=evaluate(pairs)
        is_s5=lambda r:key(r) and r["strategy_id"]==STRATEGIES[4]
        rows={(r["model_id"],r["allocation_version"]):r for r in report["cohort_metrics"] if is_s5(r)}
        self.assertEqual(set(rows),{("m1","legacy"),("m1",ALLOCATION_VERSION),("m2",ALLOCATION_VERSION)})
        self.assertEqual((rows["m1","legacy"]["skip_rate_pct"],rows["m1",ALLOCATION_VERSION]["skip_rate_pct"]),(100,0))
        total=next(r for r in report["metrics"] if is_s5(r))
        for name in ["eligible_races","stake_jpy","refund_jpy","payout_jpy","net_profit_jpy"]:
            self.assertEqual(total[name],sum(r[name] for r in rows.values()))
        self.assertTrue(total["mixed_cohorts"])
        self.assertIsNone(total["roi_ci95_pct"])
        src=[]
        budget_tables(src,report)
        rendered="\n".join(src)
        self.assertIn("| モデルID | 配分版 |",rendered)
        self.assertIn("| m1 | legacy | S5_adaptive_allocator | 0 | 100.0%",rendered)
        self.assertIn("| m1 | full_budget_v2 | S5_adaptive_allocator | 1 | 0.0%",rendered)

    def test_inference_cannot_pool_mixed_cohorts_to_meet_sample_gate(self):
        pairs=[fixture(i,s,payout=(180+i%3 if s==1 else 100+s+(i%3)*2),
                       allocation=ALLOCATION_VERSION if i>=16 else None)
               for i in range(32) for s in range(5)]
        report=evaluate(pairs)
        overall=next(r for r in report["recommendations"] if key(r))
        self.assertEqual((overall["status"],overall["ranking"],overall["best_strategy_id"]),
                         ("mixed_cohorts",[],None))
        specific=[r for r in report["cohort_recommendations"] if key(r)]
        self.assertEqual(len(specific),2)
        self.assertEqual([r["common_eligible_races"] for r in specific],[16,16])
        self.assertTrue(all(r["status"]=="insufficient_sample" for r in specific))
