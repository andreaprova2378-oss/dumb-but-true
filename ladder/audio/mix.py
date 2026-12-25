"""Sound of "Nobody Stops a Man With a Ladder": a workman whistling on the job (F major swing, 118: walking bass, brushes, finger snaps), low and sneaky (vibes, clarinet) inside the prison, silence for the warden, a small swing band from the open cells to the gate."""
import json, os, sys, numpy as np
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); sys.path.insert(0, os.path.join(ROOT, "..", "paper"))
from sound2 import *
S, c = [], []
for w in json.load(open(os.path.join(ROOT, "voice", "words.json"))):
    c.append(w)
    if w["word"][-1] in ".!?": S.append(c); c = []
assert len(S) == 30, len(S)
A = lambda i, j=0: S[i][j]["start"]; end = lambda i: S[i][-1]["end"]; DUR = S[-1][-1]["end"] + 1.75; N = int(DUR * SR); music, sfx = np.zeros(N), np.zeros(N); P = lambda x, t, g=1.0: place(sfx, x, max(0, t), g); M = lambda x, t, g=1.0: place(music, x, max(0, t), g)
# b walking bass, k brush, n snap on 2 and 4, w whistled tune, l low clarinet tune, v vibes, r brass, d drums, s strings
WB = ((41, 45, 48, 50), (53, 50, 48, 45), (43, 46, 50, 52), (48, 46, 43, 40), (41, 43, 45, 46), (46, 50, 53, 50), (48, 46, 45, 43), (41, 48, 41, 40)); UP = ((65, 69, 72), (62, 65, 69), (62, 67, 70), (64, 67, 70), (65, 69, 72), (65, 70, 74), (64, 67, 70), (65, 69, 72))
TN = ((0, 77), (.67, 76), (1, 77), (2, 72), (4, 74), (4.67, 72), (5, 69), (6, 65), (8, 67), (8.67, 69), (9, 70), (10, 74), (11, 70), (12, 72), (12.67, 70), (13, 67), (14, 64), (16, 65), (16.67, 69), (17, 72), (18, 77), (19, 79), (20, 74), (20.67, 77), (21, 82), (22, 81), (23, 77), (24, 79), (24.67, 77), (25, 74), (26, 70), (26.67, 72), (27, 76), (28, 77), (30, 72), (30.67, 74), (31, 76))
L = [(0, A(1) - .05, "bknw"), (A(1), A(2) - .05, "b"), (A(2), end(2), "b"), (A(3), A(4) - .05, "bknw"), (A(4), A(7) - .05, "bknwd"), (A(7), A(7, 10) - .05, "bnv"), (A(8), A(10) - .05, "bnkl"), (A(10), A(11) - .05, "bs"), (A(11) + .4, A(12) - .1, "bknw"), (A(12), A(13) - .05, "bnv"), (A(14, 2), end(15), "bn"), (A(16), A(17) - .05, "bs"), (A(20), A(21) - .05, "bnv"), (A(21), A(21, 8) - .1, "bnvs"), (A(23) - .06, A(24) - .05, "bkdr"), (A(24), A(25) - .05, "bknw"), (A(25), A(26) - .05, "bnl"), (A(26), A(27) - .05, "bkdrw"), (A(27), A(28) - .05, "bnkl"), (A(28), end(28), "b"), (A(29) + .3, DUR - .5, "bknw")]
on = lambda t, k: any(a <= t < b and k in s for a, b, s in L); Q = 60 / 118
def snap(): n = int(.07 * SR); return bp(R.standard_normal(n), 1700, 3600) * np.exp(-tt(n) * 90) * 1.4
for k in range(int(DUR / Q) + 1):
    t, bar, bt = k * Q, k // 4 % 8, k % 4
    if on(t, "b"): M(string(WB[bar][bt], .5, .55, 1500), t, .95)
    if on(t, "k"): M(brush(), t, .4 if bt % 2 else .2); bt % 2 and M(brush(), t + Q * .67, .2)
    if on(t, "n") and bt % 2: M(snap(), t, .5)
    if on(t, "v") and bt % 2 == 0: [M(vibe(m + (12 if bt else 0), 1.2), t + .67 * Q * (bt // 2), .22) for m in UP[bar][:2]]
    if on(t, "r") and bt in (1, 3): [M(brass(m, .15), t + (Q * .67 if bt == 3 else 0), .2) for m in UP[bar]]
    if on(t, "d"): M(kick() if bt % 2 == 0 else snare(), t, .42 if bt % 2 == 0 else .2)
    if on(t, "s") and bt == 0: M(strn([m - 12 for m in UP[bar]], 4 * Q + .1), t, .45)
for rep in range(5):
    for b, m in TN:
        t = (rep * 32 + b) * Q
        if on(t, "w"): M(whis(m, .26), t, .5)
        if on(t, "l"): M(clar(m - 17, .3), t, .55)
[M(brass(m, .4), DUR - .45, .22) for m in (53, 60, 65, 69, 74)]; M(string(41, .6, .6, 1500), DUR - .45, 1.0)
# ---- effects
def clank(f=900): n = int(.6 * SR); t = tt(n); return sum(np.sin(2 * np.pi * f * k * t) / k for k in (1, 2.76, 5.4)) * np.exp(-t * 9) * .5
def slam(g=1.0): x = np.zeros(int(1.0 * SR)); place(x, clank(240), 0, 1.0); place(x, clank(410), .02, .7); place(x, stamp(), 0, 1.0); return x * g
def creak(d, f=140): n = int(d * SR); t = tt(n); return bp(np.sign(np.sin(2 * np.pi * np.cumsum(f * (1 + .5 * np.sin(np.pi * t / d))) / SR)), 500, 2600) * env(n, .04, .1) * .3
def zap(d): n = int(d * SR); t = tt(n); return (np.sign(np.sin(2 * np.pi * 100 * t)) * .4 + bp(R.standard_normal(n), 2000, 9000) * (np.sin(2 * np.pi * 47 * t) > 0)) * env(n, .004, .08) * .6
def hum(d): n = int(d * SR); t = tt(n); return (np.sin(2 * np.pi * 120 * t) + .4 * np.sin(2 * np.pi * 240 * t)) * env(n, .1, .2) * .25
W = lambda t, g=.5, d=.35: P(whoosh(d, 400, 2400), t - d / 2, g)
steps = lambda a, b, g=.7, s=.27: [P(step(), t, g * (1 if k % 2 else .7)) for k, t in enumerate(np.arange(a, b, s))]
def crks(a, b, g=.2): [P(crick(), t, g) for t in np.arange(a, b, .7)]
steps(0, A(0, 4)); W(.15, .6); P(boing(), .2, .35); P(clank(520), A(0, 4), .5); [P(creak(.15, 200), A(0, 4) + .28 * k, .5) for k in range(3)]; P(pop(), A(0, 4) + .44, .5)
P(creak(.6, 110), A(0, 9), .7); steps(A(0, 9), A(1)); W(A(0, 9) + .74, .6)
P(rattle(1.0), A(1), .4); [P(pop(), A(1) + d, .5) for d in (.35, .55)]; P(squeak(), A(1) + .8, .5); W(A(2) + .05, .5); P(stamp(), A(2) + .15, 1.2); P(clank(330), A(2) + .15, .6)
W(A(3) + .75, .9, .7); W(A(3) + 2.0, .8, .6); P(gasp(.35), A(3) + .6, .4); [P(thump(), A(3) + .75 + .1 * k, .45) for k in range(4)]
P(murmur(A(5, 3) - A(4), .3), A(4), .5); [P(tick(), A(4) + .09 * k, .12) for k in range(int((A(6) - A(4)) / .09))]; steps(A(4), A(5, 2), .5); [P(pop(), A(5, 3) + .11 * k, .4) for k in range(5)]; P(chomp(), A(5, 4) + .1, .4)
HD = A(6) + .72; P(crowd(HD - A(6)), A(6), .2); P(whoosh(.35, 500, 2200), HD - .3, .6); P(thump(), HD, 1.2); P(boing(), HD, .4); P(crowd(.9), HD + .05, .9)
P(scrape(.8), A(7) - .05, .7); P(creak(.8, 70), A(7), .8); P(clank(180), A(7) + .75, .7); steps(A(7, 4), A(7, 11), .6); P(sparkle(), A(7, 6), .35); BO = A(7, 13) - .01; W(BO - .08, .5); P(clank(620), BO, 1.2); P(thump(), BO, .8); P(glock(88), BO + .12, .35); P(glock(92), BO + .24, .3)
P(paper_rip(.25), A(8) + .3, .4); P(flap(), A(8) + .75, .5); P(pop(), A(8) + 1.05, .4); P(squeak(), A(9, 4) + .3, .4); P(squeak(), A(9, 4) + .9, .25)
[P(whoosh(.5, 300, 1800), A(10) + d, .8) for d in (.05, .5, 1.0, 1.4)]; P(honk(392, .3), A(10) + .4, .7); P(honk(466, .4), A(10) + 1.2, .6); P(gasp(.35), A(10) + .4, .5)
P(boing(), A(11), .3); [P(skid(.7), A(11) + d, g) for d, g in ((.12, .8), (.3, .6), (.5, .5))]; P(honk(330, .2), A(11) + 1.2, .5); P(ding(), A(11, 6), .5)
steps(A(12), A(13), .7); P(hum(A(13) - A(12)), A(12), .4); [P(beep(1250, .16), A(13) + .1 + .357 * k, .3) or P(beep(940, .16), A(13) + .28 + .357 * k, .28) for k in range(5)]; P(gasp(.35), A(13) + .1, .5); [P(beep(1250, .1), A(14) + .357 * k, .15) for k in range(5)]
[P(thump(), A(15) + .05 + .224 * k, .7) for k in range(3)]; steps(A(16), A(17), .8, .3); P(hum(A(21) - A(16)), A(16), .5)
P(whoosh(.3, 400, 2600), A(17) + .15, .8); P(growl(.6), A(17) + .2, .7); P(gasp(.45), A(17) + .35, .8); [P(squeak(), A(17) + .7 + .37 * k, .2) for k in range(4)]
P(thump(), A(18) + .1, .6); P(ding(), A(19), .4); W(A(19) + .05, .4); [P(creak(.3, 170 + 40 * (k % 2)), A(20) + .1 + .62 * k, .8) for k in range(3)]; [P(step(), A(21) + .14 * k, 1.0) for k in range(7)]
ZP = A(21, 8) + .18; P(creak(.2, 220), ZP - .22, .6); P(zap(A(22) + .1 - ZP), ZP, 1.0); P(bang(), ZP, .45); P(glock(96), ZP + .05, .3)
T20 = A(22) + .16; [P(stamp(), T20 + d, .8) or P(tick(), T20 + d, .35) for d in (.18, .42, .66)]; P(spindown(1.0), T20, .2)
C = A(23) - .06; P(buzz(), C - .1, .15); [P(clank(300 + 45 * (k % 5)), C + .055 * k, .4) for k in range(9)]; P(slam(), C + .1, .8); P(crowd(end(23) - C + .2), C + .15, .5)
crks(A(24), A(26), .22); steps(A(24), A(25), .8, .2); steps(A(25), A(27), .5, .11); P(creak(.6, 120), A(24, 8), .4); P(gasp(.4), A(25) + 1.0, .5); P(murmur(end(26) - A(26), .4), A(26), .8); P(whis(89, .12), A(26, 6), .3)
B = A(27) - .06; [P(clank(260 + 30 * (k % 3)), B + .165 * k, .4) for k in range(9)]; P(growl(.8), B + .3, .5); [P(squeak(), B + 1.45 + .15 * k, .3) for k in range(5)]; P(whoosh(.3, 1800, 400), B + 2.3, .6); P(thump(), B + 2.6, .9)
[P(clank(270), A(28) + .21 * k, .3) for k in range(6)]; P(growl(.6), A(28) + .2, .4); P(squeak(), A(28) + .3, .2)
O = A(29) - .06; P(creak(.45, 110), O + .6, .8); steps(O + .3, O + 1.7, .7); P(slam(), O + 1.8, 1.2); P(boom(.6), O + 1.8, .5); P(gasp(.4), O + 2.0, .5)
sfx += lp(R.standard_normal(N), 240) * .08
music = eq(music, [(0, 0), (3000, 0), (5000, 5), (11000, 6), (24000, 6)]); sfx = eq(sfx, [(0, 0), (3500, 0), (6000, 3), (24000, 3)])
master(ROOT, music, sfx)
