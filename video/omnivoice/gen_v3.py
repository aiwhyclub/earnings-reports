import time,sys,os,shutil,warnings;warnings.filterwarnings('ignore')
sys.path.insert(0,'/home/claude/vid3')
import torch,soundfile as sf
torch.set_num_threads(2)
from omnivoice import OmniVoice
from script import S
CH={"cover","kpis","models","features","price","valuation"}
REF_TXT="핵심은 세 가지입니다. 올해 아홉 달 매출은 삼백삼십이억 달러, 회사 기준 조정영업이익률은 플러스 십이 퍼센트, 그리고 십이월 십일일 종가는 공모가보다 사십육 퍼센트 높은 백이십일 달러였습니다."
for i,(k,_) in enumerate(S):
    if k not in CH: shutil.copy(f'/home/claude/ov/o{i:02d}.wav',f'/home/claude/ov3/o{i:02d}.wav')
m=OmniVoice.from_pretrained('/home/claude/ov/model',device_map='cpu',dtype=torch.float32)
for i,(k,txt) in enumerate(S):
    out=f'/home/claude/ov3/o{i:02d}.wav'
    if k not in CH or os.path.exists(out): continue
    t=time.time()
    a=m.generate(text=txt,language='ko',ref_audio='/home/claude/ov/t_kpis.wav',ref_text=REF_TXT,num_step=16)
    x=a[0]; x=x.squeeze().cpu().numpy() if hasattr(x,'cpu') else x.squeeze()
    sf.write(out+'.tmp.wav',x,24000); os.replace(out+'.tmp.wav',out); print(k,round(time.time()-t,1),round(len(x)/24000,2),flush=True)
print('ALL_DONE',flush=True)
