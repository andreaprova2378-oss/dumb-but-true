"""Fake country: a smug salon harpsichord waltz for the con man, squeezebox for the ship, marimba jungle, French accordion for Paris."""
import os, sys, json; HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, os.path.join(ROOT, "..", "paper"))
from sound import *
S, c = [], []
for w in json.load(open(ROOT + "/voice/words.json")):
    c.append(w)
    if w["word"][-1] in ".!?": S.append(c); c = []
at = lambda i, j=0: S[i][min(j, len(S[i]) - 1)]["start"]; end = lambda i: S[i][-1]["end"]; cut = lambda i: (end(i - 1) + at(i)) / 2 if i else 0
DUR = round((end(len(S) - 1) + 1.0) * 30) / 30; N = int(DUR * SR); music, sfx = np.zeros(N), np.zeros(N)
def hps(m, d=0.7): n = int(d * SR); t = tt(n); f = m2f(m); return sum(np.sin(2 * np.pi * f * k * t) / k ** 0.8 * np.exp(-t * (4 + k)) for k in range(1, 10)) * env(n, 0.002, 0.05) * 0.35
def acc(ms, d, g=1.0): n = int(d * SR); t = tt(n); return lp(sum(np.sin(2 * np.pi * m2f(m) * k * (1 + dt) * t) / k for m in ms for k in (1, 2, 3, 4, 5) for dt in (0, 0.004)) / len(ms), 2600) * env(n, 0.03, 0.06) * 0.24 * g
def mar(m, d=0.5): n = int(d * SR); t = tt(n); f = m2f(m); return (np.sin(2 * np.pi * f * t) * np.exp(-t * 9) + 0.35 * np.sin(2 * np.pi * f * 4 * t) * np.exp(-t * 22)) * env(n, 0.002, 0.05) * 0.7
CH = [(43, 59, 62), (45, 60, 64), (50, 60, 66), (43, 59, 62), (48, 60, 64), (43, 59, 62), (50, 60, 66), (43, 59, 62)]
T = [74, None, 79, 78, None, 76, 81, None, 78, 79, None, 74, 76, 79, 84, 83, None, 79, 78, 76, 78, 79, None, None]
def waltz(a, b, q=0.2, up=0, lead=hps, g=0.75, comp=hps, dr=0.4):  # q = one beat of three
    t, k = a, 0
    while t < b - 0.04:
        ch = CH[(k // 3) % 8]
        if k % 3 == 0: place(music, pizz(ch[0] + up), t, 0.9)
        elif comp is acc: place(music, acc([m + up for m in ch[1:]], q * 0.6), t, 0.6)
        else: [place(music, comp(m + up, 0.3), t, 0.32) for m in ch[1:]]
        m = T[k % 24]
        if m and g: place(music, lead([m + up], q * 1.3) if lead is acc else lead(m + up), t, g)
        if dr: place(music, tick(), t, 0.25 * dr if k % 3 else 0.45 * dr)
        t += q; k += 1
def sneaky(a, b, up=0): [place(music, pizz(m + up), a + 0.21 * k, 0.85) for k, m in enumerate([43, 46, 50, 49, 42, 45, 49, 48] * 9) if a + 0.21 * k < b - 0.05]
def stab(t, ms=(43, 55, 59, 62, 67), g=1.0): [place(music, hps(m, 1.0), t, 0.7 * g) for m in ms]; place(music, taiko(0.9), t, 0.8 * g)
def fan(t, ns=(67, 71, 74, 79), q=0.1): [place(music, hps(m, 0.8), t + q * k, 0.9) for k, m in enumerate(ns)]
def jungle(a, b, q=0.14, g=0.8):
    for k in range(int((b - a) / q)):
        t = a + q * k; m = [45, None, 52, 57, None, 56, 52, None, 45, 51, None, 57, 56, None, 51, None][k % 16]
        if m: place(music, mar(m + 5), t, g)
        if k % 4 in (0, 3): place(music, taiko(0.4, 100), t, 0.45)
def wah(t): [place(music, acc([m], 0.24 if k < 3 else 0.7, 2.0), t + 0.25 * k, 1.0) for k, m in enumerate((62, 61, 60, 59))]
fan(0.0, (55, 62, 67, 71), 0.05); waltz(0.25, cut(1), 0.18); stab(cut(1), (43, 50, 55, 59, 62), 0.7); stab(at(1, 3), (42, 48, 54, 57, 60), 0.9); waltz(cut(2), cut(3) - 0.1, 0.19); fan(cut(3) - 0.05, (62, 67, 71, 74), 0.09); waltz(at(3, 2), cut(4), 0.16, 5, g=0.8, dr=0.8); [place(music, pizz(m), t, 0.9) for m, t in ((50, at(4)), (49, at(4, 2)), (48, at(4, 4)), (47, end(4) - 0.2))]; sneaky(cut(5), cut(6)); stab(at(6, 3), g=0.7); stab(at(7, 3), (45, 57, 60, 64, 69), 0.7); stab(at(8, 3), (47, 59, 62, 66, 71), 0.8); waltz(at(8, 4), cut(9), 0.15, 2, g=0.7)
[place(music, pad([67, 71, 74, 79], cut(10) - cut(9)), cut(9), 0.9)]; [place(music, glock(m, 1.0), at(9, 4) + 0.08 * k, 0.4) for k, m in enumerate((79, 83, 86, 91, 95, 98))]; waltz(cut(10), cut(12), 0.13, 5, g=0.8, dr=0.9); sneaky(cut(12), cut(14), 5); waltz(cut(14), cut(15), 0.14, -2, g=0.6, dr=1.0)
waltz(cut(15), cut(17), 0.19, 0, acc, 0.9, acc, 0.5); waltz(cut(17), cut(18), 0.21, 5, hps, 0.8, acc, 0.2); [place(music, taiko(0.6 if k % 4 else 1.0), cut(18) + 0.15 * k, 0.6) for k in range(int((cut(20) - cut(18)) / 0.15))]; waltz(cut(18), cut(20), 0.13, 7, acc, 0.9, acc, 1.0)
[place(music, mar(m), t, 0.9) for m, t in ((57, at(20)), (56, at(21, 0)), (55, at(21, 1)))]; [stab(at(i, j), ms, 0.9) for i, j, ms in ((22, 3, (45, 57, 60, 63)), (23, 1, (44, 56, 59, 62)), (24, 1, (43, 55, 58, 61)))]; jungle(cut(25) - 0.05, cut(26)); place(music, pad([57, 60, 64], cut(27) - cut(26)), cut(26), 0.9); [place(music, mar(m, 0.9), cut(26) + 0.4 * k, 0.5) for k, m in enumerate((69, 67, 64, 60, 57)) if cut(26) + 0.4 * k < cut(27) - 0.2]
sneaky(cut(27), cut(28), 7); waltz(cut(28), cut(29), 0.15, 5, acc, 1.0, acc, 0.9); waltz(cut(29), cut(30), 0.13, 7, acc, 1.0, acc, 1.2); stab(at(29, 3), (50, 62, 66, 69, 74), 0.9); sneaky(cut(30), cut(31), 0); [place(music, glock(m, 0.8), at(30, 5) + 0.08 * k, 0.35) for k, m in enumerate((79, 83, 86, 91))]; wah(end(31) - 0.05)
P = lambda x, t, g=1.0: place(sfx, x, t, g)
P(stamp(), at(0, 2), 1.3); P(pop(), at(1, 3), 0.9); P(whoosh(0.4, 1200, 300), at(1, 3), 0.6); P(stamp(), at(2, 1), 0.8); [P(thump(), cut(2) + 0.39 * k, 0.35) for k in range(8) if cut(2) + 0.39 * k < at(2, 7)]; P(crowd(0.8), cut(2) + 0.2, 0.2); P(ding(), at(3, 3), 0.6); P(whoosh(0.3), cut(3), 0.5); [P(pop(), at(4) + 0.3 * k, 0.35) for k in range(3)]; P(paper_rip(0.15), at(6, 3), 0.5); P(whoosh(0.25), at(7, 3), 0.7); P(thump(), at(8, 3), 1.2); P(stamp(), at(8, 4), 0.7); P(sparkle(), at(9, 5), 0.6)
[P(pop(), cut(11) + 0.05 * k, 0.35) for k in range(5)]; P(coins(), at(10, 1), 0.5); P(crowd(0.9), at(11), 0.6); P(coins(), at(12, 4), 0.7); P(paper_rip(0.2), at(13), 0.4); [P(stamp(), cut(14) + 0.35 * k, 0.6) for k in range(int((cut(15) - cut(14)) / 0.35))]; P(sea(cut(18) - cut(15)), cut(15), 0.45); P(gull(), at(15, 2), 0.3); P(gull(), at(16, 1), 0.2); P(stamp(), at(16), 0.7); [P(thump(), cut(17) + 0.39 * k, 0.4) for k in range(5)]; P(sparkle(), at(17, 6), 0.6); P(crowd(cut(20) - cut(18)), cut(18), 0.9); P(gull(), at(20), 0.3); P(wind(cut(22) - cut(20)), cut(20), 0.25)
[P(stamp(), at(i, j), 1.0) for i, j in ((22, 3), (23, 3), (24, 3))]; P(flies(cut(26) - cut(25)), cut(25), 0.7); P(growl(0.8), at(25, 2), 0.7); P(wind(cut(27) - cut(26)), cut(26), 0.4); [P(thump(), cut(27) + 0.22 * k, 0.4) for k in range(int((cut(29) - cut(27)) / 0.22))]; P(coins(), at(28, 1), 0.6); P(stamp(), at(28, 3), 0.7); P(stamp(), at(29, 3), 1.3); P(crowd(0.9), at(29, 1), 0.6); P(pop(), at(30, 5), 0.5); P(flies(DUR - cut(31) - 0.1), cut(31), 0.35)
master(ROOT, music, sfx)
