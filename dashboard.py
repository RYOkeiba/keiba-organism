"""Render the public research dashboard from verified records."""

import json

from pathlib import Path
from html import escape

from monitor import (
    collect_status,
    strict_records,
    md,
)


ROOT = Path(__file__).resolve().parent


def display(value):
    if value is None:
        return "未計測"

    return str(value)


def format_metric(value, count=None):
    if value is None:
        return "未計測"

    formatted = f"{value:.6f}"

    if count is not None:
        formatted += f" (n={count})"

    return formatted


def atomic_write(path, content):
    """
    ダッシュボード出力のみを更新する。
    収集済みデータ・既存台帳は変更しない。
    """
    path = Path(path)

    path.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    temporary = path.with_suffix(
        path.suffix + ".tmp"
    )

    temporary.write_text(
        content,
        encoding="utf-8",
    )

    temporary.replace(path)


def render():
    # monitor.pyと共通の適格集計。
    summary = collect_status()

    events = []

    # heartbeatのみを旧台帳から取得。
    # cursorや設定スナップショットを
    # 実行イベントとして扱わない。
    for path in (
        ROOT / "ledger"
    ).glob("*.json"):

        try:
            item = json.loads(
                path.read_text(
                    encoding="utf-8"
                )
            )

            if (
                isinstance(item, dict)
                and item.get("kind")
                == "heartbeat"
            ):
                events.append(item)

        except (OSError, ValueError):
            continue

    eligible_ids = set(
        summary["eligible_ids"]
    )

    predictions = [
        dict(row, kind="prediction")

        for row in strict_records(
            ROOT / "data/predictions.json"
        )

        if (
            isinstance(row, dict)
            and row.get("race_id")
            in eligible_ids
        )
    ]

    results = [
        dict(row, kind="evaluation")

        for row in strict_records(
            ROOT / "data/evaluations.json"
        )

        if (
            isinstance(row, dict)
            and row.get("race_id")
            in eligible_ids
        )
    ]

    generations = [
        dict(row, kind="generation")

        for row in strict_records(
            ROOT / "data/generations.json",
            optional=True,
        )

        if isinstance(row, dict)
    ]

    rollback_events = [
        dict(
            row,
            original_kind=row.get("kind"),
            kind="rollback",
        )

        for row in summary["rollback_events"]

        if str(
            row.get("kind", "")
        ).startswith("rollback_")
    ]

    events.extend(predictions)
    events.extend(results)
    events.extend(generations)
    events.extend(rollback_events)

    events.sort(
        key=lambda row: str(
            row.get("utc", "")
        )
    )

    status = json.loads(
        (ROOT / "status.json").read_text(
            encoding="utf-8"
        )
    )

    if not isinstance(status, dict):
        raise ValueError(
            "Invalid status.json"
        )

    def table(title, fields, kind):

        rows = [
            event
            for event in events
            if event.get("kind") == kind
        ]

        header = "".join(
            "<th>"
            + escape(label)
            + "</th>"

            for key, label in fields
        )

        if rows:

            content = "".join(
                "<tr>"
                + "".join(
                    "<td>"
                    + escape(
                        display(
                            event.get(key)
                        )
                    )
                    + "</td>"

                    for key, label in fields
                )
                + "</tr>"

                for event in rows[-100:][::-1]
            )

        else:
            content = (
                "<tr><td colspan='"
                + str(len(fields))
                + "'>記録なし</td></tr>"
            )

        return (
            "<section><h2>"
            + escape(title)
            + "</h2>"
            + "<div class='scroll'>"
            + "<table><thead><tr>"
            + header
            + "</tr></thead><tbody>"
            + content
            + "</tbody></table>"
            + "</div></section>"
        )

    cards = [
        ("孤立の原因区分：レース原本なし（予測／評価）",
         f"{summary['orphan_prediction_count']}／{summary['orphan_evaluation_count']}"),
        ("シャドー独立比較（昇格なし）", summary["shadow_summary"]),
        (
            "稼働記録",
            status.get("recorded_runs"),
        ),
        (
            "取得レース",
            summary["race_count"],
        ),
        (
            "予測記録",
            summary["prediction_count"],
        ),
        (
            "評価記録",
            summary["evaluation_count"],
        ),
        (
            "共通ID",
            summary["common_count"],
        ),
        (
            "検証済み整合ID",
            summary["aligned_count"],
        ),
        (
            "適格評価",
            summary["eligible_count"],
        ),
        (
            "孤立ID",
            summary["isolated_count"],
        ),
        (
            "未予測",
            summary["unpredicted_count"],
        ),
        (
            "現世代",
            summary["generation"],
        ),
        (
            "平均LogLoss",
            format_metric(
                summary["mean_log_loss"],
                summary["eligible_count"],
            ),
        ),
        (
            "平均Brier Score",
            format_metric(
                summary["mean_brier_score"],
                summary["eligible_count"],
            ),
        ),
        (
            "現世代適格評価",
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
            "ID整合性",
            "一致"
            if summary["all_ids_aligned"]
            else "不整合",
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
            "候補実験",
            summary["candidate_count"],
        ),
        (
            "ロールバック完了",
            summary["rollback_count"],
        ),
        (
            "紙上収支",
            "未計測",
        ),
        (
            "完成判定",
            "未達成",
        ),
    ]

    heartbeat = display(
        status.get("last_heartbeat")
    )

    blocker = status.get("blocker")

    if not isinstance(blocker, str):
        blocker = "状態未確認"

    if not summary["all_ids_aligned"]:

        message = (
            "ID整合性未成立。"
            f"孤立ID {summary['isolated_count']}件、"
            f"未予測 {summary['unpredicted_count']}件。"
        )

        if blocker:
            blocker += " / " + message

        else:
            blocker = message

    if not blocker:
        blocker = "記録された障害なし"

    warning = status.get(
        "provenance_warning",
        (
            "Historical archive is not "
            "independently verified; "
            "no certified pre-race snapshots"
        ),
    )

    warning = display(warning)

    body = (
        "<header>"
        "<p>KEIBA ORGANISM / RESEARCH</p>"
        "<h1>生命活動モニター</h1>"
        "<p>最終記録 UTC: "
        + escape(heartbeat)
        + "</p>"
        "</header>"
        "<div class='cards'>"
    )

    body += "".join(
        "<article><small>"
        + escape(label)
        + "</small><strong>"
        + escape(display(value))
        + "</strong></article>"

        for label, value in cards
    )

    body += (
        "</div>"
        "<section>"
        "<h2>現在の障害</h2>"
        "<p>"
        + escape(blocker)
        + "</p>"
        "</section>"
        "<section>"
        "<h2>研究上の制約</h2>"
        "<p>"
        + escape(warning)
        + "</p>"
        "<p>"
        "孤立ID・不整合記録は"
        "原本を保持したまま集計から除外する。"
        "</p>"
        "<p>"
        "候補実験は正式世代と分離して管理する。"
        "</p>"
        "</section>"
    )

    body += table(
        "適格予測記録",
        [
            ("utc", "記録時刻"),
            ("race_id", "レースID"),
            ("generation", "世代"),
            (
                "effective_after_date",
                "適用基準日",
            ),
            ("sha256", "記録ハッシュ"),
        ],
        "prediction",
    )

    body += table(
        "適格評価記録",
        [
            ("utc", "記録時刻"),
            ("race_id", "レースID"),
            ("generation", "世代"),
            ("log_loss", "LogLoss"),
            ("brier_score", "Brier Score"),
        ],
        "evaluation",
    )

    body += table(
        "世代の改善推移",
        [
            ("utc", "記録時刻"),
            ("generation", "世代"),
            (
                "candidate_generation",
                "候補世代",
            ),
            (
                "training_count",
                "学習件数",
            ),
            (
                "validation_count",
                "検証件数",
            ),
            (
                "baseline_loss",
                "旧LogLoss",
            ),
            (
                "candidate_loss",
                "候補LogLoss",
            ),
            (
                "baseline_brier",
                "旧Brier",
            ),
            (
                "candidate_brier",
                "候補Brier",
            ),
            (
                "decision",
                "判定",
            ),
        ],
        "generation",
    )

    body += table(
        "ロールバック履歴",
        [
            ("utc", "UTC"),
            (
                "original_kind",
                "状態",
            ),
            ("reason", "理由"),
            (
                "previous_generation",
                "復元前世代",
            ),
            (
                "restored_generation",
                "復元先世代",
            ),
        ],
        "rollback",
    )

    body += table(
        "代謝履歴",
        [
            ("utc", "UTC"),
            ("run", "実行ID"),
            ("generation", "世代"),
            ("source_status", "取得状態"),
            ("blocker", "障害"),
        ],
        "heartbeat",
    )

    css = (
        "*{box-sizing:border-box}"
        "body{background:#101820;"
        "color:#e4edf3;"
        "font:16px system-ui;"
        "margin:0;padding:32px;"
        "max-width:1250px;margin:auto}"
        "header p,small{color:#9ab2c3}"
        "h1{font-size:clamp(28px,5vw,46px)}"
        ".cards{display:grid;"
        "grid-template-columns:"
        "repeat(auto-fit,minmax(150px,1fr));"
        "gap:14px}"
        "article,section{background:#192632;"
        "border:1px solid #344754;"
        "border-radius:12px;"
        "padding:20px;margin-bottom:18px}"
        "strong{display:block;"
        "font-size:26px;margin-top:10px;"
        "overflow-wrap:anywhere}"
        "h2{font-size:19px}"
        ".scroll{overflow:auto}"
        "table{width:100%;"
        "border-collapse:collapse;"
        "text-align:left}"
        "td,th{padding:12px;"
        "border-bottom:1px solid #344754;"
        "overflow-wrap:anywhere}"
        "th{color:#9ab2c3}"
        "a{color:#92d5ff}"
        "@media(max-width:600px){"
        "body{padding:14px}"
        "article,section{padding:12px}"
        "strong{font-size:20px}"
        "}"
    )

    html = (
        "<!doctype html>"
        "<html lang='ja'>"
        "<head>"
        "<meta charset='utf-8'>"
        "<meta name='viewport' "
        "content='width=device-width,initial-scale=1'>"
        "<meta http-equiv='refresh' content='300'>"
        "<title>生命活動モニター</title>"
        "<style>"
        + css
        + "</style>"
        "</head><body>"
        + body
        + "<footer>"
        "研究専用・実購入なし。"
        "<a href='monitor.html'>"
        "独立研究モニター</a>"
        " / "
        "<a href='https://github.com/"
        "RYOkeiba/keiba-organism'>"
        "公開台帳</a>"
        "</footer></body></html>"
    )

    markdown = [
        "# 生命活動モニター",
        "",
        "最終記録 UTC: " + heartbeat,
        "",
        "| 指標 | 状態 |",
        "|---|---|",
    ]

    markdown.extend(
        "| "
        + md(label)
        + " | "
        + md(value)
        + " |"

        for label, value in cards
    )

    markdown.extend([
        "",
        "## 現在の障害",
        "",
        blocker,
        "",
        "## 研究上の制約",
        "",
        warning,
        "",
        "適格評価のみを平均指標の集計対象とする。",
        "孤立ID・不整合レコードは"
        "原本を保持したまま除外する。",
        "",
        "候補実験は正式世代設定と分離する。",
        "",
        "詳細は "
        "[独立研究モニター](MONITOR.md)"
        " と "
        "[HTMLダッシュボード](docs/index.html)"
        " を参照。",
        "",
    ])

    atomic_write(
        ROOT / "docs/index.html",
        html + "\n",
    )

    atomic_write(
        ROOT / "DASHBOARD.md",
        "\n".join(markdown) + "\n",
    )


if __name__ == "__main__":
    render()
