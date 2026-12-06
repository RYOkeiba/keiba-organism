"""Harville paper portfolios from probabilities only; no outcome or odds input."""
from datetime import datetime, timezone
from fractions import Fraction
from itertools import combinations
import math

BUDGET=10_000
UNIT=100
PRECISION=12
ALLOCATION_VERSION="full_budget_v2"
# Opt in only in live capture. Default callers retain reproducible v2.
SELECTIVE_VERSION="full_budget_v3"
SELECTIVE_FROM_UTC=datetime(2026,12,6,9,20,tzinfo=timezone.utc)
STRATEGIES=("S1_equal_5types","S2_core_low_variance","S3_quinella_wide_focus",
            "S4_trio_leverage","S5_adaptive_allocator")
SELECTIVE_STRATEGIES=frozenset(STRATEGIES[i] for i in (0,3,4))
FIELD_MINIMUM={"win":2,"place":5,"quinella":3,"wide":4,"trio":4}

def live_allocation_version(lock_time):
    if not isinstance(lock_time,datetime) or lock_time.utcoffset() is None:
        raise ValueError("An aware pre-race seal timestamp is required")
    return SELECTIVE_VERSION if lock_time>=SELECTIVE_FROM_UTC else ALLOCATION_VERSION


def _validate(probabilities):
    if not isinstance(probabilities,dict) or not 2<=len(probabilities)<=30:
        raise ValueError("Expected complete probabilities for 2–30 runners")
    p={}
    for key,x in probabilities.items():
        if not isinstance(key,str) or not key.isascii() or not key.isdecimal() or len(key)>2:
            raise ValueError("Unexpected input, only canonical runner numbers are allowed")
        n=int(key)
        if str(n)!=key or not 1<=n<=30 or type(x) not in (int,float) or not math.isfinite(x) or not 0<=x<=1:
            raise ValueError("Expected finite runner probability")
        p[n]=float(x)
    total=math.fsum(p.values())
    if not math.isclose(total,1,rel_tol=0,abs_tol=1e-9):
        raise ValueError("Runner probabilities must sum to one")
    return {n:p[n]/total for n in sorted(p)}


def _harville(p):
    support=tuple(n for n,x in p.items() if x>0)
    order2,order3=[],[]
    for i in support:
        eligible=tuple(j for j in support if j!=i)
        denom=math.fsum(p[j] for j in eligible)
        for j in eligible:
            second=p[i]*(p[j]/denom)
            order2.append(((i,j),second))
            tail=tuple(k for k in eligible if k!=j)
            remaining=math.fsum(p[k] for k in tail)
            for k in tail:
                order3.append(((i,j,k),second*(p[k]/remaining)))
    def aggregate(orders,keys):
        groups={}
        for order,mass in orders:
            for key in keys(order):
                groups.setdefault(key,[]).append(mass)
        return {key:min(1,math.fsum(v)) for key,v in sorted(groups.items())}
    return {"win":{(n,):x for n,x in p.items()},
            "place":aggregate(order3 if len(p)>=8 else order2,lambda order:((n,) for n in order)),
            "quinella":aggregate(order2,lambda order:(tuple(sorted(order)),)),
            "wide":aggregate(order3,lambda order:combinations(sorted(order),2)),
            "trio":aggregate(order3,lambda order:(tuple(sorted(order)),))}


def harville(probabilities):
    return _harville(_validate(probabilities))


def _selections(rank,positions):
    out=[]
    for row in positions:
        if max(row)>len(rank):
            continue
        key=tuple(sorted(rank[i-1] for i in row))
        if len(set(key))==len(key) and key not in out:
            out.append(key)
    return out


def _stake_units(items,budget,weighted):
    units=budget//UNIT
    if weighted:
        peak=max(weight for _,weight in items)
        weights=[Fraction(str(round(weight/peak,PRECISION))) for _,weight in items]
    else:
        weights=[Fraction(1) for _ in items]
    total=sum(weights)
    shares=[units*weight/total for weight in weights]
    floors=[s.numerator//s.denominator for s in shares]
    order=sorted(range(len(items)),key=lambda i:(-(shares[i]-floors[i]),i))
    for i in order[:units-sum(floors)]:
        floors[i]+=1
    return [UNIT*n for n in floors]


def recommend(probabilities, *, allocation_version=ALLOCATION_VERSION):
    if allocation_version not in (None, ALLOCATION_VERSION, SELECTIVE_VERSION):
        raise ValueError("Unknown budget allocation version")
    legacy=allocation_version is None
    optimized=allocation_version==SELECTIVE_VERSION
    p=_validate(probabilities)
    rank=sorted(p,key=lambda n:(-p[n],n))
    p1=round(p[rank[0]],PRECISION)
    gap=round(p[rank[0]]-p[rank[1]],PRECISION)
    entropy=max(0.0,min(1.0,round(-math.fsum(x*math.log(x) for x in p.values() if x>0)/math.log(len(p)),PRECISION)))
    edges=_harville(p)
    win=[(1,)]
    pair=[(1,i) for i in (2,3,4)]
    short=pair[:2]
    anchored=[(1,2,i) for i in (3,4,5)]
    leverage=[(1,i,j) for i in (2,3) for j in (2,3,4,5) if i!=j]
    if p1>=.38 and gap>=.16 and entropy<=.82:
        regime="dominant"
        s5=[("win",5000,win,False),("quinella",3000,pair,True),("trio",2000,anchored,True)]
        explanation="首位確率と2位との差が大きいので、単勝を軸に馬連・三連複へ。"
        if optimized:
            s5=[("win",5000,win,False),("quinella",3000,pair,True),("place",2000,win,False)]
            explanation="首位優勢なので、単勝5,000円・馬連3,000円・◎複勝2,000円。"
    elif max(p.values())-min(p.values())<=1e-12 or entropy>=.95 and p1<=.24 and gap<=.045:
        if legacy:
            regime,s5="no_bet",[]
            explanation="一様またはほぼ横並びのため見送り。全額を現金留保。"
        else:
            regime="uniform_or_flat"
            s5=[("place",5000,win,False),("wide",3000,short,True),("win",2000,win,False)]
            explanation="一様・横並びでも、複勝5,000円・ワイド3,000円・単勝2,000円を仮想配分。"
            if optimized:
                s5=[("place",6000,win,False),("wide",3000,short,True),("win",1000,win,False)]
                explanation="一様・横並びなので、複勝6,000円・ワイド3,000円・単勝1,000円を仮想配分。"
    elif entropy>=.90:
        regime="high_entropy"
        if legacy:
            s5=[("wide",3000,short,True),("quinella",1000,pair,True)]
            explanation="予測が分散しているためワイド中心、上限4,000円。"
        else:
            s5=[("wide",7500,short,True),("quinella",2500,pair,True)]
            explanation="予測が分散しているため、ワイド7,500円・馬連2,500円を仮想配分。"
            if optimized:
                s5=[("wide",8000,short,True),("quinella",2000,pair,True)]
                explanation="予測が分散しているため、ワイド8,000円・馬連2,000円を仮想配分。"
    else:
        regime="balanced"
        s5=[("wide",6000,pair,True),("quinella",4000,pair,True)]
        explanation="上位が競るためワイド・馬連へ配分。"
    rules=[
        ("5券種に各2,000円。券種内は均等を基本。",[("win",2000,win,False),("place",2000,win,False),
          ("quinella",2000,pair,False),("wide",2000,short,False),("trio",2000,anchored,False)]),
        ("複勝5,000円を軸に単勝2,000円とワイド3,000円。",[("place",5000,win,False),("win",2000,win,False),("wide",3000,short,False)]),
        ("馬連4,000円・ワイド6,000円をHarville推定確率で配分。",[("quinella",4000,pair,True),("wide",6000,pair,True)]),
        ("三連複8,000円をHarville推定確率で配分し、単勝2,000円で補完。",[("trio",8000,leverage,True),("win",2000,win,False)]),
        (f"{explanation} p1={p1:.3f}、上位差={gap:.3f}、エントロピー={entropy:.3f}。",s5)]
    if optimized:
        rules[0]=("三連複を外し、単勝2,000円・複勝3,000円・馬連2,000円・ワイド3,000円。",[
            ("win",2000,win,False),("place",3000,win,False),("quinella",2000,pair,False),
            ("wide",3000,short,False)])
        rules[3]=("◎単勝2,000円・複勝4,000円・ワイド◎○3,000円と◎▲1,000円。",[
            ("win",2000,win,False),("place",4000,win,False),("wide",3000,[short[0]],False),
            ("wide",1000,[short[1]],False)])
    portfolios,audit={},{}
    for strategy,(reason,groups) in zip(STRATEGIES,rules,strict=True):
        tickets,chances,missing=[],[],[]
        for kind,budget,positions,weighted in groups:
            items=[]
            if len(rank)>=FIELD_MINIMUM[kind]:
                for key in _selections(rank,positions):
                    chance=edges[kind].get(key,0)
                    if chance>0:
                        items.append((key,chance))
            if not items:
                missing.append(kind)
                continue
            for (key,chance),amount in zip(items,_stake_units(items,budget,weighted),strict=True):
                if amount:
                    tickets.append({"kind":kind,"numbers":list(key),"stake_jpy":amount})
                    chances.append(round(chance,PRECISION))
        allocated=sum(t["stake_jpy"] for t in tickets)
        remainder=BUDGET-allocated
        if legacy:
            reason+=" 対象外の券種分は現金留保。" if missing else ""
        elif remainder:
            # Small fields / zero support cannot produce every combination.
            # Keep those tickets out and place their share on the legal top pick.
            if not missing or remainder<0:
                raise ValueError("Unexpected portfolio budget shortfall")
            top=rank[0]
            anchor=next((t for t in tickets if t["kind"]=="win" and t["numbers"]==[top]),None)
            if anchor is None:
                tickets.append({"kind":"win","numbers":[top],"stake_jpy":remainder})
                chances.append(p1)
            else:
                anchor["stake_jpy"]+=remainder
            allocated+=remainder
            reason+=f" 対象外券種の{remainder:,}円は◎の単勝へ振替。"
        portfolios[strategy]={"tickets":tickets,"allocation_reason":reason}
        audit[strategy]={"allocated_jpy":allocated,"cash_jpy":BUDGET-allocated,
                         "unavailable_groups":missing,"estimated_hit_probabilities_in_ticket_order":chances}
    return {"diagnostics":{"p1":p1,"margin_1_2":gap,"entropy":entropy,"regime":regime,"rank":rank,
                           "accounting":audit,"paper_only":True,**({} if legacy else {"allocation_version":allocation_version})},"strategies":portfolios}
