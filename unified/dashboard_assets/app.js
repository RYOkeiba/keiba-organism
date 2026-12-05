(() => {
"use strict";
const $ = id => document.getElementById(id);
const tryLoad = () => {
const data = JSON.parse($("dashboard-data").textContent);
if (data.schema_version !== 1 || !Array.isArray(data.races) || !Array.isArray(data.strategies)) return;
const num = x => typeof x === "number" && Number.isFinite(x);
const fmt = new Intl.NumberFormat("ja-JP");
const yen = x => num(x) ? (x < 0 ? "−" : "") + "¥" + fmt.format(Math.abs(x)) : "未計測";
const pct = x => num(x) ? x.toFixed(1) + "%" : "未計測";
const dec = x => num(x) ? x.toFixed(4) : "未計測";
const clean = x => x == null || x === "" ? "未記録" : String(x);
const array = x => Array.isArray(x) ? x : [];
const vals = x => x && typeof x === "object" ? Object.entries(x) : [];
const money = (item, a, b) => num(item?.[a]) ? item[a] : item?.[b];
const jst = new Intl.DateTimeFormat("ja-JP", {timeZone:"Asia/Tokyo",dateStyle:"short",timeStyle:"short"});
const jstDate = new Intl.DateTimeFormat("en-CA", {timeZone:"Asia/Tokyo",year:"numeric",month:"2-digit",day:"2-digit"});
const when = x => Number.isFinite(Date.parse(x)) ? jst.format(new Date(x)) + " JST" : "未記録";
const day = x => {
  if (!Number.isFinite(Date.parse(x))) return "";
  const p=Object.fromEntries(jstDate.formatToParts(new Date(x)).map(e=>[e.type,e.value]));
  return [p.year,p.month,p.day].join("-");
};
const getStart = r => r.scheduled_start_utc || r.scheduled_start_jst;
const key = r => r.race_id + " " + getStart(r);
const ordered = (a,b) => Date.parse(getStart(a)) - Date.parse(getStart(b)) || key(a).localeCompare(key(b));
const roles = {baseline:"本番",shadow:"シャドー"};
const status = {result_only:"公式結果のみ",cancelled:"取消",settled:"精算済",locked:"発走前ロック",captured_with_tickets:"発走前ロック",captured_incomplete:"出馬表のみ",missed_window:"取得窓を逃した",unconfirmed:"未確定",pending:"未ロック"};
const names = {win:"単勝",place:"複勝",quinella:"馬連",wide:"ワイド",trio:"三連複",fixed100:"固定100円"};
const market = r => r.domain?.toUpperCase() || "不明";
const raceLabel = r => market(r) + " " + clean(r.venue || r.venue_code) + " " + clean(r.race_no ?? r.race_number) + "R";
const sid = p => p.strategy_id || "fixed100";
const short = x => x === "fixed100" ? names.fixed100 : x?.split("_")[0] || "未記録";
function node(tag, text, cls) {
  const n = document.createElement(tag);
  if (text != null) n.textContent = text;
  if (cls) n.className = cls;
  return n;
}
function div(parent, cls, text) { const n=node("div",text,cls); parent.append(n); return n; }
function desc(parent, text) { parent.append(node("p",text,"hint")); }
function group(parent,title) { const n=node("section",null,"section"); n.append(node("h3",title)); parent.append(n); return n; }
function table(parent, cols, rows) {
  if (!rows.length) return desc(parent,"該当データなし");
  const wrap=div(parent,"scroll"), t=node("table"), head=node("thead"), body=node("tbody");
  const tr=node("tr"); cols.forEach(x=>{const th=node("th",x);th.scope="col";tr.append(th);});head.append(tr);t.append(head,body);wrap.append(t);
  for (const row of rows) {
    const line=node("tr"); row.forEach(x=> line.append(x instanceof HTMLElement ? x : node("td",clean(x)))); body.append(line);
  }
}
function signed(x) { return node("td",yen(x),!num(x)?"missing":x<0?"neg":x>0?"pos":""); }
function choices(parent, title, values, changed, selected=null) {
  const label=node("label",title), el=node("select");
  for (const [value,text] of values) {const o=node("option",text);o.value=value;el.append(o);}
  if (selected != null) el.value=selected;
  label.append(el);parent.append(label);el.addEventListener("change",changed);return el;
}
const read = id => $("panel-"+id).querySelector(".body");
const races = data.races.slice().sort(ordered);
const mainStrategies = ["S1_equal_5types","S2_core_low_variance","S3_quinella_wide_focus",
  "S4_trio_leverage","S5_adaptive_allocator"];
const mainChoices = mainStrategies.map(x=>[x,short(x)]);
const comparisonChoices = [...mainChoices,["fixed100","固定100円（比較用）"]];
const defaultStrategy = "S5_adaptive_allocator";
function ticket(parent,p) {
  if (!p) return desc(parent,"この戦略の予想は未記録");
  const withheld=p.forecast_status==="withheld_uniform";
  const list=node("ul",null,"bets");
  for (const t of array(p.tickets)) list.append(node("li",clean(names[t.kind] || t.kind) + " " + array(t.numbers).join("–") + " · " + yen(t.stake_jpy)));
  if (list.childNodes.length) parent.append(list);
  else if (!withheld) desc(parent,"買い目の記録なし");
  if (p.allocation_reason) desc(parent,p.allocation_reason);
  const z=settlement(p);
  if (z) {
    const hits = array(p.settlement.outcomes).filter(s=>s.hits).map(s=>names[s.kind]||s.kind);
    const result=div(parent,"settlement");
    result.append(node("span",hits.length?"的中 "+hits.join("／"):z.stake===z.refund?"返還・投資なし":"不的中","badge"));
    desc(result,"投資 "+yen(z.stake)+" · 払戻 "+yen(z.payout)+" · 返還 "+yen(z.refund));
    result.append(node("strong","純損益 "+(z.net>0?"+":"")+yen(z.net),z.net>0?"pos":z.net<0?"neg":""));
  }
}
function horse(parent, item) {
  if (Number.isInteger(item.frame) && item.frame>=1 && item.frame<=8) {
    const badge=node("span",item.frame,"gate g"+item.frame);
    badge.setAttribute("aria-label",item.frame+"枠");parent.append(badge,document.createTextNode(" "));
  }
  parent.append(document.createTextNode([item.number == null ? null : item.number+"番",item.horse_name]
    .filter(x=>x!=null).join(" ")));
}
function marks(parent, m) {
  if (!array(m).length) return desc(parent,"印・勝率の記録なし");
  const list=node("ul",null,"marks");
  for (const item of m) {
    const li=node("li"), line=div(li,"mark-line"), name=div(line,"mark-name");
    name.append(node("strong",item.mark || "—"),document.createTextNode(" "));
    horse(name,item);
    line.append(node("strong",num(item.probability)?pct(item.probability*100):"勝率未記録"));
    if (num(item.probability) && item.probability>=0 && item.probability<=1) {
      const meter=node("progress");meter.max=1;meter.value=item.probability;
      meter.setAttribute("aria-label",item.number+"番の勝率");li.append(meter);
    }
    list.append(li);
  }
  parent.append(list);
}
function card(out,r, pick) {
  const article=node("article",null,"race"), row=div(article,"row");
  row.append(node("h3",raceLabel(r)),node("span",status[r.status]||clean(r.status),"badge"));
  desc(article,when(getStart(r))+" · "+[r.surface,num(r.distance)?r.distance+"m":null,r.grade].filter(Boolean).join(" · "));
  if (num(r.entropy)) row.append(node("span","荒れ度 "+pct(r.entropy*100)+" · "+
     ({dominant:"有力馬に集中",balanced:"拮抗",uniform_or_flat:"一様・平坦",high_entropy:"分散",no_bet:"旧版見送り"}[r.regime]||clean(r.regime)),"badge"));
  if (array(r.top_finish).length) {
    const finish=div(article,"settlement");
    finish.append(node("strong","公式確定｜上位着順"));
    const list=div(finish,"finish");
    for (const item of r.top_finish) {
      const line=div(list,"");
      line.append(node("strong",item.place+"着 "),document.createTextNode(" "));
      horse(line,item);
    }
  }
  const portfolios=array(r.portfolios);
  if (!portfolios.length) {
     if (array(r.marks).length) marks(article,r.marks);
     else desc(article,"公開対象の発走前予想はありません。");
  }
  const byRole=div(article,"grid");
  for (const role of [...new Set(portfolios.map(x=>x.model_role))]) {
    const ps=portfolios.filter(x=>x.model_role===role);
    const shown=ps.filter(x=>sid(x)!=="fixed100");
    const primary=shown.find(x=>sid(x)===pick);
    const base=primary || ps.find(x=>sid(x)==="fixed100") || ps[0], col=div(byRole,"");
    col.append(node("h4",(roles[role]||clean(role))+" · "+clean(base.model_id)));
    if(base.forecast_status==="withheld_uniform") col.append(node("p","予想保留：全頭同率","badge"));
    else marks(col,base.marks);
    if (base.captured_utc) desc(col,"ロック "+when(base.captured_utc));
    ticket(col,primary);
    const other=shown.filter(x=>x!==primary);
    if(other.length) {
      const d=node("details");d.append(node("summary","その他の戦略（"+other.length+"）"));
      for(const p of other){d.append(node("h4",short(sid(p))));ticket(d,p);} col.append(d);
    }
  }
  out.append(article);
}
function live() {
  const panel=read("live"), f=div(panel,"filters"), out=div(panel,""), today=day(data.generated_at || data.generated_utc);
  const dates=[...new Set(races.map(r=>day(getStart(r))).filter(Boolean))].reverse();
  const date=choices(f,"開催日（JST）",[["","全日"],...dates.map(d=>[d,d])],draw,dates.includes(today)?today:"");
  const domain=choices(f,"区分",[["","すべて"],["jra","JRA"],["nar","NAR"]],draw);
  const state=choices(f,"状態",[["","すべて"],...Object.entries(status)],draw);
  const strategy=choices(f,"表示戦略",mainChoices,draw,defaultStrategy);
  function draw() {
    out.replaceChildren();
    const shown=races.filter(r=>(!date.value||day(getStart(r))===date.value)&&
        (!domain.value||r.domain===domain.value)&&(!state.value||r.status===state.value));
    const now=Date.parse(data.generated_at||data.generated_utc);
    const groups=[["これから",shown.filter(r=>Date.parse(getStart(r))>now)],
                  ["直近・終了枠",shown.filter(r=>!(Date.parse(getStart(r))>now)).reverse()]];
    if(!shown.length) desc(out,"条件に一致するレースはありません。");
    for(const [title,rows] of groups) {
      if(!rows.length) continue;
      const g=group(out,title+" · "+rows.length+"R"), list=div(g,"races");
      const step=12; let shown=0;
      const more=node("button","さらに表示","more");
      function next(){
        for(const r of rows.slice(shown,shown+step)) card(list,r,strategy.value);
        shown+=step;
        if(shown>=rows.length) more.remove();
      }
      if(rows.length>step){g.append(more);more.addEventListener("click",next);}
      next();
    }
  }
  draw();
}
function settlement(p) {
  const z=p.settlement;
  if(!z) return null;
  const o=array(z.outcomes);
  const take=k=>num(z[k])?z[k]:o.length&&o.every(x=>num(x[k]))?o.reduce((s,x)=>s+x[k],0):null;
  const stake=take("stake_jpy"),payout=take("payout_jpy"),refund=take("refund_jpy");
  if(![stake,payout,refund].every(num)) return null;
  return {stake,payout,refund,net:payout+refund-stake,hits:o.some(x=>x.hits>0)||payout>0};
}
const sum = rows=>rows.reduce((s,x)=>({stake:s.stake+x.stake,payout:s.payout+x.payout,refund:s.refund+x.refund,net:s.net+x.net}),{stake:0,payout:0,refund:0,net:0});
const roi = tot=>tot.stake>tot.refund ? 100*tot.net/(tot.stake-tot.refund) : null;
function series(rows) {
  let net=0,peak=0;
  const equity=[0],dd=[0],rolling=[],rollingHit=[];
  const bets=[];
  for(const x of rows) {
    net+=x.net;peak=Math.max(peak,net);equity.push(net);dd.push(net-peak);
    if(x.stake>x.refund) bets.push(x);
    rolling.push(bets.length >= 20 ? roi(sum(bets.slice(-20))) : null);
    rollingHit.push(bets.length >= 20 ? 100*bets.slice(-20).filter(b=>b.hits).length/20 : null);
  }
  return {equity,dd,rolling,rollingHit};
}
function svgElement(tag, attrs, text=null) {
  const n=document.createElementNS("http://www.w3.org/2000/svg",tag);
  for(const [a,b] of Object.entries(attrs)) n.setAttribute(a,b);
  if (text!==null) n.textContent=text;
  return n;
}
function chart(parent,title,values,formatter,{guide=false,drawdown=false,zero="0",last="",xTitle=""}={}) {
  const f=node("figure");f.append(node("h4",title));parent.append(f);
  const yValues=values.filter(num);
  if(!yValues.length) return desc(f,"未計測（必要な標本がまだありません）");
  const svg=svgElement("svg",{viewBox:"0 0 560 158",role:"img","aria-label":title+"。最新 "+formatter(yValues.at(-1))});
  const lo=Math.min(0,...yValues),hi=Math.max(guide?1:0,...yValues),span=hi-lo||1,y=v=>12+110*(hi-v)/span,x=i=>85+450*(i/Math.max(values.length-1,1));
  svg.append(svgElement("line",{x1:79,y1:y(0),x2:538,y2:y(0),class:"axis"}),svgElement("text",{x:7,y:y(0)+4},zero));
  if (guide) svg.append(svgElement("line",{x1:x(0),y1:y(0),x2:x(values.length-1),y2:y(1),class:"axis"}));
  if(hi && !guide) svg.append(svgElement("text",{x:7,y:16},formatter(hi)));
  if(lo) svg.append(svgElement("text",{x:7,y:133},formatter(lo)));
  let started=false, path="";
  values.forEach((v,i)=>{if(!num(v)){started=false;return;}path+=(started?"L":"M")+x(i)+" "+y(v);started=true;});
  svg.append(svgElement("path",{d:path,class:drawdown?"line drawdown":"line"}));
  const end=values.findLastIndex(num);
  svg.append(svgElement("circle",{cx:x(end),cy:y(values[end]),r:3,fill:drawdown?"#dc2626":"#0f766e"}));
  if(xTitle) svg.append(svgElement("text",{x:85,y:151},xTitle));
  f.append(svg,node("figcaption","最新 "+formatter(values[end])+(last?" · "+last:""),"hint"));
}
function kpi(parent,label,value,sign=null) {
  const card=div(parent,"kpi");
  card.append(node("small",label),node("strong",value,sign==null?"":sign<0?"neg":sign>0?"pos":""));
}
function studyMetric(t, n) {
  const x=t?.[n];
  return num(x)?x:x?.mean;
}
function breakdown(parent, label, rows, by) {
  const grouped = new Map();
  for(const row of rows){const key=by(row.r);if(!grouped.has(key)) grouped.set(key,[]);grouped.get(key).push(row);}
  table(group(parent,label),["分類","精算","実質投資","払戻","純損益","ROI"],[...grouped.entries()].map(([key, rs])=>{
    const t=sum(rs);return [key,rs.length,yen(t.stake-t.refund),yen(t.payout),signed(t.net),pct(roi(t))];
  }));
}
function returns() {
 const panel=read("returns"),f=div(panel,"filters"),out=div(panel,"");
 const domain=choices(f,"区分",[["","TOTAL"],["jra","JRA"],["nar","NAR"]],draw);
 const role=choices(f,"モデル役割",[["shadow","シャドー"],["baseline","本番"]],draw);
 const modelIDs=[...new Set(races.flatMap(r=>array(r.portfolios).map(p=>p.model_id)).filter(Boolean))];
 const model=choices(f,"モデルID",[["","全モデル（参考）"],...modelIDs.map(i=>[i,i])],draw,modelIDs.includes("race_relative_calibrated_v4")?"race_relative_calibrated_v4":"");
 const versions=[...new Set(races.flatMap(r=>array(r.portfolios).map(p=>p.allocation_version||"legacy")))];
 const version=choices(f,"配分版",[["","全版（参考）"],...versions.map(i=>[i,i])],draw);
 const strategy=choices(f,"戦略",comparisonChoices,draw,defaultStrategy);
 function draw() {
   out.replaceChildren(); const rows=[];
   for(const r of races) {
      if(domain.value&&r.domain!==domain.value) continue;
      const ps=array(r.portfolios).filter(p=>sid(p)===strategy.value&&p.model_role===role.value&&
         (!model.value||p.model_id===model.value)&&(!version.value||(p.allocation_version||"legacy")===version.value));
      const found=ps.map(settlement).filter(Boolean);
      if(found.length===1) rows.push({...found[0],outcomes:array(ps.find(p=>settlement(p))?.settlement?.outcomes),r});
   }
   const gs=div(out,"kpis");
   if(rows.length) {
     const t=sum(rows), p=series(rows), span="累積 "+rows.length+"R";
     [["精算レース",rows.length+"R"],["実質投資",yen(t.stake-t.refund)],["払戻",yen(t.payout)],["返還",yen(t.refund)],["純損益",yen(t.net),t.net],["ROI",pct(roi(t)),roi(t)],["最大DD",yen(Math.min(...p.dd))]].forEach(x=>kpi(gs,...x));
     const plots=group(out,"レース順の損益推移");
     chart(plots,"累積損益",p.equity,yen,{zero:"¥0",last:span,xTitle:"発走順 →"});
     chart(plots,"ドローダウン",p.dd,yen,{zero:"¥0",drawdown:true,last:span,xTitle:"発走順 →"});
     chart(plots,"直近20投資レースのROI",p.rolling,pct,{zero:"0%",last:"見送り・全額返還を除外",xTitle:"発走順 →"});
     breakdown(out,"開催場別",rows,r=>market(r)+" "+clean(r.venue||r.venue_code));
     breakdown(out,"馬場別",rows,r=>clean(r.surface));
     chart(plots,"直近20投資レースの的中率",p.rollingHit,pct,{zero:"0%",last:"見送り・全額返還を除外",xTitle:"発走順 →"});
     breakdown(out,"距離別",rows,r=>num(r.distance)?r.distance+"m":"未記録");
     breakdown(out,"JRA / NAR別",rows,market);
     const coupons=rows.flatMap(row=>row.outcomes.map(o=>({r:{kind:o.kind},stake:o.stake_jpy,payout:o.payout_jpy,refund:o.refund_jpy,net:o.payout_jpy+o.refund_jpy-o.stake_jpy})));
     breakdown(out,"券種別",coupons,r=>names[r.kind]||clean(r.kind));
   } else desc(out,"選択条件に一致する精算済レースはありません。");
   const moves=data.strategies.filter(m=>clean(m.scope||m.domain).toLowerCase()===(domain.value||"total")&&
      (!m.regime||m.regime==="all")&&(!m.model_role||m.model_role===role.value)&&(!model.value||m.model_id===model.value)&&
      (!version.value||m.allocation_version===version.value));
   table(group(out,"戦略別の台帳集計"),["戦略","モデル","配分版","投資R","投資","払戻","純損益","ROI","95%区間"],moves.map(m=>{
     const ci=m.roi_ci95_pct;
     return [short(sid(m)),m.model_id,m.allocation_version,m.bet_races,yen(money(m,"stake_jpy","total_stake_jpy")),yen(money(m,"payout_jpy","total_payout_jpy")),signed(m.net_profit_jpy),pct(m.roi_pct),
       ci ? pct(ci.lower)+" 〜 "+pct(ci.upper) : (m.mixed_cohorts ? "版混在" : "標本不足（保留）")];
   }));
   const recs=array(data.recommendations).filter(m=>clean(m.scope).toLowerCase()===(domain.value||"total")&&
      (!m.model_role||m.model_role===role.value)&&(!model.value||m.model_id===model.value)&&(!version.value||m.allocation_version===version.value));
   table(group(out,"配分分析（参考・自動変更なし）"),["確信度","モデル","配分版","状態","次の検証"],recs.map(m=>[m.regime,m.model_id,m.allocation_version,m.status,m.next_hypothesis||m.next_rule_hypothesis||m.suggestion]));
   if(strategy.value==="fixed100") {
       desc(out,"同じ予想で配分の効果を比較する研究用の対照です。実購入ではありません。");
       const summary=array(data.fixed100).filter(m=>clean(m.scope).toLowerCase()===(domain.value||"total")&&m.model_role===role.value);
       table(group(out,"固定100円・券種別の台帳集計"),["分析対象","券種","件数","投資","返還","払戻","純損益","ROI"],summary.map(m=>[m.model_id,names[m.kind]||m.kind,m.eligible_races,yen(m.total_stake_jpy),yen(m.total_refund_jpy),yen(m.total_payout_jpy),signed(m.net_profit_jpy),pct(m.roi_pct)]));
   }
   if (data.race_history_complete===false || data.race_history_truncated===true) desc(out,"グラフ・カードは掲載範囲のレースのみ。累計は台帳集計を参照してください。");
 }
 draw();
}
function brain() {
 const panel=read("brain");
 for(const [d,m] of vals(data.models)) {
   const sec=group(panel,d.toUpperCase()), g=div(sec,"kpis"), e=m.evaluation||{};
   kpi(g,"公開中の本番モデル",m.active_model||"なし");kpi(g,"比較候補",clean(m.candidate_model));
   kpi(g,"対比較レース",num(e.paired_races)?e.paired_races+" / 300R":"未計測 / 300R");
   kpi(g,"JST開催日",num(e.jst_days)?e.jst_days+" / 10日":"未計測 / 10日");
   for (const [label,count,max] of [["対比較レース",e.paired_races,300],["JST開催日",e.jst_days,10]]) {
      if (num(count)) {
        const p=node("progress");p.max=max;p.value=Math.min(count,max);
        p.setAttribute("aria-label",label+"の昇格条件");sec.append(p);
      }
   }
   desc(sec,"判定："+clean(e.decision)+" · "+clean(e.reason)+"。内部の昇格条件は従来どおりです。");
   const comps=[];
   for(const k of ["active","logistic"].filter(key=>e.comparisons?.[key])){
    for(const met of ["log_loss","brier"]){const item=e.comparisons?.[k]?.[met]||{};comps.push([k,met,dec(item.reference),dec(item.candidate),dec(item.delta),dec(item.upper)]);}
   }
   table(sec,["基準","指標","基準値","候補値","差（候補−基準）","補正CI上限"],comps);
   const study=data.study?.domains?.[d]||data.study?.domains?.[d.toUpperCase()];
   const sealed=data.calibration_bins?.[d]||{};
   const reliability=sealed.bins||study?.scored?.calibration?.bins||[];
   if (array(reliability).length) {
     const svg=svgElement("svg",{viewBox:"0 0 280 185",role:"img","aria-label":"予測勝率と実測勝率の信頼度図"});
     const x=v=>36+v*190,y=v=>142-v*110;
     svg.append(svgElement("path",{d:"M36 32 V142 H226",class:"axis",fill:"none"}),
       svgElement("line",{x1:x(0),y1:y(0),x2:x(1),y2:y(1),class:"axis","stroke-dasharray":"4 3"}),
       svgElement("text",{x:80,y:173},"予測勝率 →"),svgElement("text",{x:38,y:22},"実測勝率 ↑"),
       svgElement("text",{x:22,y:155},"0%"),svgElement("text",{x:218,y:155},"100%"));
     for(const b of reliability) {
       const p=b.predicted??b.predicted_mean,o=b.observed??b.observed_rate;
       if(!num(p)||!num(o))continue;
       svg.append(svgElement("circle",{cx:x(p),cy:y(o),r:4,fill:"#0f766e"}));
     }
     const fig=node("figure");fig.append(svg);sec.append(fig);
     desc(sec,"封印した v4 の最高勝率と公式結果の比較（"+clean(sealed.races)+"R）。独立Studyの採点とは別です。");
     table(sec,["予測平均","実測率","件数"],reliability.map(b=>[pct(num(b.predicted??b.predicted_mean)?100*(b.predicted??b.predicted_mean):null),pct(num(b.observed??b.observed_rate)?100*(b.observed??b.observed_rate):null),b.count??b.n]));
   } else {
     desc(sec,"信頼度曲線：標本不足（"+clean(sealed.races)+" / 30R・参考表示のみ）");
     const cb=study?.scored?.calibration;
     if(cb) desc(sec,"独立研究 · ECE "+dec(cb.ece_top_label)+" · Brier信頼性 "+dec(cb.reliability)+" · 分解能 "+dec(cb.resolution)+" · 不確実性 "+dec(cb.uncertainty));
   }
   if(vals(study?.ablation).length){
      const features=group(sec,"特徴群の除外実験");
      const units=vals(study.ablation);
      const measured=units.map(([k,a])=>[k,studyMetric(a.metrics,"log_loss")]).filter(([,x])=>num(x));
      if(measured.length) {
        const graph=svgElement("svg",{viewBox:"0 0 560 "+(25*measured.length+12),role:"img","aria-label":"特徴群を除外した対数損失の差"});
        const max=Math.max(...measured.map(([,x])=>Math.abs(x)))||1;
        graph.append(svgElement("line",{x1:340,x2:340,y1:0,y2:25*measured.length,class:"axis"}));
        measured.forEach(([label,v],i)=>{
          const y=25*i+12,w=160*Math.abs(v)/max;
          graph.append(svgElement("text",{x:7,y:y+4},label),svgElement("rect",{x:v<0?340-w:340,y:y-6,width:w,height:12,fill:v<0?"#0f766e":"#dc2626"}),svgElement("text",{x:505,y:y+4},dec(v)));
        });
        const fig=node("figure");fig.append(graph);features.append(fig);
      }
      table(features,["特徴群","状態","対数損失差","Brier差"],vals(study.ablation).map(([k,a])=>[k,a.status,dec(studyMetric(a.metrics,"log_loss")),dec(studyMetric(a.metrics,"brier"))]));
   } else desc(sec,"特徴群の除外実験：未計測");
 }
 if(!vals(data.models).length) desc(panel,"モデルの測定結果はまだありません。");
}
function study(){
 const panel=read("study"), s=data.study||{};
 desc(panel,"発走前の封印に基づく昇格判定とは別の研究です。研究結果による自動昇格は行いません。");
 if(s.as_of_utc) desc(panel,"研究時点 "+when(s.as_of_utc)+" · "+clean(s.source_commit));
 for(const [d,report] of vals(s.domains)) {
   const sec=group(panel,d.toUpperCase()), k=div(sec,"kpis");
   kpi(k,"適格精算",num(report.eligible_settled_races)?report.eligible_settled_races+"R":"未計測");
   kpi(k,"採点レース",num(report.scored?.races)?report.scored.races+"R":"未計測");
   const h=array(report.hypotheses);
   table(sec,["仮説","区分","状態","評価期間","再現期間"],h.map(x=>[x.id,x.category,x.status,array(x.assessment_period).join(" ～ "),array(x.replication_period).join(" ～ ")]));
   for(const [category, slices] of vals(report.slices)) {
     table(group(sec,"切り口 · "+category),["区分","標本","状態","対数損失","Brier"],vals(slices).map(([label,q])=>[label,q.races??q.eligible,q.status,dec(studyMetric(q.metrics,"log_loss")),dec(studyMetric(q.metrics,"brier"))]));
   }
 }
 if(!vals(s.domains).length) desc(panel,"独立研究の診断結果はまだありません。");
 const queue=group(panel,"事前登録の仮説");
 table(queue,["仮説","区分","絞り込み","評価期間","再現期間","確認結果"],array(data.research_queue).map(x=>[
   x.id,x.category,vals(x.slice).map(([k,v])=>k+"="+v).join("／")||"全レース",array(x.assessment_period).join(" ～ "),array(x.replication_period).join(" ～ "),
   vals(x.verdicts).map(([k,v])=>k+" "+clean(v.status)).join("／")||"登録済・診断待ち"
 ]));
}
function ops(){
 const panel=read("ops"), o=data.operations||{}, sec=group(panel,"配信証跡");
 desc(sec,"元コミット "+clean(data.source_commit));desc(sec,"生成 "+when(data.generated_at||data.generated_utc));
 function link(out,label,value) {
   if(typeof value!=="string" || !/^https:\/\/github\.com\/RYOkeiba\/keiba-organism\/actions(?:\/workflows\/[a-z0-9_.-]+|\/runs\/[1-9][0-9]*)?$/i.test(value)) return;
   const a=node("a",label); a.href=value; out.append(a,document.createTextNode("　"));
 }
 const workflowNames={runner:"Runner 履歴",study:"Study 診断・成果物履歴",pages:"Pages 配信履歴",planner:"Planner 履歴"};
 for(const [k,v] of vals(o.workflow_links)) link(sec,workflowNames[k]||k,v);
 link(sec,"最新の Runner キャプチャ実行",o.latest_capture_run_url);
 if(!o.latest_capture_run_url) desc(sec,"最新の Runner キャプチャ実行：未計測");
 link(sec,"最新の Study 成果物",o.latest_study_run_url);
 if(!o.latest_study_run_url) desc(sec,"最新の Study 成果物URL：未計測（履歴で確認）");
 link(sec,"最新の Pages 配信実行",o.latest_pages_run_url);
 if(!o.latest_pages_run_url) desc(sec,"最新の Pages 配信実行：未計測（履歴で確認）");
 const c=o.capture_totals??o.capture_counts??o.capture_coverage??o.coverage;
 function info(out,x,depth=0){
   for(const [key,value] of vals(x)) {
      if(value && typeof value==="object" && depth<3){const child=div(out,"");child.append(node("h4",key));info(child,value,depth+1);}
      else if(typeof value!=="object"||value===null) desc(out,key+"："+clean(value));
   }
 }
 const coverage=group(panel,"取得・公開のカバレッジ");
 const r=div(coverage,"kpis");
 kpi(r,"取得済み",num(o.captured_races)?o.captured_races+"R":"未計測");
 kpi(r,"精算済み",num(o.settled_races)?o.settled_races+"R":"未計測");
 for(const market of ["jra","nar"]){
  const subset=races.filter(x=>x.domain===market);
  const captured=subset.filter(x=>x.pre_race_valid===true).length;
  kpi(r,market.toUpperCase()+" 掲載範囲の取得",captured+" / "+subset.length+"R");
 }
 info(coverage,c);
 const capture=array(o.capture_statuses).slice().sort((a,b)=>Date.parse(b.captured_utc)-Date.parse(a.captured_utc));
 table(group(panel,"最新のキャプチャ記録（20件）"),["時刻","区分","対象","状態","実行ID"],capture.slice(0,20).map(i=>[when(i.captured_utc),market(i),i.race_id,status[i.status]||i.status,i.run_id]));
 const health = o.scheduler_health || o.health || o.cron_health;
 if (vals(health).length) info(group(panel,"スケジューラ"),health);
 else desc(panel,"スケジューラの状態：未計測");
 const errs=group(panel,"最新の障害記録");
 if(!array(o.incidents).length) desc(errs,num(o.incident_count)&&o.incident_count===0?"記録なし":"未計測");
 else table(errs,["時刻","段階","内容","対象","実行ID"],array(o.incidents).slice(0,20).map(i=>[when(i.captured_utc||i.at),i.stage,i.code||i.type||i.reason||i.message,i.race_id,i.run_id]));
}
live();returns();brain();study();ops();
const aliases={predictions:"live",performance:"returns",analysis:"returns",settlements:"returns"};
const buttons=Array.from($("navigation").querySelectorAll("button"));
function activate(focus=false) {
 const hash=location.hash.slice(1);
 const archive=hash==="archive";
 const id=buttons.some(b=>b.id==="tab-"+hash)?hash:(aliases[hash]||"live");
 $("archive").hidden=!archive;
 $("dashboard").hidden=archive;
 for(const b of buttons) {
   const on=b.id==="tab-"+id; b.setAttribute("aria-selected",String(on)); b.tabIndex=on?0:-1;
   $(b.getAttribute("aria-controls")).hidden=!on;
   if(on&&focus) b.focus();
 }
}
buttons.forEach((b,i)=>{
 b.addEventListener("click",()=>{location.hash=b.id.slice(4);});
 b.addEventListener("keydown",event=>{
   const key=event.key;
   const next=key==="Home"?0:key==="End"?buttons.length-1:key==="ArrowRight"?(i+1)%buttons.length:key==="ArrowLeft"?(i+buttons.length-1)%buttons.length:null;
   if(next===null) return;
   event.preventDefault();location.hash=buttons[next].id.slice(4);activate(true);
 });
});
$("source").textContent="更新 "+when(data.generated_at||data.generated_utc)+" · "+clean(data.source_commit).slice(0,12);
window.addEventListener("hashchange",()=>{activate();window.scrollTo(0,0);});
activate();$("navigation").hidden=false;
};
try {tryLoad();} catch (err) {console.error("Dashboard display failed; fallback retained",err); }
})();
