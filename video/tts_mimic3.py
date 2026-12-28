import sherpa_onnx, soundfile as sf, subprocess, json
from script import S
d="/home/claude/tts/vits-mimic3-ko_KO-kss_low"
tts=sherpa_onnx.OfflineTts(sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(vits=sherpa_onnx.OfflineTtsVitsModelConfig(model=f"{d}/ko_KO-kss_low.onnx",lexicon="",tokens=f"{d}/tokens.txt",data_dir=f"{d}/espeak-ng-data"),num_threads=2)))
durs={}
for i,(k,t) in enumerate(S):
    a=tts.generate(t,sid=0,speed=1.0); sf.write(f"n{i:02d}_raw.wav",a.samples,a.sample_rate)
    subprocess.run(["ffmpeg","-y","-v","error","-i",f"n{i:02d}_raw.wav","-af","atempo=1.3,loudnorm=I=-16:TP=-1.5:LRA=11","-ar","44100","-ac","1",f"n{i:02d}.wav"],check=True)
    out=subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f"n{i:02d}.wav"],capture_output=True,text=True).stdout
    durs[k]=float(out); print(k,len(t),round(float(out),2))
json.dump(durs,open("durs.json","w")); print("TOTAL speech",round(sum(durs.values()),1),"chars",sum(len(t) for _,t in S))
