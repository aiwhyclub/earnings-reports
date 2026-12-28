// 다이나믹 템플릿 렌더러: deck_spec.json의 layout 이름으로 슬라이드를 생성 (사용법: node render_deck.js [spec] [out])
const pptxgen=require("pptxgenjs"); const fs=require("fs");
const SK="/root/.claude/skills/synced/1af2151d-2441-4878-8415-21f542170842_0461832e-dcff-459c-ad83-2352904e50e9/pptx/scripts/apply_theme.js";
const spec=JSON.parse(fs.readFileSync(process.argv[2]||"deck_spec.json","utf8")); const OUT=process.argv[3]||"Anthropic_IPO_리포트.pptx";
const T=spec.theme; const col=c=>T[c]||c;
const THEME={name:"NeoBrutal",headFontFace:T.font,bodyFontFace:T.font,colors:{dk1:T.ink,lt1:"FFFFFF",dk2:"333333",lt2:T.bg,accent1:T.pink,accent2:T.yellow,accent3:T.cyan,accent4:T.lime,accent5:T.violet,accent6:T.orange,hlink:"1D4ED8",folHlink:"6D28D9"}};
const pres=new pptxgen(); pres.layout="LAYOUT_WIDE"; pres.theme={headFontFace:T.font,bodyFontFace:T.font}; pres.title=spec.meta.title;
const W=13.333, SH=0.09, LW=2.25;
pres.defineSlideMaster({title:"NB_COVER",background:{color:T.yellow},objects:[{text:{text:spec.meta.footer,options:{x:0.6,y:7.08,w:9,h:0.28,fontSize:9,color:"555555",margin:0}}}]});
pres.defineSlideMaster({title:"NB",background:{color:T.bg},objects:[
 {placeholder:{options:{name:"title",type:"title",x:0.6,y:0.35,w:12.1,h:0.85,fontSize:30,bold:true,color:T.ink,margin:0,valign:"middle",align:"left"},text:""}},
 {text:{text:spec.meta.footer,options:{x:0.6,y:7.08,w:9,h:0.28,fontSize:9,color:"555555",margin:0}}}],
 slideNumber:{x:12.1,y:7.06,w:0.6,h:0.3,fontSize:10,bold:true,color:T.ink,align:"right"}});
let n=0; const nm=()=>"nb"+(n++);
function box(s,x,y,w,h,fill,opt={}){ // 네오브루탈 박스: 검은 그림자 + 굵은 테두리
  s.addShape(pres.shapes.RECTANGLE,{x:x+SH,y:y+SH,w,h,fill:{color:T.ink},line:{color:T.ink,width:LW},objectName:nm()});
  s.addShape(pres.shapes.RECTANGLE,{x,y,w,h,fill:{color:col(fill)},line:{color:T.ink,width:LW},objectName:nm()});
  if(opt.text) s.addText(opt.text,{x:x+0.15,y:y+0.08,w:w-0.3,h:h-0.16,fontSize:opt.size||14,bold:!!opt.bold,color:opt.color||T.ink,valign:opt.valign||"middle",align:opt.align||"left",margin:0,isTextBox:true,fit:"shrink"});}
function tag(s,x,y,t,fill){box(s,x,y,Math.max(1.1,t.length*0.13+0.4),0.42,fill||"yellow",{text:t,size:12,bold:true,align:"center"});}
function src(s,t){ if(t) s.addText("출처: "+t,{x:0.6,y:6.72,w:12.1,h:0.3,fontSize:10,color:"444444",margin:0,isTextBox:true});}
function sub(s,t){ if(t) s.addText(t,{x:0.6,y:1.2,w:12.1,h:0.35,fontSize:14,bold:true,color:"555555",margin:0,isTextBox:true});}
const axis={catAxisLabelColor:T.ink,valAxisLabelColor:T.ink,catAxisLabelFontFace:"+mn-lt",valAxisLabelFontFace:"+mn-lt",catAxisLabelFontSize:12,valAxisLabelFontSize:11,
 catAxisLineColor:T.ink,valAxisLineColor:T.ink,catAxisLineSize:2,valAxisLineSize:2,valGridLine:{color:"DDDDDD",size:0.75},catGridLine:{style:"none"},
 legendFontFace:"+mn-lt",legendFontSize:12,legendColor:T.ink,dataLabelFontFace:"+mn-lt",dataLabelFontSize:11,dataLabelColor:T.ink,dataLabelFontBold:true};
function callouts(s,list,x0){ list.forEach((c,i)=>{const y=1.75+i*1.55; box(s,x0,y,3.3,1.3,["yellow","lime","cyan"][i%3]);
  s.addText([{text:c[1],options:{fontSize:28,bold:true,breakLine:true}},{text:c[0],options:{fontSize:13}}],{x:x0+0.2,y:y+0.1,w:2.9,h:1.1,color:T.ink,margin:0,valign:"middle",isTextBox:true});});}
const L={
 cover(s,d){ s.background={color:T.yellow};
  box(s,0.7,1.2,11.9,3.3,"FFFFFF");
  s.addText(d.title,{x:1.0,y:1.45,w:11.3,h:1.9,fontSize:40,bold:true,color:T.ink,margin:0,valign:"top",isTextBox:true});
  s.addText(d.subtitle,{x:1.0,y:3.45,w:11.3,h:0.9,fontSize:17,color:"333333",margin:0,isTextBox:true});
  tag(s,0.7,5.0,d.tag,"pink"); box(s,10.4,4.9,2.2,1.4,"cyan",{text:"ANT\nNASDAQ",size:20,bold:true,align:"center"});},
 kpis(s,d){ d.kpis.forEach((k,i)=>{const x=0.6+i*4.15; box(s,x,1.45,3.85,2.35,k.color);
   s.addText([{text:k.value,options:{fontSize:40,bold:true,breakLine:true}},{text:k.label,options:{fontSize:16,bold:true,breakLine:true}},{text:k.note,options:{fontSize:13}}],{x:x+0.25,y:1.55,w:3.4,h:2.15,color:T.ink,margin:0,valign:"middle",isTextBox:true});});
  box(s,0.6,4.2,12.1,2.25,"FFFFFF"); s.addText(d.bullets.map((b,i)=>({text:b,options:{bullet:{code:"25A0"},breakLine:i<d.bullets.length-1}})),{x:0.85,y:4.3,w:11.6,h:2.05,fontSize:16,color:T.ink,paraSpaceAfter:8,valign:"middle",margin:0,isTextBox:true});},
 timeline(s,d){ s.addShape(pres.shapes.RECTANGLE,{x:0.6,y:3.55,w:12.1,h:0.12,fill:{color:T.ink},line:{color:T.ink},objectName:nm()});
  const k=d.items.length, step=12.1/k; d.items.forEach((it,i)=>{const x=0.6+i*step; const up=i%2===0; const y=up?1.6:3.95;
   box(s,x+0.05,y,step-0.2,1.7,["yellow","pink","cyan","lime"][i%4]);
   s.addText([{text:it[0],options:{fontSize:15,bold:true,breakLine:true}},{text:it[1],options:{fontSize:13,bold:true,breakLine:!!it[2]}},...(it[2]?[{text:it[2],options:{fontSize:12}}]:[])],{x:x+0.15,y:y+0.08,w:step-0.4,h:1.54,color:T.ink,margin:0,valign:"middle",isTextBox:true});
   s.addShape(pres.shapes.OVAL,{x:x+step/2-0.2,y:3.41,w:0.4,h:0.4,fill:{color:"FFFFFF"},line:{color:T.ink,width:LW},objectName:nm()});});
  if(d.note) s.addText(d.note,{x:0.6,y:5.95,w:12.1,h:0.4,fontSize:13,italic:true,color:"333333",margin:0,isTextBox:true});},
 cards(s,d){ d.cards.forEach((c,i)=>{const x=0.6+(i%2)*6.15, y=1.5+Math.floor(i/2)*2.55; box(s,x,y,5.9,2.25,c.color);
   s.addText([{text:c.head,options:{fontSize:38,bold:true,breakLine:true}},{text:c.body,options:{fontSize:15}}],{x:x+0.3,y:y+0.15,w:5.3,h:1.95,color:T.ink,margin:0,valign:"middle",isTextBox:true});});},
 bar(s,d){ sub(s,d.sub); box(s,0.6,1.65,8.6,4.85,"FFFFFF");
  s.addChart(pres.charts.BAR,d.series.map(x=>({name:x.name,labels:d.categories,values:x.values})),{x:0.75,y:1.75,w:8.3,h:4.65,barDir:"col",barGapWidthPct:45,chartColors:d.colors.map(col),showLegend:d.series.length>1,legendPos:"t",showValue:true,dataLabelPosition:"outEnd",dataLabelFormatCode:"#,##0",valAxisLabelFormatCode:"#,##0",...axis});
  callouts(s,d.callouts,9.4);},
 line(s,d){ sub(s,d.sub); box(s,0.6,1.65,8.6,4.85,"FFFFFF");
  s.addChart(pres.charts.LINE,d.series.map(x=>({name:x.name,labels:d.categories,values:x.values})),{x:0.75,y:1.75,w:8.3,h:4.65,chartColors:d.colors.map(col),lineSize:4,lineDataSymbol:"square",lineDataSymbolSize:8,showLegend:true,legendPos:"t",showValue:false,valAxisLabelFormatCode:"#,##0",...axis,catAxisLabelFontSize:10});
  callouts(s,d.callouts,9.4);},
 waterfall(s,d){ sub(s,d.sub); box(s,0.6,1.65,12.1,3.9,"FFFFFF");
  const maxAbs=105, x0=3.2, wmax=8.0; d.steps.forEach((st,i)=>{const y=1.85+i*0.58; const v=st[1]; const w=Math.max(0.08,Math.abs(v)/maxAbs*wmax);
   s.addText(st[0],{x:0.8,y,w:2.3,h:0.45,fontSize:13,bold:true,color:T.ink,margin:0,valign:"middle",isTextBox:true});
   s.addShape(pres.shapes.RECTANGLE,{x:x0,y:y+0.04,w,h:0.38,fill:{color:col(st[2])},line:{color:T.ink,width:1.5},objectName:nm()});
   s.addText((v>0?"+":"")+v.toFixed(2),{x:x0+w+0.1,y,w:1.4,h:0.45,fontSize:13,bold:true,color:T.ink,margin:0,valign:"middle",isTextBox:true});});
  box(s,0.6,5.75,12.1,0.8,"yellow",{text:d.note,size:13,bold:true});},
 kpigrid(s,d){ d.items.forEach((it,i)=>{const x=0.6+(i%3)*4.1, y=1.5+Math.floor(i/3)*2.55; box(s,x,y,3.85,2.25,["pink","yellow","cyan","lime","violet","orange"][i%6]);
   s.addText([{text:it[0],options:{fontSize:34,bold:true,breakLine:true}},{text:it[1],options:{fontSize:14}}],{x:x+0.25,y:y+0.15,w:3.35,h:1.95,color:T.ink,margin:0,valign:"middle",isTextBox:true});});},
 models(s,d){ const C=d.models.length>12?5:4, MW=(12.1-(C-1)*0.25)/C; d.models.forEach((m,i)=>{const x=0.6+(i%C)*(MW+0.25), y=1.45+Math.floor(i/C)*1.45; const big=/Fable|Mythos|Opus 5/.test(m[1]);
   box(s,x,y,MW,1.2,big?"pink":(/Sonnet/.test(m[1])?"cyan":(/Haiku/.test(m[1])?"lime":"yellow")));
   s.addText([{text:m[0],options:{fontSize:12,bold:true,breakLine:true}},{text:m[1],options:{fontSize:16,bold:true}}],{x:x+0.15,y:y+0.08,w:MW-0.3,h:1.04,color:T.ink,margin:0,valign:"middle",isTextBox:true});});
  box(s,0.6,5.9,12.1,0.62,"FFFFFF",{text:d.note,size:13,bold:true});},
 hbar(s,d){ sub(s,d.sub); box(s,0.6,1.65,6.6,4.85,"FFFFFF");
  s.addChart(pres.charts.BAR,[{name:"건수",labels:d.categories.slice().reverse(),values:d.values.slice().reverse()}],{x:0.7,y:1.75,w:6.4,h:4.65,barDir:"bar",chartColors:[T.pink],showLegend:false,showValue:true,dataLabelPosition:"outEnd",valAxisHidden:true,...axis,catAxisLabelFontSize:11});
  d.highlights.forEach((h,i)=>box(s,7.45,1.65+i*1.25,5.25,1.05,["yellow","cyan","lime","violet"][i%4],{text:h,size:13,bold:true}));},
 flywheel(s,d){ const cx=4.5,cy=3.95,Rx=3.1,Ry=2.15; const N=d.nodes.length; const pts=d.nodes.map((t,i)=>{const a=-Math.PI/2+i*2*Math.PI/N; return [cx+Rx*Math.cos(a),cy+Ry*Math.sin(a)];});
  pts.forEach((p,i)=>{const q=pts[(i+1)%N]; const t0=0.3,t1=0.7; const a=[p[0]+(q[0]-p[0])*t0,p[1]+(q[1]-p[1])*t0], b=[p[0]+(q[0]-p[0])*t1,p[1]+(q[1]-p[1])*t1];
   s.addShape(pres.shapes.LINE,{x:Math.min(a[0],b[0]),y:Math.min(a[1],b[1]),w:Math.max(0.01,Math.abs(b[0]-a[0])),h:Math.max(0.01,Math.abs(b[1]-a[1])),flipH:b[0]<a[0],flipV:b[1]<a[1],line:{color:T.ink,width:4,endArrowType:"triangle"},objectName:nm()});});
  pts.forEach((p,i)=>box(s,p[0]-1.2,p[1]-0.5,2.4,1.0,["yellow","pink","cyan","lime","violet"][i],{text:d.nodes[i],size:12,bold:true,align:"center"}));
  box(s,9.25,2.3,3.45,3.1,"FFFFFF",{text:d.note,size:15,bold:true});},
 risks(s,d){ d.risks.forEach((r,i)=>{const y=1.45+i*0.82; tag(s,0.6,y+0.12,r[0],["pink","orange","violet","cyan","yellow","lime"][i%6]);
   s.addText(r[1],{x:2.2,y,w:6.2,h:0.7,fontSize:13,color:T.ink,margin:0,valign:"middle",isTextBox:true});});
  box(s,8.7,1.45,4.0,4.95,"yellow"); s.addText([{text:"관전 포인트",options:{fontSize:20,bold:true,breakLine:true}},...d.watch.map((w,i)=>({text:w,options:{bullet:{code:"25A0"},fontSize:15,breakLine:i<d.watch.length-1}}))],{x:8.95,y:1.6,w:3.5,h:4.65,color:T.ink,margin:0,valign:"top",paraSpaceAfter:10,isTextBox:true});},
 closing(s,d){ s.background={color:T.cyan}; d.lines.forEach((l,i)=>box(s,0.6,1.5+i*1.55,12.1,1.25,["FFFFFF","yellow","pink"][i],{text:(i+1)+".  "+l,size:18,bold:true}));}
};
for(const d of spec.slides){ const s=pres.addSlide({masterName:d.layout==="cover"?"NB_COVER":"NB"}); if(!L[d.layout]) throw new Error("unknown layout "+d.layout);
  if(d.layout!=="cover") s.addText(d.title,{placeholder:"title"}); L[d.layout](s,d); src(s,d.source); if(d.notes) s.addNotes(d.notes);}
(async()=>{await pres.writeFile({fileName:OUT}); try{const {applyTheme}=require(SK); await applyTheme(OUT,THEME);}catch(e){console.log("theme step skipped:",e.message);} console.log("ok",spec.slides.length);})();
