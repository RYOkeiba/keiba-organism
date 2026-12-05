import json
from pathlib import Path
def _f(v): return f"{v:.4f}" if isinstance(v,(int,float)) else "n/a (null, not coerced)"
def generate(reports: Path):
    m=json.loads((reports/"metrics.json").read_text(encoding="utf-8"))
    fs={}
    p=reports/"fetch_stats.json"
    if p.exists(): fs=json.loads(p.read_text(encoding="utf-8"))
    L=["# Backtest Report — isolated walk-forward (JRA / NAR flat)","",
       "Diagnostic only. `auto_promote=false`. All records `backtest_only=true`, `pre_race_valid=false` (retrospective capture); they never count toward live promotion gates.",""]
    for dom in ("jra","nar"):
        d=m["domains"][dom]
        L += [f"## {dom.upper()}","",
          f"- Date range (JST): {d['date_range']}", f"- Fetched races: {d['fetched_races']}; usable: {d['usable_races']}; warmup (train<50): {d['warmup_races']}",
          f"- Excluded: {d['excluded']}; NaN/Inf excluded (not coerced): {d['nan_inf_excluded']}",
          f"- Lockbox: max_date_jst={d['max_date_jst']} <= 2026-12-04 -> {'PASS' if (d['max_date_jst'] or '0000') <= '2026-12-04' else 'FAIL'}","",
          "| Model | Eval Races | LogLoss | Brier | Delta LL | Delta Brier | 95% Block-Bootstrap Upper (LL / Brier) | Holm-adj p (LL / Brier) | backtest_significant |",
          "|---|---:|---:|---:|---:|---:|---|---|---|"]
        if not d["models"]:
            L.append("| (no JRA data — official fetch blocked, see caveats) | 0 | n/a (null, not coerced) | n/a (null, not coerced) | n/a | n/a | n/a | n/a | False |")
        base=d["models"].get("logistic_regression",{})
        for name,mm in d["models"].items():
            c=d["candidates"].get(name)
            if c: L.append(f"| {name} | {mm['eval_races']} | {_f(mm['log_loss'])} | {_f(mm['brier'])} | {_f(c['delta_ll'])} | {_f(c['delta_brier'])} | {_f(c['upper_ll'])} / {_f(c['upper_brier'])} | {_f(c['holm_p_ll'])} / {_f(c['holm_p_brier'])} | {c['backtest_significant']} |")
            else: L.append(f"| {name} (baseline) | {mm.get('eval_races',0)} | {_f(mm.get('log_loss'))} | {_f(mm.get('brier'))} | - | - | - | - | - |")
        L.append("")
    L += ["## Feature caveats","",
      "- NAR: runners/frame/weight_carried/horse_id/jockey_id/trainer_id parsed by unified.nar DebaTable parser from keiba.go.jp. horse_weight/horse_weight_diff ARE present in the historical DebaTable pages fetched here, but capture is retrospective (after the race), so whether the identical values were published pre-race is NOT verified — a difference vs live pre-race snapshots. Treat horse_weight features as retrospective-capture, flagged pre_race_valid=false.",
      "- JRA: official JRADB (jra.go.jp) returned HTTP 403 from this execution environment and jra.plan's live card tokens are current-meeting only; no JRA historical races could be fetched. JRA metrics are null (not 0.0), eval_races=0, verdict=false. This is an availability failure, not evidence about the models.",
      "- PIT: historical counters aggregate only races with scheduled start strictly earlier than the current race; labels live in a separate `label` field and are stripped before features; forbidden fields (final_odds/popularity/finish_order/payouts/race_time/passing_order/last_3f/finish/place/odds) are rejected in input records.",
      "- Calibration: see metrics.json model LogLoss/Brier; per-race calibration bins were not produced for domains with no scored races.","",
      "## Error modes","",
      "- Largest error source is sparse early-window history (warmup races unscored) and identity-history sparsity for horses/jockeys/trainers with few prior starts in-window.",
      "- NAR DebaTable retrospective pages may reflect final declared field; scratched runners are dropped by the parser (same rule as live).",""]
    out=reports/"BACKTEST_REPORT.md"; out.write_text("\n".join(L), encoding="utf-8"); return str(out)
