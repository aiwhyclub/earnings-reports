import json, sys, re, os, datetime, markdown
sys.path.insert(0,'/home/claude/vid')
from data import *; from features import F, SRC
from script import S
sys.path.insert(0,'/home/claude/vid2')
from captions import DISP
from openpyxl import load_workbook
from krw import conv, krw, FX
import shutil
V2=os.path.exists('/home/claude/vid2/durs.json') and os.path.exists('/home/claude/vid2/Anthropic_IPO_모션그래픽.mp4')
durs=json.load(open('/home/claude/vid2/durs.json' if V2 else '/home/claude/vid/durs.json'))
NAMES={"cover":"인트로","kpis":"핵심 요약","timeline":"상장까지 10개월","offer":"공모 구조","revenue":"매출","compute":"비용 구조","netloss":"순손실 분해","margin":"수익성","customers":"고객·효율","models":"2026 모델","features":"기능 지도 108건","flywheel":"플라이휠","price":"상장 후 주가","valuation":"밸류에이션","risks":"리스크","closing":"정리"}
t=0; scenes=[]
for k,txt in S:
    n=int(round((durs[k]+1.4)*30)); scenes.append({"k":NAMES[k],"t0":round(t,2),"t1":round(t+n/30,2),"txt":DISP[k]}); t+=n/30
sb=[[x.strip() for x in l.strip().strip('|').split('|')] for l in open('Anthropic_IPO_영상스토리보드.md',encoding='utf-8') if re.match(r'^\| \d+ \|',l)]
def fmt(c):
    v=c.value
    if v is None: return ''
    if isinstance(v,(datetime.date,datetime.datetime)): return v.strftime('%Y-%m-%d')
    if isinstance(v,(int,float)):
        f=c.number_format or ''
        if '%' in f: return f"{v*100:,.1f}%"
        if f.endswith('x') or '"x"' in f: return f"{v:,.1f}x"
        if isinstance(v,float) and not v.is_integer(): return f"{v:,.2f}"
        return f"{int(v):,}"
    return str(v)
wb=load_workbook('Anthropic_IPO_분석.xlsx',data_only=True); wbf=load_workbook('Anthropic_IPO_분석.xlsx')
sheets=[]
for ws in wb:
    nform=sum(1 for r in wbf[ws.title].iter_rows() for c in r if isinstance(c.value,str) and c.value.startswith('='))
    rows=[]
    for r in ws.iter_rows():
        lab=str(r[0].value or '')
        out=[]
        for j,c in enumerate(r):
            v=c.value; d=fmt(c); mul=None
            if isinstance(v,(int,float)) and not isinstance(v,bool) and v!=0 and '%' not in (c.number_format or '') and not d.endswith('x'):
                if ws.title=='손익_SEC' and j>=1 and r[0].row>=3: mul=1e6
                elif ws.title=='지표' and 'USD mm' in lab and j>=1: mul=1e6
                elif ws.title=='공모_밸류' and j==1 and ('USD B' in lab): mul=1e9
                elif ws.title=='공모_밸류' and j==1 and ('(USD)' in lab or '희망가' in lab): mul=1
                elif ws.title=='주가' and j in (1,2): mul=1
            if mul: d=f"{d} ({krw(v*mul)})"
            elif isinstance(v,str): d=conv(d)
            out.append(d)
        rows.append(out)
    rows=[r for r in rows if any(x!='' for x in r)]
    sheets.append({"name":ws.title,"rows":rows,"formulas":nform})
def mdfix(t):
    t=conv(t)
    R=[('41(FY23) → 386(FY24) → 4,585(FY25) → 33,242(9M26)',f"41(FY23, {krw(41e6)}) → 386(FY24, {krw(386e6)}) → 4,585(FY25, {krw(4585e6)}) → 33,242(9M26, {krw(33242e6)})"),
       ('9M26 매출 − 컴퓨트 = +14,434',f'9M26 매출 − 컴퓨트 = +14,434 ({krw(14434e6)})'),
       ('−104,039. 이 중',f'−104,039({krw(-104039e6)}). 이 중'),('−94,324(90.7%)',f'−94,324({krw(-94324e6)}, 90.7%)')]
    for a,b in R: t=t.replace(a,b)
    return t
md=lambda p: markdown.markdown(mdfix(open(p,encoding='utf-8').read()),extensions=['tables'])
docs=[{"name":"Anthropic_IPO_핵심요약.md","html":md('Anthropic_IPO_핵심요약.md')},{"name":"Anthropic_IPO_영상스토리보드.md","html":md('Anthropic_IPO_영상스토리보드.md')}]
sz=lambda p: os.path.getsize(p)
FILES=[["Anthropic_IPO_분석.xlsx","엑셀 7시트 · 수식 212개 · 오류 0","excel",sz('Anthropic_IPO_분석.xlsx')],
["Anthropic_IPO_리포트.pptx","PPT 16장 · 네오브루탈리즘","slides",sz('Anthropic_IPO_리포트.pptx')],
["PPT_템플릿_네오브루탈.zip","다이나믹 템플릿(deck_spec.json + render_deck.js)","slides",sz('PPT_템플릿_네오브루탈.zip')],
["Anthropic_IPO_인터랙티브.html","인터랙티브 HTML 리포트 6탭","docs",sz('Anthropic_IPO_인터랙티브.html')],
["Claude2026_3트랙_다이어그램.svg","3트랙 다이어그램","diagram",sz('Claude2026_3트랙_다이어그램.svg')],
["Anthropic_IPO_핵심요약.md","핵심 요약 문서","docs",sz('Anthropic_IPO_핵심요약.md')],
["Anthropic_IPO_영상스토리보드.md","10장면 스토리보드","video",sz('Anthropic_IPO_영상스토리보드.md')],
["Anthropic_IPO_모션그래픽.mp4 (v1)","3:00 · 로컬 음성(mimic3)","video",sz('/home/claude/vid/Anthropic_IPO_모션그래픽.mp4')]]
if V2: FILES.append(["Anthropic_IPO_모션그래픽_v2.mp4","%d:%02d · OmniVoice(VoiceStudio 엔진) 음성"%(t//60,t%60),"video",sz('/home/claude/vid2/Anthropic_IPO_모션그래픽.mp4')])
slide_titles=["Anthropic(ANT) 상장 분석","핵심 요약","상장까지 10개월","공모 구조: 역대 최대 규모","매출: 3년 만에 0.4억 → 46억 → 9개월 332억 달러","비용 구조: 매출이 컴퓨트 비용을 추월","순손실 1,040억 달러를 분해하면","수익성: 회사 기준 조정영업이익은 흑자 전환","고객과 효율 지표","2026 모델: 발표 12회, 모델 15개","2026 기능 지도: 108건을 분류하면","기능은 어떻게 매출이 되나","상장 후 주가: 공모가 아래로 갔다가 반등","밸류에이션: 무엇과 비교하느냐에 따라 다르다","리스크와 관전 포인트","정리"]
import subprocess,glob
st=subprocess.run(['python3',glob.glob('/root/.claude/skills/synced/*/pptx/scripts/slide_text.py')[0],'Anthropic_IPO_리포트.pptx'],capture_output=True,text=True).stdout
from krw import RX
parts=re.split(r'<!-- Slide number: (\d+) -->',st); skrw={}
for i in range(1,len(parts),2):
    am=list(dict.fromkeys(m.group(0) for m in RX.finditer(parts[i+1]))); skrw[int(parts[i])]=[conv(a) for a in am]
EXTRA={5:[f"{p} 매출 ${v:,}M ({krw(v*1e6)})" for p,v in zip(PERIODS,IS['매출(Revenue)'])],
6:[f"{p} 매출 ${a:,}M ({krw(a*1e6)}) / 컴퓨트 ${b:,}M ({krw(b*1e6)})" for p,a,b in zip(PERIODS,IS['매출(Revenue)'],IS['컴퓨트·인프라'])],
7:[f"{k} ${v:+.2f}B ({krw(v*1e9)})" for k,v in [('영업손실',-1.26),('이자수익',2.36),('공정가치 변동',-94.32),('기타 영업외',-10.40),('법인세',-0.42),('순손실',-104.04)]],
13:[f"{d[5:]} 종가 ${c} ({krw(c)})" for d,o,c in PRICES]}
slide_krw=[EXTRA.get(i+1,[])+skrw.get(i+1,[]) for i in range(16)]
# svg + report copies
sv=open('Claude2026_3트랙_다이어그램.svg',encoding='utf-8').read()
sv=re.sub(r'>([^<]*\$\d[^<]*)<',lambda m:'>'+conv(m.group(1))+'<',sv)
open('/home/claude/app/diagram.svg','w',encoding='utf-8').write(sv)
rp=open('Anthropic_IPO_인터랙티브.html',encoding='utf-8').read()
for a,b in [('${fmt(val)} (USD mm)','${fmt(val)} (USD mm) · ${krw(val*1e6)}'),
            ('FY2023 41 → FY2025 4,585 → 9M2026 33,242 (USD mm)',f'FY2023 41 ({krw(41e6)}) → FY2025 4,585 ({krw(4585e6)}) → 9M2026 33,242 ({krw(33242e6)}) (USD mm)'),
            ('(+14,434)',f'(+14,434 = {krw(14434e6)})'),('4,081로',f'4,081({krw(4081e6)})로')]:
    assert a in rp,a; rp=rp.replace(a,b)
KJS=open('krw_inject.html',encoding='utf-8').read()
i=rp.index('<script>\nconst D=')
rp=rp[:i]+KJS+rp[i:]
open('/home/claude/app/report.html','w',encoding='utf-8').write(rp)
D=dict(slide_krw=slide_krw,fx=FX,periods=PERIODS,IS=IS,kpi=KPI,offer=OFFER,priv=PRIVATE,prices=PRICES,yahoo=YAHOO,timeline=TIMELINE,feats=[list(f) for f in F],src=SRC,
  scenes=scenes,sb=sb,slides=slide_titles,sec=SEC_URL,fwp=FWP_URL,sheets=sheets,docs=docs,files=FILES,v2=V2,vlen=round(t,1))
html=open('dash_template.html',encoding='utf-8').read().replace('<!--KRW-->',KJS).replace('/*DATA*/',json.dumps(D,ensure_ascii=False).replace('</','<\\/'))
open('/home/claude/app/index.html','w',encoding='utf-8').write(html)
print(len(html),'v2' if V2 else 'v1',round(t,1),[ (s['name'],len(s['rows']),s['formulas']) for s in sheets])
