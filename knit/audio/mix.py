"""Sound of `knit`: grandma's little tune in F (pizzicato, glockenspiel, her needles ticking on the beat); the army has a stiff brass march. As the wool spreads, the army's march turns into her tune; the general ends up ticking too.
python3 knit/audio/mix.py <frames at 24 fps>"""
import os, sys, numpy as np
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); sys.path.insert(0, os.path.join(ROOT, "..", "paper"))
from sound3 import *
F = Mix(ROOT, int(sys.argv[1]) * 30 / 24, 33); A, P, M, W = F.A, F.P, F.M, F.W; DUR = F.DUR
T = lambda i, f: A(i) + .06 + f / 24                                  # f = frames of the film after sentence i starts
CH = ((41, (57, 60, 65)), (41, (57, 60, 65)), (36, (58, 60, 64)), (41, (57, 60, 65)), (34, (58, 62, 65)), (41, (57, 60, 65)), (36, (58, 60, 64)), (41, (57, 60, 65)))
TU = ((0, 77, 2), (2, 81, 1), (3, 77, 1), (4, 84, 2), (6, 81, 2), (8, 79, 1), (9, 81, 1), (10, 79, 2), (12, 77, 4), (16, 76, 2), (18, 79, 1), (19, 76, 1), (20, 82, 2), (22, 79, 2), (24, 81, 2), (26, 79, 1), (27, 81, 1), (28, 77, 4),
      (32, 82, 2), (34, 81, 1), (35, 82, 1), (36, 86, 2), (38, 82, 2), (40, 84, 2), (42, 81, 2), (44, 77, 2), (46, 81, 2), (48, 79, 1), (49, 81, 1), (50, 82, 1), (51, 79, 1), (52, 76, 2), (54, 72, 2), (56, 77, 3), (59, 72, 1), (60, 77, 3))
E = .165; tuba = lambda m: lp(brass(m, .2), 900)


def shing(): n = int(.7 * SR); t = tt(n); return (sum(np.sin(2 * np.pi * f * t) for f in (3100, 4170, 5230)) * .2 + hp(R.standard_normal(n), 5000) * .25 * np.exp(-t * 18)) * np.exp(-t * 6) * env(n, .03, .1)
def needles(): n = int(.05 * SR); t = tt(n); return (np.sin(2 * np.pi * 2350 * t) + .6 * np.sin(2 * np.pi * 3730 * t)) * np.exp(-t * 95) * .5
def crackle(d): n = int(d * SR); x = np.zeros(n); [place(x, tick() * R.uniform(.2, .8), R.uniform(0, max(.01, d - .1))) for _ in range(int(d * 16))]; return x + lp(R.standard_normal(n), 500) * .10
def chirp(f=3200, k=3): x = np.zeros(int((k * .11 + .1) * SR)); [place(x, (lambda n: np.sin(2 * np.pi * np.cumsum(np.linspace(f * 1.25, f * .9, n)) / SR) * env(n, .008, .03) * .25)(int(.07 * SR)), .11 * i) for i in range(k)]; return x
def zip_(d=.45): n = int(d * SR); t = tt(n); return bp(R.standard_normal(n), 1500, 6500) * (np.sin(2 * np.pi * (38 + 50 * t / d) * t) > 0) * env(n, .02, .06) * .5
def twang(f=150): n = int(.7 * SR); t = tt(n); return np.sin(2 * np.pi * np.cumsum(f + 260 * np.exp(-t * 9)) / SR + 2.5 * np.sin(2 * np.pi * 24 * t)) * np.exp(-t * 6) * .8
def stretch(d): n = int(d * SR); f = np.linspace(150, 520, n); return bp(np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * (R.random(n) > .45), 500, 2600) * np.linspace(.25, 1, n) * env(n, .05, .02) * .5
def pfff(d=.75): n = int(d * SR); t = tt(n); return bp(R.standard_normal(n), 700, 3600) * np.exp(-t * 4.5) * (.7 + .3 * np.sin(2 * np.pi * (34 - 22 * t / d) * t)) * env(n, .01, .2) * .8


beat = [("b", lambda b, e: [(tuba(CH[b][0] + (12 if CH[b][0] < 36 else 0) - (0 if e == 0 else 5)), .85)] if e in (0, 4) else []), ("p", lambda b, e: [(pizz(m, .16), .30) for m in CH[b][1]] if e in (2, 6) else []),
        ("d", lambda b, e: [(kick(), .5)] if e in (0, 4) else [(snare(), .28)] if e in (2, 6) else [(snare(), .12)]), ("h", lambda b, e: [(brush(), .4)] if e in (2, 6) else []),
        ("n", lambda b, e: [(needles(), .55 if e % 4 == 0 else .34)] if e in (0, 1, 4, 5) else [])]
tune = {"g": lambda m, d: (glock(m, .6), .26), "z": lambda m, d: (pizz(m - 12, .3), .62), "c": lambda m, d: (clar(m - 12, d), .42), "r": lambda m, d: (recorder(m, d), .36), "M": lambda m, d: (brass(m - 24, d), .46), "s": lambda m, d: (whis(m, d), .28)}
F.band([(0, A(1) - .05, "npzg"), (A(2), A(3) - .05, "bphc"), (A(4), A(6) - .05, "npzg"), (A(6), A(7) - .05, "bpdhgc"), (A(8), A(9), "pc"), (A(10), A(11) - .08, "bphzg"), (A(11), A(13) - .05, "bdM"), (A(15), A(17) - .1, "phgr"), (A(20), A(22) - .05, "pzh"), (A(24), T(24, 26), "bdM"),
        (A(27), A(28) + .4, "pz"), (A(29), A(30) - .05, "bpdhgcr"), (A(30), A(31) - .05, "nphr"), (A(32), DUR - .8, "nzp")], E, beat, tune, TU)
# ---- slow bits: the cannon, the cold, the trick
for t in (T(0, 36), T(0, 48), T(0, 60), A(1), A(1) + .5, A(7)): M(taiko(.9, 52), t, .9)
M(strn((41, 48, 53), 1.1), A(1), .55); M(strn((40, 47, 53), .95), A(7), .55); M(strn((57, 60, 64), 2.6), A(3), .30)
for k, t in enumerate(np.arange(A(17), A(18), .125)): M(snare(), t, .10 + .26 * k / 18)
M(strn((53, 60, 65), A(18) - A(17)), A(17), .35); M(strn((54, 61, 66), A(19, 4) - A(19) - .1), A(19), .40)
for i, j, m in ((26, 2, 77), (26, 4, 81), (26, 6, 84)): M(glock(m, .9), A(i, j), .5); M(pizz(m - 24, .4), A(i, j), .8)
M(strn((53, 57, 60), 1.9), A(26, 7), .35)
# ---- effects
P(crackle(1.1), A(1), .7); P(wind(A(1) - 0), 0, .18); P(creak(.5, 90), T(0, 34), .45); P(clank(260), A(1) + .06, .5)
P(ya(.55, 260, 215), A(2) + .06, .30); P(ya(.6, 320, 260), A(2) + .2, .24); P(giggle(3, 620), A(2, 4) + .15, .25)
P(wind(A(4) - A(3)), A(3), .55); P(rattle(.5), A(3) + .05, .35); P(rattle(.35), A(3) + .75, .28); P(sparkle(), F.end(5) - .05, .3)
[P(squeak(), T(6, k), .16) for k in (4, 9, 14)]; [P(boot(), T(6, k), .35) for k in (2, 7, 12, 17)]; P(pop(), T(6, 23), .5); P(pop(), T(6, 34), .45); P(crackle(A(8) - T(6, 46)), T(6, 46), .55)
P(ya(.5, 240, 170), A(8) + .45, .15); P(ya(.5, 300, 210), A(8) + .8, .15); P(gasp(.3), A(8) + .9, .35)
B = T(9, 9); P(boom(.9), B, .75); P(crash(.8), B, .32); W(B - .1, .5, .25, 2200, 400); [P(step(), B + .25 + .09 * k, .6) for k in range(5)]
P(ya(.4, 290, 340), T(10, 28), .28); P(gasp(.4), T(10, 27), .5)
[P(boot(), T(11, k), .65) for k in (2, 10, 18, 26)]; P(flap(), A(11), .7); P(stamp(), T(11, 30), .8)
P(tick(), T(13, 9), 1.5); P(crackle(A(14) - A(13)), A(13), .35); P(zip_(), T(14, 2), .6); P(zip_(.25), T(14, 17), .4)
P(sparkle(), A(15) + .1, .7); P(ding(), A(16, 1), .55); P(purr(1.0), A(16), .35)
P(shing(), T(17, 35), .8); P(wind(1.2), A(17), .25); P(hiss(A(19) - A(18)), A(18) + .1, .35); P(crackle(.5), A(18) + .1, .9)
PF = A(19, 4) + .06; P(rumble(PF - A(19) - .1), A(19), .8); P(stretch(PF - A(19) - .35), A(19) + .3, .45); P(pfff(), PF + .02, .5); P(squeak(), PF + .38, .3); P(crick(), PF + .95, .55); P(crick(), PF + 1.42, .55)
P(flap(), T(20, 10), .35); P(creak(.5, 240), A(21) + .25, .5); P(boing(), T(21, 30), .45)
P(hiss(A(23) - A(22)), A(22), .5); P(brass(65, .16), A(23), .5); P(brass(72, .32), A(23) + .15, .5); P(flap(), A(23), .5)
P(ya(.8, 170, 190), A(24), .22); [P(boot(), T(24, 24) + .012 * k, .5) for k in range(6)]; P(stamp(), T(24, 26), .9)
P(twang(190), A(25), .5); [P(thump(), T(25, 5) + .052 * k + R.uniform(0, .02), .55 - .012 * k) for k in range(20)]; [P(clank(R.uniform(500, 1200)), T(25, 7) + .11 * k, .28) for k in range(8)]; P(ya(.6, 210, 120), T(25, 6), .25)
P(twang(120), A(26, 10), .55); P(chirp(), A(27) + .1, .2); W(T(28, 4), .4); P(stretch(.5), T(28, 18), .35)
PL = T(28, 35); W(PL + .05, .9, .5, 300, 3500); P(twang(95), PL, .9); P(ya(.7, 200, 330), PL + .05, .35); [P(thump(), PL + .08 * k, .6) for k in range(5)]
R0 = A(29); P(rumble(3.1), R0, .9); [P(ya(.4, 180 + 30 * (k % 3), 150), R0 + .3 + .42 * k, .20) for k in range(6)]; [P(thump(), R0 + 1.5 + .28 * k, .5) for k in range(6)]; W(T(29, 36) + .2, .6, .5); P(stamp(), T(29, 78), 1.0); P(boing(), T(29, 79), .4); P(cheer(.9, 7), T(29, 74), .22)
[P(chirp(f, k), t, .30) for f, k, t in ((3400, 3, T(30, 3)), (2900, 2, T(30, 22)), (3600, 4, T(30, 40)), (3100, 3, T(31, 10)))]; P(pop(), A(31, 2), .5)
P(needles(), DUR - .62, .9); P(needles(), DUR - .44, .7); [P(x, DUR - .80, g) for x, g in ((tuba(41), .8), (glock(89, .7), .4), (pizz(65, .3), .6), (pizz(69, .3), .5))]
# ---- room for the voice and for the jokes
F.music[int(PF * SR):int(A(20) * SR)] = 0; F.stop(A(13), A(14)); F.stop(T(24, 27), A(25)); F.stop(A(9) + .30, A(10) - .05)
for i, m, s in ((1, .7, .6), (3, .8, .6), (5, .6, .5), (7, .6, .4), (8, .6, .5), (6, .7, .55), (9, .6, .6), (11, .65, .55), (12, .6, .5), (24, .7, .6), (25, .7, .6), (28, .7, .6), (29, .65, .5)): F.dip(A(i), F.end(i), m, s)
F.done()
