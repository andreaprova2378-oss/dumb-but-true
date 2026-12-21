"""They Blew Up a Whale: 70s surf-funk (twangy guitar, organ, cowbell); the countdown strips it to a heartbeat, the boom kills it."""
import os, sys, json; HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, os.path.join(ROOT, "..", "paper"))
from sound import *
S, c = [], []
for w in json.load(open(ROOT + "/voice/words.json")):
    c.append(w)
    if w["word"][-1] in ".!?": S.append(c); c = []
at = lambda i, j=0: S[i][j]["start"]; end = lambda i: S[i][-1]["end"]; cut = lambda i: (end(i - 1) + at(i)) / 2
DUR = round((end(30) + 0.9) * 30) / 30; N = int(DUR * SR); music, sfx = np.zeros(N), np.zeros(N); beat = 60 / 138
def twang(m, d=0.5): x = koto(m, d); t = tt(len(x)); return np.tanh(1.8 * x) * (0.72 + 0.28 * np.sin(2 * np.pi * 9 * t))
def organ(ms, d): n = int(d * SR); t = tt(n); return sum(np.sin(2 * np.pi * m2f(m) * k * t) * g for m in ms for k, g in ((1, 1), (2, 0.5), (3, 0.25))) * env(n, 0.008, 0.05) * (0.85 + 0.15 * np.sin(2 * np.pi * 6.5 * t)) / len(ms)
def cow(): n = int(0.12 * SR); t = tt(n); return bp(np.sign(np.sin(2 * np.pi * 562 * t)) + np.sign(np.sin(2 * np.pi * 845 * t)), 500, 4000) * np.exp(-t * 32)
MAJ = [(40, [64, 68, 71]), (45, [64, 69, 73]), (47, [63, 66, 71]), (45, [64, 69, 73])]; MIN = [(40, [64, 67, 71]), (41, [65, 69, 72]), (43, [62, 67, 71]), (47, [63, 66, 71])]
RIFF = [64, None, 68, 71, 73, None, 71, 68, 69, None, 73, 76, 75, 71, 66, None]; SNEAK = [52, None, 55, None, 53, None, 52, 50, 52, None, 58, None, 57, None, 53, None]
def play(a, b, prog, riff, g=0.5, drum=0.6, up=0):
    t, k = a, 0
    while t < b - 0.04:
        root, ch = prog[(k // 8) % 4]
        if k % 2 == 0 or k % 8 == 5: place(music, bass(root + (12 if k % 8 == 6 else 0), beat * 0.9), t, 0.75)
        if k % 4 == 2: place(music, organ(ch, 0.16), t, 0.42)
        n = riff[k % len(riff)]
        if n: place(music, twang(n + up), t, g)
        if drum:
            if k % 8 in (0, 3): place(music, kick(), t, drum)
            if k % 4 == 2: place(music, snare(), t, drum * 0.55)
            place(music, hat(), t, 0.12)
            if k % 4 == 0: place(music, cow(), t, drum * 0.16)
        t += beat / 2; k += 1
play(0, cut(3), MAJ, RIFF, 0.55, 0.7); play(cut(3), cut(4), MIN, SNEAK, 0.5, 0.5, 12); play(cut(4), at(5), MAJ, RIFF, 0.35, 0.0)
play(at(5), cut(7), MAJ, RIFF, 0.55, 0.8); play(cut(7), cut(8), MIN, SNEAK, 0.55, 0.4); play(cut(8), cut(10), MAJ, RIFF, 0.4, 0.5, 12); play(cut(10), at(11), MIN, SNEAK, 0.5, 0.55, 12)
for i, t in enumerate((at(11), at(12), at(13))): place(music, taiko(1.1 + 0.2 * i, 50), t, 1); place(music, taiko(0.7, 50), t + 0.22, 1); place(music, organ([52 + i, 58 + i], 0.5), t, 0.35); place(sfx, beep(900 + 150 * i, 0.1), t, 0.3)
B = at(14) - 0.05; place(music, taiko(1.8, 42), B, 1.4)
play(at(15), at(16), MAJ, RIFF, 0.6, 0.9, 12); place(music, pad([52, 58, 64], at(17) - at(16)), at(16), 0.7); place(music, organ([40, 46], at(17) - at(16)), at(16), 0.25)
play(cut(17), cut(20), MIN, [64, 64, 67, 64, 70, 64, 67, 65], 0.55, 0.9); play(cut(20), at(20, 14), MIN, [76, None, 74, None, 73, None, 72, None, 71, None, 70, None], 0.4, 0.45)
HIT = at(20, 15) + 0.02; place(music, taiko(1.8, 42), HIT, 1.4); place(music, organ([40, 47, 52], 0.5), HIT, 0.5)
place(music, twang(64, 0.9), at(21), 0.5); place(music, twang(63, 1.2), at(21, 2), 0.5); [place(music, organ([m, m + 4, m + 7], 0.34), at(22) + 0.05 + i * 0.36, 0.42) for i, m in enumerate((55, 54, 53, 52))]
play(cut(24), cut(25), MAJ, RIFF, 0.55, 0.75, 12); play(cut(25), at(26), MAJ, RIFF, 0.35, 0.3, 12); play(cut(27), cut(29), MIN, SNEAK, 0.5, 0.45, 12)
play(cut(29), at(30, 4) - 0.02, MAJ, RIFF, 0.55, 0.75); place(music, organ([52, 59, 64, 68, 71], DUR - at(30, 4)), at(30, 4), 0.6); place(music, taiko(1.4, 50), at(30, 4), 1); [place(music, twang(m, 1.2), at(30, 4) + 0.12 * i, 0.5) for i, m in enumerate((64, 68, 71, 76))]
# effects on the picture
place(sfx, sea(DUR), 0, 0.22)
for i in [1, 3, 4, 6, 7, 8, 10, 12, 13, 15, 17, 19, 20, 21, 22, 24, 25, 27, 29, 30]: place(sfx, paper_rip(), cut(i) - 0.12, 0.45)
place(sfx, hiss(1.2), 0, 0.3); place(sfx, flies(1.4), 0.1, 0.12)
for k in range(10): place(sfx, stamp(), 0.62 + k * 0.055, 0.5); place(sfx, thump(), 0.62 + k * 0.055, 0.25)
for k in range(8): place(sfx, stamp(), cut(1) + k * 0.11, 0.5)
place(sfx, bang(), at(1, 5), 0.35); place(sfx, bang(), at(3, 2), 0.35); place(sfx, hiss(1.2), cut(3), 0.2); place(sfx, ding(), at(4, 3), 0.35)
for k in range(20): place(sfx, stamp(), at(5) + 0.2 + k * 0.035, 0.7); place(sfx, thump(), at(5) + 0.2 + k * 0.035, 0.3)
place(sfx, crowd(0.9), at(6), 0.45); place(sfx, pop(), at(6, 1), 0.5); place(sfx, thump(), at(7, 4), 0.8); place(sfx, flies(1.9), at(7, 6), 0.3); [place(sfx, pop(), at(7, 9) + 0.07 * k, 0.35) for k in range(3)]
for j, m in ((0, 0.5), (2, 0.6), (6, 0.5)): place(sfx, scrape(0.7), at(9, j), 0.25)
place(sfx, bang(), at(9, 2), 0.3); place(sfx, gull(), at(9, 7), 0.35)
for k in range(17): place(sfx, stamp(), cut(10) + k * 0.12, 0.35)
place(sfx, gull(), at(13) + 0.1, 0.35)
for g, f in ((1.7, crash(3.0)), (1.5, bang()), (1.2, boom(2.2)), (1.0, thunder())): place(sfx, f, B, g)
place(sfx, crowd(1.3), at(15), 0.9); [place(sfx, ding() * 0.4, at(15) + 0.1 + k * 0.1, 0.25) for k in range(6)]
def fall(d=0.7): n = int(d * SR); t = tt(n); return np.sin(2 * np.pi * np.cumsum(1900 - 1300 * t / d) / SR) * env(n, 0.08, 0.05)
def splat(): return splash()[: int(0.4 * SR)] * env(int(0.4 * SR), 0.002, 0.15) + 0.8 * thump()[: int(0.4 * SR)]
place(sfx, fall(1.1), at(16, 1), 0.4)
for k in range(9): place(sfx, fall(0.6), at(17) + k * 0.33, 0.22); place(sfx, splat(), at(17) + 0.45 + k * 0.33, 0.55)
place(sfx, crowd(3.0), at(18), 0.5)
for k in range(11): place(sfx, stamp(), cut(19) + k * 0.11, 0.5)
for k in range(4): place(sfx, splat(), cut(19) + 0.25 + k * 0.33, 0.7)
for k in range(5): place(sfx, whoosh(0.7, 500, 1500), cut(20) + k * 0.6, 0.45)
[place(sfx, ding(), at(20, 12) + 0.25 * k, 0.3) for k in range(2)]; place(sfx, fall(0.55), HIT - 0.55, 0.5); place(sfx, crash(1.8), HIT, 1.2); place(sfx, bang(), HIT, 1.2); place(sfx, splat(), HIT, 1.0); [place(sfx, snip(), HIT + 0.05 + 0.04 * k, 0.4) for k in range(9)]; place(sfx, horn(1.1), HIT + 0.15, 0.35)
place(sfx, flies(1.0), at(21), 0.2); place(sfx, squeak(), at(22) + 0.5, 0.2); [place(sfx, snip(), at(22) + 0.2 * k, 0.15) for k in range(8)]; place(sfx, pop(), at(23, 5), 0.6)
place(sfx, crowd(1.2), at(24, 1), 0.35); place(sfx, whoosh(0.3, 400, 2400), at(24, 10) - 0.15, 0.6); place(sfx, bang(), at(24, 10) + 0.05, 0.4); [place(sfx, ding(), at(24, 10) + 0.15 * k, 0.35) for k in range(3)]
[place(sfx, gull(), at(25) + 0.33 * k, 0.4) for k in range(3)]; place(sfx, bang(), at(26), 0.9); [place(sfx, gull(), at(26) + 0.1 + 0.17 * k, 0.4) for k in range(5)]; [place(sfx, whoosh(0.18, 500, 1500), at(26) + 0.1 + 0.11 * k, 0.3) for k in range(8)]
place(sfx, thump(), at(27), 0.6); place(sfx, flies(1.0), at(27, 2), 0.2); place(sfx, bang(), at(28), 0.3) #place(sfx, lp(rng.standard_normal(int(1.1 * SR)), 220) * (0.6 + 0.4 * np.sign(np.sin(2 * np.pi * 21 * tt(int(1.1 * SR))))) * env(int(1.1 * SR), 0.1, 0.2) * 3, cut(29), 0.6)
[place(sfx, pop(), at(29, 3) + 0.034 * k, 0.3) for k in range(41)]; [place(sfx, snip(), at(30, 3) + 0.05 * k, 0.5) for k in range(3)]; place(sfx, ding(), at(30, 4), 0.5); place(sfx, gull(), DUR - 0.7, 0.25)
master(ROOT, music, sfx)
