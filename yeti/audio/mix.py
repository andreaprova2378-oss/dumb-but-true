"""Sound of `yeti`: a warm accordion waltz in B flat for auntie; the yeti is low brass that learns the same waltz after the soup; silence when the real Kevin knocks."""
import os, sys, numpy as np
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); sys.path.insert(0, os.path.join(ROOT, "..", "paper"))
from sound4 import *
F = Mix(ROOT, float(sys.argv[1]) * 30, 33); A, P, M, W = F.A, F.P, F.M, F.W; DUR = F.DUR   # argument = seconds of the film
CH = ((46, (58, 62, 65)), (46, (58, 62, 65)), (41, (57, 60, 63)), (46, (58, 62, 65)), (39, (58, 63, 67)), (46, (58, 62, 65)), (41, (57, 60, 63)), (46, (58, 62, 65)))
TU = ((0, 77, 4), (4, 74, 2), (6, 70, 2), (8, 74, 2), (10, 77, 2), (12, 75, 4), (16, 72, 2), (18, 74, 6), (24, 79, 4), (28, 75, 2), (30, 77, 2), (32, 74, 2), (34, 70, 2), (36, 72, 2), (38, 69, 2), (40, 72, 2), (42, 70, 5))
V = dict(per=6, on=(0,), off=(2, 4), low="tuba")
song(F, CH, TU, .165, [(0, A(1) - .05, "bpa"), (A(5), A(7) - .05, "bpa"), (A(8), A(10) - .05, "bpz"), (A(10), A(14) - .05, "bpdhag"), (A(17), A(19) - .05, "xz"), (A(20), A(21) - .05, "bpa"), (A(22), A(24) - .05, "bphr"), (A(27), A(29) - .05, "x"), (A(29), A(31) - .05, "bpz"), (A(32), DUR - .85, "bpdhagt")], **V)
M(brass(34, .5), A(1) + .05, .7); M(brass(33, .7), A(1) + .55, .7); M(strn((46, 52, 58), A(5) - A(2)), A(2), .4); [M(taiko(.9, 55), t, .8) for t in np.arange(A(2), A(5) - .2, .55)]; M(strn((45, 51, 57), A(8) - A(7)), A(7), .6); M(strn((46, 50, 53), A(17) - A(14)), A(14), .35)
P(wind(A(5)), 0, .35); P(growl(.7), A(1, 2), .6); [P(stamp(), t, .6) for t in (A(2) + .2, A(2) + .75)]; P(purr(.9), A(3), .5); P(boing(), A(4, 3), .3); P(creak(.5, 110), A(6), .6); P(roar(.9), A(7) + .15, .8); P(stamp(), A(7) + .1, .8)
P(bubbles(.6), A(8) + .2, .5); P(creak(.5, 90), A(9) + .1, .8); P(thump(), A(9) + .35, .9); [P(snip(), A(10) + .15 + .2 * k, .8) for k in range(4)]; [P(tick(), A(11) + .16 * k, 1.1) for k in range(8)]; [P(baa(250 + 40 * k), A(12) + .22 * k, .4) for k in range(5)]; [P(squeak() * .3, A(13) + .2 + .3 * k, .4) for k in range(4)]; P(splash(), A(13) + .6, .4)
[P(thump(), A(14, 3) - .1 + .17 * k, 1.1) for k in range(3)]; P(creak(.4, 160), A(15), .5); P(wind(1.2), A(15), .25); P(paper_rip(.15), A(16) + .1, .5); P(growl(.4), A(18) + .1, .35); P(gag_snd(.3), A(18) + .5, .35); P(ding(), A(20, 5), .5)
[P(thump(), A(21, 5) - .05 + .2 * k, .9) for k in range(2)]; P(creak(.3, 220), A(22), .4); P(sparkle(), A(22, 4), .5); P(ya(.35, 300, 380), A(23) + .1, .2); P(crick(), F.end(25) + .02, .5); P(clank(1500), A(26, 5), .8); P(growl(.4), A(26) + .5, .25)
[P(tick(), t, 1.4) for t in np.arange(A(27), A(29), .5)]; P(flap(), A(29, 2), .4); P(sparkle(), A(29, 8), .7); P(ding(), F.end(29) - .1, .5); P(creak(.3, 180), A(31), .5); P(stamp(), A(32, 1) + .1, 1.0); P(clank(200), A(32, 1) + .1, .8); P(purr(.8), DUR - .9, .5); last(F, (46, 58, 62, 65))
F.stop(A(24), A(27)); F.stop(A(31) - .02, A(32)); F.dip(A(7), F.end(7), .7, .5); F.dip(A(11), F.end(12), .8, .6); F.dip(A(2), F.end(4), .8, .6); F.done()
