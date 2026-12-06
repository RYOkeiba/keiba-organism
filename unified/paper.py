"""Fixed-unit, paper-only morning marks and post-race virtual accounting."""
from collections import defaultdict
import math

from .budget import ALLOCATION_VERSION

KINDS={"win":1,"place":1,"quinella":2,"wide":2,"trio":3}
LABELS={"win":"単勝","place":"複勝","quinella":"馬連","wide":"ワイド","trio":"三連複"}
ROLES=("baseline","shadow")
MARKS="◎○▲△★"
UNIT=100
LABEL_FIELDS=("domain","race_id","scheduled_start_utc","captured_utc","finish")


def label_only(rows):
    """Reduce stored official records and revisions to the model's exact label contract."""
    from . import core as c
    latest={}
    for row in sorted(rows,key=lambda row:c.stamp(row["captured_utc"])):
        key=c.race_version(row)
        # The earliest observation for an identical result establishes its PIT availability.
        if key in latest and latest[key]["finish"]==row["finish"]:
            continue
        latest[key]={k:row[k] for k in LABEL_FIELDS}
    return list(latest.values())


def validate_official(paper):
    if not isinstance(paper,dict) or set(paper)!={"payouts","refunds","void_types"}:
        raise ValueError("Unrecognized settlement evidence")
    if not isinstance(paper["payouts"],dict) or set(paper["payouts"])!=set(KINDS):
        raise ValueError("Incomplete official payout market coverage")
    if not isinstance(paper["refunds"],dict) or set(paper["refunds"])!=set(KINDS):
        raise ValueError("Incomplete refund coverage")
    void=paper["void_types"]
    if not isinstance(void,list) or any(not isinstance(k,str) or k not in KINDS for k in void) or len(set(void))!=len(void):
        raise ValueError("Invalid pool void evidence")
    for kind,arity in KINDS.items():
        rows=paper["payouts"][kind]
        refunds=paper["refunds"][kind]
        if not isinstance(rows,list) or not isinstance(refunds,list) or any(
            type(n) is not int or not 1<=n<=30 for n in refunds
        ) or len(refunds)!=len(set(refunds)):
            raise ValueError("Invalid refunded horse numbers")
        if bool(rows)==(kind in void):
            raise ValueError("Market must have official winners or an explicit void")
        used=set()
        for row in rows:
            if not isinstance(row,dict) or set(row)!={"numbers","amount_jpy"}:
                raise ValueError("Unrecognized official payout row")
            n=row["numbers"]
            amount=row["amount_jpy"]
            if (not isinstance(n,list) or len(n)!=arity or any(type(x) is not int or not 1<=x<=30 for x in n)
                    or n!=sorted(set(n)) or tuple(n) in used or set(n)&set(refunds)
                    or type(amount) is not int or not 1<=amount<=100_000_000):
                raise ValueError("Invalid or contradictory official payout")
            used.add(tuple(n))
    return paper


def all_pools_void(official):
    """A zero-finisher record is not a label, nor evidence absent all five pools."""
    return official is not None and set(validate_official(official)["void_types"]) == set(KINDS)


def fixed(marks):
    numbers=[m["number"] for m in marks]
    pattern={"win":[(0,)],"place":[(0,)],"quinella":[(0,i) for i in (1,2,3)],
             "wide":[(0,i) for i in (1,2)],"trio":[(0,1,i) for i in (2,3,4)]}
    return [{"kind":kind,"numbers":sorted(numbers[i] for i in item),"stake_jpy":UNIT}
            for kind,combos in pattern.items() for item in combos if max(item)<len(numbers)]


def lock(snapshot, model_id, role, probabilities, training_count, captured):
    from . import core as c
    if snapshot["pre_race_valid"] is not True:
        return None
    source=c.stamp(snapshot["captured_utc"])
    start=c.stamp(snapshot["scheduled_start_utc"])
    if not source<=captured<start or not source<start:
        return None
    if role not in ROLES or not isinstance(model_id,str) or not model_id or type(training_count) is not int or training_count<0:
        raise ValueError("Invalid paper model descriptor")
    c.verify(snapshot)
    participants={r["number"]:r.get("horse_name") for r in snapshot["runners"]}
    # Legacy snapshots did not record names. No retrospective attribution is allowed.
    if any(not isinstance(name,str) or not name.strip() for name in participants.values()):
        return None
    if (set(probabilities)!={str(n) for n in participants} or any(type(value) not in (int,float)
            or not math.isfinite(value) or not 0<=value<=1 for value in probabilities.values())
            or not math.isclose(math.fsum(probabilities.values()),1,rel_tol=1e-10)):
        raise ValueError("Incomplete or non-finite model probabilities")
    best=sorted(participants,key=lambda n:(-probabilities[str(n)],n))
    marks=[{"mark":mark,"number":n,"horse_name":participants[n],"probability":probabilities[str(n)]}
           for mark,n in zip(MARKS,best)]
    data={k:snapshot[k] for k in ("domain","race_id","scheduled_start_utc")}
    data.update(captured_utc=c.iso(captured),snapshot_sha256=snapshot["sha256"],model_id=model_id,
                model_role=role,training_count=training_count,marks=marks,tickets=fixed(marks))
    return c.signed(data)


def budget_locks(snapshot, model_id, role, probabilities, training_count, captured, *, allocation_version=ALLOCATION_VERSION):
    """Freeze all policies together, with a shared forecast and no outcome inputs."""
    from . import core as c
    from .budget import SELECTIVE_VERSION, SELECTIVE_STRATEGIES, live_allocation_version, recommend
    if allocation_version==SELECTIVE_VERSION and live_allocation_version(captured)!=SELECTIVE_VERSION:
        raise ValueError("Optimized paper allocation predates authorized activation")
    base=lock(snapshot,model_id,role,probabilities,training_count,captured)
    if base is None:
        return []
    allocations=recommend(probabilities, allocation_version=allocation_version)
    # The entire v2 diagnostics payload contributes to the immutable receipt
    # hash. Keep that exact payload for S2 and S3, not just the ticket amounts.
    v2=recommend(probabilities, allocation_version=ALLOCATION_VERSION) if allocation_version==SELECTIVE_VERSION else None
    common={k:v for k,v in base.items() if k not in {"sha256","tickets"}}
    records=[]
    for strategy in allocations["strategies"]:
        cohort=v2 if v2 is not None and strategy not in SELECTIVE_STRATEGIES else allocations
        value=cohort["strategies"][strategy]
        wager=sum(t["stake_jpy"] for t in value["tickets"])
        if wager>10_000 or (allocation_version is not None and wager!=10_000):
            raise ValueError("Invalid virtual budget")
        if any(type(t["stake_jpy"]) is not int or t["stake_jpy"]<=0 or t["stake_jpy"]%100
               for t in value["tickets"]):
            raise ValueError("Ticket violates fixed 100-JPY budget units")
        records.append(c.signed({**common,"strategy_id":strategy,
                        "allowed_budget_jpy":10_000,"unspent_cash_jpy":10_000-wager,
                        "allocation_reason":value["allocation_reason"],"diagnostics":cohort["diagnostics"],
                        "probabilities":probabilities,"tickets":value["tickets"]}))
    return records



def settle(ticket, result):
    from . import core as c
    c.verify(ticket)
    c.verify(result)
    if c.race_version(ticket)!=c.race_version(result):
        raise ValueError("Ticket result revision mismatch")
    start=c.stamp(ticket["scheduled_start_utc"])
    captured=c.stamp(result["captured_utc"])
    if not c.stamp(ticket["captured_utc"])<start or captured<start+c.dt.timedelta(minutes=30):
        raise ValueError("Paper timings violate pre/post ordering")
    official=validate_official(result["paper"])
    result_rows={}
    for row in ticket["tickets"]:
        kind=row["kind"]
        numbers=tuple(row["numbers"])
        unit=row["stake_jpy"]
        if type(unit) is not int or unit<=0 or unit%UNIT or (ticket.get("strategy_id") is None and unit!=UNIT):
            raise ValueError("Non-fixed paper stake")
        item=result_rows.setdefault(kind,{"kind":kind,"stake_jpy":0,"refund_jpy":0,"payout_jpy":0,"hits":0,"tickets":0})
        item["stake_jpy"]+=unit
        item["tickets"]+=1
        if kind in official["void_types"] or set(numbers)&set(official["refunds"][kind]):
            item["refund_jpy"]+=unit
        else:
            win=next((r["amount_jpy"] for r in official["payouts"][kind] if tuple(r["numbers"])==numbers),0)
            item["payout_jpy"]+=win*(unit//UNIT)
            item["hits"]+=bool(win)
    data={k:ticket[k] for k in ("domain","race_id","scheduled_start_utc","model_id","model_role")}
    data.update(captured_utc=result["captured_utc"], ticket_sha256=ticket["sha256"],result_sha256=result["sha256"],
                outcomes=list(result_rows.values()))
    if "strategy_id" in ticket:
        data["strategy_id"]=ticket["strategy_id"]
    return c.signed(data)


def correction(previous, replacement, tickets):
    """Return one atomic, signed official correction and its exact portfolio deltas.

    The replacement must have been verified against the official source by the
    ingest caller. This builder does not poll, infer corrections, or write.
    """
    from . import core as c
    c.verify(previous)
    c.verify(replacement)
    allowed={"finish","paper","captured_utc","sha256"}
    if ({k:v for k,v in previous.items() if k not in allowed} !=
            {k:v for k,v in replacement.items() if k not in allowed}):
        raise ValueError("Correction changes immutable race identity")
    if c.stamp(replacement["captured_utc"])<=c.stamp(previous["captured_utc"]):
        raise ValueError("Correction observation must follow its predecessor")
    before, after=validate_official(previous["paper"]),validate_official(replacement["paper"])
    def economics(official):
        return ({k:{tuple(row["numbers"]):row["amount_jpy"] for row in official["payouts"][k]} for k in KINDS},
                {k:set(official["refunds"][k]) for k in KINDS},set(official["void_types"]))
    if replacement["finish"]==previous["finish"] and economics(after)==economics(before):
        raise ValueError("Correction contains no change")
    if replacement["finish"]!=[] or not all_pools_void(after):
        c.validate_finish(replacement["finish"])
    deltas=[]
    if len({t["sha256"] for t in tickets})!=len(tickets):
        raise ValueError("Duplicate correction ticket")
    for ticket in sorted(tickets,key=lambda t:t["sha256"]):
        old, new=settle(ticket,previous),settle(ticket,replacement)
        markets=[]
        for a,b in zip(old["outcomes"],new["outcomes"],strict=True):
            if any(a[k]!=b[k] for k in ("kind","stake_jpy","tickets")):
                raise ValueError("Correction changes the original stake")
            markets.append({"kind":a["kind"],**{f"delta_{k}":b[k]-a[k]
                                                   for k in ("refund_jpy","payout_jpy","hits")}})
        deltas.append({"ticket_sha256":ticket["sha256"],"previous_settlement_sha256":old["sha256"],
                       "effective_settlement_sha256":new["sha256"],"outcomes":markets})
    data={k:replacement[k] for k in ("domain","race_id","scheduled_start_utc","captured_utc")}
    return c.signed({**data,"supersedes_result_sha256":previous["sha256"],"result":replacement,"deltas":deltas})


def summary(tickets, settlements):
    from . import core as c
    tickets=[t for t in tickets if "strategy_id" not in t]
    settlements=[s for s in settlements if "strategy_id" not in s]
    by_sha={t["sha256"]:t for t in tickets}
    roles=defaultdict(set)
    for s in settlements:
        roles[c.race_version(s)].add(s["model_role"])
    material=[(s,by_sha[s["ticket_sha256"]]) for s in settlements]
    order=lambda item:(c.stamp(item[0]["scheduled_start_utc"]),*c.race_key(item[0]),item[0]["model_role"])
    rows=[]
    for scope in ("jra","nar","total"):
        for cohort in ("paired","baseline_only"):
            for role in (ROLES if cohort=="paired" else ("baseline",)):
                for kind in KINDS:
                    rows_for_kind=[]
                    for s,t in sorted(material,key=order):
                        paired=roles[c.race_version(s)]==set(ROLES)
                        if (scope not in (s["domain"],"total") or role!=s["model_role"]
                                or paired!=(cohort=="paired")):
                            continue
                        if (item:=next((x for x in s["outcomes"] if x["kind"]==kind),None)):
                            rows_for_kind.append(item)
                    stake=sum(i["stake_jpy"] for i in rows_for_kind)
                    refunds=sum(i["refund_jpy"] for i in rows_for_kind)
                    payout=sum(i["payout_jpy"] for i in rows_for_kind)
                    hits=sum(i["hits"]>0 for i in rows_for_kind)
                    at_risk=sum(i["stake_jpy"]>i["refund_jpy"] for i in rows_for_kind)
                    balance,peak,drawdown=0,0,0
                    for item in rows_for_kind:
                        balance+=item["payout_jpy"]+item["refund_jpy"]-item["stake_jpy"]
                        peak=max(peak,balance)
                        drawdown=max(drawdown,peak-balance)
                    rows.append({"scope":scope,"cohort":cohort,"model_role":role,"kind":kind,
                       "eligible_races":len(rows_for_kind),"hit_count":hits,
                       "hit_rate_pct":100*hits/at_risk if at_risk else None,
                       "total_stake_jpy":stake,"total_refund_jpy":refunds,"total_payout_jpy":payout,
                       "net_profit_jpy":balance,"roi_pct":100*balance/(stake-refunds) if stake>refunds else None,
                       "max_drawdown_jpy":drawdown})
    return rows
