"""Sound of the corner film: our theme, street bed, one small effect per gesture."""
import json, os, sys, numpy as np
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); sys.path.insert(0, os.path.join(ROOT, "..", "paper"))
from sound import *
S, c = [], []
for w in json.load(open(os.path.join(ROOT, "voice", "words.json"))):
    c.append(w)
    if w["word"][-1] in ".!?": S.append(c); c = []
at = lambda i, j=0: S[i][j]["start"]; DUR = S[-1][-1]["end"] + 1.0; R = np.random.default_rng(5)
music = theme(DUR, 112, stops=[(at(15, 1), at(16))], low=[(at(6), at(8)), (at(14), at(15))], up=2); sfx = np.zeros(int(DUR * SR)); P = lambda x, t, g=1.0: place(sfx, x, t, g)
def carby(d=1.4, f=88): n = int(d * SR); t = tt(n); e = np.sin(np.linspace(0, np.pi, n)) ** 2; f0 = f * (1.06 - .12 * t / d); return (lp(R.standard_normal(n), 900) * .5 + .5 * lp(np.sign(np.sin(2 * np.pi * np.cumsum(f0) / SR)), 420)) * e
def skid(d=.8): n = int(d * SR); t = tt(n); return (bp(R.standard_normal(n), 900, 3200) * .5 + .4 * np.sin(2 * np.pi * np.cumsum(1250 - 420 * t / d + 60 * np.sin(2 * np.pi * 31 * t)) / SR)) * env(n, .03, .2)
def step(): n = int(.09 * SR); return lp(R.standard_normal(n), 1500) * np.exp(-tt(n) * 60)
def clang(): n = int(1.1 * SR); t = tt(n); return sum(np.sin(2 * np.pi * f * t) * np.exp(-t * k) for f, k in ((410, 4), (873, 6), (1460, 8), (2310, 11))) * .4 + lp(R.standard_normal(n), 3000) * np.exp(-t * 18)
def sawing(d): n = int(d * SR); t = tt(n); return bp(R.standard_normal(n), 1500, 6500) * np.abs(np.sin(2 * np.pi * 4.1 * t)) ** .6 * env(n, .02, .05)
def bird(): n = int(.22 * SR); t = tt(n); return np.sin(2 * np.pi * np.cumsum(2900 + 700 * np.sin(2 * np.pi * 14 * t)) / SR) * env(n, .02, .08) * .5
bed = lp(R.standard_normal(len(sfx)), 260); tm = tt(len(sfx)); g = np.interp(tm, [0, at(6) - .2, at(6), at(8), at(8) + .3, DUR], [1, 1, .25, .25, .8, 1]); sfx += bed * .16 * g
for t in (0.1, .8, 1.5, 2.2, at(7) * 0 + 7.3, 8.4, 32, 33.5, 44, 51.6, 52.5, 53.6, 54.6, 58.6, 59.9, 61.2, 62.4, 63.7): P(carby(), t, .5)
for t in np.arange(at(0, 7) - .2, at(1), .38): P(step(), t, .8)
P(skid(.8), .15, .75); P(skid(.8), .9, .5); P(skid(.7), 1.6, .4); P(skid(.7), 2.2, .35); P(crowd(2.2), 1.2, .4); P(bang(), at(3, 3) + .05, .45); P(pop(), at(3, 8) - .1, .8); P(skid(.7), at(1) + .05, .8); P(squeak(), at(1, 4), .4)
P(skid(.6), at(2, 12) - .5, .8); P(bang(), at(2, 12), 1.3); P(clang(), at(2, 12) + .03, .7); [P(bang(), at(2, 13) + .24 + .12 * k, .6) for k in range(7)]; P(hiss(1.4), at(2, 12) + .4, .3)
P(pop(), at(3, 5), 1.1); P(clang(), at(3, 5) + .03, .3); P(thump(), at(4, 2) - .02, 1.3); P(clang(), at(4, 2), .5); [P(pop(), at(5) - .02 + .07 * k, .6) for k in range(12)]; P(ding(), at(5, 6), .7)
[P(step(), at(6) + .2 * k, .6) for k in range(5)]; P(ding(), at(6, 8), .5); P(sawing(at(7, 3) + .2 - at(7)), at(7), .6); P(clang(), at(7, 3) + .75, .8); P(sawing(.6), at(7, 5), .6); P(bang(), at(7, 7) + .58, 1.1); P(clang(), at(7, 7) + .6, 1.0); [P(scrape(.16), at(7, 10) + .2 * k, .5) for k in range(8)]; P(bubbles(1.2), at(7, 12), .4)
[P(bird(), at(8) + x, .5) for x in (.1, .5, .62, 1.6, 2.1)]; [P(squeak(), at(8, 9) + .2 * k, .3) for k in range(2)]; P(chomp(), at(10, 2), .25)
P(skid(.35), at(11, 6) - .1, .35); [P(tick(), at(11, 6) + .3 * k, .45) for k in range(14)]; P(whoosh(.35, 500, 1800), at(12), .5); P(ding(), at(13, 4), .6); P(ding(), at(13, 11), .5); P(pop(), at(13, 15), .6)
P(buzz(), at(14, 3), .3); P(pop(), at(14, 4), .5); P(crowd(2.2), at(16, 1), .4); P(crowd(1.0), at(18), .35); [P(pop(), at(18, 6) + .09 * k, .8) for k in range(8)]; P(thump(), at(18, 8), .5)
[P(step(), t, .7) for t in np.arange(at(19, 20), DUR - .4, .38)]; P(clang(), at(20, 2) + .28, .9); P(thump(), at(20, 2) + .28, .8); P(crowd(.8), at(20, 2) + .35, .4)
master(ROOT, music, sfx)
