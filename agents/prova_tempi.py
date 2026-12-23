"""Silent test: words.json without a voice (0 credits), at the pace Mark had in harbour. python3 agents/prova_tempi.py <name>. The real voice (agents/eleven.py) overwrites it and the film follows."""
import json, re, sys, os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); W = json.load(open(f"{R}/harbour/voice/words.json"))
syl = lambda w: max(1, len(re.findall(r"[aeiouy]+", re.sub(r"e\b", "", w.lower())))) + .035 * len(w)
gap = lambda w: .30 if w[-1] in ".!?:" else .14 if w[-1] == "," else .02
k = sum(w["end"] - w["start"] for w in W) / sum(syl(w["word"]) for w in W); t, O = .02, []
for w in open(f"{R}/{sys.argv[1]}/script.txt").read().split(): d = k * syl(w); O.append(dict(word=w, start=round(t, 3), end=round(t + d, 3))); t += d + gap(w)
assert all(a["end"] <= b["start"] for a, b in zip(O, O[1:])); json.dump(O, open(f"{R}/{sys.argv[1]}/voice/words.json", "w")); print(len(O), "words", round(t, 1), "s")
i = 0; s = []
for w in O:
    s.append(w)
    if w["word"][-1] in ".!?": print(i, s[0]["start"], " ".join(x["word"] for x in s)); i += 1; s = []
