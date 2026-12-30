"""Sound of `wolfsheep`: a sneaky shepherd dance in A minor (bouzouki-like plucks, clarinet, tuba); the wolves bring low strings and a drum; the summit gets a little military march for a very strict sheep."""
import os, sys, numpy as np
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); sys.path.insert(0, os.path.join(ROOT, "..", "paper"))
from sound3 import *
F = Mix(ROOT, int(sys.argv[1]), 33); A, P, M, W = F.A, F.P, F.M, F.W; DUR = F.DUR
CH = ((45, (60, 64, 69)), (45, (60, 64, 69)), (41, (60, 65, 69)), (40, (59, 62, 68)), (45, (60, 64, 69)), (50, (62, 65, 69)), (40, (59, 64, 68)), (45, (60, 64, 69)))
TN = ((0, 76, 1), (1, 75, 1), (2, 76, 2), (4, 72, 2), (6, 69, 2), (8, 71, 1), (9, 72, 1), (10, 74, 2), (12, 72, 4), (16, 77, 1), (17, 76, 1), (18, 77, 2), (20, 72, 2), (22, 69, 2), (24, 71, 2), (26, 68, 2), (28, 71, 4), (32, 76, 1), (33, 75, 1), (34, 76, 2), (36, 81, 2), (38, 76, 2), (40, 77, 1), (41, 76, 1), (42, 74, 2), (44, 72, 2), (46, 74, 2), (48, 71, 2), (50, 68, 2), (52, 71, 2), (54, 74, 2), (56, 72, 1), (57, 71, 1), (58, 69, 4))
E = .165; tuba = lambda m: lp(brass(m, .2), 900)
beat = [("b", lambda b, e: [(tuba(CH[b][0] - (0 if e == 0 else 5)), .9)] if e in (0, 4) else []), ("p", lambda b, e: [(string(m, .3), .30) for m in CH[b][1]] if e in (2, 6) else []), ("s", lambda b, e: [(kick(), .5)] if e in (0, 4) else [(brush(), .5)] if e in (2, 6) else []), ("d", lambda b, e: [(taiko(.8, 58), .7)] if e in (0, 3, 6) else []), ("l", lambda b, e: [(strn((33, 40, 45), E * 8), .32)] if e == 0 else [])]
tune = {"z": lambda m, d: (string(m, .4), .55), "r": lambda m, d: (clar(m - 12, d), .42), "f": lambda m, d: (recorder(m, d), .40), "x": lambda m, d: (pizz(m - 12, .25), .7)}
F.band([(0, A(1) - .08, "bpsr"), (A(1), A(3) - .05, "dl"), (A(3), A(4) - .05, "bpsf"), (A(5), A(9) - .1, "bpszr"), (A(10), A(11, 1), "dlx"), (A(16), A(17) - .05, "d"), (A(17), A(19), "l"), (A(24), A(25) - .1, "bpszrd"), (A(26), A(27) - .05, "bx"), (A(27), A(28) - .05, "bpsf")], E, beat, tune, TN)
# lullaby
for k, (m, d) in enumerate(((72, 2), (76, 1), (74, 2), (71, 1), (72, 3), (69, 3))): M(glock(m, .9), A(25) + .1 + .36 * k, .4)
[M(pad(ms, 1.2), A(25) + 1.15 * k, .30) for k, ms in enumerate(((57, 60, 64), (55, 59, 62)))]
# the march of the strict boss, C major
MR = ((0, 72, 1), (1, 72, .5), (1.5, 72, .5), (2, 76, 1), (3, 72, 1), (4, 79, 1), (5, 76, 1), (6, 72, 2), (8, 74, 1), (9, 74, .5), (9.5, 74, .5), (10, 77, 1), (11, 74, 1), (12, 79, 1), (13, 71, 1), (14, 72, 2)); q = (A(32) - A(29) - .1) / 16
for b, m, d in MR: M(recorder(m, d * q * .9), A(29) + b * q, .55); M(brass(m - 12, d * q * .8), A(29) + b * q, .30)
for b in range(16): M(tuba((48, 43)[b % 2]), A(29) + b * q, .8); M(snare(), A(29) + b * q, .28); M(snare(), A(29) + (b + .5) * q, .16)
for k, m in enumerate((72, 71, 69, 67)): M(clar(m - 12, .34), A(32) + .55 + .36 * k, .45); M(tuba(m - 31), A(32) + .55 + .36 * k, .7)
M(tuba(36), DUR - .38, 1.0); M(string(60, .4), DUR - .38, .7); M(string(64, .4), DUR - .38, .6)
# ---- effects
def howl(d, f=330): n = int(d * SR); u = np.linspace(0, 1, n); g = f * (1 + .75 * np.sin(np.pi * np.minimum(1, u * 1.5)) ** .7 - .25 * u); ph = 2 * np.pi * np.cumsum(g * (1 + .012 * np.sin(2 * np.pi * 5.5 * tt(n)))) / SR; return lp(sum(np.sin(k * ph) / k ** 1.5 for k in range(1, 7)), 2600) * env(n, .12, .35) * .3
P(clank(1700), 1.25, .8); P(tick(), 1.28, 1.4); P(squeak(), .3, .3); P(baa(330), 1.6, .30); P(crick(), A(1), .3); P(howl(1.5), A(1) + .65, .55); P(howl(1.2, 420), A(1) + 1.0, .22)
[P(boot(), t, .45) for t in np.arange(A(2), A(2, 7), .14)]; P(growl(.8), A(2) + .3, .5); P(baa(350), A(2, 8) + .1, .5); P(baa(310), A(2, 9) + .55, .3); [P(step(), t, .4) for t in np.arange(A(2, 7), A(3), .16)]
def woof(f=240): return ya(.16, f, f * .6) * 1.1
P(woof(), A(3, 4) + .02, .9); P(woof(), A(3, 4) + .3, .8); P(ding(), A(3) + .5, .3); P(woof(300), A(4) + .5, .35); [P(step(), t, .4) for t in np.arange(A(4), A(5), .17)]; P(gag_snd(.3), A(4, 3) + .1, .5)
P(baa(320), A(5) + .15, .35); P(boing(), A(5, 3) + .1, .5); P(baa(440), A(5, 3) + .5, .3); W(A(6, 1) + .05, .8); P(fwoom(.3), A(6, 1) + .05, .7); P(clank(700), A(7, 1) + .02, .9); P(tick(), A(7, 1) + .02, 1.5); P(squeak(), A(7, 1) + .35, .4); W(A(8, 2), .4); P(clank(1700), A(8, 3), 1.1); P(tick(), A(8, 3) + .02, 1.6); P(sparkle(), A(8, 3) + .1, .6)
[P(bell(262, 1.6), A(9) + .5 * k, .35) for k in range(1)]; P(crick(), A(9) + .1, .5); P(crick(), A(12) + .1, .6); [P(boot(), t, .8) for t in np.arange(A(10), A(11, 1), .17)]; P(growl(.8), A(10) + .3, .6); P(skid(.35), A(11, 1), .6); P(gasp(.3), A(11, 1) + .3, .4)
P(rattle(1.2), A(13) + .1, .4); [P(step(), t, .5) for t in np.arange(A(13, 6), A(13, 6) + .8, .07)]; P(baa(460)[: int(.2 * SR)], A(13) + .2, .2); [P(tick(), t, .5) for t in np.arange(A(14), A(15), .085)]
for k in range(3): P(clank(1500 + 120 * k), A(15, k) + .04, 1.0); P(tick(), A(15, k) + .04, 1.9); P(chomp(), A(15, k) + .04, .5)
P(stamp(), A(16, 3) + .05, .9); P(gasp(.4), A(16, 3) + .1, .5); [P(boot(), t, .8) for t in (A(17) + .1, A(17) + .5, A(17) + .9, A(18) + .05)]; P(growl(1.0), A(17) + .1, .6); P(hiss(.18), A(18) + .15, .7); P(hiss(.18), A(18) + .36, .7); n = int((A(20) - A(19)) * SR); M(lp(strn((57, 58), n / SR), 2400), A(19), .30); P(creak(.6, 240), A(19, 3) + .2, .5)
P(baa(430), A(20) + .10, .38); P(crick(), A(20) + .75, .7); P(crick(), A(21) + .55, .7); P(wind(1.2), A(21) - .2, .5); [P(crick(), A(21) - .3 + .5 * k, .35) for k in range(2)]
[P(pop() * .8, A(23, k) + .02, .6) for k in (0, 2, 3, 4)]; P(growl(.5) * np.linspace(1, .3, int(.5 * SR)), A(23, 5) + .1, .5); M(strn((56, 59, 62, 65), F.end(23) - A(23, 5) + .1), A(23, 5), .3)
P(ya(.7, 420, 300), A(24) + .1, .5); P(ya(.8, 340, 420), A(24) + .16, .45); P(ya(.7, 500, 360), A(24) + .25, .35); W(A(24) + .2, .9, .5); [P(boot(), t, .7) for t in np.arange(A(24) + .05, A(25) - .3, .075)]; P(crash(.7), A(24) + .1, .25); P(woof(), A(24, 4) + .35, .8)
[P(snore(.8), A(25) + .25 + 1.15 * k, .55) for k in range(2)]; P(baa(300), A(26) + .1, .3); P(gasp(.5), A(26, 4) + .05, .8); P(boing(), A(26, 4) + .1, .4); [P(step(), t, .6) for t in np.arange(A(27), A(28), .19)]; [P(clank(500), t, .3) for t in np.arange(A(27) + .1, A(28), .38)]; P(wind(1.3), A(27), .5); P(pop(), A(28), .5)
P(sparkle(), A(29, 3), .6); [P(baa(f)[: int(.32 * SR)], t, .6) for f, t in ((430, A(30) + .12), (460, A(30) + .55))]; P(stamp(), A(30) + .5, .6); [P(boot(), t, .45) for t in np.arange(A(31), A(32) - .1, .19)]
[P(chomp(), t, g) for t, g in zip(np.arange(A(32) + .45, DUR - .5, .30), (.8, .6, .8, .6, .8, .6, .8))]; P(baa(430)[: int(.3 * SR)], DUR - .30, .5)
F.stop(A(11, 1), A(13)); F.stop(A(20) - .02, A(24)) if False else None; F.dip(A(24), F.end(24), .6, .5); F.dip(A(29), F.end(31), .7, .55); F.dip(A(17), F.end(18), .8, .5); F.dip(A(1), F.end(2), .8, .6); F.dip(A(25), F.end(25), .8, .6); F.done()
