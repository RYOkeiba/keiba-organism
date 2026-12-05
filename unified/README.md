# Unified flat-racing research

This package uses a separate data root and has no dependency on the historical
graded-races ledger, model policy, or any separate NAR trial. Nothing places a
wager. Start with `python -m unified.pipeline due`; `plan` and `run` write
only inside `unified/`. Use `--root` to use a temporary data root for testing.
The HTML is a generated repository artifact; a GitHub Pages setting is neither
required nor changed by this implementation.

- The planner refreshes a rolling seven-day JST program. Missing rows from a
  refresh are marked unconfirmed, not cancelled. Declared cancellations and
  reschedules retain traceable schedule revisions. A future meeting is not a
  confirmed set of races until the source supplies per-race metadata.
- The dispatcher prioritizes capture in the inclusive start-minus-35 to
  start-minus-5 minute window; it checks the clock after I/O. An expired slot
  gets a missed receipt without accessing a result or attempting reconstruction.
  Official result requests start 30 minutes after scheduled start. Fetched
  finishing positions are stored strictly as labels in results partitions;
  prices, payouts and sectional timing are never stored.
- A domain and the JST race month select independent append-only JSONL files.
  Each first-class race record stores UTC collection time and a canonical
  SHA-256. A snapshot and result must agree on domain, race identifier and exact
  start revision. A post-result recomputation is labelled retrospective and
  never claimed as a published pre-start prediction.
- Shadow comparison is walk-forward within each domain. Historical labels
  must already be published at each cutoff. Logistic regression and histogram
  gradient boosting see the same field and features. A candidate becomes
  eligible for further review only when at least 300 races are scored and both
  loss deltas and their one-sided race-day block-bootstrap 95% upper bounds are
  negative. This package never changes a production model.
- Plan and runner writers share one per-repository concurrency group. The
  legacy workflow is intentionally untouched and may independently advance
  main. A non-fast-forward push is rejected, never forced; a later poll reads
  the new head. Mid-run data stays disposable until tests and validation pass.
  On test or integrity failure only the separate incident append is eligible
  for publication. A failed runner or push may leave only the Actions evidence.

Tests: run the unchanged legacy command `python -m unittest discover -s tests -v`
from the repository root. For the isolated suite, use
`(cd unified && PYTHONPATH=.. python -m unittest discover -s tests -v)`.

## Fixed and 10,000-JPY paper experiments

Existing fixed 100-JPY records are immutable. New races compare the same
signed forecast as a fixed control and five separately capped portfolios:
equal five-way, place-first, Harville pair, Harville trio plus win hedge, and
a probability-regime allocator. Exact uniform forecasts (including cold
start) skip S5; the other policies remain paper controls, not advice. Missing
or ineligible markets leave unused cash. This project does not read odds into
the allocator, train from payout evidence, fund a bet, or promote a model.

The budget's efficiency ROI is net profit divided by stake less refunds;
break-even is 0%. Torigami uses at-risk rows whose positive dividends fall
below nominal stake. Analysis separately counts net-of-refund shortfalls. Missing samples remain unavailable. At least 30
at-risk races and 8 JST race days are needed for day-block bootstrap
intervals. Cross-policy ranking uses identical model, races and dates, and
prefers risk-adjusted returns; only positive and adjusted paired ROI evidence
supports a research leader. Recommendation text does not change any rule.
