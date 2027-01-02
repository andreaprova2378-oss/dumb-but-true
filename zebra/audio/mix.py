"""Sound of `zebra`: a village polka in C (tuba, accordion, clarinet) that gets one more instrument with every absurd crowd; the king has a grumpy brass answer; rain washes the music away."""
import os, sys, numpy as np
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); sys.path.insert(0, os.path.join(ROOT, "..", "paper"))
from sound4 import *
F = Mix(ROOT, float(sys.argv[1]) * 30, 38); A, P, M, W = F.A, F.P, F.M, F.W; DUR = F.DUR   # argument = seconds of the film
CH = ((36, (60, 64, 67)), (36, (60, 64, 67)), (43, (59, 62, 65)), (43, (59, 62, 65)), (43, (59, 62, 65)), (43, (59, 62, 65)), (36, (60, 64, 67)), (36, (60, 64, 67)))
TU = ((0, 79, 1), (1, 78, 1), (2, 79, 1), (3, 81, 1), (4, 79, 2), (6, 76, 2), (8, 72, 1), (9, 74, 1), (10, 76, 2), (12, 79, 4), (16, 77, 1), (17, 76, 1), (18, 77, 1), (19, 79, 1), (20, 77, 2), (22, 74, 2), (24, 71, 1), (25, 72, 1), (26, 74, 2), (28, 79, 4), (32, 83, 1), (33, 81, 1), (34, 79, 1), (35, 77, 1), (36, 74, 2), (38, 77, 2), (40, 81, 1), (41, 79, 1), (42, 77, 1), (43, 76, 1), (44, 74, 2), (46, 71, 2), (48, 72, 1), (49, 76, 1), (50, 79, 2), (52, 84, 2), (54, 79, 2), (56, 76, 2), (58, 74, 2), (60, 72, 3))
song(F, CH, TU, .150, [(0, A(3) - .05, "bpc"), (A(5), A(7) - .05, "bpz"), (A(8), A(11) - .05, "bpx"), (A(13), A(14) - .05, "bphc"), (A(14), A(15) - .05, "bpdhca"), (A(18), A(19) - .05, "bpdhcag"), (A(21), A(22) - .05, "bpdhcagz"), (A(26), A(27) - .05, "px"), (A(27), A(29) - .05, "bpdha"), (A(37, 4), DUR - .85, "bpdhcag")], mid="reed")
for i in (15, 19, 22, 24): M(brass(48, .16), A(i) + .02, .6); M(brass(46, .16), A(i) + .2, .6); M(brass(43, .4), A(i) + .38, .6)
M(strn((57, 60, 63), A(35) - A(30)), A(30), .32); M(strn((60, 64, 69), A(37) - A(36)), A(36), .25)
def neigh(d=.7): n = int(d * SR); t = tt(n); f = 560 - 260 * t / d + 70 * np.sin(2 * np.pi * 13 * t); return bp(sum(np.sin(2 * np.pi * np.cumsum(f * k) / SR) / k for k in (1, 2, 3, 4)), 400, 3200) * env(n, .04, .2) * .3
def cluck(): x = np.zeros(int(.5 * SR)); [place(x, ya(.07, 520 + 90 * (k == 3), 420), .11 * k, .8) for k in range(4)]; return x
[P(scrape(.18), t, .35) for t in np.arange(.15, A(1) - .2, .36)]; P(neigh(.6), A(0, 7) + .1, .35); [P(tick(), t, .8) for t in np.arange(A(1), A(2), .18)]; P(coins(), A(2, 9), .8); P(creak(.3, 200), A(3), .4)
P(neigh(.5), A(4) + .25, .3); P(ding(), A(6, 2), .35); P(thump(), A(7, 2), .9); P(paper_rip(.15), A(7, 4), .5); [P(coins(), A(i, 1), .6) for i in (8, 9, 10)]; P(crick(), F.end(11) + .05, .5); P(paper_rip(.14), A(12), .5)
[P(tick(), t, .9) for t in np.arange(A(13), A(14) - .1, .15)]; P(creak(.4, 240), A(13) + .1, .45); [P(tick(), t, .8) for t in np.arange(A(14), A(15) - .1, .075)]; P(neigh(.5), A(14, 4), .25); P(stamp(), A(15) + .05, .8); P(hiss(.5), A(15, 3), .4); [P(chalk(), t, .7) for t in np.arange(A(16, 3), A(17, 3), .1)]
P(roar(.6), A(18, 3), .45); P(roar(.5), A(18, 4) + .2, .35); P(stamp(), A(19) + .02, .8); [P(chalk(), t, .7) for t in np.arange(A(20), A(21) - .1, .1)]; [P(cluck(), A(21, 3) + .45 * k, .45) for k in range(4)]; [P(chalk(), t, .7) for t in np.arange(A(22, 3), A(23), .1)]; P(stamp(), A(23) + .05, .8); P(laugh(.5, 1), A(24), .5); P(wind(1.6), A(26), .4)
P(giggle(4, 620), A(27) + .3, .35); [P(squeak() * .3, t, .2) for t in np.arange(A(28), A(29), .4)]; P(thunder(), A(30) + .1, .5); P(rain(A(35) - A(30) + .6), A(30) + .4, .8); P(squeak() * .3, A(31, 2), .5); P(splash(), A(32, 1), .4); P(neigh(.6), A(33) + .3, .35); P(neigh(.5), A(34) + .2, .3)
P(thump(), A(35, 2) + .15, 1.1); P(ding(), A(36) + .1, .4); P(sparkle(), A(37, 1), .6); P(neigh(.5), A(37, 4) + .1, .3); last(F, (36, 60, 64, 67))
F.stop(A(11), A(13)); F.dip(A(14), F.end(14), .8, .6); F.dip(A(18), F.end(18), .7, .5); F.dip(A(21), F.end(21), .7, .55); F.dip(A(30), F.end(34), .8, .5); F.done()
