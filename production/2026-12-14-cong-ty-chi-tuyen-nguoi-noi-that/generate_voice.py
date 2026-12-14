"""Generate the approved Vietnamese narration one scene at a time."""
import argparse
import json
from pathlib import Path
import subprocess
import wave

import numpy as np

ROOT = Path(__file__).resolve().parent
SR = 48000

def run(ffmpeg, *args, data=None):
    return subprocess.run([ffmpeg, "-hide_banner", "-loglevel", "error", *args],
                          input=data, capture_output=True, check=True).stdout

def read_pcm(raw):
    return np.frombuffer(raw, dtype="<i2")

def write_pcm(file, pcm):
    with wave.open(str(file), "wb") as output:
        output.setparams((1, 2, SR, 0, "NONE", "not compressed"))
        output.writeframes(np.asarray(pcm, dtype="<i2").tobytes())

def srt_time(seconds):
    ms = round(seconds*1000)
    return f"{ms//3600000:02}:{ms//60000%60:02}:{ms//1000%60:02},{ms%1000:03}"

def count_break(text):
    words = text.split()
    if len(text) < 36:
        return text
    mid = min(range(2, len(words)-1), key=lambda i: abs(len(" ".join(words[:i])) - len(" ".join(words[i:]))))
    return " ".join(words[:mid])+"\n"+" ".join(words[mid:])

def build(ffmpeg, voice):
    script = json.loads((ROOT/"storyboard.json").read_text(encoding="utf-8"))
    out = ROOT/"audio"
    originals = out/"tts"
    originals.mkdir(parents=True, exist_ok=True)
    audio = [originals/f"{shot['id']:02d}.wav" for shot in script["shots"]]
    if any(not p.exists() for p in audio):
        from vieneu import Vieneu
        tts = Vieneu(device="cpu", backend="onnx")
        tts.get_preset_voice(voice)
        for shot, path in zip(script["shots"], audio):
            if path.exists():
                continue
            signal = tts.infer(shot["voiceover"], voice=voice, temperature=.20 if shot["id"] in (6, 8, 13) else (.26 if shot["id"] in (1, 11, 12) else .55), max_new_frames=210)
            if len(signal) < SR//2:
                raise ValueError(f"Empty generated speech: scene {shot['id']}")
            print(f"Voice {shot['id']:02d}: {len(signal)/SR:.2f}s",flush=True)
            write_pcm(path, np.clip(signal*32767, -32768, 32767))


    master = np.zeros(round(script["duration_seconds"]*SR),dtype=np.int16)
    cues, timing = [], []
    for shot, original in zip(script["shots"], audio):
        pcm = read_pcm(run(ffmpeg, "-i", str(original), "-ar", str(SR), "-ac", "1", "-f", "s16le", "-"))
        blocks = pcm[:len(pcm)//480*480].astype(np.float32).reshape(-1,480)
        active = np.flatnonzero(np.sqrt(np.mean(blocks*blocks, axis=1)) >= 58)
        if not len(active):
            raise ValueError(f"Empty narration in shot {shot['id']}")
        lo = max(0, int(active[0])*480-960)
        hi = min(len(pcm), (int(active[-1])+1)*480+2400)
        pcm = pcm[lo:hi]
        max_len = round((shot["duration_seconds"]-.23)*SR)
        tempo = max(1., len(pcm)/max_len*1.012) if len(pcm)>max_len else 1.
        if tempo > 1:
            pcm = read_pcm(run(ffmpeg,"-f","s16le","-ar",str(SR),"-ac","1","-i","pipe:0",
                               "-af",f"atempo={tempo:.6f}","-f","s16le","pipe:1",data=pcm.tobytes()))
        if len(pcm) > max_len:
            raise ValueError(f"Narration still exceeds slot in shot {shot['id']}: {len(pcm)/SR:.3f}s")
        start_samples=round((shot["start_seconds"]+.09)*SR)
        master[start_samples:start_samples+len(pcm)] = pcm
        start = start_samples/SR
        end = min(shot["end_seconds"]-.035, (start_samples+len(pcm))/SR+.11)
        caption = count_break(shot["voiceover"])
        cues.append(f"{shot['id']}\n{srt_time(start)} --> {srt_time(end)}\n{caption}\n")
        timing.append({"id":shot["id"],"start":start,"end":end,"speech_seconds":round(len(pcm)/SR,3),
                       "additional_tempo":round(tempo,3),"caption":caption})
        print(f"{shot['id']:02d} {start:05.2f}-{end:05.2f} {len(pcm)/SR:.2f}s tempo={tempo:.3f}",flush=True)
    write_pcm(out/"voiceover.wav",master)
    (ROOT/"subtitles.srt").write_text("\n".join(cues),encoding="utf-8")
    (out/"voice_timing.json").write_text(json.dumps(timing,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--ffmpeg",default="ffmpeg")
    parser.add_argument("--voice",default="Hải Đăng")
    options=parser.parse_args()
    build(options.ffmpeg, options.voice)





