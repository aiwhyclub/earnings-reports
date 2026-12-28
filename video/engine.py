from PIL import Image, ImageDraw, ImageFont
import math, re
W,H=1920,1080; FPS=30
INK=(17,17,17); BG=(255,253,245); WHITE=(255,255,255)
C={"y":(255,210,63),"p":(255,107,157),"c":(76,201,240),"l":(184,243,90),"v":(167,139,250),"o":(255,159,67),"w":WHITE,"k":INK,"bg":BG}
_fc={}
def font(sz,w="b"):
    k=(sz,w)
    if k not in _fc:
        path={"b":"/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc","k":"/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc","r":"/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"}[w]
        try: _fc[k]=ImageFont.truetype(path,sz,index=1)
        except OSError: _fc[k]=ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc",sz,index=1)
    return _fc[k]
def clamp(x,a=0,b=1): return max(a,min(b,x))
def prog(t,t0,d=0.5): return clamp((t-t0)/d)
def eout(x): return 1-(1-x)**3
def eback(x):
    c1=1.70158;c3=c1+1; return 1+c3*(x-1)**3+c1*(x-1)**2
def box(d,x,y,w,h,fill,sh=12,bw=5):
    if w<=2 or h<=2: return
    d.rectangle([x+sh,y+sh,x+w+sh,y+h+sh],fill=INK)
    d.rectangle([x,y,x+w,y+h],fill=C.get(fill,fill) if isinstance(fill,str) else fill,outline=INK,width=bw)
def text(d,xy,s,sz,w="b",fill=INK,anchor="la"):
    d.text(xy,s,font=font(sz,w),fill=fill,anchor=anchor)
def wrap(s,sz,maxw,w="b"):
    f=font(sz,w); out=[]; cur=""
    for ch in s:
        if f.getlength(cur+ch)>maxw and cur: 
            cut=cur.rfind(" ")
            if cut>len(cur)*0.5: out.append(cur[:cut]); cur=cur[cut+1:]+ch
            else: out.append(cur); cur=ch
        else: cur+=ch
    if cur: out.append(cur)
    return out
def mtext(d,x,y,s,sz,maxw,w="b",fill=INK,lh=1.3):
    for i,l in enumerate(wrap(s,sz,maxw,w)): text(d,(x,y+i*sz*lh),l,sz,w,fill)
def popbox(d,t,t0,x,y,w,h,fill,lines=(),dur=0.45,sh=12):
    """lines: list of (text,size,weight)"""
    p=prog(t,t0,dur)
    if p<=0: return False
    s=eback(p); dy=(1-eout(p))*60
    ww,hh=w*s,h*s; xx=x+(w-ww)/2; yy=y+(h-hh)/2+dy
    box(d,xx,yy,ww,hh,fill,sh=sh)
    if p>0.6:
        cy=y+dy+ (h-sum(sz*1.28 for _,sz,_ in lines))/2
        for s_,sz,wt in lines:
            for l in wrap(s_,sz,w-48,wt):
                text(d,(x+24,cy),l,sz,wt); cy+=sz*1.28
    return True
def title(d,t,s,sub=None):
    p=eout(prog(t,0.0,0.5)); x=70-(1-p)*400
    text(d,(x,48),s,58,"k")
    if sub: text(d,(x+4,132),sub,28,"b",fill=(80,80,80))
def fmt_count(val,p,dec=0,pre="",suf=""):
    v=val*eout(p); s=f"{v:,.{dec}f}"; return pre+s+suf
