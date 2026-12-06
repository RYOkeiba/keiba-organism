from datetime import datetime, timedelta, timezone
from pathlib import Path
import unittest
from unittest.mock import patch

from unified import watchdog as w


NOW=datetime(2026,12,6,3,41,tzinfo=timezone.utc)


def run(age, status="completed"):
    return {"head_branch":"main","status":status,"created_at":(NOW-timedelta(minutes=age)).isoformat()}


class WatchdogTests(unittest.TestCase):
    def test_github_action_is_bounded_and_planner_does_not_delay_runner(self):
        dispatch=[]
        with patch.object(w,"needs",return_value={"planner":True,"runner":True,"kairi":True}):
            defaults=w.recover(Path("."),NOW,history=lambda _:[],dispatch=dispatch.append)
            self.assertEqual(dispatch,[])
            self.assertEqual(defaults["runner"],"would_dispatch")
            actions=w.recover(Path("."),NOW,history=lambda _:[],dispatch=dispatch.append,apply=True)
            self.assertEqual(dispatch,["unified_runner.yml","kairi_research.yml"])
            self.assertEqual(actions["planner"],"deferred_to_protect_runner")

    def test_do_not_repeat_an_active_run_or_recent_failure(self):
        self.assertTrue(w.recent_activity([run(19,"in_progress")],NOW,12))
        self.assertTrue(w.recent_activity([run(65)],NOW,75))
        self.assertFalse(w.recent_activity([run(25)],NOW,12))
        with self.assertRaisesRegex(ValueError,"history"):
            w.recent_activity(None,NOW,12)

    def test_jst_slot_with_early_manual_collection_margin(self):
        self.assertEqual(w.kairi_slot(NOW).isoformat(),"2026-12-06T12:05:00+09:00")
        self.assertIsNone(w.kairi_slot(NOW.replace(hour=0,minute=0)))

    def test_fresh_inputs_skip_without_querying_actions(self):
        with patch.object(w,"needs",return_value={"planner":False,"runner":False,"kairi":False}):
            nothing=lambda x:self.fail(x)
            self.assertEqual(set(w.recover(Path("."),NOW,history=nothing,dispatch=nothing,apply=True).values()),{"not_due"})

    def test_native_schedule_is_not_masked_by_successful_manual_run(self):
        plan={"coverage":{"jra":{"2026-12-06":"published"},"nar":{"2026-12-06":"partial"}}}
        health=w.coverage_health(plan,NOW,[dict(run(2),event="workflow_dispatch"),dict(run(40),event="schedule")])
        self.assertTrue(health["native_runner_start_stale"])
        self.assertEqual(health["official_coverage"],{"jra":"published","nar":"partial"})
        self.assertFalse(w.coverage_health(plan,NOW,[dict(run(2),event="schedule")])["native_runner_start_stale"])

    def test_fresh_but_partial_plan_can_be_retried(self):
        plan={"generated_utc":(NOW-timedelta(minutes=5)).isoformat(),
              "coverage":{"jra":{"2026-12-06":"published"},"nar":{"2026-12-06":"partial"}}}
        with patch.object(w.c,"validated_plan",return_value=plan),patch.object(w.c,"read_json",return_value=None),patch.object(w.p,"due",return_value=False):
            self.assertTrue(w.needs(Path("."),NOW)["planner"])
