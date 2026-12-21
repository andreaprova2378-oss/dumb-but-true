"""Free voice for the shorts: Kokoro (local, no credits). Writes <dir>/voice.wav (48 kHz mono) + <dir>/words.json.
usage: python3 agents/tts.py SCRIPT.txt OUT_DIR [voice: am_adam|am_liam|am_michael] [speed]
Word timings: each sentence is voiced alone, then aligned with a small speech recogniser (sherpa-onnx zipformer, token times);
words it does not hear the same way are spread by letter count between their neighbours. Without the model: letter count only.
Model: github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-zipformer-small-en-2023-06-26.tar.bz2 unpacked in $KOKORO_DIR.
Pauses are short on purpose (the reference narrator never stops); "..." keeps a real beat."""
import difflib, glob, json, os, re, sys, subprocess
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
def recogniser():
    d = os.path.join(MODEL, "sherpa-onnx-zipformer-small-en-2023-06-26")
    if not os.path.isdir(d): print("no aligner model: letter-count timings"); return None
    import sherpa_onnx
    f = lambda n: sorted(glob.glob(os.path.join(d, n + "-*.onnx")), key=lambda x: "int8" in x)[0]
    return sherpa_onnx.OfflineRecognizer.from_transducer(encoder=f("encoder"), decoder=f("decoder"), joiner=f("joiner"), tokens=os.path.join(d, "tokens.txt"))
REC = recogniser()
norm = lambda w: re.sub(r"[^a-z']", "", w.lower())
def starts(a, sr, ws):
    """start time of every word of the sentence"""
    n, d, c, prop = sum(len(w) for w in ws), len(a) / sr, 0.0, []
    for w in ws: prop.append(c); c += d * len(w) / n
    if REC is None: return prop
    st = REC.create_stream(); st.accept_waveform(sr, np.concatenate([a, np.zeros(sr // 2, a.dtype)])); REC.decode_stream(st)
    heard = []
    for tok, ts in zip(st.result.tokens, st.result.timestamps):
        if tok.startswith((" ", "\u2581")) or not heard: heard.append([tok.strip(" \u2581"), ts])
        else: heard[-1][0] += tok
    out = [None] * len(ws); out[0] = 0.02
    for m in difflib.SequenceMatcher(None, [norm(w) for w in ws], [norm(h[0]) for h in heard], autojunk=False).get_matching_blocks():
        for i in range(m.size):
            if m.a + i: out[m.a + i] = max(0.02, heard[m.b + i][1] - 0.04)
    known = [i for i, x in enumerate(out) if x is not None]
    for i, x in enumerate(out):
        if x is None:
            a0 = max(k for k in known if k < i); nxt = [k for k in known if k > i]; b0 = nxt[0] if nxt else None
            t1, p1 = (out[b0], prop[b0]) if b0 is not None else (d, d)
            out[i] = out[a0] + (t1 - out[a0]) * (prop[i] - prop[a0]) / max(p1 - prop[a0], 1e-6)
    return [max(out[:i + 1]) for i in range(len(out))]
pieces, words, t = [], [], 0.0
for s in sents:
    a, sr = k.create(s, voice=voice, speed=speed, lang="en-us")
    nz = np.nonzero(np.abs(a) > 0.01)[0]
    a = a[max(0, nz[0] - 600): nz[-1] + 600] if len(nz) else a   # trim silence so timings start at the voice
    ws = s.split(); d = len(a) / sr; b = starts(a, sr, ws) + [d]
    for i, w in enumerate(ws): words.append({"word": w, "start": round(t + b[i], 3), "end": round(t + max(b[i] + 0.05, b[i + 1] - 0.02), 3)})
    pause = 0.45 if s.endswith("...") else 0.16
    pieces += [a, np.zeros(int(pause * sr), dtype=a.dtype)]; t += d + pause
os.makedirs(out, exist_ok=True)
sf.write(os.path.join(out, "voice_raw.wav"), np.concatenate(pieces), sr)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(out, "voice_raw.wav"), "-af", "highpass=f=80,equalizer=f=4500:t=q:w=1:g=3", "-ac", "1", "-ar", "48000", os.path.join(out, "voice.wav")], check=True)
json.dump(words, open(os.path.join(out, "words.json"), "w"), indent=1)
assert words and words[-1]["end"] <= t, "timings must fit inside the audio"
print(f"{voice}: {len(words)} words, {t:.1f} s -> {out}")
