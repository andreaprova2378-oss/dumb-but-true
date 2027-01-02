"""Sound of `float`: a small sea shanty in D dorian (accordion, recorder) hidden under the hammering; the bank walks in low brass; when the house sails the shanty opens up."""
import os, sys, numpy as np
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); sys.path.insert(0, os.path.join(ROOT, "..", "paper"))
from sound4 import *
F = Mix(ROOT, float(sys.argv[1]) * 30, 35); A, P, M, W = F.A, F.P, F.M, F.W; DUR = F.DUR   # argument = seconds of the film
CH = ((38, (57, 62, 65)), (36, (55, 60, 64)), (38, (57, 62, 65)), (45, (57, 60, 64)), (38, (57, 62, 65)), (36, (55, 60, 64)), (45, (55, 60, 64)), (38, (57, 62, 65)))
TU = ((0, 74, 2), (2, 76, 1), (3, 77, 2), (5, 79, 1), (6, 76, 2), (8, 72, 1), (9, 67, 3), (12, 74, 2), (14, 76, 1), (15, 77, 1), (16, 79, 1), (17, 81, 1), (18, 81, 3), (21, 76, 3), (24, 84, 2), (26, 83, 1), (27, 81, 2), (29, 77, 1), (30, 79, 2), (32, 76, 1), (33, 72, 3), (36, 77, 1), (37, 76, 1), (38, 74, 1), (39, 72, 2), (41, 76, 1), (42, 74, 5))
S6 = dict(per=6, on=(0, 3), off=(2, 5), low="tuba", mid="reed", drum="tabor")
song(F, CH, TU, .170, [(0, A(2) - .05, "bpa"), (A(6), A(9) - .05, "bpda"), (A(9), A(11) - .05, "bpr"), (A(15), A(19) - .05, "pz"), (A(25), A(26) - .05, "bpdarg"), (A(26), A(27) - .05, "bpda"), (A(27), A(29) - .05, "bpz"), (A(30), A(32) - .05, "bpdarg"), (A(34), DUR - .85, "bpda")], **S6)
for i, g in ((2, .55), (5, .45), (11, .5), (19, .55), (32, .4)): [M(brass(m, .3), A(i) + .05 + .36 * k, g) for k, m in enumerate((38, 41, 45, 44))]
M(strn((50, 57, 62), A(17) - A(15)), A(15), .3); M(strn((50, 56, 62), A(25) - A(21)), A(21), .42)
def nail(t, k=3, g=.9): [(P(thump(), t + .21 * j, g * .6), P(clank(620), t + .21 * j, g * .5)) for j in range(k)]
P(rumble(1.2), A(0, 2), .6); P(creak(.4, 120), A(0, 6), .5); P(thump(), A(0, 7), .9); nail(A(1, 1), 4, .7); P(crick(), A(1) + .2, .35); P(stamp(), A(2, 4), .7); P(coins(), A(3, 3), .5); P(ding(), A(4) + .1, .7); [P(zip_(.3), A(5, 4) + .6 * k, .45) for k in range(2)]; P(thump(), A(6), .9); P(thump(), A(7), .9); nail(A(8, 4), 5, .8); P(pop(), A(10) + .2, .4)
P(creak(.3, 170), A(11, 4), .5); P(thump(), A(11, 5), .8); P(chomp(), A(13) + .5, .9); P(gag_snd(.35), A(14, 2), .5); P(thunder(), A(15) + .1, .6); P(rain(A(19) - A(15)), A(15), .7); P(sea(A(19) - A(16), .3), A(16), .4); [P(bubbles(.4), A(i) + .2, .5) for i in (17, 18)]
P(sea(A(21) - A(19), .1), A(19), .3); P(paper_rip(.12), A(19, 9), .5); P(stamp(), A(20, 4), .8); P(creak(.5, 200), A(21, 3), .6); P(creak(.9, 120), A(22) + .1, 1.0); P(gasp(.35), A(22, 3), .5); P(creak(1.1, 75), A(23), 1.1); P(rumble(1.3), A(23), .6); P(splash(), A(24) + .1, .6); P(creak(.9, 140), A(24), .6)
P(flap(), A(25) + .2, .9); P(sea(A(29) - A(25), .1), A(25), .35); P(ya(.5, 220, 300), A(26), .3); P(honk(330, .35), A(26, 2), .4); P(gull(), A(27) + .2, .4); P(paper_rip(.14), A(28, 1), .5); P(bell(392, 1.0), A(29, 3), .5); P(sea(A(32) - A(30), .2), A(30), .45); [P(boot(), t, .5) for t in np.arange(A(30), A(30, 7), .19)]; P(gull(), A(31) + .2, .5); P(splash(), A(33, 5), .6)
P(crick(), A(34) + .1, .4); nail(A(34, 3) + .2, 5, 1.0); P(creak(.5, 110), DUR - 1.1, .6); last(F, (38, 57, 62, 65))
F.stop(A(13) + .02, A(15)); F.stop(A(29) - .02, A(30)); F.dip(A(8), F.end(8), .8, .6); F.dip(A(19), F.end(19), .75, .6); F.dip(A(23), F.end(24), .8, .55); F.dip(A(15), F.end(18), .9, .6); F.done()
