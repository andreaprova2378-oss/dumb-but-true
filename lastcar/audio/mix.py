"""Sound of "The Last Car Wins a Million Dollars": a western stand-off (A minor, 126, twangy guitar, whistle) that turns into a gallop when they all jump into the wrong car. Dead silence on "No engine" and after both gunshots."""
import json, os, sys, numpy as np
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); sys.path.insert(0, os.path.join(ROOT, "..", "paper"))
from sound2 import *
S, c = [], []
for w in json.load(open(os.path.join(ROOT, "voice", "words.json"))):
    c.append(w)
    if w["word"][-1] in ".!?": S.append(c); c = []
assert len(S) == 25, len(S)
at = lambda i, j=0: S[i][j]["start"]; end = lambda i: S[i][-1]["end"]; DUR = S[-1][-1]["end"] + 1.5; N = int(DUR * SR); music, sfx = np.zeros(N), np.zeros(N); P = lambda x, t, g=1.0: place(sfx, x, max(0, t), g); M = lambda x, t, g=1.0: place(music, x, max(0, t), g); A = at
Q = 60 / 126; T0 = A(1) - .05; CH = ((45, 52), (45, 52), (41, 48), (43, 50), (45, 52), (38, 45), (40, 47), (45, 52)); UP = ((57, 60, 64), (57, 60, 64), (57, 60, 65), (55, 59, 62), (57, 60, 64), (57, 62, 65), (56, 59, 64), (57, 60, 64))
TN = ((0, 69), (.5, 72), (1, 76), (3, 74), (3.5, 72), (4, 69), (6, 67), (6.5, 69), (8, 72), (8.5, 74), (9, 77), (11, 76), (11.5, 74), (12, 71), (14, 67), (14.5, 71), (16, 69), (16.5, 72), (17, 76), (18.5, 81), (19, 79), (19.5, 76), (20, 77), (21, 74), (22, 69), (23, 74), (24, 71), (25, 68), (26, 64), (27, 71), (28, 69), (30, 64), (31, 67))
NO = A(17) - .05; RUN = A(19) - .05; WIN = A(20, 7)
# b bass, g twang, w whistle, p piano off beats, k brush, d drums, r brass, s strings, x gallop
L = [(T0, A(2) - .05, "bgk"), (A(2), end(2) - .1, "bs"), (A(3), A(4) - .05, "bgk"), (A(4), A(5) - .1, "bwk"), (A(5), A(8) - .05, "bpk"), (A(8), A(8, 12) - .1, "bpg"), (A(9), A(11) - .05, "bs"), (A(11), A(11, 7) - .1, "bdg"), (A(11, 7), A(12) - .1, "bdrx"), (A(13), A(14) - .08, "bgks"), (A(15), A(16) - .06, "bdrgx"), (A(16), NO - .1, "bdg"), (A(18), RUN - .08, "bw"), (RUN, A(20) - .05, "bdgs"), (A(20), A(21) - .1, "bdrsgx"), (A(21), end(22) - .1, "bpgk")]
on = lambda t, k: any(a <= t < b and k in s for a, b, s in L)
for k in range(int((DUR - T0) / Q) + 1):
    t, bar, bt = T0 + k * Q, k // 4 % 8, k % 4
    if on(t, "b") and bt % 2 == 0: M(string(CH[bar][bt // 2], .6, .6, 1600), t, 1.0)
    if on(t, "p") and bt % 2: [M(piano(m, .28), t, .2) for m in UP[bar]]
    if on(t, "k"): M(brush(), t, .45 if k % 2 else .2); M(brush(), t + Q / 2, .16)
    if on(t, "d"): M(kick(), t, .5) if bt % 2 == 0 else M(snare(), t, .24)
    if on(t, "x"): [M(stamp(), t + Q * u, g) for u, g in ((0, .3), (.5, .18), (.75, .22))]; [M(string(UP[bar][j] + 12, .2, .35, 6000), t + Q * j / 3, .32) for j in range(3)]
    if on(t, "s") and bt == 0: M(strn([m + 12 for m in UP[bar]], 4 * Q + .1), t, .4)
for rep in range(5):
    for b, m in TN:
        t = T0 + (rep * 32 + b) * Q
        if on(t, "g"): M(string(m - 12, .6, .35, 6500), t, .8)
        if on(t, "w"): M(whis(m, .5), t, .3)
        if on(t, "r"): M(brass(m - 12, .28), t, .32)
M(snare_roll(.6), A(15) - .62, .35); M(snare_roll(.5), A(11, 7) - .5, .3)
[M(brass(m, 1.0), WIN, .3) for m in (45, 57, 61, 64, 69, 73)]; [M(brass(m, .8), end(2) - .35, .25) for m in (40, 41, 46)]
# ---- effects
def eng(d, f0=55, f1=None, g=1.0): n = int(d * SR); t = tt(n); f = np.linspace(f0, f1 or f0, n) * (1 + .02 * np.sin(2 * np.pi * 7 * t)); ph = np.cumsum(f) / SR; return lp((ph % 1 > .6) * 1.0 - .4 + .5 * np.sin(4 * np.pi * ph) + .3 * R.standard_normal(n), 900) * env(n, .04, .12) * g
def shot(): x = np.zeros(int(1.4 * SR)); place(x, bang(), 0, 1.3); place(x, bang(), .23, .28); place(x, bang(), .47, .10); return x
def putt(d): x = np.zeros(int(d * SR) + SR); [place(x, thump(), k * .13, .5) for k in range(int(d / .13))]; return x
def clack(): n = int(.09 * SR); return bp(R.standard_normal(n), 900, 3800) * env(n, .001, .08)
W = lambda t, g=.5: P(whoosh(.3, 400, 2400), t - .18, g)
P(shot(), 0, 1.2); P(eng(1.0, 48), 0, .45); P(eng(A(1) - 1.0, 44), 1.0, .22); P(wind(1.4), .8, .4); [P(crick(), .95 + .4 * k, .3) for k in range(2)]
P(whoosh(.8, 300, 2800), A(1) + .45, .8); PZ = A(1, 7) - .06; P(ding(), PZ + .05, .7); P(crowd(1.3), PZ, .4); P(sparkle(), PZ + .25, .6); P(coins(), A(1, 11), .5)
P(ding(), A(2) + .5, .5); [P(tick(), A(2) + .3 * k, .6) for k in range(int((A(2, 10) - A(2)) / .3))]; SH = A(2, 10) + .28; P(buzz(), A(2, 10), .5); P(eng(end(2) - SH, 95), SH, .5); [P(paper_rip(.16), SH + .13 * k, .6) for k in range(int((end(2) - SH) / .13))]
W(A(3)); OFF = A(3, 6) - .05; P(eng(OFF - A(3), 46), A(3), .5); P(eng(.6, 46, 14), OFF, .55); P(tick(), OFF, .9)
P(ding(), A(4), .5); P(crick(), A(4) + .4, .3); P(chalk(), A(4, 5), .4); P(flap(), A(4, 6), .8); P(hiss(.9), A(4, 8), .5); P(chomp(), A(4, 8) + .35, .5)
W(A(5)); [P(tick(), A(5) + .16 * k, .5) for k in range(6)]; P(putt(A(7) - A(6) - .1), A(6), .7); [P(squeak(), A(6) + .5 + .7 * k, .22) for k in range(3)]; P(honk(300, .22), A(6) + .1, .4)
P(crowd(end(7) - A(7) + .5), A(7), 1.0); P(gag_snd(), A(7) + .3, .3)
[P(pop(), A(8) + .55 * k, .6) for k in range(5)]; ST = A(8, 11) - .05; P(whoosh(.3, 300, 1500), ST - .1, .4); P(crick(), ST + .2, .35); P(thump(), ST + .9, 1.6); P(stamp(), ST + .92, .8)
P(wind(1.6), A(9), .4); P(ding(), A(9), .6); P(ding(), A(10), .8); [P(tick(), A(10) + .25 * k, .7) for k in range(6)]
P(squeak(), A(11) + .1, .3); P(boing(), A(11, 3), .7); P(whoosh(.8, 500, 2000), A(11, 3), .5); P(stamp(), A(11, 7), 1.1); GO = A(11, 9) - .06; P(eng(.5, 50, 130), GO, 1.0); P(skid(.9), GO + .25, .9); P(eng(1.1, 90, 190), GO + .5, .9)
P(gasp(.5), A(12) + .1, .6); P(murmur(1.0, .5), A(12) + .5, .6); P(eng(A(14) - A(13), 120, 165), A(13) - .05, .28); P(wind(A(14) - A(13)), A(13), .4)
PK = A(14, 4) - .05; P(crick(), A(14) + .15, .35); P(ding(), PK, 1.0); P(gasp(.5), PK + .1, .9)
[P(step(), A(15) + .16 * k, .7) for k in range(6)]; P(whoosh(.5, 400, 2200), A(15) + .1, .7); J = A(15, 7); P(stamp(), J - .15, 1.0); P(eng(1.0, 50, 120), J - .1, .9); P(skid(.7), J + .1, .6); P(eng(A(16) - J - .8, 110, 190), J + .8, .75); P(rattle(.6), A(15, 10), .5); P(honk(420, .25), A(15, 12), .4); P(crowd(1.0), A(15, 12), .4)
P(stamp(), A(16) + .42, 1.0); P(squeak(), A(16) + .45, .4); C = A(16) + .95; [P(clack(), C + .22 * k, 1.3) for k in range(max(1, int((NO - C) / .22)))]
P(squeak(), NO, .5); P(boing(), NO + .15, .8); P(sparkle(), NO + .3, .35)
P(skid(.4), A(18), .4); P(crowd(1.4), A(18), .9); P(ding(), A(18, 4) + .4, .8)
[P(step(), RUN + .21 * k, .9) for k in range(int((A(20) - RUN) / .21))]; P(gasp(.3), A(19, 4), .5); P(scrape(.8), A(19, 4) + .2, .5)
[P(tick(), A(20) + .33 * k, 1.1) for k in range(int((WIN - A(20)) / .33))]; [P(scrape(.35), A(20) + .5 * k, .6) for k in range(int((WIN - A(20)) / .5))]; P(rumble(1.2), WIN - 1.2, .4); P(ding(), WIN, 1.0); P(crowd(2.0), WIN, 1.2); P(sparkle(), WIN + .3, .8); P(coins(), WIN + .5, .5)
W(A(21)); [P(chalk(), A(21) + .5 + .28 * k, .5) for k in range(5)]; P(ding(), A(22, 2), .5)
P(shot(), A(23) - .06, 1.1); P(eng(.9, 48), A(23), .4); P(wind(1.8), A(24) - .2, .5); [P(crick(), A(24) + .1 + .45 * k, .35) for k in range(4)]
sfx += lp(R.standard_normal(N), 260) * .10
music = eq(music, [(0, 0), (3000, 0), (5000, 5), (11000, 6), (24000, 6)]); sfx = eq(sfx, [(0, 0), (3500, 0), (6000, 3), (24000, 3)])
master(ROOT, music, sfx)
