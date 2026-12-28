"""Can the voice still be understood under music and effects? python3 agents/orecchio.py <film> <mix.wav|film.mp4>
Listens two sentences at a time and prints script against heard: an empty or wrong line = lower music and effects there (example: end of plug/audio/mix.py)."""
import glob, json, os, subprocess, sys, numpy as np, soundfile as sf, sherpa_onnx
name, src = sys.argv[1:3]; root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
d = os.path.join(os.environ.get("KOKORO_DIR", "/home/claude/tts"), "sherpa-onnx-zipformer-small-en-2023-06-26")
g = lambda q: sorted(glob.glob(os.path.join(d, q + "-*.onnx")), key=lambda y: "int8" in y)[0]
R = sherpa_onnx.OfflineRecognizer.from_transducer(encoder=g("encoder"), decoder=g("decoder"), joiner=g("joiner"), tokens=os.path.join(d, "tokens.txt"))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-ac", "1", "-ar", "16000", "/tmp/m16.wav"], check=True); w, _ = sf.read("/tmp/m16.wav", dtype="float32")
S, c = [], []
for x in json.load(open(os.path.join(root, name, "voice", "words.json"))):
    c.append(x)
    if x["word"][-1] in ".!?": S.append(c); c = []
for i in range(0, len(S), 2):
    q = sum(S[i:i + 2], []); st = R.create_stream()
    st.accept_waveform(16000, np.concatenate([np.zeros(4800, "float32"), w[int(max(0, q[0]["start"] - .1) * 16000):int((q[-1]["end"] + .06) * 16000)], np.zeros(8000, "float32")])); R.decode_stream(st)
    print(f"{q[0]['start']:5.1f}s", " ".join(x["word"] for x in q), "\n   ->", st.result.text.strip().lower() or "(NOTHING)")
