"""Sound of `statue`: a habanera in D minor for a thief who must not move (piano, clarinet); every danger freezes the band and leaves one held string."""
import os, sys, numpy as np
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); sys.path.insert(0, os.path.join(ROOT, "..", "paper"))
from sound4 import *
F = Mix(ROOT, float(sys.argv[1]) * 30, 28); A, P, M, W = F.A, F.P, F.M, F.W; DUR = F.DUR   # argument = seconds of the film
CH = ((38, (57, 62, 65)), (38, (57, 62, 65)), (45, (57, 61, 64)), (38, (57, 62, 65)), (43, (58, 62, 67)), (38, (57, 62, 65)), (45, (57, 61, 64)), (38, (57, 62, 65)))
TU = ((0, 81, 2), (2, 80, 1), (3, 79, 1), (4, 78, 1), (5, 77, 1), (6, 76, 1), (7, 75, 1), (8, 74, 3), (11, 77, 1), (12, 81, 4), (16, 79, 2), (18, 78, 1), (19, 77, 1), (20, 76, 1), (21, 75, 1), (22, 74, 1), (23, 73, 1), (24, 74, 4), (28, 69, 3), (32, 82, 2), (34, 81, 1), (35, 79, 1), (36, 82, 2), (38, 79, 2), (40, 81, 2), (42, 77, 2), (44, 74, 2), (46, 77, 2), (48, 76, 1), (49, 77, 1), (50, 79, 1), (51, 76, 1), (52, 73, 2), (54, 76, 2), (56, 74, 5))
song(F, CH, TU, .165, [(0, A(1) - .05, "bpdh"), (A(1), A(3) - .05, "bpkc"), (A(3), A(3, 6) - .03, "bpdhk"), (A(4), A(7) - .05, "bpkz"), (A(8), A(12) - .05, "bphcg"), (A(13), A(14) - .05, "xz"), (A(17), A(18) - .05, "xk"), (A(18), A(20) - .05, "bpkc"), (A(20), A(23) - .05, "xz"), (A(23), A(25) - .05, "bpdhk"), (A(25), DUR - .85, "bphkcg")], on=(0, 3, 6), off=(4, 7), low="bass", mid="piano")
H = lambda i, j, ms, g=.4: M(strn(ms, A(j) - A(i)), A(i), g)
H(3, 4, (62, 65, 68), .22); H(14, 17, (57, 60, 63), .42); H(7, 8, (62, 66, 69), .30)
def police(d=.35): n = int(d * SR); t = tt(n); return np.sin(2 * np.pi * (2300 + 130 * np.sign(np.sin(2 * np.pi * 27 * t))) * t) * env(n, .01, .06) * .25
P(police(), .1, .6); P(police(.5), .5, .5); [P(boot(), t, .5) for t in np.arange(.1, A(1) - .2, .17)]; P(ding(), A(1, 2), .5); P(sparkle(), A(2, 4), .7); [P(tick(), t, 1.4) for t in np.arange(A(2, 5), A(3), .2)]
W(A(3, 2), .6); P(thump(), A(3, 6), .9); P(fwoom(.5), A(3, 7), 1.0); P(gasp(.5), A(3, 10), .6); [P(chomp(), A(5, 2) + .24 * k, .8) for k in range(4)]; P(flap(), A(6) + .1, .7); P(purr(.35), A(6, 3), .4); P(gasp(.5), A(7) + .2, .5); P(gasp(.45), A(7) + .9, .6)
P(murmur(1.0, .5), A(9), .5); [P(tick(), A(10, 1) + .22 * k, 1.6) for k in range(4)]; P(fwoom(.12), A(10, 2) + .1, .6); P(sparkle(), A(11, 5), .5); P(thunder(), A(12) + .2, .5); P(rain(A(18) - A(12)), A(12) + .2, .6); [P(bubbles(.3), A(13) + .3 + .5 * k, .3) for k in range(3)]
[P(boot(), t, .5) for t in np.arange(A(14), A(14, 2), .3)]; [P(thump(), t, .9) for t in np.arange(A(15), A(17) - .2, .62)]; P(gasp(.3), A(16) + .1, .5); P(scrape(.5), A(17, 2), .5); [P(squeak() * .3, t, .35) for t in np.arange(A(18) + .1, A(19) - .2, .4)]
P(creak(.5, 120), A(19), .6); P(clank(220), A(19, 1) + .2, 1.0); P(tick(), A(21) + .1, 1.6); P(ding(), A(22, 4), .5); P(police(.5), A(23, 3), .6); P(ya(.35, 200, 280), A(23, 4), .3); [P(boot(), t, .45) for t in np.arange(A(24), A(25) - .2, .17)]; P(toot(.35), A(24, 4), .35); P(splash(), A(24, 6), .4); P(creak(.3, 200), A(24, 8), .4)
P(crick(), F.end(25) - .2, .3); P(flap(), A(26) + .3, .5); P(sparkle(), A(27, 4) + .05, .9); P(ding(), A(27, 4) + .1, .5); last(F, (38, 57, 62, 65))
F.dip(A(0), F.end(0), .85, .5); F.dip(A(12), F.end(17), .9, .6); F.dip(A(24), F.end(24), .75, .55); F.done()
