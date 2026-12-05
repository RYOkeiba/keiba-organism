#!/usr/bin/env bash
set -eu
mode="${1:?plan, runner or failure}"
# Protect files from this job's working tree; other workflows can advance main separately.
git diff --quiet HEAD -- data/races.json data/predictions.json data/evaluations.json data/generations.json policy.json ledger legacy_orphans.json .github/workflows/metabolism.yml
git config user.name 'github-actions[bot]'
git config user.email '41898282+github-actions[bot]@users.noreply.github.com'
if [ "$mode" = failure ]; then
  path='unified/ledger/incidents.jsonl'
  if [ ! -f "$path" ] || git diff --quiet HEAD -- "$path" && git ls-files --error-unmatch "$path" >/dev/null 2>&1; then
    python -m unified.incident "$path" "${UNIFIED_STAGE:-workflow}" "${FAILED_STEP:-workflow_failure}"
  fi
  git add -- "$path"
  git diff --cached --quiet -- . ':!unified/ledger/incidents.jsonl'
else
  for path in unified/data unified/ledger unified/UNIFIED_MONITOR.md unified/UNIFIED_TIPS_ROI.md unified/docs/unified_monitor.html unified/docs/unified_tips_roi.html; do
    if [ -e "$path" ]; then git add -- "$path"; fi
  done
  git diff --cached --quiet -- . ':!unified/data' ':!unified/ledger'     ':!unified/UNIFIED_MONITOR.md' ':!unified/UNIFIED_TIPS_ROI.md'     ':!unified/docs/unified_monitor.html' ':!unified/docs/unified_tips_roi.html'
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
python -m unified.paper_publish
git push origin HEAD:main
