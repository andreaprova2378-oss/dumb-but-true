"""Sound of `border`: a tiptoe waltz in G minor (pizzicato, clarinet); the guard marches in clock ticks, the tune gets richer with every stolen step and comes back tiny at the end."""
import os, sys, numpy as np
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); sys.path.insert(0, os.path.join(ROOT, "..", "paper"))
from sound4 import *
F = Mix(ROOT, float(sys.argv[1]) * 30, 26); A, P, M, W = F.A, F.P, F.M, F.W; DUR = F.DUR   # argument = seconds of the film
CH = ((43, (58, 62, 67)), (43, (58, 62, 67)), (36, (60, 63, 67)), (38, (57, 60, 66)), (43, (58, 62, 67)), (39, (58, 63, 67)), (38, (57, 60, 66)), (43, (58, 62, 67)))
TU = ((0, 74, 2), (2, 79, 2), (4, 82, 2), (6, 81, 2), (8, 79, 2), (10, 74, 2), (12, 75, 2), (14, 79, 2), (16, 84, 2), (18, 82, 2), (20, 81, 4), (24, 86, 2), (26, 82, 2), (28, 79, 2), (30, 82, 2), (32, 79, 2), (34, 75, 2), (36, 74, 2), (38, 72, 2), (40, 69, 2), (42, 67, 5))
Z = dict(per=6, on=(0,), off=(2, 4), low="pizz")
song(F, CH, TU, .155, [(0, A(2) - .05, "bpz"), (A(3), A(6) - .05, "bphzc"), (A(6), A(8) - .05, "x"), (A(8), A(9) - .05, "bpz"), (A(9), A(11) - .05, "xg"), (A(11), A(14) - .05, "bphv"), (A(14), A(16) - .05, "bphcz"), (A(16), A(17) - .05, "xz"), (A(17), A(19) - .05, "bphg"), (A(20), A(24) - .05, "bpdhcgM"), (A(24), DUR - .85, "bpz")], **Z)
M(strn((55, 58, 61), 1.6), A(2), .45); M(strn((58, 62, 66), 1.3), A(19), .3)
def pull(): return creak(.45, 110)
def plant(): x = np.zeros(int(.5 * SR)); place(x, thump(), 0, 1.0); place(x, clank(240), .02, .4); return x
P(snore(.9), A(0) + .5, .3); P(pull(), A(1, 1), .8); P(boot(), A(1, 8), .7); P(plant(), A(1, 11), 1.0); P(crick(), A(0) + 1.8, .35); P(snore(.7), A(2) + .2, .35); P(ya(.3, 180, 240), A(2, 3), .3); P(boom(.7), A(2, 6), .5)
P(plant(), A(3, 1), .8); P(pop(), A(3, 6), .6); P(plant(), A(4, 1), .8); P(ya(.9, 140, 105), A(4, 5), .55); P(chomp(), A(5) + .3, .7); P(chomp(), A(5) + .6, .7)
[P(boot(), t, .6) for t in np.arange(A(6), A(8) - .2, .31)]; P(scrape(.9), A(8) + .2, .7); P(creak(.6, 90), A(8) + .3, .5); [P(boot(), t, .5) for t in np.arange(A(9), A(10), .31)]; P(ding(), A(10) + .1, .5); P(paper_rip(.15), A(11), .4)
P(plant(), A(12) + .2, .6); P(plant(), A(13) + .2, .6); P(bell(196, 1.6), A(14), .35); P(creak(.7, 120), A(15) + .5, .6); [P(step(), t, .6) for t in np.arange(A(16), A(16, 5), .24)]; P(snore(.9), A(16, 2), .45); P(plant(), A(16, 7), .9); P(snore(.7), A(16, 10), .35)
P(chirp(), A(17) + .1, .35); P(ya(.35, 170, 210), A(17, 5), .3); P(gasp(.4), A(18) + .3, .4); P(stamp(), A(18, 10), .8); P(crick(), F.end(19) - .1, .4)
P(creak(.3, 150), A(20), .5); W(A(20, 2), .7); P(ya(.6, 230, 130), A(20, 2), .4); P(crash(.5), A(20, 8), .35); P(thump(), A(20, 8), 1.0); P(sparkle(), A(21, 5), .6); P(ding(), A(22, 2), .5); P(stamp(), A(23, 2), .7)
P(snore(.8), A(24) + .1, .35); P(pull(), A(24, 4), .8); P(boot(), A(25, 1), .7); P(plant(), A(25, 2) + .25, 1.0); last(F, (43, 58, 62, 67))
F.stop(A(2) - .02, A(3)); F.stop(A(19) - .02, A(20)); F.dip(A(1), F.end(1), .85, .65); F.dip(A(7), F.end(7), .9, .6); F.dip(A(20), F.end(20), .7, .55); F.done()
