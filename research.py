from __future__ import annotations

import hashlib
import json
import math
import os
import tempfile
import uuid

from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


REGISTERED_FEATURES = frozenset({
    "frame",
    "number",
    "weight",
})

FORBIDDEN_FIELDS = frozenset({
    "odds",
    "final_odds",
    "final_win_odds",
    "confirmed_odds",
    "finish",
    "finish_order",
    "confirmed_finish_order",
    "finish_status",
    "payouts",
    "future_leak",
    "result",
    "winner",
    "winners",
})

ALLOWED_SOURCES = frozenset({
    "registered_features_pre_race",
    "historical_archive_registered_features",
})

HISTORY_PATH = Path("ledger/evaluation_history.jsonl")
CANDIDATES_PATH = Path("data/research_candidates.json")


class CandidateLedgerError(RuntimeError):
    """候補台帳の破損・整合性異常。"""


@dataclass(frozen=True)
class CandidateExperiment:
    candidate_id: str
    features: list[str]
    weight_delta: dict[str, float]
    source: str
    status: str = "shadow_only"
    metrics: dict[str, float] = field(default_factory=dict)
    created_at: str = field(
        default_factory=lambda: datetime.now(timezone.utc).isoformat()
    )


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _to_valid_float(value: Any) -> float | None:
    """欠損・非数値・NaN・Inf・負の評価値を除外する。"""
    if type(value) not in (int, float):
        return None

    try:
        number = float(value)
    except (ValueError, TypeError, OverflowError):
        return None

    if not math.isfinite(number) or number < 0:
        return None

    return number


def _canonical(payload: Any) -> str:
    return json.dumps(
        payload,
        ensure_ascii=False,
        sort_keys=True,
        separators=(",", ":"),
        allow_nan=False,
    )


def _digest(payload: Any) -> str:
    return hashlib.sha256(
        _canonical(payload).encode("utf-8")
    ).hexdigest()


def _atomic_write_json(
    target_path: Path,
    payload: Any,
) -> None:
    """同一ディレクトリ内の一時ファイルからアトミック置換する。"""
    serialized = json.dumps(
        payload, ensure_ascii=False, indent=2, allow_nan=False,
    ) + "\n"
    atomic_write_text(target_path, serialized)


def atomic_write_text(target_path: Path, text: str) -> None:
    _atomic_write_bytes(target_path, text.encode("utf-8"))


def _atomic_write_bytes(target_path: Path, content: bytes) -> None:
    target_path.parent.mkdir(parents=True, exist_ok=True)
    fd, temp_name = tempfile.mkstemp(
        prefix=f".{target_path.name}.",
        suffix=".tmp",
        dir=str(target_path.parent),
    )

    temp_path = Path(temp_name)

    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(content)
            handle.flush()
            os.fsync(handle.fileno())

        os.replace(temp_path, target_path)

    finally:
        # 削除対象は本処理で生成した一時ファイルのみ。
        if temp_path.exists():
            temp_path.unlink()


def _quarantine_copy(
    original_path: Path,
    reason: str,
) -> Path:
    """原本を変更・削除せず、異常内容を別名で保全する。"""
    stamp = datetime.now(timezone.utc).strftime(
        "%Y%m%dT%H%M%S%fZ"
    )

    quarantine_path = original_path.with_name(
        f"{original_path.stem}."
        f"{reason}.{stamp}.{uuid.uuid4().hex[:8]}"
        f"{original_path.suffix}"
    )

    raw = original_path.read_bytes()

    with quarantine_path.open("xb") as handle:
        handle.write(raw)
        handle.flush()
        os.fsync(handle.fileno())

    return quarantine_path


def load_evaluation_history(
    history_path: Path = HISTORY_PATH,
) -> list[dict[str, Any]]:
    """
    専用評価推移台帳を読み込む。

    generations.json は参照しない。
    JSONL破損時は黙って無視せず処理を停止する。
    """
    history_path = Path(history_path)

    if not history_path.exists():
        return []

    records = []

    with history_path.open("r", encoding="utf-8") as handle:
        for line_number, line in enumerate(handle, start=1):
            if not line.strip():
                continue

            try:
                record = json.loads(line)
            except json.JSONDecodeError as exc:
                raise ValueError(
                    f"Invalid evaluation history: "
                    f"line={line_number}"
                ) from exc

            if not isinstance(record, dict):
                raise ValueError(
                    f"Invalid evaluation history record: "
                    f"line={line_number}"
                )

            records.append(record)

    return records


def append_evaluation_history(path: Path, row: dict[str, Any]) -> None:
    """Append with an atomic replacement while preserving every existing byte."""
    if path.is_symlink():
        raise ValueError("evaluation_history_symlink_not_allowed")
    load_evaluation_history(path)
    previous = path.read_bytes() if path.exists() else b""
    separator = b"\n" if previous and not previous.endswith(b"\n") else b""
    _atomic_write_bytes(path, previous + separator + (_canonical(row) + "\n").encode("utf-8"))


def current_stagnation(history: list[dict[str, Any]], generation: int) -> dict[str, Any]:
    return detect_stagnation([
        entry for entry in history if entry.get("generation") == generation
        and entry.get("metric_comparison_valid", True) is True
    ])


def detect_stagnation(
    history: list[dict[str, Any]],
    window_cycles: int = 3,
    min_log_loss_improvement: float = 0.005,
    min_brier_improvement: float = 0.002,
) -> dict[str, Any]:
    """
    新規評価が追加された有効サイクルのみで停滞を判定する。

    - 新規評価件数が0以下のサイクルは除外
    - 欠損・非数値・NaN・Infは除外
    - 同一run/attemptの重複は除外
    - 世代変更前後の指標は混在させない
    """
    if type(window_cycles) is not int or window_cycles < 2:
        raise ValueError("window_cycles must be >= 2")

    if (
        _to_valid_float(min_log_loss_improvement) is None
        or _to_valid_float(min_brier_improvement) is None
        or min_log_loss_improvement <= 0
        or min_brier_improvement <= 0
    ):
        raise ValueError("Invalid improvement thresholds")

    valid_cycles = []
    excluded_cycles = 0
    seen_cycles = set()

    for entry in history:
        if not isinstance(entry, dict):
            excluded_cycles += 1
            continue

        count = entry.get("new_evaluated_count")

        if type(count) is not int or count <= 0:
            excluded_cycles += 1
            continue

        log_loss = _to_valid_float(entry.get("log_loss"))
        brier = _to_valid_float(entry.get("brier_score"))

        if log_loss is None or brier is None:
            excluded_cycles += 1
            continue

        run_id = entry.get("run_id")
        attempt = entry.get("attempt")

        if run_id is not None:
            cycle_id = (str(run_id), str(attempt))

            if cycle_id in seen_cycles:
                excluded_cycles += 1
                continue

            seen_cycles.add(cycle_id)

        valid_cycles.append({
            "generation": entry.get("generation"),
            "log_loss": log_loss,
            "brier_score": brier,
            "new_evaluated_count": count,
        })

    if valid_cycles:
        current_generation = valid_cycles[-1]["generation"]

        # 最後の世代変更以降の連続した有効サイクルのみ。
        current_cycles = []

        for entry in reversed(valid_cycles):
            if entry["generation"] != current_generation:
                break

            current_cycles.append(entry)

        current_cycles.reverse()

    else:
        current_generation = None
        current_cycles = []

    result = {
        "stagnant": False,
        "reason": "insufficient_valid_evaluation_cycles",
        "generation": current_generation,
        "observed_cycles": len(current_cycles),
        "total_valid_cycles": len(valid_cycles),
        "excluded_cycles": excluded_cycles,
        "required_cycles": window_cycles,
        "log_loss_gain": None,
        "brier_gain": None,
    }

    if len(current_cycles) < window_cycles:
        return result

    recent = current_cycles[-window_cycles:]

    log_loss_gain = (
        recent[0]["log_loss"]
        - recent[-1]["log_loss"]
    )

    brier_gain = (
        recent[0]["brier_score"]
        - recent[-1]["brier_score"]
    )

    stagnant = (
        log_loss_gain < min_log_loss_improvement
        and brier_gain < min_brier_improvement
    )

    result.update({
        "stagnant": stagnant,
        "reason": (
            "metric_plateau"
            if stagnant
            else "improving_or_active"
        ),
        "log_loss_gain": round(log_loss_gain, 8),
        "brier_gain": round(brier_gain, 8),
    })

    return result


def validate_candidate_spec(
    features: list[str],
    source: str,
    allowed_features: set[str] | frozenset[str] = REGISTERED_FEATURES,
    payload_keys: set[str] | None = None,
) -> tuple[bool, str]:
    """
    候補仕様の許可リスト検証。

    呼び出し元から許可特徴量を追加されても、
    REGISTERED_FEATURESを超える特徴量は許可しない。
    """
    if not isinstance(source, str) or source not in ALLOWED_SOURCES:
        return False, "unverified_feature_source"

    if not isinstance(features, list) or not features:
        return False, "empty_or_invalid_features"

    if any(
        not isinstance(feature, str)
        or not feature
        or feature != feature.strip()
        for feature in features
    ):
        return False, "invalid_feature_name"

    if len(features) != len(set(features)):
        return False, "duplicate_features"

    normalized = {feature.lower() for feature in features}

    if normalized & FORBIDDEN_FIELDS:
        return False, "forbidden_feature_detected"

    allowed = set(allowed_features) & REGISTERED_FEATURES

    if not set(features) <= allowed:
        return False, "unregistered_feature_detected"

    if payload_keys is not None:
        if any(not isinstance(key, str) for key in payload_keys):
            return False, "invalid_payload_key"

        keys = {
            key.strip().lower()
            for key in payload_keys
        }

        if keys & FORBIDDEN_FIELDS:
            return False, "forbidden_field_in_payload"

        if not keys <= allowed:
            return False, "unregistered_field_in_payload"

    return True, "ok"


def _validate_weight_delta(
    features: list[str],
    weight_delta: dict[str, float],
) -> dict[str, float]:
    if not isinstance(weight_delta, dict) or not weight_delta:
        raise ValueError("empty_or_invalid_weight_delta")

    if not set(weight_delta) <= set(features):
        raise ValueError("unregistered_weight_delta")

    normalized = {}

    for key, value in weight_delta.items():
        if key not in REGISTERED_FEATURES:
            raise ValueError("forbidden_weight_delta")

        if type(value) not in (int, float):
            raise ValueError("invalid_weight_delta")

        try:
            number = float(value)
        except (ValueError, TypeError, OverflowError) as exc:
            raise ValueError("invalid_weight_delta") from exc

        if not math.isfinite(number):
            raise ValueError("nonfinite_weight_delta")

        # 暴走防止のため、1回の候補更新幅を制限する。
        if abs(number) > 0.10:
            raise ValueError("weight_delta_out_of_bounds")

        normalized[key] = number

    if not any(value != 0 for value in normalized.values()):
        raise ValueError("zero_weight_delta")

    return normalized


def _candidate_identity(
    features: list[str],
    weight_delta: dict[str, float],
    source: str,
) -> str:
    return _digest({
        "features": sorted(features),
        "weight_delta": weight_delta,
        "source": source,
    })


def build_candidate_experiment(
    features: list[str],
    weight_delta: dict[str, float],
    source: str,
    allowed_features: set[str] | frozenset[str] = REGISTERED_FEATURES,
    payload_keys: set[str] | None = None,
) -> CandidateExperiment:
    """
    正式世代とは分離された研究候補を作成する。

    不適格な候補は例外として拒否し、保存しない。
    候補作成時にレース結果・確定オッズは読み込まない。
    """
    valid, reason = validate_candidate_spec(
        features,
        source,
        allowed_features,
        payload_keys,
    )

    if not valid:
        raise ValueError(reason)

    normalized_delta = _validate_weight_delta(
        features,
        weight_delta,
    )

    candidate_id = _candidate_identity(
        features,
        normalized_delta,
        source,
    )

    return CandidateExperiment(
        candidate_id=candidate_id,
        features=sorted(features),
        weight_delta=normalized_delta,
        source=source,
        status="shadow_only",
    )


def _validate_candidate_record(
    record: dict[str, Any],
) -> None:
    if not isinstance(record, dict):
        raise ValueError("invalid_candidate_record")

    required = {
        "candidate_id",
        "features",
        "weight_delta",
        "source",
        "status",
        "metrics",
        "created_at",
    }

    if set(record) not in (required, required | {"evaluation"}):
        raise ValueError("invalid_candidate_record_schema")

    valid, reason = validate_candidate_spec(
        record["features"],
        record["source"],
    )

    if not valid:
        raise ValueError(reason)

    normalized_delta = _validate_weight_delta(
        record["features"],
        record["weight_delta"],
    )

    expected_id = _candidate_identity(
        record["features"],
        normalized_delta,
        record["source"],
    )

    if record["candidate_id"] != expected_id:
        raise ValueError("candidate_id_mismatch")

    if record["status"] != "shadow_only":
        raise ValueError("invalid_candidate_status")

    if "evaluation" in record:
        summary = record["evaluation"]
        if not isinstance(summary, dict) or set(summary) != {
            "evaluation_sha256", "sample_count", "status", "delta_log_loss", "delta_brier",
        } or type(summary["sample_count"]) is not int or not 0 <= summary["sample_count"] <= 101:
            raise ValueError("invalid_candidate_evaluation")
        count = summary["sample_count"]
        expected = "diagnostic_complete_no_promotion" if count == 101 else (
            "collecting_held_out" if count else "waiting_for_verified_prestart")
        if summary["status"] != expected or not isinstance(summary["evaluation_sha256"], str) or (
            len(summary["evaluation_sha256"]) != 64 or
            any(ch not in "0123456789abcdef" for ch in summary["evaluation_sha256"])
        ):
            raise ValueError("invalid_candidate_evaluation_identity")
        for key in ("delta_log_loss", "delta_brier"):
            value = summary[key]
            if ((count == 0 and value is not None) or
                (count > 0 and (type(value) not in (int, float) or not math.isfinite(value)))):
                raise ValueError("invalid_candidate_evaluation_metric")

    metrics = record["metrics"]

    if not isinstance(metrics, dict):
        raise ValueError("invalid_candidate_metrics")

    if not set(metrics) <= {"log_loss", "brier_score"}:
        raise ValueError("unregistered_candidate_metric")

    if any(
        _to_valid_float(value) is None
        for value in metrics.values()
    ):
        raise ValueError("invalid_candidate_metric_value")

    if not isinstance(record["created_at"], str):
        raise ValueError("invalid_candidate_timestamp")

    timestamp = datetime.fromisoformat(record["created_at"])

    if timestamp.tzinfo is None:
        raise ValueError("candidate_timestamp_requires_timezone")


def _load_candidate_records(
    output_path: Path,
    *, quarantine: bool = True,
) -> list[dict[str, Any]]:
    if not output_path.exists():
        return []

    try:
        data = json.loads(
            output_path.read_text(encoding="utf-8")
        )

    except (json.JSONDecodeError, UnicodeDecodeError) as exc:
        copied = _quarantine_copy(
            output_path,
            "corrupt",
        ) if quarantine else None

        raise CandidateLedgerError(
            f"Candidate ledger corrupt; "
            f"original preserved; quarantine={copied}"
        ) from exc

    if not isinstance(data, list):
        copied = _quarantine_copy(
            output_path,
            "invalid_type",
        ) if quarantine else None

        raise CandidateLedgerError(
            f"Candidate ledger must be a list; "
            f"original preserved; quarantine={copied}"
        )

    seen = set()

    try:
        for record in data:
            _validate_candidate_record(record)

            candidate_id = record["candidate_id"]

            if candidate_id in seen:
                raise ValueError("duplicate_existing_candidate_id")

            seen.add(candidate_id)

    except (ValueError, TypeError, KeyError) as exc:
        copied = _quarantine_copy(
            output_path,
            "invalid_record",
        ) if quarantine else None

        raise CandidateLedgerError(
            f"Candidate ledger record invalid; "
            f"original preserved; quarantine={copied}"
        ) from exc

    return data


def save_candidate_record(
    experiment: CandidateExperiment,
    output_path: Path = CANDIDATES_PATH,
) -> dict[str, Any]:
    """
    候補台帳のみを更新する。

    - policy.json、generations.json、既存収集・評価台帳は変更しない
    - 同一candidate_idは再登録しない
    - 台帳破損時は原本を保持して処理停止
    - アトミック置換による保存

    呼び出し元はワークフローのconcurrency等で
    複数プロセスによる同時書き込みを防止すること。
    """
    output_path = Path(output_path)

    # 正式台帳等への誤書き込みを防止する。
    if output_path.name != CANDIDATES_PATH.name:
        raise ValueError("invalid_candidate_output_path")

    if output_path.is_symlink():
        raise ValueError("candidate_output_symlink_not_allowed")

    protected_paths = {
        Path("policy.json").resolve(),
        Path("data/races.json").resolve(),
        Path("data/predictions.json").resolve(),
        Path("data/evaluations.json").resolve(),
        Path("data/generations.json").resolve(),
    }

    if output_path.resolve() in protected_paths:
        raise ValueError("protected_ledger_path")

    record = asdict(experiment)

    _validate_candidate_record(record)

    records = _load_candidate_records(output_path)

    for existing in records:
        if existing["candidate_id"] == record["candidate_id"]:
            return existing

    records.append(record)

    _atomic_write_json(
        output_path,
        records,
    )

    return record


def main() -> None:
    """読み取り専用CLI。候補生成・正式世代更新は行わない。"""
    history = load_evaluation_history()

    result = detect_stagnation(history)

    print(json.dumps(
        result,
        ensure_ascii=False,
        indent=2,
        allow_nan=False,
    ))


if __name__ == "__main__":
    main()
