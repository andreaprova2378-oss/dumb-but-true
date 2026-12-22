"""People Mailed Their Kids: a tuba-and-clarinet parade with sleigh bells; music box for the baby, train rhythm for the girl, chaos at the end."""
import os, sys, json; HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, os.path.join(ROOT, "..", "paper"))
from sound import *
S, c = [], []
for w in json.load(open(ROOT + "/voice/words.json")):
    c.append(w)
    if w["word"][-1] in ".!?": S.append(c); c = []
at = lambda i, j=0: S[i][j]["start"]; end = lambda i: S[i][-1]["end"]; cut = lambda i: (end(i - 1) + at(i)) / 2
DUR = round((end(23) + 1.0) * 30) / 30; N = int(DUR * SR); music, sfx = np.zeros(N), np.zeros(N); beat = 60 / 124
def tuba(m, d=0.24): n = int(d * SR); t = tt(n); f = m2f(m); return lp(sum(np.sin(2 * np.pi * f * k * t) / k for k in range(1, 7)), 700) * env(n, 0.012, 0.07)
def clar(m, d=0.22): n = int(d * SR); t = tt(n); f = m2f(m) * (1 + 0.004 * np.sin(2 * np.pi * 5.5 * t)); ph = 2 * np.pi * np.cumsum(f) / SR; return (np.sin(ph) + 0.42 * np.sin(3 * ph) + 0.18 * np.sin(5 * ph)) * env(n, 0.015, 0.05)
def bells(): n = int(0.13 * SR); t = tt(n); return sum(np.sin(2 * np.pi * f * t) for f in (4100, 5230, 6170)) * np.exp(-t * 34) / 3
MAJ = [(41, [57, 60, 65]), (36, [55, 58, 64]), (41, [57, 60, 65]), (46, [58, 62, 65])]; MIN = [(38, [57, 62, 65]), (45, [57, 61, 64]), (38, [57, 62, 65]), (43, [58, 62, 67])]
TUNE = [77, None, 76, 77, 81, None, 77, None, 79, 77, 76, 74, 72, None, 76, None, 77, None, 76, 77, 84, None, 81, None, 82, 81, 79, 76, 77, None, None, None]; DARK = [62, None, 65, 64, 62, None, 69, None, 68, 69, 68, 65, 61, None, 57, None]
def parade(a, b, prog=MAJ, tune=TUNE, g=0.4, bpm=1.0, up=0, drum=0.35, bell=0.25):
    t, k, q = a, 0, beat / 2 / bpm
    while t < b - 0.04:
        root, ch = prog[(k // 8) % 4]
        if k % 4 == 0: place(music, tuba(root if k % 8 == 0 else root - 5), t, 0.75)
        if k % 4 == 2: [place(music, clar(m, 0.1), t, 0.13) for m in ch]
        n = tune[k % len(tune)]
        if n: place(music, clar(n + up, q * 1.7), t, g)
        if drum and k % 4 == 0: place(music, kick(), t, drum)
        if drum and k % 4 == 2: place(music, snare(), t, drum * 0.45)
        if bell and k % 2 == 0: place(music, bells(), t, bell)
        t += q; k += 1
def box_(a, b, tune, g=0.35, q=beat / 2):
    t, k = a, 0
    while t < b - 0.05:
        n = tune[k % len(tune)]
        if n: place(music, glock(n + 12, 0.7), t, g); place(music, glock(n, 0.7), t, g * 0.5)
        t += q; k += 1
parade(0, cut(1)); box_(cut(1), cut(3), TUNE, 0.4); parade(cut(3), cut(7), MAJ, TUNE, 0.42); parade(cut(7), cut(8), MIN, DARK, 0.36, 0.9, 12, 0.12, 0); box_(cut(8), cut(9), TUNE, 0.38)
t = cut(9)
while t < at(9, 3): place(music, hat(), t, 0.25); place(music, tuba(48, 0.1), t, 0.4); t += beat / 2
[place(music, clar(m, 0.5), at(9, 3), 0.3) for m in (65, 69, 72)]
parade(cut(10), cut(12), MAJ, TUNE, 0.42, 1.08); box_(cut(12), cut(13), TUNE, 0.35); parade(cut(12), cut(13), MAJ, TUNE, 0.4, 1.0, 12, 0.4, 0.4); parade(cut(13), cut(14), MAJ, TUNE, 0.4, 1.1)
parade(cut(14), cut(15), MIN, DARK, 0.36, 0.9, 12, 0.15, 0.2); parade(cut(15), at(15, 12), MAJ, TUNE, 0.42, 1.05)
R = at(15, 12); parade(R, cut(16), MAJ, TUNE, 0.42, 1.25, 0, 0.45, 0.3)
parade(cut(16), at(16, 7), MIN, DARK, 0.4, 0.9, 0, 0.2, 0); [place(music, tuba(m, 0.9), at(16, 7), 0.5) for m in (38, 44)]; [place(music, taiko(1.5, 45), x, 1) for x in (at(17, 2), at(16, 7))]
place(music, pad([50, 56, 62], cut(19) - at(17, 3)), at(17, 3), 0.5); parade(cut(19), cut(21), MAJ, TUNE, 0.45, 1.2, 0, 0.5, 0.3); parade(cut(21), cut(22), MIN, DARK, 0.36, 0.9, 12, 0.2, 0.2); box_(cut(22), cut(23), TUNE, 0.42)
parade(cut(23), DUR - 0.5, MAJ, TUNE, 0.5, 1.5, 0, 0.65, 0.35); [place(music, clar(m, 0.45), DUR - 0.5, 0.3) for m in (65, 69, 72, 77)]; place(music, tuba(41, 0.45), DUR - 0.5, 0.9); place(music, kick(), DUR - 0.5, 0.8)
# effects
for i in [1, 3, 4, 5, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 20, 21, 22, 23]: place(sfx, paper_rip(), cut(i) - 0.12, 0.4)
wind = (bp(rng.standard_normal(N), 300, 1200) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.2 * tt(N)))); place(sfx, wind, 0, 0.05)
def coo(d=0.35): n = int(d * SR); t = tt(n); f = 520 + 170 * np.sin(np.pi * t / d); return lp(np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.4 * np.sin(4 * np.pi * np.cumsum(f) / SR), 2600) * env(n, 0.05, 0.12)
def giggle(): 
    x = np.zeros(int(0.6 * SR)); [place(x, coo(0.09) * 1.2, i * 0.11) for i in range(5)]; return x
def crunch(): n = int(0.13 * SR); t = tt(n); return bp(rng.standard_normal(n), 1500, 7000) * np.exp(-t * 28) * (rng.random(n) > 0.5)
def steps(a, b, g=0.5, r=0.33):
    t = a
    while t < b: place(sfx, crunch(), t, g); t += r
def whistle(d=0.8): n = int(d * SR); t = tt(n); return sum(np.sin(2 * np.pi * f * (1 + 0.004 * np.sin(2 * np.pi * 6 * t)) * t) for f in (587, 740, 880)) / 3 * env(n, 0.06, 0.25) + 0.15 * bp(rng.standard_normal(n), 800, 4000) * env(n, 0.05, 0.2)
steps(0, cut(1)); place(sfx, giggle(), at(0, 4) + 0.1, 0.5); place(sfx, coo(), at(1), 0.45); place(sfx, ding(), at(2, 4), 0.45); place(sfx, giggle(), at(2, 5), 0.4); place(sfx, stamp(), at(3, 3), 1.2); place(sfx, thump(), at(3, 3), 0.9)
[place(sfx, stamp(), at(4, 2) + 0.1 + 0.2 * k, 0.8) for k in range(15)]; place(sfx, whoosh(0.4, 300, 1800), at(4, 2) - 0.2, 0.5); place(sfx, thump(), at(5), 0.5); place(sfx, ding(), at(6, 2), 0.4)
place(sfx, scrape(0.7), at(7, 4), 0.18); place(sfx, giggle(), at(8, 1), 0.4); place(sfx, coo(), at(8, 5), 0.5); place(sfx, spindown(0.9)[: int(0.5 * SR)] * 0, 0, 0); [place(sfx, squeak(), cut(9) + 0.1 + 0.2 * k, 0.25) for k in range(3)]; place(sfx, ding(), at(9, 2), 0.6)
place(sfx, stamp(), at(10, 3), 1.4); place(sfx, thump(), at(10, 3), 1.0); [place(sfx, ding() * 0.6, at(10, 4) + 0.12 * k, 0.4) for k in range(3)]; place(sfx, stamp(), at(10, 7), 1.0); place(sfx, giggle(), at(10, 9), 0.35)
steps(cut(11), cut(12), 0.55, 0.3); place(sfx, ding(), at(12), 0.5); place(sfx, giggle(), at(12, 1), 0.5); [place(sfx, pop(), at(12) + 0.13 * k, 0.3) for k in range(6)]; place(sfx, whoosh(0.4, 500, 2500), at(13, 1), 0.4); place(sfx, crowd(1.3), at(13, 2), 0.45)
place(sfx, hiss(1.2), cut(14), 0.35); place(sfx, buzz(), at(14, 10), 0.35)
for j in (2, 3, 4, 7, 9): place(sfx, stamp(), at(15, j), 1.0); place(sfx, pop(), at(15, j), 0.3)
place(sfx, whistle(), R - 0.1, 0.7); place(sfx, whistle(0.45), R + 0.75, 0.6); t = R; k = 0
while t < cut(16): place(sfx, lp(rng.standard_normal(int(0.12 * SR)), 1800) * np.exp(-tt(int(0.12 * SR)) * 26), t, (0.7 if k % 4 == 0 else 0.4) * (1 if t < at(15, 18) else 0.45)); t += 0.125; k += 1
[place(sfx, squeak(), at(15, 20) + 0.25 * k, 0.22) for k in range(6)]; place(sfx, snip(), at(16), 0.5); place(sfx, growl(0.7), at(16, 7), 0.6); place(sfx, hiss(0.6), at(16, 7) + 0.1, 0.4)
place(sfx, bang(), at(17, 2), 1.0); place(sfx, stamp(), at(17, 2), 1.4); place(sfx, tick(), at(18, 2) + 0.2, 0.3); [place(sfx, pop(), at(19) + 0.07 * k, 0.5) for k in range(3)]; place(sfx, giggle(), at(19) + 0.1, 0.5)
[place(sfx, stamp(), at(20, 2) + 0.12 * k, 0.4) for k in range(18)]; place(sfx, ding(), at(20, 9), 0.5); place(sfx, whistle(0.4), at(20, 3), 0.3); place(sfx, gag_snd(0.4), at(21, 1), 0.2)
place(sfx, flies(1.8), cut(22), 0.18); [place(sfx, squeak(), at(22, 4) + 0.22 * k, 0.35) for k in range(6)]; place(sfx, stamp(), at(22, 6), 1.0)
place(sfx, crash(2.0), cut(23), 0.6); [place(sfx, splash(), cut(23) + 0.12 + 0.32 * k, 0.6) for k in range(5)]; [place(sfx, giggle(), cut(23) + 0.2 + 0.42 * k, 0.5) for k in range(6)]; [place(sfx, stamp(), cut(23) + 0.1 * k, 0.4) for k in range(24)]; place(sfx, bang(), at(23, 5), 0.5); place(sfx, giggle(), DUR - 0.65, 0.6)
master(ROOT, music, sfx)
