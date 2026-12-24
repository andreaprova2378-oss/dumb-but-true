"""Sound of "Forty Cops Dug Up His Farm": a sly farm tune (G major, 116: banjo rolls, walking bass, clarinet), a prison version on low clarinet, a full band for the barn and the pool. Dead silence on "It's under the scarecrow"; bass alone for the night dig; the tune comes back with the lemonade."""
import json, os, sys, numpy as np
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); sys.path.insert(0, os.path.join(ROOT, "..", "paper"))
from sound2 import *
S, c = [], []
for w in json.load(open(os.path.join(ROOT, "voice", "words.json"))):
    c.append(w)
    if w["word"][-1] in ".!?": S.append(c); c = []
assert len(S) == 29, len(S)
A = lambda i, j=0: S[i][j]["start"]; end = lambda i: S[i][-1]["end"]; DUR = S[-1][-1]["end"] + 1.5; N = int(DUR * SR); music, sfx = np.zeros(N), np.zeros(N); P = lambda x, t, g=1.0: place(sfx, x, max(0, t), g); M = lambda x, t, g=1.0: place(music, x, max(0, t), g)
Q = 60 / 116; CH = ((43, 50), (43, 50), (48, 43), (43, 50), (40, 47), (45, 52), (38, 45), (43, 38)); UP = ((55, 59, 62), (55, 59, 62), (55, 60, 64), (55, 59, 62), (55, 59, 64), (57, 61, 64), (54, 57, 62), (55, 59, 62))
TN = ((0, 67), (.75, 71), (1, 74), (2, 76), (2.5, 74), (3, 71), (4, 69), (4.75, 71), (5, 67), (7, 62), (8, 64), (8.75, 67), (9, 72), (10, 76), (10.5, 72), (11, 67), (12, 71), (13, 74), (13.5, 71), (14, 67), (16, 76), (16.75, 74), (17, 71), (18, 67), (19, 64), (20, 69), (20.75, 73), (21, 76), (22, 79), (22.5, 76), (23, 73), (24, 74), (24.5, 72), (25, 69), (26, 66), (26.5, 69), (27, 72), (28, 71), (29, 69), (30, 67))
# b bass, j banjo roll, c clarinet tune, l low clarinet tune, k brush, d drums, r brass off beats, s strings
L = [(0, A(1) - .05, "bjkc"), (A(1), end(1) - .1, "bs"), (A(2), end(3), "blk"), (A(4), A(5) - .1, "bjk"), (A(5), A(6) - .05, "blk"), (A(6), A(7) - .05, "bjkc"), (A(7), end(7), "bs"), (A(8), A(9) - .05, "bjdr"), (A(9), end(9), "b"), (A(10), A(11) - .05, "bjkc"), (A(11), A(13) - .05, "blk"), (A(13, 3), A(14) - .05, "bjsc"), (A(14), A(15) - .05, "bl"), (A(15), A(16) - .05, "bjdrc"), (A(16), A(17) - .05, "blk"), (A(17), A(18) - .05, "bjkc"), (A(18), A(19) - .05, "bs"), (A(19), A(22) - .05, "bjdrc"), (A(22), end(22), "bs"), (A(23), A(24) - .1, "bdrj"), (A(24), end(24), "bl"), (A(26), end(26) - .1, "bjkc"), (A(27), end(27), "b"), (A(28) - .05, DUR - .3, "bjkc")]
on = lambda t, k: any(a <= t < b and k in s for a, b, s in L)
for k in range(int(DUR / Q) + 1):
    t, bar, bt = k * Q, k // 4 % 8, k % 4
    if on(t, "b") and bt % 2 == 0: M(string(CH[bar][bt // 2], .6, .6, 1500), t, 1.0)
    if on(t, "j"): [M(string((UP[bar][n] if n < 3 else 67) + 12, .28, .3, 8000), t + Q * u, g) for n, u, g in ((0, 0, .42), (2, .25, .28), (1, .5, .34), (3, .75, .26))]
    if on(t, "r") and bt % 2: [M(brass(m, .16), t, .16) for m in UP[bar]]
    if on(t, "k"): M(brush(), t, .42 if k % 2 else .2); M(brush(), t + Q / 2, .15)
    if on(t, "d"): M(kick(), t, .5) if bt % 2 == 0 else M(snare(), t, .22)
    if on(t, "s") and bt == 0: M(strn([m + 12 for m in UP[bar]], 4 * Q + .1), t, .35)
for rep in range(5):
    for b, m in TN:
        t = (rep * 32 + b) * Q
        if on(t, "c"): M(clar(m, .3), t, .5)
        if on(t, "l"): M(clar(m - 12, .34), t, .55)
[M(brass(m, .9), A(28, 5) + .1, .2) for m in (43, 55, 59, 62, 67)]
# ---- effects
def dig(): x = np.zeros(int(.5 * SR)); place(x, scrape(.16), 0, .7); place(x, thump(), .17, .5); return x
def paper(): return paper_rip(.16)
def clank(f=900): n = int(.5 * SR); t = tt(n); return sum(np.sin(2 * np.pi * f * k * t) / k for k in (1, 2.76, 5.4)) * np.exp(-t * 11) * .5 + thump()[:n] * .4 if len(thump()) >= n else sum(np.sin(2 * np.pi * f * k * t) / k for k in (1, 2.76, 5.4)) * np.exp(-t * 11) * .5
def ha(d): x = np.zeros(int(d * SR) + SR); [place(x, bp(osc(50 + (k % 3), .11, [(q, 1 / q) for q in range(1, 9)]), 400, 2400), k * .17, .8) for k in range(int(d / .17))]; return x
W = lambda t, g=.45: P(whoosh(.3, 400, 2400), t - .16, g)
digs = lambda a, b, g=.4, s=.21: [P(dig(), t, g * (.7 + .3 * (k % 3 == 0))) for k, t in enumerate(np.arange(a, b, s))]
digs(0, A(0, 3), .55); W(A(0, 3), .7); digs(A(0, 3), A(0, 8), .5, .13); digs(A(0, 8), A(1), .16, .3); P(glock(91), A(0, 8) + .1, .3); P(chomp(), A(0, 8) + .4, .35)
digs(A(1), A(1, 4), .5, .28); P(squeak(), A(1, 4) + .1, .3); P(clank(1700), A(1, 9), .55); P(tick(), A(1, 9) + .05, 1.0); P(gasp(.4), A(1, 9) + .15, .4)
P(wail(A(3) - A(2) - .1), A(2), .22); [P(ding(), A(2) + .16 * k, .28) for k in range(6)]; [P(step(), A(2) + .22 * k, .8) for k in range(int((A(3) - A(2)) / .22))]
P(clank(320), A(3) + .12, .9); P(boom(.7), A(3) + .12, .45); P(whoosh(.5, 500, 2500), A(4) - .05, .5); P(clank(620), A(4) + .28, .9); P(boing(), A(4) + .36, .3)
[P(chalk(), A(5) + .13 * k, .4) for k in range(int((A(6) - A(5)) / .13) - 1)]
P(paper(), A(6) + .1, .4); TH = A(6) + 1.95; P(whoosh(.6, 400, 2600), TH - .05, .7); P(clank(760), TH + .72, .8); P(crowd(.5), TH + .1, .12)
P(paper(), A(7) + .05, .5); P(pop(), A(7) + .6, .5); P(buzz(), A(7) + 1.2, .3)
digs(A(8), A(9), .3, .24); P(wind(A(9) - A(8)), A(8), .2); P(gag_snd(), A(9) + .1, .3); P(pop(), A(10), .8); P(hiss(.4), A(10), .3); P(sparkle(), A(10) + .15, .4)
P(paper(), A(11) + .7, .4); DT = A(13) - .62; P(paper(), DT - .08, .7); P(whoosh(.6, 700, 3600), DT, .6)
HIT = A(13) + .30; P(whoosh(.45, 150, 900), A(13) - .1, 1.0); P(boom(1.2), HIT, 1.2); P(crash(1.6), HIT, .5); [P(clack, HIT + .08 + .07 * k, .8 - .07 * k) for k, clack in enumerate([stamp() for _ in range(9)])]
P(sparkle(), A(13, 3) + .35, .5); P(gull(), A(13, 3) + .2, .2)
P(splash(), A(14) + .06, .6); P(bubbles(1.0), A(14) + .3, .5); P(gag_snd(.25), A(14) + .7, .25)
P(whoosh(.8, 500, 2200), A(15) + .1, .5); P(boing(), A(15), .5); P(splash(), A(15) + .92, 1.2); P(crowd(.6), A(15) + 1.1, .2)
[P(chalk(), A(16) + .09 + .3 * k, .6) or P(ding(), A(16) + .12 + .3 * k, .4) for k in range(3)]
P(stamp(), A(17) + .16, .7); W(A(17), .4); [P(pop(), A(17, 5) + u + .1, .5) for u in (0, .12, .26, .4)]; [P(squeak(), A(17, 5) + .5 + .12 * k, .2) for k in range(3)]
P(crick(), A(18) + .1, .3); P(ding(), A(18) + 1.34, .7); [W(A(i), .7) for i in (19, 20, 21)]; [P(ding(), A(i) + .05, .45) for i in (19, 20, 21)]; P(bubbles(.6), A(21), .3)
P(growl(.7), A(22) + .45, .5); P(hiss(.9), A(22) + .84, .8)
SN = A(23, 5) - .02; P(murmur(1.0, .3), A(23), .6); P(bang(), SN, .45); P(stamp(), SN, 1.0); P(crowd(1.0), SN + .15, .8)
P(rattle(.35), A(24) + .35, .3); P(paper_rip(.3), A(24) + .69, .9); P(whoosh(.25, 600, 2600), A(24) + .72, .3); JP = A(25) - .08; P(gasp(.4), JP - .1, .7); [P(paper(), JP + .06 * k, .35) for k in range(6)]
P(crick(), A(25, 3) + .1, .3)
P(ha(end(26) - A(26, 5)), A(26, 5) - .05, .28); P(squeak(), A(26, 5) + .1, .4); LN = A(26, 9) - .06; [(P(squeak(), LN + d, .45), P(paper(), LN + d + .05, .6), P(thump(), LN + d, .6)) for d in (.12, .45, .78)]; P(gasp(.35), LN + .5, .5)
NB = A(27, 5) - .06; digs(A(27), NB, .75, .42); [P(crick(), A(27) + .3 + .7 * k, .22) for k in range(3)]; P(clank(420), NB + .15, 1.0); P(whoosh(.4, 300, 1800), NB + .43, .5); P(coins(), NB + .58, .8); P(sparkle(), NB + .68, .6)
P(scrape(.4), A(28) + .05, .5); [P(step(), A(28) + .2 * k, .8) for k in range(4)]; P(clank(2100), A(28) + 1.09, .45); P(glock(96), A(28) + 1.09, .5); P(gull(), A(28) + .3, .1)
sfx += lp(R.standard_normal(N), 260) * .10
music = eq(music, [(0, 0), (3000, 0), (5000, 5), (11000, 6), (24000, 6)]); sfx = eq(sfx, [(0, 0), (3500, 0), (6000, 3), (24000, 3)])
master(ROOT, music, sfx)
