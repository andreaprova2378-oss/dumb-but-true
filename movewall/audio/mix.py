"""Sound of "He Stole a Bank One Inch at a Time": a tiptoe heist tune (C minor, 116, plucked bass, clarinet). It stops dead on the squeak; while the guard listens there is only a heartbeat. The wall has its own low scrape, the same at the start and at the end."""
import json, os, sys, numpy as np
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); sys.path.insert(0, os.path.join(ROOT, "..", "paper"))
from sound2 import *
S, c = [], []
for w in json.load(open(os.path.join(ROOT, "voice", "words.json"))):
    c.append(w)
    if w["word"][-1] in ".!?": S.append(c); c = []
at = lambda i, j=0: S[i][j]["start"]; end = lambda i: S[i][-1]["end"]; DUR = S[-1][-1]["end"] + 1.45; N = int(DUR * SR); music, sfx = np.zeros(N), np.zeros(N); P = lambda x, t, g=1.0: place(sfx, x, max(0, t), g); M = lambda x, t, g=1.0: place(music, x, max(0, t), g); A = at
Q = 60 / 116; T0 = .02; CH = ((36, 43), (36, 43), (41, 36), (43, 38), (44, 39), (41, 48), (43, 38), (36, 43)); UP = ((60, 63, 67), (60, 63, 67), (60, 65, 68), (59, 62, 67), (60, 63, 68), (60, 65, 68), (59, 62, 65), (60, 63, 67))
TN = ((0, 72), (.5, 71), (1, 72), (2.5, 67), (3, 68), (4, 67), (4.5, 66), (5, 67), (6.5, 63), (8, 65), (8.5, 68), (9, 72), (10, 71), (10.5, 72), (11, 68), (12, 67), (13, 62), (13.5, 65), (14, 71), (16, 72), (16.5, 75), (17, 80), (18, 79), (18.5, 75), (19, 72), (20, 68), (20.5, 72), (21, 77), (22, 75), (23, 72), (24, 74), (24.5, 71), (25, 67), (26, 65), (27, 62), (28, 63), (28.5, 62), (29, 63), (30, 60))
SQ = A(13, 2) + .02; HERO = A(21, 6) - .1
# b bass, k brush, z plucked tune, c clarinet, p piano chords, d drums, r brass, s strings
L = [(T0, A(2) - .05, "bkz"), (A(3) - .05, A(5) - .05, "bkcp"), (A(5), A(7) - .05, "bkzc"), (A(9), A(10) - .06, "bkzp"), (A(10), A(10, 4) - .1, "b"), (A(11), A(12) - .1, "bkcpz"), (A(12), SQ - .12, "b"), (A(18), A(18, 4) - .1, "bd"), (A(18, 4), A(19) - .1, "bdrps"), (HERO, A(22) - .1, "bdrpzck"), (A(23), A(24) - .05, "bz"), (A(24), end(24) - .15, "bkzs")]
on = lambda t, k: any(a <= t < b and k in s for a, b, s in L)
for k in range(int(DUR / Q) + 1):
    t, bar, bt = T0 + k * Q, k // 4 % 8, k % 4
    if on(t, "b") and bt % 2 == 0: M(string(CH[bar][bt // 2], .6, .6, 1500), t, 1.0)
    if on(t + Q / 2, "b") and bt == 3: M(string(CH[bar][1] - 1, .3, .6, 1500), t + Q / 2, .5)
    if on(t, "p") and bt % 2: [M(piano(m, .3), t, .20) for m in UP[bar]]
    if on(t, "k"): M(brush(), t, .5 if k % 2 else .22); M(brush(), t + Q / 2, .16)
    if on(t, "d"): M(kick(), t, .5) if bt % 2 == 0 else M(snare(), t, .22)
    if on(t, "s") and bt == 0: M(strn([m + 12 for m in UP[bar]], 4 * Q + .1), t, .4)
for rep in range(5):
    for b, m in TN:
        t = T0 + (rep * 32 + b) * Q
        if on(t, "z"): M(string(m, .4, .4, 5200), t, .6)
        if on(t, "c"): M(clar(m - 12, .26), t, .30)
        if on(t, "r"): M(brass(m - 12, .26), t, .32)
M(brass(39, .8), A(2, 2), .3); M(brass(38, 1.0), A(2, 2) + .5, .3)                      # prison
[M(brass(m, .9), A(18, 4) - .06, .3) for m in (48, 55, 60, 63, 67, 72)]                  # the vault
M(strn([48, 54, 57], end(19) - A(19)), A(19), .5); [M(brass(m, .7), A(20, 3), .28) for m in (49, 55, 58, 61)] # the manager
M(snare_roll(.7), HERO - .7, .35); [M(string(m, .5, .4, 4000), A(22) + .28 * k, .6) for k, m in enumerate((67, 63, 60))]
# ---- effects
def grind(d, f=52): n = int(d * SR); t = tt(n); x = lp(R.standard_normal(n), 420) * (.55 + .45 * np.abs(np.sin(2 * np.pi * 7 * t))) + .5 * np.sin(2 * np.pi * f * t) * (.6 + .4 * np.sin(2 * np.pi * 11 * t)); return x * env(n, .05, .12) * .8
def eeek(d=.6): n = int(d * SR); t = tt(n); f = 1500 + 700 * t / d + 60 * np.sin(2 * np.pi * 23 * t); ph = 2 * np.pi * np.cumsum(f) / SR; return (np.sin(ph) + .5 * np.sin(2.01 * ph) + .25 * np.sin(3.02 * ph)) * (.7 + .3 * np.sin(2 * np.pi * 37 * t)) * env(n, .03, .12) * .35
def heart(): x = np.zeros(int(.5 * SR)); place(x, thump(), 0, 1.0); place(x, thump(), .17, .7); return lp(x, 220)
def sniff(d=.35): n = int(d * SR); return bp(R.standard_normal(n), 1100, 4600) * np.linspace(.2, 1, n) * env(n, .05, .04) * .8
def siren(d): return wail(d) * np.linspace(.4, 1, int(d * SR))
def creak(d=.5): n = int(d * SR); t = tt(n); f = 150 + 110 * t / d; return bp(np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * (R.random(n) > .3), 400, 2200) * env(n, .05, .1) * .4
def clunk(): x = np.zeros(int(.5 * SR)); place(x, thump(), 0, 1.2); place(x, stamp(), .02, .9); place(x, bp(R.standard_normal(int(.12 * SR)), 1200, 4200) * env(int(.12 * SR), .001, .1), 0, .6); return x
W = lambda t: P(whoosh(.3, 400, 2400), t - .18, .5)
P(grind(.34), 0, 1.2); P(grind(.34), .42, 1.1); [P(step(), .1 + .3 * k, .4) for k in range(3)]; P(gasp(.25), .76, .5)
a, b = A(0, 4), A(0, 8); P(grind(b - a, 46), a, 1.3); P(ding(), a + .12, .5); [P(tick(), a + .15 * k, .5) for k in range(int((b - a) / .15))]; P(whoosh(.7, 300, 2600), b - .1, .8); [P(crick(), b + .5 + .5 * k, .3) for k in range(2)]
P(grind(A(1, 5) - A(1) - .1), A(1) - .05, 1.1); P(sniff(.4), A(1, 5) + .5, .5); P(grind(.9), A(1, 5) + .1, .4)
P(eeek(.35), A(2) + .08, .35); P(clunk(), A(2, 2) - .06, 1.5); P(rumble(.6), A(2, 2), .4)
W(A(3) - .08); [P(scrape(.13), A(3) + .1 + .27 * k, .5) for k in range(9)]; P(squeak(), A(3) + .5, .35); [P(paper_rip(.1), A(3) + .6 + .12 * k, .35) for k in range(4)]; P(squeak(), A(3) + 1.6, .3)
[P(pop(), A(4) + x, .4) for x in (.5, 1.0)]; W(A(4, 5)); P(ding(), A(4, 5) + .3, .9); P(chomp(), A(4, 5) + .6, .5)
[P(step(), A(5) + .05 + .26 * k, .7) for k in range(4)]; P(scrape(.9), A(5) + .02, .45); P(tick(), A(5) + 1.0, 1.0)
W(A(6)); P(sparkle(), A(6) + .3, .5); [P(chomp(), A(6) + .62 + .33 * k, .7) for k in range(3)]; P(snip(), A(6, 6) + .12, 1.8); P(tick(), A(6, 6) + .80, .9)
P(ding(), A(7), .5); P(boing(), A(8) + .35, .5)
u0, u1 = A(9) - .08, A(10) - .06; [(P(grind((u1 - u0) / 6 * .55), u0 + (u1 - u0) * k / 6, .9), P(tick(), u0 + (u1 - u0) * k / 6, .9)) for k in range(6)]
SL = A(10, 4) - .06; [P(crick(), A(10) + .4 * k, .35) for k in range(3)]; P(whoosh(.3, 200, 1800), SL - .2, .7); P(clunk(), SL + .08, 1.7); P(boom(.8), SL + .08, .7); P(crash(.8), SL + .1, .18); P(gasp(.4), SL + .3, .7); P(crowd(1.2), SL + .35, .55)
W(A(11)); TN_ = A(11, 9) - .06; P(grind(1.6), A(11), .5); P(pop(), TN_, 1.2); P(boing(), TN_ + .05, .6); P(squeak(), TN_ + .3, .35)
P(wind(1.0), A(12) - .1, .4); [P(crick(), A(12) + .1 + .45 * k, .3) for k in range(2)]; P(grind(SQ - A(13) + .05), A(13), 1.0); P(eeek(.75), SQ, 1.5)
[P(step(), A(14) + .08 * 0 + .2 * k, .9) for k in range(4)]; h0, h1 = A(14) + .7, A(17); [P(heart(), h0 + .62 * k, .9 + .06 * k) for k in range(int((h1 - h0) / .62))]
P(sniff(.35), A(15) + .55, .6); P(sniff(.4), A(15) + 1.05, .8); P(sniff(.5), A(15) + 1.6, 1.1); P(whoosh(.2, 300, 1500), A(16) - .12, .5); P(creak(.6), A(16) + .1, .5)
[P(step(), A(17) + .05 + .28 * k, .8 - .15 * k) for k in range(4)]; P(gasp(.5)[::-1], A(17) + .5, .5)
GO = A(18, 2) - .05; P(grind(1.2, 44), GO, 2.0); P(rumble(1.2), GO, .8); P(clunk(), GO + 1.13, 1.5); P(sparkle(), GO + 1.3, .8)
P(clunk(), A(19) - .06, .9); [P(tick(), A(19) + .05 * k, .7) for k in range(6)]; P(creak(.8), A(19), 1.1); [P(step(), A(20) + .05 + .22 * k, .8) for k in range(4)]; P(coins(), A(20) + .5, .6); [P(paper_rip(.08), A(20) + .3 + .14 * k, .25) for k in range(6)]; P(gag_snd(), end(20) - .1, .5)
P(gasp(.3), A(21) + .02, .6); P(crowd(1.0), A(21) + .3, .5); P(siren(A(22) - HERO + .1), HERO - .35, .55); P(skid(.6), HERO - .1, .45); P(tick(), HERO + .4, 1.0); P(tick(), HERO + .52, .9); MG = A(21, 12) - .05; P(sparkle(), MG, .8); P(crowd(1.1), MG, .7); P(ding(), MG, .6)
P(boing(), A(22) + .3, .45); W(A(23)); P(pop(), A(23) + .04, .9); P(ding(), A(23) + .12, .8); P(gag_snd(), end(23) - .05, .45)
IN = A(24, 6) - .05; P(grind(1.5, 52), A(24), .9); P(crick(), A(24) + .3, .25); HIT = IN + .72; P(grind(.35, 44), HIT - .1, 1.8); P(clunk(), HIT + .1, 1.4); [P(tick(), HIT + .3 + .07 * k, .8) for k in range(5)]; P(gasp(.3), HIT + .25, .7); P(eeek(.4), DUR - .5, .5)
sfx += lp(R.standard_normal(N), 260) * .10
music[int((SQ - .02) * SR):int((A(18) - .02) * SR)] = 0; i = int((HIT - .02) * SR); music[i:] = 0
music = eq(music, [(0, 0), (3000, 0), (5000, 5), (11000, 6), (24000, 6)]); sfx = eq(sfx, [(0, 0), (3500, 0), (6000, 3), (24000, 3)])
master(ROOT, music, sfx)
