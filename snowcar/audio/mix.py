"""Sound of `snowcar`: a sneaky swinging walk in E minor for the old lady (vibraphone, brushes), a pushy brass riff for his car; the crack is heard alone."""
import os, sys, numpy as np
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); sys.path.insert(0, os.path.join(ROOT, "..", "paper"))
from sound4 import *
F = Mix(ROOT, float(sys.argv[1]) * 30, 32); A, P, M, W = F.A, F.P, F.M, F.W; DUR = F.DUR   # argument = seconds of the film
CH = ((40, (59, 64, 67)), (40, (59, 64, 67)), (45, (57, 60, 64)), (40, (59, 64, 67)), (36, (60, 64, 67)), (45, (57, 60, 64)), (47, (57, 63, 66)), (40, (59, 64, 67)))
TU = ((0, 76, 1), (1, 79, 1), (2, 83, 2), (4, 82, 1), (5, 83, 1), (6, 79, 2), (8, 76, 1), (9, 79, 1), (10, 78, 2), (12, 76, 4), (16, 81, 1), (17, 84, 1), (18, 83, 2), (20, 81, 2), (22, 78, 2), (24, 79, 3), (27, 78, 1), (28, 76, 4), (32, 79, 1), (33, 83, 1), (34, 88, 2), (36, 86, 2), (38, 84, 2), (40, 83, 2), (42, 81, 2), (44, 79, 2), (46, 76, 2), (48, 75, 2), (50, 78, 1), (51, 81, 1), (52, 83, 2), (54, 78, 2), (56, 76, 5))
G = dict(swing=.32, low="bass", mid="piano")
song(F, CH, TU, .175, [(0, A(3) - .05, "bpdM"), (A(3), A(4) - .05, "bhv"), (A(4), A(5) - .05, "bpdM"), (A(5), A(6) - .05, "bhv"), (A(6), A(7) - .05, "bpdM"), (A(7), A(9) - .05, "bhvg"), (A(11), A(15) - .05, "bphz"), (A(15), A(16) - .03, "bpdM"), (A(20), A(22) - .05, "bpdMg"), (A(27), A(31) - .05, "bhv"), (A(31), DUR - .85, "bpdhvg")], **G)
M(snare_roll(A(19) - A(16)), A(16), .35); M(strn((52, 59, 63), A(19) - A(16)), A(16), .4); M(strn((52, 58, 64), A(27) - A(23)), A(23), .30)
P(engine(A(3), 70, 78), 0, .55); P(thump(), A(0, 5), 1.0); P(crash(.5), A(0, 5), .35); P(thump(), A(0, 9), .8); P(fwoom(.4), A(0, 9), .9); P(honk(440, .16), A(2, 2), .7); P(honk(440, .24), A(2, 2) + .25, .7)
[P(boot(), t, .4) for t in np.arange(A(3) + .1, A(4) - .2, .28)]; P(engine(1.0, 80, 70), A(4), .5); P(fwoom(.4), A(4, 1), 1.0); P(thump(), A(4, 1), .9); [P(clank(700), A(5) + .15 + .22 * k, .4) for k in range(3)]; P(crash(.5), A(6, 1), .35); P(engine(.9, 80, 74), A(6), .5); P(honk(440, .14), A(6, 4), .5)
P(rumble(2.0), A(7) + .3, .35); P(wind(A(9) - A(7)), A(7), .35); [P(squeak() * .3, t, .18) for t in np.arange(A(8) + .2, A(9) - .4, .5)]; P(clank(900), A(8, 6), .5); P(clank(1300), A(8, 10), .5)
P(engine(1.0, 60, 44), A(9), .45); P(skid(.35), A(10) + .1, .35); [P(boot(), t, .5) for t in np.arange(A(13), A(13, 5), .27)]; [P(pop(), A(13, 9) + .18 * k, .4) for k in range(2)]; P(laugh(.7, 1), A(15) + .1, .45); P(engine(.9, 50, 62), A(15, 2), .5)
P(engine(A(19) - A(15, 7) + .1, 60, 150), A(15, 7), .9); P(skid(.5), A(15, 7), .35); [P(tick(), A(i), 1.5) for i in (16, 17, 18)]
P(boom(1.0), A(19) + .22, .8); P(crash(1.0), A(19) + .22, .4); [P(fwoom(.3), A(20) + .2 * k, .6) for k in range(4)]; P(laugh(.7, 1), A(21) + .3, .4); P(honk(440, .14), A(21, 2), .5)
P(crick(), A(22, 5), .3); [P(clank(2300 + 260 * k), A(22, 6) + .13 * k, .35) for k in range(3)]; P(creak(.5, 300), F.end(22) - .05, .8); P(wind(3.2), A(23), .35); P(creak(.5, 220), A(24) + .3, .6); [P(clank(2000 + 300 * k), A(25) + .2 * k, .30) for k in range(5)]; P(creak(.7, 130), A(26), .9)
P(splash(), A(27) + .05, .8); P(bubbles(1.9), A(27) + .1, .7); P(honk(330, .35), A(28, 5) - .05, .75); P(bubbles(.6), A(28, 5) + .3, .7); P(ding(), A(29, 4) + .1, .5); P(chirp(), A(30) + .3, .35); P(chirp(2900, 2), A(30) + .9, .3)
P(honk(523, .13), A(31, 3), .5); P(honk(523, .2), A(31, 3) + .2, .5); P(honk(523, .2), DUR - .55, .55); last(F, (40, 59, 64, 67))
F.stop(A(9) - .02, A(11)); F.stop(A(22) - .02, A(23)); F.dip(A(0), F.end(0), .75, .55); F.dip(A(15), F.end(15), .7, .55); F.dip(A(16), F.end(18), .8, .5); F.dip(A(8), F.end(8), .8, .7); F.done()
