# Backtest Report — isolated walk-forward (JRA / NAR flat)

Diagnostic only. `auto_promote=false`. All records `backtest_only=true`, `pre_race_valid=false` (retrospective capture); they never count toward live promotion gates.

## JRA

- Date range (JST): None
- Fetched races: 0; usable: 0; warmup (train<50): 0
- Excluded: {}; NaN/Inf excluded (not coerced): 0
- Lockbox: max_date_jst=None <= 2026-12-04 -> PASS

| Model | Eval Races | LogLoss | Brier | Delta LL | Delta Brier | 95% Block-Bootstrap Upper (LL / Brier) | Holm-adj p (LL / Brier) | backtest_significant |
|---|---:|---:|---:|---:|---:|---|---|---|
| (no JRA data — official fetch blocked, see caveats) | 0 | n/a (null, not coerced) | n/a (null, not coerced) | n/a | n/a | n/a | n/a | False |

## NAR

- Date range (JST): ['2026-11-16', '2026-12-04']
- Fetched races: 648; usable: 648; warmup (train<50): 229
- Excluded: {}; NaN/Inf excluded (not coerced): 0
- Lockbox: max_date_jst=2026-12-04 <= 2026-12-04 -> PASS

| Model | Eval Races | LogLoss | Brier | Delta LL | Delta Brier | 95% Block-Bootstrap Upper (LL / Brier) | Holm-adj p (LL / Brier) | backtest_significant |
|---|---:|---:|---:|---:|---:|---|---|---|
| logistic_regression (baseline) | 419 | 2.0477 | 0.8316 | - | - | - | - | - |
| hist_gradient_boosting | 419 | 2.3722 | 0.9292 | 0.3245 | 0.0976 | 0.4107 / 0.1215 | 1.0000 / 1.0000 | False |
| hist_gradient_boosting_regularized | 419 | 2.1747 | 0.8646 | 0.1270 | 0.0330 | 0.1552 / 0.0419 | 1.0000 / 1.0000 | False |

## Feature caveats

- NAR: runners/frame/weight_carried/horse_id/jockey_id/trainer_id parsed by unified.nar DebaTable parser from keiba.go.jp. horse_weight/horse_weight_diff ARE present in the historical DebaTable pages fetched here, but capture is retrospective (after the race), so whether the identical values were published pre-race is NOT verified — a difference vs live pre-race snapshots. Treat horse_weight features as retrospective-capture, flagged pre_race_valid=false.
- JRA: official JRADB (jra.go.jp) returned HTTP 403 from this execution environment and jra.plan's live card tokens are current-meeting only; no JRA historical races could be fetched. JRA metrics are null (not 0.0), eval_races=0, verdict=false. This is an availability failure, not evidence about the models.
- PIT: historical counters aggregate only races with scheduled start strictly earlier than the current race; labels live in a separate `label` field and are stripped before features; forbidden fields (final_odds/popularity/finish_order/payouts/race_time/passing_order/last_3f/finish/place/odds) are rejected in input records.
- Calibration: see metrics.json model LogLoss/Brier; per-race calibration bins were not produced for domains with no scored races.

## Error modes

- Largest error source is sparse early-window history (warmup races unscored) and identity-history sparsity for horses/jockeys/trainers with few prior starts in-window.
- NAR DebaTable retrospective pages may reflect final declared field; scratched runners are dropped by the parser (same rule as live).
