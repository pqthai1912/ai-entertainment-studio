"""Render and verify Episode 2 from its local plates, dialogue and Foley."""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
import importlib.util
import json
from math import cos, pi, sin
from pathlib import Path
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parent
PILOT = ROOT.parent / "2026-12-14-claymation-pilot-01"
sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location("pilot_motion", PILOT / "revisions/v2/local_motion.py")
motion = importlib.util.module_from_spec(spec)
spec.loader.exec_module(motion)
pilot = motion.old
pilot.ROOT = ROOT
W, H = 1080, 1920
FPS = 12
SR = 48_000
CAPTION_BOTTOMS = (1280, 1280, 1432, 1432, 1432, 1432, 1432, 1432)


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


@lru_cache(maxsize=20)
def font(size):
    face = ImageFont.truetype(str(PILOT / "fonts/Baloo2.ttf"), size)
    face.set_variation_by_name("ExtraBold")
    return face


pilot.font = font


def viewbox(scene, plate, second):
    progress = (second - scene["start"]) / (scene["end"] - scene["start"])
    amount = (.070, .046, .045, .045, .039, .057, .063, .046)[scene["id"] - 1]
    factor = 1.012 + amount*progress
    w, h = plate.width / factor, plate.height / factor
    grain = (0, .38, -.42, .19)[round(second*FPS) % 4]
    return ((plate.width-w)*.5 + .32*grain, (plate.height-h)*.42 + .30*grain,
            (plate.width+w)*.5 + .32*grain, (plate.height-h)*.42 + h + .30*grain)


def paint_prop(frame, prop, local):
    if prop["kind"] == "ink":
        label, size, (x, y) = prop["text"], prop["size"], prop["xy"]
        face = font(size)
        l, t, r, b = face.getbbox(label)
        patch = Image.new("RGBA", (r-l+10,b-t+10))
        ImageDraw.Draw(patch).text((5-l,5-t), label, font=face, fill=tuple(prop.get("color", (89,54,31,250))))
        patch = patch.rotate(prop.get("angle",0), resample=Image.Resampling.BICUBIC, expand=True)
        frame.paste(patch, (round(x-patch.width/2), round(y-patch.height/2)), patch)
    elif prop["kind"] == "phone_dot" and local >= .17:
        x, y = prop["xy"]
        radius = 3 if local > .48 else 4
        ImageDraw.Draw(frame).ellipse((x-radius,y-radius,x+radius,y+radius),fill=(197,113,70))


def make_picture(geometry):
    def picture(scene, second, cues):
        name, = scene["plates"]
        local = second - scene["start"]
        frame = pilot.plate(name).copy()
        for patch in geometry[name].get("patches", ()):
            dx, dy = patch["shift"]
            phase = 2*pi*local/patch["period"] + patch.get("phase",0)
            envelope = max(0, cos(phase))**5 if patch.get("pulse") else sin(phase)
            motion.animate_patch(frame, patch["bounds"], dx*envelope, dy*envelope)
        frame = motion.blink(frame, name, second)
        for prop in geometry[name].get("props", ()):
            paint_prop(frame, prop, local)
        frame = frame.resize((W,H), Image.Resampling.BICUBIC, box=viewbox(scene, frame, second))
        cue = next((cue for cue in cues if cue["start"] <= second < cue["end"]), None)
        if cue:
            caption = pilot.tag(cue["text"], "subtitle")
            pilot.centered(frame, caption, CAPTION_BOTTOMS[scene["id"]-1]-caption.height)
        return frame
    return picture


def check_timeline(board, cues, details, ff):
    effects = {fx["file"]:fx for fx in details["foley_events"]}
    sigh = load(ROOT / "audio/sigh_timing.json")
    m7, m8 = cues[-2:]
    assert 39.85 < sigh["start"] < sigh["end"] < m7["speech_start"]
    assert len(effects) == 12
    rimshot = effects["sfx_comedy_rimshot.mp3"]
    mew = effects["sfx_cat_mew_short.mp3"]
    assert m7["speech_end"] + .10 < rimshot["at_seconds"]
    assert mew["at_seconds"] + mew["duration"] + .05 < m8["speech_start"]
    bed = pilot.read_audio(ff, ROOT / "audio/bgm_mix.wav")
    assert not np.any(bed[round(39.85*SR):])
    return {"sigh": sigh, "rimshot_gap_seconds": round(rimshot["at_seconds"]-m7["speech_end"],4),
            "mew_gap_seconds": round(m8["speech_start"]-mew["at_seconds"]-mew["duration"],4),
            "bgm_silent_from": 39.85, "voicevox_credit": "VOICEVOX:白上虎太郎",
            "direct_listening_verified": False}


def render_clip(ff, scenes, cues, clips, use_existing, replace_scene):
    def encode(scene):
        dest = clips / f"{scene['id']:02d}.mp4"
        if not use_existing or not dest.is_file() or scene["id"] in replace_scene:
            draft = dest.with_suffix(".pending.mp4")
            pilot.encode_scene(ff, scene, cues, draft)
            draft.replace(dest)
    with ThreadPoolExecutor(max_workers=3) as workers:
        list(workers.map(encode, scenes))


def frame_proof(ff, video, board, geometry):
    slots = []
    for scene in board["scenes"]:
        name, = scene["plates"]
        for actor in geometry[name]["cast"]:
            eyes = geometry[name]["cast"][actor]["eyes"]
            begin = round(geometry[name]["cast"][actor]["blinks"][0] * FPS)
            frames = [(begin + step)*2 for step in (-1, 0, 1, 3)]
            slots.append((scene, actor, name, eyes, frames))

    grabs = sorted({n for *_, frames in slots for n in frames}
                   | {round((s["start"]+.30*(s["end"]-s["start"]))*24) for s in board["scenes"]})
    select = "+".join(f"eq(n\\,{i})" for i in grabs)
    raw = pilot.cmd(ff,"-v","error","-i",str(video),"-an","-vf",f"select={select},scale=540:960",
                    "-pix_fmt","rgb24","-fps_mode","vfr","-f","rawvideo","pipe:1").stdout
    pixels = np.frombuffer(raw,dtype=np.uint8).reshape(-1,960,540,3)
    images = {i:Image.fromarray(frame) for i,frame in zip(grabs,pixels,strict=True)}

    title = font(25)
    label = font(18)
    ink, background = (254,228,175), (49,32,24)
    sheet = Image.new("RGB", (1070, 45+151*len(slots)), background)
    draw = ImageDraw.Draw(sheet)
    draw.text((18,6), "TẬP 2  •  NHỊP CHỚP MẮT TRÍCH TỪ MP4", font=title, fill=ink)
    reports=[]
    for index,(scene,actor,name,eyes,frames) in enumerate(slots):
        plate = pilot.plate(name)
        box = (min(e[0] for e in eyes)-10, min(min(e[1],e[3]) for e in eyes)-14,
               max(e[2] for e in eyes)+9, max(max(e[1],e[3])+e[5] for e in eyes)+10)
        patches=[]
        for col,(n,phase) in enumerate(zip(frames, ("Mở", "Nửa khép", "Khép", "Mở lại"), strict=True)):
            left,top,right,bottom = viewbox(scene,plate,n/24)
            x0,y0,x1,y1 = box
            actual = (round((x0-left)*540/(right-left)),round((y0-top)*960/(bottom-top)),
                      round((x1-left)*540/(right-left)),round((y1-top)*960/(bottom-top)))
            cut = images[n].crop(actual)
            resized = cut.resize((224,84),Image.Resampling.LANCZOS)
            patches.append(np.asarray(resized,dtype=np.float32))
            x,y = 17+263*col, 68+151*index
            sheet.paste(resized,(x,y))
            draw.text((x,y+90),f"{n/24:05.2f}s • {phase}",font=label,fill=ink)
        draw.text((18,43+151*index),f"Cảnh {scene['id']:02d} • {actor}",font=label,fill=ink)
        difference = float(np.mean(np.abs(patches[2]-patches[0])))
        reopened = float(np.mean(np.abs(patches[3]-patches[0])))
        assert difference > 1.9 and difference > 1.2*reopened, (scene["id"], actor, difference, reopened)
        reports.append({"scene":scene["id"],"actor":actor,"frames":frames,"closed_vs_open_mae":round(difference,2)})
    sheet.save(ROOT / "qa_blinks.jpg",quality=94,optimize=True)

    all_scenes = Image.new("RGB", (760,740), background)
    headings = ImageDraw.Draw(all_scenes)
    for index, s in enumerate(board["scenes"]):
        n=round((s["start"]+.30*(s["end"]-s["start"]))*24)
        x,y=12+187*(index%4),8+365*(index//4)
        all_scenes.paste(images[n].resize((175,311),Image.Resampling.LANCZOS),(x,y))
        headings.text((x,y+316),f"Cảnh {s['id']:02d} • {n/24:05.2f}s",font=label,fill=ink)
    all_scenes.save(ROOT / "qa_frames.jpg",quality=94,optimize=True)

    raw = pilot.cmd(ff,"-v","error","-i",str(video),"-an","-vf","scale=144:256,format=gray",
                    "-f","rawvideo","pipe:1").stdout
    pixels = np.frombuffer(raw,dtype=np.uint8).reshape(-1,256,144).astype(np.int16)
    assert len(pixels)==board["duration"]*24
    paired = np.mean(np.abs(pixels[1::2]-pixels[::2]),axis=(1,2))
    change = np.mean(np.abs(pixels[2::2]-pixels[1:-1:2]),axis=(1,2))
    assert np.median(paired)<.50 and np.mean(change)>2.3*np.mean(paired)
    return {"paired_luma_difference":round(float(np.mean(paired)),4),
            "between_pose_luma_difference":round(float(np.mean(change)),4),"blink_sequences":reports}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--ffmpeg", default="ffmpeg")
    parser.add_argument("--ffprobe", default="ffprobe")
    parser.add_argument("--reuse-clips", action="store_true")
    parser.add_argument("--replace-scene", type=int, choices=range(1,9), action="append", default=[])
    parser.add_argument("--audio-only", action="store_true")
    args=parser.parse_args()
    ff=args.ffmpeg
    board=load(ROOT/"storyboard.json")
    cues=load(ROOT/"audio/voice_timing.json")
    pilot.BOARD=board
    details=pilot.mix(ff,cues)
    details.update(check_timeline(board,cues,details,ff))
    print(f"Audio premaster: {pilot.measure(ff, ROOT/'audio/mix.wav')[0]:.2f} LUFS",flush=True)
    if args.audio_only:
        return
    geometry=load(ROOT/"motion.json")
    motion.EYES={name:{actor:[tuple(eye) for eye in d["eyes"]] for actor,d in g["cast"].items()} for name,g in geometry.items()}
    motion.STARTS={name:{actor:d["blinks"] for actor,d in g["cast"].items()} for name,g in geometry.items()}
    pilot.picture=make_picture(geometry)
    clips=ROOT/"clips"
    clips.mkdir(exist_ok=True)
    render_clip(ff,board["scenes"],cues,clips,args.reuse_clips,args.replace_scene)
    for cue in cues:
        caption=pilot.tag(cue["text"],"subtitle")
        left=(W-caption.width)//2
        assert left==W-left-caption.width and caption.width<=760
        bottom=CAPTION_BOTTOMS[cue["scene"]-1]
        pilot.METRICS.append((left,bottom-caption.height,W-left,bottom))
    lst=clips/"concat.txt"
    lst.write_text("".join(f"file '{s['id']:02d}.mp4'\n" for s in board["scenes"]),encoding="ascii")
    draft=ROOT/"final_draft.pending.mp4"
    pilot.cmd(ff,"-v","error","-y","-f","concat","-safe","1","-i",str(lst),"-i",str(ROOT/"audio/mix.wav"),
              "-map","0:v:0","-map","1:a:0","-c:v","copy","-c:a","aac","-b:a","256k","-movflags","+faststart",str(draft))
    details.update({"title":board["title"],"script_commit":board["script_commit"],
                    "dialogue_only_subtitles":True,"subtitle_margin_difference_px":0,
                    "caption_bottoms_by_scene":CAPTION_BOTTOMS})
    details.update(frame_proof(ff,draft,board,geometry))
    pilot.verify(ff,args.ffprobe,draft,cues,details,duration=board["duration"])
    draft.replace(ROOT/"final_draft.mp4")
    pilot.cmd(ff,"-v","error","-y","-ss","39","-i",str(ROOT/"final_draft.mp4"),"-vn","-c:a","pcm_s24le",
              str(ROOT/"review_00-39_00-51.wav"))


if __name__ == "__main__":
    main()
