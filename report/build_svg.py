from features import F
from data import TIMELINE
W,H=1600,800; L=210; R=1560; mw=(R-L)/12
def x(d): m=int(d[5:7]); day=int(d[8:10]); return L+(m-1+ (day-1)/31)*mw
lanes=[("모델",180,"#FF6B9D"),("제품·플랫폼",390,"#FFD23F"),("자본시장",610,"#4CC9F0")]
o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="Malgun Gothic, Apple SD Gothic Neo, Noto Sans KR, Arial, sans-serif">',
f'<rect width="{W}" height="{H}" fill="#FFFDF5"/>',
'<text x="40" y="54" font-size="32" font-weight="800" fill="#111">Claude 2026: 모델 · 제품 · 상장 3트랙 타임라인</text>',
'<text x="40" y="84" font-size="15" fill="#444">출처: Anthropic 뉴스룸 · claude.com changelog · SEC 공시 (날짜는 발표일 기준)</text>']
for i in range(12):
    xx=L+i*mw; o.append(f'<line x1="{xx}" y1="110" x2="{xx}" y2="740" stroke="#ddd" stroke-width="2"/>')
    o.append(f'<text x="{xx+mw/2}" y="770" text-anchor="middle" font-size="16" font-weight="700" fill="#111">{i+1}월</text>')
for name,y,c in lanes:
    o.append(f'<rect x="46" y="{y-34}" width="150" height="60" fill="#111"/><rect x="40" y="{y-40}" width="150" height="60" fill="{c}" stroke="#111" stroke-width="4"/>')
    o.append(f'<text x="115" y="{y-3}" text-anchor="middle" font-size="19" font-weight="800">{name}</text>')
    o.append(f'<line x1="{L}" y1="{y-10}" x2="{R}" y2="{y-10}" stroke="#111" stroke-width="4"/>')
# models lane: alternate labels above/below
models=[f for f in F if f[1]=="모델" and "고속" not in f[2]]
for i,f in enumerate(models):
    xx=x(f[0]); yy=170; ty=[yy-30,yy+40,yy+68][i%3]
    lbl=f[2].replace("Claude ","").replace(" (Haiku 4.5 대비 약 75% 저렴)","")
    o.append(f'<rect x="{xx-9}" y="{yy-19}" width="18" height="18" fill="#FF6B9D" stroke="#111" stroke-width="3"/>')
    o.append(f'<text x="{xx}" y="{ty}" text-anchor="middle" font-size="13" font-weight="700">{lbl}</text>')
prod=[("2026-04-17","Claude Design"),("2026-05-07","Office 앱 정식"),("2026-05-13","Small Business"),("2026-06-23","Claude Tag"),("2026-06-30","Claude Science"),("2026-07-07","Cowork 웹·모바일"),("2026-08-07","Code Auto 기본"),("2026-08-26","Chrome 정식"),("2026-09-16","Cowork+채팅 통합"),("2026-10-08","Docs·Slides·Design 정식"),("2026-10-15","Code Review 정식"),("2026-11-10","Data·Sheets"),("2026-12-01","Apple Watch"),("2026-12-21","3D Builds 베타")]
for i,(d,t) in enumerate(prod):
    xx=x(d); yy=380; lvl=i%3; ty=[yy-30,yy+40,yy+72][lvl]
    o.append(f'<rect x="{xx-9}" y="{yy-19}" width="18" height="18" fill="#FFD23F" stroke="#111" stroke-width="3"/>')
    o.append(f'<text x="{xx}" y="{ty}" text-anchor="middle" font-size="13" font-weight="700">{t}</text>')
cap=[("2026-02-12","02/12 Series G $380B",-30),("2026-05-28","05/28 Series H $965B",-30),("2026-06-01","06/01 S-1 비공개 제출",40),("2026-10-26","10/26 S-1 공개",-30),("2026-12-15","12/15 보호예수 해제",-30),("2026-12-21","12/21 나스닥100 편입",40)]
for d,t,dy in cap:
    xx=x(d); yy=600
    o.append(f'<rect x="{xx-9}" y="{yy-19}" width="18" height="18" fill="#4CC9F0" stroke="#111" stroke-width="3"/>')
    o.append(f'<text x="{xx}" y="{yy+dy}" text-anchor="middle" font-size="13" font-weight="700">{t}</text>')
for d in ["2026-11-10","2026-11-18","2026-11-19","2026-11-20"]:
    xx=x(d); o.append(f'<rect x="{xx-9}" y="581" width="18" height="18" fill="#4CC9F0" stroke="#111" stroke-width="3"/>')
o.append(f'<text x="{x("2026-11-20")+12}" y="640" text-anchor="end" font-size="13" font-weight="700">11/10 로드쇼 → 11/18 공모가 $83 → 11/19 나스닥 상장 → 11/20 종결</text>')
# callouts
o.append('<rect x="1176" y="22" width="380" height="72" fill="#111"/><rect x="1170" y="16" width="380" height="72" fill="#B8F35A" stroke="#111" stroke-width="4"/>')
o.append('<text x="1190" y="46" font-size="16" font-weight="800">9M2026 매출 $33.2B (+1,206%)</text><text x="1190" y="74" font-size="15">11/19 나스닥 상장 · 공모가 $83</text>')
o.append('<rect x="886" y="266" width="300" height="50" fill="#111"/><rect x="880" y="260" width="300" height="50" fill="#fff" stroke="#111" stroke-width="4"/><text x="894" y="291" font-size="14" font-weight="700">6/12~6/30 Fable 5 접근 중단 후 재배포</text>')
o.append('</svg>')
open("Claude2026_3트랙_다이어그램.svg","w").write("\n".join(o)); print("ok")
