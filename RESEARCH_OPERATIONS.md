# Research metabolism: controls and remaining evidence

Priority order: (1) publish no partial research on failure, (2) keep the old
archive intact and stop new orphans, (3) evaluate preregistered shadows without
outcome-derived inputs, (4) observe scheduled runs before claiming autonomy.

- Prior workflow run 47448535150 completed with the earlier gate and preservation
  step. The 25 pre-existing orphans lacked an archive record; the upstream cause
  was not established. The ledger pins classify their hash-bound exceptions and
  do not delete them. New or changed orphans, malformed dates, invalid input
  fields, mismatched evaluated scores, or damaged ledgers stop publication.
- The historical replay still reports retrospective benchmarks, never live or
  externally certified pre-race results. The collector now includes completed
  current-year races, including recent months first, under the existing bounds.
- The independent shadow arm never substitutes the results-derived archival
  runners for a pre-race card. It uses identical three-field snapshots for both
  models, and outcomes only for scoring. Evaluation follows both registration
  and the active model cutoff in JST, compares paired losses, and seals the
  first 101 eligible observations per baseline. This is descriptive; no
  promotion or automatic rollback of formal policy is possible in this workflow.
- Verified input contract: a GitHub-verified commit on main must contain
  `data/prestart/<race_id>.json` with race ID, JST day, JRA source URL,
  `features` (frame/number/weight only) and canonical SHA-256. Its GitHub
  verification time must precede race day. Append its race ID and commit SHA to
  `data/shadow_inputs.json`. Without such input, the candidate stays pending
  and losses remain null. There is not yet an automated certified-input
  producer in this repository; archived inputs are deliberately not a fallback.
- The candidate's latest summary points to the append-only signed report.
  Tests gate every write. Stage failures after tests, while the runner is still
  available, try to persist only an incident. A wholly lost runner or a racing
  branch tip can prevent that incident commit; the failed Actions run is then
  authoritative.
