"""Review the delivered Pilot, including actual frame cadence and all text anchors."""
from pathlib import Path
import hashlib,json,subprocess,sys
import numpy as np
from PIL import Image,ImageDraw,ImageFont
import importlib.util

root=Path(sys.argv[1]); ff=sys.argv[2]; dest=root/"final_draft.mp4"
story=json.loads((root/"storyboard.json").read_text(encoding="utf-8"))
cues=json.loads((root/"audio/voice_timing.json").read_text(encoding="utf-8"))
qa_path=root/"technical_qa.json"
qa=json.loads(qa_path.read_text(encoding="utf-8"))
assert hashlib.sha256(dest.read_bytes()).hexdigest()==qa["sha256"]
def ffbytes(*a):
    return subprocess.run([ff,"-hide_banner","-loglevel","error","-i",str(dest),*a],
                          capture_output=True,check=True).stdout
width,height=144,256
data=ffbytes("-an","-vf",f"scale={width}:{height},format=gray","-f","rawvideo","pipe:1")
pix=np.frombuffer(data,dtype=np.uint8).reshape(-1,height,width).astype(np.int16)
assert len(pix)==1296
pairs=np.mean(np.abs(pix[1::2]-pix[::2]),axis=(1,2))
updates=np.mean(np.abs(pix[2::2]-pix[1:-1:2]),axis=(1,2))
print("Decoded pair and update means:",float(np.mean(pairs)),float(np.mean(updates)),"medians:",float(np.median(pairs)),float(np.median(updates)),flush=True)
assert float(np.median(pairs))<.35,float(np.median(pairs))
assert float(np.mean(updates))>2*float(np.mean(pairs)),(float(np.mean(updates)),float(np.mean(pairs)))
sys.dont_write_bytecode=True
loader=importlib.util.spec_from_file_location("plate_renderer",root/"build_pilot.py")
module=importlib.util.module_from_spec(loader); loader.loader.exec_module(module)
for scene in story["scenes"]:
    shot_cues=[c for c in cues if c["scene"]==scene["id"]]
    assert " ".join(c["text"] for c in shot_cues)==scene["voiceover"]
    for cue in shot_cues:
        sec=lambda t: np.ceil(t*12)/12
        at=float(sec(cue["start"]+.06))
        module.picture(scene,at,cues)
for l,t,r,b in module.METRICS:
    assert l==1080-r and b<=1440
qa["verified_center_margin_difference_px"]=max(abs(l-(1080-r)) for l,t,r,b in module.METRICS)
qa["decoded_12fps_cadence_pair_mean_difference"]=round(float(np.mean(pairs)),4)
qa["decoded_12fps_cadence_between_pair_mean_difference"]=round(float(np.mean(updates)),4)
qa["dialogue_text_matches_storyboard"]=True
qa_path.write_text(json.dumps(qa,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
positions=[.91,2.14,4.17,7.62,12.35,15.30,17.42,20.33,22.17,28.75,32.50,35.92,38.27,43.48,46.2,51.25]
pts = "+".join(f"eq(n\\,{round(t*24)})" for t in positions)
pw,ph=207,368
raw=ffbytes("-an","-vf",f"select={pts},scale={pw}:{ph}","-pix_fmt","rgb24","-fps_mode","vfr","-f","rawvideo","pipe:1")
images=np.frombuffer(raw,dtype=np.uint8).reshape(-1,ph,pw,3)
assert len(images)==len(positions)
art=Image.new("RGB",(4*224+15,4*408+12),(56,37,27))
draw=ImageDraw.Draw(art)
face=ImageFont.truetype(str(root/"fonts/Baloo2.ttf"),22)
for i,(array,ts) in enumerate(zip(images,positions,strict=True)):
    x,y=14+i%4*224,10+i//4*408
    art.paste(Image.fromarray(array),(x,y))
    draw.text((x,y+370),f"{round(ts*24)/24:05.2f}s",font=face,fill=(255,224,168))
art.save(root/"qa_frames.jpg",quality=93,optimize=True)
print(f"16 checkpoints, 648 motion slots; static pair mean {np.mean(pairs):.3f}, motion update mean {np.mean(updates):.3f}")


