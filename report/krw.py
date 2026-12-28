import re
FX=1338.20
def won(w):
    a=abs(w); s='-' if w<0 else ''
    if a>=1e12:
        v=a/1e12; t=(f"{v:,.0f}" if v>=1000 else f"{v:,.1f}".rstrip('0').rstrip('.'))+'조 원'
    elif a>=1e8:
        v=a/1e8; t=(f"{v:,.0f}" if v>=100 else f"{v:,.1f}".rstrip('0').rstrip('.'))+'억 원'
    else: t=f"{round(a):,}원"
    return s+t
krw=lambda usd: won(usd*FX)
U={'T':1e12,'B':1e9,'M':1e6,'K':1e3}; HU={'조':1e12,'억':1e8,'천만':1e7,'백만':1e6,'만':1e4,'천':1e3}
NUM=r'(\d+(?:,\d{3})*(?:\.\d+)?)'; DONE=r'(?!\s?\([-\d,.~]+(?:조|억)?\s?원\))'
RX=re.compile(r'(-?)\$'+NUM+r'(?:~'+NUM+r')?([TBMK])?(\+)?(?![\d~TBMK+]|[.,]\d)'+DONE)
RH=re.compile(NUM+r'\s?(조|억|천만|백만|만|천)?\s?달러'+DONE)
n=lambda s: float(s.replace(',',''))
def _rx(m):
    neg,a,b,u,_=m.groups(); k=U.get(u,1); sg=-1 if neg else 1
    w1=krw(sg*n(a)*k)
    if b:
        w2=krw(sg*n(b)*k); u1=re.sub(r'^[-\d,.]+','',w1); u2=re.sub(r'^[-\d,.]+','',w2)
        return f"{m.group(0)} ({w1[:len(w1)-len(u1)]+'~'+w2 if u1==u2 else w1+'~'+w2})"
    return f"{m.group(0)} ({w1})"
def conv(t):
    t=RX.sub(_rx,t)
    return RH.sub(lambda m:f"{m.group(0)} ({krw(n(m.group(1))*HU.get(m.group(2),1))})",t)
