"""Weekly planning and due-task dispatch for independent, paper-only research."""
import argparse
import datetime as dt
import html
import json
import os
import shutil
import sys
import tempfile
from importlib import import_module
from pathlib import Path

from . import core as c
from . import incident, paper, autonomous
from .source import Fetch

CURSOR=Path("ledger/cursor.json")
MONITOR=Path("UNIFIED_MONITOR.md")
HTML=Path("docs/unified_monitor.html")
PAPER_MD=Path("UNIFIED_TIPS_ROI.md")
PAPER_SUMMARY=Path("ledger/paper_roi_summary.json")
HORIZON=7
MAX_TASKS=75


def policy():
    path=Path(__file__).with_name("policy.json")
    result=c.read_json(path)
    if not isinstance(result,dict) or result.get("auto_promote") not in (False,"gated") or (
        result.get("research_only") is not True or result.get("min_paired_races_per_domain",0)<300
    ):
        raise ValueError("Unified research requires an explicit hardened promotion policy")
    return result


def providers():
    return {domain:import_module(f"unified.{domain}") for domain in c.DOMAINS}


def planned(root, source, fetch, at):
    old=c.validated_plan(root)
    today=at.astimezone(c.JST).date()
    dates=[today+dt.timedelta(days=n) for n in range(HORIZON)]
    start,last=dates[0],dates[-1]
    races={}
    coverage={}
    for domain in c.DOMAINS:
        announced=source[domain].plan(fetch,dates)
        availability=getattr(announced,"coverage",{})
        if availability and (set(availability)!={d.isoformat() for d in dates}
                or set(availability.values())-{"published","no_meeting","unpublished","partial"}):
            raise ValueError("Unexpected schedule source coverage")
        coverage[domain]={d.isoformat():availability.get(d.isoformat(),"unpublished") for d in dates}
        for row in announced:
            item=c.task(row)
            if item is None:
                continue
            day=c.stamp(item["scheduled_start_utc"]).astimezone(c.JST).date()
            key=c.race_key(item)
            if item["domain"]!=domain or day not in dates or key in races:
                raise ValueError("Official planning source returned duplicate or out-of-scope race")
            races[key]=item
            if not availability:
                coverage[domain][day.isoformat()]="partial"
            elif availability[day.isoformat()]=="no_meeting":
                raise ValueError("Source supplied a race on a confirmed non-racing day")
    ticketed={c.race_version(row) for row in c.all_rows(root,"paper_tickets")}
    outcomes={c.race_version(row) for row in c.all_rows(root,"results")
              if c.race_version(row) not in ticketed or row.get("paper") is not None}
    prior=[]
    for existing in old["races"]+old.get("retained_pending",[]):
        key=c.race_key(existing)
        if key in races:
            continue
        day=c.stamp(existing["scheduled_start_utc"]).astimezone(c.JST).date()
        if start<=day<=last:
            # Absence does not prove cancellation. Preserve the old task and halt collection of it.
            races[key]={**existing,"status":"unconfirmed"} if not existing["cancelled"] else existing
        elif start-dt.timedelta(days=14)<=day<start and c.race_version(existing) not in outcomes:
            prior.append(existing)
    values=sorted(races.values(),key=lambda r:(r["scheduled_start_utc"],*c.race_key(r)))
    retained={}
    for day in {c.stamp(r["scheduled_start_utc"]).astimezone(c.JST).date().isoformat() for r in prior}:
        for domain in c.DOMAINS:
            previous=old.get("coverage",{}).get(domain,{}).get(day)
            prior_status=old.get("retained_coverage",{}).get(day,{}).get(domain)
            retained.setdefault(day,{})[domain]=previous or prior_status or "unpublished"
    result={"schema_version":1,"generated_utc":c.iso(at),"horizon_start_jst":start.isoformat(),
            "horizon_end_jst":last.isoformat(),"coverage":coverage,"races":values,
            "retained_pending":prior,"retained_coverage":retained}
    last_by_revision={c.race_version(row):row for row in c.all_rows(root,"schedule")}
    for item in values:
        old_item=last_by_revision.get(c.race_version(item))
        record=c.base_record(item,at)|{"cancelled":item["cancelled"],"status":item.get("status","scheduled")}
        if old_item is None or any(old_item.get(k)!=v for k,v in record.items() if k!="captured_utc"):
            c.append_rows(c.partition(root,record,"schedule"),[record])
    c.write_json(root/c.PLAN,c.signed(result))
    return result


def selected_eligible(records):
    snapshots,results=records["snapshots"],records["results"]
    # Only final results for the exact start revision are compatible with an earlier snapshot.
    latest={}
    for row in sorted(records["schedule"],key=lambda row:c.stamp(row["captured_utc"])):
        latest[c.race_key(row)]=row
    keys={c.race_version(row) for row in results}
    current={c.race_version(row) for row in latest.values()
             if row.get("cancelled") is False and row.get("status")!="unconfirmed"}
    return [row for row in snapshots if row["pre_race_valid"] and c.race_version(row) in keys & current]


def coverage_complete(plan, day):
    statuses=[plan.get("coverage",{}).get(domain,{}).get(day)
              or plan.get("retained_coverage",{}).get(day,{}).get(domain)
              for domain in c.DOMAINS]
    return all(status in {"published","no_meeting"} for status in statuses)


def new_paper_view(root):
    summary=c.read_json(root/PAPER_SUMMARY)
    return summary is None or c.verify(summary).get("schema_version")!=2 or not (root/PAPER_MD).is_file()


def due(root, at):
    plan=c.validated_plan(root)
    state=c.inspect(root)
    if plan["races"] and (new_paper_view(root) or autonomous.previous(root) is None):
        return True
    snaps={c.race_version(r) for r in state["snapshots"]}
    results={c.race_version(r) for r in state["results"]}
    cursor=c.read_json(root/CURSOR,{})
    if not isinstance(cursor,dict):
        raise ValueError("Invalid runtime cursor")
    paid={c.race_version(r) for r in state["results"] if r.get("paper") is not None}
    ticketed={c.race_version(r) for r in state["paper_tickets"]}
    eligible_days={}
    for row in plan["races"]+plan.get("retained_pending",[]):
        v=c.race_version(row)
        if row.get("status")=="unconfirmed" or row["cancelled"] and (v not in ticketed or v in paid):
            continue
        if not row["cancelled"] and v not in snaps and at>=c.stamp(row["pre_race_snapshot_window"][0]):
            return True
        key=":".join(v)
        if (v not in results or v in ticketed and v not in paid) and at>=c.stamp(row["result_fetch_after"]) and (
            key not in cursor or at>=c.stamp(cursor[key])
        ):
            return True
        day=c.stamp(row["scheduled_start_utc"]).astimezone(c.JST).date().isoformat()
        eligible_days.setdefault(day,[]).append(v)
    return any(day not in cursor.get("trained_days",[]) and coverage_complete(plan,day) and set(versions)<=results
               for day,versions in eligible_days.items())


def operate(root, source, fetch, clock):
    plan=c.validated_plan(root)
    old=c.inspect(root)
    previous=autonomous.previous(root)
    boot=autonomous.bootstrap(old)
    old_snapshots={c.race_version(r) for r in old["snapshots"]}
    old_results={c.race_version(r):r for r in old["results"]}
    ticketed={}
    for ticket in old["paper_tickets"]:
        ticketed.setdefault(c.race_version(ticket),[]).append(ticket)
    at=clock()
    cursor=c.read_json(root/CURSOR,{})
    if not isinstance(cursor,dict):
        raise ValueError("Invalid runtime cursor")
    tasks=[]
    pending=[]
    for row in plan["races"]+plan.get("retained_pending",[]):
        v=c.race_version(row)
        prior=old_results.get(v,{})
        if row.get("status")=="unconfirmed" or row["cancelled"] and (v not in ticketed or prior.get("paper") is not None):
            continue
        open_at,close_at=map(c.stamp,row["pre_race_snapshot_window"])
        if not row["cancelled"] and v not in old_snapshots and at>=open_at:
            tasks.append((row,"snapshot" if at<=close_at else "missed"))
        if (v not in old_results or v in ticketed and prior.get("paper") is None) and at>=c.stamp(row["result_fetch_after"]):
            key=":".join(v)
            if key not in cursor or at>=c.stamp(cursor[key]):
                tasks.append((row,"result"))
        pending.append(row)
    order={"snapshot":0,"missed":1,"result":2}
    tasks.sort(key=lambda item:(order[item[1]],item[0]["scheduled_start_utc"],*c.race_key(item[0])))
    changed=bool(plan["races"]) and (new_paper_view(root) or previous is None)
    for race,kind in tasks[:MAX_TASKS]:
        domain=race["domain"]
        version=c.race_version(race)
        if kind in ("snapshot","missed"):
            close=c.stamp(race["pre_race_snapshot_window"][1])
            tick=clock()
            features=source[domain].snapshot(fetch,race) if kind=="snapshot" and tick<=close else None
            row=c.snapshot_record(race,clock(),features)
            if row is not None:
                row=c.signed(row)
                c.append_rows(c.partition(root,row,"snapshots"),[row])
                changed=True
                if row["pre_race_valid"] and all(r.get("horse_name") for r in row["runners"]):
                    models,evidence=autonomous.infer(row,boot,previous,clock)
                    locked_at=c.stamp(evidence["captured_utc"]) if evidence else clock()
                    # Reserve time for the final audit and transport; a second check is made at push.
                    if locked_at < c.stamp(row["scheduled_start_utc"])-dt.timedelta(seconds=45):
                        for role, model in models.items():
                            if model is None:
                                continue
                            fixed=paper.lock(row,model["model_id"],role,model["probabilities"],
                                             model["training_count"],locked_at)
                            locks=paper.budget_locks(row,model["model_id"],role,model["probabilities"],
                                                     model["training_count"],locked_at)
                            if fixed is not None:
                                c.append_rows(c.partition(root,fixed,"paper_tickets"),[fixed,*locks])
                        if evidence:
                            c.append_rows(c.partition(root,evidence,autonomous.FORECAST),[evidence])
        else:
            prior=old_results.get(version)
            requested_at=clock()
            if race["cancelled"]:
                answer={"finish":[],"paper":{"payouts":{k:[] for k in paper.KINDS},
                                              "refunds":{k:[] for k in paper.KINDS},
                                              "void_types":list(paper.KINDS)}}
            else:
                answer=source[domain].result(fetch,race)
            # A runner's post-read clock is the conservative availability bound.
            # Never turn race time, request start, or a reversed clock into proof.
            observed_at=clock()
            if observed_at < requested_at or observed_at < c.stamp(race["result_fetch_after"]):
                raise ValueError("Untrustworthy official result observation time")
            if answer is None:
                cursor[":".join(version)]=c.iso(clock()+dt.timedelta(minutes=25))
                changed=True
                continue
            if not isinstance(answer,dict) or set(answer) not in ({"finish"},{"finish","paper"}):
                raise ValueError("Result adapter emitted unknown fields")
            pay=paper.validate_official(answer["paper"]) if answer.get("paper") is not None else None
            finish=[] if race["cancelled"] and pay else c.validate_finish(answer["finish"])
            if not prior or pay is not None:
                row=c.signed(c.base_record(race,observed_at)|{"finish":finish,"paper":pay})
                c.append_rows(c.partition(root,row,"results"),[row])
                old_results[version]=row
                if pay is not None:
                    for ticket in ticketed.get(version,[]):
                        settlement=paper.settle(ticket,row)
                        c.append_rows(c.partition(root,settlement,"paper_settlements"),[settlement])
                changed=True
            if pay is None and version in ticketed:
                cursor[":".join(version)]=c.iso(clock()+dt.timedelta(minutes=25))
                changed=True
            else:
                cursor.pop(":".join(version),None)
    available_days={}
    for row in pending:
        day=c.stamp(row["scheduled_start_utc"]).astimezone(c.JST).date().isoformat()
        available_days.setdefault(day,[]).append(row)
    now=clock()
    completed=[day for day,rows in sorted(available_days.items())
               if coverage_complete(plan,day)
               and all(c.race_version(row) in old_results and now>=c.stamp(row["result_fetch_after"]) for row in rows)]
    # Periodic train only on complete days and when the evidence set has advanced.
    scored_days=set(cursor.get("trained_days",[]))
    if set(completed)-scored_days:
        from .learning import evaluate
        rows=c.inspect(root)
        eligible=selected_eligible(rows)
        keys={c.race_version(row) for row in eligible}
        report=evaluate(eligible,[row for row in rows["result_labels"] if c.race_version(row) in keys],
                        min_train_races=autonomous.WARMUP, min_gate_races=policy()["min_paired_races_per_domain"])
        report_domains={domain:report.pop(domain.upper()) for domain in c.DOMAINS}
        report["domains"]=report_domains
        by_id={c.race_key(r):r for r in eligible}
        prior={(c.race_key(p),p.get("model_version")) for p in rows["predictions"]}
        for domain,detail in report_domains.items():
            detail["gate"]["promotion_ready"]=detail["gate"].get("shadow_candidate") is True
            for pred in detail.pop("predictions",[]):
                snap=by_id.get((domain.lower(),pred["race_id"]))
                if snap is None:
                    raise ValueError("Learning returned a prediction without eligible source")
                model="walk_forward_v1"
                if (c.race_key(snap),model) in prior:
                    continue
                row={k:snap[k] for k in ("domain","race_id","scheduled_start_utc")}|{
                    "captured_utc":c.iso(now),"model_version":model,"kind":"retrospective_walk_forward",
                    "snapshot_sha256":snap["sha256"],"prediction":pred}
                c.append_rows(c.partition(root,row,"predictions"),[row])
                prior.add((c.race_key(snap),model))
        c.append_rows(root/c.EVALUATIONS,[{"captured_utc":c.iso(now),"trained_through":completed[-1],
                      "auto_promote":False,"report":report}])
        cursor["trained_days"]=sorted(scored_days|set(completed))[-60:]
        changed=True
    if changed:
        pending_keys={":".join(c.race_version(r)) for r in pending}
        cursor={k:v for k,v in cursor.items() if k in pending_keys or k=="trained_days"}
        c.write_json(root/CURSOR,cursor)
    if changed:
        autonomous.refresh(root,c.inspect(root),clock(),enabled=policy()["auto_promote"]=="gated")
    return changed


def publish(root):
    plan=c.validated_plan(root)
    state=c.inspect(root)
    eligible=selected_eligible(state)
    snapshots={c.race_version(row):row for row in state["snapshots"]}
    results={c.race_version(row) for row in state["results"]}
    report=c.read_rows(root/c.EVALUATIONS)
    incidents=c.read_rows(root/c.INCIDENTS)
    head=["# 統合競馬研究モニター","研究専用。条件付き切替はこの統合版の仮想予想のみ。実購入なし。",
          f"番組 {plan.get('horizon_start_jst','未取得')} ～ {plan.get('horizon_end_jst','未取得')}（JST）",
          "|区分|予定|発走前取得|結果取得|除外・未確認|取消|累計適格|",
          "|---|---:|---:|---:|---:|---:|---:|"]
    for domain in (*c.DOMAINS,"total"):
        races=[r for r in plan["races"] if domain in (r["domain"],"total")]
        revisions={c.race_version(r) for r in races}
        active=[r for r in races if not r["cancelled"]]
        capture=sum(snapshots.get(c.race_version(r),{}).get("pre_race_valid") is True for r in active)
        excluded=sum(r.get("status")=="unconfirmed" or snapshots.get(c.race_version(r),{}).get("pre_race_valid") is False for r in active)
        head.append(f"|{domain.upper()}|{len(active)}|{capture}|{len(revisions&results)}|{excluded}|{len(races)-len(active)}|{sum(domain in ('total',r['domain']) for r in eligible)}|")
    head+=["","## 公式番組の公表範囲","|日付（JST）|JRA|NAR|","|---|---|---|"]
    coverage=plan.get("coverage",{})
    labels={"published":"公表済み","partial":"一部公表","no_meeting":"開催なし","unpublished":"未公表"}
    for date in sorted(coverage.get("jra",{})):
        a=labels.get(coverage["jra"].get(date),"未確認")
        b=labels.get(coverage.get("nar",{}).get(date),"未確認")
        head.append(f"|{date}|{a}|{b}|")
    head+=["","## シャドー比較","|区分|評価件数|LogLoss 基準／候補|Brier 基準／候補|昇格準備|","|---|---:|---|---|---|"]
    models=report[-1]["report"]["domains"] if report else {}
    for domain in c.DOMAINS:
        d=models.get(domain,models.get(domain.upper(),{}))
        metrics=d.get("metrics",{}); gate=d.get("gate",{})
        def metric(k):
            a,b=metrics.get(k,{}).get("baseline"),metrics.get(k,{}).get("challenger")
            return f"{a:.6f}／{b:.6f}" if isinstance(a,(int,float)) and isinstance(b,(int,float)) else "未計測"
        n=gate.get("scored_races",0)
        head.append(f"|{domain.upper()}|{n}|{metric('log_loss')}|{metric('brier')}|{'審査可能' if gate.get('promotion_ready') is True else '保留'}|")
    head+=autonomous.monitor_lines(root)
    head+=["","## 障害",f"直近の記録: {incidents[-1]['captured_utc']} {incidents[-1]['stage']}" if incidents else "記録なし"]
    from .paper_dashboard import publish_paper
    publish_paper(root,plan,state)
    head+=["","[仮想売買・予想カード](UNIFIED_TIPS_ROI.md)"]
    raw=("\n".join(head)+"\n")
    c.atomic(root/MONITOR,raw.encode("utf-8"))
    page=['<!doctype html><html lang="ja"><meta charset="utf-8">',
          '<meta name="viewport" content="width=device-width,initial-scale=1"><title>統合競馬研究</title>',
          '<style>main{font:16px system-ui;max-width:65rem;margin:auto;padding:1rem}table{border-collapse:collapse;width:100%}th,td{padding:.5rem;border-bottom:1px solid #888}.scroll{overflow-x:auto}</style><main>']
    table=False
    for line in head+[""]:
        if line.startswith("|"):
            values=line.strip("|").split("|")
            if all(set(v)<=set(":-") for v in values):
                continue
            tag="td" if table else "th"
            if not table:
                page.append('<div class="scroll"><table>'); table=True
            page.append("<tr>"+"".join(f"<{tag}>{html.escape(v)}</{tag}>" for v in values)+"</tr>")
            continue
        if table:
            page.append("</table></div>");table=False
        if line.startswith("#"):
            level=min(2,len(line)-len(line.lstrip("#")))
            page.append(f"<h{level}>{html.escape(line.lstrip('# '))}</h{level}>")
        elif line:
            page.append("<p>"+html.escape(line)+"</p>")
    page.append('<p><a href="unified_tips_roi.html">仮想売買・予想カード</a></p></main></html>')
    from .mobile_view import enhance
    c.atomic(root/HTML,enhance("\n".join(page)+"\n").encode("utf-8"))


def transaction(root, mode, source, fetch, clock=c.now, *, raise_errors=False):
    """Keep the original workspace untouched until all checks and rendering pass."""
    with tempfile.TemporaryDirectory() as temporary:
        staged=Path(temporary)
        try:
            for directory in ("data","ledger","docs"):
                src=root/directory
                if src.exists():
                    if src.is_symlink() or any(p.is_symlink() for p in src.rglob("*")):
                        raise ValueError("Symlink in pipeline output paths")
                    shutil.copytree(src,staged/directory)
            policy()
            c.inspect(staged)
            if mode=="plan":
                planned(staged,source,fetch,clock())
                changed=True
            elif mode=="run":
                changed=operate(staged,source,fetch,clock)
            else:
                raise ValueError("Unknown pipeline stage")
            if not changed:
                print("No due work; zero writes")
                return True
            c.inspect(staged)
            publish(staged)
            for p in staged.rglob("*"):
                if p.is_file():
                    destination=root/p.relative_to(staged)
                    raw=p.read_bytes()
                    if not destination.exists() or destination.read_bytes()!=raw:
                        c.atomic(destination,raw)
            return True
        except (Exception,) as error:
            stage=mode if mode in {"plan","run"} else "unknown"
            incident.record(root/c.INCIDENTS,stage,type(error).__name__)
            if raise_errors:
                raise
            print(f"Unified {stage} stopped: {error}",file=sys.stderr)
            return False


def main():
    a=argparse.ArgumentParser()
    a.add_argument("stage",choices=("plan","run","due"))
    a.add_argument("--root",type=Path,default=Path("unified"))
    v=a.parse_args()
    if v.stage=="due":
        print("yes" if due(v.root,c.now()) else "no")
        return
    source=providers()
    raise SystemExit(0 if transaction(v.root,v.stage,source,Fetch()) else 1)


if __name__=="__main__":
    main()
