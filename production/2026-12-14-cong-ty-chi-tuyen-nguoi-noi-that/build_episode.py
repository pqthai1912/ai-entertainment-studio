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

@lru_cache(maxsize=1)
def soft_smoke():
    """Feathered ivory sprite for the fictional puff gag."""
    size=144
    im=Image.new("RGBA",(size,size))
    pixels=im.load()
    for y in range(size):
        for x in range(size):
            r=((x-71.5)**2+(y-71.5)**2)**.5/72
            alpha=max(0,1-r*r)**1.75
            shade=round(221+27*(1-y/143))
            pixels[x,y]=(shade,shade+2,shade+3,int(alpha*234))
    return im

def smoke(frame, t):
    if not 0<t<.83:
        return
    sprite=soft_smoke()
    p=t/.83
    alpha=(1-p)**.75
    for i in range(8):
        angle=-pi+i*pi/7
        distance=p*(184+20*(i%3))
        x=545+distance*cos(angle)+sin(t*8+i)*22
        y=970-(388+47*(i%3))*p-abs(sin(angle))*distance
        diameter=round(187+p*(252+23*(i%3)))
        particle=sprite.resize((diameter,diameter),Image.Resampling.BILINEAR)
        centered(frame,particle,x,y-diameter/2,.91*alpha)

@lru_cache(maxsize=1)
def status_dot():
    sprite=Image.new("RGBA",(54,54))
    d=ImageDraw.Draw(sprite)
    d.ellipse((2,2,52,52),fill=(29,86,62,255),outline=GREEN,width=3)
    d.line((13,27,22,37,42,15),fill=GREEN,width=6,joint="curve")
    return sprite

def glint(frame, t):
    q=max(0,1-abs(t-.72)/.25)
    if not q:
        return
    x,y=463,694
    radius=round(19*q+3)
    shine=Image.new("RGBA",(100,100))
    d=ImageDraw.Draw(shine)
    d.polygon([(50,50-radius),(53,47),(50+2*radius,50),(53,53),(50,50+radius),
               (47,53),(50-2*radius,50),(47,47)],fill=(255,247,210,round(238*q)))
    centered(frame,shine,x,y-50)

def gauge_overlay(frame, view_box, level, pulse):
    """Draw an animated needle over the generated face in the fictional insert."""
    ox,oy=260,398
    sx=W/(view_box[2]-view_box[0])
    sy=H/(view_box[3]-view_box[1])
    cx=(ox-view_box[0])*sx
    cy=(oy-view_box[1])*sy
    radius=88*sx
    if not 90<cx<W-90 or not 60<cy<H-60:
        return
    plate=Image.new("RGBA",(W,H))
    d=ImageDraw.Draw(plate)
    hand=pi+.14+(pi-.28)*max(.05,min(.99,level))
    tip=(cx+radius*cos(hand),cy+radius*sin(hand))
    d.line(((cx,cy),tip),fill=(90,29,46,246),width=7)
    d.ellipse((cx-8,cy-8,cx+8,cy+8),fill=(101,32,49,250))
    if pulse:
        glow(frame,PINK,pulse)
    add(frame,plate,0,0)

def read_bounds(im, code, t, dur, shake=0):
    zoom, horizontal, vertical, center = {
        "A1":(.114,.00,.0,.42),"A2":(.035,.04,.0,.58),
        "A3":(.078,-.06,.03,.56),"A4":(.061,.04,-.12,.44),
        "B1":(.059,.05,-.09,.63),"B2":(.043,.04,.0,.52),
        "B3":(.054,-.05,-.08,.55),"B4":(.035,.035,.03,.58),
        "C1":(.030,.08,.03,.52),"C2":(.072,.04,-.05,.49),
        "C3":(.045,.08,.0,.55),"C4":(.070,-.055,-.04,.54),
        "D1":(.025,.015,.02,.50),"D2":(.034,.07,-.06,.55),
        "D3":(.043,.045,.02,.57),"D4":(.036,-.05,.01,.51),
    }[code]
    progress=ease(t/dur)
    factor=1.01+progress*zoom+.042*min(1,shake)
    height=im.height/factor
    width=height*W/H
    x=(im.width-width)*(center+(progress-.5)*horizontal)+sin(t*59)*3.3*shake
    y=(im.height-height)*(.5+(progress-.5)*vertical)+cos(t*67)*4.4*shake
    x=max(0,min(im.width-width,x))
    y=max(0,min(im.height-height,y))
    return x,y,x+width,y+height

def picture(shot, images, seconds, cue):
    number=shot["id"]
    local=seconds-shot["start_seconds"]
    dur=shot["duration_seconds"]
    plate=0
    if number==5 and local<.51:
        plate=1
    if number==10 and local>=2.23:
        plate=1
    if number==12 and local>=2.23:
        plate=1
    if number==13 and local<2.54:
        plate=1
    src=images[plate]
    code=Path(shot["keyframes"][plate]).stem
    shake=0
    if number==5:
        shake=.9*exp(-max(0,local-.42)*1.60)
    elif number==12 and plate==1:
        shake=.26*ease((local-2.20)/.33)
    elif number==13:
        shake=.46+.52*ease(local/2) if local<2.54 else .40*exp(-(local-2.54)*5)
    crop=read_bounds(src,code,local,dur,shake)
    frame=src.resize((W,H),Image.Resampling.BICUBIC,box=crop)
    if number==1:
        glow(frame,PINK,.40*(.5+.5*sin(3.6*local)))
        centered(frame,badge(shot["on_screen_text"],GOLD,58,740),495,1133,ease((local+.14)/.27))
    elif number in (2,3,4,7,11,12,14):
        color=GOLD if number in (3,4,11,14) else WHITE
        y=1215 if number not in (11,14) else 1210
        if number==12 and plate==1:
            gauge_overlay(frame,crop,.56+.32*ease((local-2.23)/1.1),.23)
        centered(frame,badge(shot["on_screen_text"],color,47,745),495,y,ease((local-.08)/.23))
    elif number==5:
        glow(frame,PINK,(.52+.39*sin(local*16)**2)*exp(-.21*local))
        if plate==1:
            gauge_overlay(frame,crop,.88,.25)
        centered(frame,badge(shot["on_screen_text"],(255,141,204),52),495,1189,ease((local+.12)/.25))
    elif number in (6,8):
        centered(frame,badge(shot["on_screen_text"],GOLD,43),495,1178,ease(local/.20))
        onset=2.89
        p=ease((local-onset)/.20)
        glow(frame,GREEN,.48*p*exp(-2*max(0,local-onset)))
        if p:
            add(frame,status_dot(),331,1299,p)
            add(frame,badge("THẬT 100%",GREEN,37),399,1289,p)
    elif number==9:
        centered(frame,badge(shot["on_screen_text"],GOLD,55),495,1200,ease((local-.08)/.28))
    elif number==10:
        if not plate:
            glint(frame,local)
        centered(frame,badge(shot["on_screen_text"],GOLD,46),495,1205,ease(local/.26))
    elif number==13:
        if plate==1:
            level=.80+.18*ease(local/1.67)+.02*sin(26*local)
            gauge_overlay(frame,crop,level,.25+.58*sin((7+local*7)*local)**2)
        smoke(frame,local-1.88)
        pulse=1.0-abs(local-2.13)/.14
        if pulse>0:
            glow(frame,(255,231,226),pulse)
        centered(frame,badge(shot["on_screen_text"],(255,143,210),53),495,1178,ease((local-.25)/.25))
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
    rng=np.random.default_rng(6029)
    music=np.zeros((samples,2),dtype=np.float64)
    fx=np.zeros_like(music)
    beat=60/116
    hz=lambda key: 440*2**((key-69)/12)
    harmony=(
        (43,(58,62,65,69)),   # Gm9
        (48,(58,62,64,69)),   # C13
        (41,(57,60,64,67)),   # Fmaj9
        (50,(54,60,63,69)),   # D7 altered
    )
    for bar in range(15):
        start=4*beat*bar
        bass,chord=harmony[bar%len(harmony)]
        pattern=((0,0,.46),(.68,7,.28),(1.56,10,.29),(2.10,12,.41),(3.1,5,.25),(3.72,7,.24))
        for off,step,gain in pattern:
            place(music,start+off*beat,note(hz(bass+step),.34,"bass",rng),gain,0)
        for hit in range(8):
            swung=hit*.5+(.09 if hit%2 else 0)
            place(music,start+swung*beat,note(1,.15,"hat",rng),.077 if hit%2 else .037,.41)
        for hit in (0,2,3.66):
            place(music,start+hit*beat,note(1,.17,"kick",rng),.19,0)
        for off in (.62,1.78,2.62):
            for idx,key in enumerate(chord):
                place(music,start+off*beat+idx*.008,note(hz(key),.33,"pluck",rng),.128,(-.5+idx*.28))
        if bar%2==0:
            step=(72,74,77,76)[(bar//2)%4]
            place(music,start+3.3*beat,note(hz(step),.29,"pluck",rng),.18,-.1)

    end=30*SR
    music[end-144:end]*=np.linspace(1,0,144)[:,None]
    music[end:]=0
    music[:1000]*=np.linspace(0,1,1000)[:,None]

    for at in (3,6,9.5,16,19.5,23,30,33.5,37.5,45):
        t=np.arange(round(.16*SR))/SR
        raw=rng.normal(0,1,len(t))
        air=np.convolve(raw,np.ones(17)/17,mode="same")*np.sin(pi*t/.16)**2
        place(fx,at-.065,air,.079,-.30)
    t=np.arange(round(.56*SR))/SR
    alarm=(np.sin(2*pi*142*t)+.32*np.sin(2*pi*280*t)+.28*np.sin(2*pi*422*t))
    alarm*=np.minimum(1,t/.015)*np.exp(-t*3.7)*(0.65+.35*np.sin(2*pi*12*t))
    place(fx,12.5,alarm,.117,-.10)
    t=np.arange(round(.71*SR))/SR
    jitter=(np.sin(2*pi*55*t)+.12*rng.normal(0,1,len(t)))*(0.52+.48*np.sin(2*pi*22*t))
    place(fx,12.58,jitter*np.minimum(1,t/.02)*np.exp(-t*4.4),.076,.20)
    for at,freq in ((19.00,925),(26.00,1080)):
        t=np.arange(round(.38*SR))/SR
        blip=(np.sin(2*pi*freq*t)+.30*np.sin(2*pi*2.02*freq*t))*np.minimum(1,t/.005)*np.exp(-t*13)
        place(fx,at,blip,.118,.13)
    t=np.arange(round(.20*SR))/SR
    thunk=(np.sin(2*pi*(103*t-50*t*t))+.22*rng.normal(0,1,len(t)))
    thunk*=np.minimum(1,t/.006)*np.exp(-t*27)
    place(fx,26.58,thunk,.105,-.18)

    t=np.arange(round(.22*SR))/SR
    grit=.5*np.sin(2*pi*(860*t-1000*t*t))+.16*rng.normal(0,1,len(t))
    place(fx,41.00,grit*np.sin(pi*t/.22)**1.4,.14,-.10)
    t=np.arange(round(1.63*SR))/SR
    chirps=np.sin(2*pi*(530*t+198*t*t))*(.5+.5*np.sin(2*pi*(3.3*t+2.4*t*t)))**2
    place(fx,41.23,chirps*np.minimum(1,t/.09)*np.minimum(1,(1.63-t)/.09),.078,.08)
    t=np.arange(round(.58*SR))/SR
    raw=rng.normal(0,1,len(t))
    puff=np.convolve(raw,np.ones(12)/12,mode="same")*np.minimum(1,t/.015)*np.exp(-t*7)
    place(fx,42.96,puff,.16,-.05)
    pop=note(66,.40,"kick",rng)+note(185,.40,"pluck",rng)*.35
    place(fx,43.12,pop,.20,.15)
    return music,fx



def read_voice():
    with wave.open(str(ROOT/"audio/voiceover.wav"),"rb") as wav:
        assert wav.getparams()[:3]==(1,2,SR), wav.getparams()
        return np.frombuffer(wav.readframes(wav.getnframes()),dtype="<i2").astype(np.float64)/32768

def build_mix(ffmpeg, voice):
    directory=ROOT/"audio"
    music,fx=original_stems(len(voice))
    active=np.abs(voice)>.014
    first=int(30*SR)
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
    result=execute(ffmpeg,"-i",source,"-af","loudnorm=I=-14:TP=-1.55:LRA=9:print_format=json","-f","null","-")
    data=json.loads(re.findall(r"\{\s*\"input_i\"[\s\S]*?\}",result.stderr)[-1])
    args=["I=-14","TP=-1.55","LRA=9","linear=true"]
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

def verify_speech_alignment(ffmpeg, file, script, timings):
    def read(source):
        args=[ffmpeg,"-hide_banner","-loglevel","error","-i",str(source),
              "-vn","-ac","1","-ar","12000","-f","f32le","pipe:1"]
        result=subprocess.run(args,cwd=ROOT,capture_output=True,check=True)
        return np.frombuffer(result.stdout,dtype="<f4").astype(np.float64)

    result=read(file)
    mix=read("audio/mix.wav")
    checks=[]
    for shot,cue in zip(script["shots"],timings,strict=True):
        lo=round((cue["start"]+.30)*12000)
        ref=mix[lo:lo+3000]
        ref=ref-ref.mean()
        region=result[lo-1200:lo+4200]
        windows=np.lib.stride_tricks.sliding_window_view(region,len(ref))
        energy=np.sum((windows-windows.mean(axis=1,keepdims=True))**2,axis=1)
        candidates=np.correlate(region,ref,"valid")/np.sqrt(np.maximum(energy,1e-12))
        lag=int(np.argmax(candidates))-1200
        similarity=float(np.corrcoef(ref,region[1200+lag:4200+lag])[0,1])
        if abs(lag)>12 or similarity<.95:
            raise ValueError(f"Audio alignment failed in scene {shot['id']}: {lag/12:.3f} ms, r={similarity:.4f}")
        checks.append(abs(lag)/12)
    with wave.open(str(ROOT/"audio/music.wav"),"rb") as track:
        track.setpos(30*track.getframerate())
        post_cut=np.frombuffer(track.readframes(track.getnframes()),dtype="<i2")
        assert len(post_cut) and np.max(np.abs(post_cut))==0,"Score persists beyond the specified cut"
    blocks=(ROOT/"subtitles.srt").read_text(encoding="utf-8").strip().split("\n\n")
    assert [" ".join(block.splitlines()[2:]) for block in blocks]==[s["voiceover"] for s in script["shots"]]
    return {"subtitle_matches_approved_script":True,"music_zero_from_seconds":30.0,
            "max_audio_mux_offset_ms":round(max(checks),3)}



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
    loud=execute(ffmpeg,"-i",str(file),"-vn","-af","loudnorm=I=-14:TP=-1.55:LRA=9:print_format=json",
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
    report.update(verify_speech_alignment(ffmpeg,file,script,timings))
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





