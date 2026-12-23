"""Sound of "The Empty Window". The music does what the story does: one instrument looks up, then another joins, then everybody. Total silence when the chief looks inside and before the cat."""
import json, os, sys, numpy as np
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); sys.path.insert(0, os.path.join(ROOT, "..", "paper"))
from sound import *
S, c = [], []
for w in json.load(open(os.path.join(ROOT, "voice", "words.json"))):
    c.append(w)
    if w["word"][-1] in ".!?": S.append(c); c = []
at = lambda i, j=0: S[i][j]["start"]; end = lambda i: S[i][-1]["end"]; DUR = S[-1][-1]["end"] + 1.55; R = np.random.default_rng(7); N = int(DUR * SR); music, sfx = np.zeros(N), np.zeros(N); P = lambda x, t, g=1.0: place(sfx, x, t, g); M = lambda x, t, g=1.0: place(music, x, t, g)
# ---- more instruments
def osc(m, d, H, vib=0.004, a=.02, r=.08): n = int(d * SR); t = tt(n); f = m2f(m); ph = 2 * np.pi * f * (t + vib / 5.5 * np.sin(2 * np.pi * 5.5 * t) / (2 * np.pi) * np.minimum(1, t * 4)); return sum(k_ * np.sin(k * ph) for k, k_ in H) * env(n, a, r)
def clar(m, d): return lp(osc(m, d, ((1, 1), (3, .42), (5, .2), (7, .08), (2, .05)), .006, .025, .06), 3800) * .5
def brass(m, d): x = osc(m, d, [(k, 1 / k ** .85) for k in range(1, 12)], .003, .03, .09); n = len(x); b = np.minimum(1, tt(n) * 14)[:]; return (lp(x, 1100) * (1 - b * .6) + lp(x, 3600) * b * .7) * .42
def whis(m, d): n = int(d * SR); t = tt(n); f = m2f(m); return (np.sin(2 * np.pi * f * t + .35 * np.sin(2 * np.pi * 5.8 * t) * np.minimum(1, t * 5)) + .05 * bp(R.standard_normal(n), f * .9, f * 1.1)) * env(n, .03, .06) * .5
def vibe(m, d=1.4): n = int(d * SR); t = tt(n); f = m2f(m); return (np.sin(2 * np.pi * f * t) * np.exp(-t * 2.4) + .3 * np.sin(2 * np.pi * 4 * f * t) * np.exp(-t * 9)) * (1 + .25 * np.sin(2 * np.pi * 5 * t)) * env(n, .003, .2) * .5
def strn(ms, d): n = int(d * SR); return sum(osc(m, d, [(k, 1 / k) for k in range(1, 9)], .006, min(.25, d / 3), min(.3, d / 3)) for m in ms) / len(ms) * .5
# ---- score: 8 bars in C minor, swung, 112
Q = 60 / 112; CH = ((36, 43, 39, 43), (43, 38, 35, 38), (36, 39, 43, 45), (46, 43, 40, 36), (41, 44, 48, 44), (43, 39, 36, 39), (38, 42, 45, 48), (43, 47, 50, 47)); UPB = ((60, 63, 67), (59, 62, 65), (60, 63, 67), (58, 64, 67), (60, 65, 68), (60, 63, 67), (60, 66, 69), (59, 65, 67))
TN = ((0, 72), (.67, 75), (1, 79), (2, 78), (2.67, 79), (3, 75), (4, 77), (4.67, 74), (5, 71), (6, 67), (7, 68), (7.67, 71), (8, 72), (8.67, 75), (9, 79), (10, 84), (10.67, 82), (11, 79), (12, 82), (12.67, 79), (13, 76), (14, 72), (15, 73), (16, 77), (16.67, 80), (17, 84), (18, 83), (18.67, 84), (19, 80), (20, 79), (20.67, 75), (21, 72), (22, 70), (23, 72), (24, 74), (24.67, 78), (25, 81), (26, 84), (26.67, 81), (27, 78), (28, 79), (29, 83), (30, 86), (31, 79))
L = [] # (from, to, instruments): b bass, u brushes, p piano on the off beat, z plucked tune, c clarinet a sixth below, w whistle, r brass, d drum, s strings
add = lambda a, b, k: L.append((a, b, k)); A = at
add(0, A(1) - .15, "bupzcd"); add(A(1), A(3) - .05, "b"); add(A(3), A(4) - .05, "bz"); add(A(4), A(5) - .05, "bzu"); add(A(5), A(5, 6) - .1, "bzuc"); add(A(6), A(6, 5), "bzucpd"); add(A(7), A(10, 3) - .15, "bu"); add(A(10, 3), A(11) - .06, "bupzrd"); add(A(11), A(12) - .05, "bupzcd"); add(A(12), A(13) - .05, "bw"); add(A(14), A(14, 14) - .1, "bdu"); add(A(14, 14), A(15) - .05, "bz"); add(A(15), A(16) - .1, "bupzrd"); add(A(18), A(20) - .05, "bup"); add(A(20), A(22, 12) - .1, "bup"); add(A(22, 12), A(23) - .08, "bupzc"); add(A(23), A(24) - .08, "bpz"); add(A(24), A(25) - .1, "bupzcsd")
on = lambda t, k: any(a <= t < b and k in s for a, b, s in L)
for k in range(int(DUR / Q) + 1):
    t, bar, bt = k * Q, k // 4 % 8, k % 4
    if on(t, "b"): M(string(CH[bar][bt], .6, .6, 1500), t, .95)
    if on(t, "u"): M(brush(), t, .5 if k % 2 else .22); M(brush(.6), t + .67 * Q, .3)
    if on(t, "p") and k % 2: [M(piano(m, .45), t, .2) for m in UPB[bar]]
    if on(t, "d"): M(kick(), t, .5) if bt % 2 == 0 else M(snare(), t, .22)
    if on(t, "s") and bt == 0: M(strn([m + 12 for m in UPB[bar]], 4 * Q + .15), t, .55)
for rep in range(int(DUR / (32 * Q)) + 1):
    for b, m in TN:
        t = (rep * 32 + b) * Q
        if on(t, "z"): M(string(m, .5, .35, 5200), t, .55)
        if on(t, "c"): M(clar(m - 9 if m % 12 in (0, 3, 7, 8) else m - 8, .3), t, .28)
        if on(t, "w"): M(whis(m + 12, .3), t, .34)
        if on(t, "r"): M(brass(m - 12, .28), t, .34)
# hero chord for the ladder man, fanfare for the star, tension under the climb, pops that build a chord on the board
[M(brass(m, 1.1), at(5, 7) - .05, .32) for m in (48, 55, 60, 64, 67, 72)]; [M(brass(m, .16), at(5, 7) - .3 + .1 * k, .3) for k, m in enumerate((60, 60))]; [M(brass(m, .5), at(10, 4) - .12, .3) for m in (55, 60, 64, 67)]
a, b = at(16), at(16, 14) - .1; [M(strn([48 + k, 55 + k, 60 + k], .52), a + k * .5, .25 + .06 * k) for k in range(int((b - a) / .5))]; [M(kick(), a + .5 * k, .5) for k in range(int((b - a) / .5))]; n = int((b - a) * SR); M(np.pad(snare_roll(1.6), (0, 0)) * np.linspace(.2, 1, int(1.6 * SR))[: len(snare_roll(1.6))], b - 1.6, .5)
[M(vibe(m, 1.8), at(17, 2) + .05 * k, .5) for k, m in enumerate((48, 55, 59, 63, 66))]; [M(vibe(m, 1.2), at(17, 6) + .06 * k, .4) for k, m in enumerate((67, 71, 74))]
T22 = at(22) - .1; FT = lambda i: T22 + .28 + .325 * np.log2(i + 1); SC = (60, 63, 67, 72, 75, 79, 84, 87, 91); BIG = [k for k in range(9) if FT(2 ** k - 1) < at(22, 12) - .2] # 1, 2, 4, 8, 16 faces: every doubling adds a note on top of the others
[M(vibe(m, 1.0), FT(2 ** k - 1) + .012 * q, .6 / (1 + .22 * q)) for k in BIG for q, m in enumerate(SC[k::-1][:4])]; [P(pop(), FT(i), .75 / (1 + .10 * i)) for i in range(48) if FT(i) < at(22, 12) - .15]
[M(clar(m, d), at(25) + x, .3) for x, m, d in ((0, 60, .3), (.55, 63, .3), (1.1, 62, .5), (1.9, 60, .3), (2.45, 66, .7))]
# ---- effects
def skid(d=.8): n = int(d * SR); t = tt(n); return (bp(R.standard_normal(n), 900, 3200) * .5 + .4 * np.sin(2 * np.pi * np.cumsum(1250 - 420 * t / d + 60 * np.sin(2 * np.pi * 31 * t)) / SR)) * env(n, .02, .2)
def honk(f=392, d=.3): n = int(d * SR); t = tt(n); return lp(sum(np.sign(np.sin(2 * np.pi * f * k * t)) for k in (1, 1.26)), 2400) * env(n, .01, .05) * .35
def meow(): n = int(.52 * SR); t = tt(n); u = t / t[-1]; f = 560 + 330 * np.sin(np.pi * u ** .6) - 190 * u; ph = 2 * np.pi * np.cumsum(f) / SR; x = sum(np.sin(k * ph) / k ** .8 for k in range(1, 9)); return (bp(x, 700, 1500) * (1 - u) + bp(x, 1500, 3400) * np.sin(np.pi * u) + .5 * bp(x, 500, 1000) * u) * env(n, .05, .16) * .8
def purr(d): n = int(d * SR); t = tt(n); return bp(R.standard_normal(n), 90, 700) * np.abs(np.sin(2 * np.pi * 12.5 * t)) ** 1.5 * env(n, .08, .12)
def baa(f=290): n = int(.5 * SR); t = tt(n); ph = 2 * np.pi * np.cumsum(f * (1 + .05 * np.sin(2 * np.pi * 9 * t))) / SR; x = sum(np.sin(k * ph) / k ** .6 for k in range(1, 12)); return bp(x, 700, 2200) * (.6 + .4 * np.sin(2 * np.pi * 13 * t)) * env(n, .04, .12) * .5
def wail(d): n = int(d * SR); t = tt(n); f = 820 + 380 * np.sin(2 * np.pi * 1.35 * t); return lp(np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)), 2600) * env(n, .05, .4) * .3
def truck(d=.75): n = int(d * SR); t = tt(n); return lp(sum(np.sign(np.sin(2 * np.pi * f * t)) for f in (174, 220, 261)), 1500) * env(n, .02, .1) * .3
def flap(): n = int(.5 * SR); t = tt(n); return bp(R.standard_normal(n), 500, 3000) * np.abs(np.sin(2 * np.pi * 9 * t)) ** 3 * env(n, .01, .2)
def fwoom(d=.5): n = int(d * SR); return lp(R.standard_normal(n), 900) * np.sin(np.linspace(0, np.pi, n)) ** 1.5
def crick(): n = int(.5 * SR); t = tt(n); return np.sin(2 * np.pi * 4300 * t) * (np.sin(2 * np.pi * 28 * t) > .2) * ((t % .17) < .1) * env(n, .01, .05) * .3
def rattle(d): n = int(d * SR); x = np.zeros(n); [place(x, tick() * .8, k / 17, .8 if k % 2 else .5) for k in range(int(d * 17))]; return x + bp(R.standard_normal(n), 300, 900) * .05
def chalk(): n = int(.09 * SR); return bp(R.standard_normal(n), 2200, 7500) * env(n, .008, .05)
def boing(): n = int(.34 * SR); t = tt(n); return np.sin(2 * np.pi * np.cumsum(240 + 420 * np.minimum(1, t * 5) + 26 * np.sin(2 * np.pi * 17 * t)) / SR) * np.exp(-t * 8) * .7
def step(): n = int(.09 * SR); return lp(R.standard_normal(n), 1500) * np.exp(-tt(n) * 60)
def gasp(d=.55): n = int(d * SR); return bp(R.standard_normal(n), 900, 3800) * np.linspace(.1, 1, n) ** 1.6 * env(n, .1, .05)
def murmur(d, g): return crowd(d) * g
H2 = at(0, 8) - .08; [P(step(), x, .8) for x in (.0, .14)]; P(skid(.62), 0, 1.0); P(thump(), .27, .45); P(honk(392), .5, .5); P(honk(330, .45), .85, .45); P(whoosh(.4, 400, 2600), at(0, 4) - .1, .7); P(whoosh(.8, 300, 3400), H2 - .1, .8); [P(pop(), H2 + .12 + .05 * k, .5) for k in range(18)]; P(murmur(1.9, 1), H2 + .2, .6); [P(honk(300 + 40 * k, .2), H2 + .4 + .27 * k, .28) for k in range(4)]
f = at(2, 1) - .05; P(whoosh(.35, 600, 2000), at(1) - .1, .4); [P(stamp(), at(2, j) - .04, 1.1) for j in (1, 3, 7)]; P(flap(), at(2, 3) + .06, .9); P(whoosh(.3, 500, 2400), at(3) - .2, .4)
P(squeak(), at(3, 7) + .1, .3); P(gasp(.3), at(3, 9) + .0, .7); P(whoosh(.5, 700, 3800), at(3, 9) + .05, .7); [P(paper_rip(.12), at(3, 9) + .12 + .07 * k, .3) for k in range(7)]; [P(step(), at(4) - .1 + .14 * k, .6) for k in range(3)]; [P(paper_rip(.1), at(4, 1) + .25 + .08 * k, .25) for k in range(3)]
[P(step(), at(5) + .16 * k, .6) for k in range(4)]; P(thump(), at(5) + .52, 1.0); P(ding(), at(5) + .53, .5); P(sparkle(), at(5, 7), .8); P(sparkle(), at(5, 9), .5)
P(murmur(1.1, 1), at(6), .5); [P(crick(), at(6, 6) + .1 + .55 * k, .5) for k in range(2)]; P(pop(), at(8) - .1, .9); P(pop(), at(9, 1) - .1, .9); P(pop(), at(10) - .02, .9); P(whoosh(.35, 500, 3000), at(10, 3) - .25, .8)
[P(tick() * 1.6, at(10, 3) + .13 * k + .05 * R.random(), .7) for k in range(12)]; P(fwoom(1.4), at(10, 4), .9); P(murmur(1.6, 1), at(10, 3), .7)
T11 = at(11) - .1; P(coins(), T11 + .45, .6); P(ding(), T11 + .7, .6); P(ding(), T11 + 1.3, .6); P(coins(), T11 + 1.35, .6); P(stamp(), at(11, 5) - .1, 1.2); P(murmur(2, 1), T11, .4); P(chomp(), at(12, 2), .35); P(chomp(), at(12, 7), .35); [P(step(), t, .7) for t in np.arange(at(12), end(12) + .2, .31)]; P(crick(), at(13) + .25, .7); [P(tick() * .9, end(12) + .22 + .42 * k + .07 * q, .5) for k in range(3) for q in (0, 1)]
P(lp(wail(1.35), 900), at(14) - 1.35, .20); P(wail(1.7), at(14) - .1, .55); P(skid(.5), at(14) + .1, .8); P(buzz(), at(14, 8), .22); P(murmur(1.4, 1), at(14, 9), .4); P(whoosh(.3, 400, 1600), at(14, 14), .35); [P(squeak(), at(14, 14) + x, .28) for x in (.1, .55, .85)]
T15b = at(15, 7) - .12; P(whoosh(.8, 300, 2600), at(15) + .35, .7); [P(squeak(), at(15, 1) + .22 * k, .3) for k in range(5)]; P(truck(.8), T15b, .9); P(skid(.6), T15b + .3, .8); P(hiss(.7), T15b + .75, .45); P(wail(1.2), T15b, .28); [P(tick() * 1.4, T15b + .85 + .06 * k, .5) for k in range(9)]
P(gasp(), at(16) - .05, .55); P(wind(1.3), at(16, 6), .5); [P(thump(), at(16, 6) + .17 * k, .4) for k in range(7)]; [P(squeak(), at(16, 11) - .05 + .19 * k, .6) for k in range(4)]; P(rattle(end(17) - at(17, 2) + .1), at(17, 2) - .05, .55); P(thump(), at(17, 2) - .02, 1.0)
P(paper_rip(.15), at(18, 3) + .05, .3); P(ding(), at(18, 3) + .1, .4); P(paper_rip(.12), at(19, 1), .25); P(coins(), at(19, 3) + .05, .6); [P(chalk(), at(20) + .02 + .062 * k, .55) for k in range(12)]; P(scrape(.2), at(20) + .75, .3); P(whoosh(.35, 400, 1800), at(21) - .1, .4); P(honk(392, .25), at(21) + .35, .4); P(honk(330, .4), at(21) + .7, .35); [P(step(), at(21) + .2 * k, .5) for k in range(9)]; P(murmur(1.3, 1), at(22, 7), .4)
TS = at(22, 12) - .1; P(whoosh(.3, 500, 2600), TS - .15, .5); [P(boing(), TS + .12 + .52 * k, .6) for k in range(5)]; P(baa(), TS + .3, .7); P(baa(250), TS + 1.55, .6); P(pop(), at(22, 17) - .06, 1.0)
P(bang(), at(23, 4) - .02, .22); P(thump(), at(23, 4) - .02, .6); P(tick() * 1.5, at(23, 4) + .24, 1.0); [P(tick() * 1.3, at(23, 5) + .09 * k, .9) for k in range(4)]; P(stamp(), at(23, 7) - .02, .6); [P(step(), at(23, 7) + .2 + .2 * k, .7) for k in range(3)]; P(murmur(4.2, 1), at(24) - .15, .5); [P(tick(), at(25) + .5 * k, .7) for k in range(7)]
P(whoosh(.2, 500, 1500), at(26, 2) - .1, .35); CAT = end(26) + .04; P(meow(), CAT + .34, 1.5); P(lp(meow(), 1800), end(2) + .02, .42); P(ding(), CAT, .5); [M(string(m, 1.45, .3, 5200), CAT + .04 * k, .6) for k, m in enumerate((48, 55, 60, 64, 67, 72))]; P(purr(.72), CAT + .80, .8)
bed = lp(R.standard_normal(N), 260); g = np.interp(tt(N), [0, at(16, 14) - .1, at(16, 14), at(23, 5) - .2, at(23, 5), at(26) - .1, at(26), DUR], [1, 1, .1, .1, .7, .7, .15, .15]); sfx += bed * .12 * g
for a, b in ((at(16, 14) - .02, at(17, 2) - .08), (at(26) - .12, CAT)): i, j = int(a * SR), int(b * SR); music[i:j] = 0
music = eq(music, [(0, 0), (3000, 0), (5000, 5), (11000, 6), (24000, 6)]); sfx = eq(sfx, [(0, 0), (3500, 0), (6000, 3), (24000, 3)]) # the bed carries the sparkle, the voice stays soft
master(ROOT, music, sfx)
