"""Sound of `clamp`: a pompous little brass march for the army (B flat), a stubborn harpsichord-like waltz-free tune for the old lady; the office is a waiting-room bossa with a glockenspiel; the march comes back tired, then she drives in with it."""
import os, sys, numpy as np
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); sys.path.insert(0, os.path.join(ROOT, "..", "paper"))
from sound3 import *
F = Mix(ROOT, int(sys.argv[1]), 30); A, P, M, W = F.A, F.P, F.M, F.W; DUR = F.DUR
CH = ((46, (58, 62, 65)), (46, (58, 62, 65)), (41, (57, 60, 63)), (46, (58, 62, 65)), (43, (58, 62, 67)), (48, (58, 60, 64)), (41, (57, 60, 63)), (46, (58, 62, 65)))
MA = ((0, 70, 2), (2, 74, 1), (3, 74, 1), (4, 77, 2), (6, 74, 2), (8, 77, 2), (10, 79, 1), (11, 77, 1), (12, 74, 4), (16, 72, 2), (18, 75, 1), (19, 75, 1), (20, 79, 2), (22, 75, 2), (24, 74, 2), (26, 72, 2), (28, 70, 4), (32, 79, 2), (34, 78, 1), (35, 79, 1), (36, 82, 2), (38, 79, 2), (40, 77, 2), (42, 76, 1), (43, 77, 1), (44, 79, 4), (48, 77, 2), (50, 75, 2), (52, 72, 2), (54, 69, 2), (56, 70, 4), (60, 65, 2))
E = .152; tuba = lambda m: lp(brass(m, .2), 900); harp = lambda m, d=.5: string(m, d, .4, 7000) + .5 * string(m + 12, d, .3, 7000)
beat = [("b", lambda b, e: [(tuba(CH[b][0] - (0 if e == 0 else 5)), .95)] if e in (0, 4) else []), ("p", lambda b, e: [(pizz(m, .16), .30) for m in CH[b][1]] if e in (2, 6) else []), ("d", lambda b, e: [(kick(), .55)] if e in (0, 4) else [(snare(), .30)] if e in (2, 6) else [(snare(), .13)]), ("h", lambda b, e: [(brush(), .45)] if e in (2, 6) else []), ("o", lambda b, e: [(bass(CH[b][0] - (0 if e < 4 else 5), .22), .8)] if e in (0, 3, 4, 7) else [(hat(), .15)])]
tune = {"M": lambda m, d: (brass(m - 12, d), .42), "f": lambda m, d: (recorder(m, d), .38), "l": lambda m, d: (harp(m - 12), .52), "g": lambda m, d: (glock(m, .6), .32), "v": lambda m, d: (vibe(m - 12, .8), .45), "t": lambda m, d: (clar(m - 24, d), .5)}
F.band([(0, A(1) - .08, "bphl"), (A(2), A(3) - .05, "bdMf"), (A(3), A(4) - .05, "bphl"), (A(4), A(5) - .02, "bdM"), (A(6), A(8) - .1, "bphl"), (A(8), A(10) - .05, "bdMf"), (A(11), A(12) - .05, "phl"), (A(12), A(14), "bdM"), (A(15), A(16) - .1, "phl"), (A(16), A(18) - .05, "bpt"), (A(18), A(23) - .05, "ovg"), (A(23), A(24) - .05, "bphlg"), (A(24), A(25), "bpt"), (A(28), DUR - .75, "bdphlfM")], E, beat, tune, MA)
# the tired march home
for b, m, d in MA[:12]: M(clar(m - 12, d * .23), A(27) + b * .115, .5); M(tuba(m - 36) if b % 4 == 0 else np.zeros(10), A(27) + b * .115, .7)
# ---- effects
def idle(d): return engine(d, 48, 50)
def servo(d): n = int(d * SR); f = np.linspace(210, 330, n); return lp(np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)), 1500) * env(n, .05, .1) * .16
P(idle(A(4)), 0, .35); P(clank(700), .43, .9); P(chomp(), .43, .7); P(paper_rip(.1), .28, .4); P(servo(1.0), A(1) - .05, 1.0); P(clank(300), A(1) + .95, .9)
[P(stamp(), t, .4) for t in np.arange(A(2), A(3), .304)]; P(engine(A(3) - A(2), 60, 62), A(2), .6); P(ding(), A(3, 5), .7); P(boing(), A(3, 5) + .1, .3)
[P(ya(.16, 190 + 15 * (k % 2), 150), A(4) + .08 + .17 * k, .6) for k in range(4)]; P(paper_rip(.2), A(5, 1), .8); [P(chomp(), A(5, 1) + .12 * k, .8) for k in range(6)]; P(gag_snd(.3), A(5, 3) + .1, .5)
[P(chalk(), t, .8) for t in np.arange(A(6) + .05, A(7) - .15, .10)]; P(paper_rip(.18), A(7) - .12, .9); P(ding(), A(7, 3) + .3, .4)
P(ya(.6, 170, 210), A(8), .55); P(engine(A(11) - A(10), 60, 105), A(10), .9); P(scrape(.5), A(10) + .1, .6); P(scrape(.5), A(10) + .7, .6); P(spindown(.9), A(11) - .1, .5); P(clank(1700), A(11) + .1, 1.1); P(tick(), A(11) + .1, 1.6); P(sparkle(), A(11, 4), .7)
[P(ya(.45, 150 + 12 * k, 120), A(12) + .1 + .08 * k, .22) for k in range(4)]; P(creak(.7, 120), A(12) + .3, .8); [P(ya(.6, 130 + 11 * k, 110), A(13) + .05 * k, .17) for k in range(10)]; P(creak(.8, 150), A(13) + .2, 1.0); P(rumble(1.1), A(13), .4)
B0 = A(14) + .12; P(clank(500), B0, .9); W(B0 + .3, .6, .4, 1500, 300); P(clank(180), B0 + .45, 2.2); P(crash(1.0), B0 + .45, .5); P(boom(.9), B0 + .45, .7); P(clank(330), B0 + .75, .9); P(sparkle(), A(15) + .2, .7); P(crick(), A(15, 3) + .3, .4)
P(squeak(), A(16) + .4, .4); P(paper_rip(.12), A(17), .3); P(clank(900), A(18, 4), .6); [P(chomp(), t, .7) for t in np.arange(A(19) + .05, A(20) - .1, .2)]
for i in (20, 21, 22): P(bell(523, .8), A(i) + .02, .30); [P(tick(), t, .8) for t in np.arange(A(i), A(i) + 1.2, .3)]
P(paper_rip(.15), A(20) + .3, .7); P(squeak(), A(20, 4), .4); P(hiss(.8), A(21) + .2, .35); P(flap(), A(21) + .3, .6); P(flap(), A(21) + .55, .6); P(tick(), A(22, 3), 2.0); P(fwoom(.25), A(22, 3), .8); P(boing(), A(22, 4) + .05, .4)
[P(paper_rip(.10), t, .7) for t in np.arange(A(23) + .1, A(24) - .1, .26)]; [P(clank(800), t, .5) for t in np.arange(A(23) + .16, A(24) - .1, .26)]
W(A(24, 2), .6); P(piano(41, 1.2), A(24, 5), .7); P(piano(40, 1.2), A(24, 5), .7); P(squeak(), A(25) + .15, .5); P(clank(2100), A(25) + .72, .9); P(clank(2400), A(25) + .9, .5); P(coins(), A(26) + .1, 1.0); P(coins(), A(26) + .5, .8); P(ya(.5, 200, 120), A(26) + .2, .25); P(ding(), A(26, 4), 1.0)
[P(boot(), t, .55) for t in np.arange(A(27), A(28), .27)]; P(wind(1.7), A(27), .4); P(engine(A(29) - A(28), 58, 60), A(28), .6); [P(honk(440, .16), t, .5) for t in (A(28) + .45, A(28) + .68)]; P(cheer(1.8, 7), A(28) + .3, .25)
PK = A(29, 2); P(engine(PK + .5 - A(29), 70, 50), A(29), .6); P(clank(260), PK + .3, 1.8); P(creak(.4, 260), PK + .32, 1.0); P(gasp(.35), PK + .5, .5); P(sparkle(), A(29, 5) + .5, .6)
[P(x, DUR - .72, g) for x, g in ((tuba(34), 1.0), (brass(58, .3), .4), (brass(62, .3), .4), (snare(), .4))]; P(hiss(.25), DUR - .45, .6); P(clank(2300), DUR - .3, .4)
F.stop(A(10) - .02, A(11)); F.stop(A(14), A(15)); F.stop(A(25) - .02, A(27)); F.dip(A(12), F.end(13), .6, .5); F.dip(A(2), F.end(2), .6, .5); F.dip(A(8), F.end(9), .7, .5); F.dip(A(28), F.end(29), .6, .55); F.dip(A(20), F.end(23), .8, .7); F.done()
