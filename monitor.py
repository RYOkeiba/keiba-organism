"""Render independent historical research monitoring from local repository files."""
import datetime as dt
import json
import math
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def read(path, default, issues):
    try:
        raw = path.read_text(encoding="utf-8")
        if not raw.strip():
            return default
        value = json.loads(raw)
        if not isinstance(value, type(default)):
            raise ValueError("Unexpected JSON type")
        return value
    except FileNotFoundError:
        issues.append({"utc":"","source":str(path.relative_to(ROOT)),"error":"ファイル未作成"})
        return default
    except (OSError, ValueError) as exc:
        issues.append({"utc": "", "source": str(path.relative_to(ROOT)), "error": str(exc)})
        return default

def records(path, issues):
    return [r for r in read(path, [], issues) if isinstance(r, dict)]

def mean(rows, key):
    vals = [r[key] for r in rows if isinstance(r.get(key), (int,float))
            and not isinstance(r[key], bool) and math.isfinite(r[key]) and r[key]>=0]
    return (math.fsum(v/len(vals) for v in vals), len(vals)) if vals else (None, 0)

def display(value):
    return "未計測" if value is None else str(value)

def md(value):
    return escape(display(value)).replace("|", "&#124;").replace("\n", " ").replace("\r", " ")

def main():
    issues = []
    policy = read(ROOT/"policy.json", {}, issues)
    races = records(ROOT/"data/races.json", issues)
    predictions = records(ROOT/"data/predictions.json", issues)
    evaluations = records(ROOT/"data/evaluations.json", issues)
    generations = records(ROOT/"data/generations.json", issues)
    ledger = []
    for path in sorted((ROOT/"ledger").glob("*.json")):
        obj = read(path, {}, issues)
        if obj.get("kind"):
            ledger.append(obj)
        for key, item in obj.items():
            if isinstance(item, dict) and item.get("error"):
                issues.append({"utc":item.get("utc",""),"source":key,"error":item["error"]})
        for key in ("error","blocker"):
            if obj.get(key):
                issues.append({"utc":obj.get("utc",""),"source":path.name,"error":obj[key]})
    for path in sorted((ROOT/"ledger").glob("*.jsonl")):
        try:
            for line in path.read_text(encoding="utf-8").splitlines():
                if not line.strip():
                    continue
                try:
                    event = json.loads(line)
                    if isinstance(event,dict) and event.get("error"):
                        issues.append({"utc":event.get("utc",""),"source":event.get("url",path.name),"error":event["error"]})
                except ValueError:
                    issues.append({"utc":"","source":path.name,"error":"Invalid JSONL record"})
        except (OSError, UnicodeError) as exc:
            issues.append({"utc":"","source":path.name,"error":str(exc)})
    def ids(rows):
        return {r["race_id"] for r in rows if isinstance(r.get("race_id"), str) and r["race_id"]}
    race_ids, prediction_ids, evaluation_ids = map(ids, (races, predictions, evaluations))
    common = race_ids & prediction_ids & evaluation_ids
    discrepancies = [
        ("取得のみ・予測なし", race_ids - prediction_ids),
        ("取得なし・予測あり", prediction_ids - race_ids),
        ("取得なし・評価あり", evaluation_ids - race_ids),
        ("予測なし・評価あり", evaluation_ids - prediction_ids),
        ("予測あり・評価なし", prediction_ids - evaluation_ids),
    ]
    integrity = (race_ids == prediction_ids == evaluation_ids and
                 len(races) == len(race_ids) and len(predictions) == len(prediction_ids) and
                 len(evaluations) == len(evaluation_ids))
    aligned = [r for r in evaluations if r.get("race_id") in common]
    ll,nll=mean(aligned,"log_loss")
    bs,nbs=mean(aligned,"brier_score")
    stamp=dt.datetime.now(dt.timezone.utc).isoformat()
    cards=[("世代",policy.get("generation")),("レース件数",len(races)),
           ("予測件数",len(predictions)),("評価件数",len(evaluations)),
           ("平均 LogLoss",None if ll is None else f"{ll:.6f} (n={nll})"),
           ("平均 Brier Score",None if bs is None else f"{bs:.6f} (n={nbs})"),
           ("台帳イベント",len(ledger)),("共通ID件数",len(common)),("ID整合性","一致" if integrity else "不整合")]
    weights=policy.get("weights",{})
    weights=list(sorted(weights.items())) if isinstance(weights,dict) else []
    errors=sorted(issues,key=lambda r:str(r.get("utc") or ""),reverse=True)[:20]
    sections=[("観測指標",["指標","値"],cards),
              ("ID整合性詳細",["項目","件数","ID"],[[label,len(values),", ".join(sorted(values))] for label,values in discrepancies]+[["取得の重複・無効ID",len(races)-len(race_ids),""],["予測の重複・無効ID",len(predictions)-len(prediction_ids),""],["評価の重複・無効ID",len(evaluations)-len(evaluation_ids),""]]),
              ("特徴量重み",["特徴量","重み"],weights),
              ("世代判定履歴",["世代","旧 LogLoss","候補 LogLoss","判定"],
               [[g.get(k) for k in ("generation","baseline_loss","candidate_loss","decision")] for g in generations[-20:][::-1]]),
              ("直近の障害記録",["UTC","記録元","内容"],
               [[e.get(k) for k in ("utc","source","error")] for e in errors])]
    markdown=["# 独立研究モニター","",f"更新 UTC: {stamp}","","終了済みレースの統計研究。未計測はゼロと区別する。",""]
    html=["<!doctype html><html lang='ja'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width, initial-scale=1'><meta http-equiv='refresh' content='300'><title>独立研究モニター</title><style>body{font:16px system-ui;background:#101820;color:#e4edf3;max-width:1100px;margin:auto;padding:24px}section{background:#192632;padding:18px;margin:16px 0;border-radius:10px;overflow:auto}table{border-collapse:collapse;width:100%}th,td{padding:10px;text-align:left;border-bottom:1px solid #344754;overflow-wrap:anywhere}th{color:#a8c2d2}</style></head><body><h1>独立研究モニター</h1><p>更新 UTC: "+escape(stamp)+"</p><p>終了済みレースの統計研究。未計測はゼロと区別する。</p>"]
    for title, headers, rows in sections:
        if not rows:
            rows=[["記録なし"]+[""]*(len(headers)-1)]
        markdown += ["## "+title,"","| "+" | ".join(map(md,headers))+" |","| "+" | ".join(["---"]*len(headers))+" |"]
        markdown += ["| "+" | ".join(map(md,row))+" |" for row in rows]+[""]
        html += ["<section><h2>"+escape(title)+"</h2><table><thead><tr>"+"".join("<th>"+escape(h)+"</th>" for h in headers)+"</tr></thead><tbody>"]
        html += ["<tr>"+"".join("<td>"+escape(display(v))+"</td>" for v in row)+"</tr>" for row in rows]
        html += ["</tbody></table></section>"]
    html.append("</body></html>")
    for path, content in [(ROOT/"MONITOR.md","\n".join(markdown)),(ROOT/"docs/monitor.html","\n".join(html))]:
        path.parent.mkdir(parents=True,exist_ok=True)
        tmp=path.with_suffix(path.suffix+".tmp")
        tmp.write_text(content+"\n",encoding="utf-8")
        tmp.replace(path)

if __name__=="__main__":
    main()
