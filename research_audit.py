"""Fail-closed integrity and leakage audit for the historical research workflow."""
import datetime as dt
import json
import os
import re
import sys
from pathlib import Path
from zoneinfo import ZoneInfo

import integrity
import predictor
import research
from evolver import scores

JST = ZoneInfo("Asia/Tokyo")


def load_list(path):
    rows = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(rows, list) or any(not isinstance(row, dict) for row in rows):
        raise ValueError(f"Invalid record array: {path.name}")
    return rows


def close_enough(a, b):
    return (research._to_valid_float(a) is not None
            and research._to_valid_float(b) is not None
            and abs(a - b) <= 1e-11)


def validate(root, *, today=None):
    today = today or dt.datetime.now(JST).date()
    races, predictions, evaluations = (load_list(root / f"data/{name}.json")
                                       for name in ("races", "predictions", "evaluations"))
    r, p, e = map(integrity.unique_index, (races, predictions, evaluations))
    if any(len(index) != len(rows) for index, rows in zip((r, p, e), (races, predictions, evaluations))):
        raise ValueError("Duplicate or malformed race ID")
    for row in races + predictions + evaluations:
        rid = row["race_id"]
        day = dt.date.fromisoformat(row["date"])
        if not re.fullmatch(r"[0-9]{12}", rid) or not 1 <= int(rid[4:6]) <= 10 or int(rid[:4]) != day.year:
            raise ValueError(f"Not a JRA race ID/year: {rid}")
        if day >= today:
            raise ValueError(f"Future or same-day historical entry: {rid}")
    for rid, row in r.items():
        if row.get("grade") not in {"G1", "G2", "G3"}:
            raise ValueError(f"Not a flat graded race: {rid}")

    legacy_path = root / "legacy_orphans.json"
    legacy = json.loads(legacy_path.read_text(encoding="utf-8"))["rows"]
    orphan_ids = (p.keys() | e.keys()) - r.keys()
    for rid in orphan_ids:
        pins = {"prediction": p.get(rid, {}).get("sha256"),
                "evaluation": e.get(rid, {}).get("sha256")}
        if legacy.get(rid) != pins:
            raise ValueError(f"New or changed orphan: {rid}")

    policy = json.loads((root / "policy.json").read_text(encoding="utf-8"))
    gates = load_list(root / "data/generations.json")
    predictor.historical_policies(policy, predictions, gates)
    for rid, row in p.items():
        if not integrity.valid_hash(row) or row.get("kind") != "retrospective_benchmark":
            raise ValueError(f"Invalid signed prediction: {rid}")
        features = row["features"]
        if not isinstance(features, list) or not features or any(
            not isinstance(h, dict) or set(h) != research.REGISTERED_FEATURES
            or any(research._to_valid_float(v) is None or v <= 0 for v in h.values()) for h in features
        ) or predictor.feature_rows(features) != features:
            raise ValueError(f"Unregistered or invalid feature payload: {rid}")
        if row["input_sha256"] != integrity.digest(features):
            raise ValueError(f"Input hash mismatch: {rid}")
        expected = predictor.probabilities(features, row["weights"])
        if expected != row["probabilities"]:
            raise ValueError(f"Prediction replay mismatch: {rid}")
        if rid in r and (row["date"] != r[rid]["date"]
                         or features != predictor.feature_rows(r[rid]["horses"])):
            raise ValueError(f"Prediction not bound to archive: {rid}")
        cutoff = row.get("effective_after_date")
        if row["generation"] > 1 and not cutoff or cutoff and row["date"] <= cutoff:
            raise ValueError(f"Prediction outside effective window: {rid}")
    for rid, row in e.items():
        if not integrity.valid_hash(row) or row.get("kind") != "historical_evaluation":
            raise ValueError(f"Invalid signed evaluation: {rid}")
        if rid not in p or any(row.get(k) != p[rid].get(k) for k in ("date", "generation")) or (
            row.get("prediction_sha256") != p[rid]["sha256"]
        ):
            raise ValueError(f"Evaluation not bound to prediction: {rid}")
        winners = set(row["winners"])
        if rid in r and winners != {h["number"] for h in r[rid]["horses"] if h.get("finish") == 1}:
            raise ValueError(f"Evaluation label mismatch: {rid}")
        expected = scores(p[rid]["probabilities"], winners)
        if not all(close_enough(row.get(key), v) for key, v in zip(("log_loss", "brier_score"), expected)):
            raise ValueError(f"Evaluation metric mismatch: {rid}")

    history = research.load_evaluation_history(root / research.HISTORY_PATH)
    keys = set()
    for entry in history:
        key = (entry.get("run_id"), entry.get("attempt"))
        if (not all(isinstance(v, str) and v for v in key) or key in keys
                or type(entry.get("generation")) is not int or type(entry.get("new_evaluated_count")) is not int
                or not isinstance(entry.get("eligible_ids"), list)
                or not all(isinstance(rid, str) for rid in entry["eligible_ids"])):
            raise ValueError("Invalid or duplicate evaluation history entry")
        if any(entry.get(k) is not None and research._to_valid_float(entry[k]) is None
               for k in ("log_loss", "brier_score")):
            raise ValueError("Non-finite evaluation history metric")
        keys.add(key)
    for evidence in ("ledger/rollback.jsonl", "ledger/shadow_evaluations.jsonl"):
        if not all(integrity.valid_hash(row) for row in research.load_evaluation_history(root / evidence)):
            raise ValueError(f"Invalid audit record signature: {evidence}")
    candidates = research._load_candidate_records(root / research.CANDIDATES_PATH, quarantine=False)
    reports = {r.get("evaluation_sha256"): r for r in research.load_evaluation_history(
        root / "ledger/shadow_evaluations.jsonl")}
    for candidate in candidates:
        mirror = candidate.get("evaluation")
        if mirror:
            report = reports.get(mirror["evaluation_sha256"])
            if not report or report.get("candidate_id") != candidate["candidate_id"] or (
                any(report.get(k) != v for k, v in mirror.items())
            ):
                raise ValueError("Shadow candidate report does not match evidence")
    return {"archived": len(r), "predictions": len(p), "evaluations": len(e),
            "orphan_missing_archive": len(orphan_ids),
            "archive_missing_prediction": len(r.keys() - p.keys()),
            "prediction_missing_evaluation": len((r.keys() & p.keys()) - e.keys())}


def incident(root, stage, error_type):
    path = root / "ledger/incidents.jsonl"
    run = os.environ.get("GITHUB_RUN_ID", "local")
    attempt = os.environ.get("GITHUB_RUN_ATTEMPT", "1")
    # Only controlled stage and exception labels are stored; never persist credentials/raw input.
    row = {"kind": "metabolism_failure", "run_id": run, "attempt": attempt,
           "stage": stage, "error_type": error_type, "utc": dt.datetime.now(dt.timezone.utc).isoformat()}
    # Preserve existing bytes even when a historical incident line is malformed.
    if path.is_symlink():
        raise ValueError("Incidents path is a symlink")
    raw = path.read_bytes() if path.exists() else b""
    research._atomic_write_bytes(path, raw + (b"\n" if raw and not raw.endswith(b"\n") else b"")
                                 + (predictor.canonical(row) + "\n").encode())


def main():
    root = Path.cwd()
    if len(sys.argv) == 3 and sys.argv[1] == "incident":
        incident(root, sys.argv[2], "workflow_step_failed")
        return
    try:
        print(predictor.canonical(validate(root)))
    except (OSError, ValueError, KeyError, TypeError, ArithmeticError, research.CandidateLedgerError) as exc:
        print(f"Research audit stopped: {exc}", file=sys.stderr)
        if os.environ.get("GITHUB_ACTIONS") == "true":
            incident(root, "integrity_audit", type(exc).__name__)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
