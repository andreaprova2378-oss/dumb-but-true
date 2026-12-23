"""Sound of the parachute film: fixed theme, one silence (the perfect one tips), one small effect per gesture."""
import json, os, sys, numpy as np
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); sys.path.insert(0, os.path.join(ROOT, "..", "paper"))
from sound import *
S, c = [], []
for w in json.load(open(os.path.join(ROOT, "voice", "words.json"))):
    c.append(w)
    if w["word"][-1] in ".!?": S.append(c); c = []
at = lambda i, j=0: S[i][j]["start"]; DUR = S[-1][-1]["end"] + 1.0
music = theme(DUR, 108, stops=[(at(6, 13), at(7, 1))], low=[(0, at(0, 14)), (at(5), at(6, 3))], up=2); sfx = np.zeros(int(DUR * SR)); P = lambda x, t, g=1.0: place(sfx, x, t, g)
[P(snip(), 1.0 + 0.3 * k, 0.5) for k in range(7)]; P(paper_rip(0.35), at(0, 14), 1.0); P(crowd(1.6), at(1, 1), 0.5)
[P(whoosh(0.8, 300, 900), at(1, 24) + 0.87 * k, 0.3 + 0.12 * k) for k in range(5)]; P(splash(), at(2, 7), 0.9); P(squeak(), at(2, 7) + 0.3, 0.4)
[P(tick(), at(3, 3) + 0.35 * k, 0.4) for k in range(8)]; P(pop(), at(3, 14) - 0.1, 0.8); P(wind(at(5) - at(4)), at(4), 0.4); P(sparkle(), at(4, 16), 0.6)
P(snip(), at(5, 5), 1.4); P(whoosh(0.7, 1500, 300), at(5, 5) + 0.05, 0.9); P(whoosh(0.5, 300, 1200), at(6, 3), 0.8); P(pop(), at(6, 3) + 0.2, 0.7)
P(whoosh(0.8, 400, 1400), at(7, 13), 0.9); P(whoosh(0.8, 400, 1400), at(7, 27), 0.9); P(wind(2.5), at(8), 0.3); P(ding(), at(8, 9), 0.8); P(ding(), at(9, 12), 0.9)
P(crowd(2.5), at(10, 2), 0.3); [P(whoosh(0.4, 400, 1000), at(10, k), 0.5) for k in (10, 12, 14)]; P(pop(), at(10, 21) - 0.2, 0.9); P(splash(), at(10, 21) + 0.4, 0.5)
master(ROOT, music, sfx)
