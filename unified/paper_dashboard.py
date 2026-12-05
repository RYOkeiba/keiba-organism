"""Render standalone mobile-first paper cards and settled-only accounting."""
import html
from pathlib import Path

from . import core as c, paper

MD=Path("UNIFIED_TIPS_ROI.md")
HTML=Path("docs/unified_tips_roi.html")
SUMMARY=Path("ledger/paper_roi_summary.json")


def marks(row):
    return " / ".join(f"{m['mark']}{m['number']} {m['horse_name']} {m['probability']:.1%}" for m in row["marks"])


def table(src, header, rows):
    def safe(x):
        return str(x).replace("|","｜").replace("\n"," ").replace("\r"," ")
    src.append("| "+" | ".join(map(safe,header))+" |")
    src.append("|"+"|".join("---" for _ in header)+"|")
    for row in rows:
        src.append("| "+" | ".join(map(safe,row))+" |")
    src.append("")


def pct(value):
    return "未計測" if value is None else f"{value:.1f}%"


def publish_paper(root,plan,state):
    tickets=state["paper_tickets"]
    settlements=state["paper_settlements"]
    summary=paper.summary(tickets,settlements)
    c.write_json(root/SUMMARY,c.signed({"schema_version":1,"paper_only":True,"roi_diagnostic_only":True,
                                       "net_roi_denominator":"stake_minus_refund",
                                       "by_market":summary}))
    by_version={}
    for t in tickets:
        by_version.setdefault(c.race_version(t),[]).append(t)
    settled_ticket={s["ticket_sha256"] for s in settlements}
    missed={c.race_version(r) for r in state["snapshots"] if not r["pre_race_valid"]}
    captured={c.race_version(r) for r in state["snapshots"] if r["pre_race_valid"]}
    display=[]
    for race in plan["races"]:
        v=c.race_version(race)
        possible=by_version.get(v,[])
        when=race["scheduled_start_jst"][5:16].replace("T"," ")
        label=f"{race['domain'].upper()} {race['venue_code']} / {race['race_number']}R"
        if not possible:
            status=("取消" if race["cancelled"] else "窓を逃した" if v in missed else
                    "出馬表のみ" if v in captured else "未確定" if race.get("status")=="unconfirmed" else "未ロック")
            display.append((when,label,status,"―","―"))
        for ticket in possible:
            status="精算済" if ticket["sha256"] in settled_ticket else "発走前ロック"
            display.append((when,label,status,ticket["model_id"],marks(ticket)))
    title="# 仮想売買・予想カード"
    src=[title,"","研究専用・実購入なし。発走前の固定100円単位で計算。正式採用は対数損失・Brierのみ。","",
         "## 当日・今後の予想（JST）"]
    table(src,("発走","場コード・レース","状態","モデル","印・馬名・勝率"),display)
    src.extend(["## 累計の仮想損益・ROI",
                "基準と候補が両方精算された同一レースだけを比較。基準のみの参考成績は別集計。",
                "ROI＝純損益÷（投資−返還）。的中率は全額返還レースを除く。払戻と返還は別表示。",""])
    rows=[]
    for r in summary:
        rows.append((r["scope"].upper(),"比較" if r["cohort"]=="paired" else "基準のみ・参考",
                     r["model_role"],paper.LABELS[r["kind"]],r["eligible_races"],r["hit_count"],pct(r["hit_rate_pct"]),
                     r["total_stake_jpy"],r["total_refund_jpy"],r["total_payout_jpy"],r["net_profit_jpy"],pct(r["roi_pct"]),
                     r["max_drawdown_jpy"]))
    table(src,("区分","集計","モデル","券種","件数","的中","的中率","投資","返還","払戻","純損益","ROI","最大DD"),rows)
    src.extend(["## 直近の精算（20レースまで）",""])
    by_sha={t["sha256"]:t for t in tickets}
    result_for={r["sha256"]:r for r in state["results"]}
    latest=sorted({c.race_version(s) for s in settlements},key=lambda v:(c.stamp(v[2]),v[:2]),reverse=True)[:20]
    recent=[]
    for version in latest:
        for item in settlements:
            if c.race_version(item)!=version:
                continue
            labels=result_for[item["result_sha256"]]["finish"]
            when=c.stamp(version[2]).astimezone(c.JST).strftime("%m-%d %H:%M")
            top="／".join(f"{r['place']}着:{r['number']}番" for r in sorted(labels,key=lambda x:(x["place"],x["number"])) if r["place"]<=3)
            ticket=by_sha[item["ticket_sha256"]]
            hits="／".join(paper.LABELS[r["kind"]] for r in item["outcomes"] if r["hits"])
            a,b,d=(sum(x[k] for x in item["outcomes"]) for k in ("stake_jpy","refund_jpy","payout_jpy"))
            recent.append((when,f"{version[0].upper()} {version[1]}",ticket["model_id"],marks(ticket),
                           top or "取消",hits or "―",a,b,d,b+d-a))
    table(src,("発走","レース","モデル","印","確定上位","的中券種","投資","返還","払戻","純損益"),recent)
    if not recent:
        src.append("精算済みの仮想買い目はまだありません。")
    src.extend(["","[統合研究モニターへ戻る](UNIFIED_MONITOR.md)"])
    c.atomic(root/MD,("\n".join(src)+"\n").encode())
    output=['<!doctype html><html lang="ja"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">',
            '<title>仮想売買・予想カード</title><style>body{font:16px system-ui;margin:0;color:#eef;background:#0d1728}main{max-width:75rem;margin:auto;padding:1rem}a{color:#a9d9ff}.scroll{overflow-x:auto}table{width:100%;border-collapse:collapse}th,td{text-align:left;min-width:5rem;padding:.6rem;border-bottom:1px solid #45516b}td:last-child{min-width:8rem}th{position:sticky;top:0;background:#202d47}</style><main>']
    in_table=False
    for line in src:
        if line.startswith("|"):
            values=[x.strip() for x in line.strip("|").split("|")]
            if all(set(v)<=set(":-") for v in values):
                continue
            tag="td" if in_table else "th"
            if not in_table:
                output.append('<div class="scroll"><table>');in_table=True
            output.append("<tr>"+"".join(f"<{tag}>{html.escape(v)}</{tag}>" for v in values)+"</tr>")
            continue
        if in_table:
            output.append("</table></div>");in_table=False
        if line.startswith("#"):
            tag="h2" if line.startswith("##") else "h1"
            output.append(f"<{tag}>{html.escape(line.lstrip('# '))}</{tag}>")
        elif line and not line.startswith("["):
            output.append("<p>"+html.escape(line)+"</p>")
    output.append('<p><a href="unified_monitor.html">統合研究モニターへ戻る</a></p></main></html>')
    c.atomic(root/HTML,("\n".join(output)+"\n").encode())
