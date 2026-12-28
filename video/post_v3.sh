set -e
cd /home/claude/vid3
python3 - <<'PY'
import subprocess,json
from script import S
d={}
for i,(k,_) in enumerate(S):
    src=f'/home/claude/ov3/o{i:02d}.wav'; out=f'n{i:02d}.wav'
    subprocess.run(['ffmpeg','-y','-v','error','-i',src,'-af','silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,atempo=1.3,loudnorm=I=-16:TP=-1.5:LRA=11','-ar','44100','-ac','1',out],check=True)
    d[k]=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',out]))
json.dump(d,open('durs.json','w')); print(d, round(sum(d.values())+1.4*16,1))
PY
( python3 render.py scenes cover timeline revenue netloss customers features price risks & python3 render.py scenes kpis offer compute margin models flywheel valuation closing & wait )
python3 - <<'PY'
import json,subprocess
from script import S
durs=json.load(open('durs.json')); keys=[k for k,_ in S]
la=open('alist.txt','w'); lv=open('vlist.txt','w')
for i,k in enumerate(keys):
    n=int(round((durs[k]+1.4)*30)); T=n/30
    subprocess.run(['ffmpeg','-y','-v','error','-i',f'n{i:02d}.wav','-af','adelay=500:all=1,apad','-t',f'{T:.4f}','-ar','44100','-ac','2','-c:a','pcm_s16le',f'a{i:02d}.wav'],check=True)
    la.write(f"file 'a{i:02d}.wav'\n"); lv.write(f"file 'sc_{k}.mp4'\n")
la.close(); lv.close()
PY
ffmpeg -y -v error -f concat -safe 0 -i alist.txt -c copy narr.wav
ffmpeg -y -v error -f concat -safe 0 -i vlist.txt -c copy video_only.mp4
ffmpeg -y -v error -i video_only.mp4 -i narr.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest -movflags +faststart out.tmp.mp4 && mv out.tmp.mp4 Anthropic_IPO_모션그래픽.mp4
ffprobe -v error -show_entries format=duration,size -of compact Anthropic_IPO_모션그래픽.mp4
echo POST_DONE
