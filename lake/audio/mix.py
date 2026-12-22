"""The lake that disappeared: Louisiana zydeco (accordion, washboard, slap bass) that turns into a heist-movie chase underground, then comes back as if nothing happened."""
import os, sys, json; HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, os.path.join(ROOT, "..", "paper"))
from sound import *
S, c = [], []
for w in json.load(open(ROOT + "/voice/words.json")):
    c.append(w)
    if w["word"][-1] in ".!?": S.append(c); c = []
at = lambda i, j=0: S[i][j]["start"]; end = lambda i: S[i][-1]["end"]; cut = lambda i: (end(i - 1) + at(i)) / 2
DUR = round((end(30) + 1.0) * 30) / 30; N = int(DUR * SR); music, sfx = np.zeros(N), np.zeros(N); beat = 60 / 144
def acc(ms, d, g=1.0):
    n = int(d * SR); t = tt(n); x = 0
    for m in ms:
        for dt in (0.997, 1.0, 1.004): f = m2f(m) * dt; x = x + 2 * ((f * t) % 1) - 1
    return g * lp(x, 2600) * env(n, 0.018, 0.05) / (3 * len(ms))
def wash(): n = int(0.07 * SR); t = tt(n); return bp(rng.standard_normal(n), 2500, 9000) * (np.sin(2 * np.pi * 55 * t) > 0) * np.exp(-t * 26)
def slap(m, d=0.22): n = int(d * SR); t = tt(n); f = m2f(m); return (np.sin(2 * np.pi * f * t) + 0.5 * np.sin(4 * np.pi * f * t)) * np.exp(-t * 8) * env(n, 0.003, 0.04) + 0.25 * bp(rng.standard_normal(n), 900, 3000) * np.exp(-t * 80)
MAJ = [(43, [59, 62, 67]), (43, [59, 62, 67]), (48, [60, 64, 67]), (50, [57, 62, 66])]; MIN = [(40, [59, 64, 67]), (40, [58, 64, 67]), (45, [57, 60, 64]), (47, [57, 63, 66])]
ZY = [67, 71, 74, 71, 76, 74, 71, 67, 69, 71, 74, 76, 74, 71, 69, None, 67, 71, 74, 79, 78, 76, 74, 72, 71, 69, 67, 69, 71, None, 67, None]; SPY = [52, None, 55, 58, None, 57, None, 52, 51, None, 52, None, 59, 58, 57, None]
def zyd(a, b, prog=MAJ, tune=ZY, g=0.42, bpm=1.0, up=0, drum=0.45, w=0.4, off=True):
    t, k, q = a, 0, beat / 2 / bpm
    while t < b - 0.03:
        root, ch = prog[(k // 8) % 4]
        if k % 4 == 0: place(music, slap(root - (12 if root > 47 else 0) + (7 if k % 8 == 4 else 0)), t, 0.85)
        if off and k % 4 == 2: place(music, acc(ch, 0.1), t, 0.42)
        n = tune[k % len(tune)]
        if n: place(music, acc([n + up], q * 1.25), t, g)
        if w: place(music, wash(), t, w * (1 if k % 2 else 0.55))
        if drum and k % 4 == 0: place(music, kick(), t, drum)
        if drum and k % 4 == 2: place(music, snare(), t, drum * 0.5)
        t += q; k += 1
zyd(0, at(0, 7) - 0.05, MIN, SPY, 0.5, 1.2, 12, 0.7, 0.3); place(music, slap(31, 0.6), at(0, 7), 0.9); [place(music, koto(m, 0.7), at(0, 8) + 0.25 * i, 0.5) for i, m in enumerate((64, 63, 62, 61))]
zyd(cut(1), at(2, 3), MAJ, ZY, 0.45); [place(music, acc([m], 0.5), at(2, 3) + 0.08, 0.4) for m in (54, 60)]
zyd(cut(3), at(4, 3), MIN, SPY, 0.42, 0.8, 0, 0.3, 0.2); t = at(4, 3); k = 0
while t < cut(5): place(music, acc([52 + k % 7], 0.12), t, 0.4); place(music, slap(28 + k % 7), t, 0.6); t += 0.12; k += 1
zyd(cut(5), cut(6), MIN, ZY, 0.42, 1.35, 0, 0.7, 0.5); place(music, pad([40, 47, 52, 58], at(6, 7) - cut(6)), cut(6), 1.0); place(music, acc([40, 46], at(6, 7) - cut(6)), cut(6), 0.35)
zyd(at(6, 7), cut(7), MAJ, SPY, 0.35, 0.8, 12, 0.0, 0.2); place(music, acc([55, 58, 61], 0.5), at(7), 0.5); zyd(at(8), cut(9), MIN, SPY, 0.4, 0.9, 12, 0.25, 0.25)
[place(music, slap(m, 0.3), cut(9) + 0.16 * i, 0.8) for i, m in enumerate((55, 54, 53, 52, 51, 50, 49, 48, 47, 46, 45, 44))]; zyd(at(10) - 0.05, cut(11), MAJ, ZY, 0.32, 1.0, 12, 0.3, 0.3)
zyd(cut(11), cut(13), MIN, SPY, 0.48, 1.0, 0, 0.4, 0.25); zyd(cut(13), at(13, 11), MIN, SPY, 0.5, 1.15, 0, 0.5, 0.3)
A = at(13, 11); zyd(A, cut(17), MIN, SPY, 0.55, 1.4, 12, 0.85, 0.5); zyd(cut(17), cut(21), MIN, ZY, 0.5, 1.4, 0, 0.9, 0.5); [place(music, taiko(1.5, 45), x, 1.1) for x in (A, cut(17), cut(18), cut(19), cut(20))]
zyd(cut(21), cut(22), MAJ, ZY[::-1], 0.45, 1.1, 0, 0.4, 0.4); place(music, pad([43, 50, 55, 58], cut(23) - cut(22)), cut(22), 0.9); [place(music, koto(m, 1.2), at(22, 1) + 0.42 * i, 0.6) for i, m in enumerate((67, 65, 62))]
place(music, pad([43, 50, 57], at(24) - cut(23)), cut(23), 0.6); zyd(at(24), cut(25), MAJ, ZY, 0.55, 1.25, 12, 0.7, 0.5); zyd(cut(25), at(27) - 0.1, MAJ, ZY, 0.4, 0.95, 0, 0.3, 0.35)
[place(music, acc([m, m + 4, m + 7], 0.2), at(27 + i), 0.55) for i, m in enumerate((67, 69, 71))]; zyd(cut(30), DUR - 0.5, MAJ, ZY, 0.45, 0.95, 0, 0.35, 0.4); place(music, acc([55, 59, 62, 67], 0.45), DUR - 0.48, 0.6); place(music, slap(31, 0.4), DUR - 0.48, 0.9)
# effects
for i in [1, 2, 3, 5, 6, 7, 9, 11, 13, 14, 17, 18, 19, 20, 21, 22, 23, 25, 26, 30]: place(sfx, paper_rip(), cut(i) - 0.12, 0.4)
def swirl(d): n = int(d * SR); t = tt(n); return (lp(rng.standard_normal(n), 700) * (0.6 + 0.4 * np.sin(2 * np.pi * 1.7 * t)) + 0.5 * bp(rng.standard_normal(n), 900, 4000) * (0.5 + 0.5 * np.sin(2 * np.pi * 1.7 * t + 1))) * env(n, 0.1, 0.2)
def creak(d=0.7): n = int(d * SR); t = tt(n); f = 150 + 90 * np.sin(2 * np.pi * 1.5 * t) + 30 * np.sin(2 * np.pi * 23 * t); return bp(np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)), 200, 2600) * env(n, 0.05, 0.2)
def siren(d): n = int(d * SR); t = tt(n); f = 700 + 300 * np.sin(2 * np.pi * 1.75 * t); return lp(np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)), 2600) * env(n, 0.03, 0.1)
def drill(d): n = int(d * SR); t = tt(n); return (lp(rng.standard_normal(n), 900) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 34 * t))) + 0.4 * np.sin(2 * np.pi * 105 * t)) * env(n, 0.06, 0.1)
place(sfx, swirl(at(0, 7)), 0, 1.0); place(sfx, crash(1.6), 0, 0.4); place(sfx, drill(cut(1) - at(0, 7)), at(0, 7), 0.6); place(sfx, drill(at(2, 3) - cut(1)), cut(1), 0.4); place(sfx, gull(), at(1, 1), 0.3); place(sfx, gull(), at(1, 5), 0.25); place(sfx, sea(DUR), 0, 0.12)
place(sfx, scrape(0.8), at(2, 3), 0.8); place(sfx, bang(), at(2, 3) + 0.1, 0.7); [place(sfx, creak(0.35), at(3) + 0.3 * i, 0.35) for i in range(3)]; place(sfx, creak(1.6), at(4, 3), 0.8); place(sfx, rumble(1.8), at(4, 3), 0.8); [place(sfx, bang(), at(4, 5) + 0.22 * i, 0.3) for i in range(4)]
[place(sfx, splash(), cut(5) + 0.1 + 0.17 * i, 0.7) for i in range(6)]; place(sfx, crowd(1.0), cut(5), 0.4); place(sfx, creak(2.0), cut(6), 0.8); place(sfx, crash(2.8), cut(6) + 0.3, 0.9); place(sfx, swirl(cut(7) - cut(6)), cut(6), 0.7); place(sfx, bubbles(1.6), at(6, 7), 0.6)
place(sfx, pop(), at(7), 0.5); place(sfx, scrape(0.7), at(8), 0.2); place(sfx, buzz(), at(8, 4), 0.4); place(sfx, whoosh(1.5, 2500, 250), cut(9), 0.8); place(sfx, thump(), at(9, 6), 0.9); [place(sfx, tick(), at(10) + 0.2 * i, 0.3) for i in range(7)]
for i in range(8): place(sfx, squeak(), at(11) + 0.13 * i, 0.12)
place(sfx, hiss(1.4), cut(11), 0.3); W = swirl(cut(17) - at(12)); place(sfx, W * np.linspace(0.3, 1, len(W)), at(12), 1.1); [place(sfx, stamp(), at(12) + 0.18 * i, 0.4) for i in range(9)]; place(sfx, splash(), cut(13) + 0.1, 0.9)
place(sfx, bang(), A, 0.7); place(sfx, siren(cut(17) - A), A, 0.42); [place(sfx, splash(), at(14) + 0.24 * i, 0.4) for i in range(8)]; place(sfx, ding(), at(15), 0.5); place(sfx, creak(1.0), at(16, 2), 0.5); place(sfx, bang(), at(16, 2) + 0.1, 0.4)
place(sfx, swirl(cut(21) - cut(17)), cut(17), 1.5); place(sfx, rumble(cut(21) - cut(17)), cut(17), 0.8); [place(sfx, horn(0.8), at(18, 2) + 0.35 * i, 0.4) for i in range(2)]; place(sfx, crash(1.2), at(18, 3), 0.7); [place(sfx, creak(0.3), cut(19) + 0.12 * i, 0.4) for i in range(5)]; [place(sfx, splash(), cut(19) + 0.5 + 0.11 * i, 0.6) for i in range(5)]
[place(sfx, beep(330 + 60 * (i % 3), 0.16), at(20) + 0.13 * i, 0.3) for i in range(8)]; place(sfx, crash(1.4), at(20, 3), 0.9); place(sfx, sea(cut(22) - cut(21), 1), cut(21), 0.7); [place(sfx, splash(), cut(21) + 0.21 * i, 0.3) for i in range(8)]
place(sfx, spindown(1.6), cut(22), 0.4); [place(sfx, squeak(), at(22, 3) + 0.14 * i, 0.22) for i in range(8)]; place(sfx, creak(0.7), cut(23), 0.6); place(sfx, ding(), at(23, 2) + 0.35, 0.7); place(sfx, crowd(1.6), at(24), 1.2); place(sfx, sea(2.0, 1), cut(25), 0.7); place(sfx, bubbles(1.2), at(26), 0.5)
for i in range(3): place(sfx, pop(), at(27 + i), 1.6); place(sfx, splash(), at(27 + i) + 0.02, 1.0); place(sfx, thump(), at(27 + i) + 0.05, 0.7)
place(sfx, gull(), at(30, 1), 0.3); place(sfx, bubbles(0.5), DUR - 0.8, 0.3)
master(ROOT, music, sfx)
