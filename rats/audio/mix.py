"""Rat tails: ska (organ skank, walking bass, trombones), squeaks, toilets, coins, pops."""
import os, sys, json; HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, os.path.join(ROOT, "..", "paper"))
from sound import *
S, c = [], []
for w in json.load(open(ROOT + "/voice/words.json")):
    c.append(w)
    if w["word"][-1] in ".!?": S.append(c); c = []
at = lambda i, j=0: S[i][j]["start"]; end = lambda i: S[i][-1]["end"]; cut = lambda i: (end(i - 1) + at(i)) / 2
DUR = round((end(29) + 0.9) * 30) / 30; N = int(DUR * SR); music, sfx = np.zeros(N), np.zeros(N); BT = 60 / 148
def ubass(m, d=0.3): n = int(d * SR); t = tt(n); f = m2f(m); return np.tanh(1.3 * np.sin(2 * np.pi * f * t) + 0.5 * np.sin(4 * np.pi * f * t) * np.exp(-t * 9)) * np.exp(-t * 4) * env(n, 0.004, 0.05)
def organ(ms, d=0.1): n = int(d * SR); t = tt(n); return sum(sum(a * np.sin(2 * np.pi * m2f(m) * h * t) for h, a in ((1, 1), (2, 0.7), (3, 0.5), (4, 0.3), (6, 0.18))) for m in ms) / len(ms) * env(n, 0.004, 0.025) * 0.75
def bone(m, d, sl=0): n = int(d * SR); t = tt(n); f = m2f(m + sl * np.clip(1 - t / 0.09, 0, 1)) * (1 + 0.004 * np.sin(2 * np.pi * 5.5 * t)); return lp(2 * ((np.cumsum(f) / SR) % 1) - 1, 1900) * env(n, 0.015, 0.05) * 0.9
CH = [(40, [59, 64, 67, 71]), (40, [59, 64, 67, 71]), (45, [57, 60, 64, 69]), (47, [59, 63, 66, 69])]; RIFF = [76, None, 79, 76, None, 74, 71, None, 76, None, 79, 83, None, 81, 79, None, 81, None, 84, 81, None, 79, 76, None, 75, None, 78, 81, 83, None, 71, None]
def ska(a, b, sp=1.0, g=0.3, up=0, dr=0.5, og=0.4):
    t, k, q = a, 0, BT / sp / 2
    while t < b - 0.03:
        root, c = CH[(k // 8) % 4]; r = root + (0, 0, 3, 3, 7, 7, 10, 7)[k % 8]
        if k % 2 == 0: place(music, ubass(r + up, q * 1.9), t, 0.8); place(music, hat(), t, dr * 0.4)
        else: place(music, organ([m + up for m in c]), t, og); place(music, hat(), t, dr * 0.6)
        if k % 4 == 2: place(music, kick(), t, dr * 1.5); place(music, snare(), t, dr * 0.9)
        n = RIFF[k % 32]
        if g and n: place(music, bone(n - 12 + up, q * 1.3, -2 if k % 8 == 0 else 0), t, g); place(music, bone(n + up - 5, q * 1.2), t, g * 0.45)
        t += q; k += 1
hit = lambda t, ms=(52, 59, 64, 67, 71), g=0.6: [[place(music, bone(m, 0.3), t, g * 0.45) for m in ms], place(music, organ(list(ms), 0.35), t, g * 0.6), place(music, ubass(ms[0] - 12, 0.5), t, 0.9), place(music, kick(), t, 1.0), place(music, snare(), t, 0.6)]
step = lambda a, b, ms, r=0.27, g=0.8: [place(music, ubass(ms[k % len(ms)], 0.26), a + r * k, g) for k in range(max(0, int((b - a) / r)))]
ska(0, cut(3), 1.0, 0.3); ska(cut(3), cut(4), 0.92, 0.0, 0, 0.35); hit(at(3, 7)); ska(cut(4), cut(5), 1.15, 0.34, 3, 0.6); ska(cut(5), at(6, 3) - 0.1, 1.15, 0.0, 3, 0.5); hit(at(6, 3), (52, 58, 64, 67, 73)); ska(at(6, 3) + 0.35, cut(7), 1.2, 0.34, 3, 0.6)
step(cut(7), cut(8), (40, 43, 46, 45), 0.26); [place(music, snare(), cut(7) + 0.13 * k, 0.3 if k % 4 else 0.5) for k in range(int((cut(8) - cut(7)) / 0.13))]; ska(cut(8), at(9), 1.1, 0.32, 0, 0.55); hit(at(8, 5), g=0.45); step(at(9), at(10), (52, 47), 0.3, 0.6); hit(at(10), (40, 46, 52, 55, 58), 0.6); step(at(11), at(12), (40, 39, 38), 0.3); ska(at(12), cut(13), 1.35, 0.34, 0, 0.6)
ska(cut(13), at(14), 0.95, 0.0, 0, 0.35); hit(at(14), g=0.5); ska(at(14) + 0.3, cut(16), 1.2, 0.36, 5, 0.6); step(cut(16), at(17), (52, 51, 50, 49, 48, 47), 0.3, 0.7); hit(at(16, 7), (46, 52, 58, 61), 0.4); hit(at(17, 1), (47, 53, 59, 62), 0.4); hit(at(18, 1), (48, 54, 60, 63, 66), 0.65)
ska(cut(19), at(20, 4) - 0.1, 0.95, 0.0, 0, 0.35); hit(at(20, 4), g=0.4); ska(at(20, 4) + 0.3, cut(21), 1.2, 0.34, 0, 0.55); place(music, pad([52, 59, 64, 68], 1.0), cut(21), 0.7); [place(music, glock(m, 0.7), cut(21) + 0.16 * k, 0.26) for k, m in enumerate((76, 80, 83, 88))]; ska(at(21, 4), cut(23), 1.35, 0.36, 3, 0.62); step(cut(23), at(24, 1), (40, 41, 40, 41), 0.26); hit(at(24, 2), g=0.75); ska(at(24, 2) + 0.32, cut(26), 1.2, 0.36, 5, 0.6)
step(cut(26), at(26, 5), (52, 50, 48, 47), 0.32); [place(music, bone(m, 0.42, 0), at(26, 5) + 0.3 * k, 0.45) for k, m in enumerate((55, 54, 53, 52))]; step(cut(27), at(28), (40, 43), 0.3); ska(at(28), cut(29), 1.1, 0.34, 0, 0.5); step(cut(29), at(29, 4), (52, 47, 48, 47), 0.27, 0.6); hit(at(29, 5), g=0.6); ska(at(29, 5) + 0.35, DUR - 0.12, 1.2, 0.34)
# effects
def eek(f=1900, d=0.12): n = int(d * SR); t = tt(n); return np.sin(2 * np.pi * np.cumsum(f * (1 + 0.35 * np.sin(np.pi * t / d))) / SR) * np.sin(np.pi * t / d) * 0.4
def eeks(t, n=3, g=0.4, r=0.1): [place(sfx, eek(1600 + 900 * float(rng.random())), t + r * k + 0.04 * float(rng.random()), g) for k in range(n)]
def patter(a, b, r=0.06, g=0.22): [place(sfx, tick(), a + r * k, g * (0.6 + 0.6 * float(rng.random()))) for k in range(max(0, int((b - a) / r)))]
def coin(t, g=0.6): place(sfx, ding(), t, g); place(sfx, glock(100, 0.4), t + 0.07, g * 0.6)
skip = (1, 9, 10, 12, 14, 17, 18, 24, 28); [place(sfx, whoosh(0.2, 700, 2600), cut(i) - 0.12, 0.3) for i in range(2, 30) if i not in skip]
eeks(0.1, 2, 0.4); place(sfx, whoosh(0.2, 900, 1900), at(0, 5), 0.4); coin(at(1, 1), 0.8); patter(cut(2), cut(3)); eeks(cut(2) + 0.1, 6, 0.3, 0.2); place(sfx, crowd(cut(4) - cut(3)), cut(3), 0.2); place(sfx, snip(), at(3, 7) - 0.03, 1.0); place(sfx, crowd(0.8), at(3, 7), 0.4); eeks(cut(4), 7, 0.4, 0.11); [place(sfx, splash(), cut(4) + 0.33 * k, 0.25) for k in range(3)]
[place(sfx, pop(), cut(5) + 0.16 * k, 0.4) for k in range(6)]; eeks(cut(5) + 0.05, 5, 0.3, 0.17); place(sfx, bubbles(0.7), cut(6), 0.6); place(sfx, splash(), at(6, 3), 1.0); eeks(at(6, 3), 5, 0.45); place(sfx, crowd(0.6), at(6, 4), 0.4); [place(sfx, splash(), cut(7) + 0.35 * k, 0.4) for k in range(6)]; [place(sfx, whoosh(0.15, 700, 1800), cut(7) + 0.35 * k, 0.3) for k in range(6)]
[place(sfx, tick(), at(8, 1) + (at(8, 5) - at(8, 1)) * k / 20, 0.45) for k in range(20)]; coin(at(8, 5), 0.6); eeks(at(8, 6), 4, 0.25); patter(at(10), at(11), 0.045, 0.3); eeks(at(10), 5, 0.4); patter(at(12), cut(13), 0.05, 0.35); place(sfx, crowd(cut(13) - at(12)), at(12), 0.45)
place(sfx, pop(), at(13, 3), 0.6); coin(at(13, 7), 0.8); [coin(at(14) + 0.2 * k, 0.3) for k in range(3)]; [place(sfx, stamp() * 0.6, cut(15) + 0.12 * k, 0.4) for k in range(11)]; [place(sfx, eek(900, 0.05), cut(15) + 0.12 * k, 0.15) for k in range(11)]; patter(cut(16), at(16, 5), 0.1, 0.35); place(sfx, buzz(), at(16, 7), 0.35); place(sfx, pop(), at(17, 1) - 0.1, 0.7); eeks(at(18), 7, 0.45, 0.08); place(sfx, bang(), at(18, 1), 0.4)
place(sfx, ding(), at(19, 4), 0.4); place(sfx, buzz(), at(19, 4), 0.3); place(sfx, squeak(), cut(20) + 0.1, 0.25); place(sfx, pop(), at(20, 4), 1.4); eeks(at(20, 4) + 0.03, 1, 0.7); eeks(at(20, 7), 3, 0.4); [place(sfx, pop(), at(21, 3) + 0.06 * k, 0.35) for k in range(16)]; eeks(at(21, 3), 12, 0.35, 0.09); [place(sfx, pop(), cut(22) + 0.143 * k, 0.4) for k in range(9)]
patter(at(24), cut(25), 0.05, 0.25); eeks(at(24), 12, 0.42, 0.1); place(sfx, crowd(0.6), at(24, 2), 0.25); [place(sfx, chomp(), cut(25) + 0.3 * k, 0.4) for k in range(6)]; eeks(at(25, 1), 7, 0.25, 0.2); place(sfx, stamp(), at(26, 6), 1.4); place(sfx, buzz(), at(26, 6), 0.35); eeks(at(26, 6) + 0.25, 1, 0.5); [place(sfx, splash(), cut(27) + 0.3 * k, 0.2) for k in range(2)]
place(sfx, bubbles(0.5), at(28), 0.5); place(sfx, splash(), at(28, 1), 0.8); eeks(at(28, 2), 4, 0.35); [place(sfx, stamp(), cut(29) + 0.28 * k, 0.35) for k in range(3)]; place(sfx, pop(), at(29, 4) + 0.1, 0.8); place(sfx, splash(), at(29, 4) + 0.12, 0.8); eeks(at(29, 5), 3, 0.5); place(sfx, flush(min(1.2, DUR - at(29, 5) - 0.3)), at(29, 5) + 0.25, 0.4)
master(ROOT, music, sfx)
