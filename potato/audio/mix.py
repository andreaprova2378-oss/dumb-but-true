"""Potato king: a small Prussian marching band (fife, tuba, snare, glockenspiel) that turns into tiptoe pizzicato and a crooked waltz at night."""
import os, sys, json; HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, os.path.join(ROOT, "..", "paper"))
from sound import *
S, c = [], []
for w in json.load(open(ROOT + "/voice/words.json")):
    c.append(w)
    if w["word"][-1] in ".!?": S.append(c); c = []
at = lambda i, j=0: S[i][min(j, len(S[i]) - 1)]["start"]; end = lambda i: S[i][-1]["end"]; cut = lambda i: (end(i - 1) + at(i)) / 2 if i else 0
DUR = round((end(len(S) - 1) + 0.8) * 30) / 30; N = int(DUR * SR); music, sfx = np.zeros(N), np.zeros(N); BT = 60 / 118
def tuba(m, d=0.3): n = int(d * SR); t = tt(n); f = m2f(m); return lp(sum(np.sin(2 * np.pi * f * k * t) / k for k in (1, 2, 3, 4)), 700) * env(n, 0.02, 0.08)
def fife(m, d): return flute(m, d, 0.45)
def pizz(m, d=0.22): return koto(m, d) * 0.9
def horns(ms, d=0.35): n = int(d * SR); t = tt(n); return lp(sum(2 * ((m2f(m) * t) % 1) - 1 for m in ms), 1500) / len(ms) * env(n, 0.03, 0.1) * 0.8
def msnare(g=1): n = int(0.09 * SR); t = tt(n); return g * bp(rng.standard_normal(n), 1200, 8000) * np.exp(-t * 38)
TUNE = [72, 76, 79, 76, 77, 74, 71, 67, 72, 72, 76, 79, 84, 83, 79, None, 81, 79, 77, 76, 77, 76, 74, 72, 71, 74, 67, 71, 72, None, 72, None]; B = [48, 43, 48, 43, 47, 43, 48, 43]; CH = [[60, 64, 67], [60, 64, 67], [59, 62, 67], [60, 64, 67], [60, 65, 69], [59, 62, 67], [59, 62, 65], [60, 64, 67]]
def march(a, b, sp=1.0, up=0, lead=0.8, horn=0.4, dr=1.0, gl=0.0):
    t, k, q = a, 0, BT / sp / 2
    while t < b - 0.03:
        if k % 2 == 0: place(music, tuba(B[(k // 2) % 8] + up, q * 1.3), t, 0.8)
        else: place(music, horns([x + up for x in CH[(k // 4) % 8]], q * 0.7), t, horn)
        m = TUNE[k % 32]
        if m: place(music, fife(m + 12 + up, q * 0.95), t, lead); place(music, glock(m + 12 + up, 0.4), t, gl)
        for j, g in ((0, 0.5), (0.5, 0.22 if k % 2 else 0.35)): place(music, msnare(g * dr), t + j * q)
        if k % 4 == 0: place(music, kick(), t, 0.6 * dr)
        t += q; k += 1
def tip(a, b, up=0, sp=0.24, g=0.8, ms=(48, 55, 51, 55, 50, 56, 53, 56)): [(place(music, pizz(ms[k % len(ms)] + up), a + k * sp, g), place(music, glock(ms[(k * 3) % len(ms)] + 36 + up, 0.3), a + k * sp, 0.12)) for k in range(60) if a + k * sp < b - 0.05]
def tada(t, g=0.9, ms=(60, 64, 67, 72)): place(music, horns(ms, 0.5), t, g); place(music, tuba(48, 0.5), t, 1.0); place(music, kick(), t, 1.0); place(music, msnare(0.8), t); place(music, glock(96, 0.7), t, 0.4)
def wah(t, ms=(55, 54, 53, 48)): [place(music, tuba(m - 0, 0.28 if k < 3 else 0.7), t + 0.2 * k, 0.9) for k, m in enumerate(ms)]
march(0, cut(1), 1.0, 0, 0.9); tada(0.02, 0.5); tip(cut(1), at(2) - 0.05, 0, 0.2); wah(at(2)); march(cut(3), cut(4), 1.1, 2); tip(cut(4), cut(5), 5, 0.2)
[place(music, msnare(0.3 + 0.02 * k), cut(5) + 0.06 * k) for k in range(8)]; tada(cut(5) + 0.45, 0.6); march(cut(5) + 0.6, cut(6), 1.0, 0, 0.7); wah(at(6, 1) - 0.1, (50, 48, 43)); tip(cut(7), cut(8), -3, 0.21, 0.9, (48, 51, 54, 57)); place(music, glock(100, 0.8), at(7, 5), 0.5)
march(cut(8), cut(9), 1.0, 0, 0.9, gl=0.3); march(cut(9), cut(10), 1.25, 0, 0.0, 0.0, 1.8); tada(at(10), 0.7); tip(cut(11), at(11, 4) - 0.1, 0, 0.17); tada(at(11, 4), 0.6, (59, 62, 65, 68))
tip(cut(12), cut(13), 3, 0.24); place(music, pizz(43, 0.6), at(13), 1); wah(end(13) - 0.1, (62, 61)); [place(music, glock(m, 0.8), at(14) + 0.09 * k, 0.45) for k, m in enumerate((84, 88, 91, 96, 100))]; tip(cut(15), cut(17), -3, 0.23, 0.9, (48, 51, 54, 57)); wah(at(16, 1), (56, 55, 48))
[(place(music, horns([x - 12 for x in CH[k % 8]], 0.5), cut(17) + 0.42 * k, 0.18), place(music, glock([84, 79, 76, 79, 83, 79][k % 6], 0.9), cut(17) + 0.42 * k, 0.4)) for k in range(12) if cut(17) + 0.42 * k < cut(18) - 0.2]
tip(cut(18), cut(19), 0, 0.17, 1.0); march(cut(19), cut(20), 1.6, 3, 0.9, 0.5, 1.6); march(cut(20), cut(23), 1.0, 0, 0.8, 0.4, 0.7, 0.35); march(cut(23), cut(25), 1.1, 2, 0.9, 0.5, 1.2, 0.4); tada(at(24, 4), 0.6, (62, 66, 69, 74))
[place(music, glock(m, 1.2), cut(25) + 0.16 * k, 0.4) for k, m in enumerate((79, 83, 86, 91, 86, 83, 79, 76))]; place(music, pad([55, 60, 64, 67], cut(28) - cut(26)), cut(26), 0.9); tip(cut(27), cut(28), 5, 0.3, 0.4); march(cut(28), cut(29), 1.0, 0, 0.8, 0.4, 0.6, 0.4)
tip(cut(29), cut(31), 0, 0.22); tada(at(31), 1.0); march(at(31) + 0.05, DUR - 0.2, 1.2, 0, 0.9, 0.5, 1.2)
# effects
def bark(f=420): n = int(0.16 * SR); t = tt(n); return bp(np.sign(np.sin(2 * np.pi * np.cumsum(f * np.exp(-t * 4)) / SR)) + 0.5 * rng.standard_normal(n), 300, 2200) * env(n, 0.01, 0.06)
def snore(d=0.8): n = int(d * SR); t = tt(n); return lp(rng.standard_normal(n), 700) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 32 * t))) * np.sin(np.pi * t / d) ** 1.5
def crick(d): n = int(d * SR); t = tt(n); return np.sin(2 * np.pi * 4300 * t) * (np.sin(2 * np.pi * 28 * t) > 0) * (np.sin(2 * np.pi * 1.6 * t) > 0.2) * env(n, 0.1, 0.1) * 0.25
P = lambda x, t, g=1.0: place(sfx, x, t, g)
P(whoosh(0.35, 400, 2500), 0, 0.6); P(ding(), 0.1, 0.4); P(gag_snd(0.4), at(2), 0.9); P(stamp(), at(2), 0.8); [P(chomp(), cut(3) + 0.18 * k, 0.9) for k in range(6)]; P(bark(), at(4, 3), 0.6); P(gag_snd(0.35), at(4, 5), 0.6); P(bark(560), at(4, 7), 0.5)
P(paper_rip(0.4), cut(5) + 0.1, 0.5); P(stamp(), at(5, 3), 0.7); P(growl(0.5), at(6), 0.3); P(squeak(), at(7, 1), 0.2); P(whoosh(0.5, 300, 1500), cut(8), 0.3); [P(stamp(), at(9, 1) + 0.13 * k, 0.9) for k in range(6)]; P(stamp(), at(10), 1.4); P(whoosh(0.2, 600, 3000), at(11, 4) - 0.15, 0.6); P(bang(), at(11, 4), 0.35); P(snip(), at(11, 4), 1.0)
P(squeak(), at(13), 0.4); P(crowd(0.6), at(14), 0.35); P(paper_rip(0.25), cut(16), 0.4); P(crick(cut(20) - cut(17)), cut(17), 0.5); [P(snore(), cut(17) + 0.15 + 0.85 * k, 0.7) for k in range(int((cut(18) - cut(17)) / 0.85))]; [P(tick(), cut(18) + 0.24 * k, 0.15) for k in range(8) if cut(18) + 0.24 * k < cut(19)]
P(crowd(cut(20) - cut(19)), cut(19), 0.6); [P(pop(), cut(19) + 0.12 * k, 0.35) for k in range(10)]; [P(thump(), cut(20) + 0.35 * k, 0.35) for k in range(4)]; P(bubbles(cut(22) - cut(21)), cut(21), 0.7); P(hiss(cut(22) - cut(21)), cut(21), 0.2); [P(chomp(), at(22) + 0.14 * k, 0.8) for k in range(7)]
[P(pop(), at(23, 2) + 0.07 * k, 0.3) for k in range(24)]; P(ding(), at(24, 4), 0.4); P(paper_rip(0.2), cut(25), 0.4); P(gull(), at(26, 2), 0.15); [P(thump(), cut(28) + 0.09 * k, 0.3) for k in range(9)]; P(ding(), end(28), 0.6)
P(gag_snd(0.3), at(29, 3), 0.4); P(buzz(), at(31), 0.5); P(stamp(), at(31), 1.4); [P(beep(1100, 0.07), at(31) + 0.22 * k, 0.12) for k in range(6)]
master(ROOT, music, sfx)
