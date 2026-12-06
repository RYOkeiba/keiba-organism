"""Bounded GitHub-only recovery for missed unified workflow starts."""
from datetime import datetime, timedelta, timezone
import json
import os
from pathlib import Path
import subprocess

from . import core as c, pipeline as p
from .scheduler_health import ACTIVE, REPO, gh_json, stamp

WORKFLOWS = {
    "planner": "unified_planner.yml",
    "runner": "unified_runner.yml",
    "kairi": "kairi_research.yml",
}


def recent_activity(rows, now, minutes):
    if not isinstance(rows, list):
        raise ValueError("Actions history unavailable")
    for row in rows:
        if not isinstance(row, dict) or row.get("head_branch") != "main":
            raise ValueError("Unexpected Actions history")
        at = stamp(row.get("created_at"))
        if at is None or at > now + timedelta(minutes=1):
            raise ValueError("Invalid Actions history timestamp")
        age = max(timedelta(0), now-at)
        if row.get("status") in ACTIVE and age <= timedelta(minutes=30):
            return True
        if age <= timedelta(minutes=minutes):
            return True
    return False


def kairi_slot(now):
    t = now.astimezone(c.JST)
    for hour, minute in ((23, 20), (12, 15), (9, 15)):
        slot = t.replace(hour=hour, minute=minute, second=0, microsecond=0)
        if slot <= t:
            return slot - timedelta(minutes=10)
    return None


def needs(root, now):
    plan = c.validated_plan(root)
    current = c.read_json(root / "kairi_data/status.json")
    if current is not None:
        c.verify(current)
    recheck = kairi_slot(now)
    local = now.astimezone(c.JST)
    plan_time = stamp(plan.get("generated_utc"))
    planning_start = local.replace(hour=7, minute=24, second=0, microsecond=0)
    return {
        "planner": local >= planning_start and (plan_time is None or plan_time < planning_start
                   or not p.coverage_complete(plan,local.date().isoformat())),
        "runner": p.due(root, now),
        "kairi": recheck is not None and (current is None or c.stamp(current["created_utc"]) < recheck),
    }


def coverage_health(plan, now, native_runs):
    """Distinguish absent native starts from incomplete official programme data."""
    today=now.astimezone(c.JST).date().isoformat()
    coverage={d:plan.get("coverage",{}).get(d,{}).get(today,"unknown") for d in c.DOMAINS}
    latest=max((t for r in native_runs
                if r.get("event")=="schedule" and r.get("head_branch")=="main"
                and (t:=stamp(r.get("created_at"))) is not None and t<=now),default=None)
    return {
        "official_coverage":coverage,
        "native_runner_start_utc":c.iso(latest) if latest is not None else None,
        "native_runner_start_stale":latest is None or now-latest>timedelta(minutes=35),
    }


def recover(root, now, *, history, dispatch, apply=False):
    actions, needed = {}, needs(root, now)
    # One writer recovery per wake. Runner has priority if time-sensitive work
    # already exists; a fresh planner must not delay capture behind the shared lock.
    race_writer_selected = False
    for name, minutes in (("runner", 12), ("planner", 75), ("kairi", 75)):
        if not needed[name]:
            actions[name] = "not_due"
            continue
        works = WORKFLOWS[name]
        if name == "planner" and race_writer_selected:
            actions[name] = "deferred_to_protect_runner"
            continue
        if recent_activity(history(works), now, minutes):
            actions[name] = "recent_attempt"
            continue
        actions[name] = "dispatch_requested" if apply else "would_dispatch"
        if apply:
            dispatch(works)
        if name == "runner":
            race_writer_selected = True
    return actions


def main():
    if os.environ["GITHUB_REPOSITORY"] != REPO or os.environ["GITHUB_REF"] != "refs/heads/main":
        raise ValueError("Watchdog may only run on the trusted repository default branch")
    now = datetime.now(timezone.utc)
    def history(name):
        return gh_json(f"repos/{REPO}/actions/workflows/{name}/runs?branch=main&per_page=12")["workflow_runs"]
    def dispatch(name):
        subprocess.run(["gh","workflow","run",name,"--repo",REPO,"--ref","main"],check=True,timeout=15)
    report = recover(Path("unified"),now,history=history,dispatch=dispatch,
                     apply=os.environ.get("WATCHDOG_APPLY")=="true")
    native=gh_json(f"repos/{REPO}/actions/workflows/{WORKFLOWS['runner']}/runs?branch=main&event=schedule&per_page=4")
    summary=json.dumps({**report,"health":coverage_health(c.validated_plan(Path("unified")),now,
                                                          native["workflow_runs"])},sort_keys=True)
    print(summary)
    with Path(os.environ["GITHUB_STEP_SUMMARY"]).open("a",encoding="utf-8") as f:
        f.write("### Unified recovery decisions\n\n`"+summary+"`\n")


if __name__=="__main__":
    main()
