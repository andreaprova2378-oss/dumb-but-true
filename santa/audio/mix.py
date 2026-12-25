"""Sound of "The Real Santa": a sneaky heist tune with sleigh bells (D minor, 126: pizzicato, clarinet), full band when the sleigh flies, vibraphone on the beach. Our own tune, not a carol. Silence on "smile", "nose", "beach"."""
import json, os, sys, numpy as np
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); sys.path.insert(0, os.path.join(ROOT, "..", "paper"))
from sound2 import *
S, c = [], []
for w in json.load(open(os.path.join(ROOT, "voice", "words.json"))):
    c.append(w)
    if w["word"][-1] in ".!?": S.append(c); c = []
A = lambda i, j=0: S[i][j]["start"]; T = lambda i, j=0: A(i, j) - .06; end = lambda i: S[i][-1]["end"]; DUR = S[-1][-1]["end"] + 1.6; N = int(DUR * SR); music, sfx = np.zeros(N), np.zeros(N); P = lambda x, t, g=1.0: place(sfx, x, max(0, t), g); M = lambda x, t, g=1.0: place(music, x, max(0, t), g)
def jing(): n = int(.10 * SR); t = tt(n); return sum(np.sin(2 * np.pi * f * t) for f in (5200, 6900, 8300)) * np.exp(-t * 42) * .12
def clank(f=900): n = int(.5 * SR); t = tt(n); return sum(np.sin(2 * np.pi * f * k * t) / k for k in (1, 2.76, 5.4)) * np.exp(-t * 11) * .5
def ha(d, m=50): x = np.zeros(int(d * SR) + SR); [place(x, bp(osc(m + (k % 3), .11, [(q, 1 / q) for q in range(1, 9)]), 400, 2400), k * .17, .8) for k in range(int(d / .17))]; return x
def bell(m, d=2.0): n = int(d * SR); t = tt(n); f = m2f(m); return sum(g * np.sin(2 * np.pi * f * k * t) * np.exp(-t * q) for k, g, q in ((.5, .6, 1.2), (1, 1, 1.6), (1.2, .5, 2.2), (1.5, .4, 2.8), (2, .6, 3), (2.7, .3, 4.5), (4.1, .15, 7))) * env(n, .003, .3) * .4
def engine(d, f=46): n = int(d * SR); t = tt(n); return lp(sum(np.sign(np.sin(2 * np.pi * f * k * t)) / k for k in (1, 1.5, 2)) * (.7 + .3 * np.sin(2 * np.pi * 11 * t)) + R.standard_normal(n) * .5, 420) * env(n, .08, .15) * .6
W = lambda t, g=.45, d=.3: P(whoosh(d, 400, 2400), t - .16, g)
steps = lambda a, b, dt=.22, g=.7: [P(step(), t, g) for t in np.arange(a, b, dt)]
hoofs = lambda a, b, dt=.115, g=.35: [(P(tick(), t, g), P(jing(), t, g * 1.6)) for t in np.arange(a, b, dt)]
def play(L, Q, BPB, CH, TN, LEN, up=0):
    """L = (from, to, letters): b bass, p pizz, c clarinet, g glock, v vibes, s strings, j sleigh bells, r brass, d drums, k brush, l low clarinet"""
    on = lambda t, k: any(a <= t < b and k in s for a, b, s in L)
    for k in range(int(DUR / Q) + 1):
        t, (lo, tri), bt = k * Q, CH[k // BPB % len(CH)], k % BPB
        if on(t, "b") and bt in (0, 2 if BPB == 4 else 0): M(string(lo + (0 if bt == 0 else 7), .6, .6, 1500), t, 1.0)
        if on(t, "p") and bt % 2 == 1 or on(t, "p") and BPB == 3 and bt: [M(pizz(m + up, .25), t, .42) for m in tri]
        if on(t, "s") and bt == 0: M(strn([m + 12 + up for m in tri], BPB * Q + .1), t, .42)
        if on(t, "r") and (bt % 2 if BPB == 4 else bt): [M(brass(m + up, .16), t, .16) for m in tri]
        if on(t, "j"): M(jing(), t, 1.3 if bt == 0 else .7); M(jing(), t + Q / 2, .5)
        if on(t, "k"): M(brush(), t, .4 if bt else .2)
        if on(t, "d"): M(kick(), t, .5) if bt == 0 else M(snare(), t, .2)
    for rep in range(int(DUR / Q / LEN) + 1):
        for i, (b, m) in enumerate(TN):
            t = (rep * LEN + b) * Q; d = ((TN[i + 1][0] if i + 1 < len(TN) else LEN) - b) * Q
            if on(t, "c"): M(clar(m + up, min(.6, d * .85)), t, .5)
            if on(t, "l"): M(clar(m - 12 + up, min(.6, d * .85)), t, .55)
            if on(t, "g"): M(glock(m + 12 + up, .7), t, .32)
            if on(t, "v"): M(vibe(m + up), t, .55)
assert len(S) == 29, len(S)
CH = ((38, (57, 62, 65)), (38, (57, 62, 65)), (43, (58, 62, 67)), (45, (57, 61, 64)), (38, (57, 62, 65)), (46, (58, 62, 65)), (43, (55, 58, 64)), (45, (57, 61, 67)))
TN = ((0, 74), (.5, 73), (1, 74), (2, 69), (3, 65), (3.5, 67), (4, 69), (6, 62), (7, 65), (8, 67), (8.5, 70), (9, 74), (10, 72), (10.5, 70), (11, 67), (12, 69), (13, 73), (14, 76), (15, 73), (16, 77), (16.5, 76), (17, 74), (18, 69), (19, 74), (20, 70), (20.5, 74), (21, 77), (22, 74), (23, 70), (24, 67), (25, 70), (25.5, 72), (26, 73), (27, 70), (28, 69), (28.5, 73), (29, 76), (30, 81), (31, 73))
HOOK2 = 1.45; LAND = T(4) + .42; JUMP = T(5) + .55; DROP = T(5) + 1.05; HANG = T(6) + 1.0; YANK = T(11) + .55; GRIN = T(12) + .42; CRK = T(13, 4) + .26; BITE = T(17) + .36; FALL = T(21) + .62; ROLL = T(22) + .72; SNAP = T(25) + .40; OUT = T(28, 2) + .30
L = [(0, A(1) - .05, "bpgj"), (A(1), A(2) - .1, "bk"), (A(2), A(3) - .05, "bpl"), (A(3), end(3), "bpcg"), (A(5), A(6) - .05, "bpkc"), (A(6), HANG, "bpl"), (A(7), end(7), "bpcg"), (A(8), A(9), "bsjg"), (A(9), A(10) - .05, "bl"), (A(10), A(11) - .05, "bpsjcr"), (A(11), GRIN - .1, "bpk"), (T(13), CRK, "bpsjcrd"), (CRK + .5, A(14) - .05, "bpsjcrd"), (A(14), A(16) - .05, "bpjkc"), (A(16), BITE - .05, "bpl"), (A(18), A(20) - .08, "bpsjcrdg"), (A(20), A(22), "sv"), (A(22), end(22), "bpk"), (A(23), A(24) - .05, "b"), (A(24) + .05, A(26) - .05, "bvk"), (A(26), end(26), "bl"), (A(27), end(27) - .1, "bpsjcg"), (T(28), DUR - .3, "bpjcg")]
play(L, 60 / 126, 4, CH, TN, 32)
[M(brass(m, 1.1), DUR - .75, .2) for m in (38, 57, 62, 65)]; M(glock(86, 1.0), DUR - .7, .5)
# ---- effects
steps(.05, HOOK2, .24, .9); [P(squeak(), t, .2) for t in (.3, .8)]; P(scrape(.3), .5, .4); P(gasp(.4), HOOK2 + .22, .6); P(squeak(), HOOK2 + .25, .4)
P(thump(), T(1) + .05, .8); [P(scrape(.14), T(1) + .1 + .18 * k, .5) for k in range(4)]; P(pop(), T(1) + .35, .6); P(gag_snd(.3), T(1) + .4, .3); steps(T(1, 5), T(2), .15, .9); P(rattle(T(2) - T(1, 5)), T(1, 5), .25)
steps(T(2), T(2) + .95, .3, .5); P(gasp(.35), T(2) + .75, .5); P(ding(), T(2) + 1.0, .25); P(murmur(.5, .3), T(3) + .1, .4); P(ha(.5, 53), T(3) + .15, .25); P(squeak(), T(3) + .4, .4)
P(whoosh(.45, 1800, 300), T(4), .8); P(thump(), LAND, 1.4); P(boom(.8), LAND, .6); P(hiss(.7), LAND + .05, .4); steps(LAND + .5, T(5), .2, .8)
steps(T(5), JUMP, .11, .9); W(JUMP, .8, .4); P(rattle(.4), JUMP + .35, .6); P(whoosh(.2, 1500, 400), DROP - .1, .6); P(thump(), DROP + .1, 1.0); [P(glock(m, .5), DROP + .12 + .06 * k, .3) for k, m in enumerate((88, 93, 91, 96))]
steps(T(6), T(6) + .5, .2, .7); P(squeak(), HANG, .5); P(ding(), HANG + .02, .8); P(gag_snd(.25), HANG + .35, .3); steps(T(7), T(7) + .85, .2, .9); P(squeak(), T(7) + .9, .4); P(ha(.4, 45), T(7) + .95, .3)
P(wind(A(11) - A(8)), A(8), .16); P(pop(), T(8) + .14, .6); P(gasp(.4), T(8) + .5, .5); P(sparkle(), T(8, 3) + .1, .8); P(crick(), T(9) + .5, .2); [P(jing(), T(9) + .45 + .08 * k, 1.6) for k in range(3)]
W(T(10) + .5, .8, .5); P(thump(), T(10) + .88, .7); P(boing(), T(10) + .9, .4); P(ha(.9), T(10) + 1.2, .3)
P(string(45, .5, .5, 4000), YANK, 1.0); P(whoosh(.15, 800, 3000), YANK - .05, .7); [P(jing(), YANK + .07 * k, 2) for k in range(5)]; P(ding(), GRIN + .08, .9); P(sparkle(), GRIN + .1, .5); P(growl(.4), GRIN + .5, .3)
hoofs(T(13), T(14)); P(whoosh(.9, 250, 2600), T(13) + .15, 1.0); P(stamp(), CRK, 1.2); P(bang(), CRK, .3); P(gasp(.3), CRK + .1, .6); P(wind(T(14) - CRK), CRK, .5); [P(jing(), t, 1.2) for t in np.arange(CRK + .5, T(14), .16)]
W(T(14) + .2, 1.0, .6); P(whis(86, .5), T(14) + .3, .2); P(chomp(), T(15) + .02, 1.3); P(boing(), T(15) + .1, .5); hoofs(T(15), T(16), .12, .25)
P(pop(), T(16) + .12, .7); P(crick(), T(16) + .7, .2); [P(jing(), T(16) + .55 + .1 * k, 1.4) for k in range(4)]; P(chomp(), BITE, 1.6); P(stamp(), BITE, .7); P(gag_snd(.3), BITE + .2, .4)
hoofs(T(18), T(19)); [(W(T(18) + .12 * k + .1, .4, .2), P(pop(), T(18) + .12 * k + .05, .4)) for k in range(7)]
C = (A(20) - A(19)) / 3; [(P(thump(), T(19) + C * k, 1.0), P(pop(), T(19) + C * k + .04, .7), P(squeak(), T(19) + C * k + .25, .4), P(gag_snd(.2), T(19) + C * k + .3, .25)) for k in range(3)]
W(T(20) + .2, .7, .4); P(thump(), T(20) + .44, 1.1); P(hiss(.5), T(20) + .45, .3); [P(rattle(.12), T(21) + .15 * k, .4) for k in range(4)]; P(thump(), FALL + .2, 1.0); P(paper_rip(.2), T(22) + .3, .4); P(whoosh(.5, 500, 2000), ROLL, .5); [P(tick(), ROLL + .05 * k, .7) for k in range(18)]; P(buzz(), ROLL + 1.0, .25)
P(sea(A(26) - A(23), .1), A(23), .5); P(gull(), A(23) + .4, .3); P(gull(), A(24) + .3, .2); P(ding(), T(24) + .35, .4); P(bubbles(.4), T(24) + .4, .4); P(squeak(), T(25) + .2, .4); P(stamp(), SNAP, 1.1); P(boing(), SNAP, .5); P(ha(.7, 45), SNAP + .25, .3)
P(paper_rip(.35), T(26) + .6, .9); hoofs(T(27), T(27, 5)); P(wind(1.6), T(27), .3); P(glock(98), T(27, 5) + .35, .5); P(gasp(.3), T(27, 5) + .3, .4); P(ha(.5, 53), T(27, 5) + 1.0, .3)
W(T(28) + .15, .8, .4); P(whoosh(.35, 1800, 300), T(28) + .55, .8); P(thump(), OUT, 1.1); P(gasp(.4), OUT + .1, .5); steps(OUT, DUR - .2, .24, .9)
for i in (3, 6, 9, 16, 19): sfx[int(A(i) * SR): int(end(i) * SR)] *= .5 # the voice must win here (checked with the recogniser)
sfx += lp(R.standard_normal(N), 260) * .10
music = eq(music, [(0, 0), (3000, 0), (5000, 4), (11000, 5), (24000, 5)]); sfx = eq(sfx, [(0, 0), (3500, 0), (6000, 3), (24000, 3)])
master(ROOT, music, sfx)
