"""Sound of `midnight`: a nervous clock in D minor (ticks, pizzicato, celesta) that stops every time midnight does not come; at the bong, Auld Lang Syne (traditional, 1788) played by our small town band."""
import os, sys, numpy as np
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); sys.path.insert(0, os.path.join(ROOT, "..", "paper"))
from sound3 import *
F = Mix(ROOT, 1658, 38); A, P, M, W = F.A, F.P, F.M, F.W; DUR = F.DUR
CH = ((38, (62, 65, 69)), (38, (62, 65, 69)), (43, (62, 67, 70)), (45, (61, 64, 67)), (38, (62, 65, 69)), (46, (62, 65, 70)), (45, (61, 64, 69)), (38, (62, 65, 69)))
TN = ((0, 74, 1), (1, 77, 1), (2, 81, 2), (4, 80, 1), (5, 81, 1), (6, 77, 2), (8, 74, 1), (9, 77, 1), (10, 81, 2), (12, 86, 2), (14, 81, 2), (16, 82, 1), (17, 81, 1), (18, 79, 2), (20, 82, 2), (22, 79, 2), (24, 81, 1), (25, 79, 1), (26, 76, 2), (28, 73, 4), (32, 74, 1), (33, 77, 1), (34, 81, 2), (36, 80, 1), (37, 81, 1), (38, 84, 2), (40, 82, 2), (42, 77, 2), (44, 74, 2), (46, 77, 2), (48, 76, 1), (49, 77, 1), (50, 79, 2), (52, 81, 2), (54, 73, 2), (56, 74, 4), (60, 69, 2))
E = .162
beat = [("t", lambda b, e: [(tick(), 1.3 if e % 4 == 0 else .7)] if e % 2 == 0 else []), ("b", lambda b, e: [(pizz(CH[b][0] + (0 if e == 0 else 7), .4), 1.0)] if e in (0, 4) else []), ("c", lambda b, e: [(pizz(m, .2), .30) for m in CH[b][1]] if e in (2, 6) else []), ("k", lambda b, e: [(kick(), .5)] if e in (0, 4) else [(brush(), .4)] if e in (2, 6) else [])]
tune = {"z": lambda m, d: (pizz(m, .3), .55), "g": lambda m, d: (glock(m, .5), .26), "r": lambda m, d: (clar(m - 12, d), .34), "s": lambda m, d: (strn((m - 12, m), d), .20)}
F.band([(0, A(2) - .05, "tbzg"), (A(2), A(5) - .05, "tbcr"), (A(5), A(7) - .05, "bcgz"), (A(7), A(9) - .05, "tbs"), (A(9), A(10) - .05, "tbckz"), (A(18), A(20) - .02, "t"), (A(21), A(23) - .06, "tbckzs"), (A(24), A(26) - .05, "bckzgr"), (A(26), A(28) - .02, "tbs"), (A(29), A(30), "t"), (A(32), A(34) - .05, "tbcg"), (A(34), A(35) - .12, "bckz")], E, beat, tune, TN)
# three two one, and nothing
for i, m in ((10, 62), (11, 65), (12, 69)): M(brass(m, .28), A(i) + .06, .5); M(kick(), A(i) + .06, .9); P(ya(.35, 200, 170), A(i) + .05, .35)
P(crick(), A(13) + .5, .5); P(crick(), A(14) + .35, .5); P(ya(.3, 200, 210), A(13) + .05, .3); P(murmur(1.4, .5), A(13) + .2, .25); P(creak(.4, 150), A(14) + .1, .6); P(tick(), A(14) + .75, 1.4)
# bottle, the last note that never ends, crickets on the lovers
P(squeak(), A(15) + .15, .5); P(creak(.35, 260), A(15) + .5, .4); M(brass(46, F.end(17) - A(16) + .05), A(16) + .05, .55); M(brass(58, 1.5), A(16) + .05, .22); M(snare_roll(1.3), A(16) + .1, .16); P(gasp(.4), A(17) + 1.0, .3)
# watch, runs up, right, left
P(clank(1900), A(18) + .3, .5); [P(tick(), t, 1.6) for t in np.arange(A(18) + .2, A(19), .25)]; P(boing(), A(19) + .35, .35); P(brass(50, .35), A(20) + .05, .5); P(brass(49, .5), A(20) + .32, .5)
[P(boot(), t, .75) for t in np.arange(A(21), A(21, 6), .105)]; [M(pizz(50 + k, .15), A(21) + k * .08, .6) for k in range(20)]; W(A(21, 6), .5); P(creak(.8, 120), A(21, 7), .9); P(ya(.4, 180, 230), A(21, 7) + .1, .35); P(creak(.8, 220), A(22) + .1, .9); P(ya(.4, 230, 180), A(22) + .15, .35)
def toot(d): return sum(reed(m, d) for m in (65, 69, 72, 74)) * .5 + bp(R.standard_normal(int(d * SR)), 900, 5000) * env(int(d * SR), .03, .2) * .12
def chuff(d, dt=.13):
    x = np.zeros(int(d * SR)); [place(x, bp(R.standard_normal(int(.10 * SR)), 180, 2200) * env(int(.10 * SR), .004, .07), t, .9) for t in np.arange(0, d - .12, dt)]; return x
P(toot(.75), A(23, 1) + .02, .5); P(chuff(A(26) - A(24) + .3), A(24), .6); P(engine(A(26) - A(24), 55, 60), A(24), .4); P(toot(.35), A(24) + .05, .6); P(toot(.45), A(24) + .45, .55); P(crash(.8), A(24) + .1, .3); P(gasp(.5), A(24) + .2, .5); P(cheer(.8, 6), A(25) + .2, .25); P(hiss(.7), A(26) - .1, .3)
W(A(26) + .15, .8, .6, 300, 1800); P(coins(), A(26) + .1, .7); P(whis(74, 1.4) * np.linspace(.2, 1, int(1.4 * SR)), A(26, 3), .25); TC = A(28) + .16
P(coins(), TC, 1.0); P(thump(), TC, .8); W(TC + .2, .6, .4, 1600, 300); P(thump(), TC + .44, 1.3); P(step(), TC + .44, .8); P(coins(), TC + .47, .5)
# nothing moves; then he looks down
P(tick(), A(29) + .5, 1.6); P(tick(), A(29) + 1.0, 1.6); n = int(1.35 * SR); t = tt(n); P(lp(sum(np.sin(2 * np.pi * np.cumsum(f * (1 - .45 * t / 1.35)) / SR) for f in (880, 932, 1108)), 4000) * env(n, .02, .2) * .16, A(30) + .12, .9); P(boom(1.0), A(30) + .1, .5); P(wind(1.4), A(30), .4)
P(squeak(), A(31) + .2, .8); P(scrape(.45), A(31) + .2, .6); [P(clank(1500 + 90 * k) * .5, A(31) + .1 + .09 * k, .22) for k in range(12)]
P(coins(), A(32) + .5, .9); P(ding(), A(33) + .2, .6); [P(giggle(5, 300 + 40 * k), A(34) + .45 + .42 * k, .55) for k in range(2)]; [P(squeak(), A(34) + .2 + .22 * k, .25) for k in range(5)]
# BONG
B0 = A(35); [P(bell(f, 3.2), B0 + .02, g) for f, g in ((98, 1.3), (147, .7), (196, .8))]; P(boom(1.1), B0, .7); P(cheer(2.0, 10), B0 + .1, .42)
for d, g in ((.0, .5), (.12, .5), (.32, .5), (.5, .45), (.62, .45), (.85, .4), (1.15, .35), (1.4, .3)): P(bang()[: int(.5 * SR)], B0 + d + .05, g * .6); P(sparkle(), B0 + d + .12, g * .7)
P(pop(), B0 + 1.05, 1.1); P(squelch(.18), B0 + 1.14, .5)
AL = ((0, 60, 2), (2, 65, 3), (5, 65, 1), (6, 65, 2), (8, 69, 2), (10, 67, 3), (13, 65, 1), (14, 67, 2), (16, 69, 2), (18, 65, 3), (21, 65, 1), (22, 69, 2), (24, 72, 2), (26, 74, 6), (32, 74, 2), (34, 72, 3), (37, 69, 1), (38, 69, 2), (40, 65, 2), (42, 67, 3), (45, 65, 1), (46, 67, 2), (48, 69, 2), (50, 65, 3), (53, 62, 1), (54, 62, 2), (56, 60, 2), (58, 65, 6))
e = (DUR - .30 - B0) / 62; CB = (41, 41, 36, 36, 41, 41, 46, 46, 41, 41, 36, 36, 46, 36, 41, 41)
for b, m, d in AL: k = B0 + b * e; M(brass(m, d * e * .95), k, .42); M(clar(m + 12, d * e * .95), k, .26); M(glock(m + 24, .5), k, .16)
for q in range(31): k = B0 + (2 + 2 * q) * e; r = CB[min(15, q // 2)]; M(lp(brass(r if q % 2 == 0 else r - 5 if r > 40 else r + 7, .2), 900), k, .8); M(brush() if q % 2 else kick(), k, .5)
P(creak(.6, 140), A(37) + .3, .5); P(cheer(1.6, 9), A(37, 2), .30); P(tick(), DUR - .55, 1.8); P(tick(), DUR - .28, 1.8)
F.stop(A(13) - .02, A(16)); F.stop(A(20) - .02, A(21)); F.stop(A(28) + .02, A(29)); F.dip(A(35) + .8, F.end(36), .75, .6); F.dip(A(24), F.end(25), .55, .5); F.dip(A(37), F.end(37), .7, .5); F.dip(A(16), F.end(17), .6, .7); F.dip(A(21), F.end(22), .6, .5); F.done()
