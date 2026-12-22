"""The Warship That Sank on Its First Trip: a sea jig for lute, recorder, fiddle and tabor; every run of the 30 men is faster and higher."""
import os, sys, json; HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, os.path.join(ROOT, "..", "paper"))
from sound import *
S, c = [], []
for w in json.load(open(ROOT + "/voice/words.json")):
    c.append(w)
    if w["word"][-1] in ".!?": S.append(c); c = []
at = lambda i, j=0: S[i][j]["start"]; end = lambda i: S[i][-1]["end"]; cut = lambda i: (end(i - 1) + at(i)) / 2
DUR = round((end(36) + 0.8) * 30) / 30; N = int(DUR * SR); music, sfx = np.zeros(N), np.zeros(N); E8 = 60 / 116 / 3  # eighth note of a 6/8 jig
def fiddle(m, d): n = int(d * SR); t = tt(n); f = m2f(m) * (1 + 0.005 * np.sin(2 * np.pi * 5.5 * t)); ph = np.cumsum(f) / SR; return lp(2 * (ph % 1) - 1, 3200) * env(n, 0.02, 0.05) * 0.6
def rec(m, d): return flute(m, d) * 1.0
_L = {}
def lute(m): return _L.setdefault(m, koto(m, 0.8))
def tabor(g=1.0): return taiko(g, 95)[: int(0.25 * SR)] * np.exp(-tt(int(0.25 * SR)) * 9)
MAJ = [(50, [57, 62, 66]), (57, [57, 61, 64]), (43, [59, 62, 67]), (45, [57, 61, 67])]; MIN = [(50, [57, 62, 65]), (48, [55, 60, 64]), (46, [58, 62, 65]), (45, [57, 61, 64])]
JIG = [74, 78, 81, 81, 78, 74, 76, 79, 83, 81, 78, 76, 74, 78, 81, 86, 85, 83, 81, 79, 76, 73, 76, 69]; DARK = [74, None, 77, 76, 74, 73, 74, None, 69, 72, None, 70, 69, None, 74, 77, 76, 74, 73, None, 76, 73, 69, None]
def jig(a, b, prog=MAJ, tune=JIG, g=0.42, sp=1.0, up=0, drum=0.5, inst=rec):
    t, k, q = a, 0, E8 / sp
    while t < b - 0.04:
        root, ch = prog[(k // 6) % 4]
        if k % 6 == 0: place(music, lute(root + up - 12), t, 0.6); place(music, tabor(), t, drum)
        elif k % 3 == 0: place(music, lute(root + up - 5), t, 0.45); place(music, tabor(0.6), t, drum)
        else: [place(music, lute(m + up), t, 0.16) for m in ch]
        if drum and k % 3 == 2: place(music, snare(), t, drum * 0.16)
        n = tune[k % len(tune)]
        if n: place(music, inst(n + up, q * 1.3), t, g)
        t += q; k += 1
hit = lambda t, ms=(50, 57, 62, 66), d=0.7: [place(music, fiddle(m, d), t, 0.3) for m in ms] and place(music, taiko(1.0), t, 0.7)
jig(0, at(1), MIN, DARK, 0.4, 1.1, 0, 0.7, fiddle); hit(at(1, 4), (45, 51, 57, 60)); jig(at(1, 5), cut(2), MAJ, JIG, 0.4, 1.0)
jig(cut(2), cut(3), MAJ, JIG, 0.4, 0.95); jig(cut(3), cut(4), MAJ, JIG, 0.4, 1.1, 2); jig(cut(4), cut(5), MAJ, JIG, 0.4, 1.2, 4); jig(cut(5), cut(6), MAJ, JIG, 0.45, 1.3, 5, 0.7); jig(cut(6), cut(8), MAJ, JIG, 0.42, 1.15, 0)
jig(cut(8), at(9, 5), MIN, DARK, 0.36, 0.8, 0, 0.25); jig(at(9, 5) + 0.35, cut(11), MIN, DARK, 0.36, 0.95, 0, 0.35)
jig(cut(11), cut(12), MAJ, JIG, 0.42, 1.15, 0, 0.7, fiddle); jig(cut(12), cut(13), MAJ, JIG, 0.42, 1.3, 2, 0.7, fiddle); place(music, fiddle(64, 0.35), cut(13), 0.4); place(music, fiddle(63, 0.35), cut(13) + 0.22, 0.4)
jig(cut(14), cut(15), MAJ, JIG, 0.42, 1.45, 4, 0.8, fiddle); place(music, fiddle(66, 0.35), cut(15), 0.4); place(music, fiddle(65, 0.4), cut(15) + 0.22, 0.4); jig(cut(16), at(16, 7) - 0.06, MAJ, JIG, 0.45, 1.75, 7, 0.9, fiddle); hit(at(16, 7), (45, 51, 57, 63), 0.3)
[place(music, lute(m), cut(17) + 0.12 + 0.3 * k, 0.5) for k, m in enumerate((62, 61, 62))]; place(music, lute(50), at(18), 0.7); jig(cut(19), cut(20), MIN, DARK, 0.3, 0.85, 0, 0.2)
jig(cut(20), cut(22), MAJ, JIG, 0.5, 1.2, 0, 0.8); jig(cut(22), cut(23), MAJ, JIG, 0.5, 1.3, 2, 0.9); place(music, rec(86, 0.9), at(24), 0.25)
place(music, pad([50, 57, 63], cut(27) - cut(25)), cut(25), 0.8); [place(music, taiko(0.8, 50), cut(25) + 0.35 * k, 0.6) for k in range(5)]
jig(cut(27), cut(28), MIN, DARK, 0.42, 1.7, 3, 0.9, fiddle); [place(music, fiddle(m, 0.42), at(28) + 0.36 * k, 0.4) for k, m in enumerate((69, 67, 65, 62))]
jig(cut(29), at(30), MIN, DARK, 0.4, 1.5, -5, 0.9, fiddle); hit(at(30), (43, 49, 55, 61), 0.5); [place(music, lute(m), cut(31) + 0.36 * k, 0.4) for k, m in enumerate((62, 61, 60, 59))]; jig(at(32), at(32, 3), MAJ, JIG, 0.3, 1.0); hit(at(32, 3), (50, 57, 62, 66), 0.45)
jig(cut(33), cut(34), MAJ, JIG, 0.42, 1.0, 0, 0.3); place(music, pad([50, 57, 62, 66], at(35, 3) - cut(34)), cut(34), 0.9); jig(at(35, 3), cut(36), MAJ, JIG, 0.5, 1.2, 0, 0.9); jig(cut(36), end(36), MAJ, JIG, 0.48, 1.1, 0, 0.7); hit(end(36) + 0.05, (45, 51, 57, 60), 0.5)
# effects
def creak(d=0.7, f=130): n = int(d * SR); t = tt(n); ff = f * (1 + 0.35 * np.sin(np.pi * t / d)); x = (np.cumsum(ff * 0.22) / SR) % 1 < 0.12; return bp(x * rng.uniform(0.4, 1, n), 250, 2600) * env(n, 0.05, 0.15) * 2
def scream(d=0.7): n = int(d * SR); t = tt(n); f = 900 - 420 * t / d + 25 * np.sin(2 * np.pi * 9 * t); return lp(np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.4 * np.sin(4 * np.pi * np.cumsum(f) / SR), 3000) * env(n, 0.03, 0.2)
def steps(a, b, r=0.05, g=0.3):
    t = a
    while t < b: place(sfx, stamp(), t + rng.uniform(0, 0.02), g * rng.uniform(0.5, 1)); t += r
CUTS = [2, 3, 6, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 19, 20, 22, 23, 25, 27, 28, 29, 31, 33, 34, 36]
for i in CUTS: place(sfx, paper_rip(), cut(i) - 0.12, 0.4)
for a, b in ((0, cut(2)), (cut(8), cut(9)), (cut(10), cut(17)), (cut(20), cut(29)), (at(35, 3), cut(36))): place(sfx, sea(b - a, 0.3), a, 0.12)
[place(sfx, creak(), x, 0.7) for x in (0.0, 0.9, 1.7, 2.6, cut(8) + 0.1, cut(13), cut(15), at(16, 3), at(25, 2), at(26, 1), end(36) - 0.05)]; [place(sfx, scream(), 0.3 + 0.42 * k, 0.3) for k in range(3)]; [place(sfx, splash(), 0.95 + 0.42 * k, 0.6) for k in range(3)]
place(sfx, crash(1.3), at(1, 4), 0.8); place(sfx, splash(), at(1, 4) + 0.1, 1); place(sfx, bubbles(1.0), at(1, 6), 0.6); place(sfx, gull(), 1.4, 0.15)
place(sfx, whoosh(0.3, 400, 2400), at(2, 5) - 0.12, 0.5); place(sfx, thump(), at(2, 5), 0.8)
for k0 in (at(3, 3), at(4, 1), at(5)): [place(sfx, stamp(), k0 + 0.045 * k, 0.9) for k in range(7)]; [place(sfx, ding(), k0 + 0.09 * k, 0.12) for k in range(4)]; place(sfx, thump(), k0, 0.8)
place(sfx, bang(), at(5), 0.5); [place(sfx, pop(), at(6, 1) - 0.1 + 0.1 * k, 0.5) for k in range(4)]; [place(sfx, glock(84 + (k * 5) % 13, 0.3), at(7) + 0.021 * k, 0.22) for k in range(40)]
place(sfx, squeak(), at(9, 1), 0.2); place(sfx, splash(), at(9, 5) + 0.12, 1.0); place(sfx, bubbles(0.7), at(9, 5) + 0.2, 0.5)
R16 = at(16, 5); steps(cut(11) + 0.05, cut(12), 0.05, 0.45); steps(cut(12) + 0.1, at(12, 2) + 0.15, 0.04, 0.5); steps(cut(14) + 0.05, at(14, 2) + 0.15, 0.04, 0.5); steps(cut(16) + 0.05, at(16, 3) + 0.25, 0.035, 0.55)
[place(sfx, thump(), x, 0.7) for x in (at(12, 2) + 0.1, at(14, 2) + 0.1, at(16, 3) + 0.2)]; [place(sfx, splash(), x, 0.8) for x in (cut(13), cut(15))]; place(sfx, scream(0.4), at(16, 3) + 0.2, 0.3); place(sfx, buzz(), at(16, 7), 0.4); place(sfx, bang(), at(16, 7), 0.4)
place(sfx, tick(), cut(17) + 0.7, 0.3); [place(sfx, whoosh(0.16, 500, 1400), at(18) + 0.14 * k, 0.2) for k in range(3)]; place(sfx, whoosh(0.5, 1500, 500), at(19, 3), 0.25); place(sfx, growl(0.6), at(19, 5), 0.25)
place(sfx, crowd(cut(23) - cut(20)), cut(20), 0.4); [place(sfx, pop(), cut(20) + 0.17 * k, 0.25) for k in range(10)]; place(sfx, horn(1.0), at(20), 0.25)
[(place(sfx, stamp(), at(22, 1) + 0.2 * k, 1.1), place(sfx, thump(), at(22, 1) + 0.2 * k, 0.45), place(sfx, stamp(), at(22, 1) + 0.2 * k + 0.08, 0.8)) for k in range(7)]
place(sfx, gull(), at(23), 0.2); place(sfx, whoosh(0.9, 500, 1600), at(24), 0.45); place(sfx, squeak(), at(24, 3), 0.2); place(sfx, crowd(0.8) * -1, at(26, 1), 0.3); place(sfx, creak(1.2, 90), at(26), 0.8)
place(sfx, jet(1.7), at(27, 3) - 0.15, 0.6); place(sfx, crash(1.6), at(27, 3) - 0.1, 0.55); [place(sfx, scream(0.4), at(27, 3) + 0.4 * k, 0.22) for k in range(3)]; place(sfx, bubbles(1.0), at(27, 5), 0.5)
place(sfx, crash(1.2), cut(28), 0.5); place(sfx, bubbles(1.3), at(28), 0.8); place(sfx, spindown(1.0), at(28, 1), 0.12)
place(sfx, growl(1.0), at(29), 0.6); [place(sfx, hiss(0.3), at(29) + 0.32 * k, 0.4) for k in range(6)]; place(sfx, bang(), at(30, 2), 0.4); place(sfx, tick(), at(31, 2), 0.3); place(sfx, whoosh(0.3, 500, 2000), at(32) - 0.1, 0.35); place(sfx, whoosh(0.3, 400, 2200), at(32, 1) + 0.2, 0.4); place(sfx, stamp(), at(32, 3), 1.6); place(sfx, thump(), at(32, 3), 0.9)
[place(sfx, squeak(), cut(33) + 0.2 * k, 0.2) for k in range(6)]; place(sfx, rec(79, 0.25), at(33, 1), 0.2); place(sfx, rec(83, 0.35), at(33, 2), 0.2)
place(sfx, bubbles(at(35, 3) - cut(34)), cut(34), 0.6); [place(sfx, snip(), at(34) + 0.06 * k, 0.25) for k in range(13)]; [place(sfx, creak(0.35, 200), at(35, 3) + 0.3 * k, 0.4) for k in range(5)]; place(sfx, splash(), at(35, 4), 1); place(sfx, splash(), at(35, 6), 0.8); place(sfx, crowd(1.2), at(35, 8), 0.4)
[place(sfx, ding(), at(36, 3) + 0.14 * k, 0.4) for k in range(3)]; place(sfx, creak(0.8, 100), end(36), 1.2); place(sfx, crowd(0.6), end(36) + 0.1, 0.3)
master(ROOT, music, sfx)
