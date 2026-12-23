"""Sound of "He Moved a Harbour With Light Bulbs": a magic-show band. It stops whenever a light goes out, and after the match there are only engines."""
import json, os, sys, numpy as np
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); sys.path.insert(0, os.path.join(ROOT, "..", "paper"))
from sound2 import *
S, c = [], []
for w in json.load(open(os.path.join(ROOT, "voice", "words.json"))):
    c.append(w)
    if w["word"][-1] in ".!?": S.append(c); c = []
at = lambda i, j=0: S[i][j]["start"]; end = lambda i: S[i][-1]["end"]; DUR = S[-1][-1]["end"] + 1.35; N = int(DUR * SR); music, sfx = np.zeros(N), np.zeros(N); P = lambda x, t, g=1.0: place(sfx, x, t, g); M = lambda x, t, g=1.0: place(music, x, t, g)
# ---- score: G minor, 126, 8 bars
Q = 60 / 126; CH = ((43, 50), (43, 50), (48, 43), (43, 38), (50, 45), (50, 42), (43, 50), (46, 50)); UP = ((58, 62, 67), (58, 62, 67), (60, 63, 67), (58, 62, 67), (60, 66, 69), (60, 66, 69), (58, 62, 67), (58, 62, 65))
TN = ((0, 67), (.5, 70), (1, 74), (2, 73), (2.5, 74), (3, 70), (4, 67), (5, 66), (5.5, 67), (6, 70), (8, 72), (8.5, 75), (9, 79), (10, 78), (10.5, 79), (11, 75), (12, 74), (13, 70), (14, 67), (16, 69), (16.5, 72), (17, 78), (18, 77), (18.5, 78), (19, 74), (20, 72), (21, 69), (22, 66), (24, 67), (24.5, 70), (25, 74), (26, 79), (27, 78), (28, 79), (29, 74), (30, 70), (31, 74))
A = at; CK = .46; L = [(CK, A(1) - .1, "bdprz"), (A(1), A(3) - .05, "bz"), (A(3), A(4) - .1, "bzu"), (A(4), A(5) - .06, "bzcu"), (A(5), A(6) - .1, "b"), (A(6), A(7) + .4, "bzcu"), (A(8), A(8, 5) - .1, "b"), (A(8, 5), A(8, 11) - .1, "buz"), (A(8, 11), A(10) - .15, "bdpzcus"), (A(13) - .1, A(14) - .15, "bdprzcu"), (A(15), A(16) - .1, "b"), (A(17), A(17, 8) - .1, "z"), (A(18), A(19) - .15, "bdpzcus")]
on = lambda t, k: any(a <= t < b and k in s for a, b, s in L)
for k in range(int(DUR / Q) + 1):
    t, bar, bt = CK + k * Q, k // 4 % 8, k % 4
    if on(t, "b") and bt % 2 == 0: M(string(CH[bar][bt // 2], .7, .6, 1500), t, 1.0)
    if on(t, "p") and bt % 2: [M(piano(m, .35), t, .22) for m in UP[bar]]
    if on(t, "u"): M(brush(), t, .5 if k % 2 else .2)
    if on(t, "d"): M(kick(), t, .5) if bt % 2 == 0 else M(snare(), t, .22)
    if on(t, "s") and bt == 0: M(strn([m + 12 for m in UP[bar]], 4 * Q + .1), t, .5)
for rep in range(4):
    for b, m in TN:
        t = CK + (rep * 32 + b) * Q
        if on(t, "z"): M(string(m, .45, .35, 5200), t, .6)
        if on(t, "c"): M(clar(m - 9 if m % 12 in (0, 3, 7, 10) else m - 8, .28), t, .28)
        if on(t, "r"): M(brass(m - 12, .26), t, .36)
[M(brass(m, .9), CK, .3) for m in (43, 50, 55, 58, 62, 67)]
[M(strn([43 + k, 50 + k, 55 + k], .7), at(11) + .6 * k, .4) for k in range(4)]; [M(tick(), at(10) + .25 * k, .5) for k in range(15)]
M(snare_roll(.8), at(14, 3) - .85, .35); [M(brass(m, .8), at(14, 3), .3) for m in (50, 54, 57, 62, 66)]
[M(strn([31, 38, 43 + q], 1.0), at(16) + .8 * q, .4) for q in range(2)]
# ---- effects
def clunk(g=1.0): x = np.zeros(int(.5 * SR)); place(x, thump(), 0, 1.2); place(x, stamp(), .02, .9); place(x, bp(R.standard_normal(int(.12 * SR)), 1200, 4200) * env(int(.12 * SR), .001, .1), 0, .6); return x * g
def drone(d, f=62, up=1.0): n = int(d * SR); t = tt(n); ff = f * np.linspace(1, up, n); x = sum(np.sin(2 * np.pi * np.cumsum(ff * k * q) / SR) / k ** .7 for k in range(1, 7) for q in (1, 1.013)); return lp(x * (.7 + .3 * np.sin(2 * np.pi * 1.9 * t)), 900) * env(n, .25, .35) * .22
def bomb_whistle(d=.35): n = int(d * SR); return np.sin(2 * np.pi * np.cumsum(np.linspace(2100, 900, n)) / SR) * env(n, .03, .05) * .35
def match_(): n = int(.55 * SR); return bp(R.standard_normal(n), 1800, 9000) * (np.exp(-tt(n) * 7) + .8 * np.exp(-((tt(n) - .12) / .05) ** 2)) * env(n, .004, .2)
def creak(d=.5): n = int(d * SR); t = tt(n); f = 190 + 120 * t / d; return bp(np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * (R.random(n) > .3), 500, 2400) * env(n, .05, .1) * .4
def relays(t0, d, n, g=.6): [P(tick() * 1.3, t0 + d * k / n, g * (1 - .4 * k / n)) for k in range(n)]
P(creak(.3), .08, .6); P(clunk(), CK - .03, 1.5); relays(CK + .08, .9, 22); P(fwoom(1.2), CK, .9); P(buzz(), CK + .1, .12)
P(drone(at(1) - at(0, 8) + .1), at(0, 8) - .15, 1.3); P(wind(1.5), at(0, 8) - .1, .35); P(whoosh(.3, 400, 2400), at(0, 8) - .2, .6)
P(whoosh(.3, 500, 2600), at(1) - .2, .5); P(pop(), at(2, 1) - .04, 1.1); P(sparkle(), at(2, 1) + .02, .7); P(squeak(), at(2, 1) + .3, .35); P(murmur(1.2, 1), at(3) + .25, .45); [P(thump(), at(3) + .3 + .28 * k, .4) for k in range(5)]; P(tick(), at(3) + .95, .7)
[P(scrape(.14), at(4) + .05 + .26 * k, .4) for k in range(6)]; P(gull(), at(4) + .7, .3); P(sea(2.0), at(5) - .1, .4); P(ding(), at(5) + .5, .8); P(glock(79), at(5) + .5, .6)
P(hiss(1.0), at(6), .5); P(fwoom(.9), at(6) + .1, .8); P(wind(1.2), at(7) - .1, .9); P(whoosh(.5, 300, 2600), at(7) + .15, .9); P(gag_snd(), end(7) - .1, .5); P(gag_snd(), end(7) + .06, .35)
P(sea(1.6), at(8), .35); P(ding(), at(8) + .38, 1.0); P(sparkle(), at(8) + .4, .5); a, b = at(8, 5) - .1, at(8, 11) - .1; P(drone(b - a, 88, 1.25), a, 1.1); P(honk(392, .2), a + .5, .3); P(sea(1.4), b, .4); [P(chalk(), b + .85 + .07 * k, .5) for k in range(8)]
cb = at(8, 19) - .05
for t in (cb, cb + .45, cb + .8, cb + .22, cb + .62): P(whoosh(.25, 300, 1800), t - .1, .6); P(stamp(), t + .12, .9); P(paper_rip(.12), t + .05, .3)
P(creak(.3), at(9), .5); P(flap(), at(9, 3) - .06, .9); [P(squeak(), at(9, 4) + .1 * k, .3) for k in range(4)]; P(ding(), at(9, 4) + .38, .7); relays(at(9, 4) + .4, .5, 14)
OFF, ON = at(11, 1) - .05, at(11, 7) - .05; [P(crick(), at(10) + .1 + .55 * k, .4) for k in range(3)]; P(clunk(), OFF - .03, 1.2); P(spindown(.9), OFF, .5); relays(OFF, .7, 9, .4); P(clunk(), ON - .03, 1.5); P(fwoom(1.0), ON, 1.0); relays(ON, .7, 18)
P(drone(at(13) - at(12) + .2, 70, .8), at(12) - .15, 1.6); P(whoosh(.8, 200, 1500), at(12) + .1, .8)
A13 = at(13) - .12
for k, x in enumerate((.1, .42, .7, 1.05, 1.4, 1.62, 1.95, 2.3, 2.62)): P(boom(1.1), A13 + x, .75 if k else 1.1); P(clunk(.6), A13 + x - .06, .7); k % 3 == 0 and P(bomb_whistle(), A13 + x - .36, .5); P(flap(), A13 + x + .1, .35)
P(whoosh(.35, 500, 2600), at(14) - .25, .5); P(clunk(), at(14) - .12, .7); P(ding(), at(14, 3), .5); P(murmur(1.2, 1), at(14, 3) + .1, .3); P(drone(end(16) - at(15) + .3, 58), at(15) - .1, .9); [P(beep(1250, .06), at(15) + .4 * k, .25) for k in range(5)]; [P(beep(1750, .07), at(16) + .14 * k, .3) for k in range(8)]
DO = at(17, 8) - .05; [P(creak(.18) if k % 3 == 1 else step(), at(17) + .05 + .27 * k, .55) for k in range(7)]; P(creak(.4), DO - .1, .9); P(gasp(.35), at(17, 11), .9); P(squeak(), at(17, 11) + .3, .5); P(bubbles(1.0), at(17, 11), .4); P(hiss(1.0), at(17, 11), .12)
P(horn(1.3), at(18) - .1, .45); [P(gull(), at(18) + x, .35) for x in (.5, 1.2, 2.0)]; P(murmur(1.7, 1), at(18, 8) - .1, .9); P(sea(4.0), at(18), .3)
MT = at(19, 5) - .02; [P(crick(), at(19) + .05 + .4 * k, .3) for k in range(2)]; P(match_(), MT - .06, 1.6); P(gasp(.4), MT + .55, .8); e = DUR - MT - .5; x = drone(e, 74, .72); P(x * np.linspace(.15, 1.5, len(x)), MT + .5, 1.7); P(bomb_whistle(.42) * 1.3, DUR - .45, .55)
sfx += lp(R.standard_normal(N), 260) * .12
i = int((MT - .1) * SR); music[i:] = 0; j0, j1 = int((OFF - .05) * SR), int((ON - .05) * SR); music[j0:j1] *= .35
music = eq(music, [(0, 0), (3000, 0), (5000, 5), (11000, 6), (24000, 6)]); sfx = eq(sfx, [(0, 0), (3500, 0), (6000, 3), (24000, 3)])
master(ROOT, music, sfx)
