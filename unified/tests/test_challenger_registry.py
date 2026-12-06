import datetime as dt
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from unified import autonomous as a, core as c, learning as ml


NOW=dt.datetime(2026,12,6,12,tzinfo=dt.timezone.utc)
MODEL=a.CANDIDATE_V4
CHOICES=[a.CANDIDATE,MODEL]
REF=[.30,.25,.25,.20]
NEW=[.40,.25,.20,.15]


def assessment(n=300,days=10):
    base={k:{"log_loss":{"delta":-.02,"upper":-.01},"brier":{"delta":-.02,"upper":-.01}} for k in a.COMPARATORS}
    return {"decision":"promoted","paired_races":n,"jst_days":days,"comparisons":base}


def card(key="fixture",cutoff=NOW):
    return {"key":("JRA",key),"start":cutoff+dt.timedelta(minutes=10),"cutoff":cutoff,
            "features":[{"frame":1} for _ in range(4)],"features_v4":[{"z":0.} for _ in range(4)],
            "runners":[{"number":i} for i in range(1,5)],"label_available_utc":cutoff+dt.timedelta(minutes=40)}


class RegistryTests(unittest.TestCase):
    def test_registry_order_and_only_newer_trial(self):
        self.assertEqual(a._registry(CHOICES),tuple(CHOICES))
        for bad in ([],CHOICES[::-1],[MODEL,MODEL],["unknown"]):
            with self.assertRaisesRegex(ValueError,"registry"):
                a._registry(bad)
        self.assertEqual(a._next_challenger(CHOICES,a.UNIFORM),MODEL)
        self.assertEqual(a._next_challenger(CHOICES,a.CANDIDATE),MODEL)
        self.assertIsNone(a._next_challenger(CHOICES,MODEL))

    def test_v3_validation_compatible_and_v4_activated_without_rewriting(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d); (root/"ledger").mkdir()
            def promoted(model):
                return {"active_model":model,"promotion_utc":"2026-12-06T09:00:00+00:00",
                        "promotion_training_sha256":"a"*64,"promotion_evidence":assessment()}
            old=promoted(a.CANDIDATE)
            other={"active_model":a.UNIFORM,"promotion_utc":None,"promotion_training_sha256":None,
                   "promotion_evidence":None}
            c.write_json(root/a.REPORT,c.signed({"schema_version":1,"domains":{"jra":old,"nar":other}}))
            self.assertEqual(a.previous(root)["domains"]["jra"],old)
            new=promoted(MODEL)|{"promotion_utc":c.iso(NOW)}
            hist=a._activation_history(old)+[{"model":MODEL,"prior_model":a.CANDIDATE,"promoted_utc":c.iso(NOW),
                                            "training_sha256":new["promotion_training_sha256"],"evidence":new["promotion_evidence"]}]
            new["activation_history"]=hist
            other["activation_history"]=[]
            body={"schema_version":2,"domains":{"jra":new,"nar":other}}
            c.write_json(root/a.REPORT,c.signed(body))
            self.assertEqual(a.previous(root)["domains"]["jra"]["activation_history"],hist)
            hist[-1]["evidence"]=assessment(n=299)
            new["promotion_evidence"]=hist[-1]["evidence"]
            c.write_json(root/a.REPORT,c.signed(body))
            with self.assertRaisesRegex(ValueError,"activation history"):
                a.previous(root)

    def test_v4_forecast_compares_frozen_v3_then_monitor_never_retests_self(self):
        target=card(cutoff=NOW)
        train=[(card(str(i),NOW-dt.timedelta(days=i+1)),1) for i in range(10)]
        earlier=c.iso(NOW-dt.timedelta(hours=3))
        state=lambda model:{"domains":{"jra":{"active_model":model,"promotion_utc":earlier,
                     "promotion_training_sha256":a._training_identity(train,model)}}}
        row={"domain":"jra","race_id":"fixture","scheduled_start_utc":c.iso(target["start"]),"sha256":"z"}
        with patch.object(ml,"live_training",return_value=(train,target)), \
             patch.object(a,"_fit_registered",side_effect=lambda m,*_: (REF,NEW if m==MODEL else REF)), \
             patch.object(a,"_fit",return_value=(REF,NEW)):
            models,r=a.infer(row,([],[]),state(a.CANDIDATE),lambda:NOW,registry=CHOICES)
            self.assertEqual((models["baseline"]["model_id"],models["shadow"]["model_id"]),(a.CANDIDATE,MODEL))
            self.assertEqual((r["trial_mode"],r["epoch_utc"]),("challenger",earlier))
            self.assertEqual(r["vectors"]["candidate"],models["shadow"]["probabilities"])
            models,r=a.infer(row,([],[]),state(MODEL),lambda:NOW,registry=CHOICES)
            self.assertEqual((models["baseline"]["model_id"],models["shadow"]["model_id"]),(MODEL,a.LOGISTIC))
            self.assertEqual(r["trial_mode"],"active_monitor")
            self.assertEqual(r["vectors"]["candidate"],r["vectors"]["active"])
            state_bad=state(MODEL)
            state_bad["domains"]["jra"]["promotion_training_sha256"]="0"*64
            with self.assertRaisesRegex(ValueError,"frozen fold"):
                a.infer(row,([],[]),state_bad,lambda:NOW,registry=CHOICES)

    def test_new_evidence_requires_epoch_and_sealed_full_field(self):
        at=c.iso(NOW-dt.timedelta(minutes=1)); start=c.iso(NOW+dt.timedelta(minutes=8))
        snap=c.signed({"domain":"jra","race_id":"fixture","scheduled_start_utc":start,
                         "captured_utc":at,"runners":card()["runners"],"pre_race_valid":True})
        v=c.race_version(snap)
        pdf=lambda x:dict(zip(("1","2","3","4"),x,strict=True))
        uniform=pdf([.25]*4)
        row=c.signed({k:snap[k] for k in ("domain","race_id","scheduled_start_utc")}|{
            "captured_utc":c.iso(NOW),"snapshot_sha256":snap["sha256"],"candidate_model":MODEL,
            "active_model":a.UNIFORM,"trial_mode":"challenger","epoch_utc":None,
            "training_count":10,"training_feature_sha256":"a"*64,
            "vectors":{"active":uniform,"uniform":uniform,"logistic":pdf(REF),"candidate":pdf(NEW)}})
        mk=lambda m,p:{"model_id":m,"snapshot_sha256":snap["sha256"],"captured_utc":row["captured_utc"],
                       "marks":[{"number":i,"probability":p[str(i)]} for i in range(1,5)]}
        fi={(v,"baseline"):mk(a.UNIFORM,uniform),(v,"shadow"):mk(MODEL,pdf(NEW))}
        po={(v,"baseline"):uniform,(v,"shadow"):pdf(NEW)}
        self.assertEqual(a._validate_forecast(row,NOW,{snap["sha256"]:snap},fi,po,{})[-1],"challenger")
        with self.assertRaisesRegex(ValueError,"full sealed"):
            a._validate_forecast(row,NOW,{snap["sha256"]:snap},fi,dict(po)|{(v,"shadow"):pdf(REF)},{})
        with self.assertRaisesRegex(ValueError,"orphaned"):
            a._validate_forecast(dict(row,epoch_utc=at),NOW,{snap["sha256"]:snap},fi,po,{})

    def test_digest_preserves_v3_and_commits_v4_publication(self):
        row=card()
        old=(row,1)
        change=({**row,"label_available_utc":row["label_available_utc"]+dt.timedelta(seconds=1)},1)
        self.assertEqual(a._training_identity([old]),a._training_identity([change]))
        self.assertNotEqual(a._training_identity([old],MODEL),a._training_identity([change],MODEL))

    def test_drift_needs_two_disjoint_windows_and_never_rolls_back(self):
        rows=[]
        for i in range(20):
            day=(NOW+dt.timedelta(days=i)).date()
            for j in range(10):
                rows.append((NOW,(i,j),day,{"active":(.8,.8),"logistic":(.6,.6)}))
        self.assertEqual(a._drift(rows[:-1])["status"],"insufficient_drift_data")
        drift=a._drift(rows)
        self.assertEqual(drift["status"],"operator_review_required")
        self.assertFalse(drift["auto_rollback"])
        self.assertGreater(drift["windows"][0]["first_day"],drift["windows"][1]["last_day"])

    def test_first_sufficient_trial_window_is_stable_after_new_results(self):
        rows=[]
        for i in range(300):
            at=NOW+dt.timedelta(hours=i)
            day=(NOW+dt.timedelta(days=i//30)).date()
            rows.append((at,(i,),day,{k:(1.,1.) for k in a.COMPARATORS}|{"candidate":(.8,.8)}))
        a1=a._trial_window(rows)
        a2=a._trial_window(rows+[(NOW+dt.timedelta(days=16),(300,),NOW.date(),
                                  {k:(1.,1.) for k in a.COMPARATORS}|{"candidate":(5.,5.)})])
        self.assertEqual(a1["decision"],"promoted")
        self.assertEqual({k:v for k,v in a2.items() if k!="available_pairs"},
                         {k:v for k,v in a1.items() if k!="available_pairs"})


    def test_refresh_activates_v4_against_verified_v3_incumbent(self):
        previous_utc=c.iso(NOW-dt.timedelta(days=40))
        def old_domain(active):
            return {"active_model":active,"promotion_utc":previous_utc if active!=a.UNIFORM else None,
                    "promotion_training_sha256":"a"*64 if active!=a.UNIFORM else None,
                    "promotion_evidence": assessment() if active!=a.UNIFORM else None}
        test_cards=[]
        results={}
        forecasts=[]
        state={"paper_tickets":[],"schedule":[],"snapshots":[],"results":[]}
        for i in range(301):
            raw=card(str(i),NOW-dt.timedelta(days=18-i//30, seconds=30-i%30))
            outcome={"publication":raw["label_available_utc"],"start":raw["start"],"places":{1:1}}
            raw["domain"]="jra"
            key=raw["key"]
            results[key]=[outcome]
            test_cards.append(raw)
            forecasts.append({"domain":"jra","card":raw,"sha256":f"{i+1000:064x}","vectors":{
                "active":[.25]*4,"uniform":[.25]*4,"logistic":REF,"candidate":NEW}})
            identity={"domain":"jra","race_id":str(i),"scheduled_start_utc":c.iso(raw["start"])}
            state["schedule"].append(c.signed({**identity,"captured_utc":c.iso(raw["cutoff"]),"cancelled":False}))
            state["snapshots"].append(c.signed({**identity,"captured_utc":c.iso(raw["cutoff"]),"pre_race_valid":True}))
            state["results"].append(c.signed({**identity,"captured_utc":c.iso(outcome["publication"]),
                                              "finish":[{"number":1,"place":1}],"paper":{}}))
        def verified(row,*_):
            raw=row["card"]
            return (("jra",raw["key"][1],c.iso(raw["start"])),raw,{"1","2","3","4"},
                    raw["start"],MODEL,a.CANDIDATE,previous_utc,"challenger")
        # Provide exactly the controlled vector format expected by refresh.
        for f in forecasts:
            f["vectors"]={k:dict(zip(("1","2","3","4"),p,strict=True)) for k,p in f["vectors"].items()}
        with tempfile.TemporaryDirectory() as d, \
             patch.object(ml,"build_point_in_time_rows",return_value=({"JRA":test_cards,"NAR":[]},results,{})), \
             patch.object(a,"_fit",return_value=(REF,NEW)), \
             patch.object(a,"_validate_forecast",side_effect=verified), \
             patch.object(a.c,"all_rows",return_value=forecasts), \
             patch.object(a.ml,"_key",side_effect=lambda row:row["card"]["key"]), \
             patch.object(a.ml,"_snapshot",side_effect=lambda raw:raw):
            root=Path(d); (root/"ledger").mkdir()
            c.write_json(root/a.REPORT,c.signed({"schema_version":1,
                        "domains":{"jra":old_domain(a.CANDIDATE),"nar":old_domain(a.UNIFORM)}}))
            a.refresh(root,state,NOW,enabled=False,registry=CHOICES)
            first=a.previous(root)["domains"]["jra"]
            seal=first["sealed_trials"][0]
            self.assertEqual(first["evaluation"]["reason"],"promotion_disabled")
            self.assertEqual(len(seal["pairs"]),300)
            # The same verified forecast remains but today's eligibility no
            # longer yields the official receipt that went into the gate.
            missing_key=test_cards[0]["key"]
            removed=results.pop(missing_key)
            a.refresh(root,state,NOW+dt.timedelta(seconds=1),enabled=True,registry=CHOICES)
            held=a.previous(root)["domains"]["jra"]
            self.assertEqual(held["evaluation"]["reason"],"sealed_cohort_needs_review")
            self.assertEqual(held["evaluation"]["available_pairs"],300)
            self.assertEqual(held["sealed_trials"],[seal])
            self.assertEqual(held["active_model"],a.CANDIDATE)
            results[missing_key]=removed

            activated=NOW+dt.timedelta(seconds=2)
            a.refresh(root,state,activated,enabled=True,registry=CHOICES)
            report=a.previous(root)["domains"]["jra"]
            self.assertEqual(report["active_model"],MODEL)
            self.assertEqual([x["model"] for x in report["activation_history"]],[a.CANDIDATE,MODEL])
            self.assertEqual(report["promotion_evidence"]["paired_races"],300)
            self.assertEqual(report["promotion_evidence"]["cohort_sha256"],seal["sha256"])
            self.assertEqual(len(report["activation_history"][-1]["training_manifest"]["results"]),301)
            self.assertFalse(report["drift"]["auto_rollback"])
            a.refresh(root,state,NOW+dt.timedelta(seconds=3),enabled=True,registry=CHOICES)
            final=a.previous(root)["domains"]["jra"]
            self.assertEqual(final["promotion_utc"],c.iso(activated))
            self.assertEqual(final["evaluation"]["reason"],"no_new_registered_challenger")
