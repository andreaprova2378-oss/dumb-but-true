"""Sound of `tunnel`: a whistled western tune in A minor over boom-chick banjo; it stops dead at the brake and when nobody is looking only the clock keeps ticking."""
import os, sys, numpy as np
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); sys.path.insert(0, os.path.join(ROOT, "..", "paper"))
from sound4 import *
F = Mix(ROOT, float(sys.argv[1]) * 30, 25); A, P, M, W = F.A, F.P, F.M, F.W; DUR = F.DUR   # argument = seconds of the film
CH = ((45, (57, 60, 64)), (45, (57, 60, 64)), (41, (57, 60, 65)), (43, (55, 59, 62)), (45, (57, 60, 64)), (38, (57, 62, 65)), (40, (56, 59, 64)), (45, (57, 60, 64)))
TU = ((0, 76, 3), (3, 81, 1), (4, 79, 2), (6, 76, 2), (8, 72, 3), (11, 74, 1), (12, 76, 4), (16, 77, 2), (18, 76, 1), (19, 74, 1), (20, 72, 2), (22, 69, 2), (24, 71, 2), (26, 74, 2), (28, 79, 4), (32, 76, 3), (35, 81, 1), (36, 84, 2), (38, 81, 2), (40, 81, 2), (42, 77, 2), (44, 74, 2), (46, 77, 2), (48, 76, 2), (50, 71, 1), (51, 72, 1), (52, 74, 2), (54, 68, 2), (56, 69, 6))
song(F, CH, TU, .155, [(0, A(1) - .05, "bpl"), (A(1), A(3) - .05, "bpdw"), (A(7), A(10) - .05, "bph"), (A(10), A(12) - .05, "bphl"), (A(12), A(14) - .05, "bxz"), (A(14), A(15) - .05, "bpdw"), (A(17), A(18) - .05, "xz"), (A(19), A(20) - .05, "bpl"), (A(20), A(23) - .05, "bphl"), (A(24, 3), DUR - .85, "bpdwl")], mid="pluck")
M(strn((57, 60, 63), A(5) - A(3)), A(3), .5); M(strn((56, 60, 63), .9), A(5), .6)
for t in np.arange(.1, A(1) - .2, .34): P(scrape(.22), t, .38)
P(toot(.5), A(1) + .1, .45); P(chuff(A(3) - A(1)), A(1), .6); P(toot(.3), A(2) + .9, .35); P(chuff(A(5) - A(3), .10), A(3), .5); P(gasp(.35), A(3) + .1, .5)
P(skid(1.0), A(5) + .05, .7); P(clank(1500), A(5) + .1, .5); P(toot(.7), A(5) + .15, .35); P(squeak() * .3, A(6) + .5, .6); P(hiss(.8), A(6) + .75, .5); P(creak(.4, 200), A(6) + 1.2, .4)
[P(boot(), A(7) + .12 * k, .45) for k in range(7)]; [P(thump(), A(8, 2) + .16 * k, .9) for k in range(3)]; [P(thump(), A(9, 2) + .14 * k, .9) for k in range(4)]; P(baa(), A(10) + .15, .55); P(thump(), A(10, 5), 1.1)
P(laugh(1.7), A(11) + .2, .40); P(creak(.35, 150), A(11, 6), .4); [P(clank(1900 + 90 * k), t, .28) for k, t in enumerate(np.arange(A(12) + .2, A(14) - .3, .52))]; [P(step(), t, .5) for t in np.arange(A(12) + .05, A(14) - .3, .26)]
P(toot(.35), A(14) + .05, .4); P(chuff(A(15) - A(14), .15), A(14) + .1, .55); P(gasp(.4), A(15) + .15, .5); P(ding(), A(15, 3), .5)
P(clank(300), A(16) + .1, 1.5); P(clank(420), A(16) + .28, .9); P(bell(330, .9), A(16, 2), .3); P(ding(), A(18) + .05, .8); [P(scrape(.2), t, .35) for t in np.arange(A(19) + .1, A(20) - .2, .36)]
P(laugh(.8, 1), A(20) + .2, .5); P(laugh(1.1), A(21) + .15, .45); P(laugh(1.0, 2), A(22) + .3, .35); [P(tick(), t, 1.5) for t in np.arange(A(23) + .1, A(24), .25)]
P(wind(1.6), A(24) + .2, .7); P(ya(.5, 260, 120), A(24, 3) + .1, .45); W(A(24, 3) + .1, .6, .5, 2500, 300); P(coins(), DUR - 1.3, .7); last(F, (45, 57, 64, 69))
F.stop(A(18), A(19)); F.dip(A(1), F.end(2), .8, .55); F.dip(A(5), F.end(6), .7, .55); F.dip(A(11), F.end(11), .7, .6); F.done()
