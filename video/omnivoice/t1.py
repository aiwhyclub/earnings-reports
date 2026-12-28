import time,sys,warnings;warnings.filterwarnings('ignore')
sys.path.insert(0,'/home/claude/vid')
import torch,soundfile as sf
torch.set_num_threads(2)
from omnivoice import OmniVoice
from script import S
t=time.time(); m=OmniVoice.from_pretrained('/home/claude/ov/model',device_map='cpu',dtype=torch.float32); print('load',round(time.time()-t,1))
txt=dict(S)['kpis']
t=time.time(); a=m.generate(text=txt,language='ko',instruct='male, middle-aged, moderate pitch',num_step=16)
print('gen',round(time.time()-t,1),type(a), getattr(a[0],'shape',None) if isinstance(a,list) else getattr(a,'shape',None))
x=a[0] if isinstance(a,list) else a
x=x.squeeze().cpu().numpy() if hasattr(x,'cpu') else x.squeeze()
sf.write('t_kpis.wav',x,24000); print('dur',len(x)/24000)
