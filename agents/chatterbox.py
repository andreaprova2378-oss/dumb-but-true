"""Free voice (Chatterbox, MIT, CPU, about 8 s of work per second of voice). Setup: python3 -m venv ~/cb && ~/cb/bin/pip install "setuptools<81" chatterbox-tts ; huggingface.co and *.hf.co must be allowed.
~/cb/bin/python agents/chatterbox.py <text file> <out.wav> <ref.wav | -> [exaggeration .65] [cfg .4]
ref: ONLY a CC0 donated voice (https://huggingface.co/kyutai/tts-voices/resolve/main/voice-donations/<Name>.wav) or Andrea's own recording; - = the voice that comes with the model."""
import sys, torch, torchaudio as ta
from chatterbox.tts import ChatterboxTTS
src, out, ref = sys.argv[1:4]; ex, cfg = [float(x) for x in (sys.argv[4:6] + [".65", ".4"][len(sys.argv[4:6]):])]
m = ChatterboxTTS.from_pretrained("cpu"); P = [p for p in open(src).read().split("\n") if p.strip()]; torch.manual_seed(7)
if len(P) == 1: # groups of sentences under 260 characters: longer texts lose words
    S = P[0].replace("? ", "?|").replace("! ", "!|").replace(". ", ".|").split("|"); P = [""]
    for s in S: P = P[:-1] + [(P[-1] + " " + s).strip()] if len(P[-1]) + len(s) < 260 else P + [s]
if ref != "-": m.prepare_conditionals(ref, exaggeration=ex)
ta.save(out, torch.cat([torch.cat([m.generate(p, exaggeration=ex, cfg_weight=cfg), torch.zeros(1, int(.12 * m.sr))], 1) for p in P], 1), m.sr)
