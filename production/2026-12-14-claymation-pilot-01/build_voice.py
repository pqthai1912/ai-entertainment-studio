"""Build timed Vietnamese voice and subtitles from the locked production script."""
from pathlib import Path
import json,re,subprocess,sys,wave
import numpy as np

ROOT=Path(__file__).resolve().parent
SR=48000
FF=sys.argv[1] if len(sys.argv)>1 else "ffmpeg"
story=json.loads((ROOT/"storyboard.json").read_text(encoding="utf-8"))
out=ROOT/"audio"; out.mkdir(exist_ok=True)
(out/"takes").mkdir(exist_ok=True)
master=np.zeros(54*SR,np.float32)
model=None
cues=[]

def write(path,pcm):
    with wave.open(str(path),"wb") as w:
        w.setparams((1,2,SR,0,"NONE","not compressed"))
        w.writeframes(np.round(np.clip(pcm,-1,1)*32767).astype("<i2").tobytes())

def fit(signal, maximum):
    blocks=signal[:len(signal)//480*480].reshape(-1,480).astype(np.float64)
    active=np.flatnonzero(np.sqrt(np.mean(blocks*blocks,axis=1))>.003)
    if len(active)==0: raise ValueError("TTS yielded no speech")
    start=max(0,int(active[0])*480-960)
    end=min(len(signal),(int(active[-1])+1)*480+1440)
    signal=signal[start:end]
    if len(signal)>maximum*SR:
        rate=len(signal)/(maximum*SR)*1.008
        result=subprocess.run([FF,"-v","error","-f","f32le","-ar",str(SR),"-ac","1","-i","pipe:0",
                "-af",f"atempo={rate:.6f}","-f","f32le","pipe:1"],input=signal.astype("<f4").tobytes(),
                capture_output=True,check=True)
        signal=np.frombuffer(result.stdout,dtype="<f4").copy()
    rms=np.sqrt(np.mean(signal**2))
    signal=signal*min(.132/max(rms,.001),.79/np.max(np.abs(signal)))
    f=min(240,len(signal)//4)
    signal[:f]*=np.linspace(0,1,f)
    signal[-f:]*=np.linspace(1,0,f)
    return signal

def srt_time(sec):
    n=round(sec*1000)
    return f"{n//3600000:02}:{n//60000%60:02}:{n//1000%60:02},{n%1000:03}"

starts=[.37,3.26,11.14,19.39,27.29,35.08,42.72,50.03]
end_limit=[2.96,10.77,18.74,26.48,34.55,41.53,48.01,53.50]
for scene,start,end in zip(story["scenes"],starts,end_limit,strict=True):
    i=scene["id"]
    parts=re.findall(r"[^.!?]+[.!?]+|[^.!?]+$",scene["voiceover"])
    parts=[p.strip() for p in parts]
    raw=[]
    for j,line in enumerate(parts,1):
        source=out/"takes"/f"{i:02d}-{j:02d}.wav"
        if not source.exists():
            if model is None:
                from vieneu import Vieneu
                model=Vieneu(device="cpu",backend="onnx",threads=4)
            pcm=model.infer(line,voice=story["voice_presets"][scene["speaker"]],temperature=.29,max_new_frames=205)
            if len(pcm)<SR//2 or not np.isfinite(pcm).all(): raise RuntimeError(f"Invalid speech in scene {i}")
            write(source,pcm)
        with wave.open(str(source),"rb") as clip:
            raw.append(np.frombuffer(clip.readframes(clip.getnframes()),dtype="<i2").astype(np.float32)/32768)
    gap=.12 if i==1 else (.32 if i==7 else .20)
    total=end-start-gap*(len(parts)-1)
    lengths=np.array([len(x) for x in raw],dtype=np.float64)/SR
    fitted=[fit(p,total*l/lengths.sum()) for p,l in zip(raw,lengths,strict=True)]
    for j,(line,pcm) in enumerate(zip(parts,fitted,strict=True)):
        if i==1 and j==1:
            start=max(start,1.51)
        if i==6 and j==1:
            start=max(start,36.95)
        a=round(start*SR); b=a+len(pcm)
        assert b<=scene["end"]*SR
        master[a:b]=pcm
        cue_end=min(b/SR+.09,scene["end"])
        cues.append({"id":len(cues)+1,"scene":i,"speaker":scene["speaker"],"start":a/SR,
                     "speech_end":b/SR,"end":cue_end,"text":line})
        print(f"{i:02d} {a/SR:05.2f}–{b/SR:05.2f} {line}",flush=True)
        start=b/SR+gap
if model: model.close()
assert all(b["start"]>=a["end"] for a,b in zip(cues,cues[1:]))
write(out/"voiceover.wav",master)
(ROOT/"subtitles.srt").write_text("\n".join(f"{q['id']}\n{srt_time(q['start'])} --> {srt_time(q['end'])}\n{q['text']}\n" for q in cues),encoding="utf-8")
(out/"voice_timing.json").write_text(json.dumps(cues,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")

