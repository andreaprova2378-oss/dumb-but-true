"""The Umbrella: cheeky harpsichord + pizzicato over a bed of rain; the drivers get a low, stomping version."""
import os, sys, json; HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, os.path.join(ROOT, "..", "paper"))
from sound import *
S, c = [], []
for w in json.load(open(ROOT + "/voice/words.json")):
    c.append(w)
    if w["word"][-1] in ".!?": S.append(c); c = []
at = lambda i, j=0: S[i][j]["start"]; end = lambda i: S[i][-1]["end"]; cut = lambda i: (end(i - 1) + at(i)) / 2
DUR = round((end(25) + 0.6) * 30) / 30; N = int(DUR * SR); music, sfx = np.zeros(N), np.zeros(N); beat = 60 / 132
def harps(m, d=0.5):
    n = int(d * SR); t = tt(n); f = m2f(m); x = sum(np.sin(2 * np.pi * f * k * t) * (0.75 ** k) for k in range(1, 9)) + 0.4 * np.sin(4 * np.pi * f * t)
    return x * np.exp(-t * 6) * env(n, 0.001, 0.05) * 0.5
def pizz(m, d=0.3): n = int(d * SR); t = tt(n); f = m2f(m); return (np.sin(2 * np.pi * f * t) + 0.4 * np.sin(4 * np.pi * f * t)) * np.exp(-t * 14) * env(n, 0.002, 0.05)
MAJ = [(48, [60, 64, 67]), (43, [59, 62, 67]), (45, [57, 60, 64]), (41, [57, 60, 65])]; MIN = [(45, [57, 60, 64]), (41, [57, 60, 65]), (38, [57, 62, 65]), (40, [56, 59, 64])]
TUNE = [76, 79, 77, 76, 74, 76, 72, None, 74, 77, 76, 74, 72, 74, 71, None]; DARK = [69, None, 72, 71, 69, None, 68, 69, 65, None, 69, 68, 64, None, 68, None]
def play(a, b, prog, tune, g=0.4, drum=0.5, up=0):
    t, k = a, 0
    while t < b - 0.04:
        root, ch = prog[(k // 8) % 4]
        if k % 2 == 0: place(music, pizz(root if k % 4 == 0 else root + 7), t, 0.9)
        else: [place(music, pizz(m + 12), t, 0.28) for m in ch]
        n = tune[k % len(tune)]
        if n: place(music, harps(n + up), t, g)
        if drum and k % 4 == 0: place(music, kick(), t, drum)
        if drum and k % 4 == 2: place(music, snare(), t, drum * 0.45)
        t += beat / 2; k += 1
H = at(0, 14) - 0.06
play(0, H, MAJ, TUNE); place(music, taiko(1.5, 48), H, 1.1); place(music, taiko(1.2, 48), H + 0.35, 1); place(music, taiko(1.5, 48), H + 0.7, 1)
play(cut(1), cut(2), MAJ, TUNE, 0.34, 0.35); play(cut(2), cut(3), MIN, DARK, 0.4, 0.4); play(cut(3), cut(5), MAJ, TUNE, 0.5, 0.6, 12)
play(cut(5), cut(6), MIN, DARK, 0.45, 0.7); play(cut(6), cut(8), MAJ, TUNE, 0.42, 0.5); play(cut(8), cut(9), MAJ, TUNE, 0.45, 0.5, 12); play(cut(9), cut(11), MIN, DARK, 0.45, 0.7)
t, k = cut(11), 0
while t < at(12): place(music, taiko(0.7 + 0.5 * (t - cut(11)) / 3.2, 58), t, 1); place(music, harps(57 + [0, 3, 6, 9][k % 4]), t, 0.35); t += beat / (1 if t < at(11, 5) else 2); k += 1
place(music, pad([57, 60, 63], 0.9), at(12), 0.6); play(at(14), cut(15), MAJ, TUNE, 0.55, 0.8, 12)
play(cut(15), cut(17), MAJ, TUNE, 0.34, 0.0); play(cut(17), cut(20), MAJ, TUNE, 0.5, 0.7)
place(music, pad([60, 64, 67], cut(21) - cut(20)), cut(20), 0.5); [place(music, harps(m), cut(20) + 0.2 + i * 0.42, 0.4) for i, m in enumerate([72, 74, 76, 79, 81])]
play(cut(21), cut(23), MAJ, TUNE, 0.55, 0.9, 12); place(music, pad([60, 64, 67, 72], 2.4), at(22), 0.8); play(cut(23), cut(25), MAJ, TUNE, 0.42, 0.5)
place(music, pad([60, 64, 67, 72], DUR - cut(25)), cut(25), 0.8); [place(music, harps(m, 1.0), cut(25) + i * 0.28, 0.5) for i, m in enumerate([72, 76, 79, 84])]
# rain bed + effects
rain = (bp(rng.standard_normal(N), 900, 9000) * 0.5 + lp(rng.standard_normal(N), 500)) * env(N, 0.02, 0.4); place(sfx, rain, 0, 0.10)
for x in [H, cut(1), cut(2), cut(3), cut(5), cut(6), cut(8), cut(9), cut(11), cut(12), cut(15), cut(17), cut(20), cut(21), cut(23), cut(25)]: place(sfx, paper_rip(), x - 0.12, 0.6)
def neigh(d=0.7): n = int(d * SR); t = tt(n); f = 900 + 500 * np.sin(np.pi * t / d) + 90 * np.sin(2 * np.pi * 17 * t); return lp(np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * 0.5 + 0.3 * rng.standard_normal(n), 3200) * env(n, 0.04, 0.3)
def hooves(a, b, g): 
    t = a
    while t < b: [place(sfx, stamp(), t + o, g * q) for o, q in ((0, 1), (0.08, 0.7), (0.17, 0.9))]; t += 0.33
hooves(H, cut(1), 0.7); place(sfx, neigh(), H + 0.1, 0.45); hooves(at(11, 3), at(12) + 0.5, 0.7); place(sfx, neigh(0.9), at(11, 11), 0.5)
for k in range(9): place(sfx, stamp(), at(0, 9) + 0.5 + k * 0.11, 0.5)
place(sfx, crowd(H - at(0, 9)), at(0, 9), 0.5); place(sfx, pop(), at(1, 7), 0.5)
for x in (at(2, 5), at(2, 7)): place(sfx, bang(), x, 0.45)
place(sfx, crowd(cut(3) - at(2)), at(2), 0.35); place(sfx, hiss(0.9), at(5, 5), 0.35)
for k in range(16): place(sfx, ding() * 0.4, cut(6) + 0.1 + k * 0.17, 0.32)
place(sfx, growl(0.6), at(9), 0.4); place(sfx, growl(0.6), at(9, 3), 0.4); place(sfx, splash(), at(10, 1), 1.0); place(sfx, splash(), at(10, 1) + 0.15, 0.7)
place(sfx, whoosh(0.8, 300, 2600), at(12) - 0.1, 0.6); place(sfx, whoosh(0.25, 3000, 600), at(13, 1), 0.5); place(sfx, stamp(), at(13, 1) + 0.12, 0.6)
t = at(14) + 0.08
while t < cut(15): place(sfx, thump(), t, 0.8); place(sfx, tick(), t, 0.3); t += 1 / 4.6
place(sfx, whoosh(0.2, 700, 3500), at(15, 2) - 0.05, 0.6); place(sfx, pop(), at(15, 2) + 0.05, 0.6)
for k in range(38): place(sfx, stamp(), cut(17) + 0.5 + k * 0.12, 0.28)
place(sfx, whoosh(0.2, 700, 3500), at(20, 6) - 0.05, 0.7); place(sfx, pop(), at(20, 6) + 0.05, 0.8); place(sfx, ding(), at(20, 6) + 0.1, 0.3)
for k in range(9): place(sfx, pop(), at(21) + 0.05 * k, 0.4)
for k in range(30): place(sfx, pop(), at(22) + rng.uniform(0, 0.75), 0.3)
place(sfx, ding(), at(24, 3), 0.5); place(sfx, stamp(), at(25) + 0.45, 0.6)
master(ROOT, music, sfx)
