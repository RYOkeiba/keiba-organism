"""Offline regression tests; all mutable state lives in a temporary directory."""
import copy
import datetime as dt
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import integrity
import predictor
import evolver
import rollback

ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = json.loads((ROOT / "policy.json").read_text(encoding="utf-8"))

def signed(row):
    return dict(row, sha256=integrity.digest(row))

def policy():
    return dict(copy.deepcopy(TEMPLATE), generation=1, effective_after_date=None,
                weights=dict(frame=0, number=0, weight=0))

def race(i, date, winner=1):
    return dict(race_id=f"202205{i:06d}", date=date, grade="G1",
                horses=[dict(number=n, frame=n, weight=55+n, finish=1 if n==winner else 2,
                             final_win_odds=1.5*n) for n in (1,2)])

class IntegrityTests(unittest.TestCase):
    def test_alignment_and_orphans(self):
        r=dict(race_id="a",date="2022-01-01")
        p=signed(dict(r, generation=1))
        e=signed(dict(r,generation=1,prediction_sha256=p["sha256"]))
        orphan=signed(dict(race_id="b",date=r["date"],generation=1))
        report=integrity.inspect([r],[p,orphan],[e])
        self.assertEqual(report["aligned"],["a"])
        self.assertEqual(report["orphan_predictions"],["b"])
        self.assertEqual(len([p,orphan]),2)

    def test_hash_tampering(self):
        p=signed(dict(race_id="a",date="2022-01-01"))
        self.assertTrue(integrity.valid_hash(p))
        p["date"]="2022-01-02"
        self.assertFalse(integrity.valid_hash(p))

    def test_duplicate_exclusion(self):
        self.assertEqual(integrity.unique_index([{"race_id":"a"},{"race_id":"a"}]),{})

class OfflineTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        old=os.getcwd()
        os.chdir(self.temp.name)
        self.addCleanup(os.chdir,old)
        predictor.save(predictor.POLICY,policy())

    def test_cutoff_and_future(self):
        p=dict(policy(),generation=2,effective_after_date="2022-04-27",
               weights=dict(frame=0,number=0,weight=.05))
        g=signed(dict(kind="historical_generation_gate",decision="accepted",generation=1,
                      candidate_generation=2,training_end="2022-01-01",validation_start="2022-01-02",
                      validation_end="2022-04-27",training_count=101,validation_count=101,
                      candidate_weights=p["weights"]))
        predictor.save(predictor.POLICY,p)
        predictor.save(evolver.GATES,[g])
        predictor.save(predictor.DATA,[race(1,"2022-04-27"),race(2,"2022-04-28"),race(3,"9999-01-01")])
        predictor.main()
        rows=predictor.load(predictor.OUTPUT)
        self.assertEqual([r["generation"] for r in rows],[1,2])
        self.assertEqual(len(rows),2)
        self.assertTrue(all(set(h)==set(predictor.FEATURES) for r in rows for h in r["features"]))
        predictor.main()
        self.assertEqual(predictor.load(predictor.OUTPUT),rows)

    def test_outcomes_and_odds_do_not_change_inputs(self):
        a=race(1,"2022-01-01",1)
        b=race(1,"2022-01-01",2)
        b["horses"][0]["final_win_odds"]=999
        self.assertEqual(predictor.feature_rows(a["horses"]),predictor.feature_rows(b["horses"]))

    def test_gate_minimum(self):
        rules=policy()["promotion_gate"]
        self.assertGreaterEqual(rules["minimum_training_races"],101)
        self.assertGreaterEqual(rules["minimum_validation_races"],101)
        self.assertGreaterEqual(rules["minimum_log_loss_improvement"],.01)
        self.assertEqual(rules["maximum_brier_increase"],0)
        self.assertEqual(rules["maximum_temporal_leaks"],0)
        predictor.save(predictor.DATA,[race(1,"2022-01-01")])
        predictor.main()
        evolver.main()
        self.assertFalse(evolver.GATES.exists())

    def evidence(self):
        p=dict(policy(),generation=2,effective_after_date="2022-12-31")
        e=dict(decision="accepted",generation=2,policy_sha256=integrity.digest(p),
               training_count=101,validation_count=101,temporal_leaks=0,
               training_end="2022-06-01",validation_start="2022-06-02",
               validation_end="2022-12-31",baseline_loss=1.0,candidate_loss=.98,
               baseline_brier=.5,candidate_brier=.49)
        return p,e

    def test_checkpoint_rejects_bad_evidence(self):
        p,e=self.evidence()
        for changes in (dict(training_count=100),dict(validation_count=100),
                        dict(candidate_loss=.995),dict(candidate_brier=.51),
                        dict(temporal_leaks=1),dict(validation_start="2022-06-01")):
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                rollback.checkpoint(p,dict(e,**changes))
        self.assertFalse(rollback.SNAPSHOT.exists())

    def test_restore_preserves_ledgers(self):
        p,e=self.evidence()
        rollback.checkpoint(p,e)
        predictor.save(predictor.DATA,[race(1,"2022-01-01")])
        predictor.save(evolver.EVAL,[{"audit":"keep"}])
        before=[x.read_bytes() for x in (predictor.DATA,evolver.EVAL)]
        predictor.POLICY.write_text("{broken",encoding="utf-8")
        self.assertTrue(rollback.restore("json_error"))
        self.assertEqual(predictor.load(predictor.POLICY),p)
        self.assertEqual(before,[x.read_bytes() for x in (predictor.DATA,evolver.EVAL)])

    def test_corrupt_snapshot_refused(self):
        p,e=self.evidence()
        rollback.checkpoint(p,e)
        snapshot=rollback.read(rollback.SNAPSHOT)
        snapshot["policy"]["weights"]["frame"]=99
        rollback.atomic(rollback.SNAPSHOT,snapshot)
        before=predictor.POLICY.read_bytes()
        self.assertFalse(rollback.restore("hash_error"))
        self.assertEqual(before,predictor.POLICY.read_bytes())

if __name__=="__main__":
    unittest.main()
