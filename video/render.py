import sys, json, subprocess, os
from engine import *; from scenes import *; from script import S
durs=json.load(open("durs.json")); keys=[k for k,_ in S]
DUR={k:durs[k]+1.4 for k in keys}; GT=sum(DUR.values())
start={}; acc=0
for k in keys: start[k]=acc; acc+=DUR[k]
def draw(k,t):
    im=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(im)
    SCENES[k](d,t,DUR[k]); idx=keys.index(k)
    frame_common(d,k,t,DUR[k],durs[k],dict(S)[k],idx,len(keys),start[k]+t,GT)
    # fade in/out
    return im
def render_scene(k):
    n=int(round(DUR[k]*FPS)); tmp=f"sc_{k}.tmp.mp4"
    p=subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-preset","veryfast","-crf","20","-pix_fmt","yuv420p","-r",str(FPS),tmp],stdin=subprocess.PIPE)
    for i in range(n): p.stdin.write(draw(k,i/FPS).tobytes())
    p.stdin.close(); p.wait()
    if p.returncode==0: os.replace(tmp,f"sc_{k}.mp4")
if __name__=="__main__":
    if sys.argv[1]=="still":
        for spec in sys.argv[2:]:
            k,tt=spec.split("@"); draw(k,float(tt)).save(f"still_{k}.jpg",quality=85)
    else:
        for k in sys.argv[2:]: render_scene(k)
