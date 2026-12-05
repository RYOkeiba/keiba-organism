#!/usr/bin/env bash
set -eu
mode="${1:?plan, runner, capture, capture-view, settle or failure}"
case "$mode" in plan|runner|capture|capture-view|settle|failure) ;; *) exit 2 ;; esac
git config user.name 'github-actions[bot]'
git config user.email '41898282+github-actions[bot]@users.noreply.github.com'

if [ "$mode" = failure ]; then
  # The failed job may already have committed a candidate publication or be
  # mid-rebase. Never publish that branch when recording the failure.
  root="$(git rev-parse --show-toplevel)"
  scratch="$(mktemp -d)"
  cleanup() {
    git -C "$root" worktree remove --force "$scratch/checkout" >/dev/null 2>&1 || true
    rmdir "$scratch" >/dev/null 2>&1 || true
  }
  trap cleanup EXIT
  git fetch --no-tags origin refs/heads/main
  git worktree add --detach "$scratch/checkout" FETCH_HEAD
  cd "$scratch/checkout"
  path='unified/ledger/incidents.jsonl'
  python -m unified.incident "$path" "${UNIFIED_STAGE:-workflow}" "${FAILED_STEP:-workflow_failure}"
  git add -- "$path"
  git diff --cached --quiet -- . ':!unified/ledger/incidents.jsonl'
else
  # Protect this job's checkout, not independent changes made by other jobs.
  git diff --quiet HEAD -- data/races.json data/predictions.json data/evaluations.json data/generations.json policy.json ledger legacy_orphans.json .github/workflows/metabolism.yml
  if [ "$mode" = capture ]; then
    paths='unified/data unified/ledger/capture_status.jsonl unified/ledger/incidents.jsonl'
  elif [ "$mode" = capture-view ]; then
    paths='unified/ledger/capture_view.json unified/UNIFIED_MONITOR.md unified/UNIFIED_TIPS_ROI.md unified/docs/unified_monitor.html unified/docs/unified_tips_roi.html unified/docs/dashboard_data.json unified/docs/race-live.html unified/docs/race-live.json unified/docs/race-archive'
  else
    paths='unified/data unified/ledger unified/UNIFIED_MONITOR.md unified/UNIFIED_TIPS_ROI.md unified/docs/unified_monitor.html unified/docs/unified_tips_roi.html unified/docs/dashboard_data.json unified/docs/race-live.html unified/docs/race-live.json unified/docs/race-archive'
  fi
  for path in $paths; do
    if [ -e "$path" ]; then git add -- "$path"; fi
  done
  if [ "$mode" = capture-view ]; then
    git diff --cached --quiet -- . ':!unified/ledger/capture_view.json' ':!unified/UNIFIED_MONITOR.md' ':!unified/UNIFIED_TIPS_ROI.md' ':!unified/docs/unified_monitor.html' ':!unified/docs/unified_tips_roi.html' ':!unified/docs/dashboard_data.json' ':!unified/docs/race-live.html' ':!unified/docs/race-live.json' ':!unified/docs/race-archive'
  fi
  git diff --cached --quiet -- . ':!unified/data' ':!unified/ledger' ':!unified/UNIFIED_MONITOR.md' ':!unified/UNIFIED_TIPS_ROI.md' ':!unified/docs/unified_monitor.html' ':!unified/docs/unified_tips_roi.html' ':!unified/docs/dashboard_data.json' ':!unified/docs/race-live.html' ':!unified/docs/race-live.json' ':!unified/docs/race-archive'
fi
if [ -n "$(git diff --cached --name-only --diff-filter=D)" ]; then
  echo 'refusing deletions'
  exit 1
fi
if git diff --cached --quiet; then exit 0; fi
python -m unified.check_append
git commit -m "Unified research: ${mode} [skip ci]"
# Merge unrelated committed work without force; conflicts abort.
git pull --rebase origin main
python -m unified.check_append --committed
if [ "$mode" = failure ]; then
  git diff --quiet HEAD^ HEAD -- . ':!unified/ledger/incidents.jsonl'
else
  python -m unified.paper_publish
fi
git push origin HEAD:main
