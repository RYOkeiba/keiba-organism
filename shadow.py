"""Paired, forward-only evaluation. Outcomes are labels, never model inputs."""
import datetime as dt
import json
import math
import os
import re
from functools import lru_cache
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import urlsplit
from urllib.request import Request, urlopen

import integrity
import predictor
import research
from evolver import scores
from research_audit import JST, load_list

INDEX = Path("data/shadow_inputs.json")
REPORT = Path("ledger/shadow_evaluations.jsonl")
MIN_RACES = 101


def load_reports(root):
    report = research.load_evaluation_history(root / REPORT)
    if not all(integrity.valid_hash(row) and row.get("kind") == "shadow_evaluation" for row in report):
        raise ValueError("Invalid shadow evaluation audit record")
    return report


def describe(root, candidates):
    latest = {}
    for row in load_reports(root):
        latest[row["candidate_id"]] = row
    return [{"candidate_id": c["candidate_id"], "status": latest.get(c["candidate_id"], {}).get("status", "waiting"),
             "sample_count": latest.get(c["candidate_id"], {}).get("sample_count", 0),
             "delta_log_loss": latest.get(c["candidate_id"], {}).get("delta_log_loss"),
             "delta_brier": latest.get(c["candidate_id"], {}).get("delta_brier")}
            for c in candidates]


def timestamp(value):
    value = dt.datetime.fromisoformat(value.replace("Z", "+00:00"))
    if value.tzinfo is None:
        raise ValueError("A timezone is required")
    return value


@lru_cache(maxsize=200)
def github_committed_snapshot(commit, blob_path):
    """Read the exact file and GitHub verification time through the official API."""
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        raise ValueError("GitHub verification token unavailable for shadow snapshot")
    repo = "RYOkeiba/keiba-organism"

    def get(path):
        with urlopen(Request("https://api.github.com/repos/" + repo + "/" + path,
                            headers={"Authorization": "Bearer " + token,
                                     "Accept": "application/vnd.github+json",
                                     "User-Agent": "keiba-organism-shadow-verifier"}), timeout=15) as reply:
            return json.load(reply)

    commit_record = get("commits/" + commit)
    proof = commit_record["commit"]["verification"]
    if commit_record["sha"] != commit or proof.get("verified") is not True or not proof.get("verified_at"):
        raise ValueError("GitHub has not verified the snapshot commit signature")
    ref = get(f"git/ref/heads/main")["object"]["sha"]
    if ref != commit:
        ancestry = get(f"compare/{commit}...{ref}")
        if ancestry.get("merge_base_commit", {}).get("sha") != commit:
            raise ValueError("Shadow input proof is not on main")
    import base64
    blob = get(f"contents/{blob_path}?ref={commit}")
    if blob.get("encoding") != "base64":
        raise ValueError("Unsupported GitHub snapshot encoding")
    return json.loads(base64.b64decode(blob["content"])), timestamp(proof["verified_at"])


def vetted_snapshot(ref, race, lookup):
    rid, day = race["race_id"], race["date"]
    if set(ref) != {"race_id", "commit"} or ref["race_id"] != rid or not re.fullmatch(r"[a-f0-9]{40}", ref["commit"]):
        raise ValueError(f"Invalid shadow snapshot locator: {rid}")
    snapshot, certificate_time = lookup(ref["commit"], f"data/prestart/{rid}.json")
    if set(snapshot) != {"race_id", "date", "source", "features", "sha256"} or not integrity.valid_hash(snapshot):
        raise ValueError(f"Invalid signed snapshot fields or digest: {rid}")
    source = urlsplit(snapshot["source"])
    if source.scheme != "https" or source.netloc not in {"www.jra.go.jp", "jra.go.jp"} or (
        snapshot["race_id"] != rid or snapshot["date"] != day
    ):
        raise ValueError(f"Snapshot source/date mismatch: {rid}")
    # Conservative: before the first minute of the JST race day, no guessed post time.
    if certificate_time.astimezone(JST).date() >= dt.date.fromisoformat(day):
        raise ValueError(f"Snapshot not attested before race day: {rid}")
    rows = snapshot["features"]
    if not isinstance(rows, list) or any(
        not isinstance(row, dict) or set(row) != research.REGISTERED_FEATURES
        or any(research._to_valid_float(v) is None or v <= 0 for v in row.values()) for row in rows
    ):
        raise ValueError(f"Unregistered snapshot features: {rid}")
    return predictor.feature_rows(rows), snapshot["sha256"]


def evaluate(root, *, lookup=github_committed_snapshot, today=None):
    today = today or dt.datetime.now(JST).date()
    candidates = research._load_candidate_records(root / research.CANDIDATES_PATH, quarantine=False)
    if not candidates:
        return []
    report_path = root / REPORT
    previous = load_reports(root)
    refs = load_list(root / INDEX) if (root / INDEX).is_file() else []
    source = load_list(root / "data/races.json")
    if any(set(ref) != {"race_id", "commit"} or not isinstance(ref["race_id"], str)
           or not isinstance(ref["commit"], str) or not re.fullmatch(r"[a-f0-9]{40}", ref["commit"])
           for ref in refs):
        raise ValueError("Invalid shadow snapshot index")
    refs_by_id = integrity.unique_index(refs)
    if len(refs_by_id) != len(refs):
        raise ValueError("Duplicate shadow input reference")
    policy = json.loads((root / "policy.json").read_text(encoding="utf-8"))
    cutoff = dt.date.fromisoformat(policy["effective_after_date"]) if policy.get("effective_after_date") else dt.date.min
    baseline = policy["weights"]
    policy_hash = integrity.digest(policy)
    verified_inputs = {}
    reports = []
    for candidate in candidates:
        registered = timestamp(candidate["created_at"]).astimezone(JST).date()
        if registered > today:
            raise ValueError("Candidate registration is in the future")
        floor = max(cutoff, registered)
        comparison = {feature: baseline[feature] + candidate["weight_delta"].get(feature, 0)
                      for feature in research.REGISTERED_FEATURES}
        rows = []
        for race in sorted(source, key=lambda r: (r["date"], r["race_id"])):
            rid = race["race_id"]
            day = dt.date.fromisoformat(race["date"])
            if (not floor < day < today or rid not in refs_by_id or not re.fullmatch(r"[0-9]{12}", rid)
                    or not 1 <= int(rid[4:6]) <= 10 or int(rid[:4]) != day.year
                    or race.get("grade") not in {"G1", "G2", "G3"}):
                continue
            if rid not in verified_inputs:
                verified_inputs[rid] = vetted_snapshot(refs_by_id[rid], race, lookup)
            features, input_hash = verified_inputs[rid]
            # Score only after both distributions are fixed from the same pre-race inputs.
            a = predictor.probabilities(features, baseline)
            b = predictor.probabilities(features, comparison)
            finish = {h["number"] for h in race["horses"] if h.get("finish") == 1}
            if not finish or not finish <= {h["number"] for h in features}:
                continue  # Result cannot be scored against this frozen field.
            loss_a, brier_a = scores(a, finish)
            loss_b, brier_b = scores(b, finish)
            rows.append({"race_id": rid, "date": race["date"], "input_sha256": input_hash,
                         "result_sha256": integrity.digest(sorted(finish)),
                         "baseline_log_loss": loss_a, "shadow_log_loss": loss_b,
                         "baseline_brier": brier_a, "shadow_brier": brier_b})
            if len(rows) == MIN_RACES:
                break
        count = len(rows)
        def delta(shadow_key, baseline_key):
            return math.fsum(r[shadow_key] - r[baseline_key] for r in rows) / count if count else None
        payload = {"kind": "shadow_evaluation", "candidate_id": candidate["candidate_id"],
                   "baseline_generation": policy["generation"], "baseline_policy_sha256": policy_hash,
                   "registered_after_jst": registered.isoformat(), "effective_after_jst": floor.isoformat(),
                   "sample_count": count, "minimum_samples": MIN_RACES,
                   "status": ("diagnostic_complete_no_promotion" if count == MIN_RACES
                              else "collecting_held_out" if count else "waiting_for_verified_prestart"),
                   "delta_log_loss": delta("shadow_log_loss", "baseline_log_loss"),
                   "delta_brier": delta("shadow_brier", "baseline_brier"), "pairs": rows}
        signature = integrity.digest(payload)
        # A completed window is sealed for that baseline version; do not rewrite it after late intake.
        sealed = next((r for r in previous if r["candidate_id"] == candidate["candidate_id"]
                       and r["baseline_policy_sha256"] == policy_hash and r["sample_count"] == MIN_RACES), None)
        if sealed:
            reports.append(sealed)
            continue
        matching = next((r for r in previous if r.get("evaluation_sha256") == signature), None)
        if matching is None:
            matching = dict(payload, evaluation_sha256=signature, utc=dt.datetime.now(dt.timezone.utc).isoformat())
            matching["sha256"] = integrity.digest(matching)
            research.append_evaluation_history(report_path, matching)
            previous.append(matching)
        reports.append(matching)
    mirror = {row["candidate_id"]: row for row in reports}
    updated = [dict(c, evaluation={key: mirror[c["candidate_id"]][key] for key in (
        "evaluation_sha256", "sample_count", "status", "delta_log_loss", "delta_brier")}) for c in candidates]
    if updated != candidates:
        research._atomic_write_json(root / research.CANDIDATES_PATH, updated)
    return reports


if __name__ == "__main__":
    print(predictor.canonical([{k: v for k, v in row.items() if k != "pairs"} for row in evaluate(Path.cwd())]))
