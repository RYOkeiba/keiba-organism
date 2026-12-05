"""Read-only, bounded dashboard projection of diagnostics (never promotion data)."""
import json
import re
from pathlib import Path
from . import core as c

REPORT = Path("ledger/study_report.json")
PREFIX = "定量診断データSHA: "
TITLE = "事後の定量診断研究（Layer A/B）"


def _count(v):
    return v if type(v) is int and v >= 0 else 0


def _read(root):
    try:
        path = root/REPORT
        if path.stat().st_size > 4_000_000 or path.is_symlink():
            return None
        report = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    if not isinstance(report,dict) or not all(
        isinstance(report.get(k),str) and re.fullmatch(fr"[0-9a-f]{{{length}}}",report[k])
        for k,length in (("settled_dataset_sha256",64),("source_commit",40))
    ):
        return None
    try:
        return c.verify(report) if report.get("study_only") is True and report.get("promotion_eligible") is False else None
    except ValueError:
        return None


def stale(root, md):
    report = _read(root)
    if report is None:
        return False
    marker = PREFIX + report["settled_dataset_sha256"]
    return not md.is_file() or marker not in md.read_text(encoding="utf-8")


def lines(root):
    out = ["", "## "+TITLE, "独立した事後診断。事前封印された昇格用レースを除外し、本番判定や配分を書き換えません。"]
    report = _read(root)
    if report is None:
        return out+["診断結果はまだ未公開です。", ""]
    out.extend([f"診断入力コミット: {report['source_commit']}。候補取得 {_count(report.get('candidate_captured_races'))} R、"
                f"封印済み除外 {_count(report.get('sealed_races_excluded'))} R。",
                PREFIX+report["settled_dataset_sha256"]])
    domains = report.get("domains")
    if isinstance(domains,dict):
        for name in ("JRA","NAR"):
            d = domains.get(name)
            if not isinstance(d,dict):
                continue
            scored = d.get("scored")
            if not isinstance(scored,dict):
                scored = {}
            status = scored.get("status")
            verdict = "診断あり" if isinstance(scored.get("metrics"),dict) else "判定なし（標本不足または未計測）"
            out.append(f"{name}: 適格精算 {_count(d.get('eligible_settled_races'))} R、"
                       f"採点 {_count(scored.get('races'))} R / {_count(scored.get('race_days'))} 開催日。{verdict}。")
    hypotheses, ready = set(),set()
    if isinstance(domains,dict):
        for d in domains.values():
            for h in d.get("hypotheses",[]) if isinstance(d,dict) else []:
                if isinstance(h,dict) and isinstance(h.get("id"),str):
                    hypotheses.add(h["id"])
                    if h.get("status")=="pr_ready":
                        ready.add(h["id"])
    out.append(f"仮説 {len(hypotheses)} 件、PR候補 {len(ready)} 件。")
    return out+[""]
