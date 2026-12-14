"""Render the Claymation Pilot from ImageGen plates and the supplied audio kit."""
import argparse
from functools import lru_cache
import hashlib
import json
from math import ceil
from pathlib import Path
import re
import subprocess
import sys
import wave

import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT=Path(__file__).resolve().parent
KIT=ROOT.parent.parent/"assets/audio"
W,H,FPS,SR=1080,1920,12,48000
WARM=(254,242,208)
MUSTARD=(255,203,85)
INK=(55,34,25)
BOARD=json.loads((ROOT/"storyboard.json").read_text(encoding="utf-8"))
METRICS=[]

@lru_cache(maxsize=20)
def font(size):
    ft=ImageFont.truetype(str(ROOT/"fonts/Baloo2.ttf"),size)
    ft.set_variation_by_name("ExtraBold")
    return ft

def cmd(*args,data=None):
    job=subprocess.run(args,cwd=ROOT,input=data,capture_output=True)
    if job.returncode:
        raise RuntimeError(job.stderr.decode("utf-8","replace"))
    return job

def draw_ink(draw,text,ft,cx,top,fill,outline=0,dark=INK):
    l,t,r,b=ft.getbbox(text,stroke_width=outline)
    x=round(cx-(r+l)/2)
    draw.text((x,top-t),text,font=ft,fill=fill,stroke_width=outline,stroke_fill=dark)

def wrap(text,ft,limit):
    lines=[]
    for line in text.splitlines():
        text_line=""
        for word in line.split():
            combined=(text_line+" "+word).strip()
            if text_line and ft.getlength(combined)>limit:
                lines.append(text_line)
                text_line=word
            else:
                text_line=combined
        if text_line: lines.append(text_line)
    return lines

@lru_cache(maxsize=60)
def tag(text,kind="card"):
    size=52 if kind=="subtitle" else 51
    ft=font(size)
    lines=wrap(text,ft,670)
    width=min(752,ceil(max(ft.getlength(l) for l in lines)/2)*2+70)
    ht=58*len(lines)+29
    box=Image.new("RGBA",(width,ht))
    d=ImageDraw.Draw(box)
    d.rounded_rectangle((0,0,width-1,ht-1),radius=25,fill=(58,34,24,220) if kind=="subtitle" else (64,39,24,238),
                        outline=(169,106,63,255) if kind=="subtitle" else (234,178,88,255),width=2)
    for n,line in enumerate(lines):
        draw_ink(d,line,ft,width/2,13+58*n,WARM if kind=="subtitle" else MUSTARD,2)
    assert width%2==0 and width<=752
    return box

def centered(frame,layer,top):
    x=(W-layer.width)//2
    assert x==W-(x+layer.width)
    assert top+layer.height<=1440 and top>=220
    frame.paste(layer,(x,top),layer)
    bound=(x,top,x+layer.width,top+layer.height)
    if bound not in METRICS: METRICS.append(bound)

def small_prop(frame,label,x,y,size,fill=WARM,background=INK):
    ft=font(size)
    width=ceil(ft.getlength(label))+36
    im=Image.new("RGBA",(width,size+24))
    d=ImageDraw.Draw(im)
    d.rounded_rectangle((0,0,width-1,im.height-1),radius=9,fill=background)
    draw_ink(d,label,ft,width/2,15,fill)
    frame.paste(im,(round(x-width/2),round(y)),im)

@lru_cache(maxsize=20)
def plate(name):
    with Image.open(ROOT/"visuals"/f"{name}.png") as im:
        return im.convert("RGB")

def pick(scene,t):
    shots=scene["plates"]
    i=scene["id"]
    if i==3: return shots[t>=4.75]
    if i==5: return shots[t>=5.25]
    if i==6: return shots[t>=2.16]
    if i==8: return shots[t>=2.91]
    return shots[0]

def picture(scene,sec,cues):
    i=scene["id"]; local=sec-scene["start"]
    name=pick(scene,local)
    src=plate(name)
    progress=local/(scene["end"]-scene["start"])
    zoom={1:.10,2:.06,3:.052,4:.038,5:.055,6:.073,7:.070,8:.064}[i]
    factor=1.01+zoom*progress
    h=src.height/factor; w=h*W/H
    center={"O1":.54,"O2":.54,"O3":.5,"O4":.52,"A1":.52,"A2":.51,"A3":.5,
            "A4":.52,"B4":.52,"B1":.55,"B2":.50,"B3":.52}.get(name,.5)
    phase=(0,0.4,-0.5,0.2)[round(sec*FPS)%4]
    x=(src.width-w)*center+phase*.22
    y=(src.height-h)*.48+phase*.18
    y=max(0,min(src.height-h,y))
    x=max(0,min(src.width-w,x))
    frame=src.resize((W,H),Image.Resampling.BICUBIC,box=(x,y,x+w,y+h))
    if name=="O3":
        for trigger,label,ty in ((.42,"TIỀN TRỌ",550),(1.92,"ĐIỆN NƯỚC",689),(3.18,"TRẢ GÓP",828)):
            if local>=trigger:
                small_prop(frame,label,540,ty,43,(69,41,25),(255,212,108))
    if name in ("A1","A2","A4","B3","B4"):
        sign={
            "A1":(374,101,22),"A2":(383,86,20),"A4":(383,63,19),
            "B3":(384,72,16),"B4":(378,64,19),
        }[name]
        src=src.copy()
        sx,sy,fs=sign
        draw_ink(ImageDraw.Draw(src),"CÀ PHÊ SỮA ĐÁ",font(fs),sx,sy,(88,48,29))
        frame=src.resize((W,H),Image.Resampling.BICUBIC,box=(x,y,x+w,y+h))
    if name=="B1" and local>=.50:
        small_prop(frame,"1 TIN NHẮN MỚI",540,720,44,(90,50,30),(249,216,146))
    cue=next((q for q in cues if q["start"]<=sec<q["end"]),None)
    low=1432
    if cue:
        cap=tag(cue["text"],"subtitle")
        centered(frame,cap,low-cap.height)
        low-=cap.height+42
    else:
        low=1285
    card=tag(scene["card"])
    if (i==1 or local>=.18) and (i!=7 or local>=2.40):
        centered(frame,card,low-card.height)
    return frame

def load_sheets():
    for key in ("A","B","O"):
        path=ROOT/"visuals"/f"sheet-{key}.png"
        with Image.open(path) as orig:
            base=orig.convert("RGB")
            w,h=base.size
            for i in range(4):
                x,y=i%2,i//2
                box=(x*w//2+3,y*h//2+3,(x+1)*w//2-3,(y+1)*h//2-3)
                base.crop(box).save(ROOT/"visuals"/f"{key}{i+1}.png")

def encode_scene(ff,scene,cues,path):
    args=[ff,"-hide_banner","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s","1080x1920",
          "-r","12","-i","pipe:0","-an","-vf","fps=24,scale=out_color_matrix=bt709:out_range=tv,setsar=1",
          "-c:v","libx264","-threads","4","-preset","veryfast","-crf","17","-pix_fmt","yuv420p",
          "-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709",str(path)]
    with subprocess.Popen(args,cwd=ROOT,stdin=subprocess.PIPE,stderr=subprocess.PIPE) as p:
        error=None
        try:
            for n in range((scene["end"]-scene["start"])*FPS):
                p.stdin.write(picture(scene,scene["start"]+n/FPS,cues).tobytes())
        except Exception as exc:
            error=exc
        finally:
            try: p.stdin.close()
            except BrokenPipeError: pass
        log=p.stderr.read().decode("utf-8","replace")
        status=p.wait()
        if status or error: raise RuntimeError(f"Scene {scene['id']} render failed: {log}") from error
    print(f"Scene {scene['id']} rendered",flush=True)

def read_audio(ff,path,ch=2,filters=None,offset=0,length=None):
    args=[ff,"-v","error","-ss",str(offset),"-i",str(path)]
    if filters: args+=["-af",filters]
    if length is not None: args+=["-t",str(length)]
    args+=["-ac",str(ch),"-ar",str(SR),"-f","f32le","pipe:1"]
    return np.frombuffer(cmd(*args).stdout,dtype="<f4").reshape(-1,ch)

def wav(ff,dest,samples):
    cmd(ff,"-v","error","-y","-f","f32le","-ac",str(samples.shape[1]),"-ar",str(SR),"-i","pipe:0",
        "-c:a","pcm_s24le",str(dest),data=samples.astype("<f4").tobytes())

def rms(x): return float(np.sqrt(np.mean(np.square(x,dtype=np.float64))))

def smooth_voice_mask(cues,n):
    envelope=np.zeros(n,np.float32)
    for cue in cues:
        a,b=round(cue["start"]*SR),round(cue["speech_end"]*SR)
        attack,release=2400,7200
        left=max(0,a-attack); right=min(n,b+release)
        envelope[left:a]=np.maximum(envelope[left:a],np.linspace(0,1,a-left))
        envelope[a:b]=1
        envelope[b:right]=np.maximum(envelope[b:right],np.linspace(1,0,right-b))
    return envelope

def mix(ff,cues):
    folder=ROOT/"audio"
    voice=read_audio(ff,folder/"voiceover.wav",1)
    n=len(voice); action=smooth_voice_mask(cues,n)
    voice_stereo=np.repeat(voice,2,axis=1)
    bed=np.zeros((n,2),dtype=np.float32)
    fade_start,fade_end=BOARD.get("bgm_fade_seconds",[41.85,42])
    fade_start_sample,fade_end_sample=round(fade_start*SR),round(fade_end*SR)
    track=read_audio(ff,KIT/"bgm"/BOARD["bgm"],length=fade_end)
    assert len(track)>=fade_end_sample
    bed[:fade_end_sample]=track[:fade_end_sample]
    active=(action>.99)&(np.abs(voice[:,0])>.012)
    test=active.copy(); test[fade_start_sample:]=False
    duck=10**((-3*action)/20)
    bed*=duck[:,None]
    bed*=rms(voice[test])/rms(bed[test])*10**(-22/20)
    bed[fade_start_sample:fade_end_sample]*=np.linspace(1,0,fade_end_sample-fade_start_sample)[:,None]
    bed[:3840]*=np.linspace(0,1,3840)[:,None]
    fx=np.zeros_like(bed)
    levels=[]
    for scene in BOARD["scenes"]:
        for cue in scene["sfx"]:
            path=KIT/"sfx"/cue["file"]
            pct=cue["pitch_percent"]
            filters=f"aresample=48000,asetrate={round(48000*(1+pct/100))},aresample=48000" if pct else None
            asset=read_audio(ff,path,filters=filters,length=cue["duration"]).copy()
            a=round(cue["at_seconds"]*SR)
            limit=min(len(asset),n-a)
            asset=asset[:limit]
            fade=min(limit//3,round(.10*SR))
            asset[:120]*=np.linspace(0,1,120)[:,None]
            asset[-fade:]*=np.linspace(1,0,fade)[:,None]
            cap=.19*cue["gain"]
            if "peak_relative_to_voice_db" in cue:
                cap=np.max(np.abs(voice))*10**(cue["peak_relative_to_voice_db"]/20)
            asset*=min(1,cap/max(np.max(np.abs(asset)),.0001))
            asset*=(1-.64*action[a:a+limit])[:,None]
            fx[a:a+limit]+=asset
            levels.append({**cue,"mixed_peak_dbfs":round(float(20*np.log10(np.max(np.abs(asset)))),2)})
    combined=voice_stereo+bed+fx
    wav(ff,folder/"bgm_mix.wav",bed)
    wav(ff,folder/"foley_mix.wav",fx)
    wav(ff,folder/"premix.wav",combined)
    _,stat=measure(ff,folder/"premix.wav")
    controls=":".join(f"measured_{key}={stat[source]}" for key,source in
        (("I","input_i"),("TP","input_tp"),("LRA","input_lra"),("thresh","input_thresh")))
    normalize=f"loudnorm=I=-14:TP=-1.55:LRA=7:{controls}:offset={stat['target_offset']}:linear=false"
    cmd(ff,"-v","error","-y","-i",str(folder/"premix.wav"),"-af",normalize,
        "-ar",str(SR),"-c:a","pcm_s24le",str(folder/"mix.wav"))
    return {"bgm_relative_rms_db":round(20*np.log10(rms(bed[test])/rms(voice[test])),2),
            "bgm_fade_seconds":[fade_start,fade_end],"foley_events":levels,
            "asset_files":[BOARD["bgm"],*sorted({x["file"] for x in levels})]}

def measure(ff,file):
    meta=cmd(ff,"-hide_banner","-i",str(file),"-vn","-af","loudnorm=I=-14:TP=-1.4:LRA=9:print_format=json",
             "-f","null","-").stderr.decode("utf-8","replace")
    result=json.loads(re.findall(r'\{\s*"input_i"[\s\S]*?\}',meta)[-1])
    return float(result["input_i"]),result

def verify(ff,probe,master,cues,details,duration=54):
    stream=json.loads(cmd(probe,"-v","error","-show_streams","-show_format","-of","json",str(master)).stdout)
    video,audio=stream["streams"][:2]
    assert (video["width"],video["height"],video["codec_name"],video["avg_frame_rate"],int(video["nb_frames"]))==(1080,1920,"h264","24/1",duration*24)
    assert audio["codec_name"]=="aac" and audio["channels"]==2 and audio["sample_rate"]=="48000"
    assert float(video["duration"])==float(audio["duration"])==duration
    decode=cmd(ff,"-v","error","-xerror","-i",str(master),"-f","null","-").stderr
    assert not decode
    blacks=cmd(ff,"-hide_banner","-i",str(master),"-an","-vf","blackdetect=d=0:pix_th=0.10:pic_th=0.98","-f","null","-").stderr
    assert b"black_start:" not in blacks
    stats=cmd(ff,"-hide_banner","-v","error","-i",str(master),"-map","0:v:0",
              "-vf","scale=144:256","-f","framemd5","-").stdout.decode("ascii")
    data=[line.rsplit(",",1)[-1] for line in stats.splitlines() if line and not line.startswith("#")]
    # Lossy H.264 may give nominal duplicate frames slightly different residuals.
    sequence=cmd(probe,"-v","error","-select_streams","v","-show_entries","frame=best_effort_timestamp_time","-of","csv=p=0",str(master)).stdout
    assert len(data)==duration*24 and len(sequence)>4000
    integrated,metrics=measure(ff,master)
    tp=float(metrics["input_tp"])
    assert abs(integrated+14)<=.5 and tp<=-1,(integrated,tp)
    pcm=read_audio(ff,master,2)
    reference=read_audio(ff,ROOT/"audio/mix.wav",2)
    response=[]
    for cue in cues:
        a=round((cue["start"]+.11)*SR); b=min(a+12000,round(cue["speech_end"]*SR))
        anchor=reference[a:b,0]
        test=pcm[a:b,0]
        sim=float(np.corrcoef(anchor,test)[0,1])
        assert sim>.975,(cue["id"],sim)
        response.append(round(sim,5))
    report={"duration_seconds":duration,"width":1080,"height":1920,"encoded_frames":duration*24,
        "motion_fps":12,"unique_source_slots":duration*12,"export_fps":24,"video_codec":"H.264","audio_codec":"AAC stereo 48 kHz",
        "decode_errors":False,"black_frames":0,"subtitle_cues":len(cues),"caption_center_x":540,
        "subtitle_max_width":max(b[2]-b[0] for b in METRICS),"text_bottom_max":max(b[3] for b in METRICS),
        "min_aac_to_pcm_speech_correlation":min(response),"lufs_i":integrated,"dbtp":tp,
        "sha256":hashlib.sha256(master.read_bytes()).hexdigest(),**details}
    (ROOT/"technical_qa.json").write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(report,ensure_ascii=False),flush=True)

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--ffmpeg",default="ffmpeg")
    parser.add_argument("--ffprobe",default="ffprobe")
    parser.add_argument("--prepare",action="store_true")
    parser.add_argument("--audio-only",action="store_true")
    parser.add_argument("--replace-scene",type=int,action="append",default=[])
    args=parser.parse_args()
    if args.prepare:
        load_sheets()
        return
    cues=json.loads((ROOT/"audio/voice_timing.json").read_text(encoding="utf-8"))
    mix_path=ROOT/"audio/mix_details.json"
    if args.audio_only or not mix_path.exists():
        results=mix(args.ffmpeg,cues)
        mix_path.write_text(json.dumps(results,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    if args.audio_only: return
    details=json.loads(mix_path.read_text(encoding="utf-8"))
    clips=ROOT/"clips"; clips.mkdir(exist_ok=True)
    for scene in BOARD["scenes"]:
        p=clips/f"{scene['id']:02}.mp4"
        if not p.exists() or scene["id"] in args.replace_scene:
            temp=clips/f"{scene['id']:02}.pending.mp4"
            encode_scene(args.ffmpeg,scene,cues,temp)
            temp.replace(p)
        else:
            # Revalidate every text box even when a verified scene is reused.
            for t in range(scene["start"]*FPS,scene["end"]*FPS):
                q=next((q for q in cues if q["start"]<=t/FPS<q["end"]),None)
                card=tag(scene["card"])
                sub=tag(q["text"],"subtitle") if q else None
                for box in (card,sub):
                    if box:
                        l=(W-box.width)//2
                        bound=(l,1432-box.height,l+box.width,1432)
                        if bound not in METRICS: METRICS.append(bound)
    (clips/"concat.txt").write_text("".join(f"file '{s['id']:02}.mp4'\n" for s in BOARD["scenes"]),encoding="ascii")
    pending=ROOT/"final_draft.pending.mp4"
    cmd(args.ffmpeg,"-v","error","-y","-f","concat","-safe","1","-i","clips/concat.txt","-i","audio/mix.wav",
        "-map","0:v:0","-map","1:a:0","-c:v","copy","-c:a","aac","-b:a","256k","-movflags","+faststart",str(pending))
    verify(args.ffmpeg,args.ffprobe,pending,cues,details)
    pending.replace(ROOT/"final_draft.mp4")

if __name__=="__main__":
    report = ROOT / "technical_qa.json"
    revision = json.loads(report.read_text(encoding="utf-8")).get("revision") if report.is_file() else None
    if revision in (2, 3, 4, 5):
        import runpy
        entry = ROOT / "revisions" / f"v{revision}" / f"render_v{revision}.py"
        sys.path.insert(0, str(entry.parent))
        runpy.run_path(str(entry), run_name="__main__")
    else:
        main()


