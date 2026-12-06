"""Strict validation and append-only partitions for independent research."""
import datetime as dt
import hashlib
import json
import math
import os
import re
import tempfile
from pathlib import Path
from zoneinfo import ZoneInfo

from . import paper
from .form import validate_past_form

JST = ZoneInfo("Asia/Tokyo")
UTC = dt.timezone.utc
DOMAINS = ("jra", "nar")
# Source codes, not the unrelated LD racecourse numbers. 03 is Obihiro/Ban'ei.
VENUES = {
    "jra": frozenset(f"{i:02d}" for i in range(1, 11)),
    "nar": frozenset(("10","11","18","19","20","21","22","23","24","27","28","31","32","36")),  # Active flat venues only.
}
FLAT = {"turf", "dirt", "芝", "ダ", "ダート"}
OBSTACLE = {"obstacle", "steeplechase", "障害", "障", "ban_ei", "ばんえい"}
FEATURE_FIELDS = frozenset(("number", "frame", "weight_carried", "horse_weight",
                           "horse_weight_diff", "horse_id", "jockey_id", "trainer_id", "horse_name", "past_form"))
SOURCE_FIELDS = frozenset(("card_url", "result_url", "source_url", "cancelled", "status"))
RACE_FIELDS = frozenset(("domain","venue_code","race_number","race_id","grade","surface",
                         "distance","scheduled_start_utc","scheduled_start_jst"))
PLAN = Path("ledger/weekly_plan.json")
INCIDENTS = Path("ledger/incidents.jsonl")
EVALUATIONS = Path("ledger/shadow_eval.jsonl")
PARTITIONS = frozenset(("schedule", "snapshots", "results", "predictions", "paper_tickets", "paper_settlements", "paper_corrections", "learning_forecasts", "pre_race_win_odds", "market_locks"))
MARKET_LOCK_VERSION = "normalized_official_win_odds_v1"


def stamp(value):
    if not isinstance(value, str):
        raise ValueError("Timestamp must be an ISO string")
    parsed = dt.datetime.fromisoformat(value.replace("Z", "+00:00"))
    if parsed.tzinfo is None:
        raise ValueError("Naive timestamp")
    return parsed.astimezone(UTC)


def iso(value):
    return value.astimezone(UTC).isoformat()


def now():
    return dt.datetime.now(UTC)


def canonical(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False, allow_nan=False, separators=(",",":"))


def signed(row):
    return {**row, "sha256": hashlib.sha256(canonical(row).encode()).hexdigest()}


def verify(row):
    if not isinstance(row, dict):
        raise ValueError("Ledger row must be a JSON object")
    if signed({k:v for k,v in row.items() if k != "sha256"})["sha256"] != row.get("sha256"):
        raise ValueError("Ledger SHA-256 mismatch")
    return row


def strict_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("Duplicate JSON key")
        result[key] = value
    return result


def bad_number(token):
    raise ValueError(f"Non-finite JSON number: {token}")


def decode(text):
    return json.loads(text, object_pairs_hook=strict_object, parse_constant=bad_number)


def read_json(path, default=None):
    if path.is_symlink():
        raise ValueError("Unexpected symlink")
    return decode(path.read_text(encoding="utf-8")) if path.exists() else default


def read_rows(path):
    if path.is_symlink():
        raise ValueError("Unexpected ledger symlink")
    if not path.exists():
        return []
    raw = path.read_bytes()
    if raw and not raw.endswith(b"\n"):
        raise ValueError(f"Incomplete JSONL record: {path.name}")
    rows = [verify(decode(line)) for line in raw.decode("utf-8").splitlines()]
    if len({r["sha256"] for r in rows}) != len(rows):
        raise ValueError("Duplicate signed ledger rows")
    return rows


def atomic(path, value):
    if path.is_symlink():
        raise ValueError("Unexpected output symlink")
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix=f".{path.name}.", dir=path.parent)
    try:
        with os.fdopen(fd,"wb") as f:
            f.write(value)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, path)
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)


def write_json(path, value):
    raw = (canonical(value)+"\n").encode()
    if not path.exists() or path.read_bytes() != raw:
        atomic(path, raw)


def append_rows(path, rows):
    old = read_rows(path)
    current = {r["sha256"] for r in old}
    new = []
    for row in rows:
        verified = verify(row) if "sha256" in row else signed(row)
        if verified["sha256"] not in current:
            current.add(verified["sha256"])
            new.append((canonical(verified)+"\n").encode())
    if new:
        atomic(path, (path.read_bytes() if path.exists() else b"") + b"".join(new))


def race_key(row):
    return row["domain"], row["race_id"]


def race_version(row):
    return *race_key(row), iso(stamp(row["scheduled_start_utc"]))


def capture_window(domain, start, *, legacy=False):
    """Give JRA one more runner pulse, without relaxing the closing deadline."""
    lead = 50 if domain == "jra" and not legacy else 35
    return [iso(start-dt.timedelta(minutes=lead)), iso(start-dt.timedelta(minutes=5))]


def task(row):
    """Return a canonical task, or None only for explicitly excluded races."""
    if not isinstance(row, dict) or not RACE_FIELDS <= set(row) or set(row) - RACE_FIELDS - SOURCE_FIELDS:
        raise ValueError("Invalid race schedule schema")
    domain, venue = row["domain"], row["venue_code"]
    if domain not in DOMAINS:
        raise ValueError("Unknown domain")
    if row["surface"] in OBSTACLE or domain == "nar" and venue == "03":
        return None
    if venue not in VENUES[domain] or row["surface"] not in FLAT:
        raise ValueError(f"Unrecognized flat venue or surface: {domain}/{venue}")
    if not isinstance(row["race_id"], str) or not re.fullmatch(r"[A-Za-z0-9_.-]{3,80}",row["race_id"]):
        raise ValueError("Invalid race ID")
    if type(row["race_number"]) is not int or not 1 <= row["race_number"] <= 12 or (
        type(row["distance"]) is not int or not 600 <= row["distance"] <= 5000
    ) or not isinstance(row["grade"], str):
        raise ValueError("Invalid race metadata")
    start = stamp(row["scheduled_start_utc"])
    if start != stamp(row["scheduled_start_jst"]):
        raise ValueError("Schedule timezones disagree")
    if "cancelled" in row and type(row["cancelled"]) is not bool:
        raise ValueError("Invalid race status")
    return {**row, "surface":{"芝":"turf","ダ":"dirt","ダート":"dirt"}.get(row["surface"],row["surface"]),
            "cancelled":row.get("cancelled", False) or row.get("status") == "cancelled",
            "scheduled_start_utc":iso(start), "scheduled_start_jst":start.astimezone(JST).isoformat(),
            "pre_race_snapshot_window":capture_window(domain, start),
            "result_fetch_after":iso(start+dt.timedelta(minutes=30))}


def validated_plan(root):
    rows = read_json(root / PLAN, {"races":[],"retained_pending":[]})
    if not isinstance(rows, dict):
        raise ValueError("Weekly plan must be an object")
    if (root / PLAN).exists():
        verify(rows)
    all_rows = rows["races"] + rows.get("retained_pending", [])
    if len({race_key(r) for r in all_rows}) != len(all_rows):
        raise ValueError("Repeated plan race")
    for row in all_rows:
        r = task({k:v for k,v in row.items() if k not in ("pre_race_snapshot_window","result_fetch_after")})
        if r is None:
            raise ValueError("Plan windows do not match start time")
        legacy = capture_window(r["domain"], stamp(r["scheduled_start_utc"]), legacy=True)
        if r != row and {**r, "pre_race_snapshot_window": legacy} != row:
            raise ValueError("Plan windows do not match start time")
    return rows


def validate_runners(rows, *, cutoff=None):
    if not isinstance(rows,list) or len(rows)<2:
        raise ValueError("Insufficient declared runners")
    for r in rows:
        if not isinstance(r,dict) or set(r)-FEATURE_FIELDS or not {"number","frame","weight_carried"}<=set(r):
            raise ValueError("Unregistered runner input (possible leakage)")
        if type(r["number"]) is not int or not 1<=r["number"]<=30 or type(r["frame"]) is not int or not 1<=r["frame"]<=8:
            raise ValueError("Invalid runner number or frame")
        for key in ("weight_carried","horse_weight","horse_weight_diff"):
            value = r.get(key)
            if value is None and key != "weight_carried":
                continue
            if type(value) not in (int,float) or not math.isfinite(value):
                raise ValueError("Missing/non-finite numeric runner input")
        if not 35 <= r["weight_carried"] <= 85 or r.get("horse_weight") is not None and not 200<=r["horse_weight"]<=750:
            raise ValueError("Implausible runner weight")
        if r.get("horse_name") is not None and (
            not isinstance(r["horse_name"],str) or not 1<=len(r["horse_name"].strip())<=80
            or any(ord(ch)<32 for ch in r["horse_name"])
        ):
            raise ValueError("Invalid official horse display name")
        if "past_form" in r:
            if cutoff is None or validate_past_form(r["past_form"],cutoff)!=r["past_form"]:
                raise ValueError("Invalid or noncanonical official past form")
        for key in ("horse_id","jockey_id","trainer_id"):
            if r.get(key) is not None and (not isinstance(r[key],str) or not re.fullmatch(r"[\w.-]{1,100}",r[key])):
                raise ValueError("Invalid runner identity")
    if len({r["number"] for r in rows})!=len(rows):
        raise ValueError("Duplicate runner numbers")
    return sorted(rows,key=lambda r:r["number"])


def validate_finish(rows):
    if not isinstance(rows,list) or not rows:
        raise ValueError("Missing confirmed result")
    for r in rows:
        if not isinstance(r,dict) or set(r)!={"number","place"} or any(
            type(r[k]) is not int or not 1<=r[k]<=30 for k in r
        ):
            raise ValueError("Outcomes contain non-label data")
    if len({r["number"] for r in rows})!=len(rows) or not any(r["place"]==1 for r in rows):
        raise ValueError("No unique runners or no winner")
    return sorted(rows,key=lambda r:r["number"])


def partition(root, row, stream):
    if stream not in PARTITIONS or row["domain"] not in DOMAINS:
        raise ValueError("Unknown partition")
    month=stamp(row["scheduled_start_utc"]).astimezone(JST).strftime("%Y-%m")
    return root/"data"/row["domain"]/month/f"{stream}.jsonl"


def base_record(race, captured):
    return {k:race[k] for k in RACE_FIELDS if k != "scheduled_start_jst"} | {"captured_utc":iso(captured)}


def snapshot_record(race, captured, runners):
    base=base_record(race,captured)
    start=stamp(race["scheduled_start_utc"])
    window=tuple(map(stamp,race["pre_race_snapshot_window"]))
    if captured>=start or captured>window[1]:
        return {**base,"pre_race_valid":False,"reason":"missed_pre_race_window","runners":[]}
    if captured<window[0]:
        raise ValueError("Snapshot tried before allowed window")
    if runners is None:
        return None
    return {**base,"pre_race_valid":True,"reason":None,"runners":validate_runners(runners,cutoff=captured)}


def all_rows(root, kind):
    rows=[]
    for domain in DOMAINS:
        for path in sorted((root/"data"/domain).glob(f"*/{kind}.jsonl")):
            for row in read_rows(path):
                if partition(root,row,kind)!=path:
                    raise ValueError("Incorrect domain/month partition")
                rows.append(row)
    return rows


def market_lock(snapshot, odds, captured):
    """Seal authentic market-only evidence; never consult an S/model lock or a payout."""
    from . import pre_race_win_odds as win_odds
    if (odds is None or snapshot.get("pre_race_valid") is not True
            or not stamp(snapshot["captured_utc"])<=captured
            <stamp(snapshot["scheduled_start_utc"])-dt.timedelta(seconds=45)):
        return None
    verify(snapshot)
    win_odds.validate_record(odds,snapshot)
    return signed({**{k:snapshot[k] for k in ("domain","race_id","scheduled_start_utc")},
                   "captured_utc":iso(captured),"snapshot_sha256":snapshot["sha256"],
                   "odds_sha256":odds["sha256"],"rule_version":MARKET_LOCK_VERSION})


def inspect(root):
    """Validate persisted contracts, reject a new orphan before any publication."""
    schedule = all_rows(root, "schedule")
    authorized={race_version(row) for row in schedule}
    base=(RACE_FIELDS-{"scheduled_start_jst"})|{"captured_utc","sha256"}
    if any(set(row)!=base|{"cancelled","status"} or type(row["cancelled"]) is not bool
           for row in schedule):
        raise ValueError("Unexpected fields in signed schedule")
    formats={
        "snapshots":base|{"pre_race_valid","reason","runners"},
        "results":base|{"finish"},
        "predictions":{"domain","race_id","scheduled_start_utc","captured_utc","sha256",
                       "model_version","kind","snapshot_sha256","prediction"},
    }
    evidence_by_sha = {}
    result_sets={"schedule":schedule}
    published_results={}
    snapshots_by_sha={}
    for kind in ("snapshots","results","predictions"):
        rows=all_rows(root,kind)
        found=set()
        for row in rows:
            if set(row)!=formats[kind] and not (kind=="results" and set(row)==formats[kind]|{"paper"}):
                raise ValueError("Unexpected persisted fields (possible leakage)")
            v=race_version(row)
            if v not in authorized:
                raise ValueError("Orphan task record")
            k=(v,row.get("model_version")) if kind=="predictions" else v
            if k in found and kind!="results":
                raise ValueError("Duplicate record identity")
            found.add(k)
            value=stamp(row["captured_utc"])
            start=stamp(row["scheduled_start_utc"])
            if kind=="snapshots":
                if row.get("pre_race_valid") is True:
                    early, late = map(stamp, capture_window(row["domain"], start))
                    if not early<=value<=late:
                        raise ValueError("Late snapshot marked valid")
                    validate_runners(row["runners"],cutoff=value)
                    evidence_by_sha[row["sha256"]] = v
                    snapshots_by_sha[row["sha256"]]=row
                elif row.get("pre_race_valid") is not False or row.get("reason")!="missed_pre_race_window" or row["runners"]:
                    raise ValueError("Malformed missed snapshot")
            if kind=="results":
                if value<start+dt.timedelta(minutes=30):
                    raise ValueError("Result precedes published result window")
                if row["finish"]==[] and paper.all_pools_void(row.get("paper")):
                    pass  # An explicitly void race is not a training label.
                else:
                    validate_finish(row["finish"])
                before=published_results.get(v)
                if before is not None and (stamp(before["captured_utc"])>=value or before.get("paper") is not None
                        or row.get("paper") is None or before["finish"]!=row["finish"]):
                    raise ValueError("Unsupported result revision; old result preserved")
                if row.get("paper") is not None:
                    paper.validate_official(row["paper"])
                published_results[v]=row
            if kind=="predictions":
                if evidence_by_sha.get(row["snapshot_sha256"])!=v or row.get("kind")!="retrospective_walk_forward":
                    raise ValueError("Prediction lacks eligible snapshot")
                history=row["prediction"]
                if not isinstance(history,dict) or set(history)!={"domain","race_id","scheduled_start_utc",
                        "feature_cutoff_utc","history_available_through_utc","feature_sha256","training_label_cutoff_utc",
                        "n_training_races","provenance","pre_start_publication_verified",
                        "baseline_probabilities","challenger_probabilities"}:
                    raise ValueError("Unexpected prediction payload")
                if (history["domain"].lower(),history["race_id"],iso(stamp(history["scheduled_start_utc"])))!=v or (
                    history["pre_start_publication_verified"] is not False
                ):
                    raise ValueError("False prediction provenance")
                cutoff=stamp(history["feature_cutoff_utc"])
                if not stamp(history["training_label_cutoff_utc"])<=cutoff<start:
                    raise ValueError("Unexpected model availability cutoff")
                if history["history_available_through_utc"] and stamp(history["history_available_through_utc"])>=cutoff:
                    raise ValueError("Prediction references late history")
                for field in ("baseline_probabilities","challenger_probabilities"):
                    p=history[field]
                    if not isinstance(p,dict) or not p or any(type(x) not in (int,float)
                            or not math.isfinite(x) or not 0<x<=1 for x in p.values()) or not math.isclose(
                                math.fsum(p.values()),1,rel_tol=1e-9):
                        raise ValueError("Invalid prediction probabilities")
        result_sets[kind]=rows
    from . import budget, pre_race_win_odds as win_odds
    odds_rows=all_rows(root,win_odds.PARTITION)
    odds_index={}
    for receipt in odds_rows:
        snap=snapshots_by_sha.get(receipt.get("snapshot_sha256"))
        if snap is None or snap["sha256"] in odds_index:
            raise ValueError("Duplicate or orphan pre-race win odds")
        win_odds.validate_record(receipt,snap)
        odds_index[snap["sha256"]]=receipt
    market_locks=all_rows(root,"market_locks")
    market_versions=set()
    for receipt in market_locks:
        version=race_version(receipt)
        snap=snapshots_by_sha.get(receipt.get("snapshot_sha256"))
        if (version in market_versions or snap is None
                or market_lock(snap,odds_index.get(snap["sha256"]),stamp(receipt["captured_utc"]))!=receipt):
            raise ValueError("Orphan, altered, duplicate or late market lock")
        market_versions.add(version)
    ticket_rows=all_rows(root,"paper_tickets")
    stored_settlements=all_rows(root,"paper_settlements")
    ticket_identity=set()
    ticket_index={}
    allocations={}
    fixed_index={(race_version(x),x["model_role"],x["snapshot_sha256"]):x
                 for x in ticket_rows if "strategy_id" not in x}
    for item in ticket_rows:
        k=(race_version(item),item["model_role"],item.get("strategy_id"))
        if k in ticket_identity:
            raise ValueError("Duplicate paper model lock")
        ticket_identity.add(k)
        snap=snapshots_by_sha.get(item["snapshot_sha256"])
        if snap is None or race_version(snap)!=k[0] or not (
            stamp(snap["captured_utc"])<=stamp(item["captured_utc"])<stamp(snap["scheduled_start_utc"])
        ) or item["model_role"] not in paper.ROLES:
            raise ValueError("Orphan or late paper lock")
        if "strategy_id" in item:
            fixed=fixed_index.get((k[0],k[1],item["snapshot_sha256"]))
            if fixed is None or any(item[key]!=fixed[key] for key in ("model_id","captured_utc","marks","training_count")):
                raise ValueError("Budget and fixed control must use the same sealed forecast")
            if k[2]==win_odds.STRATEGY:
                odds=odds_index.get(snap["sha256"])
                if odds is None or win_odds.s6_lock(snap,fixed,odds)!=item:
                    raise ValueError("Unverified or invalid S6 win-odds lock")
            else:
                race_role=(k[:2],item["snapshot_sha256"])
                basis=(item["model_id"],item["training_count"],item["captured_utc"],canonical(item["probabilities"]))
                if race_role not in allocations:
                    allocations[race_role]=(basis,snap,{})
                old_basis,_,seen=allocations[race_role]
                if old_basis!=basis or item["strategy_id"] not in budget.STRATEGIES:
                    raise ValueError("Changed or forged paper allocation")
                seen[item["strategy_id"]]=item
        else:
            members={r["number"]:r.get("horse_name") for r in snap["runners"]}
            marks=item["marks"]
            if (len(marks)!=min(5,len(members)) or [x["mark"] for x in marks]!=list(paper.MARKS[:len(marks)])
                    or len({x["number"] for x in marks})!=len(marks)
                    or any(set(x)!={"mark","number","horse_name","probability"} or members.get(x["number"])!=x["horse_name"]
                           or not x["horse_name"] or type(x["probability"]) not in (int,float)
                           or not math.isfinite(x["probability"]) or not 0<=x["probability"]<=1 for x in marks)
                    or sorted(marks,key=lambda x:(-x["probability"],x["number"]))!=marks
                    or item["tickets"]!=paper.fixed(marks)
                    or set(item)!={"domain","race_id","scheduled_start_utc","captured_utc","snapshot_sha256",
                                   "model_id","model_role","training_count","marks","tickets","sha256"}):
                raise ValueError("Malformed signed paper ticket")
        ticket_index[item["sha256"]]=item
    for _,snap,seen in allocations.values():
        if set(seen)!=set(budget.STRATEGIES):
            raise ValueError("Only a complete signed five-strategy cohort may be published")
        first=next(iter(seen.values()))
        versions={x["diagnostics"].get("allocation_version") for x in seen.values()}
        if budget.SELECTIVE_VERSION in versions:
            version=budget.SELECTIVE_VERSION
        elif len(versions)==1:
            version=next(iter(versions))
        else:
            raise ValueError("Changed or forged paper allocation versions")
        expected=paper.budget_locks(snap,first["model_id"],first["model_role"],first["probabilities"],
                                    first["training_count"],stamp(first["captured_utc"]),allocation_version=version)
        if seen!={row["strategy_id"]:row for row in expected}:
            raise ValueError("Changed or forged paper allocation")
    seen_settlement=set()
    for item in stored_settlements:
        lock=ticket_index.get(item["ticket_sha256"])
        result=published_results.get(race_version(item))
        if (lock is None or result is None or result.get("paper") is None
                or item["ticket_sha256"] in seen_settlement or paper.settle(lock,result)!=item):
            raise ValueError("Orphan, altered or duplicate settlement")
        seen_settlement.add(item["ticket_sha256"])
    # Keep legacy views stable; correction batches are separate, atomic streams.
    # Recompute from immutable original tickets instead of accepting signed cash
    # amounts at face value. Consumers opt in to the effective view, not both.
    corrections=all_rows(root,"paper_corrections")
    effective_results=dict(published_results)
    settled_tickets={}
    for settlement in stored_settlements:
        settled_tickets.setdefault(race_version(settlement),[]).append(ticket_index[settlement["ticket_sha256"]])
    tickets_by_race={}
    for ticket in ticket_rows:
        tickets_by_race.setdefault(race_version(ticket),[]).append(ticket)
    touched=set()
    for item in corrections:
        version=race_version(item)
        previous=effective_results.get(version)
        tickets=settled_tickets.get(version,[])
        if (previous is None or previous.get("paper") is None
                or len(tickets)!=len(tickets_by_race.get(version,[]))
                or item!=paper.correction(previous,item["result"],tickets)):
            raise ValueError("Orphan, altered, duplicate or incomplete official correction")
        effective_results[version]=item["result"]
        touched.add(version)
    result_sets["paper_corrections"]=corrections
    result_sets["effective_results"]=list(effective_results.values())
    result_sets["effective_paper_settlements"]=[
        paper.settle(ticket_index[item["ticket_sha256"]],effective_results[race_version(item)])
        if race_version(item) in touched else item for item in stored_settlements]
    result_sets["results"]=list(published_results.values())
    result_sets["result_labels"]=paper.label_only([r for r in all_rows(root,"results") if r["finish"]])
    result_sets["pre_race_win_odds"]=odds_rows
    result_sets["market_locks"]=market_locks
    result_sets["paper_tickets"]=ticket_rows
    result_sets["paper_settlements"]=stored_settlements
    read_rows(root/EVALUATIONS)
    return result_sets
