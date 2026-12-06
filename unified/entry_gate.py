"""Prospective virtual G entries; historical replay is never a live ledger row."""
from . import core as c
from . import budget, pre_race_win_odds

STRATEGIES = {key:f"G{i}" for i,key in enumerate((*budget.STRATEGIES,pre_race_win_odds.STRATEGY),1)}
DECISIONS = "ledger/g_entry_decisions.jsonl"
SETTLEMENTS = "ledger/g_entry_settlements.jsonl"
VERSION = "confidence_first_card_v1"
# This repository is public. Enable persistence and export only in an
# owner-authorized private checkout, never by re-enabling this public runner.
PRIVATE_STORAGE_CONFIGURED = False
REPLAY_CUTOFF = "2026-12-06T06:10:18+00:00"


def key(ticket, snapshot):
    return (ticket["domain"], snapshot["venue_code"],
            c.stamp(ticket["scheduled_start_utc"]).astimezone(c.JST).date(),
            ticket["model_role"], STRATEGIES[ticket["strategy_id"]])


def decision(ticket, snapshot, used, tick):
    """No payouts, odds or results enter the participation rule."""
    strategy=ticket.get("strategy_id")
    if strategy not in STRATEGIES or not ticket["tickets"] or snapshot["pre_race_valid"] is not True:
        return None
    if (ticket["snapshot_sha256"]!=snapshot["sha256"] or c.race_version(ticket)!=c.race_version(snapshot)
        or not c.stamp(ticket["captured_utc"])<=tick<c.stamp(ticket["scheduled_start_utc"])):
        return None
    marks=ticket["marks"]
    rates=[m["probability"] for m in marks]
    if len(rates)<2 or ticket["model_id"]=="uniform_no_training_v1" or rates[0]-min(rates)<=1e-12:
        return None
    identity=key(ticket,snapshot)
    if rates[0]>=.30 and rates[0]-rates[1]>=.10-1e-12:
        state="qualified"
    elif identity not in used:
        state="comparison"
    else:
        state="pass"
    if state!="pass":
        used.add(identity)
    return c.signed({**c.base_record(snapshot,tick),"g_id":STRATEGIES[strategy],
                     "strategy_id":strategy,"model_id":ticket["model_id"],"model_role":ticket["model_role"],
                     "ticket_sha256":ticket["sha256"],"snapshot_sha256":snapshot["sha256"],
                     "status":state,"rule_version":VERSION})


def live(root, state):
    """Verify the live append-only decisions against the already audited S evidence."""
    stored=c.read_rows(root/DECISIONS)
    paid_rows=c.read_rows(root/SETTLEMENTS)
    if not stored and not paid_rows:
        return {},{},set()
    snapshots={s["sha256"]:s for s in state["snapshots"]}
    tickets={t["sha256"]:t for t in state["paper_tickets"]}
    paid={s["ticket_sha256"]:s for s in state["paper_settlements"]}
    used=set()
    decisions={}
    for row in stored:
        sha=row["ticket_sha256"]
        if sha in decisions or sha not in tickets or row["snapshot_sha256"] not in snapshots:
            raise ValueError("Duplicate or orphan G entry")
        tick=c.stamp(row["captured_utc"])
        if decision(tickets[sha],snapshots[row["snapshot_sha256"]],used,tick)!=row:
            raise ValueError("Invalid G decision")
        decisions[sha]=row
    settlements={}
    for row in paid_rows:
        sha=row["ticket_sha256"]
        if sha in settlements or sha not in decisions or sha not in paid or settle(decisions[sha],paid[sha])!=row:
            raise ValueError("Duplicate, orphan or invalid G settlement")
        settlements[sha]=row
    return decisions,settlements,used


def settle(row, official):
    if row["status"]=="pass":
        return None
    if (row["ticket_sha256"]!=official["ticket_sha256"]
        or not c.stamp(row["scheduled_start_utc"])<c.stamp(official["captured_utc"])):
        raise ValueError("G settlement does not reference the exact S ticket")
    return c.signed({**{k:row[k] for k in ("domain","race_id","scheduled_start_utc","g_id","ticket_sha256")},
                     "captured_utc":official["captured_utc"],"entry_sha256":row["sha256"],
                     "source_settlement_sha256":official["sha256"],"outcomes":official["outcomes"]})


def report(root,state):
    """Replay pre-launch S locks separately and never mix them with live entries."""
    actual,settled,_=live(root,state)
    snapshots={s["sha256"]:s for s in state["snapshots"]}
    official={s["ticket_sha256"]:s for s in state["paper_settlements"]}
    # Fixed boundary prevents history silently growing on missed live capture.
    cutoff=c.stamp(REPLAY_CUTOFF)
    used=set()
    out=[]
    for t in sorted(state["paper_tickets"],key=lambda t:(t["captured_utc"],t["domain"],t["race_id"],t["sha256"])):
        if t.get("strategy_id") not in STRATEGIES:
            continue
        sha=t["sha256"]
        if sha in actual:
            row=actual[sha]; result=settled.get(sha); mode="live"
        elif c.stamp(t["captured_utc"])<cutoff:
            snapshot=snapshots[t["snapshot_sha256"]]
            row=decision(t,snapshot,used,c.stamp(t["captured_utc"]))
            result=settle(row,official[sha]) if row is not None and sha in official else None
            mode="replay"
        else:
            continue
        if row is None:
            continue
        amounts=None
        if result:
            outcomes=result["outcomes"]
            amounts={k:sum(o[k] for o in outcomes) for k in ("stake_jpy","refund_jpy","payout_jpy","hits")}
        out.append({**{k:row[k] for k in ("domain","race_id","scheduled_start_utc","g_id","model_id","model_role","status")},
                    "mode":mode,"settlement":amounts,"top_win_pct":round(t["marks"][0]["probability"]*100,1),
                    "lead_pct":round((t["marks"][0]["probability"]-t["marks"][1]["probability"])*100,1)})
    return out
