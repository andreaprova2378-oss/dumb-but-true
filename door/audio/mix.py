"""Sound of `door`: a hopping lute jig in D; a drone and a low bell for the winter castle, the jig comes back with the whole line of people; silence before the exit sign."""
import os, sys, numpy as np
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); sys.path.insert(0, os.path.join(ROOT, "..", "paper"))
from sound4 import *
F = Mix(ROOT, float(sys.argv[1]) * 30, 31); A, P, M, W = F.A, F.P, F.M, F.W; DUR = F.DUR   # argument = seconds of the film
CH = ((38, (57, 62, 66)), (38, (57, 62, 66)), (43, (55, 59, 62)), (45, (57, 61, 64)), (38, (57, 62, 66)), (43, (55, 59, 62)), (45, (57, 61, 64)), (38, (57, 62, 66)))
TU = ((0, 78, 2), (2, 81, 1), (3, 78, 2), (5, 76, 1), (6, 74, 2), (8, 76, 1), (9, 78, 3), (12, 79, 2), (14, 83, 1), (15, 79, 2), (17, 78, 1), (18, 76, 2), (20, 73, 1), (21, 69, 3), (24, 78, 2), (26, 81, 1), (27, 86, 2), (29, 81, 1), (30, 83, 2), (32, 79, 1), (33, 83, 3), (36, 81, 1), (37, 79, 1), (38, 78, 1), (39, 76, 2), (41, 73, 1), (42, 74, 5))
J = dict(per=6, on=(0, 3), off=(2, 5), low="low", mid="lute", drum="tabor")
song(F, CH, TU, .165, [(0, A(2) - .05, "bpl"), (A(2), A(6) - .05, "bpdr"), (A(6), A(8) - .05, "bpl"), (A(8), A(11) - .05, "bpdrlh"), (A(15), A(17) - .05, "bpdrl"), (A(21), A(22) - .05, "bpdr"), (A(22), A(25) - .05, "bpdlg"), (A(25), A(26) - .1, "bpdrl"), (A(30), DUR - .85, "bpdrlg")], **J)
for k, t in enumerate(np.arange(A(11), A(12) - .1, .33)): M(taiko(.8, 70), t, .9); M(snare(), t + .165, .25)
M(brass(50, .5), A(11) + .05, .5); M(brass(57, .5), A(11) + .55, .5); M(brass(62, .9), A(11) + 1.05, .5); M(strn((50, 57, 60), A(21) - A(17)), A(17), .45); [P(bell(147, 2.0), A(i) + .05, .35) for i in (17, 18, 19, 20)]; M(strn((57, 61, 64), A(15) - A(12)), A(12), .28)
P(coins(), .15, .55); P(creak(.5, 190), A(0, 7), .6); P(wind(1.2), A(1), .25); P(laugh(.8, 1), A(2) + .15, .5); P(boing(), A(3, 4), .35); P(ding(), A(5, 7) + .2, .4); P(coins(), A(6) + .35, .8); P(coins(), A(7) + .1, .9); P(thump(), A(7) + .05, .5)
P(murmur(A(11) - A(8), .5), A(8), .5); P(gasp(.35), A(10) + .3, .35); [P(boot(), t, .5) for t in np.arange(A(11), A(12) - .1, .165)]; P(ya(.3, 150, 190), A(12), .25); P(creak(.3, 160), A(13) + .1, .35); P(gasp(.45), A(14, 4), .4)
[P(boot(), t, .4) for t in np.arange(A(16), A(17) - .2, .165)]; P(wind(3.0), A(17), .45); P(clank(240), A(17, 6), 1.3); P(clank(330), A(20) + .1, 1.3); P(clank(500), A(20) + .3, .7)
[P(squeak() * .3, t, .28) for t in np.arange(A(22) + .1, A(23) - .2, .42)]; P(creak(.5, 130), A(22, 4), .5); [P(squeak() * .3, t, .22) for t in np.arange(A(23) + .1, A(24) - .3, .42)]; P(giggle(4, 620), A(23, 5), .4); P(cheer(1.3, 6), A(24) + .3, .25)
P(coins(), A(25, 8), .8); P(creak(.6, 170), A(25, 11), .7); W(A(25, 12) + .2, .5); P(wind(1.9), A(26), .55); P(crick(), A(27) + .35, .5); P(growl(.6), A(28) + .2, .45); P(hiss(.6), A(28, 3), .4)
P(ding(), A(29) + .05, .9); P(coins(), A(30) + .25, .9); P(ya(.6, 200, 320), DUR - 1.0, .3); last(F, (38, 57, 62, 66))
F.stop(A(26) - .05, A(29)); F.dip(A(11), F.end(11), .7, .55); F.dip(A(17), F.end(20), .8, .65); F.done()
