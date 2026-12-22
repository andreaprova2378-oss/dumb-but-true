"""The Day It Rained Meat: bluegrass (banjo rolls, washboard, jaw harp, fiddle); theremin for space, slow tuba-like bass for the vultures."""
import os, sys, json; HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, os.path.join(ROOT, "..", "paper"))
from sound import *
S, c = [], []
for w in json.load(open(ROOT + "/voice/words.json")):
    c.append(w)
    if w["word"][-1] in ".!?": S.append(c); c = []
at = lambda i, j=0: S[i][j]["start"]; end = lambda i: S[i][-1]["end"]; cut = lambda i: (end(i - 1) + at(i)) / 2
DUR = round((end(39) + 0.8) * 30) / 30; N = int(DUR * SR); music, sfx = np.zeros(N), np.zeros(N); Q = 60 / 132 / 4  # sixteenth
_B = {}
def banjo(m):
    if m not in _B: x = koto(m, 0.5); t = tt(len(x)); _B[m] = (hp(x, 350) + 0.5 * bp(x, 1200, 4200)) * np.exp(-t * 8)
    return _B[m]
def harp(m, d=0.3): n = int(d * SR); t = tt(n); f = m2f(m); x = sum(np.sin(2 * np.pi * f * k * t) / k ** 0.6 for k in range(1, 14)); w = 0.5 + 0.5 * np.sin(2 * np.pi * 4.5 * t); return (bp(x, 500, 900) * (1 - w) + bp(x, 1300, 2400) * w) * env(n, 0.004, 0.12) * 0.5
def fiddle(m, d): n = int(d * SR); t = tt(n); f = m2f(m) * (1 + 0.006 * np.sin(2 * np.pi * 6 * t)); ph = np.cumsum(f) / SR; return lp(2 * (ph % 1) - 1, 3400) * env(n, 0.02, 0.06) * 0.6
def ther(m0, m1, d): n = int(d * SR); t = tt(n); f = m2f(m0 + (m1 - m0) * t / d) * (1 + 0.018 * np.sin(2 * np.pi * 6.5 * t)); return (np.sin(2 * np.pi * np.cumsum(f) / SR)) * env(n, 0.08, 0.2)
G_ = [(43, [55, 59, 62, 67, 62, 59, 62, 67]), (43, [55, 62, 67, 59, 62, 67, 71, 67]), (48, [55, 60, 64, 67, 64, 60, 64, 72]), (50, [57, 62, 66, 69, 66, 62, 66, 69])]; E_ = [(40, [52, 55, 59, 64, 59, 55, 59, 64]), (40, [52, 59, 64, 55, 59, 64, 67, 64]), (45, [52, 57, 60, 64, 60, 57, 60, 64]), (47, [54, 59, 63, 66, 63, 59, 63, 66])]
LEAD = [74, None, 71, 74, 76, None, 74, 71, 67, None, 69, 71, 74, None, None, None, 72, None, 76, 79, 76, None, 72, None, 74, 73, 74, 69, 66, None, 67, None]
def grass(a, b, prog=G_, g=0.34, sp=1.0, up=0, wash=0.3, lead=0.0, jaw=False):
    t, k, q = a, 0, Q / sp
    while t < b - 0.03:
        root, roll = prog[(k // 16) % 4]; place(music, banjo(roll[k % 8] + 12 + up), t, g * (1.15 if k % 4 == 0 else 0.85))
        if k % 8 == 0: place(music, bass(root + up, 0.3), t, 0.75); place(music, kick(), t, wash * 0.8)
        if k % 8 == 4: place(music, bass(root + up - 5, 0.3), t, 0.6); place(music, snare(), t, wash * 0.55)
        if wash and k % 2 == 0: place(music, hat(), t, wash * (0.8 if k % 4 == 2 else 0.4))
        if lead and k % 2 == 0:
            n = LEAD[(k // 2) % 32]
            if n: place(music, fiddle(n + up, q * 2.2), t, lead)
        if jaw and k % 4 == 0: place(music, harp(43 + up, q * 3.4), t, 0.4)
        t += q; k += 1
stop = lambda t, ms: [place(music, banjo(m), t + 0.012 * i, 0.7) for i, m in enumerate(ms)] and place(music, bass(ms[0] - 24, 0.6), t, 0.8)
grass(0, cut(3), G_, 0.36, 1.1, 0, 0.45, 0.22); grass(cut(3), at(3, 8) - 0.1, G_, 0.32, 0.85, 0, 0.12); stop(at(4), [55, 58, 61, 67]); 
[place(music, harp(43, 0.35), x, 0.7) for x in (cut(5), at(5, 1), at(6), at(6, 1), at(7))]; stop(at(7, 1), [55, 59, 62, 67]); grass(at(8), cut(11), G_, 0.38, 1.25, 2, 0.5, 0.25)
grass(cut(11), cut(12), E_, 0.3, 0.8, 0, 0.12, 0, True); [place(music, harp(m, 0.4), at(12) + 0.4 * k, 0.6) for k, m in enumerate((40, 43, 45))]; stop(at(13), [52, 55, 58, 64])
[place(music, bass(m, 0.3), at(14) + 0.24 * k, 0.8) for k, m in enumerate((40, 41, 42))]; [place(music, harp(43, 0.3), at(15) + 0.28 * k, 0.5) for k in range(3)]; grass(at(16), cut(19), G_, 0.28, 0.85, 0, 0.12, 0, True)
grass(cut(19), at(21, 4), G_, 0.38, 1.2, 0, 0.5, 0.22); place(music, ther(72, 79, 0.9), at(21, 4), 0.5); place(music, ther(79, 71, 1.0), at(21, 4) + 0.85, 0.5); place(music, pad([43, 50, 58, 61], 2.0), at(21, 4) - 0.1, 0.8)
grass(cut(22), cut(25), E_, 0.3, 1.0, 0, 0.25); grass(cut(25), cut(26), E_, 0.24, 0.75, 0, 0.1, 0, True)
t, k = cut(26), 0
while t < cut(29) - 0.05: place(music, banjo(55 + k), t, 0.3 + 0.012 * k); place(music, bass(31 + k // 2, 0.2), t, 0.5) if k % 2 == 0 else None; t += 0.115 - 0.0014 * k; k += 1
stop(at(29), [50, 55, 58, 64]); grass(cut(30), at(30, 5), E_, 0.32, 0.95, 0, 0.25); grass(at(30, 7), cut(31), G_, 0.36, 1.7, 5, 0.6); grass(cut(31), cut(32), G_, 0.4, 1.35, 2, 0.6, 0.25)
[place(music, harp(43, 0.35), at(32) + 0.3 * k, 0.6) for k in range(3)]; grass(cut(33), cut(34), G_, 0.34, 0.9, 0, 0.2, 0.2); stop(at(34), [49, 55, 58, 63]); grass(cut(35), cut(36), G_, 0.34, 1.0, 0, 0.3, 0.2)
[place(music, bass(m, 0.35), at(36) + 0.35 * k, 0.8) for k, m in enumerate((43, 42, 41, 40))]; stop(at(37, 1), [52, 55, 58, 61]); place(music, pad([55, 59, 62, 67, 71], at(39) - cut(38)), cut(38), 0.9); [place(music, glock(m, 0.8), cut(38) + 0.22 * k, 0.25) for k, m in enumerate((79, 83, 86, 91))]
grass(at(39), end(39), G_, 0.34, 1.0, 0, 0.35, 0.2); [stop(end(39) + 0.1 + 0.2 * k, m) for k, m in enumerate(([55, 59, 62, 67], [55, 62, 67, 71]))]
# effects
def slap(g=1.0): n = int(0.22 * SR); t = tt(n); return g * (bp(rng.standard_normal(n), 250, 2200) * np.exp(-t * 26) + 0.8 * np.sin(2 * np.pi * np.cumsum(190 * np.exp(-t * 14) + 60) / SR) * np.exp(-t * 16) + 0.4 * lp(rng.standard_normal(n), 900) * np.exp(-((t - 0.06) / 0.02) ** 2))
def cluck(): n = int(0.11 * SR); t = tt(n); f = 700 + 500 * np.sin(np.pi * t / 0.11); return lp(np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)), 3000) * env(n, 0.005, 0.05) * 0.6
def moo(): n = int(0.8 * SR); t = tt(n); f = 150 + 40 * np.sin(np.pi * t / 0.8); return bp(np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)), 200, 1100) * env(n, 0.1, 0.25) * 0.8
def squawk(d=0.35, f0=900): n = int(d * SR); t = tt(n); f = f0 - 350 * t / d + 160 * np.sin(2 * np.pi * 31 * t); return bp(np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) + 0.5 * rng.standard_normal(n), 500, 3500) * env(n, 0.02, 0.1) * 0.6
def bleat(): n = int(0.6 * SR); t = tt(n); f = 420 * (1 + 0.06 * np.sign(np.sin(2 * np.pi * 9 * t))); return bp(np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)), 400, 2600) * (0.7 + 0.3 * np.sin(2 * np.pi * 9 * t)) * env(n, 0.04, 0.15) * 0.7
def flap(): n = int(0.14 * SR); t = tt(n); return lp(rng.standard_normal(n), 700) * np.sin(np.pi * t / 0.14) ** 2 * 1.6
def barf(): x = np.zeros(int(0.8 * SR)); place(x, gag_snd(0.55), 0, 1.4); place(x, bubbles(0.6)[: int(0.6 * SR)], 0.05, 0.7); [place(x, slap(0.6), 0.12 + 0.13 * k) for k in range(5)]; return x
for i in [2, 3, 4, 5, 8, 9, 10, 11, 12, 14, 16, 17, 19, 20, 21, 22, 23, 25, 26, 29, 30, 31, 32, 33, 34, 35, 36, 38]: place(sfx, whoosh(0.22, 700, 2600), cut(i) - 0.13, 0.35)
def drops(a, b, r, g):
    t = a
    while t < b: place(sfx, slap(), t, g * rng.uniform(0.5, 1)); t += r * rng.uniform(0.6, 1.4)
drops(0.05, cut(2), 0.16, 0.6); drops(cut(9), cut(11), 0.13, 0.6); drops(cut(32), cut(33), 0.2, 0.5); drops(cut(34), cut(35), 0.25, 0.35)
def bong(): n = int(0.7 * SR); t = tt(n); return sum(np.sin(2 * np.pi * f * t) * np.exp(-t * (6 + i * 3)) for i, f in enumerate((310, 655, 1090, 1630))) * 0.6
place(sfx, bong(), at(1, 1), 0.7); place(sfx, slap(), at(1, 1), 1.0); place(sfx, whoosh(0.7, 2200, 500), at(2, 4), 0.5); [place(sfx, whoosh(0.3, 1500, 600), cut(2) + 0.25 * k, 0.3) for k in range(5)]
place(sfx, bubbles(at(3, 8) - cut(3)), cut(3), 0.4); [place(sfx, cluck(), x, 0.2) for x in (cut(3) + 0.3, cut(3) + 0.45, at(3, 3), at(3, 5))]; place(sfx, whoosh(0.35, 2500, 700), at(3, 8) - 0.35, 0.5); place(sfx, slap(), at(3, 8), 1.4); place(sfx, squawk(0.25, 1300), at(3, 8) + 0.08, 0.25)
place(sfx, slap(1.5), at(4), 1.8); place(sfx, thump(), at(4), 0.8); place(sfx, stamp(), at(5), 0.9); place(sfx, stamp(), at(6), 0.9); place(sfx, slap(), at(7, 1), 1.5); place(sfx, squeak(), at(7, 1) + 0.12, 0.25)
place(sfx, slap(), at(8, 2), 1.3); place(sfx, moo(), at(8, 1), 0.35); [place(sfx, cluck(), cut(9) + 0.12 * k, 0.25) for k in range(5)]; place(sfx, crowd(1.0), at(11), 0.3); [place(sfx, ding(), at(12, 6) + 0.05 * k, 0.45) for k in range(2)]; place(sfx, buzz(), at(13), 0.5)
[place(sfx, chomp(), at(14, 1) + 0.05 + 0.2 * k, 0.9) for k in range(6)]; place(sfx, pop(), at(16), 0.6); place(sfx, bleat(), at(18, 1) + 0.25, 0.3); place(sfx, pop(), at(18), 0.6)
[place(sfx, paper_rip(), cut(19) + 0.1 + 0.28 * k, 0.6) for k in range(3)]; [place(sfx, stamp(), cut(19) + 0.42 + 0.28 * k, 0.8) for k in range(3)]; [place(sfx, pop(), at(20, 1) + 0.09 * k, 0.4) for k in range(4)]; place(sfx, paper_rip(), at(21), 0.3); place(sfx, beep(900, 0.1), at(21, 6), 0.12); place(sfx, beep(1200, 0.1), at(21, 6) + 0.14, 0.12)
place(sfx, tick(), at(22, 2), 0.3); place(sfx, slap(0.5), at(22, 3), 0.7); place(sfx, bubbles(1.5), at(22, 1), 0.2); place(sfx, ding(), at(23, 1), 0.4); place(sfx, stamp(), at(24, 1), 1.5); place(sfx, thump(), at(24, 1), 0.7)
wind = bp(rng.standard_normal(N), 250, 1100); a, b = int(cut(26) * SR), int(cut(32) * SR); g = np.zeros(N); g[a:b] = np.linspace(0.3, 1, b - a); sfx += wind * np.convolve(g, np.ones(2400) / 2400, "same") * 0.1; place(sfx, whoosh(1.6, 300, 2600), at(27, 1), 0.5)
t = at(28, 2)
while t < cut(32): place(sfx, flap(), t, 0.45); t += 0.21
[place(sfx, squawk(0.3, f), at(29) + 0.13 * k, 0.32) for k, f in enumerate((900, 1100, 800))]; place(sfx, bang(), at(30, 2) - 0.06, 0.45); place(sfx, squawk(0.5, 1400), at(30, 2) + 0.05, 0.4); place(sfx, growl(0.35), at(30, 4), 0.5); place(sfx, barf(), at(30, 5) + 0.1, 0.9); place(sfx, jet(0.9), at(30, 8), 0.3); place(sfx, whoosh(0.5, 600, 4000), at(30, 11), 0.6)
place(sfx, barf(), at(31, 3) - 0.05, 0.7); [place(sfx, barf(), at(31, 4) + 0.13 * k, 0.45) for k in range(5)]; place(sfx, ding(), at(33, 2), 0.5); [place(sfx, chomp(), at(33) + 0.2 * k, 0.4) for k in range(3)]; place(sfx, slap(), at(34), 1.2); place(sfx, gag_snd(0.4), at(34) + 0.12, 0.5)
[place(sfx, chomp(), cut(35) + 0.17 * k, 0.6) for k in range(8)]; place(sfx, gag_snd(0.6), at(37, 1) + 0.05, 0.6); [place(sfx, ding() * 0.5, at(37, 1) + 0.42 + 0.03 * k, 0.4) for k in range(2)]; place(sfx, bong() * 0.4, at(37, 1) + 0.45, 0.4)
place(sfx, tick(), at(38, 7), 0.4); place(sfx, stamp(), at(39, 1), 1.4); place(sfx, squeak(), at(39, 2), 0.3); place(sfx, ding(), at(39, 4) + 0.1, 0.35); place(sfx, chomp(), DUR - 0.25, 1.0)
place(sfx, slap(0.6), at(3, 2), 0.8)
master(ROOT, music, sfx)
