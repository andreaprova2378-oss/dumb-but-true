"""Dagen H: 60s Swedish beat-pop (jangle guitar, combo organ, walking bass); the 4:50 stop strips it to a ticking clock, GO! brings the band back."""
import os, sys, json; HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, os.path.join(ROOT, "..", "paper"))
from sound import *
S, c = [], []
for w in json.load(open(ROOT + "/voice/words.json")):
    c.append(w)
    if w["word"][-1] in ".!?": S.append(c); c = []
at = lambda i, j=0: S[i][j]["start"]; end = lambda i: S[i][-1]["end"]; cut = lambda i: (end(i - 1) + at(i)) / 2
DUR = round((end(len(S) - 1) + 0.9) * 30) / 30; N = int(DUR * SR); music, sfx = np.zeros(N), np.zeros(N); beat = 60 / 132
def jangle(m, d=0.4): x = pluck(m, d, 1.3) + 0.6 * pluck(m + 12, d, 1.1); return np.tanh(1.4 * x)
def organ(ms, d): n = int(d * SR); t = tt(n); return sum(np.sin(2 * np.pi * m2f(m) * k * t) * g for m in ms for k, g in ((1, 1), (2, 0.6), (4, 0.3))) * env(n, 0.01, 0.06) * (0.85 + 0.15 * np.sin(2 * np.pi * 6 * t)) / len(ms)
def tamb(): n = int(0.1 * SR); t = tt(n); return hp(rng.standard_normal(n), 5000) * np.exp(-t * 40) * (1 + np.sign(np.sin(2 * np.pi * 60 * t)))
def whistle(d=0.5): n = int(d * SR); t = tt(n); return np.sin(2 * np.pi * (2900 + 120 * np.sign(np.sin(2 * np.pi * 28 * t))) * t) * env(n, 0.01, 0.05)
MAJ = [(43, [67, 71, 74]), (48, [67, 72, 76]), (50, [66, 69, 74]), (43, [67, 71, 74])]; MIN = [(45, [64, 69, 72]), (41, [65, 69, 72]), (43, [62, 67, 71]), (40, [64, 68, 71])]
RIFF = [79, None, 78, 76, 74, None, 76, None, 79, 81, 79, 76, 74, None, 71, None]; SLOW = [67, None, None, None, 71, None, None, None, 74, None, None, None, 71, None, None, None]
def play(a, b, prog, riff, g=0.5, drum=0.6, up=0, org=0.35):
    t, k = a, 0
    while t < b - 0.04:
        root, ch = prog[(k // 8) % 4]
        if k % 2 == 0: place(music, bass(root + (7 if k % 8 == 4 else 0) + up, beat * 0.9), t, 0.75)
        if k % 4 == 2 and org: place(music, organ([m + up for m in ch], beat * 0.9), t, org)
        n = riff[k % len(riff)]
        if n: place(music, jangle(n + up), t, g)
        if drum:
            if k % 8 in (0, 4, 5): place(music, kick(), t, drum)
            if k % 4 == 2: place(music, snare(), t, drum * 0.55)
            place(music, tamb() if k % 2 else hat(), t, 0.12)
        t += beat / 2; k += 1
CLK = (S[11][9]["end"] + at(11, 10)) / 2; GO = at(15) + 0.05; BONK = at(20, 10) + 0.05
play(0, cut(1), MAJ, SLOW, 0.4, 0.0, 0, 0.3); place(music, pad([55, 62, 67], cut(1)), 0, 0.5)
play(cut(1), cut(3), MIN, SLOW, 0.45, 0.4)
play(cut(3), cut(6), MAJ, RIFF, 0.5, 0.65)
play(cut(6), at(7, 4), MIN, SLOW, 0.4, 0.4); place(music, organ([45, 52, 57], 0.8), at(7, 4), 0.6)
play(cut(8), cut(11), MAJ, RIFF, 0.5, 0.7, 2)
play(cut(11), CLK, MAJ, RIFF, 0.6, 0.85, 5, 0.45)   # the song on TV: brighter, up a key
for k in range(int((cut(15) - CLK) / 0.5)): place(sfx, tick(), CLK + k * 0.5, 0.6)
place(music, pad([50, 57, 62], cut(15) - CLK), CLK, 0.6)
place(music, taiko(0.8, 60), at(14), 0.8); place(music, taiko(1.3, 50), GO, 1.2)
play(GO, cut(16), MAJ, RIFF, 0.6, 0.9, 5, 0.45)
play(cut(16), cut(17), MIN, SLOW, 0.5, 0.6)
play(cut(17), BONK, MAJ, RIFF, 0.5, 0.7, 0)
place(music, organ([55, 59, 62, 67], DUR - BONK - 0.3), BONK + 0.3, 0.6); [place(music, jangle(m, 1.0), BONK + 0.3 + 0.1 * i, 0.5) for i, m in enumerate((67, 71, 74, 79))]
# effects on the picture
for i in range(1, len(S)):
    if i not in (13, 15): place(sfx, paper_rip(), cut(i) - 0.12, 0.45)
place(sfx, paper_rip(), CLK - 0.12, 0.45); place(sfx, paper_rip(), at(13) - 0.27, 0.45); place(sfx, rumble(cut(3)), 0, 0.25); place(sfx, squeak(), 0.05, 0.4)
place(sfx, pop(), at(0, 5), 0.5); place(sfx, bang(), at(1, 4), 0.3); place(sfx, pop(), at(1, 5), 0.5)
place(sfx, crowd(1.4), at(2), 0.3); place(sfx, pop(), at(3, 6), 0.4); place(sfx, pop(), at(3, 13), 0.4); place(sfx, bang(), at(3, 12), 0.35)
place(sfx, rumble(3.0), cut(5), 0.3); place(sfx, horn(1.2), at(5, 7), 0.7); place(sfx, whoosh(0.5, 300, 2000), at(5, 9), 0.5)
place(sfx, crowd(0.8), at(6), 0.25); place(sfx, crowd(1.4), at(7, 4), 0.9); place(sfx, pop(), at(7), 0.5)
place(sfx, scrape(0.8), at(8, 1), 0.4); place(sfx, bang(), at(8, 2) + 0.05, 0.6); place(sfx, crowd(0.6), at(8, 2) + 0.1, 0.3)
for k in range(14): place(sfx, pop(), cut(9) + k * 0.12, 0.35)
place(sfx, scrape(1.5), cut(10), 0.35); place(sfx, bang(), at(10, 4), 0.4); place(sfx, ding(), at(10, 4) + 0.05, 0.35)
place(sfx, crowd(1.0), cut(11), 0.2); place(sfx, ding(), at(11, 12), 0.5)
for k in range(10): place(sfx, squeak(), at(12) + 0.04 * k, 0.15)
place(sfx, rumble(cut(14) - at(13)), at(13), 0.3); place(sfx, ding(), at(14), 0.6); place(sfx, whistle(0.5), GO - 0.05, 0.5)
for k in range(4): place(sfx, whoosh(0.5, 300, 1800), GO + 0.15 + 0.2 * k, 0.45)
place(sfx, crowd(1.2), at(16, 2), 0.3); place(sfx, pop(), at(16, 6), 0.4); place(sfx, whoosh(0.7, 2000, 300), at(17, 1), 0.4); place(sfx, ding(), at(17, 3), 0.4)
place(sfx, pop(), at(18, 1), 0.4); place(sfx, pop(), at(18, 4), 0.4); place(sfx, squeak(), at(19, 2), 0.3); [place(sfx, ding(), at(19, 6) + 0.18 * k, 0.25) for k in range(2)]
place(sfx, pop(), cut(20) + 0.05, 0.4); place(sfx, crash(1.2), BONK, 0.7); place(sfx, bang(), BONK, 0.8); place(sfx, horn(0.5), BONK + 0.15, 0.3); place(sfx, crowd(1.0), BONK + 0.7, 0.5)
master(ROOT, music, sfx)
