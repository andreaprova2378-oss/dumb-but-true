"""Jack the baboon: kwela (penny whistle, strummed guitar, upright bass, train shuffle on brushes); steam whistle, levers, coins."""
import os, sys, json; HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, os.path.join(ROOT, "..", "paper"))
from sound import *
S, c = [], []
for w in json.load(open(ROOT + "/voice/words.json")):
    c.append(w)
    if w["word"][-1] in ".!?": S.append(c); c = []
at = lambda i, j=0: S[i][j]["start"]; end = lambda i: S[i][-1]["end"]; cut = lambda i: (end(i - 1) + at(i)) / 2
DUR = round((end(35) + 0.9) * 30) / 30; N = int(DUR * SR); music, sfx = np.zeros(N), np.zeros(N); BT = 60 / 132
def ubass(m, d=0.3): n = int(d * SR); t = tt(n); f = m2f(m); return (np.sin(2 * np.pi * f * t) + 0.5 * np.sin(4 * np.pi * f * t) * np.exp(-t * 9)) * np.exp(-t * 5) * env(n, 0.004, 0.05)
def penny(m, d): n = int(d * SR); t = tt(n); f = m2f(m) * (1 - 0.05 * np.exp(-t * 40)) * (1 + 0.007 * np.sin(2 * np.pi * 6.2 * t) * np.clip(t * 6, 0, 1)); ph = 2 * np.pi * np.cumsum(f) / SR; return (np.sin(ph) + 0.22 * np.sin(2 * ph) + 0.08 * np.sin(3 * ph) + 0.05 * bp(rng.standard_normal(n), 2000, 6000)) * env(n, 0.015, 0.05)
def strum(ms, d=0.2, g=1.0): return sum(np.pad(pluck(m, d, 1.0), (int(0.008 * SR) * k, int(0.008 * SR) * (len(ms) - 1 - k))) for k, m in enumerate(ms)) * g / len(ms) * 2
def brush(d=0.09): n = int(d * SR); t = tt(n); return bp(rng.standard_normal(n), 2500, 9000) * np.exp(-t * 34) * 0.7
CH = [(43, [59, 62, 67, 71]), (48, [60, 64, 67, 72]), (43, [59, 62, 67, 71]), (50, [57, 62, 66, 72])]; MI = [(40, [59, 64, 67, 71]), (45, [57, 60, 64, 69]), (40, [59, 64, 67, 71]), (47, [59, 63, 66, 71])]
RIFF = [79, 83, 86, None, 83, 86, 83, 79, 84, 88, 91, None, 88, 84, 81, None, 83, 86, 91, 86, 83, None, 79, 83, 81, 84, 86, 90, 86, 84, 81, None]
def kwela(a, b, sp=1.0, g=0.3, up=0, ch=CH, br=0.4, gt=0.42):
    t, k, q = a, 0, BT / sp / 2
    while t < b - 0.03:
        root, c = ch[(k // 8) % 4]
        if k % 2 == 0: place(music, ubass(root + up + (0, 0, 7, 0)[(k // 2) % 4], q * 1.8), t, 0.85)
        if k % 4 == 0: place(music, kick(), t, br * 1.2)
        if k % 2: place(music, strum([m + up for m in c], q * 0.9), t, gt)
        if k % 4 == 2: place(music, snare(), t, br * 0.7)
        place(music, brush(), t, br); place(music, brush(), t + q / 2, br * (0.75 if k % 2 else 0.3))
        n = RIFF[k % 32]
        if g and n: place(music, penny(n + up, q * 0.86), t, g)
        t += q; k += 1
hit = lambda t, ms=(55, 59, 62, 67, 71), g=0.7: [place(music, strum(list(ms), 0.6), t, g), place(music, ubass(ms[0] - 12, 0.5), t, 0.9), place(music, kick(), t, 0.9), place(music, snare(), t, 0.5)]
kwela(0, cut(2), 1.0, 0.3); kwela(cut(2), cut(4), 0.85, 0.26, 5, CH, 0.25, 0.3)
place(music, pad([40, 52, 59, 64], cut(6) - cut(4)), cut(4), 0.8); [place(music, pluck(m, 0.5), cut(4) + 0.34 * k, 0.4) for k, m in enumerate([64, 67, 71, 67, 60, 64, 69, 64, 59, 63, 66, 63, 64, 67][: int((cut(6) - cut(4)) / 0.34)])]
kwela(cut(6), at(6, 7), 0.95, 0.24, 0, CH, 0.3); hit(at(6, 7), (52, 58, 61, 64)); kwela(at(7), cut(9), 1.12, 0.34, 2, CH, 0.5); kwela(cut(9), at(10, 3), 0.95, 0.28); hit(at(10, 3)); kwela(cut(11), cut(12), 1.35, 0.34, 0, CH, 0.55)
[place(music, ubass([40, 40, 43, 45][k % 4], 0.3), cut(12) + 0.3 * k, 0.8) for k in range(int((cut(13) - cut(12)) / 0.3))]; [hit(at(i, 1), (55 + 2 * k, 59 + 2 * k, 62 + 2 * k, 67 + 2 * k), 0.5) for k, i in enumerate((14, 16))]
kwela(cut(17), cut(18), 1.4, 0.34, 4, CH, 0.55); kwela(cut(18), at(18, 6), 0.8, 0.24, 0, CH, 0.15, 0.3); place(music, pad([46, 52, 58, 61], 0.9), at(18, 6), 0.8); hit(at(19, 3), (52, 58, 61, 67))
kwela(cut(20), at(20, 3), 1.0, 0.0, 0, MI, 0.3, 0.4); [hit(at(20, 3) + 0.26 * k, (52 - k, 55 - k, 59 - k, 64 - k), 0.6) for k in range(3)]; [place(music, penny(m, 0.32), cut(21) + 0.36 * k, 0.2) for k, m in enumerate([76, 74, 71, 72, 71, 67][: int((at(22) - cut(21)) / 0.36)])]; place(music, pad([40, 55, 59, 64], at(22) - cut(21)), cut(21), 0.6); kwela(at(22), cut(23), 1.0, 0.0, 0, MI, 0.35)
kwela(cut(23), at(24), 1.0, 0.0, 0, MI, 0.35); kwela(at(24), at(25), 1.15, 0.0, 1, MI, 0.45); kwela(at(25), at(26), 1.3, 0.0, 2, MI, 0.5); kwela(at(26), cut(27), 1.9, 0.0, 3, MI, 0.65)
place(music, snare_roll(max(0.3, at(27, 6) - cut(27))), cut(27), 0.35); hit(at(27, 6), g=0.8); kwela(cut(28), at(29), 0.95, 0.28, 0); hit(at(29), (60, 64, 67, 72, 76), 0.8); kwela(at(29) + 0.45, cut(32), 1.1, 0.34, 5, CH, 0.5); kwela(cut(32), cut(33), 1.55, 0.36, 7, CH, 0.6)
[place(music, ubass([43, 43, 46, 47][k % 4], 0.25), cut(33) + 0.28 * k, 0.8) for k in range(int((at(34) - cut(33) - 0.15) / 0.28))]; hit(at(34), (55, 59, 62, 67, 79), 0.9); kwela(cut(35), at(35, 3), 0.9, 0.24, 0, CH, 0.25); hit(at(35, 4)); kwela(at(35, 4) + 0.45, DUR - 0.2, 1.3, 0.36)
# effects
def toot(d=0.4): n = int(d * SR); t = tt(n); f = 1 - 0.05 * np.exp(-t * 25); return (sum(np.sin(2 * np.pi * np.cumsum(h * f) / SR) for h in (622, 784, 932)) * 0.26 + 0.35 * bp(rng.standard_normal(n), 1500, 6000)) * env(n, 0.03, 0.09)
def lever(): x = scrape(0.12) * 0.7; y = stamp(); o = np.zeros(int(0.12 * SR) + len(y)); o[: len(x)] += x; o[int(0.1 * SR): int(0.1 * SR) + len(y)] += y; return o
def ook(f0=320, d=0.13): n = int(d * SR); t = tt(n); f = f0 * (1 + 0.7 * np.sin(np.pi * t / d)); return lp(2 * ((np.cumsum(f) / SR) % 1) - 1, 1700) * np.sin(np.pi * t / d) * 0.7
def chuff(a, b, r=0.22, g=0.4):
    t, k = a, 0
    while t < b: place(sfx, hiss(0.12) if k % 4 else hiss(0.17), t, g * (1.0 if k % 4 == 0 else 0.6)); t += r; k += 1
def oo(t, n=3, g=0.5): [place(sfx, ook(300 + 60 * k), t + 0.14 * k, g) for k in range(n)]
skip = (5, 14, 16, 19, 22, 24, 25, 26, 29, 34, 7, 10)
[place(sfx, whoosh(0.2, 700, 2600), cut(i) - 0.12, 0.3) for i in range(1, 36) if i not in skip]
chuff(0, cut(2), 0.2, 0.5); [place(sfx, lever(), x, 0.5) for x in (0.2, 0.65, 1.1, at(1, 1))]; oo(at(0, 5) + 0.1, 2, 0.35); place(sfx, toot(0.35), at(1, 2) + 0.2, 0.25); chuff(cut(2), cut(4), 0.24, 0.25); oo(at(3, 3), 3, 0.35); place(sfx, glock(98, 0.2), at(2, 2), 0.25)
t = cut(5)
while t < cut(6) - 0.1: place(sfx, scrape(0.25), t, 0.35); place(sfx, stamp(), t, 0.4); t += 0.62
place(sfx, crowd(cut(9) - cut(6)), cut(6), 0.22); [place(sfx, stamp(), at(7) + 0.18 * k, 0.35) for k in range(int((cut(9) - at(7)) / 0.18))]; oo(at(8, 2), 2); [place(sfx, ding(), at(9, 2) + 0.09 * k, 0.35) for k in range(5)]; oo(at(10, 3), 4, 0.6); place(sfx, pop(), at(10, 3), 0.8)
[place(sfx, stamp(), at(11, 2) - 0.2 + 0.13 * k, 0.4) for k in range(int((cut(12) - at(11, 2) + 0.2) / 0.13))]; place(sfx, whoosh(0.8, 400, 1600), at(11, 3), 0.35); [place(sfx, lever(), cut(12) + 0.55 * k, 0.4) for k in range(2)]; place(sfx, tick(), at(12, 3), 0.6)
place(sfx, toot(0.42), at(13, 1), 0.8); place(sfx, lever(), at(14, 1) - 0.08, 1.0); place(sfx, ding(), at(14, 1) + 0.1, 0.35); [place(sfx, toot(0.24), x, 0.8) for x in (at(15), at(15, 1))]; place(sfx, lever(), at(16, 1) - 0.08, 1.0); place(sfx, ding(), at(16, 1) + 0.1, 0.35)
chuff(cut(17), cut(18), 0.17, 0.35); [place(sfx, lever(), cut(17) + 0.26 * k, 0.4) for k in range(int((cut(18) - cut(17)) / 0.26))]; chuff(cut(18), at(19), 0.24, 0.22); oo(at(19, 3), 5, 0.6); place(sfx, crowd(0.6), at(19), 0.3)
[place(sfx, stamp(), at(20, 3) + 0.07 * k, 1.1) for k in range(2)]; place(sfx, paper_rip(), at(20, 3) - 0.1, 0.4); [place(sfx, squeak(), at(21, 1) + 0.4 * k, 0.15) for k in range(3)]; oo(at(21, 3), 2, 0.3); place(sfx, pop(), at(22), 0.5)
[(place(sfx, toot(0.3), x, 0.7), place(sfx, lever(), x + 0.14, 0.9)) for x in (at(23, 4), at(24), at(25, 1))]; [(place(sfx, toot(0.12), at(26) + 0.15 * k, 0.45), place(sfx, lever(), at(26) + 0.08 + 0.15 * k, 0.7)) for k in range(int((cut(27) - at(26)) / 0.15))]; oo(at(26) + 0.1, 5, 0.3)
[place(sfx, ding(), at(27, 1) + (at(27, 6) - at(27, 1)) * k / 5, 0.32) for k in range(6)]; place(sfx, whoosh(0.3), at(28, 2) - 0.15, 0.4); place(sfx, stamp(), at(28, 2), 0.6); place(sfx, crowd(1.0), at(29), 0.55); oo(at(29), 5, 0.6); [place(sfx, ding(), at(30) + 0.28 + 0.14 * k, 0.6) for k in range(2)]; place(sfx, pop(), at(30, 1), 0.5)
place(sfx, pop(), cut(31) + 0.1, 0.7); [place(sfx, glock(100 + k, 0.4), at(31, 4) + 0.17 + 0.7 * k, 0.4) for k in range(2)]; oo(at(31, 6), 3, 0.4); chuff(cut(32), cut(33), 0.13, 0.35); [place(sfx, tick(), cut(32) + (cut(33) - cut(32)) * k / 9, 0.5) for k in range(9)]; [place(sfx, tick(), cut(33) + 0.28 * k, 0.35) for k in range(int((at(34) - cut(33)) / 0.28))]
place(sfx, bang(), at(34), 0.4); place(sfx, ding(), at(34), 0.6); place(sfx, crowd(0.7), at(34), 0.45); chuff(at(35, 2), DUR, 0.24, 0.3); oo(at(35, 4) + 0.3, 3, 0.6); place(sfx, toot(0.4), DUR - 0.5, 0.5)
master(ROOT, music, sfx)
