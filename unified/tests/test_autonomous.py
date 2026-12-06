import datetime as dt
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from unified import autonomous as a, core as c, learning as ml
from unified.tests.test_learning import snapshot, result, ts


class AutonomousTests(unittest.TestCase):
    def test_strict_warmup_when_last_label_is_equal_to_capture(self):
        target=snapshot("target",500,480)
        cards=[snapshot(str(i),20+i*20,15+i*20) for i in range(a.WARMUP)]
        labs=[result(str(i),20+i*20,24+i*20,win=i%4+1) for i in range(a.WARMUP)]
        labs[-1]["captured_utc"]=ts(480)
        clock=lambda:c.stamp(ts(482))
        model,evidence=a.infer(target,(cards,labs),None,clock)
        self.assertIsNone(evidence)
        self.assertIsNone(model["shadow"])
        labs[-1]["captured_utc"]=ts(479)
        target=c.signed(target)
        model,evidence=a.infer(target,(cards,labs),None,clock)
        self.assertEqual(model["baseline"]["model_id"],a.UNIFORM)
        self.assertEqual(model["shadow"]["model_id"],a.CANDIDATE)
        self.assertEqual(evidence["training_count"],a.WARMUP)
        self.assertEqual(evidence["captured_utc"],c.iso(clock()))
        self.assertIsNone(a.infer(target,(cards,labs),None,lambda:c.stamp(ts(500)))[1])

    def test_bootstrap_filters_provisional_unknown_and_revised_start(self):
        s=lambda k,t=100: snapshot(k,t,t-5,"jra")
        def schedule(x,**kw):
            return dict(x,cancelled=False,status="scheduled",**kw)
        def r(k, *, t=100, final=True):
            x=result(k,t,t+40,"jra")
            return {**x,"paper":{} if final else None}
        cards=[s(k) for k in ("old","pending","revised","missed")]
        cards[-1]["pre_race_valid"]=False
        records=dict(snapshots=cards, schedule=[*(schedule(x) for x in cards),schedule(s("revised",130))],
            results=[r("old"),r("pending",final=False),r("revised"),r("missed"),r("orphan")])
        snaps,labels=a.bootstrap(records)
        self.assertEqual({x["race_id"] for x in snaps},{"old","pending"})
        self.assertEqual([x["race_id"] for x in labels],["old"])
        self.assertEqual(set(labels[0]),{"race_id","domain","captured_utc","scheduled_start_utc","finish"})
        with self.assertRaisesRegex(ValueError,"label-only"):
            a.infer(c.signed(s("target",300)),(snaps,[{**labels[0],"payouts":123}]),None,lambda:c.stamp(ts(299)))

    def test_prospective_gate_requires_all_scores_and_samples(self):
        records=[(dt.date(2026,1,1)+dt.timedelta(days=i%10),
                  {k:(1.,1.) for k in a.COMPARATORS}|{"candidate":(.8,.8)}) for i in range(300)]
        self.assertEqual(a._evaluate(records[:-1])["reason"],"insufficient_paired_races")
        self.assertEqual(a._evaluate(records)["decision"],"promoted")
        for ref in a.COMPARATORS:
            altered=[(d,p|{ref:(1.0,.8)}) for d,p in records]
            self.assertEqual(a._evaluate(altered)["decision"],"held")
        with self.assertRaisesRegex(ValueError,"non-finite"):
            a._vector({"1":float("nan"),"2":.4},{"1","2"})

    def test_frozen_model_stays_active_and_shadow_is_logistic(self):
        target=c.signed(snapshot("target",500,480,domain="jra"))
        cards=[snapshot(str(i),20+i*20,15+i*20,"jra") for i in range(a.WARMUP+1)]
        labs=[result(str(i),20+i*20,24+i*20,"jra",win=i%4+1) for i in range(a.WARMUP+1)]
        frozen,_=ml.live_training(target,cards,labs,frozen_at=c.stamp(ts(215)))
        report={"domains":{"jra":{"active_model":a.CANDIDATE,"promotion_utc":ts(215),
                                  "promotion_training_sha256":a._training_identity(frozen)}}}
        out,evidence=a.infer(target,(cards,labs),report,lambda:c.stamp(ts(481)))
        self.assertEqual(out["baseline"]["model_id"],a.CANDIDATE)
        self.assertEqual(out["baseline"]["training_count"],a.WARMUP)
        self.assertEqual(out["shadow"]["model_id"],a.LOGISTIC)
        self.assertEqual(evidence["training_count"],a.WARMUP+1)

    def test_frozen_manifest_survives_latest_schedule_revisions(self):
        target=c.signed(snapshot("target",500,480,domain="jra"))
        cards=[c.signed(snapshot(str(i),20+i*20,15+i*20,"jra")) for i in range(a.WARMUP)]
        labels=[c.signed({**result(str(i),20+i*20,24+i*20,"jra",win=i%4+1),"paper":{}})
                for i in range(a.WARMUP)]
        schedule=[{**s,"cancelled":False,"status":"scheduled"} for s in cards]
        state={"schedule":schedule,"snapshots":cards,"results":labels}
        activation=c.stamp(ts(215))
        boot=a.bootstrap(state,as_of=activation)
        manifest=a._training_manifest(boot,"jra")
        a._check_training_manifest(manifest)
        frozen,_=ml.live_training(target,*boot,frozen_at=activation)
        report={"domains":{"jra":{"active_model":a.CANDIDATE_V4,"promotion_utc":ts(215),
            "promotion_training_sha256":a._training_identity(frozen,a.CANDIDATE_V4),
            "activation_history":[{"training_manifest":manifest}]}}}

        # A later unconfirmed schedule removes one live training race, without
        # altering the original signed card/result or the activation promises.
        state={**state,"schedule":[*schedule,{**schedule[0],"status":"unconfirmed","captured_utc":ts(220)}]}
        live=a.bootstrap(state)
        self.assertEqual(len(live[1]),a.WARMUP-1)
        models,evidence=a.infer(target,live,report,lambda:c.stamp(ts(481)),registry=list(a.CHALLENGERS))
        self.assertEqual(models["baseline"]["model_id"],a.CANDIDATE_V4)
        self.assertEqual(models["baseline"]["training_count"],a.WARMUP)
        self.assertIsNone(models["shadow"])
        self.assertIsNone(evidence)

        broken=a.bootstrap({**state,"results":labels[1:]})
        with self.assertRaisesRegex(ValueError,"lost its frozen source receipts"):
            a.infer(target,broken,report,lambda:c.stamp(ts(481)),registry=list(a.CHALLENGERS))
