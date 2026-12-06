"""Read-only, ledger-backed projection for the public unified dashboard."""
import math
import re
from collections import defaultdict, deque

from . import autonomous, core as c, jra, kairi, nar, market_benchmark, paper
from .source import SourceError

VENUES = {
    "jra": dict(zip((f"{n:02d}" for n in range(1, 11)),
                    ("札幌", "函館", "福島", "新潟", "東京", "中山", "中京", "京都", "阪神", "小倉"))),
    "nar": dict(zip(("10", "11", "18", "19", "20", "21", "22", "23", "24", "27", "28", "31", "32", "36"),
                    ("盛岡", "水沢", "浦和", "船橋", "大井", "川崎", "金沢", "笠松", "名古屋", "園田",
                     "姫路", "高知", "佐賀", "門別"))),
}
ACTIONS = "https://github.com/RYOkeiba/keiba-organism/actions"
STRATEGY_ORDER = {"fixed100": 0}
WITHHELD = "予想保留：全頭同率"
SAFE_CODE = re.compile(r"[A-Za-z0-9_-]{1,64}\Z")
SHA = re.compile(r"(?:[0-9a-f]{40}|[0-9a-f]{64})\Z")


def _project(row, keys):
    return {key: row[key] for key in keys if key in row}


def _verified(root, name):
    row = c.read_json(root / "ledger" / (name + ".json"), {})
    if row:
        c.verify(row)
    return row


def _kairi_today(root, generated):
    """Date-bound editorial copy from the same GitHub file as the public card."""
    try:
        row = c.read_json(root / "docs/kairi_today.json")
        if not isinstance(row,dict) or row.get("date")!=generated.astimezone(c.JST).date().isoformat():
            return None
        for key, limit in (("title",120),("what",240),("why",320)):
            if not isinstance(row.get(key),str) or not 1<=len(row[key])<=limit:
                return None
        if not re.fullmatch(r"https://www[.]jra[.]go[.]jp/news/[0-9]{6}/[0-9]{6}[.]html",row["notice_url"]):
            return None
        entries=row["races"]
        if not isinstance(entries,list) or not 1<=len(entries)<=12:
            return None
        for e in entries:
            if (not isinstance(e.get("race"),str) or not 1<=len(e["race"])<=14
                    or not isinstance(e.get("horse"),str) or not 1<=len(e["horse"])<=50
                    or type(e.get("number")) is not int or not 1<=e["number"]<=30
                    or not re.fullmatch(r"https://(?:sp|app|www)[.]jra[.]jp/JRADB/accessD[.]html[?]CNAME=[A-Za-z0-9/%]+",e["card_url"])):
                return None
        return {k:row[k] for k in ("date","title","what","why","notice_url")} | {
            "races":[{k:e[k] for k in ("race","number","horse","card_url")} for e in entries]}
    except (OSError,ValueError,AttributeError,KeyError,TypeError):
        return None  # Optional editorial items must never break race publication.


def _kairi_collection(root):
    """Read verified collector telemetry; never export source rows or errors."""
    try:
        row = c.read_json(root / "kairi_data/status.json")
        if row is None:
            return None
        c.verify(row)
        if row["domain"] != "jra":
            return None
        created = c.iso(c.stamp(row["created_utc"]))
        block = row["collection"]
        if block["status"] not in ("ok", "partial"):
            return None
        known = block["known"]
        added = block.get("added")
        counts = {}
        for key in ("official_fan_vote", "retirement_notice_review", "race_change_notice_review",
                    "jockey_event_review"):
            value = known.get(key)
            if type(value) is int and value >= 0:
                counts[key] = value
        result = {"created_utc": created, "status": block["status"], "known": counts,
                  "added": added if type(added) is int and added >= 0 else None}
        attention = row.get("attention")
        if isinstance(attention, dict) and attention.get("version") == "attention_v1":
            src = attention.get("counts")
            keys = ("30", "50", "75", "90", "unrated")
            if isinstance(src, dict) and all(type(src.get(k)) is int and src[k] >= 0 for k in keys):
                result["attention_counts"] = {k: src[k] for k in keys}
        return result
    except (OSError, ValueError, TypeError, KeyError, AttributeError, OverflowError):
        # An optional research status document must not block today's dashboard.
        return None


def _settlement(row):
    if row is None:
        return None
    outcomes = [_project(r, ("kind", "tickets", "hits", "stake_jpy", "refund_jpy", "payout_jpy"))
                for r in row["outcomes"]]
    money = {key: sum(r[key] for r in outcomes) for key in ("stake_jpy", "refund_jpy", "payout_jpy")}
    return {**money, "net_jpy": money["refund_jpy"] + money["payout_jpy"] - money["stake_jpy"],
            "captured_utc": row["captured_utc"], "sha256": row["sha256"],
            "result_sha256": row["result_sha256"], "outcomes": outcomes}


def is_uniform(row):
    """An all-field tie is a research benchmark, not a horse ranking."""
    if row.get("model_id") == "uniform_no_training_v1":
        return True
    values = row.get("probabilities")
    if not isinstance(values, dict) or len(values) < 2:
        return False
    probs = list(values.values())
    return all(type(x) in (int, float) and math.isfinite(x) for x in probs) and max(probs)-min(probs) <= 1e-12


def verified_ticket_payouts(tickets, row, result):
    """Use only the exact official result cited by the original settlement."""
    if not row or not result or not result.get("paper") or row.get("result_sha256") != result.get("sha256"):
        return None
    actual = paper.validate_official(result["paper"])
    sums = defaultdict(lambda: [0, 0, 0, 0, 0])
    wins = []
    try:
        for t in tickets:
            k, n, stake = t["kind"], tuple(t["numbers"]), t["stake_jpy"]
            if type(stake) is not int or stake <= 0 or stake % 100:
                return None
            row_out = sums[k]
            row_out[0] += stake
            row_out[4] += 1
            if k in actual["void_types"] or set(n).intersection(actual["refunds"][k]):
                row_out[1] += stake
                continue
            quote = next((x["amount_jpy"] for x in actual["payouts"][k] if tuple(x["numbers"]) == n), 0)
            if quote:
                payout = quote * (stake // 100)
                row_out[2] += payout
                row_out[3] += 1
                wins.append({"kind": k, "numbers": list(n), "stake_jpy": stake,
                             "payout_jpy": payout, "official_per_100_jpy": quote})
        expected = {x["kind"]: [x[k] for k in ("stake_jpy","refund_jpy","payout_jpy","hits","tickets")]
                    for x in row["outcomes"]}
        if len(expected) != len(row["outcomes"]) or dict(sums) != expected:
            return None
    except (KeyError, TypeError, ValueError):
        return None
    return wins


def _ticket(row, settlements, frames, result=None):
    diag = row.get("diagnostics", {})
    withheld = is_uniform(row)
    original = settlements.get(row["sha256"])
    settled = _settlement(original)
    if settled and not withheld:
        hits = verified_ticket_payouts(row.get("tickets",[]), original, result)
        if hits is not None:
            settled["winning_tickets"] = hits
    return {
        **_project(row, ("model_id", "model_role", "captured_utc", "snapshot_sha256", "sha256",
                         "training_count")),
        "tickets": [] if withheld else row.get("tickets", []),
        "allocation_reason": None if withheld else row.get("allocation_reason"),
        "forecast_status": "withheld_uniform" if withheld else "published",
        "marks": [] if withheld else [{**mark, "frame": frames.get(mark["number"])} for mark in row["marks"]],
        "strategy_id": row.get("strategy_id", "fixed100"),
        "allocation_version": diag.get("allocation_version", "legacy") if "strategy_id" in row else "fixed100",
        "regime": diag.get("regime"), "entropy": diag.get("entropy"),
        "settlement": settled,
    }


def _official_race_links(race):
    """Expose verified official deep links, never arbitrary ledger URLs."""
    if not any(race.get(key) for key in ("card_url", "result_url")):
        return {}
    try:
        if race["domain"] == "jra":
            day, venue, meeting, meeting_day, n, _ = jra.race_context(race)
            identity = jra.row_identity(day, venue, meeting, meeting_day, n)
            links = ((key, jra.locator(race.get(key), path, identity))
                     for key, path in (("card_url", jra.D), ("result_url", jra.S)))
            return {key: value for key, value in links if value}
        if race["domain"] == "nar":
            day, venue, n, _ = nar._identity(race)
            return {key: race[key] for key, path in (("card_url", "DebaTable"), ("result_url", "RaceMarkTable"))
                    if race.get(key) == nar._url(path, day, venue, n)}
    except (SourceError, ValueError, TypeError, KeyError):
        pass
    return {}


def _race(race, snapshots, results, by_version, settlements, capture):
    version = c.race_version(race)
    snapshot, result = snapshots.get(version, {}), results.get(version, {})
    runners = [_project(row, ("number", "frame", "horse_name", "weight_carried", "horse_weight")) for row in snapshot.get("runners", ())]
    roster = {row["number"]: row for row in runners}
    frames = {num: row.get("frame") for num, row in roster.items()}
    portfolios = sorted(
        (_ticket(row, settlements, frames, result) for row in by_version.get(version, [])),
        key=lambda row: (row["model_role"] != "baseline", row["model_id"],
                         STRATEGY_ORDER.get(row["strategy_id"], 1), row["strategy_id"], row["sha256"]),
    )
    primary = next((row for row in portfolios if row["strategy_id"] == "fixed100"
                    and row["model_role"] == "baseline"), {})
    cap = capture.get(version, {})
    if race.get("cancelled"):
        status = "cancelled"
    elif portfolios:
        status = "settled" if all(row["settlement"] is not None for row in portfolios) else "locked"
    elif result:
        status = "result_only"
    elif snapshot.get("pre_race_valid") is True:
        status = "captured_incomplete"
    elif snapshot.get("pre_race_valid") is False:
        status = "missed_window"
    else:
        status = "unconfirmed" if race.get("status") == "unconfirmed" else "pending"
    top_finish = sorted((_project(r, ("number", "place")) for r in result.get("finish", ())
                         if r["place"] <= 3), key=lambda r: (r["place"], r["number"]))
    for entry in top_finish:
        entry.update(_project(roster.get(entry["number"], {}), ("frame", "horse_name")))
    settled = primary.get("settlement") or {}
    diag = next((row for row in portfolios if row["model_role"] == "baseline" and row["entropy"] is not None), {})
    return {
        **_project(race, ("domain", "race_id", "race_number", "venue_code", "grade", "surface",
                          "distance", "scheduled_start_utc", "pre_race_snapshot_window")),
        **_official_race_links(race),
        "venue": VENUES[race["domain"]].get(race["venue_code"], race["venue_code"]),
        "race_no": race["race_number"],
        "scheduled_start_jst": c.stamp(race["scheduled_start_utc"]).astimezone(c.JST).isoformat(),
        "status": status,
        "captured_utc": snapshot.get("captured_utc"),
        "pre_race_valid": snapshot.get("pre_race_valid"),
        "locked_utc": primary.get("captured_utc"),
        "snapshot_sha256": snapshot.get("sha256"),
        "result_captured_utc": result.get("captured_utc"),
        "result_sha256": result.get("sha256"),
        "official_finish_confirmed": bool(
            not race.get("cancelled") and result.get("captured_utc")
            and re.fullmatch(r"[a-f0-9]{64}", result.get("sha256") or "")
            and c.stamp(result["captured_utc"]) >= c.stamp(race["scheduled_start_utc"])
            and any(entry["place"] == 1 for entry in top_finish)
        ),
        "run_id": _run_id(cap.get("run_id")),
        "model_id": primary.get("model_id"),
        "marks": primary.get("marks", []),
        "runners": runners, "regime": diag.get("regime"), "entropy": diag.get("entropy"),
        "top_finish": top_finish,
        "portfolios": portfolios,
        **{key: settled.get(key) for key in ("stake_jpy", "refund_jpy", "payout_jpy", "net_jpy")},
    }


def _run_id(value):
    value = str(value)
    return value if re.fullmatch(r"[1-9][0-9]{0,19}", value) else None


def _run_url(value):
    run_id = _run_id(value)
    return f"{ACTIONS}/runs/{run_id}" if run_id else None


def _incident(row):
    # Do not publish operational exception text, URL parameters, or arbitrary payloads.
    public = _project(row, ("captured_utc", "domain", "venue_code", "race_id", "scheduled_start_utc"))
    for key in ("stage", "type"):
        value = row.get(key)
        public[key] = value if isinstance(value, str) and SAFE_CODE.fullmatch(value) else "unknown"
    public["run_id"] = _run_id(row.get("run_id"))
    public["run_url"] = _run_url(row.get("run_id"))
    return public


def _research_queue(root, report):
    prereg = c.read_json(root/"ledger/research_queue.json", {})
    evidence = defaultdict(dict)
    for domain, block in report.get("domains", {}).items():
        for finding in block.get("hypotheses", ()):
            evidence[finding["id"]][domain] = _project(finding, ("status", "reason", "assessment", "replication"))
    return [{**_project(row, ("id", "category", "slice", "expected", "assessment_period", "replication_period")),
             "verdicts": evidence[row["id"]]} for row in prereg.get("hypotheses", ())]


def _analytics(races):
    cohorts = defaultdict(list)
    for race in races:
        per_race = defaultdict(list)
        for portfolio in race["portfolios"]:
            if portfolio["settlement"] is not None:
                per_race[(portfolio["model_role"], portfolio["strategy_id"])].append(portfolio["settlement"])
        for (role, strategy), outcomes in per_race.items():
            if len(outcomes) != 1:
                continue  # Ambiguous candidates are not consolidated into one race.
            for scope in ("total", race["domain"]):
                cohorts[(scope, role, strategy)].append((race, outcomes[0]))
    result = []
    for (scope, role, strategy), events in sorted(cohorts.items()):
        # Settle chronology, with deterministic tie-breaker.
        events.sort(key=lambda item: (c.stamp(item[0]["scheduled_start_utc"]), item[0]["race_id"]))
        peak = equity = 0
        recent = deque(maxlen=20)
        points = []
        splits = {name: defaultdict(lambda: [0, 0, 0, 0])
                  for name in ("venue", "surface", "distance", "market")}
        def add(kind, key, stake, refund, payout):
            row = splits[kind][key]
            row[0] += stake
            row[1] += refund
            row[2] += payout
            row[3] += payout + refund - stake
        for race, outcome in events:
            stake, refund, payout, net = (outcome[k] for k in ("stake_jpy", "refund_jpy", "payout_jpy", "net_jpy"))
            risk = stake-refund
            equity += net
            peak = max(peak, equity)
            if risk > 0:
                recent.append((risk, net, bool(payout)))
            denom = sum(x[0] for x in recent)
            started = race["scheduled_start_jst"]
            # Short rolling windows are labeled with their actual sample size.
            points.append({"race_id": race["race_id"], "jst": started, "equity_jpy": equity,
                           "drawdown_jpy": peak-equity, "rolling_n": len(recent),
                           "rolling_roi_pct": round(100*sum(x[1] for x in recent)/denom, 4) if denom else None,
                           "rolling_hit_rate_pct": round(100*sum(x[2] for x in recent)/len(recent), 4) if recent else None})
            for key in ("venue", "surface", "distance"):
                add(key,str(race.get(key) or "未計測"),stake,refund,payout)
            for market in outcome["outcomes"]:
                add("market",market["kind"],market["stake_jpy"],market["refund_jpy"],market["payout_jpy"])
        columns = ("stake_jpy", "refund_jpy", "payout_jpy", "net_jpy")
        result.append({"scope": scope, "model_role": role, "strategy_id": strategy, "points": points,
                       "breakdown": {key: [{"key": name, **dict(zip(columns, values, strict=True))}
                                           for name, values in sorted(items.items())]
                                     for key, items in splits.items()}})
    return result


def _sealed_calibration(state, model_info):
    """Display-only top-label calibration from officially settled sealed v4 forecasts."""
    snapshots = {c.race_version(row) for row in state["snapshots"] if row.get("pre_race_valid") is True}
    results = {c.race_version(row): row for row in sorted(state["results"], key=lambda r: c.stamp(r["captured_utc"]))}
    groups = defaultdict(list)
    for row in state["paper_tickets"]:
        if row.get("model_role") == "shadow" and row.get("strategy_id") is None:
            groups[(row["domain"],row["race_id"],row["model_id"])].append(row)
    out = {}
    for domain, info in model_info.items():
        model = info.get("candidate_model")
        if model != "race_relative_calibrated_v4":
            out[domain] = {"model_id": model, "races": 0, "bins": []}
            continue
        bins = defaultdict(list)
        for (market, _, model_id), entries in groups.items():
            if (market, model_id) != (domain, model) or len(entries) != 1:
                continue
            ticket = entries[0]
            version = c.race_version(ticket)
            result = results.get(version)
            if result is None or version not in snapshots or c.stamp(ticket["captured_utc"]) >= c.stamp(ticket["scheduled_start_utc"]):
                continue
            winners = [x["number"] for x in result.get("finish", ()) if x["place"] == 1]
            p = ticket.get("probabilities", {})
            field = {x["number"] for x in result["finish"]}
            if len(winners) != 1 or not p or field != {int(n) for n in p}:
                continue
            number, confidence = max(p.items(), key=lambda pair: (pair[1], -int(pair[0])))
            if not math.isfinite(confidence) or not 0 <= confidence <= 1:
                continue
            bins[min(9, int(confidence*10))].append((confidence, int(number)==winners[0]))
        count = sum(map(len, bins.values()))
        out[domain] = {"model_id": model, "races": count, "bins": [
            {"bucket": i, "predicted": math.fsum(v[0] for v in rows)/len(rows),
             "observed": sum(v[1] for v in rows)/len(rows), "count": len(rows)}
            for i, rows in sorted(bins.items())] if count>=30 else []}
    return out


def public_paper_records(state):
    """Display only: remove the uniform control portfolios and their accounting rows."""
    tickets = [t for t in state["paper_tickets"] if not is_uniform(t)]
    allowed = {t["sha256"] for t in tickets}
    return tickets, [s for s in state["paper_settlements"] if s["ticket_sha256"] in allowed]


def fixed_public_summary(tickets, settlements):
    from .paper import KINDS
    fixed = {row["sha256"]: row for row in tickets if "strategy_id" not in row}
    groups = defaultdict(list)
    for settlement in settlements:
        ticket = fixed.get(settlement["ticket_sha256"])
        if not ticket:
            continue
        for scope in ("total", ticket["domain"]):
            for item in settlement["outcomes"]:
                if item["kind"] in KINDS:
                    groups[(scope, ticket["model_id"], ticket["model_role"], item["kind"])].append((ticket, item))
    out = []
    for (scope, model, role, kind), rows in sorted(groups.items()):
        outcomes = [o for t,o in sorted(rows, key=lambda x: (c.stamp(x[0]["scheduled_start_utc"]), x[0]["race_id"]))]
        stake, refund, payout = (sum(x[k] for x in outcomes) for k in ("stake_jpy","refund_jpy","payout_jpy"))
        risk = stake-refund
        at_risk = sum(x["stake_jpy"] > x["refund_jpy"] for x in outcomes)
        hits = sum(bool(x["hits"]) for x in outcomes)
        balance = peak = drawdown = 0
        for x in outcomes:
            balance += x["payout_jpy"]+x["refund_jpy"]-x["stake_jpy"]
            peak = max(peak, balance)
            drawdown = max(drawdown, peak-balance)
        out.append({"scope":scope,"model_id":model,"model_role":role,"cohort":"非同率のみ",
                    "kind":kind,"eligible_races":len(outcomes),"hit_count":hits,
                    "hit_rate_pct":100*hits/at_risk if at_risk else None,
                    "total_stake_jpy":stake,"total_refund_jpy":refund,"total_payout_jpy":payout,
                    "net_profit_jpy":balance,"roi_pct":100*balance/risk if risk else None,
                    "max_drawdown_jpy":drawdown})
    return out


def build_dashboard_data(root, *, plan=None, state=None, now=None, source_commit=None,
                         budget_summary=None, fixed_summary=None):
    """Build JSON values only; callers own output, transactions and deploys."""
    if plan is None:
        plan = c.validated_plan(root)
    if state is None:
        state = c.inspect(root)
    snapshots = {c.race_version(row): row for row in state["snapshots"]}
    results = {c.race_version(row): row for row in sorted(
        state["results"], key=lambda row: c.stamp(row["captured_utc"]))}
    tickets, settled = public_paper_records(state)
    settlements = {row["ticket_sha256"]: row for row in settled}
    by_version = defaultdict(list)
    for row in tickets:
        by_version[c.race_version(row)].append(row)
    capture = {}
    for row in sorted(c.read_rows(root / "ledger/capture_status.jsonl"),
                      key=lambda value: c.stamp(value["captured_utc"])):
        capture[c.race_version(row)] = row
    # Active plan wins over revisions; archived races retain their latest signed schedule.
    races = {}
    for row in sorted(state["schedule"], key=lambda row: c.stamp(row["captured_utc"])):
        races[row["domain"], row["race_id"]] = row
    for row in plan["races"]:
        races[row["domain"], row["race_id"]] = row
    race_rows = [_race(row, snapshots, results, by_version, settlements, capture)
                 for row in sorted(races.values(), key=lambda row: (c.stamp(row["scheduled_start_utc"]),
                                                                    row["domain"], row["race_id"]))]
    # Independently attest expected row counts from the validated current
    # plan. An empty/incomplete display must not be mistaken for day close.
    scheduled_by_day = defaultdict(lambda: {"jra": 0, "nar": 0})
    for row in plan["races"]:
        local_day = c.stamp(row["scheduled_start_utc"]).astimezone(c.JST).date().isoformat()
        scheduled_by_day[local_day][row["domain"]] += 1
    versions = {c.race_version(row) for row in races.values() if not row.get("cancelled")}
    market, market_comparison = market_benchmark.report(state, versions, snapshots, results)
    for row in race_rows:
        row["market_forecast"] = market.get(c.race_version(row))
    if budget_summary is None:
        from .budget_metrics import evaluate_budget
        budget_summary = evaluate_budget(tickets, settled)
    if fixed_summary is None:
        fixed_summary = fixed_public_summary(tickets, settled)
    learning = autonomous.previous(root) or {}
    models = {domain: _project(learning.get("domains", {}).get(domain, {}), (
        "active_model", "candidate_model", "eligible_settled", "training_ready", "evaluation", "drift",
        "promotion_utc")) for domain in c.DOMAINS}
    for domain, m in models.items():
        # The original benchmark is the starting generation, not a promotion.
        # Only recorded production activations advance the number, never shadows.
        lineage = learning.get("domains", {}).get(domain)
        if lineage is not None:
            m["generation"] = 1 + len(autonomous._activation_history(lineage))
        if m.get("active_model") == autonomous.UNIFORM:
            m["active_model"] = None
        if "evaluation" in m:
            e = m["evaluation"]
            comparisons = {k:v for k,v in e.get("comparisons", {}).items()
                           if k != "uniform" and (k != "active" or m.get("active_model"))}
            m["evaluation"] = {**e,"comparisons":comparisons}
    study = _verified(root, "study_report")
    incidents = sorted(c.read_rows(root / c.INCIDENTS), key=lambda row: c.stamp(row["captured_utc"]))
    generated = c.stamp(c.iso(now if now is not None else c.now()))
    capture_items = sorted(capture.values(), key=lambda row: c.stamp(row["captured_utc"]), reverse=True)
    from . import entry_gate
    return {
        "schema_version": 1,
        "g_entries": entry_gate.report(root,state) if entry_gate.PRIVATE_STORAGE_CONFIGURED else [],
        "g_entries_available": entry_gate.PRIVATE_STORAGE_CONFIGURED,
        "generated_at": c.iso(generated),
        "generated_at_jst": generated.astimezone(c.JST).isoformat(),
        "source_commit": source_commit if isinstance(source_commit, str) and SHA.fullmatch(source_commit) else None,
        "races": race_rows,
        "strategies": budget_summary.get("cohort_metrics", []),
        "strategy_totals": budget_summary.get("metrics", []),
        "recommendations": budget_summary.get("cohort_recommendations", []),
        "fixed100": fixed_summary,
        "analytics": _analytics(race_rows),
        "research_queue": _research_queue(root, study),
        "models": models,
        "market_comparison": market_comparison,
        "kairi_research": {**kairi.intake(state), "collection": _kairi_collection(root)},
        "kairi_today": _kairi_today(root,generated),
        "calibration_bins": _sealed_calibration(state, models),
        "study": _project(study, ("as_of_utc", "candidate_captured_races", "domains", "promotion_eligible",
                                  "quality", "sealed_races_excluded", "settled_dataset_sha256", "source_commit",
                                  "study_only", "dirt_transfer")),
        "operations": {
            "coverage": {**plan.get("coverage", {}), "day_close": {
                "counts": dict(scheduled_by_day), "plan_generated_utc": plan.get("generated_utc"),
            }},
            "schedule_day_counts": dict(scheduled_by_day),
            "captured_races": sum(row["pre_race_valid"] is True for row in race_rows),
            "settled_races": sum(row["status"] == "settled" for row in race_rows),
            "horizon_start_jst": plan.get("horizon_start_jst"),
            "horizon_end_jst": plan.get("horizon_end_jst"),
            "plan_generated_utc": plan.get("generated_utc"),
            "capture_statuses": [{**_project(row, ("domain", "race_id", "status", "captured_utc",
                                                    "scheduled_start_utc")), "run_id": _run_id(row.get("run_id"))}
                                 for row in capture_items[:50]],
            "incident_count": len(incidents),
            "workflow_links": {key: f"{ACTIONS}/workflows/unified_{key}.yml"
                               for key in ("runner", "study", "pages", "planner")},
            "latest_capture_run_url": next((_run_url(row.get("run_id")) for row in capture_items
                                            if _run_id(row.get("run_id"))), None),
            "incidents": [_incident(row) for row in reversed(incidents[-20:])],
            "evaluation_min": learning.get("evaluation_min"),
            "training_min": learning.get("training_min"),
            "auto_promote": learning.get("auto_promote"),
        },
    }
