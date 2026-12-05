"""Render standalone mobile-first paper cards and settled-only accounting."""
import html
import json
import os
import re
import subprocess
from pathlib import Path

from . import core as c, paper, autonomous, study_view
from .budget_metrics import evaluate_budget
from .mobile_view import enhance_paper
from .dashboard_data import WITHHELD, build_dashboard_data, fixed_public_summary, is_uniform, public_paper_records

MD=Path("UNIFIED_TIPS_ROI.md")
HTML=Path("docs/unified_tips_roi.html")
SUMMARY=Path("ledger/paper_roi_summary.json")
DATA=Path("docs/dashboard_data.json")


def marks(row):
    if is_uniform(row):
        return WITHHELD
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


def amounts(ticket):
    if is_uniform(ticket):
        return "—"
    bets=" / ".join(f"{paper.LABELS[t['kind']]} {'-'.join(map(str,t['numbers']))} ¥{t['stake_jpy']:,}"
                    for t in ticket["tickets"]) or "見送り"
    return f"{bets}。未投資 ¥{ticket['unspent_cash_jpy']:,}。{ticket['allocation_reason']}"


def read_num(row,*keys):
    for key in keys:
        if key in row:
            return row[key]
    return 0


def _budget_metric_table(src,metrics,*,cohort=False):
    rows=[]
    for m in metrics:
        if m["regime"]!="all":
            continue
        ci=m.get("roi_ci95_pct")
        roi=pct(m.get("roi_pct"))
        interval=(f"{pct(ci['lower'])}〜{pct(ci['upper'])}" if ci is not None else
                  "版混在・区間なし" if m.get("mixed_cohorts") else "標本不足")
        sr=m.get("sharpe_like_ratio")
        volatility=m.get("return_volatility")
        ident=(m["model_id"],m["allocation_version"]) if cohort else ()
        rows.append((m["scope"].upper(),m["model_role"],*ident,m["strategy_id"],m["bet_races"],pct(m.get("skip_rate_pct")),
                     pct(m.get("hit_rate_pct")),pct(m.get("torigami_rate_pct")),
                     read_num(m,"stake_jpy","total_stake_jpy"),read_num(m,"refund_jpy","total_refund_jpy"),
                     read_num(m,"payout_jpy","total_payout_jpy"),m["net_profit_jpy"],
                     f"{roi}（{interval}）",m["max_drawdown_jpy"],"未計測" if volatility is None else f"{volatility:.2f}","未計測" if sr is None else f"{sr:.3f}"))
    identifiers=("モデルID","配分版") if cohort else ()
    table(src,("区分","モデル",*identifiers,"戦略","投資レース","見送り","的中","トリガミ","投資","返還","払戻",
               "損益","純損益率・推定範囲（95%）","最大の落ち込み","変動幅（ポイント）","値動きに対する成績"),rows)


def _budget_recommendation_table(src,recommendations,*,cohort=False):
    brief=[]
    for rec in recommendations:
        label=rec.get("best_strategy_id") or rec.get("best_strategy") or rec.get("leading_strategy_id") or "なし"
        note=rec.get("next_hypothesis") or rec.get("next_rule_hypothesis") or rec.get("suggestion") or "同一条件でデータを追加"
        mix=rec.get("bet_type_mix") or rec.get("bet_mix") or rec.get("leading_mix") or {}
        mix_text="／".join(f"{paper.LABELS.get(k,k)} {v}" for k,v in mix.items()) if isinstance(mix,dict) else str(mix)
        adverse=rec.get("leak_diagnostic") or rec.get("diagnostic") or rec.get("reason") or "未計測"
        ident=(rec["model_id"],rec["allocation_version"]) if cohort else ()
        brief.append((str(rec["scope"]).upper(),rec["regime"],rec["model_role"],*ident,label,rec.get("status","保留"),
                      mix_text or "―",adverse,note))
    identifiers=("モデルID","配分版") if cohort else ()
    table(src,("区分","確信度","モデル",*identifiers,"候補","判定","券種構成","損益・注意点","次の検証"),brief)


def budget_tables(src,budget):
    src.extend(["## 1万円枠・戦略別効率","累計は公開対象の仮想精算だけを集計します。"
                "新規ロックは全戦略で1万円を配分し、旧版の見送りは変更しません。"
                "純損益率は純損益÷実質投資。見送りは損失に含めません。単一のモデル・配分版の95%区間はJST開催日単位の再標本化。",""])
    _budget_metric_table(src,budget["metrics"])
    if budget.get("cohort_metrics"):
        src.extend(["モデルID・配分版別の精算。legacyは配分版の記載がない旧記録です。",""])
        _budget_metric_table(src,budget["cohort_metrics"],cohort=True)
    src.extend(["## 配分分析（budget_metrics）","標本不足なら勝者なし。異なるモデル・配分版は混ぜて推奨せず、運用中の配分は自動変更しません。",""])
    _budget_recommendation_table(src,budget["recommendations"])
    if budget.get("cohort_recommendations"):
        src.extend(["モデルID・配分版別の比較は、全戦略が精算された同一レースだけを対象にします。",""])
        _budget_recommendation_table(src,budget["cohort_recommendations"],cohort=True)



def input_commit(ref="HEAD"):
    """Use the actual checked-out input revision, not the scheduler event SHA."""
    try:
        raw = subprocess.check_output(("git", "rev-parse", ref), stderr=subprocess.DEVNULL,
                                      text=True, timeout=2).strip()
    except (OSError, subprocess.SubprocessError):
        return None
    return raw if re.fullmatch(r"[0-9a-f]{40}", raw) else None


def publish_paper(root,plan,state,*,write_summary=True,source_ref=None):
    tickets,settlements=public_paper_records(state)
    summary=fixed_public_summary(tickets,settlements)
    strategy=evaluate_budget(tickets,settlements)
    dashboard=build_dashboard_data(root,plan=plan,state=state,source_commit=input_commit(source_ref or ("HEAD" if write_summary else "origin/main")),
                                   budget_summary=strategy,fixed_summary=summary)
    payload=json.dumps(dashboard,ensure_ascii=False,allow_nan=False,separators=(",",":"))
    if write_summary:
        actual_tickets,actual_settlements=state["paper_tickets"],state["paper_settlements"]
        c.write_json(root/SUMMARY,c.signed({"schema_version":2,"paper_only":True,"roi_diagnostic_only":True,
                                       "net_roi_denominator":"stake_minus_refund",
                                       "by_market":paper.summary(actual_tickets,actual_settlements),
                                       "budget_efficiency":evaluate_budget(actual_tickets,actual_settlements)}))
    by_version={}
    for t in tickets:
        by_version.setdefault(c.race_version(t),[]).append(t)
    settled_ticket={s["ticket_sha256"] for s in settlements}
    missed={c.race_version(r) for r in state["snapshots"] if not r["pre_race_valid"]}
    captured={c.race_version(r) for r in state["snapshots"] if r["pre_race_valid"]}
    display=[]
    for race in plan["races"]:
        v=c.race_version(race)
        lock_rows=by_version.get(v,[])
        possible=[t for t in lock_rows if t.get("strategy_id") in ("S1_equal_5types","S5_adaptive_allocator")]
        when=race["scheduled_start_jst"][5:16].replace("T"," ")
        label=f"{race['domain'].upper()} {race['venue_code']} / {race['race_number']}R"
        if not possible:
            status=("取消" if race["cancelled"] else "窓を逃した" if v in missed else
                    "出馬表のみ" if v in captured else "未確定" if race.get("status")=="unconfirmed" else "未ロック")
            own_marks={t["model_id"]:t for t in lock_rows}
            if own_marks:
                for model,t in own_marks.items():
                    display.append((when,label,status,model,marks(t),"―"))
            else:
                display.append((when,label,status,"―","―","―"))
        for ticket in possible:
            status="精算済" if ticket["sha256"] in settled_ticket else "発走前ロック"
            detail="—" if is_uniform(ticket) else amounts(ticket) if "strategy_id" in ticket else "固定100円版（別集計）"
            display.append((when,label,status,ticket["model_id"]+" / "+ticket.get("strategy_id","固定100円"),marks(ticket),detail))
    title="# 仮想売買・予想カード"
    src=[title,"","研究専用・実購入なし。発走前の固定100円単位で計算。正式採用は対数損失・確率の二乗誤差のみ。",
         "[公開モニター](https://ryokeiba.github.io/keiba-organism/unified_tips_roi.html) ｜ [開催カレンダー](https://ryokeiba.github.io/keiba-organism/unified_tips_roi.html#calendar) ｜ [表示用JSON](docs/dashboard_data.json)","",
         "予想と収支は、発走前に差が出たモデルの仮想記録だけを表示します。","",
         "公開モニターでは「これから／結果」と収支の開催日を切り替えられます。この文書の収支表は累計です。","",
         *[line.replace("uniform_no_training_v1","非公開の研究対照") for line in autonomous.monitor_lines(root)],
         "## 当日・今後の予想（JST）"]
    table(src,("発走","場コード・レース","状態","モデル","印・馬名・勝率","S5の仮想配分・理由／S1の対照"),display)
    budget_tables(src,strategy)
    src.extend(["## 固定100円の比較用集計（1万円戦略とは別）",
                "公開対象に残ったモデル別の仮想成績。モデルごとに対象レース数が異なります。",
                "純損益率＝純損益÷（投資−返還）。的中率は全額返還レースを除く。払戻と返還は別表示。",""])
    rows=[]
    for r in summary:
        rows.append((r["scope"].upper(),r["model_role"],
                     r["model_id"],paper.LABELS[r["kind"]],r["eligible_races"],r["hit_count"],pct(r["hit_rate_pct"]),
                     r["total_stake_jpy"],r["total_refund_jpy"],r["total_payout_jpy"],r["net_profit_jpy"],pct(r["roi_pct"]),
                     r["max_drawdown_jpy"]))
    table(src,("区分","役割","モデル","券種","件数","的中","的中率","投資","返還","払戻","純損益","純損益率","最大の落ち込み"),rows)
    src.extend(["## 直近の精算（20レースまで）",""])
    by_sha={t["sha256"]:t for t in tickets}
    result_for={r["sha256"]:r for r in state["results"]}
    latest=sorted({c.race_version(s) for s in settlements if "strategy_id" in s},key=lambda v:(c.stamp(v[2]),v[:2]),reverse=True)[:20]
    recent=[]
    for version in latest:
        for item in settlements:
            if c.race_version(item)!=version or "strategy_id" not in item:
                continue
            labels=result_for[item["result_sha256"]]["finish"]
            when=c.stamp(version[2]).astimezone(c.JST).strftime("%m-%d %H:%M")
            top="／".join(f"{r['place']}着:{r['number']}番" for r in sorted(labels,key=lambda x:(x["place"],x["number"])) if r["place"]<=3)
            ticket=by_sha[item["ticket_sha256"]]
            hits="／".join(paper.LABELS[r["kind"]] for r in item["outcomes"] if r["hits"])
            a,b,d=(sum(x[k] for x in item["outcomes"]) for k in ("stake_jpy","refund_jpy","payout_jpy"))
            recent.append((when,f"{version[0].upper()} {version[1]}",ticket["model_id"],ticket.get("strategy_id","固定100円"),marks(ticket),
                           top or "取消",hits or "―",a,b,d,b+d-a))
    table(src,("発走","レース","モデル","戦略","印","確定上位","的中券種","投資","返還","払戻","純損益"),recent)
    if not recent:
        src.append("精算済みの仮想買い目はまだありません。")
    src.extend(study_view.lines(root))
    src.extend(["","[統合研究モニターへ戻る](UNIFIED_MONITOR.md)"])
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
    rendered=enhance_paper("\n".join(output)+"\n",dashboard)
    c.atomic(root/MD,("\n".join(src)+"\n").encode())
    c.atomic(root/HTML,rendered.encode())
    c.atomic(root/DATA,(payload+"\n").encode())
    from .public_predictions import publish
    publish(root,dashboard)


if __name__=="__main__":
    # Regenerate only the three presentation artifacts from a clean checkout.
    root=Path("unified")
    publish_paper(root,c.validated_plan(root),c.inspect(root),write_summary=False)
