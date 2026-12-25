"""Sound of "He Gift-Wrapped His House": a music-box waltz (F major, 3/4, 168) that grows into a full band when he rips it open, clock ticks and low strings before midnight, the same waltz in minor when the debt arrives. Our own tune, not a carol. Silence on "the dog", "And the debt", "to you"."""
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
assert len(S) == 30, len(S)
F, Fm = ((41, (57, 60, 65)), (41, (57, 60, 65)), (46, (58, 62, 65)), (48, (55, 58, 64)), (41, (57, 60, 65)), (38, (57, 62, 65)), (43, (55, 58, 62)), (48, (55, 60, 64))), ((41, (56, 60, 65)), (41, (56, 60, 65)), (46, (58, 61, 65)), (48, (55, 58, 64)), (41, (56, 60, 65)), (37, (56, 61, 65)), (46, (58, 61, 65)), (48, (55, 60, 64)))
TN = ((0, 72), (1, 77), (2, 81), (3, 79), (4, 77), (5, 72), (6, 74), (7, 82), (8, 81), (9, 79), (12, 72), (13, 77), (14, 84), (15, 82), (16, 81), (17, 77), (18, 79), (19, 82), (20, 74), (21, 76), (22, 79), (23, 72)); TM = tuple((b, {81: 80, 74: 73}.get(m, m)) for b, m in TN); Q = 60 / 168
A2b = T(1, 3) - .02; STOPD = A2b + .85; A3b = T(2, 7) - .04; A4b = T(3, 5) + .02; PLOP = A4b + .36; LAND = T(10) + .62; BONG = T(17) + .42; OPEN = T(27) + .42; SLAM = T(28) + .45
play([(0, A(1) - .05, "bpgjc"), (A(1), A2b, "g"), (A2b, A(2) - .1, "bs"), (A(2), A(3) - .05, "bpl"), (A(3), A4b, "bpkc"), (A(4), A(7) - .05, "bpgjck"), (A(8), A(9) - .05, "bpl"), (A(10), A(11) - .05, "bpsr"), (A(11), A(13) - .05, "g"), (A(14), A(15), "bpk"), (T(15) + .34, A(17) - .05, "bpsjcrdg"), (A(25) - .02, A(27) - .05, "bpsjcrdg"), (A(28), end(28), "bpkl"), (T(29), end(29) - .35, "bpgjc"), (end(29), DUR - .25, "g")], Q, 3, F, TN, 24)
play([(A(13), A(14) - .05, "sv"), (A(18), end(18), "bs"), (A(20), A(22) - .05, "bpl"), (A(22), end(24), "bpscrk"), (OPEN, A(28) - .05, "bsrd")], Q, 3, Fm, TM, 24)
[M(brass(m, 1.0), end(29) + .15, .2) for m in (41, 57, 60, 65)]
# ---- effects
W(.25, 1.0, .6); P(paper_rip(.35), .1, .6); P(paper_rip(.35), .55, .6); P(engine(1.1), 0, .5); P(rattle(1.0), 0, .15); P(thump(), 1.14, 1.0); P(squeak(), 1.35, .6); P(squeak(), 1.75, .6); P(scrape(.5), 1.4, .4); P(gasp(.35), 1.7, .5)
[P(tick(), T(1) + .24 * k, 1.3) for k in range(4)]; P(engine(STOPD - A2b), A2b, 1.2); P(rattle(STOPD - A2b), A2b, .4); P(clank(210), STOPD + .02, 1.3); P(boom(.8), STOPD + .02, .8); P(hiss(.4), STOPD + .25, .5)
P(engine(A(4) - A(2)), A(2), .3); [P(clank(2300), t, .2) for t in np.arange(T(2) + .15, A3b, .5)]; [P(chomp(), A3b + .28 * k, .9) for k in range(4)]
P(ha(A4b - A(3) - .1), A(3), .5); P(clank(1500), A4b - .15, .3); P(whoosh(.4, 1800, 400), A4b + .08, .7); P(thump(), PLOP, 1.2); P(clank(1300), PLOP + .02, .6); P(hiss(.35), PLOP, .4); P(gasp(.4), PLOP + .3, .5)
steps(T(4), T(5), .105, .8); P(whoosh(1.2, 300, 1600), T(4) + .1, .6); P(rumble(1.1), T(4) + .1, .3)
P(squeak(), T(5) + .15, .6); P(whoosh(.2, 900, 3200), T(5) + .3, .7); P(pop(), T(5) + .5, .8); P(paper_rip(.2), T(6) + .02, .8); P(pop(), T(6) + .14, .9); P(ding(), T(6) + .35, .4)
P(paper_rip(.2), T(7) + .05, .7); P(growl(.3), T(7) + .5, .5); P(squeak(), T(7) + .75, .4); P(gasp(.3), T(7) + .6, .5); P(whoosh(1.2, 2200, 300), T(8) + .3, .8); P(paper_rip(.6), T(8) + .4, .7); P(thump(), T(9) - .15, .7)
[(P(tick(), T(9) + .454 * k, 2.2), P(thump(), T(9) + .454 * k, .4)) for k in range(3)]; W(T(10) + .3, .8, .5); P(boom(.8), LAND, .8); P(thump(), LAND, 1.3); P(hiss(.4), LAND, .4); steps(LAND + .4, T(11), .3, .6)
P(squeak(), T(11) + .2, .4); P(squeak(), T(11) + .7, .3); P(glock(88, 1.0), T(11) + .1, .6); P(gasp(.5), T(12) + .15, .5); P(sparkle(), T(12) + .5, .5)
P(wind(T(14) - T(13)), T(13), .15); P(hiss(.25), T(13) + 1.0, .6); P(growl(.4), T(13) + 1.3, .15); [P(chalk(), T(14) + .12 + .085 * k, .6) for k in range(8)]; P(stamp(), T(14) + .84, 1.0); P(ding(), T(14) + .86, .5)
P(squeak(), T(15) + .1, .5); [P(paper_rip(.4), T(15) + .34 + .16 * k, 1.1 - .15 * k) for k in range(4)]; P(ha(.6), T(15) + .5, .4); [P(thump(), t, .8) for t in np.arange(T(16), T(17), .4)]; P(ha(.8), T(16) + .2, .35); P(crowd(.8), T(16) + .1, .15)
P(tick(), T(17) + .1, 2); [P(bell(m, 2.4), BONG + d, g) for m, d, g in ((52, 0, 1.6), (40, 0, 1.0), (52, .95, .8))]; P(boom(1.2), BONG, .6)
P(paper_rip(.5), T(18) + .35, .7); P(gasp(.45), T(18) + 1.0, .8); P(stamp(), T(19) + .2, 1.6); P(bang(), T(19) + .2, .35); P(boing(), T(20) + .05, .6); P(whis(90, .5), T(20) + .15, .15); P(coins(), T(20) + .4, .4); P(pop(), T(21) + .06, .8); P(ding(), T(21) + .1, .6); P(ding(), T(21) + .3, .6)
P(truck(), T(22) + .1, .6); P(engine(T(23) - T(22), 38), T(22), .9); P(rumble(1.6), T(22), .5); steps(T(22), T(23), .16, .8); P(engine(.7, 90), T(23), .7); P(skid(.5), T(23), .5); P(scrape(.4), T(23) + .1, .6)
[P(squeak(), T(24) + .2 + .16 * k, .5) for k in range(3)]; P(pop(), T(24) + .75, 1.0); P(clank(1400), T(24) + .78, .4); P(thump(), T(24) + .95, .6); P(crick(), T(25) + .15, .4)
P(engine(A(27) - A(26)), A(26), .8); P(honk(), T(26) + .75, .5); P(honk(), T(26) + 1.0, .5); P(wind(1.4), A(26), .2); [P(jing(), t, 1.2) for t in np.arange(T(26), T(27), .18)]
P(squeak(), T(27) + .2, .6); P(whoosh(.6, 300, 2400), OPEN - .02, 1.1); [P(paper_rip(.18), OPEN + .07 * k, .7) for k in range(14)]; P(thump(), OPEN + .5, 1.0); P(boom(.8), OPEN + .1, .5); P(stamp(), T(27) + .95, 1.3)
P(thump(), SLAM, 1.6); P(clank(500), SLAM, .4); P(ding(), SLAM + .12, .9); P(gasp(.3), SLAM + .15, .5); P(coins(), SLAM + .5, .5); W(T(29) + .15, .9, .5); P(paper_rip(.4), T(29) + .1, .6); U = T(29, 3) + .3; P(whoosh(.45, 400, 2600), U, .7); P(stamp(), A(29, 7), 1.2); P(ha(.8, 47), end(29) + .2, .4)
for i in (0, 5, 6, 15): sfx[int(A(i) * SR): int(end(i) * SR)] *= .5 # the voice must win here (checked with the recogniser)
sfx += lp(R.standard_normal(N), 260) * .10
music = eq(music, [(0, 0), (3000, 0), (5000, 4), (11000, 5), (24000, 5)]); sfx = eq(sfx, [(0, 0), (3500, 0), (6000, 3), (24000, 3)])
master(ROOT, music, sfx)
