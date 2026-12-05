"""Paper-only efficiency, JST day bootstrap and matched risk-adjusted ranking."""
from collections import defaultdict
from datetime import timedelta
import math
import random
import statistics

from .budget import STRATEGIES
from .core import JST, stamp
from .paper import KINDS

ROLES=("baseline","shadow")
SCOPES=("jra","nar","total")
MIN_RACES=30
MIN_DAYS=8
REPS=1200


def _records(tickets,settlements):
    # The pipeline validates the immutable lock and recalculates each settlement.
    locks={t["sha256"]:t for t in tickets if t.get("strategy_id") in STRATEGIES}
    groups=defaultdict(list)
    seen=set()
    for s in settlements:
        t=locks.get(s["ticket_sha256"])
        if t is None:
            continue
        if s["ticket_sha256"] in seen:
            raise ValueError("Repeated settled strategy")
        seen.add(s["ticket_sha256"])
        if any(s[k]!=t[k] for k in ("domain","race_id","model_id","model_role","strategy_id","scheduled_start_utc")):
            raise ValueError("Unmatched budget settlement")
        v=stamp(t["scheduled_start_utc"])
        if stamp(t["captured_utc"])>=v or stamp(s["captured_utc"])<v+timedelta(minutes=30):
            raise ValueError("Budget record outside verified timestamps")
        d=t["diagnostics"]["regime"]
        if d=="all":
            raise ValueError("Invalid budget confidence label")
        kinds={x["kind"]:x for x in s["outcomes"]}
        if set(kinds)-set(KINDS) or len(kinds)!=len(s["outcomes"]):
            raise ValueError("Unexpected settled market")
        stake,refund,payout,hits=(sum(x[k] for x in kinds.values())
                                 for k in ("stake_jpy","refund_jpy","payout_jpy","hits"))
        if not 0<=refund<=stake<=10_000 or payout<0 or bool(hits)!=bool(payout):
            raise ValueError("Invalid budget accounting")
        r={"domain":t["domain"],"race_id":t["race_id"],"model_id":t["model_id"],"role":t["model_role"],
           "strategy":t["strategy_id"],"start":v,"day":v.astimezone(JST).date(),"regime":d,"kinds":kinds,
           "stake":stake,"refund":refund,"payout":payout,"hits":hits,"risk":stake-refund,
           "profit":payout+refund-stake}
        groups[(r["domain"],r["race_id"],r["role"],r["strategy"])].append(r)
    # Do not double-count multiple officially revised starts as one physical race.
    return [xs[0] for xs in groups.values() if len(xs)==1]


def _enough(rows):
    risk=[r for r in rows if r["risk"]>0]
    return len(risk)>=MIN_RACES and len({r["day"] for r in risk})>=MIN_DAYS


def _days(rows):
    daily=defaultdict(lambda:[0,0])
    for r in rows:
        daily[r["day"]][0]+=r["risk"]
        daily[r["day"]][1]+=r["profit"]
    return daily


def _samples(groups):
    order=sorted({d for g in groups for d in g})
    blocks=[[g.get(d,(0,0)) for d in order] for g in groups]
    rng=random.Random(20261205)
    samples=[]
    for _ in range(REPS):
        picked=rng.choices(range(len(order)),k=len(order))
        draw=[]
        for block in blocks:
            risk=profit=0
            for i in picked:
                a,b=block[i]
                risk+=a
                profit+=b
            if not risk:
                break
            draw.append(100*profit/risk)
        else:
            samples.append(draw)
    return samples if len(samples)>=REPS*.95 else []


def _bounds(values,tail=.025):
    if not values:
        return None
    r=sorted(values)
    return {"lower":r[math.floor(tail*(len(r)-1))],"upper":r[math.ceil((1-tail)*(len(r)-1))]}


def _mix(rows):
    by=defaultdict(lambda:[0,0,0,0])
    for r in rows:
        for k,v in r["kinds"].items():
            a,b,p=v["stake_jpy"],v["refund_jpy"],v["payout_jpy"]
            by[k][0]+=a
            by[k][1]+=b
            by[k][2]+=p
            by[k][3]+=0<p<a-b
    return [{"kind":k,"stake_jpy":v[0],"refund_jpy":v[1],"payout_jpy":v[2],
             "net_profit_jpy":v[1]+v[2]-v[0],"torigami_races":v[3]} for k,v in sorted(by.items())]


def _metric(rows,ci=True):
    at_risk=[r for r in rows if r["risk"]>0]
    hits=[r for r in at_risk if r["hits"]>0]
    torigami=sum(0<r["payout"]<r["stake"] for r in at_risk)
    torigami_net=sum(0<r["payout"]<r["risk"] for r in at_risk)
    returns=[r["profit"]/r["risk"] for r in at_risk]
    sd=statistics.stdev(returns) if len(returns)>=2 else None
    balance=peak=drawdown=0
    for r in sorted(rows,key=lambda x:(x["start"],x["domain"],x["race_id"])):
        balance+=r["profit"]
        peak=max(peak,balance)
        drawdown=max(drawdown,peak-balance)
    risk=sum(r["risk"] for r in at_risk)
    bets=sum(r["stake"]>0 for r in rows)
    daily=_days(rows)
    sims=_samples([daily]) if ci and _enough(rows) else []
    return {**{f"{k}_jpy":sum(r[k] for r in rows) for k in ("stake","refund","payout")},
            "eligible_races":len(rows),"bet_races":bets,"at_risk_races":len(at_risk),
            "skip_rate_pct":100*(len(rows)-bets)/len(rows) if rows else None,
            "hit_races":len(hits),"hit_rate_pct":100*len(hits)/len(at_risk) if at_risk else None,
            "torigami_races":torigami,"torigami_rate_pct":100*torigami/len(at_risk) if at_risk else None,
            "torigami_after_refund_races":torigami_net,
            "torigami_after_refund_rate_pct":100*torigami_net/len(at_risk) if at_risk else None,
            "net_stake_jpy":risk,"net_profit_jpy":balance,"roi_pct":100*balance/risk if risk else None,
            "roi_ci95_pct":_bounds([a[0] for a in sims]),"max_drawdown_jpy":drawdown,
            "return_volatility":100*sd if sd is not None else None,
            "sharpe_like_ratio":statistics.mean(returns)/sd if sd else None,
            "sample_status":"sufficient" if sims else "insufficient_sample","race_days":len(daily),
            "bet_type_mix":_mix(rows)}


def _recommend(groups,regime):
    idx=[{(r["domain"],r["race_id"],r["start"],r["model_id"],r["regime"]):r for r in g} for g in groups]
    shared=sorted(set.intersection(*(set(i) for i in idx)))
    matched=[[m[k] for k in shared] for m in idx]
    base={"best_strategy_id":None,"status":"insufficient_sample","ranking":[],
          "common_eligible_races":len(shared),
          "reason":"同一5戦略で各30レース・8開催日以上の実質投資が必要",
          "next_hypothesis":"同じレースとモデルで追加観測する。"}
    if not all(_enough(g) for g in matched):
        if regime in ("high_entropy","cautious","no_bet","low_confidence","uniform_or_flat"):
            base["next_hypothesis"]="高エントロピー帯の全額配分で、ワイドと馬連の比率を次の別標本で比較する。"
        return base
    stats=[_metric(rows,ci=False) for rows in matched]
    draws=_samples([_days(rows) for rows in matched])
    if not draws:
        return base
    order=sorted(range(5),key=lambda i:(stats[i]["sharpe_like_ratio"] is None,
        -(stats[i]["sharpe_like_ratio"] if stats[i]["sharpe_like_ratio"] is not None else -1e6),
        stats[i]["max_drawdown_jpy"],-(stats[i]["roi_pct"] or 0),STRATEGIES[i]))
    lead=order[0]
    conservative=.025/(5*4)
    own=_bounds([d[lead] for d in draws])
    good=(stats[lead]["sharpe_like_ratio"] is not None and own["lower"]>0 and
          all(_bounds([d[lead]-d[j] for d in draws],conservative)["lower"]>0 for j in order[1:]))
    mix=stats[lead]["bet_type_mix"]
    gain=max(mix,key=lambda x:x["net_profit_jpy"],default=None)
    leak=min(mix,key=lambda x:x["net_profit_jpy"],default=None)
    status="supported_paper_leader" if good else "no_clear_leader"
    reason=("同一日ブロックで正のROIと他戦略への優位を確認" if good
            else "リスク調整順位は参考。区間では優位未確定")
    best_kind=gain["kind"] if gain and gain["net_profit_jpy"]>0 else None
    worst_kind=leak["kind"] if leak and leak["net_profit_jpy"]<0 else None
    torigami=stats[lead]["torigami_after_refund_races"]
    risk_count=stats[lead]["at_risk_races"]
    return {**base,"best_strategy_id":STRATEGIES[lead] if good else None,"status":status,
            "descriptive_first_strategy_id":STRATEGIES[lead],"reason":reason,
            "bet_type_mix":{r["kind"]:f"投資¥{r['stake_jpy']:,} / 純損益¥{r['net_profit_jpy']:,}" for r in mix},
            "leak_diagnostic":f"主な上振れ券種: {best_kind or 'なし'} ／ 損失券種: {worst_kind or 'なし'} ／ トリガミ {torigami}/{risk_count}件",
            "next_hypothesis":f"{worst_kind}を100円減らす案を、別の開催日で対照比較する。" if worst_kind else
                              "別の開催日を追加し、現行配分を固定したまま再比較する。",
            "ranking":[{"strategy_id":STRATEGIES[i],"roi_pct":stats[i]["roi_pct"],
                        "max_drawdown_jpy":stats[i]["max_drawdown_jpy"],
                        "sharpe_like_ratio":stats[i]["sharpe_like_ratio"]} for i in order]}


def evaluate_budget(tickets,settlements):
    rows=_records(tickets,settlements)
    metrics,recommendations=[],[]
    by=defaultdict(list)
    for row in rows:
        for scope in (row["domain"],"total"):
            for regime in ("all",row["regime"]):
                by[(scope,regime,row["role"],row["strategy"])].append(row)
    for scope in SCOPES:
        for regime in ["all",*sorted({r["regime"] for r in rows if scope in (r["domain"],"total")})]:
            for role in ROLES:
                shared={"scope":scope,"regime":regime,"model_role":role}
                groups=[by[(scope,regime,role,x)] for x in STRATEGIES]
                metrics.extend({**shared,"strategy_id":x,**_metric(g)} for x,g in zip(STRATEGIES,groups))
                recommendations.append({**shared,**_recommend(groups,regime)})
    return {"metrics":metrics,"recommendations":recommendations}
