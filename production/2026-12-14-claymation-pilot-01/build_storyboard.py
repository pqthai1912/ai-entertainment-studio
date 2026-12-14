import json,re,sys
from pathlib import Path
root=Path(sys.argv[1]); out=Path(sys.argv[2]); locks=json.loads((out/"visual_locks.json").read_text(encoding="utf-8"))
name="2026-12-14-claymation-pilot-01"
source=root/"scripts"/(name+".md")
rows=[line.split("|")[1:6] for line in source.read_text(encoding="utf-8-sig").splitlines() if re.match(r"^\| \*\*\d+\*\* \|",line)]
cuts=[0,3,11,19,27,35,42,49,54]
spec=[
("O1","85mm desk-side close-up, Minh deadpan stares at his clay phone by a mustard sticky note. His round frames and blue badge are prominent, monitor sticky notes in shallow focus."),
("O2","50mm desk-side medium flashback, same puppet, coffee mug, cream clay monitor and yellow notes. He beams and types at a clay keyboard, both hands on keys."),
("O3 O4","Macro insert of sticky notes accumulating across the desk monitor, then hard cut to a tight slumped Minh with fully drooping eyebrows. Leave room on the monitor for distinct editorial bill labels."),
("A1","35mm sidewalk café establishing portrait, seated Minh lowering a milk coffee glass on the red table, orange Mỡ on blue seat. Warm mustard wall and small handmade sign."),
("A2 B2","50mm medium two-shot Minh takes a sip beside half-lidded Mỡ, then close insert of Mỡ's clay ear cocked and a tiny judgmental side glance."),
("B1 B3","Close-up of the clay phone resting on red plastic stool, then punch in on Minh frozen with straw in mouth, round glasses and blue badge recognizable. Dark blank phone screen for post graphics."),
("A3","Telephoto reaction of Mỡ upright on blue seat looking sideways from the glass toward Minh. Hold almost still for the judgmental punchline; tiny sculpted eyelid pose change."),
("A4","Tight low-angle close-up of Mỡ looking directly toward lens, with Minh forehead down on red café table in background, blue badge and plasticine texture visible where plausible.")
]
cues=[
[(.2,"office_chat_ping",1,.38,0)],
[(4,"office_keyboard_tap",1.05,.76,0)],
[(11.5,"pop_cork",1,.42,0),(13,"pop_cork",1,.42,3),(16.5,"comedy_fail_trombone",1.50,.38,0)],
[(19,"transition_whoosh_soft",.85,.38,0),(20.2,"cafe_glass_clink",1,.38,0)],
[(28,"cat_purr_cozy",1.8,.29,0)],
[(35.5,"office_chat_ping",.9,.40,4),(39.5,"comedy_pizzicato_drop",1.55,.36,0)],
[(42,"cat_hiss_judge",.56,.40,0),(48.2,"comedy_rimshot",1,.42,0)],
[(49.5,"cat_mew_short",.60,.43,0)]
]
s=[]
for i,(row,(frames,prompt),fx) in enumerate(zip(rows,spec,cues,strict=True)):
    _,_,_,voice,badge=[z.strip() for z in row]
    voice=re.sub(r"^.\[MỠ — giọng trầm phán xét\].\s*","",voice)
    cast=f"Minh is a {locks['mh']}." if i<=2 else f"Minh is a {locks['mh']}. Mỡ is a {locks['mo']}."
    if i==6: cast=f"Mỡ is a {locks['mo']}."
    s.append({"id":i+1,"start":cuts[i],"end":cuts[i+1],"speaker":"Minh" if i<6 else "Mỡ",
        "voiceover":voice,"card":badge.replace("<br>","\n"),"plates":frames.split(),
        "prompt_en":f"{locks['pre']} {cast} {prompt} {locks['suf']}",
        "sfx":[{"at_seconds":at,"file":"sfx_"+f+".mp3","duration":dur,"gain":g,"pitch_percent":pitch}
               for at,f,dur,g,pitch in fx]})
board={"title":"Lương 5 phút, họp 5 phút","script":"scripts/"+name+".md","script_commit":"097c847",
       "duration":54,"dimensions":[1080,1920],"motion_fps":12,"delivery_fps":24,
       "style_prefix":locks["pre"],"style_suffix":locks["suf"],
       "visual_lock":{"Minh":locks["mh"],"Mỡ":locks["mo"]},
       "bgm":"bgm_sly_bassoon_deadpan.mp3","bgm_relative_rms_db":-22,"bgm_fade_seconds":[41.85,42.0],
       "subtitle_max_width":752,"subtitle_center_x":540,"subtitle_bottom":1440,
       "voice_presets":{"Minh":"Hải Đăng","Mỡ":"Đức Trí"},"scenes":s}
(out/"storyboard.json").write_text(json.dumps(board,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
assert all(x["prompt_en"].startswith(locks["pre"]) and x["prompt_en"].endswith(locks["suf"]) for x in s)
assert sum(len(x["voiceover"].split()) for x in s)==138

