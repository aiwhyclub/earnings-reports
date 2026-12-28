import time,sys,json,warnings;warnings.filterwarnings('ignore')
sys.path.insert(0,'/home/claude/vid')
import torch,soundfile as sf
torch.set_num_threads(2)
from omnivoice import OmniVoice
from script import S
SR=int(sys.argv[1])
m=OmniVoice.from_pretrained('/home/claude/ov/model',device_map='cpu',dtype=torch.float32)
ref_txt=dict(S)['kpis']
for i,(k,txt) in enumerate(S):
    out=f'/home/claude/ov/o{i:02d}.wav'
    import os
    if os.path.exists(out): print(k,'exists',flush=True); continue
    if k=='kpis': 
        import shutil; shutil.copy('t_kpis.wav',out); print(k,'copied',flush=True); continue
    t=time.time()
    a=m.generate(text=txt,language='ko',ref_audio='/home/claude/ov/t_kpis.wav',ref_text=ref_txt,num_step=16)
    x=a[0]; x=x.squeeze().cpu().numpy() if hasattr(x,'cpu') else x.squeeze()
    sf.write(out,x,SR); print(k,round(time.time()-t,1),round(len(x)/SR,2),flush=True)
print('ALL_DONE',flush=True)
