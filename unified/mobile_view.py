"""Presentation-only mobile enhancement. No model or ledger access."""

CSS = r"""

:root{color-scheme:light;--ink:#172a24;--green:#14563d;--muted:#52665c;--line:#d9e5de;--surface:#fff;--bg:#f3f7f4}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.65 system-ui,-apple-system,sans-serif}
main{max-width:1100px;margin:auto;padding:20px 16px 100px}
h1{font-size:clamp(1.5rem,5vw,2.25rem);line-height:1.3;margin:0 0 12px;color:var(--green)}
h2{font-size:1.25rem;color:var(--green);margin:32px 0 12px;scroll-margin-top:16px}
p{overflow-wrap:anywhere;color:var(--muted);margin:8px 0 16px}
a{color:var(--green);text-underline-offset:3px}
.scroll{overflow-x:auto;background:white;border:1px solid var(--line);border-radius:12px;margin:12px 0 20px}
table{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums}
th,td,td:last-child{min-width:0;padding:12px;text-align:left;border-bottom:1px solid var(--line);overflow-wrap:anywhere}
th{position:static;background:#e7f0ea;color:var(--green);font-size:.85rem}
tr:last-child td{border-bottom:0}
.mobile-nav{position:fixed;bottom:0;left:0;right:0;z-index:10;display:flex;justify-content:center;background:#fff;border-top:1px solid var(--line);padding:8px 4px calc(8px + env(safe-area-inset-bottom));box-shadow:0 -4px 18px #17352a0d}
.mobile-nav a{flex:1;max-width:180px;min-height:44px;display:grid;place-items:center;text-align:center;text-decoration:none;font-size:.9rem;font-weight:700;border-radius:8px}
.mobile-nav a:hover,.mobile-nav a:focus-visible{background:#e6f1e9}
.research-banner,.race-card,.filter-panel,.table-filter{background:white;border:1px solid var(--line);border-radius:14px;padding:14px;margin:12px 0}
.research-banner{border-left:4px solid var(--green);color:var(--muted);font-size:.9rem}
.filter-panel,.table-filter{display:flex;gap:10px;flex-wrap:wrap}
.filter-panel label,.table-filter label{display:flex;flex-direction:column;gap:4px;flex:1 1 120px;font-size:.83rem;font-weight:700;color:var(--muted)}
select{width:100%;min-height:44px;border:1px solid #a5b9ad;border-radius:8px;padding:8px;background:white;color:var(--ink);font:inherit}
.race-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,310px),1fr));gap:12px}
.race-card{margin:0;min-width:0}
.race-card h3{margin:0;font-size:1.1rem;color:var(--green)}
.race-meta{margin:4px 0 12px;font-size:.85rem;color:var(--muted)}
.mark-list{list-style:none;margin:8px 0;padding:0}
.mark-list li{display:flex;align-items:baseline;gap:10px;padding:7px 0;border-bottom:1px solid var(--line);overflow-wrap:anywhere}
.mark-symbol{font-size:1.25rem;font-weight:800;color:var(--green);min-width:1.4rem}
.mark-name{flex:1;min-width:0}
.mark-prob{font-variant-numeric:tabular-nums;font-weight:700;white-space:nowrap}
details{margin:10px 0;border-top:1px solid var(--line);padding:8px 0}
summary{cursor:pointer;min-height:44px;padding:8px 0;color:var(--green);font-weight:700}
.allocation-list{padding-left:1.25rem;font-size:.9rem}
.allocation-list li{margin:5px 0}
.model-label{font-size:.78rem;color:var(--muted);overflow-wrap:anywhere}
.result-count{font-size:.88rem;color:var(--muted)}
[data-profit="negative"]{color:#a32629;font-weight:700}
[data-profit="positive"]{color:#14563d;font-weight:700}
.profit-meter{display:block;height:6px;margin:5px 0;background:#e5ebe6;border-radius:6px;overflow:hidden;min-width:35px}.profit-meter i{display:block;height:100%;background:#14563d;border-radius:6px}[data-profit="negative"] .profit-meter i{background:#a32629}
[hidden]{display:none!important}
@media(max-width:720px){
 main{padding:16px 12px 100px}
 .scroll.mobile-table{overflow:visible;border:0;background:transparent}
 .mobile-table table,.mobile-table tbody{display:block}
 .mobile-table tr{display:block;background:white;border:1px solid var(--line);border-radius:12px;padding:10px;margin:0 0 10px}
 .mobile-table tr:first-child{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);padding:0;border:0;margin:0}
 .mobile-table td,.mobile-table td:last-child{display:grid;grid-template-columns:minmax(90px,36%) minmax(0,1fr);gap:8px;min-width:0;padding:7px 4px;font-size:.9rem}
 .mobile-table td::before{content:attr(data-label);font-size:.78rem;color:var(--muted);font-weight:700}
 .filter-panel label{flex-basis:42%}
}
@media(prefers-reduced-motion:reduce){*{scroll-behavior:auto!important}}

"""

SCRIPT = r"""
(function enhance(){
  "use strict";
  const main=document.querySelector("main");
  if(!main)return;
  const tips=document.title.includes("予想カード");
  const el=(tag,cls,txt)=>{const e=document.createElement(tag);if(cls)e.className=cls;if(txt!==undefined)e.textContent=txt;return e;};
  const headings=[...main.querySelectorAll("h2")];
  const ids=[["当日・今後の予想","predictions"],["1万円枠・戦略別効率","performance"],["配分分析","analysis"],["固定100円版","fixed"],["直近の精算","settlements"],["公式番組","coverage"],["シャドー比較","models"],["事前封印","live-scores"],["自律学習","live-scores"],["事後の定量診断研究","study"],["障害","incidents"]];
  headings.forEach(h=>{const hit=ids.find(([prefix])=>h.textContent.startsWith(prefix));if(hit)h.id=hit[1]});
  const nav=el("nav","mobile-nav");nav.setAttribute("aria-label","研究メニュー");
  const links=tips?[["予想","#predictions"],["成績","#performance"],["配分分析","#analysis"],["研究","#study"],["精算","#settlements"],["稼働状況","unified_monitor.html"]]:[["予想","unified_tips_roi.html#predictions"],["成績","unified_tips_roi.html#performance"],["配分分析","unified_tips_roi.html#analysis"],["研究","#study"],["稼働状況","#top"]];
  main.id="top";
  for(const [name,url] of links){const a=el("a",null,name);a.href=url;nav.append(a)}
  document.body.append(nav);
  const banner=el("aside","research-banner",tips?"研究専用・実購入なし｜学習前の一様確率は予測優位性を示しません。表示は最後に公開された記録です。":"研究専用｜表示は最後に公開された記録です。取得・学習・障害を確認できます。");
  main.querySelector("h1")?.after(banner);
  const tables=[...main.querySelectorAll(".scroll")];
  for(const wrap of tables){
    const rows=[...wrap.querySelectorAll("tr")];
    const labels=[...(rows[0]?.querySelectorAll("th")||[])].map(x=>x.textContent.trim());
    if(!labels.length)continue;
    for(const row of rows.slice(1)){
      [...row.querySelectorAll("td")].forEach((td,i)=>{
        td.dataset.label=labels[i]||"";
        if(/^(純?損益)$/.test(labels[i]||"")){
          const n=Number(td.textContent.replace(/[,¥円\s]/g,""));
          if(Number.isFinite(n)&&n!==0)td.dataset.profit=n<0?"negative":"positive";
        }
      });
    }
    const profits=[...wrap.querySelectorAll("[data-profit]")];
    const numbers=profits.map(td=>Math.abs(Number(td.textContent.replace(/[,¥円\s]/g,""))));
    const peak=Math.max(0,...numbers);
    if(peak>0)profits.forEach((td,i)=>{const meter=el("span","profit-meter"),bar=el("i");meter.setAttribute("aria-hidden","true");bar.style.width=(numbers[i]/peak*100)+"%";meter.append(bar);td.append(meter)});
    wrap.classList.add("mobile-table");
  }
  function select(panel,label,values){
    const wrapper=el("label",null,label),s=el("select");
    const all=el("option",null,"すべて");all.value="";s.append(all);
    for(const value of [...new Set(values)].filter(Boolean).sort((a,b)=>a.localeCompare(b,"ja",{numeric:true}))){const o=el("option",null,value);o.value=value;s.append(o)}
    wrapper.append(s);panel.append(wrapper);return s;
  }
  if(tips&&tables[0]){
    const original=tables[0], groups=new Map();
    for(const row of [...original.querySelectorAll("tr")].slice(1)){
      const cells=[...row.querySelectorAll("td")].map(x=>x.textContent.trim());
      if(cells.length!==6)continue;
      const [when,race,status,model,marks,detail]=cells;
      const key=when+"\u0000"+race;
      if(!groups.has(key))groups.set(key,{when,race,entries:[]});
      groups.get(key).entries.push({status,model,marks,detail});
    }
    if(groups.size){
      const panel=el("div","filter-panel"),grid=el("div","race-grid"),count=el("p","result-count");
      count.setAttribute("aria-live","polite");
      const cards=[];
      for(const group of groups.values()){
        const [domain,venue]=group.race.split(" ");
        const number=group.race.split("/").pop().trim(),day=group.when.split(" ")[0];
        const card=el("article","race-card");
        const venueNames={"01":"札幌","02":"函館","03":"福島","04":"新潟","05":"東京","06":"中山","07":"中京","08":"京都","09":"阪神","10":"小倉"};
        const readable=domain==="JRA"&&venueNames[venue]?"JRA "+venueNames[venue]+" "+number:group.race;
        card.append(el("h3",null,readable),el("p","race-meta",group.when+" JST · "+[...new Set(group.entries.map(x=>x.status))].join(" / ")));
        const modelGroups=new Map();
        for(const item of group.entries){
          const name=item.model.split(" / ")[0];
          if(!modelGroups.has(name))modelGroups.set(name,[]);
          modelGroups.get(name).push(item);
        }
        for(const [name,entries] of modelGroups){
          const entry=entries.find(x=>x.marks!=="―");
          if(!entry){card.append(el("p",null,"予測記録なし"));continue}
          card.append(el("p","model-label",name));
          const list=el("ul","mark-list");
          for(const part of entry.marks.split(" / ")){
            const m=part.match(/^([◎○▲△★])\s*(.*?)\s+(\d+(?:\.\d+)?%)$/);
            const li=el("li");
            if(m)li.append(el("span","mark-symbol",m[1]),el("span","mark-name",m[2]),el("span","mark-prob",m[3]));
            else li.textContent=part;
            list.append(li);
          }
          card.append(list);
          const d=el("details");d.append(el("summary",null,"仮想配分・記録の詳細"));
          for(const item of entries){
            const section=el("div");section.append(el("strong",null,item.model.split(" / ").slice(1).join(" / ")||item.model));
            const details=el("ul","allocation-list");
            for(const part of item.detail.split(" / "))details.append(el("li",null,part));
            section.append(el("p","model-label",item.status),details);d.append(section);
          }
          card.append(d);
        }
        cards.push({card,domain,venue,number,day,recorded:group.entries.some(x=>x.marks!=="―")?"予測あり":"予測なし"});
        grid.append(card);
      }
      const date=select(panel,"開催日",cards.map(x=>x.day)),domain=select(panel,"区分",cards.map(x=>x.domain)),venue=select(panel,"場コード",cards.map(x=>x.venue)),race=select(panel,"レース",cards.map(x=>x.number)),status=select(panel,"記録",cards.map(x=>x.recorded));
      const today=new Intl.DateTimeFormat("en-CA",{timeZone:"Asia/Tokyo",month:"2-digit",day:"2-digit"}).formatToParts(new Date());
      const mm=today.find(x=>x.type==="month")?.value,dd=today.find(x=>x.type==="day")?.value;
      if(cards.some(x=>x.day===mm+"-"+dd))date.value=mm+"-"+dd;
      function filter(){let n=0;for(const x of cards){const visible=(!date.value||x.day===date.value)&&(!domain.value||x.domain===domain.value)&&(!venue.value||x.venue===venue.value)&&(!race.value||x.number===race.value)&&(!status.value||x.recorded===status.value);x.card.hidden=!visible;if(visible)n++}count.textContent=n+" レース表示"+(n?"":" — 条件を変更してください");}
      panel.addEventListener("change",filter);filter();
      const raw=el("details");raw.append(el("summary",null,"元の一覧（全記録）"));
      original.before(panel,count,grid,raw);raw.append(original);
    }
  }
  for(const wrap of tables.slice(tips?1:0)){
    const rows=[...wrap.querySelectorAll("tr")];
    const labels=[...(rows[0]?.querySelectorAll("th")||[])].map(x=>x.textContent.trim());
    const indexes=["区分","モデル","戦略","確信度"].map(x=>labels.indexOf(x)).filter(i=>i>=0);
    if(!tips||rows.length<9||!indexes.length)continue;
    const data=rows.slice(1).map(row=>({row,values:[...row.querySelectorAll("td")].map(x=>x.textContent.trim())}));
    const panel=el("div","table-filter");
    const controls=indexes.map(i=>({i,s:select(panel,labels[i],data.map(x=>x.values[i]))}));
    for(const {i,s} of controls){if(labels[i]==="区分"&&data.some(x=>x.values[i]==="TOTAL"))s.value="TOTAL";if(labels[i]==="モデル"&&data.some(x=>x.values[i]==="baseline"))s.value="baseline";}
    const apply=()=>{for(const x of data)x.row.hidden=!controls.every(({i,s})=>!s.value||s.value===x.values[i])};
    panel.addEventListener("change",apply);apply();
    wrap.before(panel);
  }
})();
"""


def enhance(page: str) -> str:
    """Embed standalone CSS/JS; original data and no-JS table remain available."""
    if page.count("<main>") != 1 or page.count("</main></html>") != 1:
        raise ValueError("Unexpected dashboard document structure")
    return (page.replace("<main>", "<style id=\"mobile-research-style\">" + CSS + "</style><main>", 1)
            .replace("</main></html>", "</main><script id=\"mobile-research-script\">" + SCRIPT + "</script></html>", 1))


def enhance_paper(page: str, payload: dict) -> str:
    """Upgrade only the paper dashboard; keep the operational monitor unchanged."""
    from .dashboard_app import enhance as enhance_dashboard
    return enhance_dashboard(page, payload)
