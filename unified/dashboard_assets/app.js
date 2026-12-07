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
const roles = {baseline:"本番",shadow:"検証中の候補"};
const modelNames={race_relative_calibrated_v4:"レース内比較モデル v4",regularized_blend_challenger_v3:"統合モデル v3",
 uniform_no_training_v1:"学習前の比較基準",regularized_logistic_v1:"統計モデル"};
const modelText=id=>modelNames[id]||clean(id);
const scopeText=id=>({jra:"中央（JRA）",nar:"地方（NAR）",total:"中央＋地方"}[String(id).toLowerCase()]||clean(id));
const metricText=id=>({log_loss:"対数損失",brier:"確率の二乗誤差"}[id]||clean(id));
const status = {result_only:"公式結果のみ",cancelled:"取消",settled:"精算済",locked:"発走前ロック",captured_with_tickets:"発走前ロック",captured_incomplete:"出馬表のみ",missed_window:"取得窓を逃した",unconfirmed:"未確定",pending:"未ロック"};
const names = {win:"単勝",place:"複勝",quinella:"馬連",wide:"ワイド",trio:"三連複",fixed100:"固定100円"};
const market = r => r.domain?.toUpperCase() || "不明";
const raceLabel = r => market(r) + " " + clean(r.venue || r.venue_code) + " " + clean(r.race_no ?? r.race_number) + "R";
const sid = p => p.strategy_id || "fixed100";
const visibleStrategy = p => sid(p) !== "S6_equalized_win";
const displayedPortfolios = r => array(r.portfolios).filter(visibleStrategy);
const strategyTitles={
  S1_equal_5types:"バランス配分",S2_core_low_variance:"複勝",S3_quinella_wide_focus:"馬連・ワイド",
  S4_trifecta_box:"三連単ボックス",S4_trio_leverage:"旧配分（三連複など）",S5_adaptive_allocator:"確信度別の配分",
  S6_equalized_win:"単勝の払戻均等化",S7_place_equalized:"5頭複勝",
};
const short = x => x === "fixed100" ? names.fixed100 : strategyTitles[x]||x?.split("_")[0]||"未記録";
function node(tag, text, cls) {
  const n = document.createElement(tag);
  if (text != null) n.textContent = text;
  if (cls) n.className = cls;
  return n;
}
function div(parent, cls, text) { const n=node("div",text,cls); parent.append(n); return n; }
function desc(parent, text) { parent.append(node("p",text,"hint")); }
function group(parent,title) { const n=node("section",null,"section"); n.append(node("h3",title)); parent.append(n); return n; }
function table(parent, cols, rows, mobileCards=false) {
  if (!rows.length) return desc(parent,"該当データなし");
  const wrap=div(parent,mobileCards?"scroll mobile-metric-table":"scroll"), t=node("table"), head=node("thead"), body=node("tbody");
  if(mobileCards){t.setAttribute("role","table");head.setAttribute("role","rowgroup");body.setAttribute("role","rowgroup");}
  const tr=node("tr");if(mobileCards)tr.setAttribute("role","row"); cols.forEach(x=>{const th=node("th",x);th.scope="col";if(mobileCards)th.setAttribute("role","columnheader");tr.append(th);});head.append(tr);t.append(head,body);wrap.append(t);
  for (const row of rows) {
    const line=node("tr");
    if(mobileCards)line.setAttribute("role","row");
    row.forEach((x,i)=>{
      const td=x instanceof HTMLElement?x:node("td",clean(x));
      if (/^[+−-]?(?:¥\s*)?\d[\d,]*(?:\.\d+)?(?:%|円|R|m)?$/.test(td.textContent.trim())) {
        td.setAttribute("data-numeric","");
      }
      if(mobileCards){
        td.dataset.label=cols[i];td.setAttribute("role","cell");td.classList.toggle("metric-key",i===0);
        td.classList.toggle("metric-major",["純損益","純損益率"].includes(cols[i]));
      }
      line.append(td);
    });
    body.append(line);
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
const archivedChoices=mainStrategies.map(x=>[x,short(x)]);
const canonicalS4="S4_trifecta_box";
const mainChoices=[...archivedChoices.slice(0,3),[canonicalS4,short(canonicalS4)+"（共有画面では未集計）"],
                   ...archivedChoices.slice(4)];
const defaultStrategy = "S3_quinella_wide_focus";
const resultOnlyChoices=[
  ["S6_equalized_win",short("S6_equalized_win")+"（共有画面では未集計）"],
  ["S7_place_equalized",short("S7_place_equalized")+"（共有画面では未集計）"],
];
const resultOnly=id=>resultOnlyChoices.some(([value])=>value===id);
const researchStrategy=id=>["S1_equal_5types","S5_adaptive_allocator","S6_equalized_win"].includes(id);
const visibleChoices=()=>[...mainChoices,...resultOnlyChoices].filter(([id])=>!researchStrategy(id));
const ownerStudies=new Map(), ownerPaidTickets=new Map(), ownerLiveBoxes=new Map();
const studyKey=(id,start,k)=>id+"|"+Date.parse(start)+"|"+k;
const studyFor=(r,k)=>ownerStudies.get(studyKey(r.race_id,getStart(r),k));
const liveBoxFor=(r,k)=>k===canonicalS4?ownerLiveBoxes.get(studyKey(r.race_id,getStart(r),k)):null;
const sharedDefaultKey="keiba.dashboard.liveDefaultStrategy.v1";
function normalizeStrategyPreference(id){
  const candidate=id==="S4_trio_leverage"?canonicalS4:id;
  return visibleChoices().some(([value])=>value===candidate)?candidate:defaultStrategy;
}
function readDefaultStrategy(){
  try{return normalizeStrategyPreference(localStorage.getItem(sharedDefaultKey));}catch{}
  return defaultStrategy;
}
const policy = {
 S1_equal_5types:"新配分：単勝・複勝・馬連・ワイド。旧記録は5券種で別方式。",
 S2_core_low_variance:"◎複勝50%・◎単勝20%・ワイド30%",
 S3_quinella_wide_focus:"馬連40%・ワイド60%。確率が高い組を厚く",
 S4_trio_leverage:"新配分：本命の単勝・複勝とワイド。旧記録は三連複重視。",
 S5_adaptive_allocator:"レースに合わせる：本命が抜けていれば単勝など、拮抗なら馬連・ワイドを厚く"
};
function allocationPolicy(id, version) {
  if(id==="fixed100") return "同じ印の所定の買い目に各100円（比較用）";
  if(id==="S6_equalized_win") return "発走前単勝オッズの逆数で印の馬の単勝を配分";
  if(id==="S7_place_equalized") return "印の5頭に、推定払戻が近くなるよう複勝を配分";
  if(id===canonicalS4) return "印の5頭の1〜3着を全順序で組み合わせる";
  if(version==="full_budget_v3"){
    if(id===mainStrategies[0])return "単勝20%・複勝30%・馬連20%・ワイド30%";
    if(id===mainStrategies[3])return "◎単勝20%・複勝40%・ワイド◎○30%・◎▲10%";
    if(id===mainStrategies[4])return "確信度別：本命優勢は単勝・馬連・複勝／分散はワイド・馬連／横並びは複勝・ワイド・単勝";
  }
  if(version==="full_budget_v2"||version==="legacy"){
    if(id===mainStrategies[0])return "単勝・複勝・馬連・ワイド・三連複を各20%";
    if(id===mainStrategies[3])return "三連複80%・単勝20%";
  }
  return policy[id]||"買い方の記録なし";
}
function allocationLabel(id, version) {
  return short(id)+"｜"+allocationPolicy(id,version);
}
function modelAllocationLabel(id, strategy, version) {
  return modelText(id)+" · "+allocationLabel(strategy,version);
}
function modelResearchLabel(id) {
  return modelText(id)+"（予想・採点用。買い方は戦略ごとに別）";
}
function strategyPicker(parent,title,changed,selected){
  const select=choices(parent,title,visibleChoices(),changed,selected);
  select.setAttribute("aria-label",title);
  return select;
}
const publishedAt = Date.parse(data.generated_at||data.generated_utc);
const now = () => Math.max(Date.now(), Number.isFinite(publishedAt)?publishedAt:0);
const clockJst = new Intl.DateTimeFormat("ja-JP",{timeZone:"Asia/Tokyo",hour:"2-digit",minute:"2-digit",hourCycle:"h23"});
const hhmm = x=>clockJst.format(new Date(x));
const forecastRows = r=>array(r.portfolios).filter(x=>x.forecast_status!=="withheld_uniform"&&array(x.marks).length);
// The fixed100 forecast may be shown separately from a strategy's allocation.
// A signed matching forecast is not evidence of a trifecta/place stake or payout.
function verifiedStudyMarks_(r) {
 const sha=/^[a-f0-9]{64}$/, start=Date.parse(getStart(r)), snapshot=r.snapshot_sha256;
 const [lo,hi]=array(r.pre_race_snapshot_window).map(Date.parse);
 if(r.status==="cancelled"||r.pre_race_valid!==true||!sha.test(snapshot||"")||![start,lo,hi].every(Number.isFinite)||lo>hi)return null;
 const candidates=forecastRows(r).filter(p=>{
  const at=Date.parse(p.captured_utc), m=array(p.marks);
  return p.strategy_id==="fixed100"&&p.forecast_status==="published"&&typeof p.model_id==="string"&&
   !p.model_id.includes("uniform_no_training")&&sha.test(p.sha256||"")&&p.snapshot_sha256===snapshot&&
   at>=lo&&at<=hi&&at<start&&at<=now()&&m.length===5&&m.every((x,i)=>
    x.mark==="◎○▲△★"[i]&&Number.isSafeInteger(x.number)&&x.number>0&&x.number<=30&&
    typeof x.horse_name==="string"&&x.horse_name.trim()&&Number.isFinite(x.probability)&&x.probability>=0&&x.probability<=1)&&
   new Set(m.map(x=>x.number)).size===5&&Math.max(...m.map(x=>x.probability))-Math.min(...m.map(x=>x.probability))>1e-12;
 });
 const baseline=candidates.filter(p=>p.model_role==="baseline");
 const publishedV4=candidates.filter(p=>p.model_role==="shadow"&&p.model_id==="race_relative_calibrated_v4");
 return baseline.length?baseline.length===1?baseline[0]:null:publishedV4.length===1?publishedV4[0]:null;
}
const hasOfficialResult = r=>!!r.result_captured_utc||array(r.top_finish).length>0||["settled","result_only"].includes(r.status);
// Prefer when a final result reached us, not when that race was due to start.
const resultTime = r => {
  const received = Date.parse(r.result_captured_utc);
  const start = Date.parse(getStart(r));
  return Number.isFinite(received) ? received : Number.isFinite(start) ? start : -Infinity;
};
const newestResultFirst = (a,b) => resultTime(b)-resultTime(a) || ordered(b,a);
const isUpcoming = (r,at)=>Date.parse(getStart(r))>at&&r.status!=="cancelled"&&!hasOfficialResult(r);
// "判定待ち" describes result availability, not the virtual settlement state.
function liveMode(r,at){
 if(r.status==="cancelled"||r.status==="unconfirmed")return null;
 if(hasOfficialResult(r))return "results";
 const start=Date.parse(getStart(r));
 return Number.isFinite(start)?(start>at?"upcoming":"judging"):null;
}

function liveDaySummary(rows,ops,at) {
  const today=day(new Date(at));
  const todayRows=rows.filter(r=>day(getStart(r))===today);
  const cancelled=todayRows.filter(r=>r.status==="cancelled");
  const official=ops?.coverage, seal=official?.day_close;
  const counts=(ops?.schedule_day_counts??seal?.counts)?.[today];
  const check=domain=>{
    const coverage=official?.[domain]?.[today], n=counts?.[domain];
    return Number.isSafeInteger(n)&&n>=0&&n===todayRows.filter(r=>r.domain===domain).length&&
      (coverage==="published"&&n>0||coverage==="no_meeting"&&n===0);
  };
  const planAt=Date.parse(ops?.plan_generated_utc??seal?.plan_generated_utc);
  if(!today||!todayRows.length||!Number.isFinite(planAt)||planAt>at||
     day(new Date(planAt))!==today||!["jra","nar"].every(check)||
     todayRows.some(r=>!["jra","nar"].includes(r.domain))||
     new Set(todayRows.map(r=>r.domain+":"+r.race_id)).size!==todayRows.length) {
    return {state:"unknown",cancelled};
  }
  const runnable=todayRows.filter(r=>r.status!=="cancelled");
  if(runnable.some(r=>r.status==="unconfirmed"))return {state:"unknown",cancelled};
  if(!runnable.length)return {state:"ended",cancelled,allCancelled:true,pending:0};
  const last=Math.max(...runnable.map(r=>Date.parse(getStart(r))));
  const confirmed=r=>{
    const resultAt=Date.parse(r.result_captured_utc);
    if(r.official_finish_confirmed===true)
      return !r.result_captured_utc||resultAt>=Date.parse(getStart(r))&&resultAt<=at;
    return r.official_finish_confirmed!==false&&
      typeof r.result_sha256==="string"&&/^[a-f0-9]{64}$/.test(r.result_sha256)&&
      resultAt>=Date.parse(getStart(r))&&resultAt<=at&&array(r.top_finish).some(x=>x.place===1);
  };
  const pending=runnable.filter(r=>Date.parse(getStart(r))<=at&&!confirmed(r)).length;
  if(last>at)return {state:"open",cancelled,pending};
  // Delays are possible. A final result (not the clock alone) confirms
  // that the last scheduled race ran. Earlier result waits do not block close.
  const lastConfirmed=runnable.filter(r=>Date.parse(getStart(r))===last).every(confirmed);
  return {state:lastConfirmed?"ended":"finalPending",cancelled,pending};
}

function predictionTiming(r,at) {
  if(r.status==="cancelled") return {label:"開催取消",detail:""};
  const earliest=forecastRows(r).map(row=>Date.parse(row.captured_utc)).filter(Number.isFinite).sort((a,b)=>a-b)[0];
  if(earliest!==undefined) return {label:"予想掲載済み",detail:"発走前の記録 "+hhmm(earliest)+" JST"};
  if(forecastRows(r).length) return {label:"予想掲載済み",detail:""};
  if(r.status==="missed_window"||!isUpcoming(r,at)) return {label:"この画面に公開予想なし",detail:""};
  if(r.status==="unconfirmed") return {label:"公開時刻未定",detail:"発走時刻が未確定です"};
  const [open,close]=array(r.pre_race_snapshot_window).map(x=>Date.parse(x));
  if(!Number.isFinite(open)||!Number.isFinite(close)||open>=close)
    return {label:"公開時刻未定",detail:"受付時間が記録されていません"};
  const interval=hhmm(open)+"〜"+hhmm(close)+"ごろ JST";
  if(at>close) return {label:"目安を経過・掲載未確認",detail:interval+"（取得枠。掲載は配信後）"};
  return {label:"予想公開の目安",detail:interval+"（取得枠。掲載は配信後）"};
}
function strategyLine(parent,id,version) {
  if(id) parent.append(node("p",allocationLabel(id,version),"strategy-line"));
}
function ticketHits_(parent, proof, total) {
  if(!(total>0))return;
  const list=array(proof);
  if(!list.length||list.reduce((a,r)=>a+r.payout_jpy,0)!==total){
    desc(parent,"払戻の総額のみ確認。買い目別の内訳は未確認。");return;
  }
  const ul=node("ul",null,"ticket-wins");ul.setAttribute("aria-label","的中した買い目と払戻");
  for(const x of list){
    const ordered=["trifecta","exacta"].includes(x.kind), numbers=array(x.numbers).join(ordered?"→":"－");
    const li=node("li"),name=node("span",(x.kind==="trifecta"?"三連単":clean(names[x.kind]||x.kind))+" "+numbers);
    const figures=node("span");figures.append(node("small","投資 "+yen(x.stake_jpy)), node("strong","払戻 "+yen(x.payout_jpy)));
    li.append(name,figures);ul.append(li);
  }
  parent.append(ul);
}
function ticket(parent,p,strategy) {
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
    ticketHits_(result,p.settlement.winning_tickets,z.payout);
    result.append(node("strong","純損益 "+(z.net>0?"+":"")+yen(z.net),z.net>0?"pos":z.net<0?"neg":""));
  }
}
function horseNumber(item) {
  const framed=Number.isInteger(item.frame)&&item.frame>=1&&item.frame<=8;
  const badge=node("span",item.number==null?"—":item.number,framed?"gate horse-number g"+item.frame:"horse-number");
  if(item.number!=null)badge.setAttribute("aria-label",item.number+"番"+(framed?"、"+item.frame+"枠の色":""));
  return badge;
}
function horse(parent,item) {
  parent.append(horseNumber(item),document.createTextNode(" "+(item.horse_name||"")));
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
function marketRace(parent,r){
 const market=r.market_forecast;
 const candidates=forecastRows(r);
 const friday=candidates.find(x=>x.model_role==="baseline")||candidates.find(x=>x.model_role==="shadow");
 const pick=array(friday?.marks)[0];
 if(!market&&!pick)return;
 const ranks=array(market?.runners);
 const leaders=ranks.filter(x=>x.rank===1);
 const lead=leaders[0];
 const section=div(parent,"market-match");
 const heading=div(section,"market-match-head");
 heading.append(node("strong","F.R.I.D.A.Y. vs 市場"));
 if(pick&&lead){
   const label=leaders.length>1?"市場トップは同率":pick.number===lead.number?"同じ馬":"違う馬";
   heading.append(node("span",label,"badge"));
 }
 const two=div(section,"market-match-grid");
 const own=div(two,"market-pick"), rival=div(two,"market-pick");
 own.append(node("small",friday?.model_role==="shadow"?"F.R.I.D.A.Y.の本命（候補）":"F.R.I.D.A.Y.の本命"));
 rival.append(node("small","市場の1番人気"));
 if(pick){
   const line=node("strong");horse(line,pick);own.append(line);
   if(num(pick.probability))own.append(node("small","予測勝率 "+pct(100*pick.probability)));
 }else own.append(node("strong","発走前の予想なし"));
 if(!lead)rival.append(node("strong","オッズ未取得","missing"));
 else if(leaders.length===1){
   const line=node("strong");horse(line,lead);rival.append(line);
   rival.append(node("small","単勝 "+lead.win_odds+"倍 · 推定 "+pct(100*lead.probability)));
 }else rival.append(node("strong",leaders.length+"頭が同率1番人気"));
 if(!market)return;
 const panel=node("details",null,"race-detail market-details");
 panel.append(node("summary","人気順と単勝オッズを見る"));
 desc(panel,"発走前に取得した単勝オッズ。人気が同じ馬は同順位。取得 "+when(market.captured_utc));
 table(panel,["人気","馬","単勝","市場の推定勝率"],ranks.map(x=>
  [x.rank+"番人気",x.number+" "+(x.horse_name||""),x.win_odds+"倍",pct(x.probability*100)]));
 section.append(panel);
}
function studyResult(parent,r,pick) {
  strategyLine(parent,pick);
  const liveBox=liveBoxFor(r,pick);
  if(liveBox){
    const box=div(parent,"settlement"), [,start,locked,picks,paid,payout,refund,hits]=liveBox;
    box.append(node("strong",paid?(payout>0?"払戻あり":refund>0?"返還あり":"不的中"):hasOfficialResult(r)?"三連単の公式払戻を照合中":Date.parse(start)>now()?"発走前に固定済み":"三連単の判定待ち"));
    desc(box,"印の馬番 "+picks.join("・")+" · 60点 · 仮想10,000円");
    if(paid){
      desc(box,"投資 "+yen(10000)+" · 払戻 "+yen(payout)+" · 返還 "+yen(refund));
      ticketHits_(box,hits.map(([kind,numbers,stake_jpy,payout_jpy])=>({kind,numbers,stake_jpy,payout_jpy})),payout);
    }else desc(box,"ロック "+when(locked));
    return;
  }
  const source=verifiedStudyMarks_(r);
  if(source){
    desc(parent,source.model_role==="shadow"?"発走前の印（候補モデル）":"発走前の印");
    marks(parent,source.marks);
  }
  const t=hasOfficialResult(r)?studyFor(r,pick):null;
  if(!t) return desc(parent,source?"この戦略の発走前配分は未確認。":"発走前の印・配分は未確認。");
  const block=div(parent,"settlement");
  desc(block,"遡及試算（発走前の配分記録とは別）");
  block.append(node("strong",t[3]>0?"払戻あり":t[4]>0?"返還あり":"不的中"));
  desc(block,"投資 "+yen(t[2])+" · 払戻 "+yen(t[3])+" · 返還 "+yen(t[4]));
  ticketHits_(block,ownerPaidTickets.get(studyKey(r.race_id,getStart(r),pick)),t[3]);
  desc(block,"印の馬番 "+t.slice(7).join("・"));
  desc(block,"仮想遡及試算"+(t[5]?" · 発走後オッズ参考":" · 発走前オッズ"));
}
function studyStrategy(pick) {return pick===canonicalS4||resultOnly(pick);}
const resultCashChoices=[
  ["all","すべて","選んだ戦略のすべての結果。"],
  ["paid","払戻あり","選んだ戦略のいずれかに払戻があるレース。返還だけのレースは除外します。"],
  ["profit","プラス収支","選んだ戦略のいずれかで、払戻が投資額を上回ったレース。返還は含めません。"]
];
function resultHasPayout(r,picks,mode="paid") {
  const wanted=new Set(picks);
  const matches=(stake,payout)=>mode==="profit"
    ? Number.isSafeInteger(stake)&&stake>0&&Number.isSafeInteger(payout)&&payout>stake
    : Number.isSafeInteger(payout)&&payout>0;
  return picks.some(id=>{const b=liveBoxFor(r,id);if(b)return b[4]===1&&matches(10000,b[5]);const t=studyStrategy(id)&&studyFor(r,id);return t&&matches(t[2],t[3]);})||
    displayedPortfolios(r).some(p=>{const z=wanted.has(sid(p))&&settlement(p);return z&&matches(z.stake,z.payout);});
}
function filterResultRaces(rows,picks,cashMode,gMode="all",gSelected=null) {
  const seen=new Set();
  return rows.filter(r=>{
    if(cashMode!=="all"&&!resultHasPayout(r,picks,cashMode))return false;
    if(gMode!=="all"&&typeof gSelected==="function"&&Boolean(gSelected(r))!==(gMode==="selected"))return false;
    const identity=r.domain+"|"+r.race_id;
    if(seen.has(identity))return false;
    seen.add(identity);
    return true;
  });
}
function card(out,r,pick,{compact=false,at=now(),resultPicks=null}={}) {
  const article=node("article",null,"race"), row=div(article,"row");
  article.id="live-race-"+races.indexOf(r); article.tabIndex=-1;
  const pastLabel=compact&&!hasOfficialResult(r)&&r.status!=="cancelled"?"判定待ち":null;
  row.append(node("h3",raceLabel(r)),node("span",pastLabel||status[r.status]||clean(r.status),"badge"));
  const raceDetails=[{turf:"芝",dirt:"ダート"}[r.surface],num(r.distance)?r.distance+"m":null,
                      r.grade&&!["unclassified","ungraded"].includes(r.grade)?r.grade:null].filter(Boolean);
  desc(article,[when(getStart(r)),...raceDetails].join(" · "));
  if (!studyStrategy(pick)&&num(r.entropy)) row.append(node("span","荒れ度 "+pct(r.entropy*100)+" · "+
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
  if(!compact){
    const timing=predictionTiming(r,at), badge=div(article,"forecast-time");
    badge.append(node("strong",timing.label));
    if(timing.detail) badge.append(node("span",timing.detail));
  }
  const requested=resultPicks||[pick], ordinary=requested.filter(id=>!studyStrategy(id));
  for(const id of requested.filter(studyStrategy))studyResult(article,r,id);
  if(!ordinary.length){
    out.append(article);return;
  }
  pick=ordinary[0];
  marketRace(article,r);
  const portfolios=displayedPortfolios(r).filter(p=>!researchStrategy(sid(p)));
  const body=node("details");
  if(compact){
    for(const id of ordinary){
      const chosen=portfolios.filter(p=>sid(p)===id);
      if(!chosen.length){desc(article,short(id)+"：この戦略の仮想精算対象なし");continue;}
      for(const p of chosen){
        const z=settlement(p), line=div(article,"race-result-line");
        const label=(roles[p.model_role]||clean(p.model_role))+" · "+modelAllocationLabel(p.model_id,sid(p),p.allocation_version);
        if(!z){line.append(node("span",label+"：未精算"));continue;}
        const detail=z.payout>0?"払戻 "+yen(z.payout):z.refund>0?"返還 "+yen(z.refund):"不的中";
        line.append(node("span",label+"： "+detail+" · "),node("strong",(z.net>0?"+":"")+yen(z.net),z.net>0?"pos":z.net<0?"neg":""));
        ticketHits_(article,p.settlement?.winning_tickets,z.payout);
      }
    }
    if(!portfolios.length&&!array(r.marks).length){out.append(article);return;}
  }
  if(portfolios.length||array(r.marks).length){
    body.className="race-detail";body.append(node("summary",compact?"予想・買い目・払戻の内訳":"予想印・配分を見る"));article.append(body);
  }
  if (!portfolios.length) {
     if (array(r.marks).length) marks(body,r.marks);
     else if(compact) desc(body,"公開対象の発走前予想はありません。");
  }
  const byRole=div(body,"grid");
  for (const role of [...new Set(portfolios.map(x=>x.model_role))]) {
    const ps=portfolios.filter(x=>x.model_role===role);
    const shown=ps.filter(x=>sid(x)!=="fixed100");
    const primary=shown.find(x=>sid(x)===pick);
    const base=primary || ps.find(x=>sid(x)==="fixed100") || ps[0], col=div(byRole,"");
    col.append(node("h4",(roles[role]||clean(role))+" · "+modelText(base.model_id)));
    if(primary&&!resultPicks) strategyLine(col,sid(primary),primary.allocation_version);
    else if(!primary&&base&&!resultPicks) desc(col,sid(base)==="fixed100"?"買い方：固定100円（比較用）。選択中の戦略は未記録。":"選択中の戦略の買い方は未記録");
    if(base.forecast_status==="withheld_uniform") col.append(node("p","予想保留：全頭同率","badge"));
    else marks(col,base.marks);
    if (base.captured_utc) desc(col,"ロック "+when(base.captured_utc));
    if(resultPicks){
      for(const id of ordinary){
        const selected=shown.find(p=>sid(p)===id);
        strategyLine(col,id,selected?.allocation_version);
        if(selected)ticket(col,selected,id);else desc(col,"この戦略の発走前記録なし");
      }
    }else ticket(col,primary,pick);
    const other=resultPicks?[]:shown.filter(x=>x!==primary);
    if(other.length){
      const d=node("details");d.append(node("summary","その他の戦略（"+other.length+"）"));
      for(const p of other){strategyLine(d,sid(p),p.allocation_version);ticket(d,p);} col.append(d);
    }
  }
  out.append(article);
}
function live() {
  const panel=read("live"), layout=div(panel,"live-layout"), aside=div(layout,"live-sidebar"), quick=div(aside,"grid live-glance");
  const content=div(layout,"live-content"), notice=div(content,"live-day-summary"),
    controls=div(content,"live-switch sticky-switch");
  notice.setAttribute("aria-live","polite");
  const filterBox=node("details",null,"live-filter");filterBox.append(node("summary","日付・競馬場・戦略で絞る"));content.append(filterBox);
  const f=div(filterBox,"filters");
  const resultControls=node("fieldset",null,"result-filters");
  resultControls.append(node("legend","結果の表示"));
  const pickGroup=div(f,"live-strategy-choices");
  pickGroup.style.gridColumn="1 / -1";
  pickGroup.append(node("strong","表示戦略（複数選択可）"));
  const resultToggles=div(pickGroup,"result-strategy-toggles");
  resultToggles.setAttribute("role","group");
  resultToggles.setAttribute("aria-label","表示戦略（複数選択可）");
  const cashFilter=div(resultControls,"result-cash-filter");
  cashFilter.setAttribute("role","group");
  cashFilter.setAttribute("aria-label","収支で絞り込む");
  let cashMode="all";
  const cashButtons=resultCashChoices.map(([value,label])=>{
    const b=node("button",label);b.type="button";b.setAttribute("aria-describedby","result-cash-help");
    b.addEventListener("click",()=>{if(cashMode!==value){cashMode=value;reset();}});
    cashFilter.append(b);return [value,b];
  });
  const cashHelp=node("p",null,"hint");cashHelp.id="result-cash-help";cashHelp.setAttribute("aria-live","polite");
  resultControls.append(cashHelp);
  const gChoice=typeof window.gChoice_==="function" ? r=>window.gChoice_(r.race_id,Date.parse(getStart(r)),"results") : null;
  let gMode="all";
  const gButtons=[];
  if(gChoice){
    const area=div(resultControls,"result-g-filter");
    const title=node("strong","Gのレース選別");area.append(title);
    const group=div(area,"result-cash-filter");group.setAttribute("role","group");group.setAttribute("aria-label","Gのレース選別で絞る");
    for(const [value,label] of [["all","すべて"],["selected","G参加のみ"],["unmarked","G表示なし"]]){
      const b=node("button",label);b.type="button";b.addEventListener("click",()=>{if(gMode!==value){gMode=value;reset();}});
      gButtons.push([value,b]);group.append(b);
    }
  }
  const resultHint=node("p",null,"hint");resultHint.setAttribute("aria-live","polite");pickGroup.append(resultHint);
  content.append(resultControls);
  const out=div(content,""), dates=[...new Set(races.map(r=>day(getStart(r))).filter(Boolean))].reverse();
  const today=day(new Date(now())), nextDate=day(getStart(races.find(r=>isUpcoming(r,now()))||{}));
  const modes=[["upcoming","これから"],["judging","判定待ち"],["results","結果"]];
  let mode="upcoming",limit=12,activeVenue="",priorMode=null,resultSelection=null;
  const resultButtons=visibleChoices().map(([id])=>{
    const b=node("button",short(id));b.type="button";
    b.title=allocationLabel(id);
    b.setAttribute("aria-label",allocationLabel(id));
    b.addEventListener("click",()=>{
      const selected=new Set(resultSelection||[strategy.value]);
      if(selected.has(id)){
        if(selected.size>1)selected.delete(id);
      }else selected.add(id);
      resultSelection=selected;reset();
    });
    resultToggles.append(b);return [id,b];
  });
  try{priorMode=sessionStorage.getItem("keiba.dashboard.liveMode.v1");}catch{}
  if(modes.some(([id])=>id===priorMode))mode=priorMode;
  const segments=modes.map(([id,label])=>[node("button",label),id]);
  function changeMode(id){
    mode=id;
    try{sessionStorage.setItem("keiba.dashboard.liveMode.v1",id);}catch{}
  }
  controls.setAttribute("role","group");controls.setAttribute("aria-label","LIVEの表示");
  for(const [button,id] of segments){
    button.type="button";controls.append(button);
    button.addEventListener("click",()=>{
      changeMode(id);limit=12;
      if(id==="results"&&date.value===today&&!races.some(r=>day(getStart(r))===date.value&&liveMode(r,now())==="results")) {
        const last=races.filter(r=>liveMode(r,now())==="results").filter(r=>(!domain.value||r.domain===domain.value)&&(!activeVenue||r.domain+":"+r.venue_code===activeVenue)).at(-1);
        if(last)date.value=day(getStart(last));
      }
      draw();
    });
  }
  const date=choices(f,"開催日（JST）",[["","全日"],...dates.map(d=>[d,d])],reset,dates.includes(today)?today:nextDate||dates[0]||"");
  const domain=choices(f,"区分",[["","すべて"],["jra","JRA"],["nar","NAR"]],()=>{activeVenue="";reset();});
  const sites=[...new Map(races.map(r=>[r.domain+":"+r.venue_code,r])).values()];
  const venue=choices(f,"競馬場",[["","すべて"],...sites.map(r=>[r.domain+":"+r.venue_code,r.venue||r.venue_code])],()=>{activeVenue=venue.value;reset();});
  const strategy=strategyPicker(f,"表示戦略",draw,readDefaultStrategy());
  f.append(pickGroup);
  const preferred=strategyPicker(f,"既定の表示戦略（この端末）",()=>{
    try{
      localStorage.setItem(sharedDefaultKey,preferred.value);
      storageHint.textContent="既定の戦略を保存しました。";
    }catch{storageHint.textContent="このブラウザでは保存できないため、今回だけ反映します。";}
    if(window.parent!==window)window.parent.postMessage({ownerLivePreference:preferred.value},"*");
    strategy.value=preferred.value;
    resultSelection=null;
    draw();
  },readDefaultStrategy());
  const storageHint=div(f,"hint");storageHint.setAttribute("role","status");
  window.addEventListener("message",e=>{
    if(e.source!==window.parent||window.parent===window||!e.data?.ownerModelView)return;
    const v=e.data.ownerModelView;
    if(!Array.isArray(v.rows)||v.rows.length>260)return;
    ownerStudies.clear();ownerPaidTickets.clear();ownerLiveBoxes.clear();
    if(Array.isArray(v.liveBoxRows)&&v.liveBoxRows.length<=160)for(const z of v.liveBoxRows){
      if(!Array.isArray(z)||z.length!==8)continue;
      const [id,start,locked,nums,state,payout,refund,hits]=z, a=Date.parse(start), b=Date.parse(locked);
      const money=n=>Number.isSafeInteger(n)&&n>=0;
      if(typeof id!=="string"||!/^([0-9]{12}|nar-[0-9]{8}-[0-9]{2}-[0-9]{1,2})$/.test(id)||
         !Number.isFinite(a)||!Number.isFinite(b)||b>=a||!Array.isArray(nums)||nums.length!==5||new Set(nums).size!==5||
         !nums.every(n=>Number.isSafeInteger(n)&&n>0&&n<=30)||![0,1].includes(state)||!money(payout)||!money(refund)||refund>10000||
         !Array.isArray(hits)||hits.length>60||(!state&&(payout||refund||hits.length)))continue;
      if(!hits.every(x=>Array.isArray(x)&&x.length===4&&x[0]==="trifecta"&&Array.isArray(x[1])&&x[1].length===3&&
         new Set(x[1]).size===3&&x[1].every(n=>nums.includes(n))&&money(x[2])&&x[2]>0&&money(x[3])&&x[3]>0)||
         hits.reduce((t,x)=>t+x[3],0)!==payout)continue;
      ownerLiveBoxes.set(studyKey(id,start,canonicalS4),z);
    }
    for(const pair of v.rows){
      if(!Array.isArray(pair)||pair.length<2||pair.length>3)continue;
      const [k,a,w]=pair;
      if(![canonicalS4,"S7_place_equalized"].includes(k)||!Array.isArray(a)||a.length!==12||
         typeof a[0]!=="string"||!Number.isFinite(Date.parse(a[1]))||!a.slice(2).every(n=>Number.isSafeInteger(n)&&n>=0))continue;
      ownerStudies.set(studyKey(a[0],a[1],k),a);
      const kind=k===canonicalS4?"trifecta":"place", width=kind==="trifecta"?3:1, marks=new Set(a.slice(7));
      if(Array.isArray(w)&&w.length<=60&&w.every(x=>Array.isArray(x)&&x.length===4&&x[0]===kind&&
         Array.isArray(x[1])&&x[1].length===width&&new Set(x[1]).size===width&&x[1].every(n=>marks.has(n))&&
         Number.isSafeInteger(x[2])&&x[2]>0&&Number.isSafeInteger(x[3])&&x[3]>0)&&w.reduce((sum,x)=>sum+x[3],0)===a[3]){
        ownerPaidTickets.set(studyKey(a[0],a[1],k),w.map(([kind,numbers,stake_jpy,payout_jpy])=>({kind,numbers,stake_jpy,payout_jpy})));
      }
    }
    const preferredId=normalizeStrategyPreference(v.preferred);
    if(typeof v.preferred==="string"&&preferred.value!==preferredId){
      preferred.value=preferredId;strategy.value=preferredId;
    }
    if(ownerStudies.size)for(const select of [preferred,strategy])for(const option of select.options)
      if([canonicalS4,"S7_place_equalized"].includes(option.value))option.textContent=option.textContent.replace("（共有画面では未集計）","");
    if(v.saved)storageHint.textContent="既定の戦略をこの端末に保存しました。";
    draw();
  });
  const policyHint=div(f,"filter-policy hint");
  policyHint.id="live-strategy-policy";policyHint.setAttribute("aria-live","polite");
  strategy.setAttribute("aria-describedby",policyHint.id);
  function reset(){limit=12;draw();}
  function glance(r,label,modeToShow){
    const box=div(quick,"kpi");
    box.append(node("small",label));
    if(!r){box.append(node("strong","該当レースなし"));return;}
    const button=node("button",raceLabel(r),"glance-link");button.type="button";
    button.addEventListener("click",()=>{
      changeMode(modeToShow);date.value=day(getStart(r));domain.value=r.domain;activeVenue=r.domain+":"+r.venue_code;
      limit=12;draw();jumpTo(r);
    });
    box.append(button);
    const forecast=predictionTiming(r,now());
    desc(box,modeToShow==="upcoming"?hhmm(Date.parse(getStart(r)))+"発走 · "+forecast.label+" "+forecast.detail:
      (array(r.top_finish).map(x=>x.place+"着 "+x.number).join(" ／ ")||"公式結果あり")+" · "+(Number.isFinite(Date.parse(r.result_captured_utc))?"結果取得 "+when(r.result_captured_utc):"発走 "+when(getStart(r))));
  }
  function jumpTo(r) {
    const target=$("live-race-"+races.indexOf(r));
    if(target){const detail=target.querySelector(".race-detail");if(detail)detail.open=true;target.focus({preventScroll:true});target.scrollIntoView({block:"start"});}
  }
  function draw() {
    const at=now();
    quick.replaceChildren();out.replaceChildren();notice.replaceChildren();
    if(!date.value||date.value===day(new Date(at))){
      const end=liveDaySummary(races,data.operations,at);
      if(end.state==="ended"){
        const box=div(notice,"kpi");
        box.append(node("strong","本日のレースは終了しました"));
        if(end.allCancelled)desc(box,"予定されていたレースはすべて中止・取消です。");
        if(end.pending)desc(box,"公式結果待ち："+end.pending+"R");
      }else if(end.state==="finalPending"){
        desc(notice,"本日の最後の発走予定時刻を過ぎました。最終レースの公式結果を確認中です。");
      }
      if(end.cancelled.length){
        const info=node("details",null,"race-detail");
        info.append(node("summary","本日の中止・取消（"+end.cancelled.length+"R）"));
        const byVenue=new Map();
        for(const r of end.cancelled){
          const name=market(r)+" "+clean(r.venue||r.venue_code);
          if(!byVenue.has(name))byVenue.set(name,[]);
          byVenue.get(name).push(clean(r.race_no??r.race_number)+"R");
        }
        for(const [name,indices] of byVenue)desc(info,name+"："+indices.join("、"));
        notice.append(info);
      }
    }
    const displayed=strategy.value;
    const resultPicks=resultButtons.map(([id])=>id).filter(id=>(resultSelection||new Set([displayed])).has(id));
    resultControls.hidden=mode!=="results";
    strategy.closest("label").hidden=true;
    for(const [id,b] of resultButtons)b.setAttribute("aria-pressed",String(resultPicks.includes(id)));
    resultHint.textContent="表示中："+resultPicks.map(short).join("・");
    if(mode==="results"){
      for(const [value,b] of cashButtons)b.setAttribute("aria-pressed",String(cashMode===value));
      for(const [value,b] of gButtons)b.setAttribute("aria-pressed",String(gMode===value));
      cashHelp.textContent=resultCashChoices.find(([value])=>value===cashMode)[2];
    }
    policyHint.hidden=true;
    const publicResults=races.filter(r=>liveMode(r,at)==="results").sort(newestResultFirst);
    glance(races.find(r=>isUpcoming(r,at)&&r.status!=="unconfirmed"),"次の発走","upcoming");
    glance(publicResults[0],"直近の確定結果","results");
    for(const [button,id] of segments)button.setAttribute("aria-pressed",String(mode===id));
    for(const o of venue.options) o.hidden=!!o.value&&!!domain.value&&!o.value.startsWith(domain.value+":");
    venue.value=activeVenue;
    let shown=races.filter(r=>(!date.value||day(getStart(r))===date.value)&&
      (!domain.value||r.domain===domain.value)&&(!venue.value||r.domain+":"+r.venue_code===venue.value)&&
      liveMode(r,at)===mode);
    if(mode==="results")shown=filterResultRaces(shown.sort(newestResultFirst),resultPicks,cashMode,gMode,gChoice);
    const count=div(out,"hint");count.setAttribute("aria-live","polite");
    count.textContent=({upcoming:"発走が近い順",judging:"発走予定順 · 公式結果待ち",results:"結果が届いた順（新しい順）"}[mode])+" · "+shown.length+"レース";
    if(!shown.length){desc(out,({upcoming:"この条件で、これからのレースはありません。",
        judging:"この条件で、判定待ちのレースはありません。",
        results:gMode!=="all"?"選んだG参加・収支条件に合うレースはありません。":cashMode==="profit"?"選んだ戦略で払戻が投資額を上回ったレースはありません。":cashMode==="paid"?"選んだ戦略で払戻があるレースはありません。":"この条件で、公式結果が届いたレースはありません。"}[mode]));return;}
    if(mode==="results"&&venue.value&&date.value){
      const shortcuts=div(out,"race-jumps");
      shortcuts.setAttribute("role","group");shortcuts.setAttribute("aria-label","レース番号へ移動");
      for(const r of [...shown].sort((a,b)=>(a.race_no??a.race_number)-(b.race_no??b.race_number))){
        const b=node("button",(r.race_no??r.race_number)+"R","more");b.type="button";
        b.addEventListener("click",()=>{if(shown.indexOf(r)>=limit){limit=shown.indexOf(r)+1;draw();}jumpTo(r);});shortcuts.append(b);
      }
    } else if(mode==="results") desc(out,"開催日と競馬場を選ぶと、レース番号から直接飛べます。");
    const list=div(out,"races");
    for(const r of shown.slice(0,limit))card(list,r,resultPicks[0],
      {compact:mode!=="upcoming",at,resultPicks});
    if(shown.length>limit){
      const more=node("button","さらに12件表示","more");more.type="button";
      more.addEventListener("click",()=>{const first=shown[limit];limit+=12;draw();jumpTo(first);});out.append(more);
    }
  }
  if(!priorMode&&date.value&&!races.some(r=>day(getStart(r))===date.value&&liveMode(r,now())==="upcoming")){
    mode=races.some(r=>day(getStart(r))===date.value&&liveMode(r,now())==="judging")?"judging":"results";
  }
  function currentStatuses(){return races.map(r=>liveMode(r,now())||"").join(",");}
  let recentStatuses=currentStatuses();
  draw();
  setInterval(()=>{
    if($("panel-live").hidden)return;
    const latest=currentStatuses();
    if(latest!==recentStatuses){recentStatuses=latest;draw();}
  },30000);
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
  svg.append(svgElement("circle",{cx:x(end),cy:y(values[end]),r:3,fill:drawdown?"var(--minus)":"var(--plus)"}));
  if(xTitle) svg.append(svgElement("text",{x:85,y:151},xTitle));
  f.append(svg,node("figcaption","最新 "+formatter(values[end])+(last?" · "+last:""),"hint"));
}
const netKpiText = x => (num(x)&&x>0?"+":"")+yen(x);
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
  table(group(parent,label),["分類","精算","実質投資","払戻","純損益","純損益率"],[...grouped.entries()].map(([key, rs])=>{
    const t=sum(rs);return [key,rs.length,yen(t.stake-t.refund),yen(t.payout),signed(t.net),pct(roi(t))];
  }),true);
}
const returnsPeriods = [["1","今日"],["7","直近7日"],["30","直近30日"],["90","直近90日"],["all","全期間"]];
function returnsRange(period,today,availableDays) {
  if(period==="all") {
    const covered=availableDays.filter(d=>d&&d<=today).sort();
    return [covered[0]||null,covered.at(-1)||null];
  }
  const start=new Date(today+"T00:00:00Z");
  start.setUTCDate(start.getUTCDate()-Number(period)+1);
  return [start.toISOString().slice(0,10),today];
}
function returnsSelection(races,from,through,domain,role,model,version,strategy,at=Infinity) {
  const rows=[];let pending=0,ambiguous=0;
  if(!from||!through) return {rows,pending,ambiguous};
  for(const r of races) {
    const date=day(getStart(r));
    if(!date||date<from||date>through||(domain&&r.domain!==domain)||r.status==="missed_window") continue;
    const candidates=displayedPortfolios(r).filter(p=>p.forecast_status!=="withheld_uniform"&&
      sid(p)===strategy&&p.model_role===role&&(!model||p.model_id===model)&&
      (!version||(p.allocation_version||"legacy")===version));
    const found=candidates.map(p=>({p,z:settlement(p)})).filter(x=>x.z);
    if(found.length===1) {
      const {p,z}=found[0];
      rows.push({...z,outcomes:array(p.settlement.outcomes),r});
    } else if(found.length>1) ambiguous++;
    else if(candidates.length&&r.status!=="cancelled"&&Date.parse(getStart(r))<=at) pending++;
  }
  return {rows,pending,ambiguous};
}
function gateReturns(panel) {
  desc(panel,"買い目も金額もSと同じ。参加するレースだけを選ぶ、別の仮想帳簿です。");
  if(data.g_entries_available===false) {
    desc(panel,"G帳簿は、本人だけがアクセスできる保存先に切り替えるまで表示を停止しています。S帳簿は引き続き使えます。");
    return;
  }
  const filters=div(panel,"filters"), out=div(panel,"");
  const mode=choices(filters,"記録", [["replay","過去検証（Sと同じ開始日）"],["live","自動運用（発走前に記録）"]], draw,
    array(data.g_entries).some(x=>x.mode==="live")?"live":"replay");
  const strategy=choices(filters,"戦略",Array.from({length:6},(_,i)=>["G"+(i+1),"G"+(i+1)+" · S"+(i+1)+"の買い目"]),draw,"G3");
  const role=choices(filters,"予想モデル",[["shadow","検証中の候補"],["baseline","本番"]],draw);
  const scope=choices(filters,"区分",[["","中央＋地方"],["jra","中央"],["nar","地方"]],draw);
  const period=choices(filters,"期間",returnsPeriods,draw,"1");
  const rule=group(panel,"現在の参加基準");
  desc(rule,"参加：◎の予測勝率が30%以上、かつ○との差が10ポイント以上。条件未達でも、各開催場・開催日でまだ参加がなければ、最初の有効な予想を「比較枠」として1回だけ記録。条件未達で比較済みなら見送りです。");
  desc(rule,"勝率はモデルの推定です。オッズから利益を保証する基準ではありません。G6は実際に記録されたS6単勝配分があるレースだけ。");
  const raceLookup=new Map(races.map(r=>[r.domain+":"+r.race_id+":"+getStart(r),r]));
  const reasons={qualified:"基準通過",comparison:"比較枠：その開催場でまだ参加がなかった",pass:"見送り：基準に届かず、比較枠も使用済み"};
  function draw(){
    out.replaceChildren();
    const today=day(new Date(now()));
    const entries=array(data.g_entries).filter(x=>x.mode===mode.value&&x.g_id===strategy.value&&x.model_role===role.value&&(!scope.value||x.domain===scope.value));
    const [from,to]=returnsRange(period.value,today,entries.map(x=>day(x.scheduled_start_utc)));
    const rows=entries.filter(x=>from&&day(x.scheduled_start_utc)>=from&&day(x.scheduled_start_utc)<=to);
    const selected=rows.filter(x=>x.status!=="pass"), scored=selected.filter(x=>x.settlement);
    const total=k=>scored.reduce((a,x)=>a+x.settlement[k],0);
    const stake=total("stake_jpy"), paid=total("payout_jpy"), refund=total("refund_jpy"), net=paid+refund-stake;
    const top=div(out,"kpis returns-top");
    kpi(top,"純損益",netKpiText(scored.length?net:null),scored.length?net:null);
    kpi(top,"回収率",pct(stake?100*(paid+refund)/stake:null));
    kpi(top,"参加／見送り",selected.length+" / "+(rows.length-selected.length)+"R");
    const split=div(out,"hint","通常 "+selected.filter(x=>x.status==="qualified").length+"R ／ 比較枠 "+selected.filter(x=>x.status==="comparison").length+"R ／ 精算済 "+scored.length+"R");
    if (!rows.length) desc(out,"この条件で記録された対象レースはありません。");
    else {
      const details=node("details",null,"section");
      details.append(node("summary","投資・払戻とレース別の判断理由"));out.append(details);
      desc(details,"仮想投資 "+yen(stake)+" ／ 払戻 "+yen(paid)+" ／ 返還 "+yen(refund));
      const list=node("ul",null,"g-entry-reasons");details.append(list);
      for (const x of rows.slice().sort((a,b)=>Date.parse(b.scheduled_start_utc)-Date.parse(a.scheduled_start_utc))){
        const r=raceLookup.get(x.domain+":"+x.race_id+":"+x.scheduled_start_utc), li=node("li");
        const s=x.settlement;
        li.append(node("strong",day(x.scheduled_start_utc)+" · "+(r?clean(r.venue||r.venue_code)+" "+(r.race_number||r.race_no)+"R":x.race_id)));
        li.append(node("span",reasons[x.status]+" · ◎ "+x.top_win_pct+"%／差 "+x.lead_pct+"ポイント"));
        if(x.status!=="pass") li.append(node("span",s?"純損益 "+yen(s.payout_jpy+s.refund_jpy-s.stake_jpy):"未精算","hint"));
        list.append(li);
      }
    }
  }
  draw();
}
function returns() {
 const outer=read("returns"), switcher=div(outer,"filters");
 const panel=div(outer,""), gPanel=div(outer,"");
 const book=choices(switcher,"帳簿",[["s","S：通常"],["g","G：レースを選ぶ"]],()=>{
   panel.hidden=book.value==="g";gPanel.hidden=book.value!=="g";
   if(!gPanel.hidden&&!gPanel.hasChildNodes()) gateReturns(gPanel);
 });
 gPanel.hidden=true;
 const overview=div(panel,"returns-overview"),f=div(panel,"filters"),out=div(panel,"");
 const moreFilters=node("details",null,"return-filters section");
 moreFilters.append(node("summary","詳細フィルター"));
 panel.append(moreFilters);
 const advanced=div(moreFilters,"filters"), researchOutput=div(moreFilters,"");
 const period=choices(f,"期間（JST）",[...returnsPeriods,["date","日付指定"]],draw,"1");
 const dayLabel=node("label","指定する開催日（JST）"), selectedDay=node("input");
 selectedDay.type="date";selectedDay.value=day(new Date(now()));selectedDay.max=selectedDay.value;
 dayLabel.append(selectedDay);f.append(dayLabel);selectedDay.addEventListener("change",draw);
 const domain=choices(f,"区分",[["","中央＋地方"],["jra","中央（JRA）"],["nar","地方（NAR）"]],draw);
 const role=choices(advanced,"モデルの種類",[["shadow","検証中の候補"],["baseline","本番"]],draw);
 const modelIDs=[...new Set(races.flatMap(r=>displayedPortfolios(r).map(p=>p.model_id)).filter(Boolean))];
 const model=choices(advanced,"予想モデル",[["","全モデル（参考）"],...modelIDs.map(i=>[i,modelText(i)])],draw,modelIDs.includes("race_relative_calibrated_v4")?"race_relative_calibrated_v4":"");
 const versions=[...new Set(races.flatMap(r=>displayedPortfolios(r).map(p=>p.allocation_version||"legacy")))];
 const version=choices(advanced,"配分版",[["","全版（参考）"],...versions.map(i=>[i,i])],draw);
 const strategy=strategyPicker(f,"戦略",draw,readDefaultStrategy());
 const compareLabel=node("label",null,"returns-compare");
 const compareFixed=node("input");compareFixed.type="checkbox";
 compareLabel.append(compareFixed,document.createTextNode(" 固定100円（比較用）を表示"));
 advanced.append(compareLabel);compareFixed.addEventListener("change",draw);
 const policyHint=div(f,"filter-policy hint");
 policyHint.id="returns-strategy-policy";policyHint.setAttribute("aria-live","polite");
 strategy.setAttribute("aria-describedby",policyHint.id);
 function draw() {
   overview.replaceChildren();out.replaceChildren();researchOutput.replaceChildren();
   const at=now(), today=day(new Date(at));
   const selected=compareFixed.checked?"fixed100":strategy.value;
   strategy.disabled=compareFixed.checked;
   for(const option of model.options) if(option.value)
     option.textContent=modelAllocationLabel(option.value,selected,version.value);
   dayLabel.hidden=period.value!=="date";
   const [from,through]=period.value==="date"?
     (selectedDay.value&&selectedDay.value<=today?[selectedDay.value,selectedDay.value]:[null,null]):
     returnsRange(period.value,today,races.map(r=>day(getStart(r))));
   const range=node("p",from===null?"集計可能な掲載期間なし（JST）":
      "集計期間（JST）："+(from===through?from:from+" ～ "+through),"hint");
   range.setAttribute("role","status");
   const selectPeriod=id=>returnsSelection(races,from,through,domain.value,role.value,model.value,version.value,id,at);
   const {rows,pending,ambiguous}=selectPeriod(selected);
   policyHint.textContent=allocationLabel(selected,version.value)+(studyStrategy(selected)?"｜共有画面では未集計":"");
   overview.append(node("h3",period.value==="1"?"今日の収支":"選択期間の収支"),
                   node("p",([...mainChoices,...resultOnlyChoices].find(([id])=>id===selected)?.[1]||"固定100円（比較用）")+" · "+scopeText(domain.value||"total"),"hint"),range);
   const gs=div(overview,"kpis returns-top");
   const t0=rows.length?sum(rows):null, rate=t0?roi(t0):null;
   kpi(gs,"純損益",netKpiText(t0?.net),t0?.net);
   kpi(gs,"回収率",pct(num(rate)?100+rate:null),rate);
   kpi(gs,"的中／精算",studyStrategy(selected)?"未集計":rows.filter(row=>row.hits).length+" / "+rows.length+"R");
   kpi(gs,"判定待ち",studyStrategy(selected)?"未集計":pending+"R");
   if(ambiguous)desc(overview,"同じレースに比較対象が複数あるため "+ambiguous+"R を除外。");
   const analysis=node("details",null,"section");
   analysis.append(node("summary","内訳・推移を見る"));out.append(analysis);
   desc(analysis,"回収率は元の金額を100%とした割合。純損益率はそこからの増減で、100%回収なら0%です。");
   const d=div(analysis,"kpis");
   kpi(d,"投資額",t0?yen(t0.stake):"未計測");
   kpi(d,"払戻",t0?yen(t0.payout):"未計測");
   kpi(d,"返還",t0?yen(t0.refund):"未計測");
   if(rows.length) {
     const t=sum(rows), p=series(rows), span="累積 "+rows.length+"R";
     [["純損益率",pct(roi(t)),roi(t)],["最大の落ち込み",yen(Math.min(...p.dd))]].forEach(x=>kpi(d,...x));
     const plots=group(analysis,"レース順の損益推移");
     chart(plots,"累積損益",p.equity,yen,{zero:"¥0",last:span,xTitle:"発走順 →"});
     chart(plots,"ドローダウン",p.dd,yen,{zero:"¥0",drawdown:true,last:span,xTitle:"発走順 →"});
     chart(plots,"直近20レースの純損益率",p.rolling,pct,{zero:"0%",last:"見送り・全額返還を除外",xTitle:"発走順 →"});
     breakdown(analysis,"開催場別",rows,r=>market(r)+" "+clean(r.venue||r.venue_code));
     breakdown(analysis,"馬場別",rows,r=>({turf:"芝",dirt:"ダート"}[r.surface]||clean(r.surface)));
     chart(plots,"直近20投資レースの的中率",p.rollingHit,pct,{zero:"0%",last:"見送り・全額返還を除外",xTitle:"発走順 →"});
     breakdown(analysis,"距離別",rows,r=>num(r.distance)?r.distance+"m":"未記録");
     breakdown(analysis,"中央・地方別",rows,r=>scopeText(r.domain));
     const coupons=rows.flatMap(row=>row.outcomes.map(o=>({r:{kind:o.kind},stake:o.stake_jpy,payout:o.payout_jpy,refund:o.refund_jpy,net:o.payout_jpy+o.refund_jpy-o.stake_jpy})));
     breakdown(analysis,"券種別",coupons,r=>names[r.kind]||clean(r.kind));
   } else desc(out,"選択条件に一致する精算済レースはありません。");
   table(group(analysis,"選択期間の戦略別集計"),["戦略","精算R","判定待ちR","実質投資","払戻","純損益","純損益率"],
     archivedChoices.filter(([id])=>!researchStrategy(id)).map(([id,label])=>{
       const result=selectPeriod(id);
       const t=sum(result.rows),measured=result.rows.length>0;
       return [label,result.rows.length,result.pending,yen(measured?t.stake-t.refund:null),yen(measured?t.payout:null),
               signed(measured?t.net:null),pct(measured?roi(t):null)];
     }),true);
   const archive=node("details");archive.append(node("summary","全期間の台帳資料（期間選択の対象外）"));researchOutput.append(archive);
   const moves=data.strategies.filter(m=>!researchStrategy(sid(m))&&clean(m.scope||m.domain).toLowerCase()===(domain.value||"total")&&
      (!m.regime||m.regime==="all")&&(!m.model_role||m.model_role===role.value)&&(!model.value||m.model_id===model.value)&&
      (!version.value||m.allocation_version===version.value));
   table(group(archive,"戦略別の台帳集計"),["戦略","モデル","配分版","投資R","投資","払戻","純損益","純損益率","95%区間"],moves.map(m=>{
     const ci=m.roi_ci95_pct;
     return [allocationLabel(sid(m),m.allocation_version),modelText(m.model_id),m.allocation_version,m.bet_races,yen(money(m,"stake_jpy","total_stake_jpy")),yen(money(m,"payout_jpy","total_payout_jpy")),signed(m.net_profit_jpy),pct(m.roi_pct),
       ci ? pct(ci.lower)+" 〜 "+pct(ci.upper) : (m.mixed_cohorts ? "版混在" : "標本不足（保留）")];
   }));
   const recs=array(data.recommendations).filter(m=>m.allocation_version!=="win_odds_equalized_v1" &&
      ![m.best_strategy_id,m.best_strategy,m.leading_strategy_id].some(researchStrategy) && clean(m.scope).toLowerCase()===(domain.value||"total")&&
      (!m.model_role||m.model_role===role.value)&&(!model.value||m.model_id===model.value)&&(!version.value||m.allocation_version===version.value));
   table(group(archive,"配分分析（参考・自動変更なし）"),["確信度","モデルと買い方","配分版","状態","次の検証"],recs.map(m=>{
     const strategy=m.leading_strategy_id||m.best_strategy_id||m.best_strategy;
     return [m.regime,strategy?modelAllocationLabel(m.model_id,strategy,m.allocation_version):modelResearchLabel(m.model_id),
             m.allocation_version,researchStatus(m.status),m.next_hypothesis||m.next_rule_hypothesis||m.suggestion];
   }));
   if(compareFixed.checked) {
       desc(researchOutput,"同じ予想で配分の効果を比較する対照です。実購入ではありません。");
       const summary=array(data.fixed100).filter(m=>clean(m.scope).toLowerCase()===(domain.value||"total")&&m.model_role===role.value);
       table(group(archive,"固定100円・券種別の台帳集計"),["分析対象と買い方","券種","件数","投資","返還","払戻","純損益","純損益率"],summary.map(m=>[modelAllocationLabel(m.model_id,"fixed100"),names[m.kind]||m.kind,m.eligible_races,yen(m.total_stake_jpy),yen(m.total_refund_jpy),yen(m.total_payout_jpy),signed(m.net_profit_jpy),pct(m.roi_pct)]));
   }
   if (data.race_history_complete===false || data.race_history_truncated===true) desc(out,"グラフ・カードは掲載範囲のレースのみ。累計は台帳集計を参照してください。");
 }
 draw();
}
// Public reading layer only: preserve ledger findings and the actual promotion gate.
function researchDetails(section) {
 const details=node("details");
 details.append(node("summary","詳しく見る"));
 section.append(details);
 return details;
}
const forecastModelName=id=>({
 race_relative_calibrated_v4:"v4（レース内比較で学ぶ候補）",
 regularized_blend_challenger_v3:"v3（複数の予想方法を合わせた候補）",
 strong_logistic_c010_v2:"ロジスティック基準"
}[id]|| (id ? "予想モデル "+id : "公開モデルなし"));
function readiness(e) {
 if(e.decision==="promoted") return ["採用条件を満たした","採用後も、予想の成績が落ちていないか点検を続けます。"];
 if(e.reason==="no_new_registered_challenger") return ["新しい比較候補なし","次の候補を登録するまでは、現在のモデルを点検します。"];
 if(e.reason==="promotion_disabled") return ["採用は停止中","採用を停止したまま、比較結果を残します。"];
 if(e.reason==="insufficient_paired_races" || e.reason==="insufficient_race_days")
   return ["判断にはまだ早い","同じレースで発走前に記録した予想を集め、300レース・10開催日に達してから改善を判定します。"];
 if(e.reason==="paired_improvement_not_established")
   return ["良くなったとはまだ言えない","採用は見送り、両方の誤差指標で偶然とは言いにくい改善があるか確かめます。"];
 return ["判定はまだ公開されていない","次の発走前記録と公式結果を待ちます。"];
}
function brain() {
 const panel=read("brain");
 panel.append(node("h3","予想は良くなった？"));
 const market=data.market_comparison;
 if(market){
   const sec=group(panel,"ライバル：市場の人気順");
   desc(sec,"発走前の単勝オッズから市場の推定勝率を作り、F.R.I.D.A.Y.と同じレースで採点します。学習や昇格判定、仮想収支には使いません。");
   desc(sec,"オッズ記録 "+market.races+"件。揃わなかったレースや、出走馬が変わったレースは比較しません。");
   if(!array(market.groups).length)desc(sec,"比較採点はまだありません。発走前のオッズと公式結果を待っています。");
   for(const g of array(market.groups)){
      const row=group(sec,scopeText(g.domain)+" · "+modelResearchLabel(g.model_id));
      desc(row,g.paired_races+"レース／"+g.race_days+"開催日。参考値で、少数のレースでは優劣は判定できません。");
      const grid=div(row,"market-match-grid");
      for(const k of ["log_loss","brier"]){
         const score=g.metrics?.[k];
         if(!score)continue;
         const item=div(grid,"market-pick");
         item.append(node("small",metricText(k)),
            node("strong",score.delta<0?"この標本では F.R.I.D.A.Y. が上":score.delta>0?"この標本では市場が上":"この標本では同値"),
            node("small","F.R.I.D.A.Y. "+dec(score.friday)+" ／ 市場 "+dec(score.market)),
            node("small","差 "+dec(score.delta),score.delta<0?"pos":score.delta>0?"neg":""));
      }
      desc(row,"差がマイナスなら、この標本では F.R.I.D.A.Y. の誤差が小さかったという意味です。");
   }
 }

 for(const [d,m] of vals(data.models)) {
   const sec=group(panel,d.toUpperCase()==="JRA"?"中央競馬（JRA）":d.toUpperCase()==="NAR"?"地方競馬（NAR）":d.toUpperCase()), e=m.evaluation||{};
   const [verdict,next]=readiness(e);
   sec.append(node("h4",verdict));
   desc(sec,"新しい予想方法と今までの基準を比べます。両方ともレース前に答えを固定し、同じレースの結果で採点するので、後出しで答えを変えられません。");
   const g=div(sec,"kpis");
   kpi(g,"公開中の本番",forecastModelName(m.active_model));
   kpi(g,"比較する候補",m.candidate_model?forecastModelName(m.candidate_model):"候補の記録なし");
   desc(sec,"ここは予想精度の比較です。買い方は戦略ごとに別です。");
   kpi(g,"同じレースで比べた数",num(e.paired_races)?e.paired_races+" / 300レース":"未計測 / 300レース");
   kpi(g,"比較した開催日",num(e.jst_days)?e.jst_days+" / 10日":"未計測 / 10日");
   desc(sec,"次にすること："+next);
   const detail=researchDetails(sec);
   for (const [label,count,max] of [["対比較レース",e.paired_races,300],["JST開催日",e.jst_days,10]]) {
      if (num(count)) {
        const p=node("progress");p.max=max;p.value=Math.min(count,max);
        p.setAttribute("aria-label",label+"の昇格条件");detail.append(p);
      }
   }
   desc(detail,"モデルID：本番 "+clean(m.active_model)+"／候補 "+clean(m.candidate_model)+"（予想・採点用。買い方は戦略ごとに別）");
   desc(detail,"判定記録："+clean(e.decision)+" · "+clean(e.reason)+"。差と補正した推定範囲の上限がどちらもマイナスなら、候補の誤差が小さいという根拠になります。");
   const comps=[];
   for(const k of ["active","logistic"].filter(key=>e.comparisons?.[key])){
    for(const met of ["log_loss","brier"]){const item=e.comparisons?.[k]?.[met]||{};comps.push([k==="active"?"本番モデル":"統計モデルの基準",metricText(met)+"（"+met+"）",dec(item.reference),dec(item.candidate),dec(item.delta),dec(item.upper)]);}
   }
   table(detail,["基準","指標","基準値","候補値","差（候補−基準）","補正した推定範囲の上限"],comps);
   const study=data.study?.domains?.[d]||data.study?.domains?.[d.toUpperCase()];
   const sealed=data.calibration_bins?.[d]||{};
   const sealedBins=array(sealed.bins);
   const reliability=sealedBins.length?sealedBins:array(study?.scored?.calibration?.bins);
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
       svg.append(svgElement("circle",{cx:x(p),cy:y(o),r:4,fill:"var(--plus)"}));
     }
     const fig=node("figure");fig.append(svg);detail.append(fig);
     desc(detail,sealedBins.length?"発走前に記録したv4の最高勝率と公式結果（"+clean(sealed.races)+"R）。独立研究の採点とは別です。":"独立研究で測った予測勝率と実測率。発走前に記録したv4の成績とは別です。");
     table(detail,["予測平均","実測率","件数"],reliability.map(b=>[pct(num(b.predicted??b.predicted_mean)?100*(b.predicted??b.predicted_mean):null),pct(num(b.observed??b.observed_rate)?100*(b.observed??b.observed_rate):null),b.count??b.n]));
   } else {
     desc(detail,num(sealed.races)&&sealed.races<30?"信頼度曲線：標本不足（"+sealed.races+" / 30R）":"信頼度曲線：未計測");
     const cb=study?.scored?.calibration;
     if(cb) desc(detail,"独立研究 · 予測確率と実績のずれ "+dec(cb.ece_top_label)+" · 確率のずれ "+dec(cb.reliability)+" · 予想の見分けやすさ "+dec(cb.resolution)+" · 不確実性 "+dec(cb.uncertainty));
   }
   if(vals(study?.ablation).length){
      const features=group(detail,"特徴群の除外実験");
      const units=vals(study.ablation);
      const measured=units.map(([k,a])=>[k,studyMetric(a.metrics,"log_loss")]).filter(([,x])=>num(x));
      if(measured.length) {
        const graph=svgElement("svg",{viewBox:"0 0 560 "+(25*measured.length+12),role:"img","aria-label":"特徴群を除外した対数損失の差"});
        const max=Math.max(...measured.map(([,x])=>Math.abs(x)))||1;
        graph.append(svgElement("line",{x1:340,x2:340,y1:0,y2:25*measured.length,class:"axis"}));
        measured.forEach(([label,v],i)=>{
          const y=25*i+12,w=160*Math.abs(v)/max;
          graph.append(svgElement("text",{x:7,y:y+4},featureLabel(label)),svgElement("rect",{x:v<0?340-w:340,y:y-6,width:w,height:12,fill:v<0?"var(--plus)":"var(--minus)"}),svgElement("text",{x:505,y:y+4},dec(v)));
        });
        const fig=node("figure");fig.append(graph);features.append(fig);
      }
      table(features,["特徴群","状態","対数損失差","確率の二乗誤差の差"],vals(study.ablation).map(([k,a])=>[featureLabel(k),researchStatus(a.status),dec(studyMetric(a.metrics,"log_loss")),dec(studyMetric(a.metrics,"brier"))]));
   } else desc(detail,"特徴群の除外実験：未計測");
 }
 if(!vals(data.models).length) desc(panel,"モデルの測定結果はまだありません。");
}
const hypothesisNames={
 distance_course:"距離の変化と、同じ競馬場での経験を組み合わせると精度は上がる？",
 temperature:"モデルが出す勝率の強弱を調整すると、実際の勝ちやすさに近づく？",
 draw_surface_distance:"芝のレースで、枠や馬番の影響は距離によって変わる？",
 conditional_choice:"馬ごとでなく、同じレースの出走馬を一緒に比べて学ぶと精度は上がる？",
 rest_interval:"前走からの間隔を別の形で取り入れると精度は上がる？",
 stronger_shrinkage:"過去の出走が少ない馬などの成績を平均に寄せると精度は上がる？"
};
const researchStatus=value=>({
 registered:"登録済み・最初の検証期間中",awaiting_replication:"別の期間で再確認待ち",
 pr_ready:"別の期間でも改善を確認・改修候補",not_replicated:"別の期間でも改善するとは確認できず",
 "判定なし（標本不足）":"判断に使えるレース数・開催日数が不足",
 "判定なし（対象特徴なし）":"検証対象の情報なし", "診断":"採点済み"
}[value] || value || "まだ採点結果なし");
const hypothesisCategory=v=>({racing:"レース条件・過去走",ml:"予想方法"}[v]||clean(v));
const sliceLabel=v=>({venue:"開催場",surface:"馬場",distance_bucket:"距離帯",grade:"格・クラス",field_size:"頭数"}[v]||clean(v));
const featureLabel=v=>({frame_draw:"枠・馬番",weight_body:"斤量・馬体重",entity_history:"馬・騎手・調教師の過去成績",relative_form:"レース内の相対差・過去走"}[v]||clean(v));
const periods=v=>array(v).length?array(v).join(" ～ "):"未記録";
function study(){
 const panel=read("study"), s=data.study||{};
 panel.append(node("h3","今なにを試してる？"));
 desc(panel,"予想を良くする方法を調べます。ここで良い結果が出ても、本番の予想や仮想配分は自動で変わりません。");
 const domains=vals(s.domains);
 if(!domains.length) desc(panel,"まだ公開できる実験結果はありません。仮説を登録し、検証に使えるレースを待っています。");
 for(const [d,report] of domains) {
   const sec=group(panel,d.toUpperCase()), score=report.scored||{};
   sec.append(node("h4",researchStatus(score.status)));
   desc(sec,"馬が出る場所（枠）や馬の体重など、一つずつ情報を抜いた予想と比べて、どの情報が役に立つかを調べます。");
   const k=div(sec,"kpis");
   kpi(k,"使える精算済みレース",num(report.eligible_settled_races)?report.eligible_settled_races+"レース":"未計測");
   kpi(k,"実際に採点したレース",num(score.races)?score.races+"レース":"未計測");
   kpi(k,"採点した開催日",num(score.race_days)?score.race_days+"日":"未計測");
   const h=array(report.hypotheses);
   const improved=h.filter(x=>x.status==="pr_ready").length;
   if(h.length) desc(sec,improved?"別の期間でも改善を確認した仮説："+improved+"件。改修候補として点検します。":"改修候補と呼べる改善はまだ確認できていません。");
   desc(sec,"次にすること："+(improved?"改善した条件・別期間での結果を確認し、改修案を検討します。":"条件ごとに、比較できるレースと開催日を集めます。学習と検証には別の期間を使います。"));
   const detail=researchDetails(sec);
   if(s.as_of_utc) desc(detail,"研究時点 "+when(s.as_of_utc)+" · "+clean(s.source_commit));
   desc(detail,"独立研究の最低目安は30レース・8開催日。採点指標はいずれも誤差で、小さいほど予想と結果のずれが少ないことを示します。");
   table(detail,["仮説","区分","状態","評価期間","別期間での確認"],h.map(x=>[x.id,hypothesisCategory(x.category),researchStatus(x.status),periods(x.assessment_period),periods(x.replication_period)]));
   for(const [category, slices] of vals(report.slices)) {
     table(group(detail,"切り口 · "+sliceLabel(category)),["区分","標本","状態","対数損失","確率の二乗誤差"],vals(slices).map(([label,q])=>[label,q.races??q.eligible,researchStatus(q.status),dec(studyMetric(q.metrics,"log_loss")),dec(studyMetric(q.metrics,"brier"))]));
   }
 }
 const queue=group(panel,"これから確かめる仮説");
 const items=array(data.research_queue);
 if(!items.length) desc(queue,"登録された仮説はまだありません。");
 else desc(queue,"以下は実験前に決めた問いで、結論ではありません。最初の期間で確かめ、別の期間でも同じ改善が出るかを見ます。");
 for(const x of items){
   const item=div(queue,"race");
   item.append(node("h4",hypothesisNames[x.id]||clean(x.id)));
   const results=vals(x.verdicts);
   desc(item,hypothesisCategory(x.category)+"："+(results.length?results.map(([k,v])=>k.toUpperCase()+" "+researchStatus(v.status)).join("／"):"登録済み・まだ採点結果なし"));
   const detail=researchDetails(item);
   desc(detail,"仮説ID："+clean(x.id)+"／対象："+(vals(x.slice).map(([k,v])=>sliceLabel(k)+"="+({turf:"芝",dirt:"ダート"}[v]||clean(v))).join("／")||"全レース"));
   desc(detail,"最初の検証："+periods(x.assessment_period)+"／別期間での確認："+periods(x.replication_period));
   for(const [d,entry] of results) {
     table(group(detail,d.toUpperCase()),["期間","採点レース","対数損失の差","確率の二乗誤差の差"],[
      ["最初の検証",entry.assessment?.races,dec(studyMetric(entry.assessment?.metrics,"log_loss")),dec(studyMetric(entry.assessment?.metrics,"brier"))],
      ["別期間での確認",entry.replication?.races,dec(studyMetric(entry.replication?.metrics,"log_loss")),dec(studyMetric(entry.replication?.metrics,"brier"))]
     ]);
   }
 }
}
function incidentDisposition(i,r,at,publishedAt) {
 const incidentAt=Date.parse(i.captured_utc||i.at);
 if(i.stage==="settle"&&r&&hasOfficialResult(r)&&r.status==="settled")return "resolved";
 if(i.stage==="capture"){
   if(r?.pre_race_valid===true)return "resolved";
   const start=Date.parse(r?getStart(r):i.scheduled_start_utc);
   if(Number.isFinite(start)&&start<=at)return "missed";
 }
 if(i.stage==="runner"&&i.type==="publication_failure"&&Number.isFinite(incidentAt)&&publishedAt>incidentAt)return "published";
 return "open";
}
function ops(){
 const panel=read("ops"), o=data.operations||{};
 const at=now(), dayJst=day(new Date(at)), shown=races.filter(r=>day(getStart(r))===dayJst);
 const past=shown.filter(r=>r.status!=="unconfirmed"&&r.status!=="cancelled"&&!isUpcoming(r,at));
 const incidents=array(o.incidents);
 const todaysIncidents=incidents.filter(r=>day(r.captured_utc||r.at)===dayJst)
   .sort((a,b)=>Date.parse(b.captured_utc||b.at)-Date.parse(a.captured_utc||a.at));
 const issues=new Map(), history=new Map();
 const publishedAt=/^[0-9a-f]{40}$/i.test(data.source_commit||"")?Date.parse(data.generated_at||data.generated_utc):NaN;
 for(const i of todaysIncidents){
   const r=races.find(x=>x.race_id===i.race_id&&(!i.scheduled_start_utc||getStart(x)===i.scheduled_start_utc));
   const disposition=incidentDisposition(i,r,at,publishedAt);
   if(disposition==="resolved")continue;
   const key=JSON.stringify([i.race_id||null,i.scheduled_start_utc||null,i.stage||null,disposition]);
   const bucket=disposition==="open"?issues:history;
   if(!bucket.has(key))bucket.set(key,{i,r,disposition});
 }
 const next=races.find(r=>isUpcoming(r,at)&&r.status!=="unconfirmed");
 const waiting=next?predictionTiming(next,at):null;
 const issueLink=$("ops-link");
 issueLink.hidden=false;
 issueLink.textContent=issues.size?"稼働 · 未解決 "+issues.size+"件":num(o.incident_count)?"稼働 · 記録を確認":"稼働 · 未確認";
 issueLink.dataset.attention=String(issues.size>0);
 const notice=group(panel,issues.size?"未解決の記録 "+issues.size+"件":"今の記録");
 if(!issues.size)desc(notice,"今日の直近の記録に未解消と見られる障害はありません。リアルタイムの稼働は未確認です。");
 for(const {i,r} of issues.values()){
   const start=r?getStart(r):i.scheduled_start_utc;
   const date=start?day(start).slice(5).replace("-","/")+" ":"";
   const target=r?raceLabel(r):i.race_id?clean(i.race_id):"システム全体";
   const done=r&&hasOfficialResult(r);
   const reason=i.stage==="settle"?(done?"公式結果は取得済み・仮想精算未完了":"公式結果を取り込めず・仮想精算待ち"):
      i.stage==="capture"?"発走前の出馬表を取得できず":
      i.stage==="plan"?"開催予定を更新できず":
      "処理に失敗した記録あり";
   desc(notice,date+target+"｜"+reason);
   desc(notice,"最新の失敗記録： "+when(i.captured_utc||i.at));
 }
 if(issues.size)desc(notice,"公式結果の取得や配信は後続の処理で再試行します。原因の修正や再試行の成功を保証する表示ではありません。");
 if(history.size){
   const earlier=group(panel,"いま対応待ちではない記録");
   for(const {i,r,disposition} of history.values()){
     const target=r?raceLabel(r):i.race_id?clean(i.race_id):"配信";
     desc(earlier,target+"｜"+(disposition==="missed"?"発走前の取得窓が終了。予想は後付けしません。":"その後のダッシュボード配信を確認。失敗した回の全処理の復旧は未確認。"));
     desc(earlier,"失敗記録： "+when(i.captured_utc||i.at));
   }
 }
 desc(notice,next?"次の発走："+raceLabel(next)+" "+hhmm(Date.parse(getStart(next)))+" JST ／ "+waiting.label+" "+waiting.detail:"次の発走予定は未確認です。");
 const intro=group(panel,"いまの状況");
 desc(intro,"画面のデータがいつ更新されたか、出馬表や結果がどこまでそろったかを確認できます。");
 const counters=div(intro,"kpis");
 kpi(counters,"データ最終更新",when(data.generated_at||data.generated_utc));
 kpi(counters,"きょうの掲載番組",shown.length?shown.length+"レース":"掲載なし");
 kpi(counters,"発走前の出馬表を取得",past.length?past.filter(r=>r.pre_race_valid===true).length+" / "+past.length+"レース":"対象なし");
 kpi(counters,"公式結果が届いた",past.length?past.filter(hasOfficialResult).length+" / "+past.length+"レース":"対象なし");
 desc(intro,"取得・結果の割合は、発走予定時刻を過ぎたレースが対象。取消と時刻未確定は除外しています。");
 const checks=group(panel,"気をつけること");
 if(todaysIncidents.length)desc(checks,"公開記録に、きょうの処理上の注意が "+todaysIncidents.length+"件あります。過去に発生した記録で、今も止まっているとは限りません。");
 else desc(checks,num(o.incident_count)?"公開されている直近の記録には、きょうの障害はありません。":"障害記録の有無は未確認です。");
 desc(checks,"この画面は最後に配信された記録です。現在の稼働をリアルタイムで確認する画面ではありません。");
 const detail=node("details",null,"section ops-detail");
 detail.append(node("summary","詳しく見る：取得・配信・障害の記録"));panel.append(detail);
 const sec=group(detail,"配信証跡");
 desc(sec,"元コミット "+clean(data.source_commit));desc(sec,"生成 "+when(data.generated_at||data.generated_utc));
 function link(out,label,value) {
   if(typeof value!=="string" || !/^https:\/\/github\.com\/RYOkeiba\/keiba-organism\/actions(?:\/workflows\/[a-z0-9_.-]+|\/runs\/[1-9][0-9]*)?$/i.test(value)) return;
   const a=node("a",label); a.href=value; out.append(a,document.createTextNode("　"));
 }
 const workflowNames={runner:"出馬表・結果の処理履歴",study:"研究の実行履歴",pages:"モニターの配信履歴",planner:"開催日程の取得履歴"};
 for(const [k,v] of vals(o.workflow_links)) link(sec,workflowNames[k]||k,v);
 link(sec,"最新の出馬表取得",o.latest_capture_run_url);
 if(!o.latest_capture_run_url) desc(sec,"最新の出馬表取得：未計測");
 link(sec,"最新の研究結果",o.latest_study_run_url);
 if(!o.latest_study_run_url) desc(sec,"最新の研究結果のリンク：未計測（履歴で確認）");
 link(sec,"最新のモニター配信",o.latest_pages_run_url);
 if(!o.latest_pages_run_url) desc(sec,"最新のモニター配信：未計測（履歴で確認）");
 const c=o.capture_totals??o.capture_counts??o.capture_coverage??o.coverage;
 function info(out,x,depth=0){
   for(const [key,value] of vals(x)) {
      if(value && typeof value==="object" && depth<3){const child=div(out,"");child.append(node("h4",key));info(child,value,depth+1);}
      else if(typeof value!=="object"||value===null) desc(out,key+"："+clean(value));
   }
 }
 const coverage=group(detail,"全期間の取得・公開範囲");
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
 table(group(detail,"出馬表の取得記録（新しい20件）"),["時刻","区分","対象","状態","実行ID"],capture.slice(0,20).map(i=>[when(i.captured_utc),market(i),i.race_id,status[i.status]||i.status,i.run_id]));
 const health = o.scheduler_health || o.health || o.cron_health;
 if (vals(health).length) info(group(detail,"定期起動の詳細"),health);
 else desc(detail,"定期起動のリアルタイム状態：未計測");
 const errs=group(detail,"最新の障害記録");
 if(!array(o.incidents).length) desc(errs,num(o.incident_count)&&o.incident_count===0?"記録なし":"未計測");
 else table(errs,["時刻","段階","内容","対象","実行ID"],array(o.incidents).slice(0,20).map(i=>[when(i.captured_utc||i.at),i.stage,i.code||i.type||i.reason||i.message,i.race_id,i.run_id]));
}
function calendar() {
  if (!$("panel-calendar")) return;
  const panel=read("calendar"), layout=div(panel,"calendar-layout"), side=div(layout,"calendar-sidebar"), controls=div(side,"calendar-controls"), board=div(side,"calendar-board"), out=div(layout,"calendar-results");
  const coverage=data.operations?.coverage||{};
  const dates=[...new Set([...races.map(r=>day(getStart(r))),...Object.keys(coverage.jra||{}),...Object.keys(coverage.nar||{})])].filter(Boolean).sort();
  const today=day(new Date(now()));
  const months=[...new Set(dates.map(d=>d.slice(0,7)).concat(today.slice(0,7)))].sort();
  let selected=today, monthAt=months.indexOf(today.slice(0,7));
  const prev=node("button","‹ 前の月","more"), next=node("button","次の月 ›","more"), title=node("strong");
  prev.type=next.type="button";
  controls.append(prev,title,next);
  const instruction=node("p","日付を選び、レース一覧から出馬表を開けます。","hint");
  board.after(instruction);
  const filters=div(side,"filters calendar-domain");
  controls.after(filters);
  const domain=choices(filters,"主催",[["","JRA＋NAR"],["jra","JRA（中央）"],["nar","NAR（地方）"]],()=>paint());
  const scope=div(side,"calendar-notes");filters.after(scope);
  desc(scope,"日本時間。モニターが取得した公式番組の全レースを掲載（中央・地方の平地）。未公表・未取得は、開催なしとは別です。");
  const from=data.operations?.horizon_start_jst, through=data.operations?.horizon_end_jst;
  if(from&&through) desc(scope,"直近の番組収集範囲： "+from+" ～ "+through+"（過去の記録も閲覧可）");
  const officialSchedule=div(scope,"row");
  addLink(officialSchedule,"JRA 公式開催日程","https://www.jra.go.jp/keiba/calendar/");
  addLink(officialSchedule,"NAR 公式開催日程","https://www.keiba.go.jp/KeibaWeb/MonthlyConveneInfo/MonthlyConveneInfoTop");
  const domains=()=>domain.value?[domain.value]:["jra","nar"];
  const selectedRaces=d=>races.filter(r=>day(getStart(r))===d&&domains().includes(r.domain));
  function addLink(parent,text,url){
    if(!url) return;
    const a=node("a",text);a.href=url;a.target="_blank";a.rel="noopener";parent.append(a);
  }
  function move(by){
    const n=monthAt+by;if(n<0||n>=months.length)return;
    monthAt=n;const m=months[n];selected=dates.find(d=>d.startsWith(m))||m+"-01";paint();
  }
  prev.addEventListener("click",()=>move(-1)); next.addEventListener("click",()=>move(1));
  function stateText(d,v,count){
    const raw=coverage[v]?.[d];
    if(raw==="no_meeting"&&!count) return "開催なし";
    if(raw==="unpublished") return count?"一部掲載・未公表あり":"番組未公表";
    if(raw==="published") return count?count+"レース掲載":"取得記録なし";
    return count?count+"レース掲載":"番組未確認";
  }
  function runnerCard(parent,r){
    const d=node("details",null,"calendar-race");
    const head=node("summary");
    const start=Date.parse(getStart(r)), surface={turf:"芝",dirt:"ダート"}[r.surface]||"";
    head.append(node("strong",(r.race_no??r.race_number)+"R"),
      node("span",(Number.isFinite(start)?hhmm(start)+"発走":"発走時刻未定")+
      (surface?" · "+surface:"")+(num(r.distance)?" "+r.distance+"m":"")),
      node("span",r.status==="cancelled"?"取消":r.status==="unconfirmed"?"時刻未確定":"出馬表","badge"));
    d.append(head);parent.append(d);
    // Build only the race card opened on screen; retain native details keyboard support.
    d.addEventListener("toggle",()=>{
      if(!d.open||d.dataset.drawn)return;
      d.dataset.drawn="1";
      const body=div(d,"calendar-card");
      const links=div(body,"row");
      addLink(links,r.card_url?"公式出馬表を開く":market(r)+"公式で出馬表を探す",
        r.card_url||(r.domain==="jra"?"https://www.jra.go.jp/keiba/":"https://www.keiba.go.jp/KeibaWeb/MonthlyConveneInfo/MonthlyConveneInfoTop"));
      if(r.result_url&&hasOfficialResult(r))addLink(links,"公式結果を開く",r.result_url);
      if(r.status==="cancelled"){desc(body,"このレースは取り消されました。");return;}
      const rows=array(r.runners).slice().sort((a,b)=>a.number-b.number);
      if(!rows.length){desc(body,"モニターには出馬表がまだありません。発表・変更は公式出馬表でご確認ください。");return;}
      desc(body,"取得時点の出馬表："+when(r.captured_utc)+"。取消・変更は公式出馬表でご確認ください。");
      table(body,["馬番","馬名","斤量","馬体重"],rows.map(row=>{
        const number=node("td"),weight=num(row.horse_weight)?row.horse_weight+" kg":"—";
        number.append(horseNumber(row));
        return [number,row.horse_name||"未記録",num(row.weight_carried)?row.weight_carried+" kg":"—",weight];
      }));
    });
  }
  function paint(focus=false) {
    const m=months[monthAt], [y,mo]=m.split("-").map(Number);
    prev.disabled=monthAt===0;next.disabled=monthAt===months.length-1;
    title.textContent=y+"年"+mo+"月";
    board.replaceChildren();out.replaceChildren();
    for(const v of ["月","火","水","木","金","土","日"])board.append(node("span",v,"calendar-weekday"));
    const offset=(new Date(Date.UTC(y,mo-1,1)).getUTCDay()+6)%7;
    for(let i=0;i<offset;i++)board.append(node("span",null));
    let active;
    for(let d=1;d<=new Date(Date.UTC(y,mo,0)).getUTCDate();d++){
      const id=m+"-"+String(d).padStart(2,"0"), n=selectedRaces(id).length;
      const b=node("button",null,"calendar-day");b.type="button";
      const brief=domains().map(v=>v.toUpperCase()+"："+stateText(id,v,selectedRaces(id).filter(r=>r.domain===v).length)).join("、");
      b.setAttribute("aria-label",id+" "+brief);b.setAttribute("aria-pressed",String(id===selected));
      if(id===today)b.setAttribute("aria-current","date");
      b.append(node("strong",d),node("small",n?n+"R":domains().some(v=>coverage[v]?.[id]==="unpublished")?"未公表":"—"));
      if(id===selected)active=b;
      b.addEventListener("click",()=>{selected=id;paint(true);});
      board.append(b);
    }
    const current=selectedRaces(selected), summary=group(out,selected+"（JST） · "+current.length+"レース");
    for(const v of domains())desc(summary,v.toUpperCase()+"： "+stateText(selected,v,current.filter(r=>r.domain===v).length));
    const byVenue=new Map();
    for(const r of current){
      const id=r.domain+":"+r.venue_code;if(!byVenue.has(id))byVenue.set(id,[]);byVenue.get(id).push(r);
    }
    for(const rows of byVenue.values()){
      const title=market(rows[0])+" "+(rows[0].venue||rows[0].venue_code)+" · "+rows.length+"レース";
      const g=node("details",null,"section");g.append(node("summary",title));out.append(g);
      g.open=byVenue.size===1;
      for(const r of rows)runnerCard(g,r);
    }
    if(focus)active?.focus({preventScroll:true});
  }
  paint();
}

function studyHistory(note, studyRows) {
 const detail=node("details",null,"section");
 detail.id="friday-study-history";
 detail.append(node("summary","詳細：これまでに学習したこと"));note.append(detail);
 desc(detail,"「予想を作るために使った過去データ」と「どの情報が役立つかの実験」は別々に表示します。");
 const examples={
   frame_draw:"枠と馬番。内・外の位置の違い。",
   weight_body:"斤量、馬体重、前走からの馬体重の増減。",
   entity_history:"馬・騎手・調教師の、発走までに確定していた成績。",
   relative_form:"同じレース内での相対差や、過去走の条件と成績。"
 };
 const recorded=group(detail,"予想モデルが過去データを使った記録");
 desc(recorded,"発走前に保存された候補の記録です。学習件数は予想ごとの過去レース数で、別々の予想の件数は合計しません。");
 for(const domain of ["jra","nar"]){
   const byRace=new Map();
   for(const r of races.filter(x=>x.domain===domain)){
     for(const p of forecastRows(r)){
       if(p.model_role!=="shadow"||!num(p.training_count)||p.training_count<=0||!p.model_id||
          !(Date.parse(p.captured_utc)<Date.parse(getStart(r))))continue;
       const id=key(r)+"|"+p.model_id;
       const prior=byRace.get(id);
       if(!prior||Date.parse(p.captured_utc)<Date.parse(prior.p.captured_utc))byRace.set(id,{r,p});
     }
   }
   const saved=[...byRace.values()].sort((a,b)=>Date.parse(b.p.captured_utc)-Date.parse(a.p.captured_utc));
   const sec=group(recorded,scopeText(domain));
   if(saved.length)desc(sec,"発走前の候補記録 "+saved.length+"件。下には新しい順で最大12件を表示。");
   table(sec,["対象レース","予想を保存した時刻","候補モデル","学習に使った過去レース"],saved.slice(0,12).map(({r,p})=>[raceLabel(r),when(p.captured_utc),modelResearchLabel(p.model_id),p.training_count+"件"]));
 }
 const experiments=group(detail,"Studyで調べた特徴と結果");
 if(!studyRows.length)desc(experiments,"Studyレポートはまだ配信されていません。");
 for(const [domain,report] of studyRows){
   const sec=group(experiments,scopeText(domain)), experimentsList=vals(report.ablation);
   if(!experimentsList.length)desc(sec,"特徴ごとの実験記録はまだありません。");
   for(const [feature,value] of experimentsList){
     const card=group(sec,featureLabel(feature));
     if(examples[feature])desc(card,examples[feature]);
     const n=value?.races;
     if(num(n))desc(card,"比較採点："+n+"件"+(num(value.race_days)?"・"+value.race_days+"開催日":""));
     const usable=["log_loss","brier"].map(k=>[k,studyMetric(value?.metrics,k)]).filter(([,v])=>num(v));
     if(usable.length){
       for(const [k,v] of usable)desc(card,"この情報を外したときの"+metricText(k)+"の差："+dec(v)+(v>0?"（誤差が増えた）":v<0?"（誤差が減った）":"（同値）"));
       desc(card,"点推定だけでは有用とは断定できません。別の期間でも確認します。");
     }else desc(card,"結果："+researchStatus(value?.status)+"。この情報が役立つかは未判定です。");
   }
 }
}

function kairiTodayTopics(parent, day=jstDate.format(new Date()), story=data.kairi_today){
 if(!story || story.date!==day) return;
 const section=group(parent,"今日の話題");
 section.classList.add("calendar-notes");
 section.append(node("h4",story.title));
 desc(section,story.what);
 desc(section,story.why);
 for(const row of story.races){
   const card=node("article",null,"section");
   card.append(node("h4",row.race+" ｜ "+row.number+" "+row.horse));
   const a=node("a",row.race+"の公式出馬表");
   a.setAttribute("href",row.card_url);card.append(a);section.append(card);
 }
 const article=node("a","JRAの発表を読む");
 article.setAttribute("href",story.notice_url);section.append(article);
}

function kairiRecap(parent) {
 const k=data.kairi_research;
 const hero=group(parent,"K.A.I.R.I.");
 hero.classList.add("friday-hero","kairi-hero");
 const avatar=$("kairi-avatar");
 if(avatar?.content?.childElementCount)hero.prepend(avatar.content.cloneNode(true));
 else hero.classList.add("without-avatar");
 const title=div(hero,"");
 title.append(hero.querySelector("h3"));
 desc(title,"中央競馬の人気と実力のズレを調べる、独立した研究室。");
 kairiTodayTopics(parent);
 if(!k||k.domain!=="jra"){desc(parent,"配信された研究記録はまだありません。");return;}
 const panel=parent;
 const statuses={
   waiting_for_verified_pre_race_odds:"確認できる発走前の単勝オッズを待っています。",
   insufficient_paired_results:"同じレースの発走前オッズと公式結果を集めています。まだ判断には早いです。",
   ready_to_design_pairwise_diagnostics:"予備調査に必要な記録がそろいました。まだ採点結果や採用判定はありません。"
 };
 desc(panel,"中央競馬専用。F.R.I.D.A.Y.の本番予想や市場モデルとは別に、人気と実力のズレを調べます。");
 const collection=k.collection;
 const sources=group(panel,"オッズが出る前に拾った話題");
 if (!collection) desc(sources,"確認できる収集記録はまだありません。");
 else {
   desc(sources,"最終確認："+when(collection.created_utc)+"。"+(collection.status==="ok"?"確認完了":"一部の情報源を確認できませんでした。"));
   const labels={official_fan_vote:"公式ファン投票",retirement_notice_review:"引退告知の確認",race_change_notice_review:"開催・出走変更の確認",jockey_event_review:"騎手の復帰・初騎乗など"};
   table(sources,["情報源","記録件数"],Object.entries(labels).map(([key,label])=>[label,collection.known?.[key]??"未計測"]));
   if(num(collection.added)) desc(sources,"今回の追加："+collection.added+"件。");
 }
 desc(sources,"公式告知の検知件数です。対象馬やレースを確認できるまでは、予想や注目度にしません。前日予想オッズは参考情報で、当日の実オッズとは別です。");
 group(panel,"当日の市場との比較");
 desc(panel,statuses[k.status]||"研究状況は未確認です。");
 const gate=k.diagnostic_gate||{};
 table(panel,["発走前オッズを確認","公式結果と照合","照合できた開催日"],[[
   k.signed_quote_races??"未計測",
   k.paired_races==null?"未計測":k.paired_races+" / "+(gate.races??"—")+"レース",
   k.jst_days==null?"未計測":k.jst_days+" / "+(gate.days??"—")+"日"
 ]]);
 desc(panel,"ここにあるのは調査用の件数です。予想・採点・世代はまだありません。本番のモデルや配分は変更しません。");
 const scale=group(panel,"注目度と判定理由");
 desc(scale,"数字は確認できた根拠の段階。勝率や的中率ではありません。");
 const levels=[
    [30,"気になる","公式の話題と対象馬を照合できた。"],
    [50,"ズレあり","発走15分前の人気と実力予想に順位の差があった。"],
    [75,"注目","別時点と似た条件でも再確認が必要。いまは保留。"],
    [90,"ウマいレース","将来の別開催で再現・承認が必要。いまは保留。"]];
 for(const [n,label,reason] of levels){
   const row=node("details",null,"section");
   const count=collection?.attention_counts?.[n];
   row.append(node("summary",n+" ｜ "+label+" ｜ "+(n>=75?"保留":num(count)?count+"件":"未計測")));
   desc(row,reason);scale.append(row);
 }
 const unknown=collection?.attention_counts?.unrated;
 if(num(unknown))desc(scale,"判定材料なし："+unknown+"レース（収集時点の発走前予定）。");
 if(!k.signed_quote_races)desc(scale,"発走前オッズが未確認のため、人気との比較はまだできません。");
 const candidates=array(k.candidate_templates);
 if(candidates.length){
   const topics=group(panel,"これから検証する仮説");
   for(const v of candidates) desc(topics,v.hypothesis);
 }
}

function studyRecap(parent) {
 const s=data.study||{}, rows=vals(s.domains), queue=array(data.research_queue);
 const note=group(parent,"学習ノート｜直近のStudy");
 if(!rows.length){desc(note,"研究の実行結果はまだ配信されていません。");studyHistory(note,rows);return;}
 desc(note,"自動で調べる仕事です。研究結果だけで本番モデルや仮想配分を変更しません。");
 const transfer=vals(s.dirt_transfer);
 if(transfer.length){
   const experiment=group(note,"中央・地方ダートは学び合える？");
   desc(experiment,"両方の過去データを使う候補と、同じ区分だけで学ぶ候補を、同じレースで別々に採点します。本番の採用判定には使いません。");
   for(const [domain,v] of transfer){
     const sec=group(experiment,scopeText(domain));
     desc(sec,"研究に使えるダート "+v.eligible_dirt+"件。比較採点 "+v.races+"件／"+v.race_days+"開催日。");
     if(!v.metrics)desc(sec,"まだ標本が足りず、相手のデータが役立つかは判断できません。");
     else for(const k of ["log_loss","brier"]){
       const m=v.metrics[k];if(m)desc(sec,metricText(k)+"の差："+dec(m.mean)+"（推定範囲 "+m.interval.map(dec).join(" ～ ")+"、マイナスは相互学習が良い）");
     }
   }
 }
 if(s.as_of_utc)desc(note,"研究に使ったデータの時点："+when(s.as_of_utc));
 if(num(s.sealed_races_excluded))desc(note,"本番採用の試験用データ "+s.sealed_races_excluded+"レースは研究から分離。");
 const summaries=div(note,"friday-grid");
 for(const [d,report] of rows){
   const area=group(summaries,scopeText(d)), scored=report.scored||{};
   const n=scored.races, usable=report.eligible_settled_races;
   if(num(usable))desc(area,"研究に使える確定レース："+usable+"件");
   if(num(n))desc(area,"実際に比較採点できたレース："+n+"件"+(num(scored.race_days)?"・"+scored.race_days+"開催日":""));
   const experiments=vals(report.ablation);
   const completed=experiments.filter(([,v])=>v?.metrics&&num(v.races)&&v.races>0);
   if(experiments.length){
     desc(area,"調べる項目："+experiments.map(([key])=>featureLabel(key)).join("、")+"。情報を一つずつ抜いて精度の差を見ます。");
     if(completed.length){
       for(const [key,v] of completed){
         const loss=studyMetric(v.metrics,"log_loss"), brier=studyMetric(v.metrics,"brier");
         desc(area,featureLabel(key)+"を抜いた場合の誤差の差："+dec(loss)+" / "+dec(brier)+"（"+v.races+"件）");
       }
     } else desc(area,"今回分かったこと：まだ採点結果がなく、どの情報が役立つかは判断できません。");
   }
   if(scored.status)area.append(node("span",researchStatus(scored.status),"badge"));
 }
 const proposals=queue.filter(h=>vals(h.verdicts).some(([,v])=>v?.status==="pr_ready"));
 if(queue.length){
   const detail=researchDetails(note);
   desc(detail,"登録した問い "+queue.length+"件、別期間でも改善を確認できた問い "+proposals.length+"件。");
   for(const h of queue){
     const result=vals(h.verdicts).map(([d,v])=>scopeText(d)+"："+researchStatus(v?.status)).join("／");
     const card=group(detail,hypothesisNames[h.id]||clean(h.id));
     desc(card,result||"まだ結果の記録がありません。");
     if(array(h.assessment_period).length)desc(card,"最初に調べる期間："+periods(h.assessment_period));
   }
 }
 desc(note,proposals.length?"次にすること：別期間でも再現した改善を、候補モデルとして点検します。":"次にすること：比較に必要なレースと開催日を集め、別の期間でも同じ改善が出るか確かめます。");
 studyHistory(note,rows);
 const link=node("a","詳しい実験を見る");link.href="#study";link.addEventListener("click",ev=>{const detail=$("friday-study-history");if(!detail)return;ev.preventDefault();detail.open=true;detail.scrollIntoView({block:"start"});detail.querySelector("summary").focus({preventScroll:true});});note.append(link);
}

function friday(){
 const panel=read("friday"), notes=read("study"), o=data.operations||{};
 const outer=$("panel-friday");
 panel.before(outer.querySelector(".lab-rooms"),outer.querySelector(".friday-sections"));
 const hero=group(panel,"F.R.I.D.A.Y.");hero.classList.add("friday-hero");hero.replaceChildren();
 hero.append($("friday-pet").content.cloneNode(true));
 const current=div(hero,"");
 current.append(node("span","F.R.I.D.A.Y. ・ 競馬研究ラボ","friday-flag"));
 const stage=node("h3"), next=node("p"), rec=node("small");current.append(stage,next,rec);
 const paths=group(panel,"育成レベル");
 desc(paths,"中央・地方は別々に育成します。候補を試すだけでは世代は変わらず、本採用で一代進みます。");
 const cards=div(paths,"friday-grid");
 const decisions=group(panel,"いまの判断");
 const decisionCards=div(decisions,"friday-grid");
 for(const dom of ["jra","nar"]){
   const m=data.models?.[dom], e=m?.evaluation, paired=e?.paired_races, days=e?.jst_days;
   const gateMin=num(o.evaluation_min)?o.evaluation_min:300;
   const dayMin=10, warmup=num(o.training_min)?o.training_min:10;
   const active=m?.active_model, ready=m?.training_ready==="training_ready";
   const area=group(cards,scopeText(dom)), verdict=group(decisionCards,scopeText(dom));
   if (Number.isInteger(m?.generation) && m.generation >= 1) {
     area.append(node("strong", (m.generation===1 ? "初代" : m.generation+"代目")+" F.R.I.D.A.Y.","friday-flag"));
   } else desc(area,"世代：未確認");
   area.append(node("span",!m?"育成記録なし":active?"本採用済み":ready?"候補を検証中":"学習データ集め","badge"));
   const bar=(name,value,max)=>{
     const track=div(area,"friday-progress");
     track.append(node("strong",name+" "+(num(value)?value+" / "+max:"未計測")));
     if(num(value)){const meter=node("progress");meter.max=max;meter.value=Math.min(max,value);meter.setAttribute("aria-label",name);track.append(meter);}
   };
   bar("学習データ",m?.eligible_settled,warmup);bar("採点済み",paired,gateMin);bar("開催日数",days,dayMin);
   let headline="判断材料がまだ記録されていません。";
   if(m){
      if(active)headline="現役："+modelResearchLabel(active)+"。候補とは別に成績を確認します。";
      else if(!ready)headline="まだ候補を採用しません。まず学習できる確定データを集めます。";
      else if(!num(paired)||paired<gateMin||!num(days)||days<dayMin)headline="まだ候補を採用しません。発走前予想の採点件数か開催日数が足りません。";
      else headline="候補は件数条件に到達。採用には、精度の改善が偶然でない証拠も必要です。";
   }
   verdict.append(node("p",headline));
   if(m?.candidate_model)desc(verdict,"候補："+modelResearchLabel(m.candidate_model));
   const comparison=e?.comparisons?.active;
   for(const k of ["log_loss","brier"]){
     const v=comparison?.[k]?.delta;
     if(num(v))desc(verdict,metricText(k)+"："+(v>0?"現役より悪い":v<0?"現役より良い":"現役と同値")+"（差 "+dec(v)+"、小さいほど良い）");
   }
   if(num(paired))desc(verdict,"次の目安：採点あと"+Math.max(0,gateMin-paired)+"件"+(num(days)?"・開催あと"+Math.max(0,dayMin-days)+"日":"")+"。到達だけでは採用されません。");
 }
 const original=Array.from(notes.childNodes);notes.replaceChildren();studyRecap(notes);
 const historic=node("details",null,"section");historic.append(node("summary","従来の詳しい実験・全仮説"),...original);notes.append(historic);
 const recent=group(panel,"直近に記録した仕事"), events=[];
 for(const x of array(o.capture_statuses))events.push({at:x.captured_utc,what:(status[x.status]||clean(x.status))+"："+clean(x.race_id)});
 for(const x of array(o.incidents))events.push({at:x.captured_utc||x.at,what:"要確認："+clean(x.race_id)+"・"+clean(x.stage)});
 events.sort((a,b)=>Date.parse(b.at)-Date.parse(a.at));
 const unique=new Set(), entries=[];
 for(const x of events){if(unique.has(x.what))continue;unique.add(x.what);entries.push([when(x.at),x.what]);if(entries.length===5)break;}
 if(entries.length)table(recent,["記録時刻","内容"],entries);else desc(recent,"この配信に仕事の記録はありません。");
 function update(){
   const at=now(), list=races.filter(r=>isUpcoming(r,at)&&r.status!=="unconfirmed"&&!r.pre_race_valid).map(r=>({r,window:array(r.pre_race_snapshot_window).map(Date.parse)})).filter(x=>x.window.length===2&&x.window.every(Number.isFinite)&&x.window[1]>=at).sort((a,b)=>a.window[0]-b.window[0]);
   const active=list.filter(x=>x.window[0]<=at), future=list.find(x=>x.window[0]>at);
   const today=day(new Date(at));
   const pending=races.filter(r=>day(getStart(r))===today&&r.status!=="unconfirmed"&&r.status!=="cancelled"&&!hasOfficialResult(r)&&Date.parse(getStart(r))+1800000<=at).length;
   stage.textContent=active.length?"出馬表を取りに行ける時間":pending?"公式結果の記録待ち":future?"次の取得時間を待機":"次の開催・更新を待機";
   next.textContent=active.length?active.length+"レースが取得時間内。次は "+raceLabel(active[0].r)+" の記録を確認します。":future?"次の取得開始目安 "+hhmm(future.window[0])+" JST · "+raceLabel(future.r):pending?"取得予定時刻を過ぎ、未記録の結果が"+pending+"件あります。":"この画面に次の取得時刻はありません。";
   rec.textContent="番組と配信記録から見た状態です。実行中かどうかは未確認。最終更新："+when(data.generated_at||data.generated_utc);
 }
 update();
 setInterval(()=>{if(location.hash==="#friday")update();},30000);
 window.addEventListener("hashchange",()=>{if(location.hash==="#friday")update();});
}

live();calendar();returns();brain();study();ops();friday();kairiRecap(read("kairi"));
const aliases={calendar:"live",predictions:"live",performance:"returns",analysis:"returns",settlements:"returns"};
const buttons=Array.from($("navigation").querySelectorAll("button"));
const trainingModes=["friday","brain","study","kairi"];
function activate(focus=false) {
 const raw=location.hash.slice(1), hash=aliases[raw]||raw;
 const archive=hash==="archive", opsPanel=hash==="ops";
 const training=trainingModes.includes(hash);
 const id=training?"friday":buttons.some(b=>b.id==="tab-"+hash)?hash:"live";
 $("archive").hidden=!archive;
 $("dashboard").hidden=archive;
 $("panel-ops").hidden=!opsPanel;
 if(opsPanel)$("ops-link").setAttribute("aria-current","page");else $("ops-link").removeAttribute("aria-current");
 for(const b of buttons) {
   const on=!opsPanel&&b.id==="tab-"+id;
   b.setAttribute("aria-selected",String(on));b.tabIndex=(on||opsPanel&&b.id==="tab-live")?0:-1;
   $(b.getAttribute("aria-controls")).hidden=!on;
   if(on&&focus)b.focus();
 }
 $("panel-friday").querySelector(".body").hidden=training&&hash!=="friday";
 $("panel-friday").querySelector(".friday-sections").hidden=hash==="kairi";
 for(const a of $("panel-friday").querySelectorAll(".lab-rooms a")){
   if(a.hash===(hash==="kairi"?"#kairi":"#friday"))a.setAttribute("aria-current","page");else a.removeAttribute("aria-current");
 }
 for(const mode of ["brain","study","kairi"])$("panel-"+mode).hidden=hash!==mode;
 for(const a of $("panel-friday").querySelectorAll(".friday-sections a")){
   const on=a.hash==="#"+(training?hash:"friday");
   if(on)a.setAttribute("aria-current","page");else a.removeAttribute("aria-current");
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
const source=$("source");
source.append(node("strong","データ最終更新 "+when(data.generated_at||data.generated_utc)));
source.append(node("small","表示元 "+clean(data.source_commit).slice(0,12)));
const updateLink=$("dash-refresh"), updateStatus=$("refresh-status");
const updateKey="keiba.dashboard.refresh.v1";
const stamp=data.generated_at||data.generated_utc;
const routes=["live","returns","friday","brain","study","kairi","ops","archive"];
const view=()=>{const raw=location.hash.slice(1);return routes.includes(raw)?raw:(aliases[raw]||"live");};
const showRefresh=text=>{updateStatus.hidden=false;updateStatus.textContent=text;};
if(updateLink&&updateStatus){
 const target=new URL(location.href);
 const monitor=$("ops-document")?.getAttribute("href");
 const privateApp=typeof monitor==="string"&&/^https:\/\/script\.google\.com\/macros\/s\/[\w-]+\/exec(?:[?#]|$)/.test(monitor)
   ?new URL(monitor):null;
 if(privateApp){privateApp.search="";updateLink.target="_top";}
 function href(){
   const url=new URL((privateApp||target).href);
   url.searchParams.set("refresh",String(Date.now()));
   url.hash=view();
   return url.href;
 }
 updateLink.href=href();
 updateLink.hidden=false;
 updateLink.addEventListener("click",()=>{
   updateLink.href=href();
   try{sessionStorage.setItem(updateKey,JSON.stringify({view:view(),stamp,at:Date.now()}));}catch{}
   showRefresh("最新の配信を確認中…");
 });
 window.addEventListener("hashchange",()=>{updateLink.href=href();});
 try{
   const prior=JSON.parse(sessionStorage.getItem(updateKey)||"null");
   sessionStorage.removeItem(updateKey);
   if(prior&&Date.now()-prior.at>=0&&Date.now()-prior.at<180000&&routes.includes(prior.view)){
     if(!location.hash)history.replaceState(null,"","#"+prior.view);
     const diff=Date.parse(stamp)-Date.parse(prior.stamp);
     showRefresh(diff>0?"最新データに更新しました。":diff===0?"新しい配信はありません。":diff<0?"現在は前の配信を表示しています。":"配信時刻を確認できませんでした。");
   }
 }catch{}
}
window.addEventListener("hashchange",()=>{activate();window.scrollTo(0,0);});
activate();$("navigation").hidden=false;
};
try {tryLoad();} catch (err) {console.error("Dashboard display failed; fallback retained",err); }
})();
