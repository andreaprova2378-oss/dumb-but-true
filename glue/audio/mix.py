"""Sound of `glue`: our own little court dance in G mixolydian, 3/4, recorder, lute and a hand drum. War drums for the brother, ukulele and whistle with the same tune at the beach."""
import os, sys, numpy as np
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); sys.path.insert(0, os.path.join(ROOT, "..", "paper"))
from sound3 import *
F = Mix(ROOT, 1418, 29); A, P, M, W = F.A, F.P, F.M, F.W; DUR = F.DUR
CH = ((43, (59, 62, 67)), (41, (60, 65, 69)), (43, (59, 62, 67)), (38, (57, 62, 66)), (36, (60, 64, 67)), (43, (59, 62, 67)), (41, (60, 65, 69)), (43, (59, 62, 67)))
TN = ((0, 79, 2), (2, 81, 1), (3, 83, 1), (4, 81, 2), (6, 77, 3), (9, 76, 1), (10, 77, 2), (12, 79, 2), (14, 74, 1), (15, 76, 1), (16, 77, 2), (18, 74, 5), (24, 76, 2), (26, 77, 1), (27, 79, 1), (28, 81, 2), (30, 83, 3), (33, 81, 1), (34, 79, 2), (36, 77, 2), (38, 76, 1), (39, 74, 1), (40, 72, 2), (42, 74, 2), (44, 77, 1), (45, 79, 3))
E = .195; SQ = A(13) + .40; BM = A(8); lute = lambda m, d=.5: string(m, d, .45, 4600)
beat = [("b", lambda b, e: [(string(CH[b][0], .7, .55, 1700), 1.0)] if e == 0 else []), ("p", lambda b, e: [(lute(m, .3), .40) for m in CH[b][1]] if e in (2, 4) else []), ("d", lambda b, e: [(taiko(.6, 95), .6)] if e == 0 else [(taiko(.3, 150), .35)] if e in (3, 4) else []), ("j", lambda b, e: [(hat(), .35)] if e in (2, 4) else []), ("u", lambda b, e: [(pluck(m + 12, .16), .34) for m in CH[b][1]] if e in (0, 2, 3, 5) else [])]
tune = {"r": lambda m, d: (recorder(m, d), .50), "l": lambda m, d: (lute(m - 12, .5), .7), "z": lambda m, d: (pizz(m - 24, .3), .8), "w": lambda m, d: (whis(m, d), .42), "t": lambda m, d: (brass(m - 12, d), .45)}
F.band([(0, A(1), "bpdjl"), (A(4), A(7), "bpr"), (A(7), A(8) - .5, "bz"), (A(10), A(12), "bplr"), (A(12), A(13), "bpl"), (A(14), A(15) - .05, "bpdjrt"), (A(18), A(19) - .05, "bz"), (A(20), A(21) - .1, "bpdjr"), (A(24), A(26) - .1, "bpdjl"), (A(26), A(28), "buwj"), (A(28), DUR - .62, "bu")], E, beat, tune, TN, 0, 6)
for a, b in ((A(1), A(4) - .05), (A(16), A(18) - .05)):
    for k, t in enumerate(np.arange(a, b, .26)): M(taiko(1.0, 62), t, 1.0 if k % 4 in (0, 3) else .5)
    [M(brass(m, .7), a + .02 + 1.04 * k, .30) for k in range(int((b - a) / 1.04)) for m in (38, 45, 50)]
[M(brass(m, 1.0), BM, .4) for m in (38, 41, 44, 50)]; [M(taiko(1.0, 62), t, .9) for t in np.arange(A(9), A(10) - .1, .52)]; [M(brass(m, .28), A(10, 4) + x, .4) for x, ms in ((0, (67, 71, 74)), (.18, (67, 71, 74)), (.34, (71, 74, 79))) for m in ms]
[M(pizz(43 + 2 * k, .3), A(15) + .22 * k, .9) for k in range(5)]; M(strn((50, 54, 57, 60), A(19) - A(18) - .1), A(18), .16); [M(tick(), t, .5) for t in np.arange(A(19), A(20), .4)]
[M(brass(m, .5), A(i), .5) for i in (21, 22) for m in (36 + (i - 21), 43 + (i - 21), 48 + (i - 21))]; [M(tick(), t, .5) for t in np.arange(A(23), A(24), .13)]; [M(lute(m, .5), A(23) + .39 * k, .7) for k, m in enumerate((55, 53, 52, 50))]
[M(x, DUR - .58, g) for x, g in ((string(43, .6, .6, 1700), 1.0), *[(pluck(m + 12, .4), .45) for m in (59, 62, 67)], (whis(91, .4), .35))]
# ---- effects
glug = lambda d: bubbles(d) * .8; P(glug(1.4), 0, .8); P(squelch(1.2), .05, .45); P(squelch(1.1), A(0, 7), .5); P(squeak(), 1.55, .5); [P(clank(430), 1.45 + .3 * k, .4) for k in range(3)]
[P(clank(260) + 0, A(1) + .16 * k, .20) for k in range(9)]; [P(boot(), t, .7) for t in np.arange(A(1), A(3), .26)]; P(baa(200) * 0 + ya(.5, 420, 300), A(1, 3), .25); P(cheer(1.0, 6), A(2), .4); P(horn(.8), A(2) + .05, .35)
P(cheer(.9, 9), A(3), .9); [P(clank(1500 + 200 * k), A(3) + .1 + .2 * k, .5) for k in range(4)]; F.steps(A(4), A(5), .24, .7); K = A(5) + .42; W(K - .1, .6, .3, 300, 1500); P(thump(), K, 2.0); P(stamp(), K, 1.2); P(clank(200), K, .9); P(gag_snd(.25), K + .25, .5)
P(tick(), A(6) + .18, 1.6); P(clank(1900), A(6) + .18, .8); P(creak(.7, 120), A(6) + .35, .9); P(ding(), A(7, 3), .5); P(sparkle(), A(7, 4), .7); F.steps(A(7, 8), A(7, 9) + .3, .15, .7); W(A(7, 10), .8, .4, 900, 4200); P(pop() * .7, A(7, 12), .6)
P(boom(1.2), BM, 1.6); P(crash(1.0), BM, .8); P(thump(), BM, 1.6); P(wind(1.2), BM, .4); [P(boot(), t, 1.1) for t in np.arange(A(9), A(10), .30)]; [P(clank(1400), t + .1, .3) for t in np.arange(A(9), A(10), .30)]
P(ding(), A(10, 4) + .1, .7); P(sparkle(), A(10, 4) + .15, .8); P(sparkle(), A(11, 4), .9); P(squeak(), A(11) + .4, .3); P(creak(.4), A(13) + .1, .5); P(squelch(.5), SQ, 2.2); P(thump(), SQ, .8); P(gag_snd(.2), SQ + .1, .5)
P(cheer(F.end(14) - A(14) + .15, 12), A(14), 1.1); [P(squelch(.3), A(15) + .1 + .45 * k, 1.1) for k in range(3)]; [P(creak(.25, 200), A(15) + .1 + .45 * k, .7) for k in range(3)]; P(boing(), A(15, 5) + .15, .7)
[P(creak(.45, 90), A(16) + .1 + .4 * k, .9) for k in range(2)]; P(cheer(.6, 8), A(16), .4); P(squelch(.6), A(16), .5); P(ya(.8, 700, 420) * (1 + .5 * np.sin(2 * np.pi * 14 * tt(int(.8 * SR)))), A(17), .8); [P(stamp(), A(17) + .1 + .15 * k, .7) for k in range(5)]; P(creak(.6, 90), A(17), .8)
P(pop(), A(18) + .38, .8); P(boing(), A(18, 5), .5); [P(crick(), A(19) + .1 + .5 * k, .45) for k in range(3)]; P(scrape(.4), A(20, 5), .5); W(A(20, 6), .6, .35, 900, 4200); P(ding(), A(20, 8), .5); F.steps(A(20, 8), A(21) - .2, .26, .7); P(scrape(1.2), A(20, 9), .5); [P(paper_rip(.1), A(20, 12) + .2 * k, .4) for k in range(4)]
[(P(thump(), A(i) + .12, 2.0), P(stamp(), A(i) + .12, 1.2), P(paper_rip(.15), A(i) + .16, .6)) for i in (21, 22)]; [P(chalk(), t, 1.0) for t in np.arange(A(23) + .05, A(24) - .15, .11)]; [P(stamp(), t, .35) for t in np.arange(A(23) + .3, A(24) - .2, .44)]; P(snore(.7), A(23, 3), .3); P(gasp(.7), A(24) + .2, .5); P(paper_rip(.1), A(24, 4), .4); P(sparkle(), A(24, 7), .5)
RN = A(25) + .35; P(thump(), RN - .25, 1.2); P(ya(.7, 330, 420), RN, .5); P(ya(.7, 230, 300), RN + .05, .5); F.steps(RN, RN + 1.3, .08, .9); W(RN + .3, .8, .5)
P(sea(DUR - A(26), .2), A(26), .7); [P(gull(), A(26) + x, .4) for x in (.2, .8, 2.0)]; P(sparkle(), A(27, 3), .7); P(ding(), A(27, 5), .4); [P(tick(), A(28) + .26 * k, 1.0) for k in range(5)]; [P(squeak(), A(28) + .26 * k, .25) for k in range(3)]; P(ding(), DUR - .55, .8)
F.stop(SQ - .12, A(14) - .02); F.stop(BM - .4, BM); F.stop(RN - .02, A(26) - .03); F.dip(A(20, 8), F.end(20), .7, .6); F.done()
