"""Render independent historical research monitoring."""

import datetime as dt
import json
import math

from html import escape
from pathlib import Path

from integrity import (
    inspect as inspect_integrity,
    unique_index,
    valid_hash,
)

from research import (
    load_evaluation_history,
    current_stagnation,
    HISTORY_PATH,
    CANDIDATES_PATH,
)


ROOT = Path(__file__).resolve().parent


def read(path, default, issues):
    try:
        raw = path.read_text(encoding="utf-8")

        if not raw.strip():
            raise ValueError("Empty JSON file")

        value = json.loads(raw)

        if not isinstance(value, type(default)):
            raise ValueError("Unexpected JSON type")

        return value

    except FileNotFoundError:
        issues.append({
            "utc": "",
            "source": str(path.relative_to(ROOT)),
            "error": "ファイル未作成",
        })
        return default

    except (OSError, ValueError) as exc:
        issues.append({
            "utc": "",
            "source": str(path.relative_to(ROOT)),
            "error": str(exc),
        })
        return default


def strict_records(path, optional=False):
    path = Path(path)

    if optional and not path.exists():
        return []

    value = json.loads(
        path.read_text(encoding="utf-8")
    )

    if not isinstance(value, list):
        raise ValueError(
            f"Expected list: {path}"
        )

    return value


def records(path, issues):
    return [
        row for row in read(path, [], issues)
        if isinstance(row, dict)
    ]


def valid_metric(value):
    if type(value) not in (int, float):
        return False

    try:
        return (
            math.isfinite(value)
            and value >= 0
        )

    except (TypeError, ValueError, OverflowError):
        return False


def mean(rows, key):
    values = [
        row[key]
        for row in rows
        if valid_metric(row.get(key))
    ]

    if not values:
        return None, 0

    result = math.fsum(
        value / len(values)
        for value in values
    )

    return result, len(values)


def display(value):
    return (
        "未計測"
        if value is None
        else str(value)
    )


def md(value):
    return (
        escape(display(value))
        .replace("|", "&#124;")
        .replace("\n", " ")
        .replace("\r", " ")
    )


def ids(rows):
    return {
        row["race_id"]
        for row in rows
        if isinstance(row, dict)
        and isinstance(row.get("race_id"), str)
        and row["race_id"]
    }


def no_invalid_or_duplicate_counts(report):
    """
    現行integrity.pyのリスト形式と、
    将来的なdict形式の双方に対応する。

    不明な型は正常扱いしない。
    """
    counts = report.get(
        "invalid_or_duplicate_counts"
    )

    if isinstance(counts, dict):
        values = list(counts.values())

    elif isinstance(counts, (list, tuple)):
        values = list(counts)

    else:
        return False

    if len(values) != 3:
        return False

    return all(
        type(value) is int and value == 0
        for value in values
    )


def collect_eligible_evaluations(
    races,
    predictions,
    evaluations,
):
    """
    共通の適格評価集計処理。

    孤立ID・重複ID・ハッシュ異常・
    参照不整合・指標異常を除外する。

    既存台帳の変更・削除は行わない。
    """
    report = inspect_integrity(
        races,
        predictions,
        evaluations,
    )

    if not isinstance(report, dict):
        raise ValueError(
            "Invalid integrity report"
        )

    aligned = report.get("aligned")

    if not isinstance(aligned, list):
        raise ValueError(
            "Invalid aligned ID list"
        )

    race_index = unique_index(races)

    prediction_index = unique_index(
        predictions
    )

    evaluation_index = unique_index(
        evaluations
    )

    aligned_ids = set(aligned)

    eligible = []

    today = dt.datetime.now(
        dt.timezone(
            dt.timedelta(hours=9)
        )
    ).date()

    for rid in sorted(aligned_ids):

        if (
            rid not in race_index
            or rid not in prediction_index
            or rid not in evaluation_index
        ):
            continue

        race = race_index[rid]

        prediction = prediction_index[rid]

        evaluation = evaluation_index[rid]

        if not isinstance(rid, str):
            continue

        if len(rid) != 12 or not rid.isdigit():
            continue

        if not 1 <= int(rid[4:6]) <= 10:
            continue

        if race.get("grade") not in (
            "G1", "G2", "G3"
        ):
            continue

        try:
            race_date = dt.date.fromisoformat(
                race["date"]
            )

        except (KeyError, TypeError, ValueError):
            continue

        if race_date >= today:
            continue

        if prediction.get("kind") != (
            "retrospective_benchmark"
        ):
            continue

        if evaluation.get("kind") != (
            "historical_evaluation"
        ):
            continue

        if not valid_hash(prediction):
            continue

        if not valid_hash(evaluation):
            continue

        cutoff = prediction.get(
            "effective_after_date"
        )

        generation = prediction.get(
            "generation"
        )

        if (
            type(generation) is not int
            or generation < 1
        ):
            continue

        if generation > 1 and not cutoff:
            continue

        if cutoff is not None:
            try:
                cutoff_date = (
                    dt.date.fromisoformat(cutoff)
                )

                if race_date <= cutoff_date:
                    continue

            except (TypeError, ValueError):
                continue

        if not valid_metric(
            evaluation.get("log_loss")
        ):
            continue

        if not valid_metric(
            evaluation.get("brier_score")
        ):
            continue

        if evaluation["brier_score"] > 2:
            continue

        eligible.append(evaluation)

    eligible_ids = {
        row["race_id"]
        for row in eligible
    }

    report["eligible_ids"] = sorted(
        eligible_ids
    )

    report["excluded_evaluation_ids"] = sorted(
        ids(evaluations) - eligible_ids
    )

    return report, eligible


def read_rollback_events():
    path = ROOT / "ledger/rollback.jsonl"

    if not path.exists():
        return []

    events = []

    for line_number, line in enumerate(
        path.read_text(
            encoding="utf-8"
        ).splitlines(),
        start=1,
    ):
        if not line.strip():
            continue

        row = json.loads(line)

        if not isinstance(row, dict):
            raise ValueError(
                f"Invalid rollback record: "
                f"line={line_number}"
            )

        if not valid_hash(row):
            raise ValueError(
                f"Rollback record hash mismatch: "
                f"line={line_number}"
            )

        events.append(row)

    return events


def collect_status(*, include_research=True):
    """
    organism.py・dashboard.py・monitor.py
    共通の読み取り専用集計API。
    """
    races = strict_records(
        ROOT / "data/races.json"
    )

    predictions = strict_records(
        ROOT / "data/predictions.json"
    )

    evaluations = strict_records(
        ROOT / "data/evaluations.json"
    )

    policy = json.loads(
        (ROOT / "policy.json").read_text(
            encoding="utf-8"
        )
    )

    if not isinstance(policy, dict):
        raise ValueError(
            "Invalid policy type"
        )

    generation = policy.get("generation")

    if (
        type(generation) is not int
        or generation < 1
    ):
        raise ValueError(
            "Invalid active generation"
        )

    report, eligible = (
        collect_eligible_evaluations(
            races,
            predictions,
            evaluations,
        )
    )

    current = [
        row for row in eligible
        if row.get("generation") == generation
    ]

    ll, _ = mean(
        eligible,
        "log_loss",
    )

    bs, _ = mean(
        eligible,
        "brier_score",
    )

    current_ll, _ = mean(
        current,
        "log_loss",
    )

    current_bs, _ = mean(
        current,
        "brier_score",
    )

    candidates = strict_records(ROOT / CANDIDATES_PATH, optional=True) if include_research else []
    # Imported lazily: the shadow evaluator does not drive the trusted render path.
    from shadow import describe
    shadow_results = describe(ROOT, candidates) if include_research else []
    history = load_evaluation_history(ROOT / HISTORY_PATH) if include_research else []
    stagnation = current_stagnation(history, generation)

    rollback_events = read_rollback_events()

    completed_rollbacks = [
        row for row in rollback_events
        if row.get("kind") == (
            "rollback_completed"
        )
    ]

    race_ids = ids(races)

    prediction_ids = ids(predictions)

    evaluation_ids = ids(evaluations)

    common_ids = (
        race_ids
        & prediction_ids
        & evaluation_ids
    )

    isolated = (
        prediction_ids | evaluation_ids
    ) - race_ids

    complete_alignment = (
        bool(races)
        and race_ids
        == prediction_ids
        == evaluation_ids
        and len(races)
        == len(predictions)
        == len(evaluations)
        == len(eligible)
        and no_invalid_or_duplicate_counts(
            report
        )
    )

    return {
        "generation": generation,

        "race_count": len(races),

        "prediction_count": len(
            predictions
        ),

        "evaluation_count": len(
            evaluations
        ),

        "common_count": len(
            common_ids
        ),

        "aligned_count": len(
            report["aligned"]
        ),

        "eligible_count": len(
            eligible
        ),

        "eligible_ids": report[
            "eligible_ids"
        ],

        "current_generation_count": len(
            current
        ),

        "current_generation_ids": sorted(
            row["race_id"]
            for row in current
        ),

        "isolated_count": len(isolated),
        "orphan_prediction_count": len(report["orphan_predictions"]),
        "orphan_evaluation_count": len(report["orphan_evaluations"]),
        "shadow_results": shadow_results,
        "shadow_summary": "; ".join(
            f"{r['candidate_id']}: n={r['sample_count']}, "
            f"ΔLogLoss={display(r['delta_log_loss'])}, ΔBrier={display(r['delta_brier'])} ({r['status']})"
            for r in shadow_results
        ) or "未登録",

        "isolated_ids": sorted(
            isolated
        ),

        "unpredicted_count": len(
            race_ids - prediction_ids
        ),

        "mean_log_loss": ll,

        "mean_brier_score": bs,

        "current_log_loss": current_ll,

        "current_brier_score": current_bs,

        "all_ids_aligned": complete_alignment,

        "integrity_report": report,

        "stagnation": stagnation,

        "candidate_count": len(
            candidates
        ),

        "rollback_count": len(
            completed_rollbacks
        ),

        "rollback_events": rollback_events,

        "evaluation_history_count": len(
            history
        ),
    }


def collect_ledger_issues(issues):
    ledger = []

    for path in sorted(
        (ROOT / "ledger").glob("*.json")
    ):
        obj = read(path, {}, issues)

        if obj.get("kind"):
            ledger.append(obj)

        for key, item in obj.items():
            if (
                isinstance(item, dict)
                and item.get("error")
            ):
                issues.append({
                    "utc": item.get("utc", ""),
                    "source": key,
                    "error": item["error"],
                })

        for key in (
            "error",
            "blocker",
            "research_error",
        ):
            if obj.get(key):
                issues.append({
                    "utc": obj.get("utc", ""),
                    "source": path.name,
                    "error": obj[key],
                })

    for path in sorted(
        (ROOT / "ledger").glob("*.jsonl")
    ):
        try:
            lines = path.read_text(
                encoding="utf-8"
            ).splitlines()

            for line in lines:
                if not line.strip():
                    continue

                try:
                    event = json.loads(line)

                    if (
                        isinstance(event, dict)
                        and event.get("error")
                    ):
                        issues.append({
                            "utc": event.get(
                                "utc",
                                event.get(
                                    "timestamp",
                                    "",
                                ),
                            ),

                            "source": event.get(
                                "url",
                                path.name,
                            ),

                            "error": event["error"],
                        })

                except ValueError:
                    issues.append({
                        "utc": "",
                        "source": path.name,
                        "error":
                            "Invalid JSONL record",
                    })

        except (OSError, UnicodeError) as exc:
            issues.append({
                "utc": "",
                "source": path.name,
                "error": str(exc),
            })

    return ledger


def format_metric(value, count=None):
    if value is None:
        return None

    formatted = f"{value:.6f}"

    if count is not None:
        formatted += f" (n={count})"

    return formatted


def main():
    issues = []

    policy = read(
        ROOT / "policy.json",
        {},
        issues,
    )

    races = records(
        ROOT / "data/races.json",
        issues,
    )

    predictions = records(
        ROOT / "data/predictions.json",
        issues,
    )

    evaluations = records(
        ROOT / "data/evaluations.json",
        issues,
    )

    generations = records(
        ROOT / "data/generations.json",
        issues,
    )

    ledger = collect_ledger_issues(
        issues
    )

    # 不正な台帳は正常扱いしない。
    # 集計失敗時は例外で停止し、
    # 誤った数値を公開しない。
    summary = collect_status()

    race_ids = ids(races)

    prediction_ids = ids(predictions)

    evaluation_ids = ids(evaluations)

    discrepancies = [
        (
            "取得のみ・予測なし",
            race_ids - prediction_ids,
        ),
        (
            "取得なし・予測あり",
            prediction_ids - race_ids,
        ),
        (
            "取得なし・評価あり",
            evaluation_ids - race_ids,
        ),
        (
            "予測なし・評価あり",
            evaluation_ids - prediction_ids,
        ),
        (
            "予測あり・評価なし",
            prediction_ids - evaluation_ids,
        ),
    ]

    stamp = dt.datetime.now(
        dt.timezone.utc
    ).isoformat()

    cards = [
        ("孤立の原因区分：レース原本なし（予測／評価）",
         f"{summary['orphan_prediction_count']}／{summary['orphan_evaluation_count']}"),
        ("シャドー独立比較（昇格なし）", summary["shadow_summary"]),
        (
            "世代",
            summary["generation"],
        ),
        (
            "レース件数",
            summary["race_count"],
        ),
        (
            "予測件数",
            summary["prediction_count"],
        ),
        (
            "評価件数",
            summary["evaluation_count"],
        ),
        (
            "平均 LogLoss",
            format_metric(
                summary["mean_log_loss"],
                summary["eligible_count"],
            ),
        ),
        (
            "平均 Brier Score",
            format_metric(
                summary["mean_brier_score"],
                summary["eligible_count"],
            ),
        ),
        (
            "台帳イベント",
            len(ledger),
        ),
        (
            "共通ID件数",
            summary["common_count"],
        ),
        (
            "検証済み整合ID",
            summary["aligned_count"],
        ),
        (
            "適格評価件数",
            summary["eligible_count"],
        ),
        (
            "孤立ID件数",
            summary["isolated_count"],
        ),
        (
            "未予測レース",
            summary["unpredicted_count"],
        ),
        (
            "ID整合性",
            "一致"
            if summary["all_ids_aligned"]
            else "不整合",
        ),
        (
            "現世代適格評価件数",
            summary["current_generation_count"],
        ),
        (
            "現世代平均LogLoss",
            format_metric(
                summary["current_log_loss"],
                summary["current_generation_count"],
            ),
        ),
        (
            "現世代平均Brier Score",
            format_metric(
                summary["current_brier_score"],
                summary["current_generation_count"],
            ),
        ),
        (
            "停滞状態",
            summary["stagnation"]["reason"],
        ),
        (
            "停滞判定対象サイクル",
            summary["stagnation"]["observed_cycles"],
        ),
        (
            "評価推移記録数",
            summary["evaluation_history_count"],
        ),
        (
            "候補実験件数",
            summary["candidate_count"],
        ),
        (
            "ロールバック完了件数",
            summary["rollback_count"],
        ),
    ]

    weights = policy.get(
        "weights",
        {},
    )

    weights = (
        list(sorted(weights.items()))
        if isinstance(weights, dict)
        else []
    )

    errors = sorted(
        issues,
        key=lambda row: str(
            row.get("utc") or ""
        ),
        reverse=True,
    )[:20]

    sections = [
        (
            "観測指標",
            ["指標", "値"],
            cards,
        ),

        (
            "ID整合性詳細",
            ["項目", "件数", "ID"],

            [
                [
                    label,
                    len(values),
                    ", ".join(sorted(values)),
                ]
                for label, values
                in discrepancies
            ] + [
                [
                    "取得の重複・無効ID",
                    len(races) - len(race_ids),
                    "",
                ],
                [
                    "予測の重複・無効ID",
                    len(predictions)
                    - len(prediction_ids),
                    "",
                ],
                [
                    "評価の重複・無効ID",
                    len(evaluations)
                    - len(evaluation_ids),
                    "",
                ],
            ],
        ),

        (
            "特徴量重み",
            ["特徴量", "重み"],
            weights,
        ),

        (
            "世代判定履歴",
            [
                "世代",
                "旧 LogLoss",
                "候補 LogLoss",
                "旧 Brier",
                "候補 Brier",
                "判定",
            ],

            [
                [
                    row.get(key)
                    for key in (
                        "generation",
                        "baseline_loss",
                        "candidate_loss",
                        "baseline_brier",
                        "candidate_brier",
                        "decision",
                    )
                ]
                for row in generations[-20:][::-1]
            ],
        ),

        (
            "停滞検知",
            ["項目", "値"],
            [
                [
                    key,
                    value,
                ]
                for key, value
                in summary["stagnation"].items()
            ],
        ),

        (
            "ロールバック履歴",
            [
                "UTC",
                "状態",
                "理由",
                "復元前世代",
                "復元先世代",
            ],

            [
                [
                    event.get("utc"),
                    event.get("kind"),
                    event.get("reason"),
                    event.get("previous_generation"),
                    event.get("restored_generation"),
                ]

                for event in [
                    row
                    for row
                    in summary["rollback_events"]
                    if str(
                        row.get("kind", "")
                    ).startswith("rollback_")
                ][-20:][::-1]
            ],
        ),

        (
            "集計除外ID",
            ["区分", "ID"],
            [
                [
                    "孤立ID",
                    ", ".join(
                        summary["isolated_ids"]
                    ),
                ],
                [
                    "評価対象外",
                    ", ".join(
                        summary[
                            "integrity_report"
                        ][
                            "excluded_evaluation_ids"
                        ]
                    ),
                ],
            ],
        ),

        (
            "直近の障害記録",
            ["UTC", "記録元", "内容"],

            [
                [
                    row.get(key)
                    for key in (
                        "utc",
                        "source",
                        "error",
                    )
                ]
                for row in errors
            ],
        ),
    ]

    warning = (
        "終了済みレースの統計研究。"
        "発走前の公開証跡は未確認。"
        "未計測はゼロと区別する。"
    )

    markdown = [
        "# 独立研究モニター",
        "",
        f"更新 UTC: {stamp}",
        "",
        warning,
        "",
    ]

    html = [
        "<!doctype html>"
        "<html lang='ja'>"
        "<head>"
        "<meta charset='utf-8'>"
        "<meta name='viewport' "
        "content='width=device-width, initial-scale=1'>"
        "<meta http-equiv='refresh' content='300'>"
        "<title>独立研究モニター</title>"
        "<style>"
        "body{font:16px system-ui;"
        "background:#101820;color:#e4edf3;"
        "max-width:1100px;margin:auto;padding:24px}"
        "section{background:#192632;"
        "padding:18px;margin:16px 0;"
        "border-radius:10px;overflow:auto}"
        "table{border-collapse:collapse;width:100%}"
        "th,td{padding:10px;text-align:left;"
        "border-bottom:1px solid #344754;"
        "overflow-wrap:anywhere}"
        "th{color:#a8c2d2}"
        "</style>"
        "</head><body>"
        "<h1>独立研究モニター</h1>"
        "<p>更新 UTC: "
        + escape(stamp)
        + "</p><p>"
        + escape(warning)
        + "</p>"
    ]

    for title, headers, rows in sections:

        if not rows:
            rows = [
                ["記録なし"]
                + [""] * (len(headers) - 1)
            ]

        markdown += [
            "## " + title,
            "",
            "| "
            + " | ".join(map(md, headers))
            + " |",
            "| "
            + " | ".join(
                ["---"] * len(headers)
            )
            + " |",
        ]

        markdown += [
            "| "
            + " | ".join(map(md, row))
            + " |"
            for row in rows
        ] + [""]

        html.append(
            "<section><h2>"
            + escape(title)
            + "</h2><table><thead><tr>"
            + "".join(
                "<th>"
                + escape(header)
                + "</th>"
                for header in headers
            )
            + "</tr></thead><tbody>"
        )

        html.extend(
            "<tr>"
            + "".join(
                "<td>"
                + escape(display(value))
                + "</td>"
                for value in row
            )
            + "</tr>"
            for row in rows
        )

        html.append(
            "</tbody></table></section>"
        )

    html.append(
        "</body></html>"
    )

    outputs = [
        (
            ROOT / "MONITOR.md",
            "\n".join(markdown),
        ),
        (
            ROOT / "docs/monitor.html",
            "\n".join(html),
        ),
    ]

    for path, content in outputs:

        path.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        temporary = path.with_suffix(
            path.suffix + ".tmp"
        )

        temporary.write_text(
            content + "\n",
            encoding="utf-8",
        )

        temporary.replace(path)


if __name__ == "__main__":
    main()
