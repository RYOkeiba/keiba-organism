# Isolated historical backtest (diagnostic only)

- Scope: JRA + NAR flat races, race_date_jst <= 2026-12-04 (lockbox). Dates >= 2026-12-05 JST are rejected by automated tests.
- All code/data/reports live under `unified/backtest/`; raw partitioned cache in `data/` is gitignored. Nothing writes to legacy `data/`, `ledger/`, or live `unified/data|ledger`.
- Records: `backtest_only=true`, `pre_race_valid=false`; never counted toward live promotion gates. `auto_promote=false`.
- Features reuse `unified.learning._features`; PIT counters aggregate only races with start strictly earlier than the current race. Forbidden post-race/market fields are rejected in inputs; labels are stored separately.
- Run: `python -m unified.backtest.runner fetch|evaluate|report`; tests: `python -m unittest discover -s unified/backtest/tests -v`
