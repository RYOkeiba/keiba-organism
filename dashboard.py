"""Render the public face from ledger records, never simulated figures."""
import json
from pathlib import Path
from html import escape

def render():
    events = sorted((json.loads(p.read_text()) for p in Path("ledger").glob("*.json")), key=lambda e:e["utc"])
    status = json.loads(Path("status.json").read_text())
    def table(title, fields, kind):
        rows = [e for e in events if e.get("kind")==kind]
        return "<section><h2>"+title+"</h2><div class='scroll'><table><thead><tr>"+ "".join("<th>"+escape(label)+"</th>" for key,label in fields)+"</tr></thead><tbody>"+ ("".join("<tr>"+"".join("<td>"+escape(str(e.get(key) if e.get(key) is not None else "未計測"))+"</td>" for key,label in fields)+"</tr>" for e in rows[-100:][::-1]) if rows else "<tr><td colspan='"+str(len(fields))+"'>記録なし</td></tr>")+"</tbody></table></div></section>"
    predictions=[e for e in events if e.get("kind")=="prediction"]
    results=[e for e in events if e.get("kind")=="evaluation"]
    generations=[e for e in events if e.get("kind")=="generation"]
    cards=[("稼働記録",status["recorded_runs"]),("予想記録",len(predictions)),("評価記録",len(results)),("現世代",status.get("generation") or "未確立"),("紙上収支","未計測"),("完成判定","未達成")]
    body="<header><p>KEIBA ORGANISM / RESEARCH</p><h1>生命活動モニター</h1><p>最終記録 UTC: "+escape(status["last_heartbeat"])+"</p></header><div class='cards'>"+"".join("<article><small>"+k+"</small><strong>"+str(v)+"</strong></article>" for k,v in cards)+"</div><section><h2>現在の障害</h2><p>"+escape(status["blocker"])+"</p></section>"
    body+=table("予想", [("utc","記録時刻"),("race_id","レース"),("prediction","予測"),("generation","世代")],"prediction")
    body+=table("結果・紙上収支",[("utc","記録時刻"),("race_id","レース"),("result","結果"),("paper_net","紙上収支"),("log_loss","対数損失")],"evaluation")
    body+=table("世代の改善推移",[("utc","記録時刻"),("generation","世代"),("baseline_loss","旧世代損失"),("candidate_loss","候補損失"),("decision","判定")],"generation")
    body+=table("代謝履歴",[("utc","UTC"),("run","実行ID"),("source_status","取得状態"),("blocker","障害")],"heartbeat")
    css="*{box-sizing:border-box}body{background:#101820;color:#e4edf3;font:16px system-ui;margin:0;padding:32px;max-width:1250px;margin:auto}header p,small{color:#9ab2c3}h1{font-size:clamp(28px,5vw,46px)}.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:14px}article,section{background:#192632;border:1px solid #344754;border-radius:12px;padding:20px;margin-bottom:18px}strong{display:block;font-size:28px;margin-top:10px}h2{font-size:19px}.scroll{overflow:auto}table{width:100%;border-collapse:collapse;text-align:left}td,th{padding:12px;border-bottom:1px solid #344754}th{color:#9ab2c3}a{color:#92d5ff}"
    Path("docs").mkdir(exist_ok=True)
    Path("docs/index.html").write_text("<!doctype html><html lang='ja'><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><meta http-equiv='refresh' content='300'><title>生命活動モニター</title><style>"+css+"</style><body>"+body+"<footer>研究専用・実購入なし。<a href='https://github.com/RYOkeiba/keiba-organism'>公開台帳</a></footer></body></html>",encoding="utf-8")
    Path("DASHBOARD.md").write_text("# 生命活動モニター\n\n最終記録 UTC: "+status["last_heartbeat"]+"\n\n| 指標 | 状態 |\n|---|---|\n"+"".join("| "+k+" | "+str(v)+" |\n" for k,v in cards)+"\n## 現在の障害\n\n"+status["blocker"]+"\n\n予想・結果・世代の実記録は未確立。詳細は [台帳](ledger/) と HTML ダッシュボードを参照。\n",encoding="utf-8")

if __name__=="__main__":
    render()
