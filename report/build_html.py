import json
from data import *; from features import F
D={"periods":PERIODS,"is":IS,"prices":PRICES,"features":F,"offer":83,"mcap":YAHOO["시가총액(USD)"],"close":PRICES[-1][2],"ttm":35282,"q3":17000}
html=r'''<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Anthropic(ANT) IPO · Claude 2026 인터랙티브 리포트</title>
<style>
:root{--ink:#111;--bg:#FFFDF5;--y:#FFD23F;--p:#FF6B9D;--c:#4CC9F0;--l:#B8F35A;--v:#A78BFA;--o:#FF9F43}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font-family:"Malgun Gothic","Apple SD Gothic Neo","Noto Sans KR",Arial,sans-serif}
.wrap{max-width:1180px;margin:0 auto;padding:24px 18px 60px}
.nb{background:#fff;border:3px solid var(--ink);box-shadow:6px 6px 0 var(--ink);padding:18px;margin-bottom:22px}
h1{font-size:30px;margin:0 0 6px}h2{margin:0 0 12px;font-size:22px}.muted{color:#444;font-size:13px}
.tabs{display:flex;flex-wrap:wrap;gap:10px;margin:18px 0}
.tab{border:3px solid var(--ink);background:#fff;padding:10px 16px;font-weight:700;cursor:pointer;box-shadow:4px 4px 0 var(--ink);font-size:15px}
.tab[aria-selected=true]{background:var(--y);transform:translate(2px,2px);box-shadow:2px 2px 0 var(--ink)}
.tab:focus-visible,button:focus-visible,select:focus-visible,input:focus-visible{outline:3px solid var(--c);outline-offset:2px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:18px}
.kpi{border:3px solid var(--ink);box-shadow:6px 6px 0 var(--ink);padding:16px}.kpi b{display:block;font-size:30px}.kpi span{font-size:14px}
.btn{border:3px solid var(--ink);background:#fff;padding:8px 12px;font-weight:700;cursor:pointer;box-shadow:3px 3px 0 var(--ink);font-size:14px}
.btn.on{background:var(--p)}
svg text{font-family:inherit}.tip{position:fixed;pointer-events:none;background:#fff;border:3px solid var(--ink);box-shadow:4px 4px 0 var(--ink);padding:6px 10px;font-weight:700;font-size:13px;display:none}
table{border-collapse:collapse;width:100%;font-size:14px}th,td{border:2px solid var(--ink);padding:6px 8px;text-align:left}th{background:var(--y)}
.chip{display:inline-block;border:2px solid var(--ink);padding:1px 7px;font-size:12px;font-weight:700}
label{font-weight:700}input[type=range]{width:100%;accent-color:#111}select,input[type=search]{border:3px solid var(--ink);padding:8px;font-size:14px;font-family:inherit}
.row{display:flex;gap:12px;flex-wrap:wrap;align-items:center;margin-bottom:12px}
.panel[hidden]{display:none}
</style></head><body><div class="wrap">
<div class="nb" style="background:var(--y)"><h1>Anthropic(ANT) 상장 분석 · Claude 2026</h1>
<div>기준일 2026-12-25 (미국 휴장, 12/24 종가) · 재무: SEC 424B4 요약 손익표(USD 백만) · 주가: Yahoo Finance · 기능: Anthropic 뉴스룸 + claude.com changelog</div>
<div class="muted">교육용 분석이며 투자 권유가 아닙니다.</div></div>
<div class="tabs" role="tablist">
<button class="tab" role="tab" aria-selected="true" data-t="sum">요약</button><button class="tab" role="tab" aria-selected="false" data-t="fin">재무</button>
<button class="tab" role="tab" aria-selected="false" data-t="px">주가</button><button class="tab" role="tab" aria-selected="false" data-t="feat">2026 기능</button>
<button class="tab" role="tab" aria-selected="false" data-t="val">밸류 계산기</button><button class="tab" role="tab" aria-selected="false" data-t="dia">다이어그램</button></div>

<section class="panel" id="sum"><div class="grid">
<div class="kpi" style="background:var(--y)"><b>$33.2B</b><span>2026년 1~9월 매출 · 전년 동기 대비 +1,206%</span></div>
<div class="kpi" style="background:var(--l)"><b>+12%</b><span>9M 조정영업이익률 (GAAP -4%)</span></div>
<div class="kpi" style="background:var(--p)"><b>-$104.0B</b><span>9M 순손실 · 90.7%가 공정가치 변동(비현금)</span></div>
<div class="kpi" style="background:var(--c)"><b>$157.05</b><span>12/24 종가 · 공모가 $83 대비 +89.2%</span></div>
<div class="kpi" style="background:var(--v)"><b>129건</b><span>2026년 주요·핵심 기능 (모델 발표 13회·17개)</span></div>
<div class="kpi" style="background:var(--o)"><b>$93.5B</b><span>공모 총액(추가배정 옵션 전량 포함)</span></div></div></section>

<section class="panel" id="fin" hidden><div class="nb"><h2>재무 지표 전환</h2>
<div class="row" id="finBtns"></div><svg id="finChart" viewBox="0 0 900 380" width="100%" role="img" aria-label="재무 차트"></svg>
<div class="muted" id="finNote"></div></div></section>

<section class="panel" id="px" hidden><div class="nb"><h2>상장 후 종가 (공모가 $83 점선)</h2>
<svg id="pxChart" viewBox="0 0 900 360" width="100%" role="img" aria-label="주가 차트"></svg><div class="muted">점에 마우스를 올리면 날짜·시가·종가·공모가 대비 수익률이 보입니다.</div></div></section>

<section class="panel" id="feat" hidden><div class="nb"><h2>2026 기능 데이터베이스</h2>
<div class="row"><select id="fCat" aria-label="분류"></select><select id="fMon" aria-label="월"></select><select id="fSt" aria-label="단계"></select>
<input type="search" id="fQ" placeholder="검색 (예: Code, Opus, 보안)" aria-label="검색"><span id="fCnt" class="chip" style="background:var(--l)"></span></div>
<svg id="monChart" viewBox="0 0 900 170" width="100%" role="img" aria-label="월별 건수"></svg>
<div style="max-height:460px;overflow:auto;margin-top:10px"><table><thead><tr><th>날짜</th><th>분류</th><th>기능·발표</th><th>단계</th><th>출처</th></tr></thead><tbody id="fBody"></tbody></table></div>
<div class="muted">changelog 공개 범위는 2026-04-23부터이며, 1~4월은 Anthropic 뉴스룸 발표로 보완했습니다(N=뉴스룸, C=changelog).</div></div></section>

<section class="panel" id="val" hidden><div class="nb"><h2>밸류에이션 계산기</h2>
<label for="pS">주가: <span id="pV"></span></label><input type="range" id="pS" min="60" max="200" step="0.01">
<div class="row" style="margin-top:12px"><label for="bS">매출 기준</label><select id="bS"><option value="ttm">TTM 매출 $35.3B</option><option value="q3">3분기 매출×4 $68.0B (단순 연환산)</option></select></div>
<div class="grid" id="valOut"></div>
<div class="muted">주식 수 가정: Yahoo 시가총액 ÷ 12/24 종가로 역산한 약 133.7억 주(전체 클래스 포함 추정, 원문 미대조). 실제 희석주식수와 다를 수 있습니다.</div></div></section>

<section class="panel" id="dia" hidden><div class="nb"><h2>기능이 매출이 되는 구조 (분석자 해석)</h2>
<svg viewBox="0 0 900 430" width="100%" role="img" aria-label="플라이휠 다이어그램" id="fly"></svg>
<div class="muted">각 상자의 숫자는 SEC 424B4 공시값, 화살표 연결은 분석자의 해석입니다.</div></div></section>
<div class="tip" id="tip"></div></div>
<script>
const D=__DATA__;
const $=s=>document.querySelector(s), fmt=n=>n.toLocaleString("en-US");
document.querySelectorAll(".tab").forEach(b=>b.onclick=()=>{document.querySelectorAll(".tab").forEach(x=>x.setAttribute("aria-selected",x===b));
 document.querySelectorAll(".panel").forEach(p=>p.hidden=p.id!==b.dataset.t);});
const tip=$("#tip");function showTip(e,h){tip.innerHTML=h;tip.style.display="block";tip.style.left=(e.clientX+14)+"px";tip.style.top=(e.clientY+14)+"px";}function hideTip(){tip.style.display="none";}
const NS="http://www.w3.org/2000/svg";function el(t,a,p){const e=document.createElementNS(NS,t);for(const k in a)e.setAttribute(k,a[k]);p&&p.appendChild(e);return e;}
// 재무
const views={"매출":{keys:["매출(Revenue)"],c:["#FF6B9D"],note:"FY2023 41 → FY2025 4,585 → 9M2026 33,242 (USD mm)"},
 "매출 vs 컴퓨트":{keys:["매출(Revenue)","컴퓨트·인프라"],c:["#FF6B9D","#4CC9F0"],note:"9M2026에 처음으로 매출이 컴퓨트·인프라 비용을 넘어섬(+14,434)"},
 "영업손실 vs 조정영업이익":{keys:["영업손실","조정영업이익(Non-GAAP)"],c:["#FF9F43","#B8F35A"],note:"조정영업이익(회사 기준 Non-GAAP)은 9M2026에 4,081로 흑자 전환"},
 "순손실 분해":{keys:["영업손실","전환사채·파생·SAFE 공정가치 변동","순손실"],c:["#FF9F43","#A78BFA","#111111"],note:"순손실의 대부분은 공정가치 변동(비현금)"}};
function drawFin(name){const v=views[name],svg=$("#finChart");svg.innerHTML="";const W=900,H=380,L=70,B=330,T=20;
 const vals=v.keys.flatMap(k=>D.is[k]);const mx=Math.max(0,...vals),mn=Math.min(0,...vals);const y=x=>T+(mx-x)/(mx-mn||1)*(B-T);
 el("line",{x1:L,x2:W-10,y1:y(0),y2:y(0),stroke:"#111","stroke-width":3},svg);
 for(let i=0;i<=4;i++){const val=mn+(mx-mn)*i/4;el("text",{x:L-8,y:y(val)+4,"text-anchor":"end","font-size":12},svg).textContent=fmt(Math.round(val));}
 const gw=(W-L-20)/D.periods.length,bw=(gw-24)/v.keys.length;
 D.periods.forEach((p,i)=>{el("text",{x:L+gw*i+gw/2,y:B+30,"text-anchor":"middle","font-size":14,"font-weight":700},svg).textContent=p;
  v.keys.forEach((k,j)=>{const val=D.is[k][i];const r=el("rect",{x:L+gw*i+12+bw*j,y:Math.min(y(val),y(0)),width:bw-4,height:Math.max(2,Math.abs(y(val)-y(0))),fill:v.c[j],stroke:"#111","stroke-width":2.5},svg);
   r.onmousemove=e=>showTip(e,`${p} · ${k}<br>${fmt(val)} (USD mm)`);r.onmouseleave=hideTip;});});
 v.keys.forEach((k,j)=>{el("rect",{x:L+j*260,y:2,width:14,height:14,fill:v.c[j],stroke:"#111"},svg);el("text",{x:L+20+j*260,y:14,"font-size":13,"font-weight":700},svg).textContent=k;});
 $("#finNote").textContent=v.note+" · 출처: SEC 424B4 요약 손익표";
 document.querySelectorAll("#finBtns .btn").forEach(b=>b.classList.toggle("on",b.textContent===name));}
Object.keys(views).forEach(n=>{const b=document.createElement("button");b.className="btn";b.textContent=n;b.onclick=()=>drawFin(n);$("#finBtns").appendChild(b);});drawFin("매출");
// 주가
(function(){const svg=$("#pxChart"),W=900,H=360,L=50,B=310,T=20,ps=D.prices,mx=140,mn=60;const x=i=>L+i*(W-L-20)/(ps.length-1),y=v=>T+(mx-v)/(mx-mn)*(B-T);
 for(let v=60;v<=140;v+=20){el("line",{x1:L,x2:W-20,y1:y(v),y2:y(v),stroke:"#ddd"},svg);el("text",{x:L-6,y:y(v)+4,"text-anchor":"end","font-size":12},svg).textContent=v;}
 el("line",{x1:L,x2:W-20,y1:y(D.offer),y2:y(D.offer),stroke:"#111","stroke-width":3,"stroke-dasharray":"8 6"},svg);
 el("polyline",{points:ps.map((p,i)=>x(i)+","+y(p[2])).join(" "),fill:"none",stroke:"#FF6B9D","stroke-width":5},svg);
 ps.forEach((p,i)=>{const r=el("rect",{x:x(i)-7,y:y(p[2])-7,width:14,height:14,fill:"#fff",stroke:"#111","stroke-width":3},svg);
  r.onmousemove=e=>showTip(e,`${p[0]}<br>시가 $${p[1]} · 종가 $${p[2]}<br>공모가 대비 ${((p[2]/D.offer-1)*100).toFixed(1)}%`);r.onmouseleave=hideTip;
  if(i%3===0||i===ps.length-1)el("text",{x:x(i),y:B+24,"text-anchor":"middle","font-size":12},svg).textContent=p[0].slice(5);});})();
// 기능
const cats=["전체",...new Set(D.features.map(f=>f[1]))],mons=["전체",...new Set(D.features.map(f=>f[0].slice(0,7)))],sts=["전체",...new Set(D.features.map(f=>f[3]))];
[["#fCat",cats],["#fMon",mons],["#fSt",sts]].forEach(([s,a])=>a.forEach(v=>{const o=document.createElement("option");o.textContent=v;$(s).appendChild(o);}));
const colr={"모델":"#FF6B9D","Claude 앱":"#FFD23F","플랫폼·API":"#4CC9F0","Claude Code·개발":"#B8F35A","보안":"#FF9F43","산업 솔루션":"#A78BFA"};
function renderF(){const c=$("#fCat").value,m=$("#fMon").value,st=$("#fSt").value,q=$("#fQ").value.trim().toLowerCase();
 const rows=D.features.filter(f=>(c==="전체"||f[1]===c)&&(m==="전체"||f[0].startsWith(m))&&(st==="전체"||f[3]===st)&&(!q||(f[2]+f[1]).toLowerCase().includes(q)));
 $("#fBody").innerHTML=rows.map(f=>`<tr><td>${f[0]}</td><td><span class="chip" style="background:${colr[f[1]]||"#fff"}">${f[1]}</span></td><td>${f[2]}</td><td>${f[3]}</td><td>${f[4]}</td></tr>`).join("");
 $("#fCnt").textContent=rows.length+"건";
 const svg=$("#monChart");svg.innerHTML="";const ms=mons.slice(1),cnt=ms.map(mm=>rows.filter(f=>f[0].startsWith(mm)).length),mx=Math.max(1,...cnt),bw=860/ms.length;
 ms.forEach((mm,i)=>{const h=cnt[i]/mx*120;el("rect",{x:20+i*bw+6,y:140-h,width:bw-12,height:h,fill:"#FFD23F",stroke:"#111","stroke-width":2.5},svg);
  el("text",{x:20+i*bw+bw/2,y:162,"text-anchor":"middle","font-size":12},svg).textContent=mm.slice(5)+"월";
  el("text",{x:20+i*bw+bw/2,y:134-h,"text-anchor":"middle","font-size":12,"font-weight":700},svg).textContent=cnt[i];});}
["#fCat","#fMon","#fSt"].forEach(s=>$(s).onchange=renderF);$("#fQ").oninput=renderF;renderF();
// 밸류
const SHARES=D.mcap/D.close;$("#pS").value=D.close;
function renderV(){const p=+$("#pS").value,base=$("#bS").value==="ttm"?D.ttm:D.q3*4;const mc=p*SHARES/1e9;$("#pV").textContent="$"+p.toFixed(2);
 const cards=[["시가총액",`$${(mc/1000).toFixed(2)}T`,"#FFD23F"],["매출 배수",`${(mc*1000/base).toFixed(1)}x`,"#FF6B9D"],["공모가 대비",`${((p/D.offer-1)*100).toFixed(1)}%`,"#B8F35A"],["Series H($965B) 대비",`${(mc/965).toFixed(2)}x`,"#4CC9F0"]];
 $("#valOut").innerHTML=cards.map(c=>`<div class="kpi" style="background:${c[2]}"><b>${c[1]}</b><span>${c[0]}</span></div>`).join("");}
$("#pS").oninput=renderV;$("#bS").onchange=renderV;renderV();
// 다이어그램
(function(){const svg=$("#fly"),cx=450,cy=215,rx=320,ry=160,n=[["프런티어 모델","연 13회 발표","#FFD23F"],["제품 표면 확장","Claude Code·Cowork·Tag","#FF6B9D"],["엔터프라이즈 도입","10만$+ 고객 11,900+","#4CC9F0"],["매출 성장","9M +1,206%","#B8F35A"],["컴퓨트 투자","9M $18.8B","#A78BFA"]];
 const P=n.map((_,i)=>{const a=-Math.PI/2+i*2*Math.PI/n.length;return[cx+rx*Math.cos(a),cy+ry*Math.sin(a)];});
 el("defs",{},svg).innerHTML='<marker id="ar" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#111"/></marker>';
 P.forEach((p,i)=>{const q=P[(i+1)%P.length],a=[p[0]+(q[0]-p[0])*.32,p[1]+(q[1]-p[1])*.32],b=[p[0]+(q[0]-p[0])*.68,p[1]+(q[1]-p[1])*.68];
  el("line",{x1:a[0],y1:a[1],x2:b[0],y2:b[1],stroke:"#111","stroke-width":5,"marker-end":"url(#ar)"},svg);});
 P.forEach((p,i)=>{el("rect",{x:p[0]-105+6,y:p[1]-38+6,width:210,height:76,fill:"#111"},svg);el("rect",{x:p[0]-105,y:p[1]-38,width:210,height:76,fill:n[i][2],stroke:"#111","stroke-width":3},svg);
  el("text",{x:p[0],y:p[1]-6,"text-anchor":"middle","font-size":17,"font-weight":800},svg).textContent=n[i][0];
  el("text",{x:p[0],y:p[1]+18,"text-anchor":"middle","font-size":13},svg).textContent=n[i][1];});
 el("text",{x:cx,y:cy+6,"text-anchor":"middle","font-size":15,"font-weight":800},svg).textContent="NRR 약 900%";})();
</script></body></html>'''
open("Anthropic_IPO_인터랙티브.html","w").write(html.replace("__DATA__",json.dumps(D,ensure_ascii=False)))
print("ok")
