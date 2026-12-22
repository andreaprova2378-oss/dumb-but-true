"""The King Who Tried to Prove Coffee Kills: baroque court (harpsichord minuet, bassoon, timpani), tick-tock waits, a waltz at the masked ball."""
import os, sys, json; HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, os.path.join(ROOT, "..", "paper"))
from sound import *
S, c = [], []
for w in json.load(open(ROOT + "/voice/words.json")):
    c.append(w)
    if w["word"][-1] in ".!?": S.append(c); c = []
at = lambda i, j=0: S[i][j]["start"]; end = lambda i: S[i][-1]["end"]; cut = lambda i: (end(i - 1) + at(i)) / 2
L = len(S) - 1; DUR = round((end(L) + 0.8) * 30) / 30; N = int(DUR * SR); music, sfx = np.zeros(N), np.zeros(N)
_H = {}
def harp(m, d=0.5):  # harpsichord: bright pluck + octave, quick decay
    k = (m, d)
    if k not in _H: x = pluck(m, d, 1.35) + 0.45 * pluck(m + 12, d, 1.2); _H[k] = hp(x, 180) * env(len(x), 0.001, 0.04)
    return _H[k]
def bassoon(m, d): n = int(d * SR); t = tt(n); f = m2f(m) * (1 + 0.004 * np.sin(2 * np.pi * 5 * t)); ph = np.cumsum(f) / SR; x = np.sign(np.sin(2 * np.pi * ph)) * 0.5 + np.sin(2 * np.pi * ph); return bp(x, 90, 1300) * env(n, 0.03, 0.08) * 0.7
def timp(g=1.0, f=70): n = int(0.8 * SR); t = tt(n); return g * (np.sin(2 * np.pi * np.cumsum(f * (1 + 0.15 * np.exp(-t * 20))) / SR) * np.exp(-t * 4) + 0.2 * lp(rng.standard_normal(n), 400) * np.exp(-t * 30))
def trumpet(m, d): n = int(d * SR); t = tt(n); f = m2f(m); ph = np.cumsum(f * (1 + 0.003 * np.sin(2 * np.pi * 6 * t))) / SR; x = sum(np.sin(2 * np.pi * k * ph) / k ** 0.8 for k in range(1, 9)); return lp(x, 4200) * env(n, 0.02, 0.06) * 0.5
# minuet: (bass, chord tones) per bar of 3 beats
MIN = [(50, [62, 66, 69]), (45, [61, 64, 69]), (47, [62, 66, 71]), (45, [61, 64, 67]), (43, [59, 62, 67]), (45, [61, 64, 69]), (50, [62, 66, 69]), (45, [61, 64, 69])]
DM = [(50, [62, 65, 69]), (45, [61, 64, 69]), (46, [62, 65, 70]), (45, [61, 64, 67])]
MEL = [74, 76, 78, 79, 78, 76, 74, 73, 71, 73, 74, 76, 74, None, 69, 71, 73, 74, 76, 74, 73, 74, None, None]
def minuet(a, b, prog=MIN, bpm=150, g=0.5, up=0, mel=0.5, drums=0.0):
    t, k, q = a, 0, 60 / bpm
    while t < b - 0.03:
        bass_m, ch = prog[(k // 3) % len(prog)]
        if k % 3 == 0: place(music, harp(bass_m + up - 12, 0.7), t, g * 0.9); place(music, bassoon(bass_m + up - 12, q * 0.9), t, g * 0.35)
        else: place(music, harp(ch[k % 3] + up, 0.35), t, g * 0.5); place(music, harp(ch[(k + 1) % 3] + up, 0.35), t + 0.01, g * 0.4)
        n = MEL[k % len(MEL)]
        if mel and n: place(music, harp(n + up, 0.4), t, mel * g); place(music, harp(n + up + (2 if k % 2 else -1), 0.25), t + q / 2, mel * g * 0.6)
        if drums and k % 3 == 0: place(music, kick(), t, drums); 
        if drums and k % 3 == 2: place(music, hat(), t, drums * 0.6)
        t += q; k += 1
def tick_tock(a, b, step, g=0.5):
    t, k = a, 0
    while t < b: place(sfx, tick() if k % 2 == 0 else tick() * 0.6, t, g); place(music, bassoon(38 + (5 if k % 4 > 1 else 0), step * 0.8), t, 0.35); t += step; k += 1; step = max(0.11, step * 0.95)
def fanfare(t0, notes, d=0.16, g=0.6): [place(music, trumpet(m, d * 1.4), t0 + i * d, g) for i, m in enumerate(notes)]
def waltz(a, b, g=0.5):
    t, k, q = a, 0, 60 / 180
    while t < b - 0.03:
        ch = [(55, [67, 71, 74]), (50, [66, 69, 72]), (55, [67, 71, 74]), (48, [64, 67, 72])][(k // 3) % 4]
        place(music, harp(ch[0] - 12, 0.6) if k % 3 == 0 else harp(ch[1][1], 0.3) + harp(ch[1][2], 0.3), t, g); place(music, glock(ch[1][k % 3] + 12, 0.4), t, g * 0.35); t += q; k += 1
# ---- music ----
minuet(0, cut(3), DM, 168, 0.5, 0, 0.5); place(music, timp(1.0), at(1), 0.8); place(music, timp(1.0, 60), at(1, 1), 0.9)
fanfare(cut(3), [62, 66, 69, 74], 0.13); minuet(cut(3) + 0.4, cut(6), MIN, 150, 0.5, 0, 0.6)
[place(music, bassoon(m, 0.45), cut(6) + 0.42 * k, 0.6) for k, m in enumerate((38, 41, 43, 44, 43, 41, 38, 37, 38, 41))]; place(music, pad([50, 53, 57], cut(9) - cut(6)), cut(6), 0.5)
place(music, timp(1.2, 55), at(8, 1), 1.0); [place(music, harp(m, 0.6), at(9) + 0.15 * k, 0.4) for k, m in enumerate((62, 65, 69, 72))]
minuet(cut(10), cut(11), MIN, 170, 0.55, 0, 0.6, 0.4); place(music, pad([50, 53, 56], cut(12) - cut(11)), cut(11), 0.6); place(music, timp(1.0, 50), at(11, 3), 0.8)
minuet(cut(12), cut(14), MIN, 210, 0.5, 0, 0.55, 0.5); minuet(cut(14), cut(16), MIN, 100, 0.4, 5, 0.5)
minuet(cut(16), cut(18), MIN, 140, 0.45, 0, 0.45); tick_tock(cut(18), cut(21) - 0.1, 0.42)
place(sfx, snare_roll(at(21, 3) - cut(21)), cut(21), 0.6); place(music, timp(1.3, 50), at(21, 3), 1.0); place(music, pad([50, 53, 56, 62], 1.0), at(21, 3), 0.7)
for i, t0 in enumerate((at(22, 1), at(23, 3))): [place(music, bassoon(m, 0.35), t0 + 0.2 * k, 0.6) for k, m in enumerate((45, 44, 43, 38) if i else (50, 49, 48, 43))]
waltz(cut(24), at(25) - 0.02, 0.5); place(music, pad([46, 49, 53], cut(26) - at(25)), at(25) + 0.3, 0.6)
place(music, pad([50, 53, 57, 62], cut(28) - cut(26)), cut(26), 0.75); [place(music, harp(m, 0.8), cut(26) + 0.5 * k, 0.4) for k, m in enumerate((74, 72, 70, 69, 67, 65))]
[place(music, harp(m, 0.3), cut(28) + 0.22 * k, 0.4) for k, m in enumerate((62, 63, 64, 65))]
fanfare(at(29), [62, 66, 69, 74, 74, 78, 81], 0.12, 0.65); minuet(at(29) + 0.85, cut(30), MIN, 190, 0.55, 0, 0.6, 0.5)
minuet(cut(30), cut(31), MIN, 160, 0.5, 2, 0.6, 0.6); place(music, pad([62, 66, 69, 74], 0.9), at(31), 0.6); [place(music, harp(m, 0.6), at(32) + 0.1 * k, 0.5) for k, m in enumerate((62, 66, 69, 74, 78))]
# ---- effects ----
for i in range(1, L + 1):
    if i not in (2, 8, 11, 13, 15, 19, 20, 23, 25, 27, 29, 32): place(sfx, whoosh(0.22, 700, 2600), cut(i) - 0.13, 0.3)
place(sfx, bubbles(2.2), 0.1, 0.35); place(sfx, gag_snd(0.3), at(0, 12), 0.3)
for t0 in (at(1) - 0.02, at(1) + 0.2, at(1, 1)): place(sfx, thump(), t0, 0.9); place(sfx, ding() * 0.4, t0 + 0.02, 0.25)
[place(sfx, paper_rip(0.1), at(2) + k / 9, 0.35) for k in range(8)]
place(sfx, hiss(0.8), at(3, 4), 0.4); place(sfx, crash(1.0)[: int(0.8 * SR)], at(3, 4) + 0.45, 0.4)
for j in (5, 7, 9): place(sfx, pop(), at(4, j), 0.5)
place(sfx, gag_snd(0.3), at(4, 5) + 0.05, 0.4); place(sfx, buzz(), at(4, 9), 0.25); place(sfx, ding(), at(5, 3), 0.4)
t = cut(6)
while t < at(6, 7): place(sfx, stamp() * 0.4, t, 0.4); t += 0.3
place(sfx, squeak(), at(6, 8), 0.3); place(sfx, pop(), at(7, 1), 0.4); place(sfx, stamp(), at(8, 1), 1.2); place(sfx, paper_rip(), at(9, 5) - 0.1, 0.4)
place(sfx, crowd(0.9), at(10), 0.4); place(sfx, scrape(0.4), at(11, 3), 0.3)
place(sfx, pop(), at(12, 3), 0.4); place(sfx, bubbles(0.8), at(12, 2), 0.3)
for t0 in (at(13) - 0.02, at(13, 1), at(13, 2) + 0.05): place(sfx, thump(), t0, 0.8)
place(sfx, pop(), at(14, 3), 0.4); [place(sfx, ding() * 0.3, t0, 0.3) for t0 in (at(15) - 0.02, at(15, 1), at(15, 2) + 0.05)]
place(sfx, stamp(), at(16, 2), 0.7); [place(sfx, scrape(0.25), at(17, 7) + 0.3 * k, 0.2) for k in range(3)]; place(sfx, pop(), at(17, 9), 0.5)
[place(sfx, paper_rip(0.1), cut(19) + 0.13 * k, 0.25) for k in range(16)]
for t0 in (at(22, 1), at(23, 3)): place(sfx, thump(), t0, 1.0); place(sfx, scrape(0.3), t0, 0.3)
place(sfx, bang(), at(25), 1.6); place(sfx, crowd(0.8), at(25) + 0.15, 0.5); place(sfx, thump(), at(25) + 0.5, 0.6)
place(sfx, thump(), at(26, 5), 0.9); place(sfx, ding() * 0.5, at(27), 0.3); place(sfx, crowd(0.8), at(30, 4), 0.35); place(sfx, ding(), at(32, 2), 0.4)
master(ROOT, music, sfx)
