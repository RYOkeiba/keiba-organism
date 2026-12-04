"""Ensure a metabolism run has preserved the records in its checkout."""
import json
import subprocess
from collections import Counter
from pathlib import Path

IMMUTABLE = ("policy.json", "data/generations.json")
GROWING = ("data/races.json", "data/predictions.json", "data/evaluations.json",
           "data/research_candidates.json")
# Mutable operational state, not audit history.
OPERATIONAL = {"ledger/scraper-cursor.json", "ledger/scraper-failed.json"}


def records(raw):
    rows = json.loads(raw)
    if not isinstance(rows, list):
        raise ValueError("Expected a record array")
    return Counter(json.dumps(row, sort_keys=True, ensure_ascii=False,
                              allow_nan=False) for row in rows)


def verify(original, updated, mode):
    if mode == "rows":
        return not (records(original) - records(updated))
    if mode == "append":
        return updated.startswith(original)
    if mode == "unchanged":
        return updated == original
    raise ValueError(f"Unknown preservation mode: {mode}")


def main():
    paths = subprocess.check_output(
        ["git", "ls-tree", "-rz", "--name-only", "HEAD", "--", "ledger", *IMMUTABLE, *GROWING]
    ).decode("utf-8").rstrip("\0").split("\0")
    for name in filter(None, paths):
        path = Path(name)
        if not path.is_file() or path.is_symlink():
            raise ValueError(f"Existing ledger missing or replaced: {name}")
        if name in OPERATIONAL:
            continue
        mode = "rows" if name in GROWING else "append" if path.suffix == ".jsonl" else "unchanged"
        old = subprocess.check_output(["git", "show", f"HEAD:{name}"])
        if not verify(old, path.read_bytes(), mode):
            raise ValueError(f"Existing ledger record changed or removed: {name}")
    print("Existing archive and audit records preserved")


if __name__ == "__main__":
    main()
