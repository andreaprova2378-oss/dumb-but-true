"""Sound of "They Parked a Car on the Roof": a sneaky heist trio (plucked bass, clarinet, vibes), D minor, 132. It tiptoes at night, stops on the balloon lie and on the dean, and comes back as a little march for the champagne."""
import json, os, sys, numpy as np
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); sys.path.insert(0, os.path.join(ROOT, "..", "paper"))
from sound2 import *
S, c = [], []
for w in json.load(open(os.path.join(ROOT, "voice", "words.json"))):
    c.append(w)
    if w["word"][-1] in ".!?": S.append(c); c = []
at = lambda i, j=0: S[i][j]["start"]; end = lambda i: S[i][-1]["end"]; DUR = S[-1][-1]["end"] + 1.5; N = int(DUR * SR); music, sfx = np.zeros(N), np.zeros(N); P = lambda x, t, g=1.0: place(sfx, x, t, g); M = lambda x, t, g=1.0: place(music, x, t, g)
# ---- score: 8 bars, swung eighths
Q = 60 / 132; CH = ((38, 45), (38, 41), (43, 38), (45, 40), (38, 45), (46, 41), (43, 45), (45, 38)); UP = ((62, 65, 69), (62, 65, 69), (62, 67, 70), (61, 64, 67), (62, 65, 69), (62, 65, 70), (62, 67, 70), (61, 64, 69))
TN = ((0, 62), (.66, 65), (1, 69), (2, 68), (2.66, 69), (3.66, 65), (4, 62), (5.66, 61), (6, 62), (8, 67), (8.66, 70), (9, 74), (10, 73), (10.66, 74), (11.66, 70), (12, 69), (13, 64), (14, 61), (16, 62), (16.66, 65), (17, 69), (18, 74), (18.66, 73), (19, 74), (20, 70), (21, 65), (22, 62), (24, 67), (24.66, 70), (25, 67), (26, 69), (26.66, 73), (27, 76), (28, 74), (29, 69), (30, 62))
A = at; L = [(.8, A(1) - .1, "bpzu"), (A(1), A(4) - .1, "bu"), (A(4), A(5) - .1, "bvz"), (A(5), A(6) - .05, "b"), (A(7), A(8) - .1, "bpu"), (A(8), A(9) - .1, "bzcu"), (A(9), A(11) - .05, "bdpzcu"), (A(11), A(12) - .15, "bdpzcrsu"), (A(12), A(14, 3), "b"), (A(15), A(16) - .1, "bv"), (A(16), A(17) - .1, "bdpzcu"), (A(17), A(17, 8) - .05, "bpzu"), (A(18), A(19) - .1, "bzcv"), (A(20), A(21) - .1, "bdpzcus"), (A(21), A(22) - .1, "bvz"), (A(22), A(26) - .1, "bdru"), (A(26), A(27) - .1, "bdpzcru"), (A(27), A(28) - .05, "bdpu"), (A(30), A(31) - .05, "bvz"), (end(31) + .1, DUR - .12, "bdpzcrsu")]
on = lambda t, k: any(a <= t < b and k in s for a, b, s in L)
for k in range(int(DUR / Q) + 1):
    t, bar, bt = k * Q, k // 4 % 8, k % 4
    if on(t, "b"): M(string(CH[bar][bt // 2] + (0 if bt % 2 == 0 else 7), .5, .6, 1500), t, .95 if bt % 2 == 0 else .55)
    if on(t, "p") and bt % 2: [M(piano(m, .3), t, .2) for m in UP[bar]]
    if on(t, "u"): M(brush(), t, .45 if k % 2 else .2); M(brush(.6), t + .66 * Q, .3)
    if on(t, "d"): M(kick(), t, .45) if bt % 2 == 0 else M(snare(), t, .2)
    if on(t, "s") and bt == 0: M(strn([m + 12 for m in UP[bar]], 4 * Q + .1), t, .42)
for rep in range(5):
    for b, m in TN:
        t = (rep * 32 + b) * Q
        if on(t, "z"): M(string(m, .42, .35, 5000), t, .55)
        if on(t, "v"): M(vibe(m + 12), t, .3)
        if on(t, "c"): M(clar(m, .26), t, .24)
        if on(t, "r"): M(brass(m - 12, .24), t, .32)
[M(brass(m, .7), 0, .28) for m in (38, 45, 50, 53, 57)]; [M(strn([38 + k, 41 + k, 45 + k], .5), at(6) + .45 * k, .4) for k in range(3)]; [M(tick(), at(12) + .23 * k, .45) for k in range(int((at(14, 3) - at(12)) / .23))]
M(snare_roll(.7), at(11) - .7, .3); [M(brass(m, .5), at(11), .3) for m in (50, 57, 62, 66, 69)]; [M(brass(m, .9), end(31) + .12, .28) for m in (50, 54, 57, 62, 66)]
# ---- effects
def creak(d=.5, f0=150): n = int(d * SR); t = tt(n); return bp(np.sign(np.sin(2 * np.pi * np.cumsum(f0 + 90 * np.sin(np.pi * t / d)) / SR)) * (R.random(n) > .3), 400, 2200) * env(n, .05, .1) * .4
def clank(g=1.0): x = np.zeros(int(.4 * SR)); place(x, ding(), 0, .35); place(x, stamp(), 0, .8); return x * g
def crank(d): n = int(d * SR); t = tt(n); return lp(R.standard_normal(n), 700) * (.4 + .6 * np.abs(np.sin(np.pi * 3.2 * t))) * env(n, .03, .08) * .9
def cork(): x = np.zeros(int(.5 * SR)); place(x, pop(), 0, 1.4); place(x, hiss(.45), .02, .5); return x
P(wind(3.4), 0, .5); P(creak(.6), 0, 1.0); P(gasp(.35), .05, .9); P(whoosh(.5, 500, 1800), .3, .6); P(clank(), .8, 1.3); P(squeak(), .85, .5); P(creak(.5, 120), 1.25, .8); P(creak(.4), at(0, 10), .7); P(squeak(), at(0, 8), .4); P(gull(), .5, .4); P(gull(), 1.7, .3)
P(murmur(1.5, 1), at(0, 10) - .1, .7); P(spindown(.5)[::-1], at(1), .35); P(ding(), at(1, 2), .6)
for i in (2, 3): P(chalk(), at(i) - .03, .5); P(chalk(), at(i) + .07, .5); P(stamp(), at(i) + .16, .9)
P(wind(1.6), at(4), .45); P(gull(), at(4) + .5, .4); P(creak(.5, 130), at(4) + .7, .5); [P(crick(), at(5) + .5 * k, .3) for k in range(2)]; P(gasp(.4), at(6), .7); P(wind(1.3), at(6), .7); P(creak(.35), at(6) + .3, .7); P(whoosh(.8, 300, 1400), at(6) + .2, .5)
co = at(7, 7) - .02; P(crank(co - at(7) + .05), at(7) - .05, .9); P(baa(), at(7) + .45, .4); P(boom(.6), co, .9); P(fwoom(.7), co, .8); P(baa(320), co + .5, .5)
hey = at(8, 7); [P(creak(.3, 130 + 20 * (k % 2)), at(8) + .05 + .42 * k, .5) for k in range(int((hey - at(8)) / .42))]; [P(step(), at(8) + .21 * k, .4) for k in range(int((hey - at(8)) / .21))]; P(skid(.25), hey - .1, .35); P(whis(81, .22), hey - .05, .5); P(whis(81, .3), hey + .22, .5); [P(whis(m, .16), hey + .75 + .18 * k, .25) for k, m in enumerate((74, 77, 81))]
[P(stamp(), at(9) + .1 + .34 * k, .7) for k in range(5)]; [P(flap(), at(9) + .2 + .5 * k, .35) for k in range(3)]; P(ding(), at(10, 3), .4); P(crowd(1.0), at(11), .6); P(sparkle(), at(11), .6); P(horn(.5), at(11), .2)
[P(pop(), at(12) + x, .5) for x in (0, .2, .32)]; [P(crick(), at(12) + .1 + .55 * k, .35) for k in range(4)]; P(wind(2.6), at(13), .7); P(tick(), at(14), .8); P(gasp(.35), at(14, 3), .7); [P(creak(.24, 140 + 25 * (k % 3)), at(15) + .28 * k, .7) for k in range(4)]
[P(creak(.35, 110), at(16) + .05 + .4 * k, .5) for k in range(3)]; [P(clank(.6), at(16) + .25 + .4 * k, .5) for k in range(3)]; P(stamp(), at(16) + 1.2, .9); P(squeak(), at(16, 8) - .2, .35); P(clank(), at(16, 10), 1.2); P(gag_snd(), at(16, 12), .4); P(creak(.5, 95), at(16, 12) + .1, .8)
P(scrape(.4), at(17), .6); P(scrape(.4), at(17) + .5, .6); P(whoosh(.25, 900, 300), at(17, 5), .7); P(thump(), at(17, 5) + .2, 1.2); P(squeak(), at(17, 5) + .25, .6); no = at(17, 9) - .04; P(pop(), no, 1.2); P(whoosh(.6, 1600, 250), no + .42, .8)
[P(step(), at(18) + .3 * k, .35) for k in range(5)]; P(murmur(1.1, 1), at(18), .5); P(creak(.5, 100), at(18) + .4, .6); P(creak(.5, 120), at(18) + 1.7, .6); P(gasp(.4), at(18, 6) + .5, .6); [P(crick(), at(18) + .7 * k, .25) for k in range(5)]
P(squeak(), at(19) + .1, .5); P(creak(.5, 110), at(19) + .5, .6); [P(whis(m, .2), at(20) + .22 * k, .3) for k, m in enumerate((69, 73, 76, 74, 69))]; [P(splash(), at(20) + .1 + .36 * k, .22) for k in range(3)]
P(whoosh(.4, 1200, 300), at(21) - .05, .6); P(thump(), at(21) + .36, 1.4); P(clank(), at(21) + .37, .8); P(meow(), at(21) + .8, .5); P(crowd(.9), at(21) + .5, .45); a = at(21, 6); [P(purr(.6), a + .1 + .75 * k, .7) for k in range(2)]
P(wail(at(23) - at(22) + .3), at(22) - .15, .55); P(skid(.35), at(22) + .55, .5); P(stamp(), at(23), .9); P(growl(.3), at(23) + .15, .4); P(stamp(), at(24), .9); P(hiss(.55), at(24) + .1, .6); P(stamp(), at(25), .9); P(paper_rip(.12), at(25) + .55, .4)
[P(tick() * 1.2, at(26) + .12 * k, .6) for k in range(17)]; P(spindown(1.9)[::-1], at(26), .35); [P(ding(), at(26) + x, .5) for x in (.7, 1.35, 2.0)]; d = (at(28) - at(27)) / 5; [(P(whoosh(.2, 400, 2000), at(27) + d * k, .4), P(clank(.5), at(27) + d * k, .5)) for k in range(4)]; P(creak(.6, 90), at(27) + .1, .6); P(gag_snd(), at(27) + d * 3 + .1, .6)
P(crash(1.5), at(28) - .08, .8); P(clank(), at(28) + .05, 1.0); [P(boing(), at(28) + .2 + .2 * k, .35) for k in range(3)]; P(rattle(.6), at(28) + .25, .4)
P(drone_ := lp(R.standard_normal(int(2.6 * SR)), 500) * env(int(2.6 * SR), .2, .3), at(29) - .05, .25); [P(tick(), at(29) + .37 * k, .5) for k in range(7)]; [P(snip(), at(29) + x, .5) for x in (.3, 1.0, 1.7)]; P(boing(), at(29, 7), .25)
[P(step(), at(30) + .17 * k, .5) for k in range(6)]; P(rattle(.9), at(30), .3); P(thump(), at(30) + 1.0, .8); [P(stamp(), at(30) + 1.18 + .12 * k, .7) for k in range(3)]; P(creak(.35), at(31) + .1, .9); P(gasp(.3), at(31) + .5, .4); cp = at(31, 4) + .25; P(cork(), cp, 1.4); P(bubbles(.9), cp + .05, .5); P(crowd(1.0), cp + .3, .6); P(meow(), DUR - .55, .45)
sfx += lp(R.standard_normal(N), 260) * .10
for a, b in ((at(19) - .12, end(19) + .1), (at(28) + .05, at(29)), (at(29), end(29) + .1)): i, j = int(a * SR), int(b * SR); music[i:j] = 0
music = eq(music, [(0, 0), (3000, 0), (5000, 5), (11000, 6), (24000, 6)]); sfx = eq(sfx, [(0, 0), (3500, 0), (6000, 3), (24000, 3)])
master(ROOT, music, sfx)
