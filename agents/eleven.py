"""ElevenLabs voice -> <dir>/voice.wav (48 kHz) + words.json, no extra credits.
usage: python3 agents/eleven.py <name>/script.txt <name>/voice [speed 1.12] [longest pause in s, before the speed-up 0.3]
Needs <name>/voice/raw.mp3. Caps the silences, speeds up without changing pitch, then times every script word with sherpa-onnx (free)."""
import difflib, glob, json, os, re, subprocess, sys
import numpy as np, sherpa_onnx, soundfile as sf
src, out = sys.argv[1], sys.argv[2]; speed = float(sys.argv[3]) if len(sys.argv) > 3 else 1.12; cap = float(sys.argv[4]) if len(sys.argv) > 4 else 0.3
P = lambda n: os.path.join(out, n); ff = lambda *a: subprocess.run(["ffmpeg", "-v", "error", "-y", *a], check=True)
SR = 48000; ff("-i", P("raw.mp3"), "-ac", "1", "-ar", str(SR), P("full.wav")); a, _ = sf.read(P("full.wav"))
h = SR // 100; n = len(a) // h; rms = np.sqrt((a[: n * h].reshape(n, h) ** 2).mean(1)); quiet = rms < 0.012 * max(1, 1) * (np.percentile(rms, 95) / 0.15)
keep, i = [], 0
while i < n:
    j = i
    while j < n and quiet[j] == quiet[i]: j += 1
    s, e = i * h, j * h; m = int(cap * SR)
    if quiet[i] and i == 0: s = max(s, e - h * 3)
    elif quiet[i] and j == n: e = min(e, s + h * 15)
    if quiet[i] and e - s > m: keep += [a[s: s + m // 2], a[e - m // 2: e]]
    else: keep.append(a[s:e])
    i = j
x = keep[0]; f = int(0.004 * SR); r = np.linspace(0, 1, f)
for k in keep[1:]: # 4 ms crossfade at every join: no clicks
    if len(k) > f and len(x) > f: x = np.concatenate([x[:-f], x[-f:] * (1 - r) + k[:f] * r, k[f:]])
    else: x = np.concatenate([x, k])
sf.write(P("cut.wav"), x, SR); ff("-i", P("cut.wav"), "-af", (f"rubberband=tempo={speed}:transients=crisp:formant=preserved:pitchq=quality:window=short," if speed != 1 else "") + "highpass=f=70", "-ar", str(SR), P("voice.wav"))
v, _ = sf.read(P("voice.wav")); ff("-i", P("voice.wav"), "-ar", "16000", P("v16.wav")); w16, _ = sf.read(P("v16.wav"), dtype="float32")
d = os.path.join(os.environ.get("KOKORO_DIR", "/home/claude/tts"), "sherpa-onnx-zipformer-small-en-2023-06-26"); g = lambda q: sorted(glob.glob(os.path.join(d, q + "-*.onnx")), key=lambda y: "int8" in y)[0]
R = sherpa_onnx.OfflineRecognizer.from_transducer(encoder=g("encoder"), decoder=g("decoder"), joiner=g("joiner"), tokens=os.path.join(d, "tokens.txt"))
q = np.sqrt(np.convolve(w16 ** 2, np.ones(1600) / 1600, "same"));
words = open(src).read().split(); norm = lambda w: re.sub(r"[^a-z']", "", w.lower()); D = len(v) / SR; t = [None] * len(words); t[0] = 0.02
def listen(lo, hi): # one pass with pieces of lo..hi seconds, split where it is quietest
    cuts, got = [0], []
    while len(w16) - cuts[-1] > hi * 16000: b = cuts[-1] + int(lo * 16000); cuts.append(b + int(np.argmin(q[b: cuts[-1] + int(hi * 16000)])))
    for s, e in zip(cuts, cuts[1:] + [len(w16)]):
        st = R.create_stream(); st.accept_waveform(16000, np.concatenate([np.zeros(3200, "float32"), w16[s:e], np.zeros(8000, "float32")])); R.decode_stream(st); first = True
        for tok, ts in zip(st.result.tokens, st.result.timestamps):
            if first or tok.startswith((" ", "\u2581")): got.append([tok.strip(" \u2581"), s / 16000 + ts - 0.2])
            else: got[-1][0] += tok
            first = False
    return got
# the recogniser goes deaf after shouting in long pieces: several passes, each fills only the words still missing, in order
for lo, hi in ((5, 11), (1.2, 3.5), (2, 5), (0.7, 2.2)):
    heard = listen(lo, hi)
    for m in difflib.SequenceMatcher(None, [norm(w) for w in words], [norm(y[0]) for y in heard], autojunk=False).get_matching_blocks():
        for k in range(m.size):
            i, z = m.a + k, max(0.02, heard[m.b + k][1] - 0.04); lo_ = max([y for y in t[:i] if y is not None], default=0); hi_ = min([y for y in t[i + 1:] if y is not None], default=D)
            if t[i] is None and lo_ < z < hi_: t[i] = z
known = [k for k, y in enumerate(t) if y is not None]; miss = [w for w, y in zip(words, t) if y is None]
for k in range(len(t)):
    if t[k] is None:
        p = max(z for z in known if z < k); nx = [z for z in known if z > k]; e = t[nx[0]] if nx else D - 0.1; to = nx[0] if nx else len(t); L = [len(w) + 2 for w in words[p:to]]; t[k] = t[p] + (e - t[p]) * sum(L[: k - p]) / sum(L)
loud = lambda s, e: np.nonzero(q[int(s * 16000): max(int(e * 16000), int(s * 16000) + 1)] > 0.02)[0]
for k in range(1, len(t)): # a start that falls on the tail of the word before: move it past the silence
    e = t[k + 1] if k + 1 < len(t) else D; z = q[int(t[k] * 16000): int(e * 16000)][::160]; L = z > 0.02; i = 0
    gap = next((i for i in range(len(L) - 7) if not L[i: i + 7].any()), None)
    if gap is not None and gap < 0.6 * len(L) and L[gap:].any(): on = gap + int(np.argmax(L[gap:])); t[k] += on / 100 if z[on:].max() > 1.3 * z[: gap + 1].max() else 0
W = []
for k, w in enumerate(words):
    e = t[k + 1] - 0.02 if k + 1 < len(t) else D; z = loud(t[k], e); W.append({"word": w, "start": round(t[k], 3), "end": round(max(t[k] + 0.05, min(e, t[k] + (z[-1] / 16000 if len(z) else 0.2))), 3)})
json.dump(W, open(P("words.json"), "w"), indent=1); [os.remove(P(y)) for y in ("full.wav", "cut.wav", "v16.wav")]
assert all(W[k]["start"] <= W[k + 1]["start"] for k in range(len(W) - 1)) and W[-1]["end"] <= D + 0.01
print(f"{len(W)} words, {D:.1f} s ({len(a) / SR:.1f} raw), not heard: {miss}")
