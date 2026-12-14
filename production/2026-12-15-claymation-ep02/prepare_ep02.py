"""Build the Episode 2 storyboard and dialogue timeline from the signed script."""
from argparse import ArgumentParser
import json
from pathlib import Path
import runpy
import sys

import numpy as np

from synthesize_ep02 import ROOT, PILOT, REPO, TAKES, SCRIPT, script_scenes


SR = 48_000
AUDIO = ROOT / "audio"
BOUNDS = (0, 3, 11, 18, 26, 33, 40, 46, 51)
WINDOWS = ((.12, 2.97), (3.36, 10.35), (11.30, 17.50), (18.55, 25.24),
           (26.43, 32.45), (33.35, 38.96), (40.64, 45.10), (46.68, 50.72))
SECOND_SENTENCE = {2: 6.31, 3: 13.83, 4: 21.90, 5: 30.26, 6: 35.84}
FOLEY = (
    ((.2, "pop_cork", .28, .37),),
    ((4.5, "office_keyboard_tap", .72, .60),),
    ((12, "office_mouse_click", .24, .54), (15.8, "comedy_guitar_pluck", .68, .55)),
    ((18.2, "office_chat_ping", .32, .66),),
    ((26, "transition_whoosh_soft", .39, .62), (27.2, "cafe_glass_clink", .47, .55)),
    ((34, "cat_purr_cozy", .88, .56), (38.5, "comedy_woodblock_slip", .49, .53)),
    ((39.8, "comedy_pizzicato_drop", .27, .60), (45.4, "comedy_rimshot", .64, .69)),
    ((46.1, "cat_mew_short", .44, .63),),
)
VISUAL = (
    "Office, close three-quarter shot of Minh proudly lifting the hinged lid of his lunchbox. Rice, egg and greens are visible. Animate his eyelids, eyebrows and the hand on the lid.",
    "Office, medium shot of Minh eating lunch with chopsticks beside the pale clay computer. Apply TIẾT KIỆM as handwriting to the blank yellow note. Animate the chopsticks, hand and a pleased blink.",
    "Office, close medium angle. Minh leans back, dreams about buying a new car, then presses the mouse. Give him a deliberate blink, a raised brow and a little shift in his shoulders.",
    "Office, phone at chest height. Minh glances at the group notification through his round glasses, hesitates, then nods. A tiny light on the clay phone is a physical prop detail.",
    "Sidewalk café, wide portrait two-shot with chipped mustard wall, red stool, blue stool and a large milk tea with tapioca and egg cream. Minh lowers the drink. Mỡ shifts an ear and blinks beside him. Hand-letter the cardboard sign CÀ PHÊ SỮA ĐÁ.",
    "Sidewalk café, intimate two-shot of Minh sipping through a straw and justifying the treat. Mỡ gives him a side-eye and shifts his tail or ear. Both puppets blink.",
    "Sidewalk café, three-quarter close-up of Mỡ. His ear tips lower during the little sigh, then the eyes settle on the drink and turn toward Minh. Show a distinct slow blink with the same sculpted eyelids.",
    "Sidewalk café, near eye-level close-up of Mỡ looking into the lens, blink before his teasing final question. Minh stays in soft focus behind him, absorbed in the bill on his phone.",
)


def write_json(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def srt_time(sec):
    ms = round(sec * 1000)
    return f"{ms//3600000:02}:{ms//60000%60:02}:{ms//1000%60:02},{ms%1000:03}"


def make_storyboard(scenes, prompts=None):
    v5 = json.loads((PILOT / "revisions/v5/storyboard.json").read_text(encoding="utf-8"))
    prefix, suffix, locks = (v5[k] for k in ("style_prefix", "style_suffix", "visual_lock"))
    board = {"title": "Mang cơm nhà tiết kiệm 40 nghìn và cái kết lúc 3 giờ chiều",
             "script": SCRIPT.relative_to(REPO).as_posix(), "script_commit": "6ff217a", "duration": BOUNDS[-1],
             "dimensions": [1080, 1920], "motion_fps": 12, "delivery_fps": 24,
             "visual_lock": locks, "style_prefix": prefix, "style_suffix": suffix,
             "reference": "production/2026-12-14-claymation-pilot-01/revisions/v5/final_draft.mp4",
             "bgm": "bgm_kitchen_banter_acoustic.mp3", "bgm_fade_seconds": [39.70, 39.85],
             "voice_presets": {"Minh": "Hải Đăng", "Mỡ": "VOICEVOX:白上虎太郎"},
             "subtitle": {"font": "Baloo 2 ExtraBold", "center_x": 540, "maximum_width": 760, "bottom_y": 1432},
             "scenes": []}
    for i, scene in enumerate(scenes):
        effects = []
        for at, name, length, gain in FOLEY[i]:
            event = {"at_seconds": at, "file": f"sfx_{name}.mp3", "duration": length, "gain": gain, "pitch_percent": 0}
            if name == "cat_mew_short":
                event["peak_relative_to_voice_db"] = -16
            assert (REPO / "assets/audio/sfx" / event["file"]).is_file(), event
            assert event["file"] in scene["visual_source"]
            effects.append(event)
        cast = ("Minh",) if i < 4 else (("Mỡ",) if i == 6 else ("Minh", "Mỡ"))
        descriptions = " ".join(f"{actor}: {locks[actor]}." for actor in cast)
        board["scenes"].append({"id": i+1, "start": BOUNDS[i], "end": BOUNDS[i+1], "plates": [f"S{i+1:02d}"],
                                "speaker": "Minh" if i < 6 else "Mỡ", "voiceover": scene["dialogue"],
                                "vietsub": scene["subtitle"], "prompt_en": f"{prefix} {descriptions} {VISUAL[i]} {suffix}",
                                "motion": "local_stop_motion", "sfx": effects})
    if prompts:
        board["imagegen_prompts"] = json.loads(prompts.read_text(encoding="utf-8"))
    assert len({fx["file"] for shot in board["scenes"] for fx in shot["sfx"]}) == 12
    write_json(ROOT / "storyboard.json", board)
    return board


def dialogue(ff, board):
    helpers = runpy.run_path(str(PILOT / "revisions/v3/render_v3.py"))
    fit, pilot = helpers["fit_take"], helpers["pilot"]
    pcm = np.zeros(board["duration"] * SR, dtype=np.float32)
    cache_dir = AUDIO / "conformed"
    cache_dir.mkdir(exist_ok=True)
    cue_map = []

    def level(take, target=.132, peak=.77):
        return take * min(target / pilot.rms(take), peak / np.max(np.abs(take)))

    sigh, tempo = fit(ff, TAKES / "mo-sigh.wav", .44)
    sigh *= 10 ** (-19.5/20) / np.max(np.abs(sigh))
    sigh_start = round(40.13 * SR)
    sigh_end = sigh_start + len(sigh)
    pcm[sigh_start:sigh_end] = sigh
    pilot.wav(ff, cache_dir / "mo-sigh.wav", sigh[:, None])
    for shot, (start, limit) in zip(board["scenes"], WINDOWS, strict=True):
        scene_number = shot["id"]
        src = [TAKES / f"{scene_number:02d}-{seq+1:02d}.wav" for seq in range(len(shot["voiceover"]))]
        gap = .11 if scene_number == 1 else .31
        room = limit - start - gap*(len(src)-1)
        natural = [fit(ff, path, 20)[0] for path in src]
        natural_lengths = np.array([len(take) for take in natural], dtype=np.float64) / SR
        windows = room*natural_lengths/natural_lengths.sum()
        if scene_number == 1:
            # The hook's first sentence needs its own speaking room after the second take changes.
            windows[:] = (1.09, room-1.09)
        for seq, (path, available, line) in enumerate(zip(src, windows, shot["vietsub"], strict=True),1):
            if seq == 2 and scene_number in SECOND_SENTENCE:
                start = max(start, SECOND_SENTENCE[scene_number])
                available = min(available, limit-start)
            voice, pace = fit(ff, path, float(available))
            voice = level(voice)
            first = round(start*SR)
            last = first + len(voice)
            assert last <= round(limit*SR), (scene_number, last/SR, limit)
            pcm[first:last] = voice
            cue_start = sigh_start / SR if scene_number == 7 else first / SR
            cue_map.append({"id": len(cue_map)+1, "scene": scene_number, "speaker": shot["speaker"],
                            "start": cue_start, "speech_start": first/SR, "speech_end": last/SR,
                            "end": min(last/SR+.10, shot["end"]), "text": line, "tempo": pace})
            pilot.wav(ff, cache_dir/path.name, voice[:, None])
            start = last / SR + gap
            print(f"{scene_number:02d} {first/SR:.3f}–{last/SR:.3f} ×{pace:.3f} {line}", flush=True)
    assert len(cue_map) == 14 and all(a["end"] <= b["start"] for a,b in zip(cue_map, cue_map[1:]))
    assert 40 < sigh_start/SR < sigh_end/SR < cue_map[-2]["speech_start"]
    pilot.wav(ff, AUDIO / "voiceover.wav", pcm[:, None])
    write_json(AUDIO / "voice_timing.json", cue_map)
    write_json(AUDIO / "sigh_timing.json", {"start": sigh_start/SR, "end": sigh_end/SR, "peak_dbfs": -19.5, "tempo": tempo})
    (ROOT / "subtitles.srt").write_text("\n".join(f"{q['id']}\n{srt_time(q['start'])} --> {srt_time(q['end'])}\n{q['text']}\n" for q in cue_map), encoding="utf-8")


if __name__ == "__main__":
    sys.dont_write_bytecode = True
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--ffmpeg", default="ffmpeg")
    parser.add_argument("--prompts", type=Path)
    args = parser.parse_args()
    dialogue(args.ffmpeg, make_storyboard(script_scenes(), args.prompts))
