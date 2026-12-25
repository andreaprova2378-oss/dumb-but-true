"""Sound of `whistle`. Our own music in A minor, the same seven notes as the whistle of the legend (do re mi fa up, then down to sol la si): a plucked harp in 6/8 with maracas (the plains) for the clever man, low brass, drums and cowbells for Krampus. The whistle is loud when he is far and thin when he is near; "Tonight" has no whistle and no music at all."""
import json, os, sys, numpy as np
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); sys.path.insert(0, os.path.join(ROOT, "..", "paper"))
from sound2 import *
from scipy.signal import fftconvolve as conv
S, c = [], []
for w in json.load(open(os.path.join(ROOT, "voice", "words.json"))):
    c.append(w)
    if w["word"][-1] in ".!?": S.append(c); c = []
assert len(S) == 28, len(S)
A = lambda i, j=0: S[i][j]["start"]; T = lambda i, j=0: A(i, j) - .06; end = lambda i: S[i][-1]["end"]; DUR = round((end(27) + 1.5) * 30) / 30; N = int(DUR * SR); music, sfx, wst = np.zeros(N), np.zeros(N), np.zeros(N); P = lambda x, t, g=1.0: place(sfx, x, max(0, t), g); M = lambda x, t, g=1.0: place(music, x, max(0, t), g)
# ---- the monsters
_n = int(1.7 * SR); IR = R.standard_normal(_n) * np.exp(-tt(_n) * 3.4); IR = bp(IR, 300, 5200); IR /= np.sqrt((IR ** 2).sum())
def wet(x, k): y = np.concatenate([x, np.zeros(_n)]); return y * (1 - k * .5) + conv(y, IR)[: len(y)] * k
def silbo(d=2.2, near=False, rep=1): # 84 86 88 89 | 79 81 83, gliding, with breath
    m = np.array([84, 86, 88, 89, 79, 81, 83, 83] * rep, float); L = np.array([1, 1, 1, 2.2, 1, 1, 2.4, .3] * rep); L = np.cumsum(L / L.sum() * d); n = int(d * SR); t = tt(n); i = np.minimum(np.searchsorted(L, t, "right"), len(m) - 1); tgt = m[i]; k = int(.045 * SR); f = np.convolve(np.concatenate([np.full(k, tgt[0]), tgt, np.full(k, tgt[-1])]), np.ones(k) / k, "same")[k:-k]
    f = m2f(f + .22 * np.sin(2 * np.pi * 5.2 * t) * np.minimum(1, t * 2)); ph = 2 * np.pi * np.cumsum(f) / SR; gate = np.convolve(np.concatenate([[1], (np.diff(i) == 0).astype(float)]), np.ones(int(.02 * SR)) / int(.02 * SR), "same") ** 2
    x = (np.sin(ph) + .10 * np.sin(2 * ph) + .03 * np.sin(3 * ph)) * (.45 + .55 * gate) * env(n, .05, .18); air_ = bp(R.standard_normal(n), 1500, 4200) * env(n, .05, .2)
    return wet(x * .5 + air_ * (.10 if near else .02), .25 if near else .95)
def bones(n=7, dt=.07): x = np.zeros(int((n * dt + .3) * SR)); [place(x, sum(np.sin(2 * np.pi * f * q * tt(int(.09 * SR))) * g for q, g in ((1, 1), (2.76, .5), (5.2, .25))) * np.exp(-tt(int(.09 * SR)) * 70), k * dt * R.uniform(.7, 1.3), R.uniform(.5, 1)) for k in range(n) for f in (R.uniform(620, 1250),)]; return x * .4
def cowb(f=520, d=.7): n = int(d * SR); t = tt(n); return bp(sum(np.sign(np.sin(2 * np.pi * f * q * t)) for q in (1, 1.51)), 400, 4200) * np.exp(-t * 7) * .28 + sum(np.sin(2 * np.pi * f * q * t) * g for q, g in ((2.1, .3), (3.4, .2), (5.1, .12))) * np.exp(-t * 9) * .4
def bells(d, dt=.11): x = np.zeros(int((d + .8) * SR)); [place(x, cowb([430, 520, 610, 700][k % 4]), k * dt * R.uniform(.85, 1.15), R.uniform(.5, 1)) for k in range(int(d / dt))]; return x
def chainr(d=.7): x = np.zeros(int((d + .2) * SR)); [place(x, sum(np.sin(2 * np.pi * f * q * tt(int(.12 * SR))) for q in (1, 1.47, 2.09, 2.9)) * np.exp(-tt(int(.12 * SR)) * R.uniform(30, 60)), t, R.uniform(.15, .5)) for t in np.sort(R.uniform(0, d, int(d * 34))) for f in (R.uniform(1500, 3400),)]; return x * .5 + np.pad(bp(R.standard_normal(int(d * SR)), 500, 1800) * env(int(d * SR), .05, .1) * .12, (0, len(x) - int(d * SR)))
def roar(d=1.1, f0=78, f1=52): n = int(d * SR); t = tt(n); f = np.linspace(f0, f1, n) * (1 + .06 * np.sin(2 * np.pi * 27 * t)) * (1 + .02 * np.cumsum(R.standard_normal(n)) / np.sqrt(np.arange(1, n + 1))); ph = 2 * np.pi * np.cumsum(f) / SR; x = sum(np.sin(k * ph) / k ** .7 for k in range(1, 16)); x = np.tanh(x * (1 + .5 * np.sin(2 * np.pi * 27 * t)) * 1.2) + R.standard_normal(n) * .25; return (bp(x, 60, 320) * .9 + bp(x, 420, 900) * .8 + bp(x, 1000, 1900) * .35) * env(n, .06, .35)
def hoof(): n = int(.12 * SR); return bp(R.standard_normal(n), 700, 2600) * np.exp(-tt(n) * 55) * .9
def cry(d=.5): n = int(d * SR); t = tt(n); f = 430 + 170 * np.sin(np.pi * t / d) + 14 * np.sin(2 * np.pi * 7 * t); ph = 2 * np.pi * np.cumsum(f) / SR; x = sum(np.sin(k * ph) / k ** .7 for k in range(1, 10)); return (bp(x, 800, 1500) + .7 * bp(x, 2400, 3600)) * env(n, .05, .12) * .4
def slurp(d=.32): n = int(d * SR); t = tt(n); x = R.standard_normal(n); y = np.zeros(n); [np.add.at(y, slice(None), bp(x, 500 * q, 760 * q) * np.exp(-((t / d - (q - 1) / 2.2) / .22) ** 2)) for q in (1, 1.5, 2, 2.6, 3.2)]; return y * (1 + .6 * np.sin(2 * np.pi * 38 * t)) * env(n, .02, .06) * 1.3
def roll_(d): n = int(d * SR); t = tt(n); return bp(R.standard_normal(n), 900, 3400) * (.5 + .5 * np.sin(2 * np.pi * 5 * t)) * env(n, .05, .1) * .25
W = lambda t, g=.45, d=.3, a=400, b=2600: P(whoosh(d, a, b), t - d * .5, g)
steps = lambda a, b, dt=.22, g=.7: [P(step(), t, g) for t in np.arange(a, b, dt)]
# ---- music: harp in 6/8 (eighth = E), bass on 1 and 4, maracas
E8 = 60 / 132 / 1.5; BAR = 6 * E8
CH = ((45, (57, 60, 64)), (50, (57, 62, 65)), (52, (56, 59, 64)), (45, (57, 60, 64)), (41, (57, 60, 65)), (48, (55, 60, 64)), (52, (56, 59, 62)), (45, (57, 60, 64)))
TUNE = {0: (76, 0, 74, 72, 0, 69), 1: (74, 0, 77, 76, 0, 74), 2: (71, 0, 74, 76, 0, 80), 3: (81, 0, 0, 76, 0, 72), 4: (77, 0, 76, 74, 0, 72), 5: (76, 0, 79, 76, 0, 72), 6: (74, 0, 71, 68, 0, 71), 7: (69, 0, 0, 0, 0, 0)}
def harp(a, b, up=0, tune=1, mar=1, g=1.0, t0=None):
    t0 = a if t0 is None else t0
    for k in range(int((b - a) / E8) + 1):
        t = a + k * E8; bar, e = divmod(k, 6); lo, tri = CH[bar % 8]
        if t > b - .02: break
        if e in (0, 3): M(string(lo + (0 if e == 0 else 7) - 0, .7, .55, 1800), t, .95 * g)
        if e not in (0,): M(string(tri[(e * 2) % 3] + 12 * (e % 2), .45, .5, 4200), t, .34 * g)
        if tune and TUNE[bar % 8][e]: M(string(TUNE[bar % 8][e] + up, .8, .55, 6000), t, .62 * g)
        if mar: M(brush(.9 if e in (0, 3) else .5), t, .34 * g)
def krump(a, b, Q=.36, g=1.0, hi=1): # oom-pah from the mountain: tuba, brass stabs, drum, cowbell
    L = ((33, (57, 60, 64)), (33, (57, 60, 64)), (29, (57, 60, 65)), (28, (56, 59, 64)))
    for k in range(int((b - a) / Q) + 1):
        t = a + k * Q; lo, tri = L[(k // 4) % 4]
        if t > b - .05: break
        M(brass(lo + (0 if k % 4 < 2 else 7 if lo != 28 else 4), .3), t, .62 * g) if k % 2 == 0 else [M(brass(m, .13), t, .20 * g) for m in tri]
        M(taiko(1.0, 58), t, .55 * g) if k % 4 in (0, 3) else None; k % 2 and hi and M(cowb(620, .25), t, .30 * g)
def drone(a, b, ms=(33, 45, 52), g=.4): M(strn(list(ms), b - a), a, g); M(wind(b - a), a, .10)
SPY = T(1) + .5; FREE = T(1) - .36; LND = T(15) + .50; CR = T(16) + .28; OPN = T(22, 2) + .02; BNK = T(20) + 1.55; CRS = T(23, 2); BEH = T(7, 3) + .05; HN = T(27, 6); C9 = T(27, 9)
harp(.04, FREE - .02); harp(T(1), T(4) - .15, 0)
drone(T(4), end(5), g=.5); drone(end(5) - .1, T(7) + .1, (33, 45, 53), .4); M(strn([28, 40, 41], BEH - T(7) + .2), T(7), .45)
harp(T(8), T(9) - .06, tune=0, g=.7); [M(pizz(m, .3), T(9) + .30 * k, .5) for k, m in enumerate((45, 48, 52, 51, 50, 47))]
M(strn([33, 45], end(12) - T(11)), T(11), .35); [M(pizz(45 + (k % 2), .3), T(12) + .24 * k, .55) for k in range(int((T(13) - T(12)) / .24))]
M(strn([28, 40, 46, 52], LND - T(14)), T(14), .55); [M(taiko(.8, 50), LND + d, g) for d, g in ((0, 1.2), (.62, .6))]
krump(CR + .50, T(18) - .06); krump(T(18), T(19) - .05, .36, .55, 0); krump(T(19), T(20) - .02, .27, .9); krump(T(20), end(20) - .1, .36, .6, 0); M(strn([33, 40, 45, 48], end(21) - T(21)), T(21), .5); [M(pizz(33 + k % 2, .4), T(21) + .3 * k, .7) for k in range(5)]
[M(glock(m, .8), T(22) + .16 * k, .28) for k, m in enumerate((69, 72, 76, 81))]; harp(OPN, end(23), 0, g=1.0); [M(brass(m, .5), CRS + .02, .16) for m in (57, 60, 64)]
drone(T(24), T(26), (45, 52, 57), .28); harp(T(27), HN - .02, -12, g=.62, mar=0); [M(string(m, 1.4, .5, 4200), HN + .10 + .09 * k, .5) for k, m in enumerate((57, 60, 64, 69, 72))]
# ---- the whistle
F = lambda x, t, g: place(wst, x, max(0, t), g)  # its own track: a thin tone does not cover words, so it is lowered less
F(silbo(2.3), T(4, 5) - .35, .42); F(silbo(2.0), A(5) + .55, .30); F(silbo(2.1), T(6) - .1, .95); F(silbo(1.8, True), BEH - .1, .11); F(silbo(1.55), T(8) - .05, .85); F(silbo(1.9, True), T(9) + .25, .10); F(silbo(1.8), T(24) + .1, .40); F(silbo(1.35), T(25) - .35, .92); F(silbo(.9, True), T(26) + .1, .13); F(silbo(1.35, True), end(27) + .02, .62); F(silbo(1.2, True), T(2) - .55, .10)
# ---- effects
steps(.15, 1.6, .33, .5); [P(squeak(), t, .5) for t in (.12, .55, 1.0, 1.4)]; P(cry(.5), .25, .8); P(cry(.6), 1.0, .8); P(pop(), FREE, 1.3); P(boing(), FREE + .02, .5); W(FREE + .1, .5); P(gasp(.4), FREE + .25, .5)
W(T(1), .5, .5); P(crowd(1.3), T(1) + .15, .22); P(gasp(.5), T(1) + .1, .7); [P(splash(), T(1) + .3 + .7 * k, .10) for k in range(2)]
W(T(2), .4); P(scrape(1.3), T(2) + .1, .35); [P(slurp(), T(2) + t, .75) for t in (.12, .52, .92, 1.32)]; P(gasp(.45), T(2) + .75, .5)
W(T(3), .35); P(roll_(T(4) - .42 - T(3)), T(3), .9); steps(T(3), T(4) - .4, .2, .5); P(ding(), T(4) - .4, .45); P(gasp(.35), T(4) - .35, .4)
P(crick(), T(4) + .1, .3); P(crick(), T(4) + .9, .3); P(gasp(.35), T(4) + .52, .6); W(T(5), .5, .6, 200, 900)
[(P(thump(), t, .75), P(bones(3, .05), t + .05, .7)) for t in np.arange(T(5) + .1, T(6) - .1, .41)]; P(bones(9, .06), T(5, 9), 1.0)
P(wind(2.2), T(6), .22); P(crick(), T(7) + .2, .4); P(crick(), T(7) + .8, .3); P(boom(1.3), BEH + .2, .75); P(bones(5, .06), BEH + .15, .6)
P(rattle(1.2), T(8) + .1, .22); W(T(9), .35); P(crick(), T(9) + .3, .4); P(gasp(.5), T(9) + .05, .7); P(squeak(), T(9) + 1.0, .3)
[P(tick(), T(10) + .43 * k, 1.5) for k in range(4)]; P(boom(1.2), T(10) + .7, .35) # silence: only the clock
P(roar(.5, 90, 60), T(11) + .05, .25); P(bones(8, .05), T(11) + .1, .9); P(whoosh(.4, 200, 1400), T(11) + .1, .8); P(scrape(.4), T(11) + .5, .4); [P(tick(), T(12) + .24 * k, 1.6) for k in range(7)]; P(ding(), T(12) + .35, .5)
P(bells(.62), A(13) - .02, 1.25); P(chainr(.75), A(14) - .03, 1.5); P(scrape(.6), A(14), .35); P(whoosh(.55, 2400, 200), LND - .52, 1.0); P(boom(1.4), LND, 1.2); P(thump(), LND, 1.4); P(stamp(), LND, .8); P(chainr(.5), LND + .05, .8); P(bells(.35), LND + .04, .7); P(roar(.8), LND + .15, .5)
P(crash(1.6), CR, .55); P(bang(), CR, .35); P(boom(1.3), CR + .46, 1.2); P(thump(), CR + .46, 1.3); P(bells(.4), CR + .48, .8); P(roar(1.3, 88, 50), CR + .55, .95); P(chainr(.8), CR + .7, .6); P(roar(.7, 60, 48), T(16, 7), .35)
P(whoosh(.35, 500, 2600), T(17), .6); P(paper_rip(.18), T(17) + .02, .5); P(bells(.2), T(17) + .3, .3); P(roar(.5, 70, 55), T(17) + .9, .25)
P(growl(.6), T(18), .6); P(bones(4, .05), T(18) + .5, .6); P(chomp(), T(18) + .3, .5); P(chomp(), T(18) + .8, .5)
[(P(bones(5, .035), t, 1.0), P(whoosh(.22, 400, 1500), t, .4)) for t in np.arange(T(19) + .05, T(20) - .15, .24)]; P(bells(1.4, .13), T(19) + .05, .5); P(roar(1.2, 84, 60), T(19) + .1, .45); P(chomp(), T(19) + .9, .5)
P(hiss(.5), T(20), .5); P(thump(), T(20) + .05, .9); [P(squeak(), T(20) + .55 + .25 * k, .4) for k in range(4)]; W(BNK - .1, .7, .35); P(bang(), BNK, .30); P(thump(), BNK, 1.5); P(cowb(330, .6), BNK, 1.1); P(bones(6, .05), BNK + .05, .9)
P(hoof(), T(21) + .15, .9); P(step(), T(21) + .42, 1.2); P(hoof(), T(21) + .70, .9); P(bells(.5, .16), T(21) + .15, .5); P(roar(1.0, 58, 44), T(21) + .5, .7); P(gasp(.4), T(21) + .6, .6)
[P(tick(), T(22) + .22 * k, 1.8) for k in range(3)]; P(ding(), OPN - .12, .7); P(boing(), OPN, .5); P(coins(), OPN + .05, .9); P(coins(), OPN + .5, .7); P(coins(), OPN + 1.0, .5); P(paper_rip(.15), OPN + .1, .4); P(crowd(.9), OPN + .4, .12)
P(growl(.4), T(23) + .05, .5); P(scrape(.18), CRS - .02, .8); P(scrape(.18), CRS + .14, .8); P(ding(), CRS + .2, .6); P(roar(.6, 62, 40), CRS + .3, .4)
P(crick(), T(24) + .1, .3); P(rattle(.5), T(25), .15); P(squeak(), T(26) + .2, .25); P(gasp(.4), T(26) + .30, .8); P(boom(1.0), T(26) + .35, .45)
[P(step(), T(27) + .36 * k, .9) for k in range(4)]; [P(bones(2, .05), T(27) + .18 + .36 * k, .45) for k in range(3)]; P(squeak(), T(27) + .5, .3); W(HN + .15, .4); P(pop(), HN + .35, .5)
sfx += lp(R.standard_normal(N), 260) * .07
# duck the whistle and the effects under the voice where it speaks (never in the gaps)
DK = {0: .76, 4: .62, 5: .78, 6: .76, 8: .9, 10: .9, 12: .84, 14: .78, 19: .58, 20: .82, 22: .72, 24: .85, 25: .83, 26: .74}  # how much each sentence lowers them, measured: voice at least 5 dB over the rest, 500-4000 Hz
sp = np.zeros(N); [sp.__setitem__(slice(int((w["start"] - .02) * SR), int((w["end"] + .04) * SR)), DK.get(i, .45)) for i, s in enumerate(S) for w in s]; k = int(.06 * SR); sp = np.convolve(sp, np.ones(k) / k, "same"); sfx = sfx * (1 - sp) + wst * (1 - .55 * sp)
music[int(T(10) * SR): int(T(11) * SR)] *= 0 # tonight, nothing
music = eq(music, [(0, 0), (3000, 0), (5000, 4), (11000, 5), (24000, 5)]); sfx = eq(sfx, [(0, 0), (3500, 0), (6000, 3), (24000, 3)])
if __name__ == "__main__": master(ROOT, music, sfx)
