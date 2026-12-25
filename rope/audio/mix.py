"""Sound of "1 Skinny Guy vs the 40 Strongest Men in Town": a stubborn work march (D minor, 126: tuba, stomps, clarinet), a ticking clock under every countdown, lazy vibes for the forty who do nothing, dead silence before the whistle, then a circus gallop (D major, 160) for the forty in the air."""
import json, os, sys, numpy as np
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); sys.path.insert(0, os.path.join(ROOT, "..", "paper"))
from sound2 import *
S, c = [], []
for w in json.load(open(os.path.join(ROOT, "voice", "words.json"))):
    c.append(w)
    if w["word"][-1] in ".!?": S.append(c); c = []
assert len(S) == 29, len(S)
A = lambda i, j=0: S[i][j]["start"]; end = lambda i: S[i][-1]["end"]; DUR = S[-1][-1]["end"] + 1.75; N = int(DUR * SR); music, sfx = np.zeros(N), np.zeros(N); P = lambda x, t, g=1.0: place(sfx, x, max(0, t), g); M = lambda x, t, g=1.0: place(music, x, max(0, t), g)
def tuba(m, d): return lp(osc(m, d, ((1, 1), (2, .6), (3, .35), (4, .15)), .002, .015, .06), 700) * .8
# ---- music: a list of (from, to, letters); t tuba, k stomp and brush, c clarinet tune, l low tune, v vibes, s strings, d drums, r brass off beats
CH = ((38, 45), (38, 45), (43, 38), (45, 40), (38, 45), (46, 41), (43, 45), (38, 38)); UP = ((62, 65, 69), (62, 65, 69), (62, 67, 70), (61, 64, 69), (62, 65, 69), (62, 65, 70), (62, 67, 70), (62, 65, 69))
TN = ((0, 74), (1, 69), (1.5, 70), (2, 69), (3, 65), (4, 62), (5, 65), (5.5, 69), (6, 74), (8, 70), (9, 67), (9.5, 69), (10, 70), (11, 74), (12, 73), (13, 69), (14, 64), (15, 69), (16, 74), (17, 77), (17.5, 76), (18, 74), (19, 69), (20, 70), (21, 74), (22, 77), (23, 74), (24, 70), (24.5, 69), (25, 67), (26, 69), (27, 73), (28, 74), (29, 69), (30, 62))
G0 = A(24) + .36; L = [(0, A(2) - .05, "tkcr"), (A(2), end(2), "t"), (A(3), A(4) - .05, "ts"), (A(4), A(5) - .1, "tkl"), (A(6), A(6, 3) + .4, "tkdr"), (A(7) + .3, A(8) - .05, "l"), (A(8), A(9) - .05, "tkcd"), (A(9, 3), end(9), "t"), (A(11), A(13) - .05, "v"), (A(13), A(14) - .1, "vt"), (A(15), A(16) - .1, "t"), (A(16), end(16), "vk"), (A(17), A(18) - .05, "tkl"), (A(18), A(19) - .1, "tkdrc"), (A(21), end(21), "l"), (A(22), end(22) - .05, "ts")]
on = lambda t, k: any(a <= t < b and k in s for a, b, s in L)
Q = 60 / 126
for k in range(int(G0 / Q) + 1):
    t, bar, bt = k * Q, k // 4 % 8, k % 4
    if on(t, "t") and bt % 2 == 0: M(tuba(CH[bar][bt // 2], .36), t, 1.0)
    if on(t, "k"): M(stamp() if bt % 2 == 0 else brush(), t, .38 if bt % 2 == 0 else .45); M(brush(), t + Q / 2, .16)
    if on(t, "d"): M(kick() if bt % 2 == 0 else snare(), t, .45 if bt % 2 == 0 else .24)
    if on(t, "r") and bt % 2: [M(brass(m, .14), t, .2) for m in UP[bar]]
    if on(t, "v"): M(vibe(UP[bar][(0, 2, 1, 2)[bt]] + 12, 1.1), t, .42); bt == 0 and M(string(CH[bar][0], .8, .6, 1200), t, .7)
    if on(t, "s") and bt == 0: M(strn(UP[bar], 4 * Q + .1), t, .5)
for rep in range(4):
    for b, m in TN:
        t = (rep * 32 + b) * Q
        if on(t, "c"): M(clar(m, .3), t, .5)
        if on(t, "l"): M(clar(m - 12, .36), t, .6)
Q2 = 60 / 160; GC = ((38, 45, (66, 69, 74)), (43, 38, (67, 71, 74)), (45, 40, (64, 69, 73)), (38, 45, (66, 69, 74))); GT = (86, 85, 86, 81, 78, 81, 74, 78, 79, 78, 79, 83, 86, 83, 79, 74, 85, 83, 81, 79, 76, 79, 73, 76, 78, 81, 86, 90, 86, 81, 78, 74)
stop = A(28) - .1; END = DUR; YNK = END - 1.42
for k in range(int((END - G0) / (Q2 / 2)) + 1): # the gallop: off when he sees the rope, one last bar after the yank
    t, e = G0 + k * Q2 / 2, k % 32; a, b, up = GC[k // 8 % 4]
    if stop < t < YNK + .05 or t > END - .45: continue
    soft = A(27) - .05 < t < stop
    if k % 4 == 0: M(tuba(a if k % 8 == 0 else b, .2), t, .9); M(kick(), t, .2 if soft else .5)
    if k % 4 == 2: [M(brass(m, .1), t, .1 if soft else .2) for m in up]; M(snare(), t, .08 if soft else .24)
    M(whis(GT[e], Q2 / 2) if soft else clar(GT[e], Q2 / 2 + .02), t, .45); not soft and M(brush(), t, .15)
M(tuba(38, .5), END - .42, 1.0); [M(brass(m, .4), END - .42, .25) for m in (62, 66, 69, 74)]
# ---- effects
def creak(d, f=95): n = int(d * SR); t = tt(n); return bp(np.sign(np.sin(2 * np.pi * np.cumsum(f * (1 + .35 * np.sin(2 * np.pi * 1.2 * t))) / SR)) * (.5 + .5 * R.standard_normal(n)), 300, 1700) * env(n, .05, .1) * .5
def toot(d): n = int(d * SR); t = tt(n); return (sum(np.sin(2 * np.pi * f * (1 - .03 * np.exp(-t * 14)) * t + .3 * np.sin(2 * np.pi * 6 * t)) for f in (466, 587, 740, 932)) * .25 + bp(R.standard_normal(n), 900, 5000) * .3) * env(n, .03, .18)
def bell(f=196): n = int(2.0 * SR); t = tt(n); return sum(g * np.sin(2 * np.pi * f * k * t) * np.exp(-t * dd) for k, g, dd in ((.5, .5, 1.2), (1, 1, 1.6), (1.19, .6, 2.2), (2, .6, 3), (2.74, .35, 4.5), (4.1, .2, 7))) * .5
def twang(): n = int(.6 * SR); t = tt(n); return np.sin(2 * np.pi * np.cumsum(120 + 260 * np.exp(-t * 9)) / SR + 3 * np.sin(2 * np.pi * 27 * t)) * np.exp(-t * 7) * .9
def clank(f=700): n = int(.5 * SR); t = tt(n); return sum(np.sin(2 * np.pi * f * k * t) / k for k in (1, 2.76, 5.4)) * np.exp(-t * 11) * .5
def chug(a, b, g, s=.17): [P(hp(hiss(.12), 500), t, g * (1 if k % 4 == 0 else .55)) or P(thump(), t, g * .7) for k, t in enumerate(np.arange(a, b, s))]
W = lambda t, g=.5, d=.35: P(whoosh(d, 400, 2600), t - d / 2, g)
clock = lambda a, b, g=.9: [P(tick(), t, .4 * g * (1 if k % 2 == 0 else .6)) for k, t in enumerate(np.arange(a, b, .25))]
heave = lambda a, b, g=.3: [P(growl(.45), t, g) or P(stamp(), t + .1, g) for t in np.arange(a, b, .838)]
P(creak(A(1) - .1), 0, .5); P(scrape(1.1), 0, .7); heave(0, A(2), .32); P(stamp(), A(1) + .49, 1.1); P(thump(), A(1) + .49, 1.0); W(A(1) + .3, .4)
P(scrape(end(2) - A(2) + .2), A(2), .8); P(skid(.5), A(2) + .1, .2); clock(A(3), A(4), 1.0); P(creak(1.2), A(3), .25)
P(whoosh(1.2, 300, 2400), A(4, 4), .5); P(hiss(.8), A(4, 8), .4); P(gasp(.3), A(4, 11), .4); P(ding(), A(4, 11), .4); clock(A(5), A(6), 1.1); W(A(5, 3), .5)
HIT = A(6, 3) + .43; heave(A(6), A(6) + .5, .5); P(whoosh(.4, 300, 1800), HIT - .38, .7); P(crash(1.0), HIT, .55); P(boom(.7), HIT, .8); [P(thump(), HIT + .08 + .085 * k, .8 - .06 * k) for k in range(10)]; [P(pop(), HIT + .15 + .13 * k, .35) for k in range(6)]
P(pop(), A(7) + .05, .4); P(boing(), A(7) + .15, .4); clock(A(7) + .1, A(8), 1.0); W(A(8), .6)
P(clank(520), A(8) + .24, .9); P(clank(530), A(8) + .4, .35); P(creak(A(9) - A(8) - .3), A(8) + .3, .5); UPP = A(9) + .16; P(creak(.2, 60), A(9) - .06, .8); P(pop(), UPP, 1.1); P(boom(.8), UPP, .8); [P(thump(), UPP + .2 + .1 * k, .4) for k in range(4)]; P(whoosh(.8, 300, 1500), UPP + .1, .4); P(gasp(.4), UPP + .1, .5)
heave(A(10), A(10) + .4, .5); P(pop(), A(10) + .49, .6); P(squeak(), A(10) + 1.29, .3); P(ding(), A(10, 7), .35)
[P(purr(.7), A(11) + 1.3 * k, .5) for k in range(3)]; P(beep(1400, .06), A(12) + .1, .25); P(beep(1700, .06), A(12) + .24, .25); P(murmur(2.4, .3), A(12), .5); [P(chomp(), A(12, 6) + .28 * k, .3) for k in range(3)]
P(bubbles(1.4), A(13), .5); [P(step(), A(13) + .24 * k, .9) for k in range(6)]; P(gasp(.3), A(13, 3), .25)
clock(A(14), A(15), 1.2); heave(A(14), A(15) - .2, .35); P(squeak(), A(15) + .3, .3); P(gasp(.35), A(15) + .55, .5); P(crowd(1.1), A(16), .25); [P(glock(96 + k), A(16) + .2 + .3 * k, .35) for k in range(3)]; P(chomp(), A(16, 4), .5)
W(A(17) + .2, .6); W(A(17) + .45, .5); [P(snip(), A(17) + .49 + .1 * k, .45) or P(creak(.08, 130), A(17) + .49 + .1 * k, .5) for k in range(14)]
heave(A(18), A(19), .8); P(creak(A(19) - A(18)), A(18), .8); P(whoosh(1.0, 500, 3000), A(18), .5); P(gasp(.4), A(18) + .1, .4)
P(bell(), A(19) + .18, 1.0); P(bell(), A(19) + 1.6, .3); P(flap(), A(19) + .3, .4); P(hiss(1.0), A(20), .25); P(gasp(.6), A(20) + .65, .35)
[P(whoosh(.14, 600, 2600), A(21) + .09 * k, .22) or P(thump(), A(21) + .5 + .09 * k, .35) for k in range(13)]; P(coins(), A(21, 4), .35)
P(scrape(end(22) - A(22)), A(22), .6); P(creak(1.3), A(22), .6); P(skid(1.0), A(22) + .1, .25)
GO = A(23, 2); P(toot(.5), GO, .3); P(toot(.7), end(23) - .08, 1.3); P(hiss(.6), GO + .1, .5); chug(GO + .25, G0 - .05, .5, .13)
P(tick(), A(24) + .1, .8); P(twang(), G0, 1.0); P(whoosh(.5, 300, 3200), G0 - .05, .8); P(gasp(.4), G0, .5); P(crowd(1.0), G0, .5)
BK = A(24, 2) + .30; P(boom(1.2), BK, 1.3); P(crash(1.3), BK, .6); [P(stamp(), BK + .07 * k, .8 - .07 * k) for k in range(8)]
[P(flap(), A(24, 6) + .12 * k, .7) for k in range(4)]; W(A(24, 7), .8); P(rattle(.4), A(24, 7), .3); P(glock(84), A(24, 9) - .05, .5); P(glock(88), A(24, 9) + .07, .5); W(A(24, 9) + .3, .9, .5); P(gasp(.4), A(24, 9) + .35, .6); P(pop(), A(24, 9) + .5, .4)
chug(A(25), A(27), .4); P(toot(.4), A(25) + .3, .3); P(crowd(end(26) - A(25)), A(25), .3); P(wind(A(27) - A(26)), A(26), .5); P(whoosh(.5, 500, 3000), A(26), .5)
[P(gull(), A(27) + .2 + .9 * k, .12) for k in range(2)]; [P(whoosh(.16, 700, 1900), A(27) + .1 + .285 * k, .14) for k in range(6)]
RS = A(28, 6) - .21; P(scrape(YNK - RS), RS, .25); [P(tick(), RS + .18 * k, .25) for k in range(6)]; P(gasp(.35), YNK - .5, .6)
P(twang(), YNK, 1.1); P(whoosh(.5, 300, 3400), YNK - .02, 1.0); P(thump(), YNK + .06, .9); P(pop(), YNK + .85, .5)
sfx += lp(R.standard_normal(N), 260) * .08
music = eq(music, [(0, 0), (3000, 0), (5000, 5), (11000, 6), (24000, 6)]); sfx = eq(sfx, [(0, 0), (3500, 0), (6000, 3), (24000, 3)])
master(ROOT, music, sfx)
