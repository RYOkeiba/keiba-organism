"""Replay a verified ledger delta after a concurrent renderer-only deployment."""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

PAPER_HTML = "unified/docs/unified_tips_roi.html"
VIEWS = frozenset({
    PAPER_HTML, "unified/docs/unified_monitor.html", "unified/UNIFIED_MONITOR.md",
    "unified/UNIFIED_TIPS_ROI.md", "unified/docs/dashboard_data.json",
    "unified/docs/race-live.json", "unified/docs/race-archive/index.json",
})


def git(*args, data=None):
    return subprocess.check_output(["git", *args], input=data)


def paths(*args):
    return {p for p in git(*args, "-z").decode().split("\0") if p}


def generated(path):
    return path in VIEWS or bool(re.fullmatch(r"unified/docs/race-archive/\d{4}-\d{2}-\d{2}\.json", path))


def presentation_source(path):
    return path == "unified/dashboard_app.py" or bool(re.fullmatch(
        r"unified/dashboard_assets/[\w.\-]+", path, flags=re.ASCII))


def backup_inputs(raw):
    decoder = raw.decode("utf-8")
    data = re.findall(r'<script type="application/json" id="dashboard-data">(.*?)</script>', decoder, re.DOTALL)
    fallback = re.findall(r'<main id="archive"><h2>互換テーブル</h2>(.*?)</main>', decoder, re.DOTALL)
    if len(data) != 1 or len(fallback) != 1:
        raise ValueError("Expected an unambiguous app payload and archive")
    return json.loads(data[0]), fallback[0]


def verify_preview(old, new):
    # Import AFTER checkout so this is the upstream presentation source.
    from .dashboard_app import render
    data, fallback = backup_inputs(old)
    if render(data, fallback_html=fallback).encode("utf-8") != new:
        raise ValueError("Remote HTML cannot be reconstructed from the upstream source and prior view data")


def replay(candidate, remote, mode):
    base = git("rev-parse", candidate+"^").decode().strip()
    git("merge-base", "--is-ancestor", base, remote)
    # Even disjoint upstream ledger edits make the local evaluation stale.
    # No workflow/model/code change outside the app renderer may escape testing.
    for revision in git("rev-list", "--reverse", base+".."+remote).decode().split():
        parents = git("show", "-s", "--format=%P", revision).decode().split()
        if len(parents) != 1:
            raise ValueError("Cannot replay across an upstream merge")
        changed = paths("diff", "--no-renames", "--name-only", parents[0], revision)
        if (not all(presentation_source(p) or p in {PAPER_HTML, "unified/tests/test_dashboard_research_tabs.py"} for p in changed)
                or PAPER_HTML in changed and not any(map(presentation_source, changed))):
            raise ValueError("Upstream advancement is not limited to reproducible presentation changes")

    local = paths("diff", "--no-renames", "--name-only", base, candidate)
    state = sorted(p for p in local if not generated(p))
    def allowed_output(path):
        if mode == "capture-view":
            return path == "unified/ledger/capture_view.json"
        return path.startswith(("unified/data/", "unified/ledger/"))

    if not all(map(allowed_output, state)):
        raise ValueError("Unexpected local transaction paths")
    if git("status", "--porcelain", "--untracked-files=no"):
        raise ValueError("Refusing to replay from a dirty checkout")

    old = git("show", base+":"+PAPER_HTML)
    git("switch", "--detach", remote)
    verify_preview(old, git("show", remote+":"+PAPER_HTML))
    if state:
        delta = git("diff", "--binary", base, candidate, "--", *state)
        git("apply", "--index", "--binary", "-", data=delta)
        if any(Path(p).read_bytes() != git("show", candidate+":"+p) for p in state):
            raise ValueError("Replayed state bytes differ from the audited transaction")

    # Use the combined ledger and the upstream renderer, without importing
    # fees, outcomes or recalculating the already computed settlement.
    from . import pipeline
    pipeline.publish(Path("unified"), write_summary=False)
    unstaged = paths("diff", "--name-only") | paths("ls-files", "--others", "--exclude-standard")
    if not all(map(generated, unstaged)):
        raise ValueError("View rebuild touched non-presentation inputs")
    if unstaged:
        git("add", "--", *sorted(unstaged))
    if git("diff", "--cached", "--name-only", "--diff-filter=D"):
        raise ValueError("Rebuild would delete an existing tracked file")
    if state and any(git("show", ":"+p) != git("show", candidate+":"+p) for p in state):
        raise ValueError("Rebuilt publication changed state")
    if git("diff", "--cached", "--name-only"):
        git("commit", "-m", f"Unified research: {mode} [skip ci]")


def main():
    args = argparse.ArgumentParser()
    args.add_argument("candidate")
    args.add_argument("upstream")
    args.add_argument("mode", choices=("capture-view", "settle"))
    options = args.parse_args()
    try:
        replay(options.candidate, options.upstream, options.mode)
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        print(f"Publication retry rejected: {error}", file=sys.stderr)
        raise SystemExit(1) from error


if __name__ == "__main__":
    main()
