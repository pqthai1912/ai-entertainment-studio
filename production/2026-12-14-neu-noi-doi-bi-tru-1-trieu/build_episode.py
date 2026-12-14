"""Render 14 vertical scenes, mix the score and narration, and verify the final draft."""
from argparse import ArgumentParser
from functools import lru_cache
from hashlib import sha256
import json
from math import cos, exp, pi, sin
from pathlib import Path
import re
import subprocess
import wave

import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
W, H, FPS, SR = 1080, 1920, 30, 48000
NAVY, GOLD, PINK, GREEN = (15,23,42), (245,158,11), (236,72,153), (102,233,179)
WHITE = (255,255,255)

@lru_cache(maxsize=60)
def font(size, bold=True):
    name = "WorkSans-Bold.ttf" if bold else "WorkSans-Regular.ttf"
    return ImageFont.truetype(str(ROOT/"fonts"/name), size)

def width(label, face):
    return round(face.getlength(label))

def lined(text, face, max_width):
    lines=[]
    for paragraph in text.split("\n"):
        current=""
        for word in paragraph.split():
            joined=f"{current} {word}".strip()
            if current and width(joined, face)>max_width:
                lines.append(current)
                current=word
            else:
                current=joined
        if current:
            lines.append(current)
    return lines

def ease(value):
    return (1-cos(pi*max(0,min(1,value))))*.5

def add(frame, layer, x, y, alpha=1.0):
    if alpha<=0:
        return
    mask=layer.getchannel("A")
    if alpha<.999:
        mask=mask.point(lambda v: round(v*alpha))
    frame.paste(layer, (round(x),round(y)), mask)

@lru_cache(maxsize=90)
def badge(text, accent=GOLD, size=49, maxwidth=740):
    face=font(size)
    lines=lined(text,face,maxwidth)
    line_h=round(size*1.12)
    bw=max(width(x,face) for x in lines)+79
    bh=line_h*len(lines)+27
    im=Image.new("RGBA",(bw+6,bh+6))
    d=ImageDraw.Draw(im)
    d.rounded_rectangle((3,3,bw+3,bh+3),radius=25,fill=(*NAVY,239),outline=(*accent,255),width=2)
    d.rounded_rectangle((15,17,20,bh-10), radius=3, fill=accent)
    for i,line in enumerate(lines):
        d.text(((bw+6)//2+6,20+i*line_h),line,font=face,anchor="mt",fill=accent)
    return im

@lru_cache(maxsize=32)
def subtitle(caption):
    ft=font(50)
    lines=lined(caption.replace("\n"," "),ft,775)
    if len(lines)>3:
        raise ValueError(f"Subtitle is too tall: {caption}")
    layer=Image.new("RGBA",(846,len(lines)*63+32))
    d=ImageDraw.Draw(layer)
    box_w=max(width(line,ft) for line in lines)+64
    edge=(846-box_w)//2
    d.rounded_rectangle((edge,0,846-edge-1,layer.height-1),radius=27,fill=(8,13,28,210))
    for i,line in enumerate(lines):
        d.text((423,17+63*i),line,font=ft,fill=WHITE,anchor="mt",
               stroke_width=4,stroke_fill=(0,0,0))
    return layer

def centered(frame, layer, x, y, alpha=1):
    add(frame,layer,x-layer.width/2,y,alpha)

@lru_cache(maxsize=12)
def pulse_mask(color):
    layer=Image.new("RGBA",(160,285))
    pix=layer.load()
    for y in range(layer.height):
        for x in range(layer.width):
            strength=exp(-(((x/159-.54)/.40)**2+((y/284-.58)/.30)**2))
            pix[x,y]=(*color,int(105*strength))
    return layer.resize((W,H),Image.Resampling.BICUBIC)

def glow(frame, color, amount):
    add(frame,pulse_mask(color),0,0,min(1,amount))

@lru_cache(maxsize=3)
def traffic_cloud(_cache_key=0):
    layer=Image.new("RGBA",(285,168))
    d=ImageDraw.Draw(layer)
    d.rounded_rectangle((2,1,282,140),radius=57,fill=(18,24,42,252),outline=(247,223,173),width=4)
    d.ellipse((47,145,61,159),fill=(247,223,173))
    d.ellipse((33,160,41,168),fill=(247,223,173))
    for x,y,col in [(43,40,(252,159,100)),(123,60,(168,184,225)),(198,39,(240,104,162))]:
        d.rounded_rectangle((x,y+21,x+57,y+48),radius=9,fill=col)
        d.polygon([(x+9,y+22),(x+17,y+9),(x+39,y+9),(x+49,y+22)],fill=col)
        d.rectangle((x+20,y+12,x+37,y+21),fill=NAVY)
        for wheel in (x+13,x+43):
            d.ellipse((wheel-5,y+44,wheel+6,y+55),fill=(12,15,22))
    return layer

@lru_cache(maxsize=1)
def bank_ui():
    layer=Image.new("RGBA",(522,940))
    d=ImageDraw.Draw(layer)
    d.rounded_rectangle((0,0,522,940),radius=42,fill=(9,15,39,249),outline=(92,70,122),width=3)
    d.text((261,95),"TÀI KHOẢN",font=font(45),fill=WHITE,anchor="mt")
    d.line((53,163,469,163),fill=(109,89,132),width=3)
    d.text((261,710),"SỐ DƯ",font=font(42),fill=(190,200,227),anchor="mt")
    return layer

def bank_at(frame, t):
    miniature=bank_ui().copy()
    d=ImageDraw.Draw(miniature)
    total=3
    for i, start in enumerate((.10,.65,1.20)):
        if t < start:
            continue
        total-=1
        fraction=ease((t-start)/.22)
        y=round(214+i*138-25*(1-fraction))
        layer=Image.new("RGBA",(454,104))
        s=ImageDraw.Draw(layer)
        s.rounded_rectangle((0,0,453,103),radius=19,fill=(57,25,63),outline=PINK,width=3)
        s.text((227,30),"−1.000.000đ",font=font(47),anchor="mt",fill=(255,170,213))
        add(miniature,layer,34,y,fraction)
    balance=f"{total}.000.000đ" if total else "0đ"
    d.text((261,798),balance,font=font(83 if total==0 else 65),fill=GOLD,anchor="mt")
    add(frame,miniature,304,252)
    if total==0:
        glow(frame,PINK,.26*max(0,1-(t-1.2)*1.6))

def animated_moth(frame, t):
    # The wallet insert establishes the source of the flight just before this overlay.
    p=(t-.86)/.7
    if not 0<=p<=1:
        return
    x=525-237*p+13*sin(13*p)
    y=1180-320*p+19*sin(16*p)
    wiggle=.22+.78*abs(sin(86*p))
    wing=9+24*wiggle
    matte=Image.new("RGBA",(96,72))
    d=ImageDraw.Draw(matte)
    c=(255,225,175,230)
    d.ellipse((49-wing,14,48,43),fill=c)
    d.ellipse((49,13,49+wing,41),fill=c)
    d.ellipse((47,25,53,53),fill=(231,174,101,255))
    add(frame,matte,x-48,y-36,min(1,p*8,(1-p)*8))

def read_bounds(im, code, t, dur):
    full_h=im.height
    zoom, xmove, ymove, phase = {
        "A1":(.105,.04,-.04,.8),"A2":(.065,-.11,.09,.2),
        "B1":(.076,.21,-.14,.4),"B2":(.061,-.07,.0,.6),
        "B3":(.048,.09,-.13,.0),"B4":(.018,.07,-.19,.7),
        "C1":(.054,-.12,.08,.0),"C2":(.066,.05,-.14,.9),
        "C3":(-.065,-.11,.10,.3),"A3":(.047,.11,-.12,.5),
        "A4":(.042,.10,.02,.8),"D1":(.071,.08,.03,.4),
        "D2":(.0, .0,.0,.5),"D3":(.085,.03,-.07,.8),
        "C4":(.034,-.03,.01,.7),"D4":(.03,.01,.03,.1),
    }[code]
    progress=ease(t/dur)
    factor=1.005+max(0,-zoom)+progress*zoom
    height=full_h/factor
    cw=height*W/H
    center_x = .81 if code == 'B4' else .50
    x=(im.width-cw)*(center_x+(progress-phase)*xmove)
    y=(full_h-height)*(.50+(progress-phase)*ymove)
    return x,y,x+cw,y+height

def picture(shot, images, seconds, cue):
    number=shot["id"]
    local=seconds-shot["start_seconds"]
    dur=shot["duration_seconds"]
    plate=0
    if number==13 and local>=2.18:
        plate=1
    if number==14 and .54<=local<.86:
        plate=1
    src=images[plate]
    code=Path(shot["keyframes"][plate]).stem
    if code == "A4":
        src = src.copy()
        clock = ImageDraw.Draw(src)
        clock.text((358,432),"23:00",font=font(24),fill=(136,210,250),anchor="mm")
    frame=src.resize((W,H),Image.Resampling.BICUBIC,box=read_bounds(src,code,local,dur))
    if number==1:
        glow(frame,PINK,.30+.45*exp(-3.5*local))
        centered(frame,badge("NÓI DỐI = −1.000.000đ",GOLD,58),500,1177,ease((local+.06)/.2))
    elif number==2:
        centered(frame,badge(shot["on_screen_text"],GOLD,44),501,1130,ease(local/.20))
        centered(frame,badge("NÓI DỐI TRỪ 1 TRIỆU",WHITE,36),501,1223,ease((local-.16)/.25))
    elif number in (3,9,11):
        color={3:GOLD,9:GREEN,11:GOLD}[number]
        centered(frame,badge(shot["on_screen_text"],color,48),500,1170,ease(local/.24))
    elif number==5:
        if local<.95:
            add(frame,traffic_cloud(),718,248,ease((local+.10)/.29)*(1-ease((local-.50)/.45)))
            if local>.52:
                p=(local-.52)/.43
                burst=Image.new("RGBA",(350,240))
                dots=ImageDraw.Draw(burst)
                for i in range(8):
                    angle=2*pi*i/8
                    x=175+(21+150*p)*cos(angle)
                    y=120+(13+100*p)*sin(angle)
                    r=8*(1-p)
                    dots.ellipse((x-r,y-r,x+r,y+r),fill=(*GOLD,round(255*(1-p))))
                add(frame,burst,679,205)
            centered(frame,badge(shot["on_screen_text"],GOLD,43),500,1232,ease(local/.16))
        else:
            centered(frame,badge(shot["after_thought_text"],GOLD,55),501,1212,ease((local-.95)/.25))
            glow(frame,GOLD,.36*exp(-3*(local-.95)))
    elif number in (6,8):
        centered(frame,badge(shot["on_screen_text"],GOLD,40),500,1204,ease(local/.2))
        tick = 2.85 if number==6 else 2.92
        centered(frame,badge("✓  0đ BỊ TRỪ",GREEN,36),500,1309,ease((local-tick)/.21))
    elif number in (4,7,10):
        centered(frame,badge(shot["on_screen_text"],WHITE,40),500,1220,ease((local-.12)/.23))
    elif number==12:
        centered(frame,badge(shot["on_screen_text"],WHITE,43),500,1172,ease((local-.10)/.24))
        glow(frame,PINK,.87*ease((local-2.67)/.48)*exp(-.72*max(0,local-3.24)))
    elif number==13:
        if plate==0:
            bank_at(frame,local)
        else:
            centered(frame,badge(shot["on_screen_text"],PINK,56),500,1135,ease((local-2.18)/.19))
    elif number==14:
        if plate==0:
            animated_moth(frame,local)
        centered(frame,badge(shot["on_screen_text"],GOLD,47),500,1254,ease((local-.85)/.25))
    if cue and cue["start"]<=seconds<cue["end"]:
        layer=subtitle(cue["caption"])
        centered(frame,layer,493,1580-layer.height)
    return frame

def execute(ffmpeg, *args, capture=True):
    return subprocess.run([ffmpeg,"-hide_banner","-nostdin","-y",*args],cwd=ROOT,
                          capture_output=capture, check=True, text=True, encoding="utf-8", errors="replace")

def shot_frames(script, take):
    cue=take.get(script["id"])
    images=[Image.open(ROOT/name).convert("RGB") for name in script["keyframes"]]
    for idx in range(round(script["duration_seconds"]*FPS)):
        yield picture(script,images,script["start_seconds"]+idx/FPS,cue)

def encode_scene(ffmpeg, shot, takes, clip):
    temporary=clip.with_name(clip.stem+".rendering.mp4")
    args=[ffmpeg,"-hide_banner","-nostdin","-y","-loglevel","error","-f","rawvideo",
          "-pix_fmt","rgb24","-s:v",f"{W}x{H}","-framerate",str(FPS),"-i","pipe:0",
          "-an","-vf","scale=out_color_matrix=bt709:out_range=tv,setsar=1","-c:v","libx264",
          "-threads","4","-preset","veryfast","-crf","17","-pix_fmt","yuv420p",
          "-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709",
          "-movflags","+faststart",str(temporary)]
    with subprocess.Popen(args,cwd=ROOT,stdin=subprocess.PIPE,stderr=subprocess.PIPE) as ff:
        failure=None
        try:
            for frame in shot_frames(shot,takes):
                ff.stdin.write(frame.tobytes())
        except Exception as error:
            failure=error
        finally:
            try:
                ff.stdin.close()
            except BrokenPipeError:
                pass
        log=ff.stderr.read().decode("utf-8","replace")
        status=ff.wait()
        if status or failure:
            raise RuntimeError(f"Scene {shot['id']:02d} render failed ({status}): {log}") from failure
    temporary.replace(clip)
    print(f"Scene {shot['id']:02d} rendered",flush=True)

def write_wav(path, samples):
    if samples.ndim==1:
        samples=samples[:,None]
    with wave.open(str(path),"wb") as wav:
        wav.setparams((samples.shape[1],2,SR,0,"NONE","not compressed"))
        wav.writeframes((np.clip(samples,-1,1)*32767).astype("<i2").tobytes())

def note(freq,length,kind,noise):
    t=np.arange(round(SR*length))/SR
    attack=np.minimum(1,t/.008)
    wobble=.14*np.exp(-t/.05)*np.sin(2*pi*freq*3.08*t)
    if kind=="bass":
        sound=(np.sin(2*pi*freq*t)+.17*np.sin(4*pi*freq*t))*np.exp(-t/.18)
    elif kind=="kick":
        sound=np.sin(2*pi*(48*t+.60*(1-np.exp(-39*t))))*np.exp(-t/.056)
    elif kind=="hat":
        sample=noise.normal(0,.50,len(t))
        sound=np.r_[0,np.diff(sample)]*np.exp(-t/.018)
    else:
        sound=(np.sin(2*pi*freq*t)+.33*np.sin(4*pi*freq*1.002*t)+wobble)*np.exp(-t/.105)
    return attack*sound*np.minimum(1,((length-t)*SR)/540)

def place(stem, seconds, values, gain, pan=0):
    start=round(seconds*SR)
    count=min(len(values),len(stem)-start)
    if count>0:
        stereo=np.array([np.sqrt((1-pan)/2),np.sqrt((1+pan)/2)])
        stem[start:start+count]+=gain*values[:count,None]*stereo

def original_stems(samples):
    rng=np.random.default_rng(6014)
    music=np.zeros((samples,2),dtype=np.float64)
    fx=np.zeros_like(music)
    beat=60/112
    hz=lambda midi: 440*2**((midi-69)/12)
    roots=(45,45,50,52,45,45,48,52)
    melody=((69,72,76),(67,72,74),(74,77,81),(71,74,76))
    for bar in range(18):
        start=4*beat*bar
        root=roots[bar%len(roots)]
        for off,step,mult in [(0,0,1.0),(.75,0,.52),(1.5,12,.72),(2.5,7,.67),(3.22,0,.8)]:
            place(music,start+off*beat,note(hz(root+step),.36,"bass",rng),.40*mult,0)
        for hit in range(8):
            place(music,start+(hit/2)*beat,note(1,.16,"hat",rng),.063 if hit%2 else .041,.42)
        for hit in (0,2,2.75):
            place(music,start+hit*beat,note(1,.19,"kick",rng),.21,0)
        for idx,off in enumerate((.5,1.25,2.15,3.0,3.55)):
            chord=melody[bar%4]
            place(music,start+off*beat,note(hz(chord[(bar+idx)%len(chord)]),.33,"pluck",rng),
                  .24 if idx%4==0 else .16,-.37 if idx%2 else .19)
    fade_end=38*SR
    music[fade_end-168:fade_end]*=np.linspace(1,0,168)[:,None]
    music[fade_end:]=0
    music[:960]*=np.linspace(0,1,960)[:,None]

    for at in (3,6,20.5,27.5,31,45.5):
        t=np.arange(round(.20*SR))/SR
        raw=rng.normal(0,1,len(t))
        whoosh=np.convolve(raw,np.ones(13)/13,mode="same")*np.sin(pi*t/.20)**2
        place(fx,at-.085,whoosh,.080,-.27)
    for at in (13.53,41.13):
        t=np.arange(round(.24*SR))/SR
        grit=rng.normal(0,.6,len(t))
        scratch=(.65*np.sin(2*pi*(883*t-1098*t*t))*(.5+.26*np.sin(2*pi*61*t))+.19*grit)
        scratch*=np.sin(pi*np.minimum(1,t/.24))**1.3*np.exp(-3*t)
        place(fx,at,scratch,.098,-.15)
    for at,freq,level in ((.13,420,.083),(19.96,880,.097),(27.03,988,.091),
                          (42.10,748,.135),(42.65,882,.143),(43.20,1070,.156)):
        t=np.arange(round(.36*SR))/SR
        blip=(np.sin(2*pi*freq*t)+.29*np.sin(2*pi*2.03*freq*t))*np.minimum(1,t/.006)*np.exp(-t*14)
        place(fx,at,blip,level,.18)
    t=np.arange(round(.53*SR))/SR
    flutter=rng.normal(0,.55,len(t))*(.5+.5*np.sin(2*pi*24*t))**2*np.sin(pi*t/.53)**2
    place(fx,46.35,flutter,.032,-.4)
    return music,fx

def read_voice():
    with wave.open(str(ROOT/"audio/voiceover.wav"),"rb") as wav:
        assert wav.getparams()[:3]==(1,2,SR), wav.getparams()
        return np.frombuffer(wav.readframes(wav.getnframes()),dtype="<i2").astype(np.float64)/32768

def build_mix(ffmpeg, voice):
    directory=ROOT/"audio"
    music,fx=original_stems(len(voice))
    active=np.abs(voice)>.014
    first=int(38*SR)
    voice_rms=np.sqrt(np.mean(voice[:first][active[:first]]**2))
    bed_rms=np.sqrt(np.mean(music[:first][active[:first]]**2))
    music*=voice_rms/bed_rms*10**(-24/20)
    vox=np.stack([voice,voice],axis=1)
    write_wav(directory/"music.wav",music)
    write_wav(directory/"sfx.wav",fx)
    premix=vox+music+fx
    premix*=min(1,.88/np.max(np.abs(premix)))
    write_wav(directory/"premix.wav",premix)
    source="audio/premix.wav"
    result=execute(ffmpeg,"-i",source,"-af","loudnorm=I=-14:TP=-1.15:LRA=9:print_format=json","-f","null","-")
    data=json.loads(re.findall(r"\{\s*\"input_i\"[\s\S]*?\}",result.stderr)[-1])
    args=["I=-14","TP=-1.15","LRA=9","linear=true"]
    for given,value in (("I","input_i"),("TP","input_tp"),("LRA","input_lra"),("thresh","input_thresh")):
        args.append(f"measured_{given}={data[value]}")
    args.append(f"offset={data['target_offset']}")
    execute(ffmpeg,"-i",source,"-af","loudnorm="+":".join(args),"-ar",str(SR),
            "-c:a","pcm_s24le","audio/mix.wav")
    print("Original score, SFX and normalized dialogue mix complete.",flush=True)

def ffprobe_file(ffprobe,file):
    inspect=subprocess.run([ffprobe,"-v","error","-show_format","-show_streams","-of","json",str(file)],
                           cwd=ROOT,capture_output=True,check=True,text=True,encoding="utf-8")
    return json.loads(inspect.stdout)

def verify(ffmpeg, ffprobe, file, script, timings):
    info=ffprobe_file(ffprobe,file)
    video=next(stream for stream in info["streams"] if stream["codec_type"]=="video")
    sound=next(stream for stream in info["streams"] if stream["codec_type"]=="audio")
    assert (video["width"],video["height"],video["avg_frame_rate"],video["codec_name"]) == (W,H,"30/1","h264")
    assert (sound["codec_name"],sound["sample_rate"])==("aac","48000")
    expected=script["duration_seconds"]
    assert abs(float(info["format"]["duration"])-expected)<1/FPS
    assert int(video["nb_frames"])==round(expected*FPS)
    assert abs(float(video["duration"])-float(sound["duration"]))<1/FPS
    assert len(timings)==len(script["shots"])
    for shot,cue in zip(script["shots"],timings,strict=True):
        assert shot["start_seconds"]<=cue["start"]<cue["end"]<=shot["end_seconds"]
    decoded=execute(ffmpeg,"-v","error","-xerror","-i",str(file),"-map","0:v:0","-map","0:a:0","-f","null","-")
    black=execute(ffmpeg,"-i",str(file),"-an","-vf","blackdetect=d=0:pix_th=0.10:pic_th=0.98","-f","null","-").stderr
    blackout=[line for line in black.splitlines() if "black_start:" in line]
    assert not blackout,blackout
    loud=execute(ffmpeg,"-i",str(file),"-vn","-af","loudnorm=I=-14:TP=-1.15:LRA=9:print_format=json",
                 "-f","null","-").stderr
    metrics=json.loads(re.findall(r"\{\s*\"input_i\"[\s\S]*?\}",loud)[-1])
    assert abs(float(metrics["input_i"])+14)<=.30,metrics
    assert float(metrics["input_tp"])<=-1,metrics
    report={"duration_seconds":float(info["format"]["duration"]),"resolution":[video["width"],video["height"]],
            "fps":video["avg_frame_rate"],"frames":int(video["nb_frames"]),"subtitle_cues":len(timings),
            "video_codec":video["codec_name"],"audio_codec":sound["codec_name"],"audio_hz":int(sound["sample_rate"]),
            "av_duration_difference_seconds":round(float(video["duration"])-float(sound["duration"]),6),
            "integrated_lufs":float(metrics["input_i"]),"true_peak_dbtp":float(metrics["input_tp"]),
            "black_frames_at_98_percent":len(blackout),"decode_errors":bool(decoded.stderr),
            "file_bytes":file.stat().st_size,"sha256":sha256(file.read_bytes()).hexdigest()}
    (ROOT/"technical_qa.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(report,indent=2),flush=True)

def main():
    parser=ArgumentParser()
    parser.add_argument("--ffmpeg",default="ffmpeg")
    parser.add_argument("--ffprobe",default="ffprobe")
    parser.add_argument("--render-visuals-only",action="store_true")
    parser.add_argument("--force-clips",action="store_true")
    parser.add_argument("--replace-clip",type=int,action="append",default=[])
    parser.add_argument("--verify-only",action="store_true")
    args=parser.parse_args()
    script=json.loads((ROOT/"storyboard.json").read_text(encoding="utf-8"))
    timings=json.loads((ROOT/"audio/voice_timing.json").read_text(encoding="utf-8"))
    takes={row["id"]:row for row in timings}
    out=ROOT/"final_draft.mp4"
    if args.verify_only:
        verify(args.ffmpeg,args.ffprobe,out,script,timings)
        return
    clips=ROOT/"clips"
    clips.mkdir(exist_ok=True)
    for shot in script["shots"]:
        clip=clips/f"{shot['id']:02d}.mp4"
        if args.force_clips or shot["id"] in args.replace_clip or not clip.exists():
            encode_scene(args.ffmpeg,shot,takes,clip)
    if args.render_visuals_only:
        return
    build_mix(args.ffmpeg,read_voice())
    file_list=ROOT/"clips"/"sequence.txt"
    file_list.write_text("".join(f"file '{shot['id']:02d}.mp4'\n" for shot in script["shots"]),encoding="ascii")
    temporary=ROOT/"final_draft.rendering.mp4"
    execute(args.ffmpeg,"-f","concat","-safe","1","-i","clips/sequence.txt","-i","audio/mix.wav","-map","0:v",
            "-map","1:a","-c:v","copy","-c:a","aac","-b:a","256k","-movflags","+faststart",str(temporary))
    verify(args.ffmpeg,args.ffprobe,temporary,script,timings)
    temporary.replace(out)

if __name__=="__main__":
    main()



