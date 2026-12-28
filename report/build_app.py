import json, sys, re
sys.path.insert(0,'/home/claude/vid')
from data import *; from features import F, SRC
from script import S
durs=json.load(open('/home/claude/vid/durs.json'))
# scene timecodes (frame-accurate, same as render)
t=0; scenes=[]
NAMES={"cover":"인트로","kpis":"핵심 요약","timeline":"상장까지 10개월","offer":"공모 구조","revenue":"매출","compute":"비용 구조","netloss":"순손실 분해","margin":"수익성","customers":"고객·효율","models":"2026 모델","features":"기능 지도 108건","flywheel":"플라이휠","price":"상장 후 주가","valuation":"밸류에이션","risks":"리스크","closing":"정리"}
for k,txt in S:
    n=int(round((durs[k]+1.4)*30)); scenes.append({"k":NAMES[k],"t0":round(t,2),"t1":round(t+n/30,2),"txt":txt}); t+=n/30
sb=[]
for line in open('Anthropic_IPO_영상스토리보드.md',encoding='utf-8'):
    if re.match(r'^\| \d+ \|',line):
        c=[x.strip() for x in line.strip().strip('|').split('|')]; sb.append(c)
slide_titles=["Anthropic(ANT) 상장 분석","핵심 요약","상장까지 10개월","공모 구조: 역대 최대 규모","매출: 3년 만에 0.4억 → 46억 → 9개월 332억 달러","비용 구조: 매출이 컴퓨트 비용을 추월","순손실 1,040억 달러를 분해하면","수익성: 회사 기준 조정영업이익은 흑자 전환","고객과 효율 지표","2026 모델: 발표 12회, 모델 15개","2026 기능 지도: 108건을 분류하면","기능은 어떻게 매출이 되나","상장 후 주가: 공모가 아래로 갔다가 반등","밸류에이션: 무엇과 비교하느냐에 따라 다르다","리스크와 관전 포인트","정리"]
D=dict(periods=PERIODS,IS=IS,kpi=KPI,offer=OFFER,priv=PRIVATE,prices=PRICES,yahoo=YAHOO,timeline=TIMELINE,
       feats=[list(f) for f in F],src=SRC,scenes=scenes,sb=sb,slides=slide_titles,sec=SEC_URL,fwp=FWP_URL)
html=open('app_template.html',encoding='utf-8').read().replace('/*DATA*/',json.dumps(D,ensure_ascii=False))
open('/home/claude/app/index.html','w',encoding='utf-8').write(html)
print(len(html), len(F), round(t,1))
