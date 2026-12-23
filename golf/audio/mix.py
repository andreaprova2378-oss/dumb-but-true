"""Sound of the golf film: our fixed theme, one silence (the moment before the blow), one small effect per gesture. Run after the voice changes."""
import json, os, sys, numpy as np
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); sys.path.insert(0, os.path.join(ROOT, "..", "paper"))
from sound import *
S, c = [], []
for w in json.load(open(os.path.join(ROOT, "voice", "words.json"))):
    c.append(w)
    if w["word"][-1] in ".!?": S.append(c); c = []
at = lambda i, j=0: S[i][j]["start"]; DUR = S[-1][-1]["end"] + 1.0; HIT, HAM, H2 = at(3, 4), at(7, 24), at(10, 3) + 0.1
music = theme(DUR, 112, stops=[(HAM - 0.75, HAM + 0.6)], low=[(at(7), HAM), (at(11, 4), at(11, 13))]); sfx = np.zeros(int(DUR * SR)); P = lambda x, t, g=1.0: place(sfx, x, t, g)
P(whoosh(0.9, 900, 300), 0.15, 0.6); P(thump(), 1.13, 1.3); P(thump(), 1.6, 0.5)
[P(squeak(), at(1, 18) + 0.2 + 0.28 * k, 0.3) for k in range(4)]; P(pop(), at(1, 25), 1.0); P(thump(), at(1, 25) + 0.35, 0.6)
P(squeak(), at(2, 8), 0.4); P(sparkle(), at(2, 11), 0.6)
P(whoosh(0.35), HIT - 0.25, 0.7); P(snip(), HIT, 1.2); P(spindown(0.9), at(3, 10), 0.35); P(splash(), at(3, 16) + 0.04, 1.1); P(whoosh(0.8, 500, 1600), at(3, 18), 0.5)
P(ding(), at(4, 7), 0.6); [P(thump(), at(5, 5) + d, g) for d, g in ((0, 1.0), (0.3, 0.4))]; P(coins(), at(6, 4), 0.8)
[P(scrape(0.12), at(7, 1) + 0.42 * k, 0.25) for k in range(5)]; P(thump(), at(7, 11) + 0.3, 0.5); P(whoosh(0.2), HAM - 0.16, 0.8); P(crash(0.8), HAM, 0.5); P(stamp(), HAM, 1.6)
P(wind(at(10) - at(8)), at(8), 0.35); P(pop(), at(8, 15) + 0.1, 0.8); [P(snip(), at(9, 3) - 0.06 + 0.09 * k, 0.6) for k in range(3)]; P(whoosh(0.5, 1500, 400), at(9, 5), 0.5)
P(whoosh(0.35), H2 - 0.25, 0.7); P(snip(), H2, 1.3); P(whoosh(1.6, 300, 1400), H2 + 0.1, 0.5); [P(tick(), at(11, 12) + 0.03 * k, 0.5) for k in range(8)]; P(stamp(), at(11, 12) + 0.1, 0.8)
P(thump(), at(11, 20), 0.7); P(stamp(), at(11, 25), 1.0); P(ding(), S[-1][-1]["end"] + 0.1, 0.6)
master(ROOT, music, sfx)
