"""CLI: fetch -> evaluate -> report. Usage:
  python -m unified.backtest.runner fetch --start 2026-11-16 --end 2026-12-04
  python -m unified.backtest.runner evaluate
  python -m unified.backtest.runner report
"""
import argparse, datetime as dt, json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"; REPORTS = ROOT / "reports"

def do_fetch(a):
    from .fetcher import make_fetch, fetch_nar_day, fetch_race, append_partition, load_partitioned
    from .core_bt import check_lockbox, LockboxError
    start, end = dt.date.fromisoformat(a.start), dt.date.fromisoformat(a.end)
    if end > dt.date(2026,12,4): raise SystemExit("end beyond lockbox 2026-12-04")
    existing, _ = load_partitioned(DATA); done = {r["race_id"] for r in existing}
    fetch = make_fetch(interval=a.interval)
    stats = {"programs":0, "stored":0, "skipped":0, "errors":[]}
    day = start
    while day <= end:
        races, errs = fetch_nar_day(fetch, day)
        stats["programs"] += len(races)
        for race in races:
            if race["race_id"] in done or race.get("cancelled"): stats["skipped"]+=1; continue
            try: check_lockbox(race)
            except LockboxError: stats["skipped"]+=1; continue
            try:
                got, why = fetch_race(fetch, race)
            except Exception as e: stats["errors"].append(f'{race["race_id"]}:{type(e).__name__}:{e}'); continue
            if got is None: stats["skipped"]+=1; stats["errors"].append(f'{race["race_id"]}:{why}'); continue
            rec, label = got; append_partition(DATA, "nar", rec, label); stats["stored"]+=1; done.add(rec["race_id"])
        print(f"{day}: programs cumulative={stats['programs']} stored={stats['stored']} req={fetch.requests}", flush=True)
        day += dt.timedelta(days=1)
    REPORTS.mkdir(exist_ok=True)
    (REPORTS/"fetch_stats.json").write_text(json.dumps(stats, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(stats, ensure_ascii=False)[:2000])

def do_evaluate(a):
    from .fetcher import load_partitioned
    from .evaluator import evaluate_domain, MODELS
    from .core_bt import race_day_block_bootstrap, holm_adjust, diagnostic_verdict
    records, labels = load_partitioned(DATA)
    out = {"auto_promote": False, "lockbox_cutoff_jst": "2026-12-04", "domains": {}}
    for domain in ("jra","nar"):
        recs=[r for r in records if r["domain"]==domain]
        dates=sorted(r["scheduled_start_jst"][:10] for r in recs)
        res = evaluate_domain(recs, labels) if recs else {"models": {}, "scored": {}, "excluded": {}, "usable_races":0, "warmup_races":0, "nan_inf_excluded":0}
        cand = {}
        # Holm family per domain: candidates x metrics (raw one-sided bootstrap p)
        fam=[]
        base = res["models"].get("logistic_regression", {})
        for m in MODELS[1:]:
            scored_c = res["scored"].get(m, []); scored_b = res["scored"].get("logistic_regression", [])
            paired = [(d, c[0]-b[0], c[1]-b[1]) for (d,b),(d2,c) in zip(scored_b, scored_c) if d==d2]
            if paired:
                up_ll, up_br, p_ll, p_br = race_day_block_bootstrap(paired, reps=1000, seed=20261204)
            else: up_ll=up_br=p_ll=p_br=None
            mm = res["models"].get(m, {})
            cand[m] = {"paired": paired, "upper_ll": up_ll, "upper_brier": up_br, "p_ll": p_ll, "p_brier": p_br,
                       "delta_ll": (mm.get("log_loss")-base["log_loss"]) if mm.get("log_loss") is not None and base.get("log_loss") is not None else None,
                       "delta_brier": (mm.get("brier")-base["brier"]) if mm.get("brier") is not None and base.get("brier") is not None else None}
            fam += [p_ll, p_br]
        adj = holm_adjust([p if p is not None else 1.0 for p in fam]) if any(p is not None for p in fam) else [None]*len(fam)
        for i,m in enumerate(MODELS[1:]):
            cand[m]["holm_p_ll"], cand[m]["holm_p_brier"] = adj[2*i], adj[2*i+1]
            if cand[m]["p_ll"] is None: cand[m]["holm_p_ll"] = cand[m]["holm_p_brier"] = None
            cand[m]["backtest_significant"] = diagnostic_verdict(cand[m] and res["models"].get(m,{}).get("eval_races",0),
                cand[m]["delta_ll"], cand[m]["delta_brier"], cand[m]["upper_ll"], cand[m]["upper_brier"], adj[2*i], adj[2*i+1])
            cand[m].pop("paired")
        out["domains"][domain] = {"date_range": [dates[0], dates[-1]] if dates else None,
            "fetched_races": len(recs), "usable_races": res["usable_races"], "warmup_races": res["warmup_races"],
            "excluded": res["excluded"], "nan_inf_excluded": res["nan_inf_excluded"],
            "max_date_jst": dates[-1] if dates else None,
            "models": res["models"], "candidates": cand}
    REPORTS.mkdir(exist_ok=True)
    (REPORTS/"metrics.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(out, ensure_ascii=False)[:3000])

def do_report(a):
    from .report import generate
    print(generate(REPORTS))

def main():
    ap=argparse.ArgumentParser(); sub=ap.add_subparsers(dest="cmd", required=True)
    f=sub.add_parser("fetch"); f.add_argument("--start", required=True); f.add_argument("--end", required=True); f.add_argument("--interval", type=float, default=0.45); f.set_defaults(fn=do_fetch)
    e=sub.add_parser("evaluate"); e.set_defaults(fn=do_evaluate)
    r=sub.add_parser("report"); r.set_defaults(fn=do_report)
    a=ap.parse_args(); a.fn(a)
if __name__=="__main__": main()
