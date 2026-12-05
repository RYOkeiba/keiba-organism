"""Isolated walk-forward backtest core: lockbox, leak guards, Holm, bootstrap.

Strictly diagnostic. auto_promote is always False. Records are tagged
backtest_only=true / pre_race_valid=false and never count toward live gates.
"""
import datetime as dt, math, random
from zoneinfo import ZoneInfo
JST = ZoneInfo("Asia/Tokyo")
LOCKBOX_CUTOFF_JST = dt.date(2026, 12, 4)   # inclusive
LOCKBOX_REJECT_JST = dt.date(2026, 12, 5)   # first rejected date
FORBIDDEN_FIELDS = frozenset(("final_odds","popularity","finish_order","payouts","race_time",
    "passing_order","last_3f","final_win_odds","finish","finish_status","place","odds"))
ALLOWED_RUNNER_FIELDS = frozenset(("number","frame","weight_carried","horse_weight",
    "horse_weight_diff","horse_id","jockey_id","trainer_id"))
OBSTACLE_SURFACES = frozenset(("obstacle","steeplechase","障害","障","ban_ei","ばんえい"))
BANEI_VENUE = "03"

class LockboxError(ValueError): pass
class LeakError(ValueError): pass

def race_date_jst(record):
    raw = record.get("scheduled_start_jst") or record.get("scheduled_start_utc")
    if not raw: raise LockboxError("missing scheduled start")
    t = dt.datetime.fromisoformat(str(raw).replace("Z","+00:00"))
    if t.tzinfo is None: raise LockboxError("naive timestamp")
    return t.astimezone(JST).date()

def check_lockbox(record):
    d = race_date_jst(record)
    if d >= LOCKBOX_REJECT_JST: raise LockboxError(f"lockbox reject: {d} >= 2026-12-05 JST")
    return d

def find_forbidden(obj, path=""):
    hits=[]
    if isinstance(obj, dict):
        for k,v in obj.items():
            if k in FORBIDDEN_FIELDS: hits.append(f"{path}{k}")
            hits += find_forbidden(v, f"{path}{k}.")
    elif isinstance(obj, list):
        for i,v in enumerate(obj): hits += find_forbidden(v, f"{path}{i}.")
    return hits

def validate_input_record(record):
    """Validate a backtest *input* record (label stored separately). Returns exclusion reason or None."""
    check_lockbox(record)
    if record.get("domain") not in ("jra","nar"): raise ValueError("unknown domain")
    if record.get("surface") in OBSTACLE_SURFACES: return "obstacle_excluded"
    if record.get("domain")=="nar" and str(record.get("venue_code"))==BANEI_VENUE: return "banei_excluded"
    runners = record.get("runners")
    if not isinstance(runners, list) or len(runners) < 2: return "missing_runners"
    for r in runners:
        extra = set(r) - ALLOWED_RUNNER_FIELDS
        if extra: raise LeakError(f"forbidden runner fields: {sorted(extra)}")
        for k in ("number","frame","weight_carried"):
            v=r.get(k)
            if type(v) not in (int,float) or not math.isfinite(float(v)): return "nonfinite_runner_field"
    return None

def validate_label(label):
    if not isinstance(label, dict) or set(label) != {"number","place"}: raise LeakError("label schema")
    return label

def holm_adjust(pvalues):
    """Holm-Bonferroni adjusted p-values, same order as input."""
    m=len(pvalues); order=sorted(range(m), key=lambda i: pvalues[i]); adj=[0.0]*m; run=0.0
    for rank,i in enumerate(order):
        run=max(run, min(1.0,(m-rank)*pvalues[i])); adj[i]=run
    return adj

def race_day_block_bootstrap(per_race, reps=1000, seed=20261204):
    """per_race: list of (day_iso, delta_logloss, delta_brier).
    Resample entire race days with replacement. Returns (upper95_ll, upper95_brier, p_ll, p_brier)
    one-sided: p = share of bootstrap mean deltas >= 0 (with +1 smoothing)."""
    if reps < 1000: raise ValueError("bootstrap reps must be >= 1000")
    by_day={}
    for day,a,b in per_race: by_day.setdefault(day,[]).append((a,b))
    days=sorted(by_day)
    if len(days) < 2: return (None,None,None,None)
    rng=random.Random(seed); means=[]
    for _ in range(reps):
        picked=[by_day[d] for d in (days[rng.randrange(len(days))] for _ in days)]
        flat=[x for rows in picked for x in rows]; n=len(flat)
        means.append((math.fsum(x[0] for x in flat)/n, math.fsum(x[1] for x in flat)/n))
    def up(idx): s=sorted(m[idx] for m in means); return s[min(reps-1, math.ceil(0.95*reps)-1)]
    def p(idx): return (sum(1 for m in means if m[idx]>=0)+1)/(reps+1)
    return (up(0), up(1), p(0), p(1))

def diagnostic_verdict(eval_races, delta_ll, delta_brier, upper_ll, upper_brier, holm_p_ll, holm_p_brier):
    return bool(eval_races>=300 and delta_ll is not None and delta_ll<0 and delta_brier<0
        and upper_ll is not None and upper_ll<0 and upper_brier<0
        and holm_p_ll is not None and holm_p_ll<0.05 and holm_p_brier<0.05)
