"""They Stole Pancake Syrup: heist jazz (walking bass, brushes, finger snaps, vibes, muted trumpet, piano stabs); lazy trombone when they get lazy, silence and a creak when the barrel moves."""
import os, sys, json; HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, os.path.join(ROOT, "..", "paper"))
from sound import *
S, c = [], []
for w in json.load(open(ROOT + "/voice/words.json")):
    c.append(w)
    if w["word"][-1] in ".!?": S.append(c); c = []
at = lambda i, j=0: S[i][j]["start"]; end = lambda i: S[i][-1]["end"]; cut = lambda i: (end(i - 1) + at(i)) / 2
DUR = round((end(38) + 0.9) * 30) / 30; N = int(DUR * SR); music, sfx = np.zeros(N), np.zeros(N); BT = 60 / 138
def ubass(m, d=0.36): n = int(d * SR); t = tt(n); f = m2f(m); return (np.sin(2 * np.pi * f * t) + 0.5 * np.sin(4 * np.pi * f * t) * np.exp(-t * 9) + 0.25 * np.sin(6 * np.pi * f * t) * np.exp(-t * 16)) * np.exp(-t * 4.5) * env(n, 0.004, 0.06)
def vib(m, d=0.7): n = int(d * SR); t = tt(n); f = m2f(m); return (np.sin(2 * np.pi * f * t) + 0.22 * np.sin(8 * np.pi * f * t) * np.exp(-t * 12)) * (0.8 + 0.2 * np.sin(2 * np.pi * 5.5 * t)) * np.exp(-t * 3.6) * env(n, 0.002, 0.08)
def brass(m, d, wah=True): n = int(d * SR); t = tt(n); f = m2f(m) * (1 + 0.006 * np.sin(2 * np.pi * 5.5 * t)); ph = np.cumsum(f) / SR; x = 2 * (ph % 1) - 1; w = np.clip(np.sin(np.pi * np.clip(t / d, 0, 1)), 0, 1); return (bp(x, 500, 1300) * (1 - w) + bp(x, 900, 3200) * w if wah else lp(x, 1800)) * env(n, 0.02, 0.08)
def brush(d=0.16): n = int(d * SR); t = tt(n); return bp(rng.standard_normal(n), 2500, 9000) * np.exp(-t * 18) * env(n, 0.01, 0.05)
def snap(): n = int(0.09 * SR); t = tt(n); return bp(rng.standard_normal(n), 1400, 3800) * np.exp(-t * 60) + 0.5 * np.sin(2 * np.pi * 1900 * t) * np.exp(-t * 70)
def pno(ms, d=0.25): return sum(pluck(m, d, 0.8) for m in ms) / 2
WALK = [38, 41, 45, 47, 48, 47, 45, 41, 43, 46, 50, 52, 45, 43, 41, 40]; CH = [[53, 57, 60, 64], [53, 57, 60, 64], [53, 58, 62, 65], [55, 59, 61, 64]]
RIFF = [74, None, None, 77, None, 76, 74, None, None, None, 72, 74, None, None, None, None, 74, None, None, 77, None, 79, 80, None, 79, 77, None, 74, None, None, None, None]
def jazz(a, b, sp=1.0, g=0.3, up=0, riff="vib", stab=True, br=0.35):
    t, k, q = a, 0, BT / sp
    while t < b - 0.05:
        place(music, ubass(WALK[k % 16] + up, q * 0.95), t, 0.85); place(music, brush(), t, br); place(music, brush(0.08), t + q * 0.66, br * 0.6)
        if k % 2: place(music, snap(), t, 0.4)
        if stab and k % 4 == 1: place(music, pno([m + up for m in CH[(k // 4) % 4]]), t + q * 0.66, 0.16)
        for h in (0, 1):
            n = RIFF[(k * 2 + h) % 32]
            if n and riff: place(music, vib(n + up) if riff == "vib" else brass(n + up, q * 0.55), t + h * q * 0.66, g if riff == "vib" else g * 0.9)
        t += q; k += 1
def hit(t, ms=(50, 57, 62, 65), d=0.45, g=0.32): [place(music, brass(m, d, False), t, g) for m in ms]; place(music, kick(), t, 0.9); place(music, snare(), t, 0.4)
jazz(0, cut(2), 1.15, 0.3, 0, "brass"); hit(at(2), d=0.3); jazz(at(2) + BT, cut(3), 1.2, 0.3, 2, "brass"); jazz(cut(3), cut(4), 0.9, 0.34, 5, "vib", True, 0.25); place(music, pad([50, 57, 62, 66, 69], cut(5) - cut(4)), cut(4), 1.0); [place(music, vib(m), cut(4) + 0.3 * k, 0.3) for k, m in enumerate((74, 78, 81, 86, 90, 93, 98))]
[place(music, vib(m), at(5) + 0.24 * k, 0.4) for k, m in enumerate((81, 78, 74))]; jazz(cut(6), cut(7), 0.8, 0.0, 0, None, False, 0.2); jazz(cut(7), cut(8), 0.95, 0.3)
for i, u in ((8, 0), (9, 1), (10, 2), (11, 3)): hit(cut(i) + 0.02, tuple(m + u for m in (50, 57, 62)), 0.2, 0.26); jazz(cut(i), cut(i + 1), 1.15, 0.0, u, None, True)
[place(music, vib(m), at(12) + 0.36 * k, 0.4) for k, m in enumerate((74, 73, 72, 71, 70))]; jazz(cut(14), cut(15), 1.25, 0.3, 0, "brass"); jazz(cut(15), cut(16), 1.35, 0.3, 2, "brass"); jazz(cut(16), cut(17), 1.5, 0.3, 4, "brass", True, 0.45)
[place(music, brass(m, 0.42), cut(17) + 0.44 * k, 0.45) for k, m in enumerate((58, 57, 56, 53))]; place(music, brass(50, 0.9), cut(17) + 1.2 * 0.9, 0.001); jazz(cut(18), cut(20), 0.62, 0.3, -2, "vib", False, 0.25); jazz(cut(20), cut(21), 0.85, 0.28); jazz(cut(21), cut(22), 1.1, 0.3, 3); jazz(cut(22), cut(23), 0.9, 0.3, 5, "brass"); jazz(cut(23), cut(24), 0.75, 0.0, 0, None, False, 0.2)
hit(at(25), (46, 52, 58, 64), 0.4); [place(music, vib(m, 0.3), at(25) + 0.07 * k, 0.3) for k, m in enumerate((86, 85, 84, 83, 82, 81, 80, 79, 78, 77))]; jazz(cut(26), cut(27), 1.6, 0.0, 6, None, False, 0.4)
hit(at(28), (47, 53, 59, 62), 0.35); jazz(cut(29), at(30) - 0.06, 1.2, 0.0, 0, None, False); hit(at(30), (49, 55, 61, 64), 0.35); jazz(cut(31), at(32) - 0.06, 1.4, 0.0, 1, None, False); hit(at(32), (50, 56, 62, 65), 0.7, 0.42)
jazz(cut(33), cut(34), 1.6, 0.34, 2, "brass", True, 0.5); hit(cut(34) + 0.05, (50, 57, 62, 66), 0.3); jazz(cut(34) + 0.3, cut(35), 1.0, 0.3); [place(music, brass(m, 0.36), at(35) + 0.4 * k, 0.35) for k, m in enumerate((62, 60, 58, 57))]
jazz(cut(36), cut(38), 1.1, 0.3, 0, "vib"); hit(at(37, 1), d=0.25); jazz(cut(38), at(38, 8) - 0.1, 1.05, 0.32, 3, "vib"); [place(music, ubass(m, 0.3), at(38, 8) + 0.22 * k, 0.8) for k, m in enumerate((45, 44, 43, 42, 41))]; hit(at(38, 11), (50, 57, 62, 66), 0.6); hit(end(38) + 0.35, (50, 57, 62, 65, 69), 0.45)
# effects
def tonk(f=170, g=1.0): n = int(0.45 * SR); t = tt(n); return g * sum(np.sin(2 * np.pi * f * r * t) * np.exp(-t * (7 + 4 * i)) * a for i, (r, a) in enumerate(((1, 1), (2.1, 0.6), (3.4, 0.4), (4.9, 0.25))))
def glug(d=1.0): x = np.zeros(int(d * SR)); [place(x, pop() * 0.8, k * 0.11 + 0.02 * rng.random()) for k in range(int(d / 0.115))]; return lp(x, 900) * 1.5 + 0.25 * lp(rng.standard_normal(len(x)), 500) * env(len(x), 0.05, 0.1)
def hose(d): n = int(d * SR); return bp(rng.standard_normal(n), 900, 5200) * env(n, 0.04, 0.08) * 0.7
def snore(): n = int(0.9 * SR); t = tt(n); return lp(np.sign(np.sin(2 * np.pi * (70 + 22 * np.sin(np.pi * t / 0.9)) * t)) + 0.8 * rng.standard_normal(n), 650) * np.sin(np.pi * t / 0.9) * 0.6
def engine(d, f=52): n = int(d * SR); t = tt(n); return lp(2 * ((f * t) % 1) - 1 + 0.4 * rng.standard_normal(n), 420) * env(n, 0.15, 0.3)
def siren(d): n = int(d * SR); t = tt(n); f = 760 + 260 * np.sin(2 * np.pi * 2.2 * t); return lp(np.sin(2 * np.pi * np.cumsum(f) / SR), 2500) * env(n, 0.1, 0.25) * 0.6
def steps(a, b, r=0.16, g=0.4):
    t = a
    while t < b: place(sfx, stamp(), t, g); t += r
def creak(d=0.5, f=120): n = int(d * SR); t = tt(n); x = (np.cumsum(f * (1 + 0.4 * np.sin(np.pi * t / d)) * 0.25 * np.ones(n)) / SR) % 1 < 0.12; return bp(x * rng.uniform(0.4, 1, n), 250, 2600) * env(n, 0.04, 0.1) * 2
for i in [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 27, 29, 31, 33, 34, 35, 36, 38]: place(sfx, whoosh(0.2, 700, 2600), cut(i) - 0.12, 0.3)
steps(0, cut(1), 0.095, 0.5); [place(sfx, tonk(150 + 30 * (k % 3), 0.5), 0.3 + 0.48 * k, 0.5) for k in range(4)]; place(sfx, glug(0.9), at(1, 1) - 0.1, 1.0); [place(sfx, ding(), at(2, 3) + 0.1 * k, 0.45) for k in range(4)]; [place(sfx, paper_rip(0.12), at(2) + 0.13 * k, 0.25) for k in range(10)]
place(sfx, growl(0.5), at(3, 6), 0.2); place(sfx, whoosh(1.6, 300, 1500), cut(4), 0.35); place(sfx, stamp(), at(4, 6), 1.3); place(sfx, thump(), at(4, 6), 0.7); place(sfx, ding(), at(5), 0.4); place(sfx, tick(), at(5, 1), 0.3)
[place(sfx, snore(), cut(6) + 0.95 * k, 0.6) for k in range(2)]; [place(sfx, squeak(), cut(6) + 0.25 * k, 0.1) for k in range(6)]; place(sfx, paper_rip(), at(7), 0.6); place(sfx, ding(), at(7, 4), 0.4)
place(sfx, scrape(0.6), at(8), 0.35); place(sfx, tonk(140), at(8, 2), 0.7); place(sfx, glug(0.9), at(9) + 0.1, 1.1); place(sfx, hose(0.95), at(10), 0.6); place(sfx, bubbles(0.8), at(10, 1), 0.5); place(sfx, scrape(0.5), at(11), 0.3); place(sfx, tonk(130), at(11, 4) + 0.05, 1.0); place(sfx, thump(), at(11, 4) + 0.05, 0.7)
[place(sfx, pop(), at(12, 2) + 0.12 * k, 0.5) for k in range(2)]; [place(sfx, tonk(120 + 25 * (k % 4), 0.7), cut(14) + 0.12 * k, 0.5) for k in range(8)]; place(sfx, rumble(0.9), cut(14), 0.25); place(sfx, engine(cut(16) - cut(15) + 0.2), cut(15), 0.7); place(sfx, horn(0.5), at(15, 1), 0.3)
[place(sfx, tick(), cut(16) + 0.09 * k, 0.3) for k in range(11)]; [place(sfx, snore(), cut(17) + 0.7 * k, 0.45) for k in range(2)]; [place(sfx, chomp(), cut(17) + 0.2 * k, 0.4) for k in range(5)]; place(sfx, hose(0.25), at(18), 0.4); place(sfx, whoosh(0.3, 1200, 500), at(18, 1) + 0.12, 0.4); place(sfx, buzz(), at(18, 2), 0.25)
[place(sfx, whoosh(0.18, 600, 1200), at(19) + 0.3 * k, 0.15) for k in range(4)]; place(sfx, tonk(260), at(19, 5), 0.8); steps(cut(20), at(20, 5), 0.2, 0.7); [place(sfx, pop(), at(20, 6) + 0.12 * k, 0.6) for k in range(3)]; steps(cut(21), at(21, 7), 0.12, 0.5); [place(sfx, tonk(130, 0.5), cut(21) + 0.26 * k, 0.4) for k in range(5)]; place(sfx, ding(), at(21, 7) + 0.1, 0.35)
place(sfx, creak(), at(22, 2), 0.4); place(sfx, thump(), at(22, 4) + 0.12, 1.2); place(sfx, tonk(95), at(22, 4) + 0.12, 0.9); place(sfx, growl(0.4), at(22, 5) + 0.1, 0.4); place(sfx, creak(0.55, 100), at(24) - 0.02, 1.4); place(sfx, creak(0.7, 170), at(25), 0.9); [place(sfx, whoosh(0.2, 500, 1500), at(25) + 0.12 * k, 0.4) for k in range(4)]; place(sfx, whoosh(0.7, 2200, 400), at(26, 1), 0.5); place(sfx, stamp(), at(27) - 0.05, 0.7)
[place(sfx, tonk(210, 1.2), at(27, 2) + 0.285 * k, 1.1) for k in range(3)]; place(sfx, tonk(210, 0.6), at(28), 0.8); place(sfx, flies(0.6), at(28), 0.3); place(sfx, scrape(0.4), at(29, 1), 0.4); place(sfx, tonk(300, 0.6), at(29, 3), 0.5); place(sfx, splash(), at(30) - 0.05, 1.6); place(sfx, hose(0.5), at(30) - 0.02, 0.8)
[place(sfx, tonk(240 + 40 * k, 0.6), cut(31) + 0.1 + 0.12 * k, 0.7) for k in range(4)]; [place(sfx, tonk(180, 0.4), at(32) - 0.03 + 0.03 * k, 0.4) for k in range(20)]; place(sfx, bang(), at(32), 0.5)
place(sfx, siren(cut(35) - cut(33)), cut(33), 0.4); place(sfx, engine(cut(34) - cut(33), 66), cut(33), 0.6); place(sfx, scrape(0.6), at(33, 4), 0.35); place(sfx, splash(), cut(34) + 0.05, 0.8); [place(sfx, gag_snd(0.25), at(34, 1) + 0.3 * k, 0.3) for k in range(2)]
place(sfx, bang(), cut(35) + 0.05, 0.6); place(sfx, tonk(420), cut(35) + 0.05, 0.6); place(sfx, stamp(), at(35, 5), 1.0); [place(sfx, pop(), at(37) - 0.25 + 0.02 * k, 0.3) for k in range(16)]; place(sfx, stamp(), at(37, 1), 1.5); place(sfx, thump(), at(37, 1), 0.7)
place(sfx, glug(1.4), cut(38), 0.6); [place(sfx, chomp(), at(38, 2) + 0.25 * k, 0.6) for k in range(5)]; place(sfx, pop(), at(38, 9) - 0.05, 0.8); place(sfx, pop(), at(38, 9) + 0.02, 0.8); place(sfx, stamp(), at(38, 11), 1.6); place(sfx, thump(), at(38, 11), 0.9)
master(ROOT, music, sfx)
