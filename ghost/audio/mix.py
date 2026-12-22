"""Four Men Lifted a Tank: 1940s swing (clarinet, walking bass, brass section, ride brushes); balloon squeaks, pump, and a record of tank noise that gets far too loud."""
import os, sys, json; HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, os.path.join(ROOT, "..", "paper"))
from sound import *
S, c = [], []
for w in json.load(open(ROOT + "/voice/words.json")):
    c.append(w)
    if w["word"][-1] in ".!?": S.append(c); c = []
at = lambda i, j=0: S[i][j]["start"]; end = lambda i: S[i][-1]["end"]; cut = lambda i: (end(i - 1) + at(i)) / 2
DUR = round((end(25) + 0.9) * 30) / 30; N = int(DUR * SR); music, sfx = np.zeros(N), np.zeros(N); BT = 60 / 176
def ubass(m, d=0.3): n = int(d * SR); t = tt(n); f = m2f(m); return (np.sin(2 * np.pi * f * t) + 0.5 * np.sin(4 * np.pi * f * t) * np.exp(-t * 9)) * np.exp(-t * 5) * env(n, 0.004, 0.05)
def clar(m, d): n = int(d * SR); t = tt(n); f = m2f(m) * (1 + 0.005 * np.sin(2 * np.pi * 5.8 * t)); ph = 2 * np.pi * np.cumsum(f) / SR; return (np.sin(ph) + 0.42 * np.sin(3 * ph) + 0.18 * np.sin(5 * ph)) * env(n, 0.012, 0.05)
def horns(ms, d=0.14): n = int(d * SR); return sum(lp(2 * ((np.cumsum(m2f(m) * np.ones(n)) / SR) % 1) - 1, 2600) for m in ms) / len(ms) * env(n, 0.008, 0.05) * 1.6
def ride(d=0.2): n = int(d * SR); t = tt(n); return hp(rng.standard_normal(n), 6000) * np.exp(-t * 16) * 0.7
WB = [41, 45, 48, 50, 51, 50, 48, 45, 46, 50, 53, 56, 48, 46, 45, 43]; CH = [[57, 60, 63, 67], [57, 60, 63, 67], [58, 62, 65, 68], [58, 60, 64, 67]]; MI = [[56, 60, 63, 67], [56, 60, 63, 67], [58, 61, 65, 68], [55, 58, 61, 64]]
RIFF = [77, None, 79, 81, None, 84, None, 81, 82, 81, 79, None, 77, None, None, None, 77, None, 79, 80, 81, None, 84, None, 86, 84, 81, 79, 77, None, None, 72]
def swing(a, b, sp=1.0, g=0.34, up=0, ch=CH, lead=True, br=0.4, brass=0.3):
    t, k, q = a, 0, BT / sp
    while t < b - 0.04:
        place(music, ubass(WB[k % 16] + up - 12 * 0, q * 0.95), t, 0.85); place(music, ride(), t, br); 
        if k % 2: place(music, ride(0.1), t + q * 0.66, br * 0.7); place(music, snare(), t, br * 0.35)
        if k % 4 == 0: place(music, kick(), t, br)
        if brass and k % 8 in (3, 6): place(music, horns([m + up for m in ch[(k // 4) % 4]]), t + (q * 0.66 if k % 8 == 3 else 0), brass)
        if lead:
            for h in (0, 1):
                n = RIFF[(k * 2 + h) % 32]
                if n: place(music, clar(n + up, q * 0.62), t + h * q * 0.66, g)
        t += q; k += 1
hit = lambda t, ms=(53, 57, 60, 63, 67), d=0.3, g=0.6: [place(music, horns(ms, d), t, g), place(music, kick(), t, 0.9), place(music, snare(), t, 0.5)]
swing(0, cut(1), 1.05, 0.36, 0, CH, True, 0.5, 0.4); [place(music, clar(m, 0.16), at(1) + 0.14 * k, 0.3) for k, m in enumerate((77, 79, 81, 84, 81))]; swing(cut(2), at(2, 6), 0.85, 0.32, 0, CH, True, 0.25, 0.0); place(music, clar(70, 0.5), at(2, 6), 0.35); place(music, clar(69, 0.7), at(2, 7) + 0.1, 0.35)
swing(cut(3), at(3, 5), 0.8, 0.0, 0, CH, False, 0.2, 0.0); [hit(at(3, 5) + 0.24 * k, (53 + k, 57 + k, 60 + k, 65 + k), 0.18, 0.5) for k in range(4)]; [place(music, ubass(m, 0.3), at(4) + 0.28 * k, 0.7) for k, m in enumerate((45, 44))]
P = at(5, 1) + 0.02; swing(P, cut(6), 1.45, 0.34, 3, CH, True, 0.4, 0.3)
swing(cut(6), at(6, 7), 0.75, 0.0, 0, MI, False, 0.2, 0.18); hit(at(6, 7) - 0.03, (44, 50, 56, 59), 0.5, 0.6); [place(music, snare(), cut(7) + BT * k / 2, 0.3 if k % 4 else 0.55) for k in range(int((at(8) - cut(7)) / BT * 2))]; hit(at(8, 1) - 0.05, (53, 57, 62, 65), 0.45, 0.6); swing(at(8, 1) + 0.35, cut(10), 1.0, 0.34)
for i in (10, 11, 12): swing(cut(i), cut(i + 1), 1.1, 0.36, (i - 10) * 2, CH, True, 0.5, 0.45)
swing(cut(13), cut(14), 1.15, 0.0, 0, MI, False, 0.6, 0.5); place(music, pad([41, 48, 56, 60], cut(15) - cut(14)), cut(14), 0.8); swing(cut(15), cut(16), 0.72, 0.28, -3, CH, True, 0.22, 0.0)
hit(at(16), (41, 48, 53, 56), 0.25); hit(at(16, 2), (43, 49, 53, 58), 0.25); hit(at(16, 3), (44, 50, 56, 60), 0.5); swing(cut(17), cut(18), 1.2, 0.36, 0, CH, True, 0.5, 0.45); swing(cut(18), cut(19), 1.3, 0.38, 2, CH, True, 0.55, 0.5); swing(cut(19), cut(20), 1.6, 0.4, 5, CH, True, 0.7, 0.6)
[place(music, ubass(m, 0.3), at(20) + 0.3 * k, 0.8) for k, m in enumerate((41, 42, 41, 44))]; swing(at(20, 4), cut(21), 1.1, 0.34, 0, CH, True, 0.4, 0.3)
t, k = cut(21), 0
while t < cut(22) - 0.05: place(music, ubass([41, 48, 44, 47][k % 4], 0.2), t, 0.6); place(music, clar([65, 68, 72, 68][k % 4], 0.08), t + 0.14, 0.14); t += 0.29; k += 1
hit(at(22), (53, 57, 60, 65, 69), 0.4, 0.7); swing(at(22) + 0.3, cut(23), 1.2, 0.4, 0, CH, True, 0.55, 0.5); [place(music, glock(m, 0.8), cut(23) + 0.21 * k, 0.28) for k, m in enumerate((77, 81, 84, 88, 84, 81, 77, 72))]; swing(cut(24), cut(25), 0.8, 0.28, 0, CH, True, 0.2, 0.0); hit(at(25, 1) + 0.24, (53, 57, 60, 65, 69), 0.5, 0.7); swing(at(25, 1) + 0.55, DUR - 0.25, 1.4, 0.36, 3)
# effects
def rub(d=0.25, f0=700, f1=1500): n = int(d * SR); t = tt(n); f = f0 + (f1 - f0) * t / d + 60 * np.sin(2 * np.pi * 47 * t); x = 2 * ((np.cumsum(f) / SR) % 1) - 1; return bp(x, 500, 4500) * env(n, 0.01, 0.04) * 0.55
def pfft(d=1.6): n = int(d * SR); t = tt(n); f = 150 + 90 * np.sin(2 * np.pi * (5 + 6 * t) * t) + 140 * t; x = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)); return (lp(x, 1900) * 0.6 + 0.5 * bp(rng.standard_normal(n), 1500, 6000)) * env(n, 0.01, 0.4)
def blow(d=0.35): n = int(d * SR); t = tt(n); return bp(rng.standard_normal(n), 500, 2600) * np.sin(np.pi * t / d) * 0.6 + rub(d, 260, 620) * 0.5
def tankn(d, g=1.0): n = int(d * SR); t = tt(n); clank = (np.sin(2 * np.pi * 13 * t) > 0.8) * bp(rng.standard_normal(n), 900, 3500); return g * (lp(2 * ((46 * t) % 1) - 1 + 0.6 * rng.standard_normal(n), 380) + 0.35 * clank) * env(n, 0.05, 0.12)
def tweet(): n = int(0.13 * SR); t = tt(n); return np.sin(2 * np.pi * np.cumsum(2600 + 1400 * np.sin(np.pi * t / 0.13)) / SR) * env(n, 0.01, 0.05) * 0.5
def bell(): return sum(np.sin(2 * np.pi * f * tt(int(0.4 * SR))) for f in (2350, 2980)) * np.exp(-tt(int(0.4 * SR)) * 11) * 0.4
def steps(a, b, r=0.2, g=0.4):
    t = a
    while t < b: place(sfx, stamp(), t, g); t += r
for i in [1, 2, 3, 4, 6, 7, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25]: place(sfx, whoosh(0.2, 700, 2600), cut(i) - 0.12, 0.3)
steps(0, cut(1), 0.2, 0.6); [place(sfx, rub(0.12, 500, 700), 0.35 + 0.42 * k, 0.16) for k in range(4)]; place(sfx, thump(), at(0, 5), 0.6); place(sfx, rub(0.3, 600, 900), at(1, 1), 0.25); [place(sfx, bell(), cut(2) + 0.1 + 0.2 * k, 0.5) for k in range(2)]; place(sfx, scrape(0.35), at(2, 4), 0.3); place(sfx, whoosh(0.3, 1400, 500), at(2, 6) + 0.1, 0.4); place(sfx, stamp(), at(2, 7), 0.7)
[place(sfx, ding(), at(3, 5) + 0.05 * k, 0.4) for k in range(2)]; [place(sfx, tweet(), at(4) + 0.18 * k, 0.4) for k in range(3)]; [place(sfx, pop(), at(4, 1) + 0.12 + 0.31 * k, 0.9) for k in range(3)]; place(sfx, pfft(1.7), P, 1.1); place(sfx, stamp(), at(6, 7) + 0.05, 1.5); place(sfx, paper_rip(), at(6, 7) - 0.1, 0.4); steps(cut(7), at(8), 0.225, 0.9)
[place(sfx, splash(), at(8, 1) - 0.1 + 0.05 * k, 0.6) for k in range(5)]; [place(sfx, scrape(0.12), cut(9) + 0.24 * k, 0.25) for k in range(6)]; [place(sfx, blow(0.25), at(9, 5) + 0.13 * k, 0.5) for k in range(5)]
[(place(sfx, blow(), x, 1.0), place(sfx, rub(0.2, 500, 1300), x + 0.25, 0.35)) for x in (at(10, 1) - 0.1, at(10, 3) - 0.1, at(10, 4) - 0.1, cut(11) + 0.05, at(12))]; [place(sfx, whoosh(0.1, 900, 500), at(10) + 0.11 * k, 0.4) for k in range(9)]; place(sfx, jet(0.9), at(12, 2), 0.25); place(sfx, whoosh(0.7, 400, 1800), at(12, 2), 0.4)
place(sfx, tankn(cut(14) - at(13, 1), 1.0), at(13, 1), 0.9); place(sfx, scrape(0.3), cut(13), 0.3); place(sfx, tankn(cut(15) - cut(14), 0.7), cut(14), 0.7); [place(sfx, thump(), cut(14) + 0.3 * k, 0.5) for k in range(7)]; place(sfx, whoosh(1.2, 400, 1500), at(14, 4), 0.35)
place(sfx, crowd(cut(16) - cut(15)), cut(15), 0.3); [place(sfx, glock(96 + 3 * (k % 2), 0.2), at(15, 1) + 0.9 * k, 0.3) for k in range(3)]; place(sfx, hiss(0.35), at(15, 6), 0.35); place(sfx, paper_rip(), at(15, 9), 0.2); place(sfx, bang(), at(16, 3), 0.8); steps(cut(17), cut(18), 0.17, 0.5); [place(sfx, tick(), at(17, 5) + 0.07 * k, 0.25) for k in range(9)]; place(sfx, ding(), at(17, 8), 0.5)
[place(sfx, blow(0.22), at(18, 2) - 0.08 + 0.045 * k, 0.45) for k in range(22)]; [place(sfx, tick(), at(19, 1) + 0.12 * k, 0.4) for k in range(9)]; place(sfx, tankn(cut(20) - at(19, 1), 1.3), at(19, 1), 1.0); place(sfx, bang(), at(19, 5), 0.6); place(sfx, buzz(), at(19, 5), 0.3)
place(sfx, scrape(0.3), at(20, 2), 0.25); [place(sfx, rub(0.12, 600, 900), at(20, 5) + 0.25 * k, 0.2) for k in range(3)]; place(sfx, sea(cut(22) - cut(21), 0.1), cut(21), 0.3); [place(sfx, splash() * 0.5, cut(21) + 0.5 * k, 0.3) for k in range(5)]; place(sfx, hiss(0.4), at(21, 7), 0.45); place(sfx, crowd(0.9), at(22), 0.6); [place(sfx, rub(0.12, 700, 1100), at(22) + 0.22 * k, 0.3) for k in range(4)]
[place(sfx, tick(), at(23, 3) + 0.045 * k, 0.2) for k in range(18)]; place(sfx, pop(), at(23, 5) - 0.1, 0.6); place(sfx, stamp(), at(23, 1), 0.7); place(sfx, pop(), at(24, 4), 0.5); place(sfx, rub(0.28, 700, 1900), at(25) + 0.1, 1.0); place(sfx, pop(), at(25, 1) + 0.2, 1.0); place(sfx, pfft(max(0.4, DUR - at(25, 1) - 0.25)), at(25, 1) + 0.22, 1.2)
master(ROOT, music, sfx)
