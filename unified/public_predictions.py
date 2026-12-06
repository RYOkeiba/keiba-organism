"""Publish a minimal forecast/result view. Keep the research monitor out of the feed."""
import datetime as dt
import json
import math
import os
import re
from pathlib import Path
from . import core as c, result_preview

START_DAY = dt.date(2026, 12, 6)
FEED = Path("docs/race-live.json")
ARCHIVE = Path("docs/race-archive")
MARKS = "◎○▲△★"
# A verified featured race name, keyed by the exact official race identity.
# The current general schedule does not store names, so do not infer others.
RACE_NAMES = {("jra", "202607040211", "2026-12-06"): "チャンピオンズカップ"}
PUBLIC_GRADES = frozenset(("G1", "G2", "G3", "Jpn1", "Jpn2", "Jpn3",
                           "L", "重賞", "準重賞", "リステッド"))


def public_metadata(race, day):
    out = {}
    name = RACE_NAMES.get((race["domain"], race["race_id"], day.isoformat()))
    if name:
        out["name"] = name
    if race.get("surface") in ("dirt", "turf"):
        out["surface"] = race["surface"]
    distance = race.get("distance")
    if type(distance) is int and 600 <= distance <= 5000:
        out["distance"] = distance
    if race.get("grade") in PUBLIC_GRADES:
        out["grade"] = race["grade"]
    numbers = {r.get("number") for r in race.get("runners", ())
               if type(r.get("number")) is int and 1 <= r["number"] <= 30}
    if race.get("pre_race_valid") is True and 2 <= len(numbers) <= 30:
        out["field_size"] = len(numbers)
    return out


def project(dashboard, previous=None, *, day=None, early=None):
    now = c.stamp(dashboard["generated_at"])
    current = now.astimezone(c.JST).date()
    day = day or max(current, START_DAY)
    prior = {r["id"]:r for r in (previous or {}).get("races", [])}
    out = []
    for race in dashboard["races"]:
        start = c.stamp(race["scheduled_start_utc"])
        if start.astimezone(c.JST).date() != day:
            continue
        key = f'{race["domain"]}:{race["race_id"]}:{c.iso(start)}'
        cancelled = race["status"] == "cancelled"
        posted = prior.get(key, {}).get("prediction") if not cancelled else None
        if posted is None and current >= START_DAY and now < start-dt.timedelta(seconds=45) and race["status"] == "locked" and race.get("pre_race_valid") is True:
            for p in race.get("portfolios", []):
                if p.get("strategy_id") != "fixed100" or p.get("forecast_status") != "published" or "uniform_no_training" in p.get("model_id",""):
                    continue
                locked = c.stamp(p["captured_utc"])
                ms = p.get("marks", [])
                probs = [m["probability"] for m in ms]
                if (not c.stamp(race["pre_race_snapshot_window"][0]) <= locked <= now
                    or len(ms)<2 or max(probs)-min(probs)<=1e-12
                    or not all(math.isfinite(q) and 0<=q<=1 for q in probs)
                    or not all(m.get("mark") in MARKS and m.get("horse_name") for m in ms)):
                    continue
                posted={"recorded":locked.astimezone(c.JST).isoformat(timespec="seconds"),
                        "compiled":now.astimezone(c.JST).isoformat(timespec="seconds"),
                        "marks":[{"mark":m["mark"],"number":m["number"],"name":m["horse_name"]} for m in ms]}
                break
        finish = []
        if not cancelled and race.get("result_sha256") and race.get("result_captured_utc") and c.stamp(race["result_captured_utc"]) >= start+dt.timedelta(minutes=30):
            finish = [{"place":r["place"],"number":r["number"],"name":r.get("horse_name", "")} for r in race["top_finish"]]
        elif not cancelled and early:
            numbers={r["number"]:r.get("horse_name","") for r in race.get("runners", [])}
            finish = [{**r,"name":numbers.get(r["number"],"")}
                      for r in early.get(c.race_version(race), ())]
        out.append({"id":key,"domain":race["domain"],"venue":race["venue"],"number":race["race_no"],
                    "start":start.astimezone(c.JST).isoformat(timespec="minutes"),
                    "cancelled":cancelled,"prediction":posted,"finish":finish,
                    **public_metadata(race, day)})
    return {"date":day.isoformat(),"updated":now.astimezone(c.JST).isoformat(timespec="seconds"),"races":out}


PUBLICATION_EVENTS = {
    "native_schedule": "schedule",
    "schedule_rerun": "schedule",
    "manual_dispatch": "workflow_dispatch",
    "workflow_run_fallback": "workflow_run",
}
PUBLICATION_WORKFLOW = (
    "RYOkeiba/keiba-organism/.github/workflows/unified_runner.yml@refs/heads/main"
)


def publication_provenance(env):
    """Return only allowlisted GitHub metadata; dispatch can come from a UI or API."""
    if env.get("GITHUB_ACTIONS") != "true" or env.get("GITHUB_WORKFLOW_REF") != PUBLICATION_WORKFLOW:
        return {"source": "unattributed"}
    raw = env.get("GITHUB_EVENT_NAME", "")
    source = env.get("PUBLIC_FEED_PULSE", "")
    run = env.get("GITHUB_RUN_ID", "")
    attempt = env.get("GITHUB_RUN_ATTEMPT", "")
    if (not raw or PUBLICATION_EVENTS.get(source) != raw
            or not re.fullmatch(r"[1-9][0-9]{0,19}", run)
            or not re.fullmatch(r"[1-9][0-9]{0,5}", attempt)
            or (source == "native_schedule" and attempt != "1")
            or (source == "schedule_rerun" and attempt == "1")
            or (source == "workflow_run_fallback" and attempt != "1")):
        return {"source": "unattributed"}
    return {"event": raw, "source": "dispatch" if source == "manual_dispatch" else source,
            "run_id": run, "run_attempt": int(attempt)}


def _save_feed(path, feed, publication):
    previous=c.read_json(path,{})
    if ("races" in feed and previous.get("date")==feed["date"] and
            previous.get("races")==feed["races"]):
        return  # A retry or report refresh is not a change to public forecasts or results.
    c.atomic(path,(json.dumps(feed | {"publication": publication},ensure_ascii=False,allow_nan=False,separators=(",",":"))+"\n").encode())


def publish(root, dashboard):
    previous=c.read_json(root/FEED, {})
    planned=c.validated_plan(root)
    as_of=c.stamp(dashboard["generated_at"])
    early=result_preview.visible(root,planned,as_of)
    official=project(dashboard,previous)
    feed=project(dashboard,previous,early=early) if early else official
    publication=publication_provenance(os.environ)
    _save_feed(root/FEED,feed,publication)
    # Preserve the same allowlisted public view by race day. Earlier cards can
    # gain officially confirmed results, never first-time post-start marks.
    directory=root/ARCHIVE
    current=dt.date.fromisoformat(feed["date"])
    now=c.stamp(dashboard["generated_at"]).astimezone(c.JST).date()
    if feed["races"] and current<=now:
        _save_feed(directory/(feed["date"]+".json"),official,publication)
    for offset in range(1,8):
        day=current-dt.timedelta(days=offset)
        if day<START_DAY:
            break
        path=directory/(day.isoformat()+".json")
        old_feed=c.read_json(path,{})
        if not old_feed.get("races"):
            continue
        revised=project(dashboard,old_feed,day=day)
        latest={r["id"]:r for r in revised["races"]}
        # A race can age out of the live horizon; absence is not removal.
        existing={r["id"]:r for r in old_feed["races"]}
        existing.update(latest)
        revised["races"]=sorted(existing.values(),key=lambda r:(r["start"],r["domain"],r["id"]))
        if not path.exists() or revised["races"]!=old_feed["races"]:
            _save_feed(path,revised,publication)
    dates=sorted((p.stem for p in directory.glob("20??-??-??.json")),reverse=True)
    archive_index={"days":dates}
    if dates and c.read_json(directory/"index.json",{})!=archive_index:
        c.atomic(directory/"index.json", (json.dumps(archive_index,separators=(",",":"))+"\n").encode())
