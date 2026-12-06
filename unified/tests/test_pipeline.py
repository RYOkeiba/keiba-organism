import datetime as dt
import tempfile
import unittest
from pathlib import Path

from unified import core as c, pipeline as p


START = dt.datetime(2026, 12, 5, 5, 0, tzinfo=c.UTC)
RID = "same-id"
RUNNERS = [{"number":1,"frame":1,"weight_carried":55,"horse_id":"a"},
           {"number":2,"frame":2,"weight_carried":56,"horse_id":"b"}]
FINISH = [{"number":1,"place":1},{"number":2,"place":2}]


def race(domain, *, start=START, key=RID, venue=None, surface="dirt", cancelled=False):
    return dict(domain=domain, venue_code=venue or ("05" if domain=="jra" else "20"),
                race_number=1, race_id=key, grade="unclassified", surface=surface, distance=1600,
                scheduled_start_utc=c.iso(start), scheduled_start_jst=start.astimezone(c.JST).isoformat(),
                cancelled=cancelled)


class Provider:
    def __init__(self,rows):
        self.rows=rows
        self.snapshot_calls=0
        self.runners=RUNNERS
        self.finish=FINISH

    def plan(self,fetch,dates):
        self.requested=dates
        class Published(list):
            pass
        rows=Published(self.rows)
        rows.coverage={d.isoformat(): "published" if self.rows and d==dates[0] else "no_meeting" for d in dates}
        return rows

    def snapshot(self,fetch,race):
        self.snapshot_calls+=1
        return self.runners

    def result(self,fetch,race):
        return {"finish":self.finish} if self.finish else None


class PipelineTests(unittest.TestCase):
    def setUp(self):
        d=tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.root=Path(d.name)/"unified"
        self.root.mkdir()
        self.at=START-dt.timedelta(hours=3)
        self.sources={"jra":Provider([race("jra")]),"nar":Provider([race("nar")])}

    def update(self,stage,at=None):
        return p.transaction(self.root,stage,self.sources,None,lambda:at or self.at,raise_errors=True)

    def contents(self,root=None):
        root=root or self.root
        return {p.relative_to(root).as_posix():p.read_bytes() for p in root.rglob("*") if p.is_file()}

    def test_plan_seven_days_domain_identity_and_exclusions(self):
        self.sources["jra"].rows.append(race("jra",key="jumps",surface="obstacle"))
        self.sources["nar"].rows.append(race("nar",key="bane",venue="03"))
        self.assertTrue(self.update("plan"))
        plan=c.validated_plan(self.root)
        self.assertEqual(len(plan["races"]),2)
        self.assertEqual(set(map(c.race_key,plan["races"])),{("jra",RID),("nar",RID)})
        self.assertEqual(len(self.sources["jra"].requested),7)
        self.assertEqual(plan["races"][0]["pre_race_snapshot_window"],
                         [c.iso(START-dt.timedelta(minutes=n)) for n in (50,5)])
        self.assertEqual(plan["races"][0]["result_fetch_after"],c.iso(START+dt.timedelta(minutes=30)))

    def test_early_jra_capture_adds_one_attempt_without_changing_nar_or_close(self):
        self.update("plan")
        t=START-dt.timedelta(minutes=45)
        self.assertTrue(p.due(self.root,t,phase="capture"))
        self.update("run",t)
        self.assertEqual(self.sources["jra"].snapshot_calls,1)
        self.assertEqual(self.sources["nar"].snapshot_calls,0)
        self.assertEqual([r["domain"] for r in c.inspect(self.root)["snapshots"]],["jra"])
        r=c.task(race("jra"))
        self.assertFalse(c.snapshot_record(r,START-dt.timedelta(minutes=4),RUNNERS)["pre_race_valid"])

    def test_legacy_signed_plan_still_valid_but_arbitrary_window_is_not(self):
        self.update("plan")
        plan=c.validated_plan(self.root)
        jra=next(r for r in plan["races"] if r["domain"]=="jra")
        jra["pre_race_snapshot_window"]=[c.iso(START-dt.timedelta(minutes=n)) for n in (35,5)]
        del plan["sha256"]
        c.write_json(self.root/c.PLAN,c.signed(plan))
        self.assertFalse(p.due(self.root,START-dt.timedelta(minutes=45),phase="capture"))
        jra["pre_race_snapshot_window"][1]=c.iso(START)
        c.write_json(self.root/c.PLAN,c.signed(plan))
        with self.assertRaisesRegex(ValueError,"Plan windows"):
            c.validated_plan(self.root)

    def test_midwindow_capture_result_and_exactly_once(self):
        self.update("plan")
        self.update("run",START-dt.timedelta(minutes=22))
        self.update("run",START+dt.timedelta(minutes=35))
        state=c.inspect(self.root)
        self.assertEqual(len(state["snapshots"]),2)
        self.assertEqual(len(state["results"]),2)
        self.assertEqual(len(p.selected_eligible(state)),2)
        self.assertFalse(c.read_rows(self.root/c.EVALUATIONS)[0]["auto_promote"])
        before=self.contents()
        self.assertFalse(p.due(self.root,START+dt.timedelta(minutes=50)))
        self.update("run",START+dt.timedelta(minutes=50))
        self.assertEqual(before,self.contents())

    def test_missed_never_requests_or_backfills_snapshot(self):
        self.update("plan")
        self.update("run",START)
        missed=c.all_rows(self.root,"snapshots")
        self.assertEqual(len(missed),2)
        self.assertTrue(all(not r["pre_race_valid"] and r["reason"]=="missed_pre_race_window" and not r["runners"] for r in missed))
        self.assertEqual(sum(s.snapshot_calls for s in self.sources.values()),0)
        self.update("run",START+dt.timedelta(minutes=33))
        self.assertEqual(p.selected_eligible(c.inspect(self.root)),[])

    def test_clock_is_checked_after_official_fetch(self):
        r=c.task(race("jra"))
        self.assertFalse(c.snapshot_record(r,START+dt.timedelta(seconds=1),RUNNERS)["pre_race_valid"])
        self.assertTrue(c.snapshot_record(r,START-dt.timedelta(minutes=5),RUNNERS)["pre_race_valid"])

    def test_cancel_and_shift_do_not_reuse_old_snapshot(self):
        self.update("plan")
        self.update("run",START-dt.timedelta(minutes=20))
        self.sources["jra"].rows=[race("jra",start=START+dt.timedelta(hours=1))]
        self.sources["nar"].rows=[race("nar",cancelled=True)]
        self.update("plan",START-dt.timedelta(minutes=15))
        self.update("run",START+dt.timedelta(minutes=35))
        plan=c.validated_plan(self.root)["races"]
        self.assertTrue(next(r for r in plan if r["domain"]=="nar")["cancelled"])
        self.assertEqual(len(c.all_rows(self.root,"snapshots")),3)
        self.assertEqual(c.all_rows(self.root,"results"),[])

    def test_disappearance_is_not_cancellation(self):
        self.update("plan")
        self.sources["jra"].rows=[]
        self.update("plan")
        rows=c.validated_plan(self.root)["races"]
        row=next(r for r in rows if r["domain"]=="jra")
        self.assertEqual(row["status"],"unconfirmed")
        self.assertFalse(row["cancelled"])

    def test_late_or_forbidden_feature_halts_only_incident(self):
        self.update("plan")
        before=self.contents()
        self.sources["nar"].runners=[dict(RUNNERS[0],final_odds=3),RUNNERS[1]]
        with self.assertRaisesRegex(ValueError,"Unregistered"):
            self.update("run",START-dt.timedelta(minutes=15))
        current=self.contents()
        event=current.pop(c.INCIDENTS.as_posix())
        self.assertEqual(current,before)
        self.assertIn(b'ValueError',event)

    def test_corruption_or_new_orphan_only_records_incident(self):
        self.update("plan")
        orphan=c.base_record(c.task(race("jra",key="not-found")),START+dt.timedelta(hours=1))|{"finish":FINISH}
        c.append_rows(c.partition(self.root,orphan,"results"),[orphan])
        before=self.contents()
        with self.assertRaisesRegex(ValueError,"Orphan"):
            self.update("run")
        after=self.contents()
        after.pop(c.INCIDENTS.as_posix())
        self.assertEqual(before,after)
        with (c.partition(self.root,orphan,"results")).open("ab") as f:
            f.write(b'bad not json\n')
        with self.assertRaises(ValueError):
            self.update("plan")

    def test_scope_has_no_implicit_parent_writes(self):
        base=self.root.parent
        old=base/"policy.json"
        old.write_bytes(b"no modification")
        self.update("plan")
        self.update("run",START)
        self.assertEqual(old.read_bytes(),b"no modification")
        self.assertTrue((self.root/p.HTML).exists())
        self.assertFalse((base/"docs").exists())

    def test_nonfinite_and_missing_processed_as_invalid(self):
        with self.assertRaises(ValueError):
            c.validate_runners([dict(RUNNERS[0],weight_carried=float("inf")),RUNNERS[1]])
        with self.assertRaises(ValueError):
            c.validate_runners([dict(RUNNERS[0],weight_carried=None),RUNNERS[1]])
        with self.assertRaises(ValueError):
            c.signed({"metric":float("nan")})
