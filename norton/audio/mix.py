"""Emperor Norton: a pompous toy fanfare (trumpets, snare, tuba) for the emperor, a saloon piano and harmonica for his city, a music box at the goodbye."""
import os, sys, json; HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, os.path.join(ROOT, "..", "paper"))
from sound import *
S, c = [], []
for w in json.load(open(ROOT + "/voice/words.json")):
    c.append(w)
    if w["word"][-1] in ".!?": S.append(c); c = []
at = lambda i, j=0: S[i][min(j, len(S[i]) - 1)]["start"]; end = lambda i: S[i][-1]["end"]; cut = lambda i: (end(i - 1) + at(i)) / 2 if i else 0
DUR = round((end(len(S) - 1) + 1.0) * 30) / 30; N = int(DUR * SR); music, sfx = np.zeros(N), np.zeros(N)
def tpt(m, d=0.3): n = int(d * SR); t = tt(n); f = m2f(m) * (1 + 0.004 * np.sin(2 * np.pi * 5.5 * t) * (t > 0.15)); p = 2 * np.pi * np.cumsum(f) / SR; return lp(sum(np.sin(k * p) / k ** 0.9 for k in range(1, 8)), 1400 + 1200 * np.exp(-d)) * env(n, 0.02, 0.07) * 0.4
def tuba(m, d=0.3): n = int(d * SR); t = tt(n); f = m2f(m); return lp(sum(np.sin(2 * np.pi * f * k * t) / k for k in (1, 2, 3, 4)), 700) * env(n, 0.02, 0.08)
def pno(m, d=0.5): n = int(d * SR); t = tt(n); f = m2f(m); return sum(np.sin(2 * np.pi * f * k * (1 + 0.0009 * q) * t) / k ** 1.4 * np.exp(-t * (4 + 1.6 * k)) for k in range(1, 6) for q in (-1, 1)) * env(n, 0.002, 0.08) * 0.42
def harm(m, d): n = int(d * SR); t = tt(n); f = m2f(m); return lp(sum(np.sin(2 * np.pi * f * k * t) / k for k in (1, 2, 3, 5)), 2600) * (0.8 + 0.2 * np.sin(2 * np.pi * 6 * t)) * env(n, 0.04, 0.09) * 0.35
def msn(g=1): n = int(0.08 * SR); t = tt(n); return g * bp(rng.standard_normal(n), 1200, 8000) * np.exp(-t * 40)
def fanf(t, up=0, g=0.8): [place(music, tpt(m + up, d), t + q, g) for m, q, d in ((60, 0, 0.11), (60, 0.12, 0.11), (60, 0.24, 0.11), (67, 0.36, 0.55), (64, 0.36, 0.55), (72, 0.36, 0.55))]; [place(music, msn(0.5), t + 0.06 * k) for k in range(6)]; place(music, tuba(36 + up, 0.6), t + 0.36, 1.0); place(music, kick(), t + 0.36, 1.0)
L = [36, 43, 41, 43, 36, 43, 38, 43]; CH = [[64, 67, 72], [64, 67, 72], [65, 69, 72], [62, 65, 71]]; T = [79, None, 76, 77, 79, None, 84, None, 81, 79, 77, 76, 74, None, None, None, 76, None, 74, 76, 77, None, 81, None, 79, 77, 74, 71, 72, None, None, None]
def saloon(a, b, sp=1.0, up=0, h=0.0, g=0.6, dr=1.0):
    t, k, q = a, 0, 0.17 / sp
    while t < b - 0.03:
        if k % 4 == 0: place(music, pno(L[(k // 4) % 8] + up, 0.4), t, 0.9); place(music, bass(L[(k // 4) % 8] + up, 0.25), t, 0.5)
        if k % 4 == 2: [place(music, pno(m + up, 0.25), t, 0.4) for m in CH[(k // 8) % 4]]
        m = T[k % 32]
        if m: place(music, pno(m + up, 0.45), t, g); (place(music, harm(m + up, q * 1.8), t, h) if h else None)
        place(music, hat(), t, 0.09 * dr); t += q; k += 1
def march(a, b, sp=1.0, up=0, g=0.6):
    t, k, q = a, 0, 0.25 / sp
    while t < b - 0.03:
        if k % 2 == 0: place(music, tuba([36, 43][(k // 2) % 2] + up, q), t, 0.9); place(music, kick(), t, 0.5)
        else: [place(music, tpt(m + up - 12, 0.12), t, 0.25) for m in CH[(k // 4) % 4]]
        m = [72, 76, 79, 76, 77, 74, 71, 74][k % 8]; place(music, tpt(m + up, q * 0.8), t, g); place(music, msn(0.35), t); place(music, msn(0.18), t + q / 2); t += q; k += 1
def tip(a, b, up=0): [place(music, pluck(m + up, 0.2), a + 0.21 * k, 0.6) for k, m in enumerate([48, 51, 55, 51, 47, 50, 53, 50] * 9) if a + 0.21 * k < b - 0.05]
def box(a, b, up=0, sp=0.3): [place(music, glock(m + up, 1.5), a + sp * k, 0.42) for k, m in enumerate([84, 79, 88, 86, 84, 79, 81, 83, 84, 79, 76, 79, 77, 74, 72, 74] * 4) if a + sp * k < b - 0.1]
def wah(t): [place(music, tpt(m, 0.24 if k < 2 else 0.6) * 0.8, t + 0.24 * k, 0.6) for k, m in enumerate((55, 54, 50))]
tip(0, cut(1)); fanf(cut(1) - 0.02, 0, 1.0); march(cut(1) + 0.95, cut(2), 1.0, 0, 0.7); place(music, pno(48, 0.9), at(2, 1), 0.9); saloon(cut(3), cut(5), 1.0, 0, 0.6); fanf(cut(5), 2, 0.8); march(cut(5) + 0.95, cut(6), 1.1, 2); box(cut(6), cut(7), -5, 0.24); fanf(cut(7), 3, 0.9); [place(music, msn(0.35), cut(7) + 0.95 + 0.07 * k) for k in range(8) if cut(7) + 0.95 + 0.07 * k < cut(9)]; saloon(cut(9), cut(10), 0.6, -3, 0.9, 0.0, 0.3)
saloon(cut(10), cut(13), 1.05, 0, 0.5); tip(cut(13), cut(14), 5); saloon(cut(14), cut(15), 1.25, 5, 0.7, 0.8); [place(music, tuba(m, 0.4), cut(15) + 0.4 * k, 0.9) for k, m in enumerate((36, 37, 38))]; place(music, tpt(51, 0.5), at(15, 3), 0.7); tip(cut(16), cut(18), -5); march(cut(18), cut(19), 1.5, 3, 0.9); tip(cut(19), at(19, 6), 3); wah(at(19, 6))
march(cut(20), at(21) - 0.05, 0.95, 0, 0.6); fanf(at(21) - 0.36, 5, 1.0); saloon(cut(22), cut(23), 0.95, 3, 0.8); saloon(cut(23), cut(24), 1.5, 3, 0.0, 0.8); tip(cut(24), at(25) - 0.3, 7); fanf(at(25) - 0.3, 7, 1.0)
place(music, pad([48, 55, 60, 64], cut(27) - cut(26)), cut(26), 0.9); box(cut(26), cut(27), -12, 0.36); place(music, pad([53, 57, 60, 65], cut(28) - cut(27)), cut(27), 1.0); box(cut(27), cut(28), 0, 0.3); march(cut(28), cut(29), 0.85, 0, 0.5); box(cut(29), cut(30), 0, 0.26); tip(cut(30), end(30) - 0.35, 0); fanf(end(30) + 0.0, 0, 1.0)
P = lambda x, t, g=1.0: place(sfx, x, t, g)
def steps(a, b, d=0.3, g=0.4): [P(thump(), a + d * k, g) for k in range(int((b - a) / d))]
def bark(f=430): n = int(0.14 * SR); t = tt(n); return bp(np.sign(np.sin(2 * np.pi * np.cumsum(f * np.exp(-t * 4)) / SR)) + 0.5 * rng.standard_normal(n), 300, 2200) * env(n, 0.01, 0.06)
steps(0, 0.8, 0.22, 0.5); P(flies(1.0), 0.3, 0.12); P(whoosh(0.4, 300, 2500), cut(1) - 0.1, 0.6); P(crowd(0.6), cut(1) + 0.3, 0.3); P(stamp(), at(2, 1), 1.2); P(paper_rip(0.2), cut(2), 0.3); steps(cut(3), cut(5), 0.38, 0.3); P(bark(), at(3, 2), 0.35); P(stamp(), at(5, 2), 1.1); [P(scrape(0.1), cut(5) + 0.15 * k, 0.3) for k in range(5)]
P(whoosh(1.0, 200, 700), cut(6), 0.25); P(growl(0.7), cut(6) + 0.2, 0.12); P(whoosh(0.2, 800, 4000), cut(7), 0.6); P(sea(cut(10) - cut(9)), cut(9), 0.4); P(splash(), at(9, 3), 0.3); P(ding(), at(11, 3), 0.4); P(squeak(), at(12, 1), 0.3); P(bark(500), at(12, 3), 0.3); P(paper_rip(0.18), at(13, 2), 0.5); [P(pop(), at(13, 3) + 0.1 * k, 0.4) for k in range(5)]; P(ding(), at(14, 2), 0.9); P(stamp(), at(14, 2) + 0.15, 0.5)
P(stamp(), at(15, 3) + 0.12, 1.1); P(boom(0.6), cut(16), 0.4); P(stamp(), cut(16), 0.8); P(crowd(cut(19) - cut(18)), cut(18), 0.9); steps(cut(18), cut(19), 0.12, 0.5); P(scrape(0.5), at(19, 3), 0.6); P(gag_snd(0.3), at(19, 6), 0.35); steps(cut(20), at(21), 0.33, 0.3); P(stamp(), at(21), 1.3); P(gull(), cut(22) + 0.4, 0.2); P(whoosh(0.7, 300, 2000), at(22, 4), 0.4); P(crowd(cut(24) - cut(23)), cut(23), 0.8)
P(rumble(0.8), at(25) - 0.1, 0.6); P(boom(0.9), at(25), 0.7); P(sea(cut(26) - cut(24)), cut(24), 0.3); P(ding(), cut(26) + 0.3, 0.25); steps(cut(27), cut(28), 0.45, 0.2); P(stamp(), at(28, 3), 0.9); P(bark(), at(28, 2), 0.25); P(pop(), at(29, 2), 0.4); P(ding(), end(30) + 0.05, 0.6)
master(ROOT, music, sfx)
