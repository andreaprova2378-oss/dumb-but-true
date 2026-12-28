"""Sound of `plug`: our own sea shanty in D minor, 6/8, squeezebox, plucked strings and a boot on wood. It creeps at midnight, goes sweet when he smells strawberry, and stops dead on POP."""
import json, os, sys, numpy as np
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); sys.path.insert(0, os.path.join(ROOT, "..", "paper"))
from sound2 import *
S, c = [], []
for w in json.load(open(os.path.join(ROOT, "voice", "words.json"))):
    c.append(w)
    if w["word"][-1] in ".!?": S.append(c); c = []
assert len(S) == 25, len(S)
A = lambda i, j=0: S[i][j]["start"] - .06; end = lambda i: S[i][-1]["end"]; DUR = round((end(24) + 1.45) * 30) / 30; N = int(DUR * SR); music, sfx = np.zeros(N), np.zeros(N)
P = lambda x, t, g=1.0: place(sfx, x, max(0, t), g); M = lambda x, t, g=1.0: place(music, x, max(0, t), g)
# ---- instruments and effects of this film
def reed(m, d): return lp(osc(m, d, [(k, 1 / k ** .75) for k in range(1, 10)], .003, .03, .06) + osc(m + .11, d, [(k, 1 / k ** .8) for k in range(1, 8)], .003, .04, .06), 3600) * .35
def boot(): x = np.zeros(int(.3 * SR)); place(x, thump()[: int(.3 * SR)], 0, .8); place(x, step(), 0, .9); return x
def bell(f=196, d=2.4): n = int(d * SR); t = tt(n); return sum(np.sin(2 * np.pi * f * q * t) * a * np.exp(-t * k) for q, a, k in ((.5, .5, 1.1), (1, 1, 1.5), (1.19, .6, 2), (1.5, .4, 2.6), (2, .6, 3), (2.74, .35, 5), (4.1, .2, 8))) * env(n, .002, .3) * .5
def creak(d=.4, f0=170): n = int(d * SR); f = f0 + 110 * tt(n) / d; return bp(np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * (R.random(n) > .3), 500, 2400) * env(n, .05, .1) * .4
def clank(f=900): n = int(.35 * SR); t = tt(n); return sum(np.sin(2 * np.pi * f * q * t) * np.exp(-t * k) for q, k in ((1, 12), (1.47, 16), (2.09, 20), (2.9, 28))) * .3
def jet_water(d, g=1.0): n = int(d * SR); return bp(R.standard_normal(n), 700, 6500) * np.linspace(.4, 1, n) * env(n, .04, .08) * g
def sniff(d=.22): n = int(d * SR); return bp(R.standard_normal(n), 1400, 6500) * np.sin(np.linspace(0, np.pi, n)) ** 1.5
W = lambda t, g=.45, d=.3, a=400, b=2600: P(whoosh(d, a, b), t - d * .5, g); steps = lambda a, b, dt=.19, g=.6: [P(step(), t, g) for t in np.arange(a, b, dt)]
# ---- score: bar = 6 eighths of .19 s
E_ = .19; BAR = 6 * E_; CH = ((38, (62, 65, 69)), (38, (62, 65, 69)), (36, (60, 64, 67)), (38, (62, 65, 69)), (41, (60, 65, 69)), (36, (60, 64, 67)), (43, (62, 67, 70)), (45, (61, 64, 69)))
TN = ((0, 74, 2), (2, 77, 1), (3, 76, 2), (5, 74, 1), (6, 69, 3), (9, 65, 2), (11, 69, 1), (12, 72, 2), (14, 76, 1), (15, 74, 2), (17, 72, 1), (18, 74, 5), (24, 77, 2), (26, 81, 1), (27, 79, 2), (29, 77, 1), (30, 76, 2), (32, 72, 1), (33, 79, 3), (36, 82, 2), (38, 79, 1), (39, 77, 2), (41, 74, 1), (42, 73, 2), (44, 76, 1), (45, 81, 3))
CK = .0; L = [(0, A(1), "bpzrs"), (A(1), A(2), "bs"), (A(2), A(3) - .05, "bpzrs"), (A(3), A(4), "bp"), (A(4), A(5) - .1, "bpz"), (A(5), A(6) - .15, "bpzr"), (A(7), A(9) - .05, "bzs"), (A(12), A(13, 5), "bpzr"), (A(13, 5), A(14) - .1, "pz"), (A(18), A(20) - .02, "bpzrsx"), (A(21), A(22) - .05, "bpzrs"), (A(22), A(22, 13) - .1, "bpz"), (A(24), DUR - .75, "bpzr")]
on = lambda t, k: any(a <= t < b and k in s for a, b, s in L)
for k in range(int(DUR / E_)):
    t, bar, e = k * E_, k // 6 % 8, k % 6
    if on(t, "b") and e in (0, 3): M(string(CH[bar][0] + (7 if e else 0), .55, .6, 1500), t, 1.0)
    if on(t, "p") and e in (2, 5): [M(reed(m, .13), t, .20) for m in CH[bar][1]]
    if on(t, "s") and e in (0, 3): M(boot() if e == 0 else snare(), t, .55 if e == 0 else .20)
    if on(t, "x"): M(brush(), t, .45)
for rep in range(int(DUR / (48 * E_)) + 1):
    for b, m, d in TN:
        t = (rep * 48 + b) * E_
        if on(t, "z"): M(string(m - 12 if on(t, "s") and not on(t, "r") else m, .45, .35, 5200), t, .6)
        if on(t, "r"): M(reed(m, d * E_ * .92), t, .42)
[M(brass(m, .9), 0, .28) for m in (38, 45, 50, 57)]; [M(brass(m, .8), A(1), .34) for m in (38, 44, 50)] # the ship
M(strn([38, 45, 50], end(10) - A(9) + .2), A(9), .45); [M(tick(), A(9) + .24 * k, .35) for k in range(int((A(11) - A(9)) / .24))]
[M(reed(m, 1.4), A(11) + .02, .22) for m in (62, 65, 69, 72)]; [M(vibe(m, 1.3), A(11) + .12 * k, .5) for k, m in enumerate((74, 77, 81, 84, 86))]; [M(string(m, .5, .6, 1500), A(11, 4) + .3 * k, .9) for k, m in enumerate((38, 41, 37, 38))]
for k in range(int((A(17) - A(14)) / .24)): t = A(14) + .24 * k; M(tick(), t, .4 + .02 * k); k % 2 == 0 and M(string(38 + k // 4, .4, .6, 1400), t, .8)
M(strn([50, 53, 57], A(16) - A(15) + .1), A(15), .35); M(strn([51, 54, 58], A(16, 2) - A(16) + .1), A(16), .42); M(strn([52, 55, 59, 63], A(17) - A(16, 2) - .04), A(16, 2), .55)
[M(strn([38 - 2 * k, 45 - 2 * k, 50 - 2 * k], .55), A(20) + .42 * k, .5) for k in range(4)]; [M(string(m, .6, .4, 4200), A(23) + .22 * k, .6) for k, m in enumerate((62, 61, 62))]
[M(x, DUR - .72, g) for x, g in ((boot(), .8), (string(38, .7, .6, 1500), 1.0), *[(reed(m, .5), .26) for m in (62, 65, 69, 74)])]
# ---- effects
sfx += lp(R.standard_normal(N), 420) * (.55 + .45 * np.sin(2 * np.pi * .27 * tt(N))) * .16 # the sea, always
P(squeak(), .10, .8); P(creak(.35), .16, .8); P(squeak(), .42, .6); P(pop(), .80, .9); [P(paper_rip(.10), .05 + .16 * k, .25) for k in range(4)]; P(gull(), A(0, 6) + .1, .4); P(sea(1.0), A(0, 6), .5)
B = A(0, 10) + .18; P(whoosh(.2, 500, 2200), B - .2, .6); P(thump(), B, 1.7); P(stamp(), B, 1.3); P(boing(), B + .06, .5)
P(sea(2.0, .6), A(1), .7); P(wind(1.6), A(1), .4); P(flap(), A(1) + .2, .7); P(flap(), A(1) + .8, .6); [P(gull(), A(1) + x, .35) for x in (.35, .75)]; P(gag_snd(), A(1, 4) + .25, .5); P(murmur(.8, 1), A(1, 4), .4)
steps(A(2), A(2, 6), .13, .8); [P(coins(), A(2) + .1 + .42 * k, .5) for k in range(4)]; P(murmur(1.6, 1), A(2), .45); steps(A(2, 6), A(3) - .1, .12, .8); P(creak(.4), A(2, 6), .6); P(splash(), A(3) - .35, .6)
P(clank(700), A(3) + .05, .9); P(clank(520), A(3, 3) + .12, 1.0); P(ding(), A(3) + .38, .5); steps(A(4), A(4, 4), .13, .7); [P(clank(R.uniform(800, 1500)), A(4) + .09 * k, .3) for k in range(12)]; P(gasp(.35), A(4) + .15, .5); P(clank(2100), A(4, 4) + .15, .5); P(squeak(), A(4, 6) + .1, .3)
[P(stamp(), A(5) + .5 + .24 * k, .5) for k in range(3)]; P(gull(), A(5, 5), .35); [P(creak(.28, 120), A(5, 9) + .27 * k, .7) for k in range(4)]; [P(scrape(.2), A(5, 9) + .14 + .3 * k, .4) for k in range(4)]; P(pop(), A(5, 14) + .47, .8); P(stamp(), A(5, 14) + .5, .8)
P(bell(147, 2.6), A(6) + .02, 1.3); P(bell(147, 2.0), A(6) + .62, .7); [P(crick(), A(6) + .1 + .5 * k, .25) for k in range(3)]
[P(coins(), A(7) + .05 + .33 * k, .6) for k in range(3)]; [P(stamp(), A(7) + .2 + .33 * k, .7) for k in range(3)]; g = A(8) + .22; P(thump(), g, 1.4); P(stamp(), g, 1.0); [P(coins(), g + .05 + .10 * k, .9) for k in range(4)]
b = A(8, 2) + .32; P(whoosh(.3, 1800, 500), b - .3, .7); P(bell(262, 2.2), b, 1.8); P(thump(), b, 1.0); steps(A(8, 5), A(9) - .1, .16, .6); P(bubbles(1.3), A(8, 5), .7); P(clar(58, .16) * 1.0, A(8, 5) + .3, .4); P(clar(55, .24), A(8, 5) + .5, .4); P(splash(), A(8, 7) + .1, .4)
P(boot(), A(9) + .05, .9); P(boot(), A(9) + .32, .9); P(squeak(), A(9) + .46, .5); [P(sniff(), A(10) + x, 1.0) for x in (.05, .30, .52)]; P(sparkle(), A(11), .6)
q = A(11, 5) + .28; P(creak(.3), q - .3, .5); P(gag_snd(.25), q, 1.0); P(chomp(), q, 1.2); P(squeak(), q + .1, .7)
P(sea(1.2), A(12), .8); P(creak(.4), A(12), .5); [P(splash(), A(12) + .12 + .5 * k, .35) for k in range(4)]; P(scrape(.6), A(12), .3); P(sea(1.4), A(13), .6); [P(glock(93 + 2 * (k % 2), .5), A(13, 5) + .16 * k, .4) for k in range(7)]; P(hiss(1.0), A(13, 5), .10)
P(bubbles(A(17) - A(14)), A(14), .8); P(hiss(A(17) - A(14)), A(14), .16); [P(pop() * .6, t, .5) for t in np.arange(A(15), A(17), .15)]; P(creak(.4), A(15, 1), .6); P(jet_water(A(17) - A(16)), A(16), .35); P(jet_water(A(17) - A(16, 2)), A(16, 2), .7); P(gasp(.3), A(16, 2) + .1, .8); P(creak(.3, 230), A(16, 2), .7)
z = A(17); P(pop(), z, 2.2); P(bang(), z, .55); P(jet_water(.75), z + .02, 1.1); P(splash(), z + .05, 1.0); P(boing(), z + .1, .6); P(whis(86, .3), z + .15, .3)
[P(splash(), t, .6) for t in np.arange(A(18) + .2, A(19), .26)]; P(jet_water(A(20) - A(18)), A(18), .35); P(bubbles(1.2), A(18), .5); P(creak(.5, 120), A(19) + .1, .9); P(clank(240), A(19) + .5, .9); P(splash(), A(19) + .85, 1.5); P(jet_water(.8), A(19) + .8, .8); P(murmur(1.6, 1), A(19), .35)
x = sum(spindown(1.3) for _ in (0,)); P(x, A(20) - .02, .30); P(bubbles(1.0), A(20), 1.3); P(boom(1.0), A(20), .6); P(bell(131, 1.2), A(20) + .15, .5); [P(splash(), A(20, 5) + .16 * k, .6) for k in range(5)]; P(gag_snd(), A(20, 5) + .1, .4)
P(gull(), A(21) + .1, .4); P(gull(), A(21) + .6, .3); [P(creak(.35, 120), A(21, 3) + .42 * k, .8) for k in range(3)]; u = A(21, 7); P(splash(), u + .1, 1.2); P(sea(1.4, .7), u, .9); [P(coins(), u + .3 + .22 * k, .8) for k in range(3)]; P(sparkle(), u + .45, .6); P(crowd(1.4), u + .1, .7); P(bell(262, 1.0), u + .7, .4)
[P(boot(), A(22) + .06 + .14 * k + .3, 1.0) for k in range(4)]; [P(whis(m, .13), A(22, 2) + .16 * k, .35) for k, m in enumerate((86, 88, 89, 86))]; [P(pop() * .5, A(22, 6) + .22 * k, .6) for k in range(6)]; P(squeak(), A(22, 6) + .5, .3); P(sparkle(), A(22, 16), .7); P(ding(), A(22, 16) + .2, .5)
[P(sniff(.2), A(23) + y, .8) for y in (.02, .26)]; e = A(24, 3); [P(coins()[: int(.16 * SR)], A(24) + .3 * k, .7) for k in range(3)]; P(squeak(), e - .25, .7); P(pop(), e + .06, 1.5); P(thump(), e + .06, .8); P(ding(), e + .5, .5); P(coins(), e + .75, .7)
i, j = int((A(17) - .02) * SR), int((A(18) - .04) * SR); music[i:j] = 0; f = int(.04 * SR); music[-f:] *= np.linspace(1, 0, f); sfx[-f:] *= np.linspace(1, 0, f)
music = eq(music, [(0, 0), (3000, 0), (5000, 4), (11000, 5), (24000, 5)]); sfx = eq(sfx, [(0, 0), (3500, 0), (6000, 2), (24000, 2)])
for a, b, gm, gs in ((A(9), end(11), .6, .45), (A(16), end(16), .6, .5), (A(23), end(24), .5, .4)): # the voice was covered here (speech recogniser test, 28/12)
    ramp = np.interp(np.arange(N) / SR, [a - .05, a, b, b + .05], [0, 1, 1, 0]); music *= 1 - (1 - gm) * ramp; sfx *= 1 - (1 - gs) * ramp
master(ROOT, music, sfx); print("DUR", DUR)
