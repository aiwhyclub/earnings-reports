from engine import *
from captions import DISP
LEAD=0.5
SRC={"cover":"SEC 공시 · Yahoo Finance · Anthropic 뉴스룸 · claude.com changelog","kpis":"SEC 424B4 요약 손익표 · Yahoo Finance","timeline":"Anthropic 뉴스룸 · SEC FWP · Quartz(희망가)",
"offer":"SEC 공모가 확정 FWP(2026-11-18)","revenue":"SEC 424B4 요약 손익표(USD mm)","compute":"SEC 424B4 요약 손익표","netloss":"SEC 424B4 요약 손익표","margin":"SEC 424B4 Non-GAAP 표(회사 기준)",
"customers":"SEC 424B4 투자설명서 요약","models":"Anthropic 뉴스룸 · claude.com changelog","features":"기능DB 129건(뉴스룸 + changelog, 2026-04-23~12-22)","flywheel":"SEC 424B4 · 연결 구조는 분석자 해석",
"price":"Yahoo Finance 일봉(2026-11-19~12-24)","valuation":"Yahoo Finance(시가총액, 원문 미대조) · SEC 424B4","risks":"SEC 424B4 · 뉴스룸 · Nasdaq(지수 편입) · 언론 보도(보호예수)","closing":"교육용 분석 · 투자 권유 아님"}
CHIP={"cover":"INTRO","kpis":"SUMMARY","timeline":"TIMELINE","offer":"IPO","revenue":"REVENUE","compute":"COST","netloss":"NET LOSS","margin":"MARGIN","customers":"CUSTOMERS","models":"MODELS","features":"FEATURES","flywheel":"FLYWHEEL","price":"STOCK","valuation":"VALUATION","risks":"RISKS","closing":"WRAP-UP"}
def chunks(s):
    parts=re.split(r'(?<=[.,])\s+',s); out=[]
    for p in parts:
        while len(p)>40:
            cut=p.rfind(" ",0,40); cut=cut if cut>15 else 40; out.append(p[:cut]); p=p[cut:].strip()
        if p: out.append(p)
    return out
def frame_common(d,k,t,D,sp,narr,idx,n,gt,GT):
    # progress bar
    d.rectangle([0,0,W,10],fill=INK); d.rectangle([0,0,W*gt/GT,10],fill=C["p"])
    if k!="cover":
        cw=font(22,"k").getlength(CHIP[k])+40; box(d,W-cw-70,40,cw,52,"y",sh=6,bw=4); text(d,(W-cw-50,49),CHIP[k],22,"k")
    text(d,(70,905),"출처: "+SRC[k],20,"r",fill=(60,60,60))
    # caption
    ns=re.split(r'(?<=[.,])\s+',narr); ds=re.split(r'(?<=[.,])\s+',DISP[k]); tot=sum(len(x) for x in ns); acc=0; cur=None
    for nseg,dseg in zip(ns,ds):
        a=LEAD+sp*acc/tot; acc+=len(nseg); b=LEAD+sp*acc/tot
        subs=chunks(dseg); st=sum(len(x) for x in subs); sacc=0
        for c in subs:
            ca=a+(b-a)*sacc/st; sacc+=len(c); cb=a+(b-a)*sacc/st
            if ca<=t<cb+0.25: cur=c
    if cur:
        tw=font(34,"b").getlength(cur); bx=(W-tw)/2-30
        box(d,bx,950,tw+60,70,"w",sh=8,bw=4); text(d,(W/2,985),cur,34,"b",anchor="mm")
# ---------------- scenes ----------------
def s_cover(d,t,D):
    d.rectangle([0,10,W,H],fill=C["y"])
    p=eout(prog(t,0.1,0.6)); box(d,110,160-(1-p)*300,1500,420,"w",sh=16,bw=6)
    if p>0.5:
        text(d,(160,200-(1-p)*300),"Anthropic(ANT) 상장 분석",86,"k"); text(d,(160,310-(1-p)*300),"Claude 2026 기능 종합",86,"k")
        text(d,(164,450-(1-p)*300),"매출 9개월 $33.2B · 순손실의 91%는 비현금 평가손실",34,"b",fill=(60,60,60))
    q=prog(t,1.2,0.5)
    if q>0:
        y=640-(1-eout(q))*-0+(1-eback(q))*-200
        box(d,1360,y,360,200,"c",sh=14); text(d,(1540,y+65),"ANT",64,"k",anchor="mm"); text(d,(1540,y+140),"NASDAQ",36,"k",anchor="mm")
    popbox(d,t,2.0,110,690,700,90,"p",[("IPO REPORT · 기준일 2026.12.25",32,"k")])
    popbox(d,t,2.6,110,810,700,70,"w",[("교육용 분석 · 투자 권유 아님",26,"b")],sh=8)
def s_kpis(d,t,D):
    title(d,t,"핵심 요약","2026년 1~9월 실적과 12/24 종가 (기준일 12/25)")
    cards=[(33.2,1,"$","B","2026년 1~9월 매출","전년 동기 대비 +1,206%","y"),(12,0,"+","%","9M 조정영업이익률","GAAP 영업이익률 -4%","l"),(157.05,2,"$","","12/24 종가","공모가 $83 대비 +89.2%","p")]
    for i,(v,dec,pre,suf,l1,l2,col) in enumerate(cards):
        t0=0.8+i*0.9; x=70+i*600
        if popbox(d,t,t0,x,220,560,330,col):
            if prog(t,t0,0.45)>0.6:
                text(d,(x+34,250),fmt_count(v,prog(t,t0+0.2,1.4),dec,pre,suf),84,"k")
                text(d,(x+36,380),l1,32,"k"); text(d,(x+36,440),l2,26,"b")
    items=["매출이 컴퓨트 비용을 처음 넘음: +$14.4B","순손실 $104.0B 중 $94.3B는 공정가치 변동(비현금)","2026 주요 기능 129건 · 모델 발표 13회(17개 모델)"]
    for i,s in enumerate(items):
        popbox(d,t,4.0+i*0.8,70,600+i*95,1700,78,"w",[("■  "+s,30,"b")],sh=8)
def s_timeline(d,t,D):
    title(d,t,"상장까지 10개월","비공개 신고서에서 나스닥 상장까지")
    p=eout(prog(t,0.6,2.0)); d.rectangle([70,555,70+1780*p,571],fill=INK)
    ev=[("02.12","Series G","$380B"),("05.28","Series H","$965B"),("06.01","S-1 비공개 제출",""),("10.26","S-1 공개",""),("11.10","로드쇼","$70~78"),("11.18","공모가 확정","$83"),("11.19","나스닥 상장","ANT"),("11.20","상장 종결","옵션 전량 행사")]
    step=1780/8; cols="ypcl"
    for i,e in enumerate(ev):
        x=70+i*step; t0=0.8+i*0.85; up=i%2==0; y=250 if up else 620
        if prog(t,t0,0.3)>0: d.ellipse([x+step/2-20,543,x+step/2+20,583],fill=WHITE,outline=INK,width=5)
        popbox(d,t,t0,x+8,y,step-30,250,cols[i%4],[(e[0],30,"k"),(e[1],24,"k")]+([(e[2],22,"b")] if e[2] else []))
def s_offer(d,t,D):
    title(d,t,"공모 구조: 역대 최대 규모","희망가 상단을 넘어 $83에 확정")
    x0,x1,y=160,1200,330; d.rectangle([x0,y,x1,y+16],fill=(200,200,200))
    v2x=lambda v:x0+(v-60)/(90-60)*(x1-x0)
    p=eout(prog(t,0.6,0.8)); a,b=v2x(70),v2x(78)
    box(d,a,y-30,(b-a)*p,76,"c",sh=8)
    if p>0.9: text(d,((a+b)/2,y+120),"희망가 $70~78",28,"b",anchor="mm")
    q=eout(prog(t,1.8,1.2)); mx=v2x(70)+(v2x(83)-v2x(70))*q
    if prog(t,1.8)>0:
        d.polygon([(mx,y-40),(mx-26,y-90),(mx+26,y-90)],fill=C["p"],outline=INK)
        box(d,mx-90,y-190,180,90,"p",sh=8); text(d,(mx,y-145),f"${70+13*q:.0f}",48,"k",anchor="mm")
    for v in (60,70,80,90): text(d,(v2x(v),y+60),f"${v}",22,"r",anchor="ma")
    cards=[("9.8억 주","신주 9.56억 + 구주 0.24억, 추가배정 1.47억 주 전량 행사","y"),("$93.5B","옵션 포함 공모 총액 (옵션 제외 $81.34B)","l"),("+$26.0B","동시 사모 Class N 3.13억 주(공모가 동일)","v")]
    for i,(h,b_,c) in enumerate(cards):
        popbox(d,t,3.4+i*1.1,70+i*600,520,560,330,c,[(h,64,"k"),(b_,26,"b")])
    popbox(d,t,2.6,1290,240,560,150,"w",[("상단 대비 +6.4%",40,"k")],sh=10)
def bars(d,t,t0,cats,series,cols,x,y,w,h,vmax,lab_fmt="{:,}",stagger=0.35,dur=0.8,lsz=24):
    n=len(cats); gw=w/n; bw=(gw-40)/len(series)
    d.line([x,y+h,x+w,y+h],fill=INK,width=5)
    for i,c in enumerate(cats):
        text(d,(x+gw*i+gw/2,y+h+16),c,28,"k",anchor="ma")
        for j,s in enumerate(series):
            p=eout(prog(t,t0+i*stagger+j*0.15,dur)); v=s[i]; bh=h*v/vmax*p
            bx=x+gw*i+20+bw*j
            if p>0:
                d.rectangle([bx+7,min(y+h-bh+7,y+h),bx+bw-6+7,y+h],fill=INK); d.rectangle([bx,y+h-bh,bx+bw-6,y+h],fill=C[cols[j]],outline=INK,width=4)
                text(d,(bx+(bw-6)/2,y+h-bh-10),lab_fmt.format(int(v*p)),lsz,"k",anchor="md")
def s_revenue(d,t,D):
    title(d,t,"매출: 3년 만에 0.4억 → 46억 → 9개월 332억 달러","단위: 백만 달러(USD mm)")
    box(d,70,210,1130,650,"w",sh=12); bars(d,t,0.6,["FY2023","FY2024","FY2025","9M2025","9M2026"],[[41,386,4585,2545,33242]],["p"],120,270,1030,500,34000,stagger=0.9,dur=1.0)
    cs=[("+1,088%","FY24 → FY25","y"),("+1,206%","9M25 → 9M26 (13배+)","l"),("$17.0B","3분기 단독 매출","c")]
    for i,(a,b,c) in enumerate(cs): popbox(d,t,4.6+i*0.8,1270,210+i*225,580,195,c,[(a,58,"k"),(b,26,"b")])
def s_compute(d,t,D):
    title(d,t,"비용 구조: 매출이 컴퓨트 비용을 추월","매출(분홍) vs 컴퓨트·인프라(하늘) · USD mm")
    box(d,70,210,1130,650,"w",sh=12); bars(d,t,0.5,["FY2023","FY2024","FY2025","9M2025","9M2026"],[[41,386,4585,2545,33242],[433,2522,7326,4381,18808]],["p","c"],120,270,1030,500,34000,stagger=0.7,dur=0.9,lsz=20)
    cs=[("1,056%","컴퓨트/매출 FY2023","o"),("57%","컴퓨트/매출 9M2026","l"),("+$14.4B","매출 − 컴퓨트 9M2026","y")]
    for i,(a,b,c) in enumerate(cs): popbox(d,t,4.4+i*1.1,1270,210+i*225,580,195,c,[(a,58,"k"),(b,26,"b")])
def s_netloss(d,t,D):
    title(d,t,"순손실 1,040억 달러를 분해하면","9M2026 · 단위 USD B")
    box(d,70,210,1780,520,"w",sh=12)
    st=[("영업손실",-1.26,"o"),("이자수익",2.36,"l"),("공정가치 변동",-94.32,"p"),("기타 영업외",-10.40,"v"),("법인세",-0.42,"c"),("순손실",-104.04,"k")]
    for i,(nm,v,c) in enumerate(st):
        y=250+i*78; p=eout(prog(t,0.6+i*0.7,0.8)); w=max(8,abs(v)/105*1250)*p
        text(d,(110,y+8),nm,30,"k")
        if p>0:
            d.rectangle([420,y,420+w,y+52],fill=C[c] if c!="k" else INK,outline=INK,width=4)
            text(d,(420+w+16,y+8),f"{v*p:+.2f}",30,"k")
    q=prog(t,5.0,0.5)
    if q>0: popbox(d,t,5.0,70,760,1780,110,"y",[("순손실의 90.7%가 공정가치 변동 — 기업가치가 오를수록 커지는 회계상 손실, 현금 유출 아님",32,"k")])
def lines(d,t,t0,cats,series,cols,x,y,w,h,vmin,vmax,dur=2.5,dashed=None):
    n=len(cats); X=lambda i:x+40+i*(w-80)/(n-1); Y=lambda v:y+h-(v-vmin)/(vmax-vmin)*h
    d.line([x,y+h,x+w,y+h],fill=INK,width=4); d.line([x,y,x,y+h],fill=INK,width=4)
    p=prog(t,t0,dur); upto=p*(n-1)
    for j,s in enumerate(series):
        pts=[]
        for i in range(n):
            if i<=upto: pts.append((X(i),Y(s[i])))
            elif i-1<upto: f=upto-(i-1); pts.append((X(i-1)+(X(i)-X(i-1))*f,Y(s[i-1])+(Y(s[i])-Y(s[i-1]))*f)); break
        if len(pts)>1: d.line(pts,fill=C[cols[j]] if cols[j]!="k" else INK,width=9,joint="curve")
        for i in range(n):
            if i<=upto: d.rectangle([X(i)-10,Y(s[i])-10,X(i)+10,Y(s[i])+10],fill=WHITE,outline=INK,width=4)
    return X,Y
def s_margin(d,t,D):
    title(d,t,"수익성: 조정영업이익은 흑자 전환","영업이익률(%) · 분홍=GAAP, 검정=조정(Non-GAAP)")
    box(d,70,210,1130,650,"w",sh=12)
    cats=["FY23","FY24","FY25","9M25","9M26"]
    X,Y=lines(d,t,0.5,cats,[[-1344,-772,-176,-205,-4],[-1273,-722,-106,-123,12]],["p","k"],200,260,940,520,-1400,100,dur=3.0)
    d.line([140,Y(0),1140,Y(0)],fill=(150,150,150),width=2)
    for v in (-1400,-1000,-500,0): text(d,(190,Y(v)),f"{v:,}%",20,"r",anchor="rm")
    for i,c in enumerate(cats): text(d,(X(i),800),c,26,"k",anchor="ma")
    for i,(a,b,c) in enumerate([("-4%","9M26 GAAP 영업이익률","o"),("+12%","9M26 조정영업이익률","l"),("$4.08B","9M26 조정영업이익","c")]):
        popbox(d,t,3.4+i*0.8,1270,210+i*225,580,195,c,[(a,58,"k"),(b,26,"b")])
def s_customers(d,t,D):
    title(d,t,"고객과 효율 지표","2026-09-30 기준 · 회사 공시값")
    it=[(11900,"+","연 10만 달러 이상 고객","p"),(1900,"+","연 100만 달러 이상 고객","y"),(250,"약","연 1,000만 달러 이상 고객","c"),(900,"%","순매출유지율(NRR) 약","l"),(6.6,"M","직원 1인당 TTM 매출 $","v"),(131.9,"B","현금+단기투자 $","o")]
    for i,(v,suf,lab,c) in enumerate(it):
        x=70+(i%3)*600; y=220+(i//3)*340; t0=0.5+i*0.9
        if popbox(d,t,t0,x,y,560,300,c):
            if prog(t,t0,0.45)>0.6:
                p=prog(t,t0+0.15,1.2); dec=1 if v<200 and v!=250 else 0
                s=f"{v*eout(p):,.{dec}f}"
                s={"+":s+"+","약":"약 "+s,"%":"약 "+s+"%","M":"$"+s+"M+","B":"$"+s+"B"}[suf]
                text(d,(x+30,y+60),s,70,"k"); text(d,(x+32,y+190),lab.replace(" $","").replace(" 약",""),28,"b")
def s_models(d,t,D):
    title(d,t,"2026 모델: 발표 13회, 모델 17개","출시일 기준 · 분홍=프런티어급")
    ms=[("02.05","Opus 4.6"),("02.17","Sonnet 4.6"),("04.16","Opus 4.7"),("05.28","Opus 4.8"),("06.09","Fable 5 · Mythos 5"),("06.30","Sonnet 5"),("07.24","Opus 5"),("09.01","Fable 5.1 · Mythos 5.1"),("09.22","Opus 5.5"),("09.28","Sonnet 5.5"),("10.07","Haiku 5.5"),("11.09","Fable 5.2 · Mythos 5.2"),("12.21","Opus 5.6 · Sonnet 5.6")]
    for i,(dt,nm) in enumerate(ms):
        x=70+(i%4)*450; y=205+(i//4)*152; col="p" if any(k in nm for k in("Fable","Mythos","Opus 5")) else ("c" if "Sonnet" in nm else ("l" if "Haiku" in nm else "y"))
        popbox(d,t,0.5+i*0.42,x,y,420,128,col,[(dt,24,"k"),(nm,30,"k")],sh=10)
    popbox(d,t,6.6,70,820,1780,70,"w",[("6/12 미 정부 지시로 Fable 5·Mythos 5 접근 중단 → 6/30 Fable 5 재배포 (18일)",28,"k")],sh=8)
def s_features(d,t,D):
    title(d,t,"2026 기능 지도: 129건","분류별 건수 · 주요·핵심 기능 선별본")
    cats=[("Claude 앱",46),("플랫폼·API",21),("모델",14),("Claude Code·개발",11),("산업 솔루션",10),("보안",8),("엔터프라이즈·관리",7),("안전·정책",5),("생태계",4),("기업·조직",3)]
    box(d,70,210,880,670,"w",sh=12)
    for i,(nm,v) in enumerate(cats):
        y=240+i*62; p=eout(prog(t,0.5+i*0.25,0.7)); w=v/46*480*p
        text(d,(100,y+8),nm,24,"k")
        if p>0: d.rectangle([380,y+4,380+w,y+44],fill=C["p"],outline=INK,width=3); text(d,(390+w,y+6),str(int(v*p)),26,"k")
    hl=[("Cowork·채팅 통합(9/16) → 통합 Claude 정식(10/23)","y"),("Docs·Slides·Design 정식(10/8), Data·Sheets(11/10)","c"),("Claude Code: Auto 모드 기본(8/7), Code Review 정식(10/15)","l"),("Claude Tag·Duet·Meetings — 협업형 제품 확장","v")]
    for i,(s,c) in enumerate(hl): popbox(d,t,3.6+i*1.1,1010,210+i*170,840,140,c,[(s,28,"k")],sh=10)
def s_flywheel(d,t,D):
    title(d,t,"기능은 어떻게 매출이 되나","분석자 해석 · 숫자는 SEC 공시값")
    cx,cy,rx,ry=760,540,520,270
    nodes=[("프런티어 모델","연 13회 발표","y"),("제품 표면 확장","Code·Cowork·Tag","p"),("엔터프라이즈 도입","10만$+ 고객 11,900+","c"),("매출 성장","9M +1,206%","l"),("컴퓨트 투자","9M $18.8B","v")]
    P=[(cx+rx*math.cos(-math.pi/2+i*2*math.pi/5),cy+ry*math.sin(-math.pi/2+i*2*math.pi/5)) for i in range(5)]
    for i in range(5):
        a,b=P[i],P[(i+1)%5]; p=eout(prog(t,1.0+i*1.0,0.7))
        if p>0:
            s=(a[0]+(b[0]-a[0])*.3,a[1]+(b[1]-a[1])*.3); e=(a[0]+(b[0]-a[0])*(.3+.4*p),a[1]+(b[1]-a[1])*(.3+.4*p))
            d.line([s,e],fill=INK,width=10)
            ang=math.atan2(e[1]-s[1],e[0]-s[0]); L=30
            d.polygon([e,(e[0]-L*math.cos(ang-0.5),e[1]-L*math.sin(ang-0.5)),(e[0]-L*math.cos(ang+0.5),e[1]-L*math.sin(ang+0.5))],fill=INK)
    for i,(a,b,c) in enumerate(nodes):
        popbox(d,t,0.4+i*1.0,P[i][0]-170,P[i][1]-70,340,140,c,[(a,30,"k"),(b,24,"b")],sh=10)
    popbox(d,t,5.6,1470,380,400,300,"w",[("NRR 약 900%",44,"k"),("기존 고객이 1년 새 약 9배 사용",26,"b")])
def s_price(d,t,D):
    title(d,t,"상장 후 주가: 공모가 아래로 갔다가 +89%까지","ANT 종가(USD) · 점선 = 공모가 $83")
    box(d,70,210,1130,650,"w",sh=12)
    import sys; sys.path.insert(0,"/home/claude/ant"); from data import PRICES
    px=[p[2] for p in PRICES]
    ds=[p[0][5:].replace("-","/") for p in PRICES]
    N=len(px)-1; X=lambda i:180+i*(980/N); Y=lambda v:800-(v-60)/(170-60)*520
    for v in range(60,171,20): d.line([140,Y(v),1170,Y(v)],fill=(225,225,225),width=2); text(d,(130,Y(v)),str(v),22,"r",anchor="rm")
    for xx in range(140,1170,40): d.line([xx,Y(83),xx+22,Y(83)],fill=INK,width=5)
    p=prog(t,0.6,4.0); up=p*N; pts=[]
    for i in range(N+1):
        if i<=up: pts.append((X(i),Y(px[i])))
        elif i-1<up: f=up-(i-1); pts.append((X(i-1)+(X(i)-X(i-1))*f,Y(px[i-1])+(Y(px[i])-Y(px[i-1]))*f)); break
    if len(pts)>1: d.line(pts,fill=C["p"],width=10,joint="curve")
    for i in range(N+1):
        if i<=up: d.rectangle([X(i)-9,Y(px[i])-9,X(i)+9,Y(px[i])+9],fill=WHITE,outline=INK,width=4)
        if i%3==0 or i==N: text(d,(X(i),815),ds[i],20,"r",anchor="ma")
    for i,(a,b,c) in enumerate([("+34.3%","상장일 시가 $111.50","y"),("$81.91","최저 종가(11/24)","l"),("+89.2%","12/24 종가 $157.05","c")]):
        popbox(d,t,1.0+i*2.0,1270,210+i*225,580,195,c,[(a,58,"k"),(b,26,"b")])
def s_valuation(d,t,D):
    title(d,t,"밸류에이션: 무엇과 비교하느냐에 따라","기준일 2026-12-25 (12/24 종가)")
    cs=[(2.10,"$","T","시가총액(Yahoo, 전체 클래스 포함 추정)","y",2),(59.5,"","x","시가총액 ÷ TTM 매출 $35.3B","p",1),(30.9,"","x","시가총액 ÷ 3분기 매출×4","c",1),(2.18,"","x","Series H 기업가치 $965B 대비","l",2)]
    for i,(v,pre,suf,lab,c,dec) in enumerate(cs):
        x=70+(i%2)*900; y=215+(i//2)*300; t0=0.5+i*1.3
        if popbox(d,t,t0,x,y,860,260,c):
            if prog(t,t0,0.45)>0.6:
                text(d,(x+34,y+30),fmt_count(v,prog(t,t0+0.15,1.2),dec,pre,suf),84,"k"); text(d,(x+36,y+165),lab,28,"b")
    popbox(d,t,6.5,70,830,1780,50,"w",[("시가총액은 원문 미대조 추정치 · '3분기×4'는 계절성 미반영 단순 연환산",22,"b")],sh=6)
def s_risks(d,t,D):
    title(d,t,"리스크와 관전 포인트")
    rs=[("규제","6월 미 정부 지시로 모델 접근 18일 중단 전례","p"),("비용","9M2026 컴퓨트·인프라 $18.8B — 매출의 57%","o"),("회계","공정가치 손실 $94.3B — 주가 상승 시 다시 커질 수 있음","v"),("일회성","FY2025 Bartz 저작권 합의금 $1.5B","c"),("수급","보호예수 1차 해제(12/15)·다음 1/5(보도), 나스닥100 편입(12/21)","y"),("지배구조","주식 클래스 A·N·T·E·F 다중 구조, 공익법인(PBC)","l")]
    for i,(a,b,c) in enumerate(rs):
        y=190+i*112; p=eout(prog(t,0.5+i*0.9,0.5)); x=70-(1-p)*600
        if p>0: box(d,x,y,190,80,c,sh=8); text(d,(x+95,y+40),a,30,"k",anchor="mm"); text(d,(x+230,y+22),b,28,"b")
    if popbox(d,t,6.2,1330,190,520,620,"y"):
        if prog(t,6.2,0.45)>0.6:
            text(d,(1360,215),"관전 포인트",40,"k")
            for i,s in enumerate(["분기 조정영업이익률 10% 이상 유지","컴퓨트/매출 50% 아래로","NRR 둔화 속도"]):
                if t>6.8+i*0.6: mtext(d,1360,300+i*150,"■ "+s,30,450)
def s_closing(d,t,D):
    d.rectangle([0,10,W,H],fill=C["c"]); title(d,t,"정리")
    ls=[("Anthropic은 2026년에 '모델 회사'에서 '제품·플랫폼 회사'로 바뀌었다","w"),("영업 기준은 흑자 문턱(조정 +12%), 순손실의 대부분은 평가손실","y"),("다음 확인: 조정이익률 10%, 컴퓨트 비율 50% 아래, NRR 둔화 속도","p")]
    for i,(s,c) in enumerate(ls): popbox(d,t,0.6+i*2.2,70,220+i*200,1780,160,c,[(f"{i+1}.  "+s,38,"k")])
    popbox(d,t,8.5,70,820,900,70,"w",[("교육용 분석 · 투자 권유 아님",30,"k")],sh=8)
SCENES={k:globals()["s_"+k] for k in SRC}
