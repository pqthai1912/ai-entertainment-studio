"""Create the approved Episode 2 dialogue with the two locked voices."""
from argparse import ArgumentParser
import json
from pathlib import Path
import re
import runpy
import wave

import numpy as np


ROOT = Path(__file__).resolve().parent
REPO = ROOT.parents[1]
PILOT = ROOT.parent / "2026-12-14-claymation-pilot-01"
SCRIPT = REPO / "scripts/2026-12-15-claymation-ep02.md"
TAKES = ROOT / "audio/takes"


def script_scenes():
    rows = re.findall(r"^\|\s*\*\*[1-8]\*\*\s*\|[^\n]+", SCRIPT.read_text(encoding="utf-8"), re.M)
    assert len(rows) == 8
    scenes = []
    for row in rows:
        _, index, _, visual, speech, subtitle, _ = (column.strip() for column in row.split("|"))
        number = int(index.strip("*"))
        if number < 7:
            dialogue = re.split(r"(?<=[.!?])\s+", speech)
            assert dialogue == subtitle.split("<br>")
        else:
            dialogue = [re.search(r"\*\*JP:\*\* `([^`]+)`", speech).group(1).removeprefix("ふぅ…")]
        scenes.append({"id": number, "dialogue": dialogue,
                       "subtitle": subtitle.split("<br>") if number < 7 else [subtitle.replace("<br>", " ")],
                       "visual_source": visual})
    return scenes


def write_pcm(path, samples, rate):
    with wave.open(str(path), "wb") as audio:
        audio.setparams((1, 2, rate, 0, "NONE", "not compressed"))
        audio.writeframes(np.round(np.clip(samples, -1, 0.99997)*32768).astype("<i2").tobytes())


def synthesize_minh(scenes):
    from vieneu import Vieneu

    model = Vieneu(device="cpu", backend="onnx", threads=4)
    try:
        for scene in scenes[:6]:
            for seq, line in enumerate(scene["dialogue"], 1):
                take = TAKES / f"{scene['id']:02d}-{seq:02d}.wav"
                if take.exists():
                    continue
                pcm = model.infer(line, voice="Hải Đăng", temperature=0.28, max_new_frames=280)
                assert len(pcm) / model.sample_rate > 0.30 and np.isfinite(pcm).all(), line
                write_pcm(take, pcm, model.sample_rate)
                print(f"{take.name} {len(pcm)/model.sample_rate:.2f}s {line}", flush=True)
    finally:
        model.close()


def synthesize_mo(scenes, deps):
    from voicevox_core import StyleId
    from voicevox_core.blocking import Onnxruntime, OpenJtalk, Synthesizer, VoiceModelFile

    helper = runpy.run_path(str(PILOT / "revisions/v5/synthesize_mo.py"))
    dll, = deps.rglob("voicevox_onnxruntime.dll")
    dictionary, = deps.rglob("sys.dic")
    synth = Synthesizer(Onnxruntime.load_once(filename=str(dll)), OpenJtalk(str(dictionary.parent)),
                        acceleration_mode="CPU", cpu_num_threads=4)
    with VoiceModelFile.open(str(deps / "9.vvm")) as model:
        synth.load_voice_model(model)
    specs = [(12, 1.23, .15, -.08, 3.60), (32, 1.22, .09, .22, 3.62)]
    info = {"voice": "白上虎太郎 (Shirakami Kotarou)", "credit": "VOICEVOX:白上虎太郎",
            "engine": "VOICEVOX CORE 0.16.4 / 9.vvm 0.16.4", "dialogue": []}
    for scene, (style_value, intonation, lift, tail, maximum) in zip(scenes[6:], specs, strict=True):
        style = StyleId(style_value)
        speech, = scene["dialogue"]
        # Keep a small breath between the line and its playful ending.
        model_text = speech.replace("にゃー", "、にゃー")
        query = helper["audio_query"](synth, model_text, style)
        query.speed_scale = 1.04
        query.intonation_scale = intonation
        query.pre_phoneme_length = .025
        query.post_phoneme_length = .05
        moras = helper["voiced_moras"](query)
        i = next(i for i, mora in enumerate(moras) if mora.text == "ニャ")
        ending = moras[i:]
        assert len(ending) == 2 and ending[0].consonant == "ny"
        ending[0].pitch += lift
        ending[1].pitch += tail
        ending[0].vowel_length = max(ending[0].vowel_length, .110)
        ending[1].vowel_length = max(ending[1].vowel_length, .145)
        for phrase in query.accent_phrases:
            if phrase.pause_mora:
                phrase.pause_mora.vowel_length = min(.10, max(.07, phrase.pause_mora.vowel_length))
        helper["fit_moras"](query, maximum, reserved=ending)
        raw = synth.synthesis(query, style, enable_interrogative_upspeak=False)
        (TAKES / f"{scene['id']:02d}-01.wav").write_bytes(raw)
        info["dialogue"].append({"scene": scene["id"], "text": speech, "style": style_value,
                                 "kana": query.kana, "speed_scale": query.speed_scale})
    breath = PILOT / "revisions/v5/audio/mo-sigh-source.wav"
    (TAKES / "mo-sigh.wav").write_bytes(breath.read_bytes())
    info["sigh_source"] = breath.relative_to(REPO).as_posix()
    (ROOT / "audio/jp_voice.json").write_text(json.dumps(info, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    print(json.dumps(info, ensure_ascii=False, indent=2), flush=True)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("speaker", choices=("minh", "mo"))
    parser.add_argument("--voicevox-dir", type=Path)
    args = parser.parse_args()
    TAKES.mkdir(parents=True, exist_ok=True)
    if args.speaker == "minh":
        synthesize_minh(script_scenes())
    else:
        if not args.voicevox_dir:
            parser.error("--voicevox-dir is required for Mỡ")
        synthesize_mo(script_scenes(), args.voicevox_dir)
