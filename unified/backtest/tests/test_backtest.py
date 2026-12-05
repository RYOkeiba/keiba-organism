import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from unified.backtest.core_bt import (check_lockbox, validate_input_record, holm_adjust,
    race_day_block_bootstrap, diagnostic_verdict, LockboxError, LeakError, find_forbidden)
from unified.backtest.evaluator import evaluate_domain

def rec(day="2026-12-04", **kw):
    r={"domain":"nar","venue_code":"20","race_number":1,"race_id":"nar-x-01","grade":"unclassified",
       "surface":"dirt","distance":1400,"scheduled_start_utc":"2026-12-04T05:30:00+00:00",
       "scheduled_start_jst":f"{day}T14:30:00+09:00",
       "runners":[{"number":1,"frame":1,"weight_carried":56.0,"horse_weight":500,"horse_weight_diff":0,"horse_id":"h1","jockey_id":"j1","trainer_id":"t1"},
                  {"number":2,"frame":2,"weight_carried":54.0,"horse_weight":480,"horse_weight_diff":2,"horse_id":"h2","jockey_id":"j2","trainer_id":"t2"}],
       "backtest_only":True,"pre_race_valid":False}
    r.update(kw); return r

class LockboxTests(unittest.TestCase):
    def test_cutoff_inclusive(self): self.assertEqual(str(check_lockbox(rec())), "2026-12-04")
    def test_rejects_2026_12_05(self):
        with self.assertRaises(LockboxError): check_lockbox(rec(day="2026-12-05"))
    def test_rejects_2027(self):
        with self.assertRaises(LockboxError): validate_input_record(rec(day="2027-01-01", scheduled_start_jst="2027-01-01T14:30:00+09:00"))
class ExclusionTests(unittest.TestCase):
    def test_obstacle(self): self.assertEqual(validate_input_record(rec(surface="obstacle")), "obstacle_excluded")
    def test_banei_venue(self): self.assertEqual(validate_input_record(rec(venue_code="03")), "banei_excluded")
    def test_forbidden_runner_field(self):
        r=rec(); r["runners"][0]["final_odds"]=3.2
        with self.assertRaises(LeakError): validate_input_record(r)
    def test_forbidden_scan(self): self.assertTrue(find_forbidden({"a":{"finish_order":1}}))
    def test_nan_not_coerced(self):
        r=rec(); r["runners"][0]["weight_carried"]=float("nan")
        self.assertEqual(validate_input_record(r), "nonfinite_runner_field")
    def test_missing_runners(self): self.assertEqual(validate_input_record(rec(runners=[])), "missing_runners")
class StatsTests(unittest.TestCase):
    def test_holm_monotone_and_bounds(self):
        adj=holm_adjust([0.01,0.04,0.03]); self.assertTrue(all(0<=x<=1 for x in adj)); self.assertGreaterEqual(adj[0],0.01)
    def test_holm_single(self): self.assertAlmostEqual(holm_adjust([0.03])[0],0.03)
    def test_bootstrap_requires_1000(self):
        with self.assertRaises(ValueError): race_day_block_bootstrap([("2026-12-01",-0.1,-0.1)], reps=999)
    def test_bootstrap_negative_delta_upper(self):
        data=[(f"2026-11-{d:02d}",-0.2,-0.1) for d in range(1,21) for _ in range(5)]
        up_ll,up_br,p_ll,p_br=race_day_block_bootstrap(data, reps=1000, seed=1)
        self.assertLess(up_ll,0); self.assertLess(p_ll,0.05)
    def test_verdict_requires_300_and_all(self):
        self.assertFalse(diagnostic_verdict(299,-0.1,-0.1,-0.05,-0.05,0.01,0.01))
        self.assertTrue(diagnostic_verdict(300,-0.1,-0.1,-0.05,-0.05,0.01,0.01))
        self.assertFalse(diagnostic_verdict(300,-0.1,-0.1,0.01,-0.05,0.01,0.01))
class EvaluatorTests(unittest.TestCase):
    def test_lockbox_excluded_in_evaluator(self):
        records=[rec(day="2026-12-05", scheduled_start_jst="2026-12-05T14:30:00+09:00", race_id="bad")]
        out=evaluate_domain(records, {"bad":{"winner":1,"places":{1:1,2:2}}}, min_train_races=50)
        self.assertEqual(out["excluded"].get("lockbox_rejected"),1); self.assertEqual(out["usable_races"],0)
    def test_synthetic_walk_forward_runs(self):
        records=[]; labels={}
        import datetime as dt
        base=dt.date(2026,10,1)
        for i in range(80):
            day=base+dt.timedelta(days=i//4)
            r=rec(day=day.isoformat(), race_id=f"r{i}", scheduled_start_jst=f"{day}T14:30:00+09:00",
                  scheduled_start_utc=f"{day}T05:30:00+00:00")
            r["runners"]=[{**x, "number":n+1, "frame":n//2+1, "horse_id":f"h{n}", "jockey_id":f"j{n}", "trainer_id":f"t{n}"} for n,x in enumerate(r["runners"]*3)]
            records.append(r); labels[f"r{i}"]={"winner":1,"places":{n+1:n+1 for n in range(6)}}
        out=evaluate_domain(records, labels, min_train_races=20, test_days_per_fold=5)
        self.assertGreater(out["models"]["logistic_regression"]["eval_races"],0)
        self.assertIsNotNone(out["models"]["hist_gradient_boosting"]["log_loss"])
if __name__=="__main__": unittest.main()
