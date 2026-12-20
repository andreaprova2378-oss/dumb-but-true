"""Free voice for the shorts: Kokoro (local, no credits). Writes <dir>/voice.wav (48 kHz mono) + <dir>/words.json.
usage: python3 agents/tts.py SCRIPT.txt OUT_DIR [voice: am_adam|am_liam|am_michael] [speed]
Word timings: Kokoro gives none, so each sentence is voiced alone and its words share its length by letter count.
shortcut: proportional timings drift up to ~0.1 s inside long sentences; fine for one-word captions and mouth flaps."""
import json, os, re, sys, subprocess
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro

HERE = os.path.dirname(os.path.abspath(__file__))
MODEL = os.environ.get("KOKORO_DIR", "/home/claude/tts")
src, out = sys.argv[1], sys.argv[2]
voice = sys.argv[3] if len(sys.argv) > 3 else "am_adam"
speed = float(sys.argv[4]) if len(sys.argv) > 4 else 1.12
text = " ".join(open(src).read().split())
sents = [s for s in re.split(r"(?<=[.!?])\s+", text) if s]
k = Kokoro(os.path.join(MODEL, "kokoro.onnx"), os.path.join(MODEL, "voices.bin"))
pieces, words, t = [], [], 0.0
for s in sents:
    a, sr = k.create(s, voice=voice, speed=speed, lang="en-us")
    nz = np.nonzero(np.abs(a) > 0.01)[0]
    a = a[max(0, nz[0] - 600): nz[-1] + 600] if len(nz) else a   # trim silence so timings start at the voice
    ws = s.split(); n = sum(len(w) for w in ws); d = len(a) / sr; c = t
    for w in ws:
        dw = d * len(w) / n; words.append({"word": w, "start": round(c, 3), "end": round(c + dw * 0.9, 3)}); c += dw
    pause = 0.38 if s.endswith(("...", "?", "!")) or len(ws) > 6 else 0.28
    pieces += [a, np.zeros(int(pause * sr), dtype=a.dtype)]; t += d + pause
os.makedirs(out, exist_ok=True)
sf.write(os.path.join(out, "voice_raw.wav"), np.concatenate(pieces), sr)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(out, "voice_raw.wav"), "-af", "highpass=f=80,equalizer=f=4500:t=q:w=1:g=3", "-ac", "1", "-ar", "48000", os.path.join(out, "voice.wav")], check=True)
json.dump(words, open(os.path.join(out, "words.json"), "w"), indent=1)
assert words and words[-1]["end"] <= t, "timings must fit inside the audio"
print(f"{voice}: {len(words)} words, {t:.1f} s -> {out}")
