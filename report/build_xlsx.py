from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.chart import BarChart, LineChart, Reference
from data import *; from features import F, SRC
A="Arial"; f=lambda **k: Font(name=A,**k)
BLUE=f(color="0000FF"); GREEN=f(color="008000"); BOLD=f(bold=True); HDR=f(bold=True,color="000000")
HF=PatternFill("solid",fgColor="FFD23F"); KEY=PatternFill("solid",fgColor="FFFF00")
s=Side(style="thin",color="000000"); BOX=Border(top=s,bottom=s,left=s,right=s)
M='#,##0;(#,##0);-'; P='0.0%;(0.0%);-'; X='0.0"x"'
def hdr(ws,r,vals):
    for i,v in enumerate(vals):
        c=ws.cell(r,1+i,v); c.font=HDR; c.fill=HF; c.border=BOX; c.alignment=Alignment(horizontal="center",wrap_text=True)
wb=Workbook()
ws=wb.active; ws.title="안내"
for row in [["Anthropic(ANT) IPO 상장 분석 · Claude 2026 기능 워크북"],[],
 ["작성일","2026-12-28 (기준일: 2026-12-25 · 미국·한국 휴장으로 최종 거래일 2026-12-24 종가 사용)"],
 ["원자료","SEC 최종 투자설명서(424B4, 2026-11-18) 요약 손익표 · 공모가 확정 FWP · Yahoo Finance 주가 · Anthropic 뉴스룸 · claude.com changelog"],
 ["단위","손익=백만 달러(USD mm), 주가=달러, 시가총액=십억 달러"],
 ["색 규칙","파란 글자=원문 입력값 · 검정=계산식 · 초록=다른 시트 참조 · 노란 바탕=핵심 결과"],
 ["주의 1","순손실의 대부분은 전환사채·파생·SAFE 공정가치 변동(현금 유출 없음). 영업 실적은 '영업손실'과 회사 제시 Non-GAAP로 따로 본다"],
 ["주의 2","2023년 '기타영업외손익' 칸은 원문에서 각주로 깨져 있어 '합계−이자−공정가치'로 역산(-2)"],
 ["주의 3","시가총액은 Yahoo Finance 값(전체 주식 클래스 포함 추정, 원문 미대조). Class A 주식 수만으로 계산하면 다름"],
 ["주의 4","changelog 공개 범위는 2026-04-23부터. 1~4월 기능은 Anthropic 뉴스룸 발표로 보완. 기능DB는 '주요·핵심' 129건 선별본(뉴스룸·changelog 2026-12-22 게시분까지)"],
 ["주의 5","교육·실습용 분석이며 투자 권유가 아님"]]:
    ws.append(row)
ws["A1"].font=f(bold=True,size=14)
for r in range(3,12): ws.cell(r,1).font=BOLD
ws.column_dimensions["A"].width=12; ws.column_dimensions["B"].width=120

# 손익
pl=wb.create_sheet("손익_SEC")
pl["A1"]="요약 손익계산서 (USD 백만) — SEC 424B4 원문 입력값 + 검산"; pl["A1"].font=f(bold=True,size=12)
hdr(pl,3,["항목"]+PERIODS+["출처"])
R={}; r=4
for k,v in IS.items():
    pl.cell(r,1,k).font=BOLD if k in("매출(Revenue)","영업손실","순손실") else f()
    for i,x in enumerate(v):
        c=pl.cell(r,2+i,x); c.font=BLUE; c.number_format=M; c.border=BOX
    pl.cell(r,7,"424B4 Summary Consolidated Statements of Operations").font=f(color="666666")
    R[k]=r; r+=1
pl.cell(R["기타영업외손익"],2).comment=None
from openpyxl.comments import Comment
pl.cell(R["기타영업외손익"],2).comment=Comment("원문 칸이 각주로 깨져 역산: 영업외합계(-978) - 이자(69) - 공정가치(-1,045) = -2","analyst")
r+=1; pl.cell(r,1,"검산 (계산식)").font=f(bold=True,size=12); r+=1
hdr(pl,r,["검산 항목"]+PERIODS+["판정"]); r+=1
checks=[("비용 합계 = 총영업비용",lambda c:f"={c}{R['컴퓨트·인프라']}+{c}{R['인건비(주식보상 포함)']}+{c}{R['Bartz 합의금']}+{c}{R['영업·마케팅·파트너십']}+{c}{R['기타 운영·관리']}-{c}{R['총영업비용']}"),
 ("매출 − 총영업비용 = 영업손실",lambda c:f"={c}{R['매출(Revenue)']}-{c}{R['총영업비용']}-{c}{R['영업손실']}"),
 ("영업손실 + 영업외 = 세전손실",lambda c:f"={c}{R['영업손실']}+{c}{R['영업외손익 합계']}-{c}{R['법인세비용차감전손실']}"),
 ("세전손실 − 법인세 = 순손실",lambda c:f"={c}{R['법인세비용차감전손실']}-{c}{R['법인세']}-{c}{R['순손실']}"),
 ("FY2025 − 9M2025 + 9M2026 = TTM 매출(Yahoo 35,282)",None)]
CK0=r
for name,fn in checks:
    pl.cell(r,1,name)
    if fn:
        for i,c in enumerate("BCDEF"):
            x=pl.cell(r,2+i,fn(c)); x.number_format='0;-0;0'; x.border=BOX
        pl.cell(r,7,f'=IF(SUMPRODUCT(ABS(B{r}:F{r}))=0,"일치","불일치")')
    else:
        x=pl.cell(r,6,f"=D{R['매출(Revenue)']}-E{R['매출(Revenue)']}+F{R['매출(Revenue)']}"); x.number_format=M
        pl.cell(r,7,f'=IF(ABS(F{r}-35282)<=1,"일치","불일치")')
    r+=1
TTMROW=r-1
pl.column_dimensions["A"].width=40
for c in "BCDEF": pl.column_dimensions[c].width=13
pl.column_dimensions["G"].width=48

# 지표
kp=wb.create_sheet("지표")
kp["A1"]="수익성·성장·비용 구조 (계산식)"; kp["A1"].font=f(bold=True,size=12)
hdr(kp,3,["지표"]+PERIODS)
L=lambda key,c:f"'손익_SEC'!{c}{R[key]}"
rows=[("매출 YoY",lambda c,i:{"C":f"={L('매출(Revenue)','C')}/{L('매출(Revenue)','B')}-1","D":f"={L('매출(Revenue)','D')}/{L('매출(Revenue)','C')}-1","F":f"={L('매출(Revenue)','F')}/{L('매출(Revenue)','E')}-1"}.get(c),P),
 ("영업이익률(GAAP)",lambda c,i:f"={L('영업손실',c)}/{L('매출(Revenue)',c)}",P),
 ("조정영업이익률(Non-GAAP)",lambda c,i:f"={L('조정영업이익(Non-GAAP)',c)}/{L('매출(Revenue)',c)}",P),
 ("컴퓨트·인프라 / 매출",lambda c,i:f"={L('컴퓨트·인프라',c)}/{L('매출(Revenue)',c)}",P),
 ("인건비 / 매출",lambda c,i:f"={L('인건비(주식보상 포함)',c)}/{L('매출(Revenue)',c)}",P),
 ("영업·마케팅 / 매출",lambda c,i:f"={L('영업·마케팅·파트너십',c)}/{L('매출(Revenue)',c)}",P),
 ("순손실 중 공정가치 변동 비중",lambda c,i:f"={L('전환사채·파생·SAFE 공정가치 변동',c)}/{L('순손실',c)}",P),
 ("매출 − 컴퓨트·인프라 (USD mm)",lambda c,i:f"={L('매출(Revenue)',c)}-{L('컴퓨트·인프라',c)}",M)]
r=4; KR={}
for name,fn,fmt in rows:
    kp.cell(r,1,name).font=BOLD
    for i,c in enumerate("BCDEF"):
        v=fn(c,i)
        if v: x=kp.cell(r,2+i,v); x.number_format=fmt; x.border=BOX
        else: kp.cell(r,2+i,"-").alignment=Alignment(horizontal="right")
    KR[name]=r; r+=1
kp.cell(r+1,1,"메모: 9M2025·9M2026 YoY는 F열. FY2023→FY2024 매출 YoY=C열, FY2024→FY2025=D열").font=f(italic=True,color="666666")
kp.column_dimensions["A"].width=34
for c in "BCDEF": kp.column_dimensions[c].width=13
ch=BarChart(); ch.type="col"; ch.title="매출 vs 컴퓨트·인프라 (USD mm)"; ch.roundedCorners=False
for key in ["매출(Revenue)","컴퓨트·인프라"]:
    ch.add_data(Reference(pl,min_col=1,max_col=6,min_row=R[key],max_row=R[key]),from_rows=True,titles_from_data=True)
ch.set_categories(Reference(pl,min_col=2,max_col=6,min_row=3,max_row=3))
ch.legend.overlay=False; ch.x_axis.delete=False; ch.y_axis.delete=False; ch.width=18; ch.height=9
kp.add_chart(ch,"H3")

# 공모·밸류
ov=wb.create_sheet("공모_밸류")
ov["A1"]="공모 구조와 밸류에이션 (공모가 확정 FWP · Yahoo · 계산식)"; ov["A1"].font=f(bold=True,size=12)
hdr(ov,3,["항목","값","단위/출처"])
r=4; O={}
for k,v in OFFER.items():
    ov.cell(r,1,k); c=ov.cell(r,2,v); c.font=BLUE; c.number_format='#,##0.00' if isinstance(v,float) and v<1000 else '#,##0'
    ov.cell(r,3,"FWP pricing 2026-11-18" if "희망가" not in k else "로드쇼 보도(Quartz 2026-11-10)"); O[k]=r; r+=1
r+=1
calc=[("공모 주식 합계(옵션 포함, 주)",f"=B{O['회사 신주(주)']}+B{O['구주매출(주)']}+B{O['추가배정 옵션(주)']}",'#,##0'),
 ("공모 총액(옵션 제외, USD B)",f"=(B{O['회사 신주(주)']}+B{O['구주매출(주)']})*B{O['공모가(USD)']}/1e9",'#,##0.00'),
 ("공모 총액(옵션 전량 행사, USD B)",f"=B{r+1}*B{O['공모가(USD)']}/1e9",'#,##0.00'),
 ("공모가 vs 희망가 상단",f"=B{O['공모가(USD)']}/B{O['희망가 상단']}-1",P)]
CR={}
for i,(k,fm,fmt) in enumerate(calc):
    ov.cell(r,1,k).font=BOLD; c=ov.cell(r,2,fm); c.number_format=fmt; c.fill=KEY; CR[k]=r; r+=1
# fix ref for option total: uses 공모 주식 합계 row
ov.cell(CR["공모 총액(옵션 전량 행사, USD B)"],2,f"=B{CR['공모 주식 합계(옵션 포함, 주)']}*B{O['공모가(USD)']}/1e9")
r+=1; ov.cell(r,1,"상장 후 주가·밸류 (기준일 2026-12-25, 12/24 종가)").font=f(bold=True,size=12); r+=1
inp=[("12/24 종가(USD)",PRICES[-1][2],"Yahoo"),("상장일 시가(USD)",PRICES[0][1],"Yahoo"),("상장일 종가(USD)",PRICES[0][2],"Yahoo"),
 ("시가총액(USD B, Yahoo)",YAHOO["시가총액(USD)"]/1e9,"Yahoo, 전체 클래스 포함 추정"),("TTM 매출(USD B)",None,"손익_SEC 검산 행 참조"),
 ("2026 3분기 매출(USD B)",17.0,"424B4 요약"),("Series H 기업가치(USD B)",965,"Anthropic 2026-05-28"),("Series G 기업가치(USD B)",380,"Anthropic 2026-02-12"),("원/USD 환율",FX,"서울외국환중개 매매기준율 2026-12-24")]
V={}
for k,v,src in inp:
    ov.cell(r,1,k); 
    if v is None: c=ov.cell(r,2,f"='손익_SEC'!F{TTMROW}/1000"); c.font=GREEN
    else: c=ov.cell(r,2,v); c.font=BLUE
    c.number_format='#,##0.00'; ov.cell(r,3,src); V[k]=r; r+=1
vc=[("공모가 대비 12/24 종가",f"=B{V['12/24 종가(USD)']}/B{O['공모가(USD)']}-1",P),
 ("상장일 시가 상승률(공모가 대비)",f"=B{V['상장일 시가(USD)']}/B{O['공모가(USD)']}-1",P),
 ("상장일 종가 상승률(공모가 대비)",f"=B{V['상장일 종가(USD)']}/B{O['공모가(USD)']}-1",P),
 ("시가총액 / TTM 매출",f"=B{V['시가총액(USD B, Yahoo)']}/B{V['TTM 매출(USD B)']}",X),
 ("시가총액 / 3분기 매출×4",f"=B{V['시가총액(USD B, Yahoo)']}/(B{V['2026 3분기 매출(USD B)']}*4)",X),
 ("시가총액 / Series H 기업가치",f"=B{V['시가총액(USD B, Yahoo)']}/B{V['Series H 기업가치(USD B)']}",X),
 ("12/24 종가(원)",f"=B{V['12/24 종가(USD)']}*B{V['원/USD 환율']}",'#,##0'),
 ("시가총액(원, 조)",f"=B{V['시가총액(USD B, Yahoo)']}*B{V['원/USD 환율']}/1000",'#,##0.0')]
for k,fm,fmt in vc:
    ov.cell(r,1,k).font=BOLD; c=ov.cell(r,2,fm); c.number_format=fmt; c.fill=KEY; r+=1
ov.cell(r+1,1,"메모: '3분기 매출×4'는 단순 연환산(계절성 미반영). 시가총액은 Yahoo 값으로 원문 대조 전 참고치").font=f(italic=True,color="666666")
ov.column_dimensions["A"].width=38; ov.column_dimensions["B"].width=20; ov.column_dimensions["C"].width=40

# 주가
pr=wb.create_sheet("주가")
hdr(pr,1,["날짜","시가","종가","공모가 대비"])
for i,(d,o,c) in enumerate(PRICES):
    pr.cell(i+2,1,d); x=pr.cell(i+2,2,o); x.font=BLUE; y=pr.cell(i+2,3,c); y.font=BLUE
    z=pr.cell(i+2,4,f"=C{i+2}/'공모_밸류'!$B${O['공모가(USD)']}-1"); z.number_format=P
n=len(PRICES)+1
pr.cell(n+2,1,"최고 종가"); pr.cell(n+2,3,f"=MAX(C2:C{n})")
pr.cell(n+3,1,"최저 종가"); pr.cell(n+3,3,f"=MIN(C2:C{n})")
pr.cell(n+4,1,"출처: Yahoo Finance 일봉(finance-yahoo-com equities/history)").font=f(italic=True,color="666666")
lc=LineChart(); lc.title="ANT 종가 (USD)"; lc.roundedCorners=False
lc.add_data(Reference(pr,min_col=3,min_row=1,max_row=n),titles_from_data=True); lc.set_categories(Reference(pr,min_col=1,min_row=2,max_row=n))
lc.legend.overlay=False; lc.x_axis.delete=False; lc.y_axis.delete=False; lc.width=18; lc.height=8
pr.add_chart(lc,"F2")
for c,w in zip("ABCD",[12,10,10,12]): pr.column_dimensions[c].width=w

# 기능DB
fd=wb.create_sheet("기능DB_2026")
hdr(fd,1,["날짜","월","분류","기능·발표","단계","출처"])
for i,(d,cat,t,st,src) in enumerate(F):
    rr=i+2; fd.cell(rr,1,d); fd.cell(rr,2,f"=MID(A{rr},6,2)&\"월\""); fd.cell(rr,3,cat); fd.cell(rr,4,t); fd.cell(rr,5,st); fd.cell(rr,6,SRC[src])
fd.auto_filter.ref=f"A1:F{len(F)+1}"; fd.freeze_panes="A2"
for c,w in zip("ABCDEF",[12,6,18,60,10,36]): fd.column_dimensions[c].width=w
# 분류 요약
cats=sorted(set(x[1] for x in F)); base=len(F)+4
fd.cell(base,1,"분류별 건수").font=BOLD
for j,cname in enumerate(cats):
    fd.cell(base+1+j,1,cname); fd.cell(base+1+j,2,f'=COUNTIF(C2:C{len(F)+1},A{base+1+j})')
fd.cell(base+2+len(cats),1,"합계").font=BOLD; fd.cell(base+2+len(cats),2,f"=SUM(B{base+1}:B{base+len(cats)})")

# 출처
so=wb.create_sheet("출처")
hdr(so,1,["구분","내용","URL"])
for row in [("SEC","최종 투자설명서 424B4 (2026-11-18)",SEC_URL),("SEC","공모가 확정 FWP (2026-11-18)",FWP_URL),
 ("SEC","EDGAR 공시 목록(CIK 2130357)","https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=2130357"),
 ("시장","Yahoo Finance ANT 시세·일봉","https://finance.yahoo.com/quote/ANT/"),
 ("회사","Anthropic 뉴스룸(2026 발표 133건)","https://www.anthropic.com/news"),
 ("회사","Series H 발표(2026-05-28)","https://www.anthropic.com/news"),
 ("제품","Claude changelog(2026-04-23~)","https://claude.com/ko/changelog"),
 ("언론","희망가 $70~78 (Quartz)","https://qz.com/spacex-and-anthropic-s-record-ipos-to-momentive-s-filing-in-a-timeline"),
 ("언론","나스닥100 편입 예정(Yahoo/Barchart)","https://finance.yahoo.com/markets/stocks/articles/buy-anthropic-stock-dec-14-012502372.html")]:
    so.append(list(row))
so.column_dimensions["B"].width=46; so.column_dimensions["C"].width=90
for w in wb.worksheets:
    for row in w.iter_rows():
        for c in row:
            if c.font.name!=A: c.font=Font(name=A,bold=c.font.bold,italic=c.font.italic,color=c.font.color,size=c.font.size)
wb.save("Anthropic_IPO_분석.xlsx"); print("ok")
