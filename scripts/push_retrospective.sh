#!/usr/bin/env bash
# Bounded repair for a retrospective append that races the live unified writer.
set -euo pipefail

base=$(git rev-parse HEAD^)
log=$(mktemp)
trap 'rm -f "$log"' EXIT
push() { git push --porcelain origin HEAD:refs/heads/main >"$log" 2>&1; }
if push; then
    cat "$log"
    exit 0
fi
cat "$log" >&2
if ! grep -Eq '\[rejected\].*\((fetch first|non-fast-forward)\)' "$log"; then
    exit 1
fi
git fetch --no-tags origin refs/heads/main
tip=$(git rev-parse FETCH_HEAD)
if [ "$tip" = "$base" ] || ! git merge-base --is-ancestor "$base" "$tip"; then
    echo 'Retrospective retry refused: remote history did not advance linearly' >&2
    exit 1
fi
# Do not rebase onto changed legacy inputs, code, workflows or reports. In
# particular, only known generated output paths may advance without recomputation.
if ! git diff --quiet "$base" "$tip" -- . ':!unified/data' ':!unified/docs' ':!unified/ledger' ':!unified/kairi_data' ':!unified/UNIFIED_MONITOR.md' ':!unified/UNIFIED_TIPS_ROI.md'; then
    echo 'Retrospective retry refused: remote legacy inputs or code changed' >&2
    exit 1
fi
if ! git diff --quiet "$base" HEAD -- unified; then
    echo 'Retrospective retry refused: candidate contains unified changes' >&2
    exit 1
fi
if ! git rebase --onto "$tip" "$base"; then
    git rebase --abort
    exit 1
fi
python verify_ledgers.py
if ! push; then
    cat "$log" >&2
    exit 1
fi
cat "$log"
