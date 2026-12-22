"""Hippos: a fat New Orleans brass band (sousaphone, clarinet, trombone slides, woodblock, washboard); marimba cumbia for Colombia."""
import os, sys, json; HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, os.path.join(ROOT, "..", "paper"))
from sound import *
S, c = [], []
for w in json.load(open(ROOT + "/voice/words.json")):
    c.append(w)
    if w["word"][-1] in ".!?": S.append(c); c = []
at = lambda i, j=0: S[i][min(j, len(S[i]) - 1)]["start"]; end = lambda i: S[i][-1]["end"]; cut = lambda i: (end(i - 1) + at(i)) / 2 if i else 0
DUR = round((end(len(S) - 1) + 0.8) * 30) / 30; N = int(DUR * SR); music, sfx = np.zeros(N), np.zeros(N)
def sousa(m, d=0.3): n = int(d * SR); t = tt(n); f = m2f(m); return lp(sum(np.sin(2 * np.pi * f * k * t) / k ** 0.8 for k in range(1, 6)), 650) * env(n, 0.015, 0.08) * 0.8
def clar(m, d): n = int(d * SR); t = tt(n); f = m2f(m) * (1 + 0.004 * np.sin(2 * np.pi * 5.5 * t)); p = 2 * np.pi * np.cumsum(f) / SR; return lp(np.sin(p) + 0.4 * np.sin(3 * p) + 0.2 * np.sin(5 * p), 3000) * env(n, 0.02, 0.05) * 0.4
def bone(m0, m1, d): n = int(d * SR); t = tt(n); f = m2f(m0 + (m1 - m0) * np.clip(t / (d * 0.7), 0, 1)); p = np.cumsum(f) / SR; return lp(2 * (p % 1) - 1, 1100) * env(n, 0.03, 0.08) * 0.5
def wb(f=900): n = int(0.06 * SR); t = tt(n); return np.sin(2 * np.pi * f * t) * np.exp(-t * 70) * 0.7
def marim(m, d=0.4): n = int(d * SR); t = tt(n); f = m2f(m); return (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(2 * np.pi * 3.9 * f * t) * np.exp(-t * 40)) * np.exp(-t * 10) * 0.8
B = [34, 41, 38, 41, 39, 46, 36, 41]; T = [70, None, 74, 75, 76, 77, None, 74, 72, None, 75, 74, 70, None, 69, 70, 67, None, 70, 72, 74, None, 72, 70, 69, 72, 75, 72, 70, None, None, None]; CH = [[58, 62, 65], [58, 62, 65], [55, 60, 63], [57, 60, 65]]
def band(a, b, sp=1.0, up=0, lead=0.7, dr=1.0):
    t, k, q = a, 0, 0.165 / sp
    while t < b - 0.03:
        sw = 0.18 * q if k % 2 else 0
        if k % 4 == 0: place(music, sousa(B[(k // 4) % 8] + up, q * 2.2), t, 1.0); place(music, kick(), t, 0.5 * dr)
        if k % 4 == 2: place(music, snare(), t, 0.3 * dr); [place(music, pluck(m + up, 0.14), t, 0.3) for m in CH[(k // 8) % 4]]
        m = T[k % 32]
        if m and lead: place(music, clar(m + up, q * 1.05), t + sw, lead)
        place(music, wb(1000 if k % 4 else 760), t + sw, 0.22 * dr); place(music, hat(), t + sw, 0.1 * dr); t += q; k += 1
def cumbia(a, b, sp=1.0, up=0, g=0.8):
    t, k, q = a, 0, 0.17 / sp; R = [69, 72, 76, 72, 74, 71, 67, 71]
    while t < b - 0.03:
        if k % 4 in (0, 3): place(music, bass([45, 45, 43, 43, 41, 41, 40, 40][(k // 4) % 8] + up, 0.28), t, 0.8)
        place(music, marim(R[k % 8] + up - (12 if k % 8 == 5 else 0), 0.35), t, g); place(music, hat(), t, [0.12, 0.05, 0.22, 0.05][k % 4])
        if k % 4 == 2: place(music, pluck(R[(k // 4) % 8] + up - 5, 0.15), t, 0.4)
        t += q; k += 1
def tip(a, b, up=0, sp=0.22): [place(music, pluck(m + up, 0.2), a + sp * k, 0.6) for k, m in enumerate([46, 49, 52, 49, 45, 48, 51, 48] * 9) if a + sp * k < b - 0.05]
def sting(t, ms=(46, 53, 58, 62, 65), g=0.9): [place(music, bone(m - 3, m, 0.5), t, g * 0.4) for m in ms]; place(music, sousa(ms[0] - 12, 0.5), t, 1.0); place(music, kick(), t, 1.0); place(music, glock(ms[-1] + 24, 0.7), t, 0.3)
def wah(t): [place(music, bone(m, m - 1, 0.3 if k < 3 else 0.8), t + 0.26 * k, 0.8) for k, m in enumerate((53, 52, 51, 50))]
tip(0, at(0, 5), 0, 0.2); wah(max(0.1, end(0) - 0.35)); band(cut(1), cut(2), 1.0); sting(at(2), (46, 53, 58, 62, 68), 1.0); tip(cut(3), cut(4), 2); band(cut(4), cut(5), 1.1, 0); band(cut(5), cut(6), 1.2, 2); sting(at(5, 3), (48, 55, 60, 64), 0.6)
place(music, wb(1200), cut(6) + 0.15, 0.4); band(cut(7), cut(8), 1.35, 3, 0.9, 1.4); band(cut(8), cut(9), 0.95, 0, 0.6); [place(music, bone(40, 40.3, 0.5), cut(9) + 0.5 * k, 0.6) for k in range(3)]; sting(at(9, 5), (45, 51, 57, 60), 0.9); band(cut(10), cut(11), 1.25, 0, 0.9, 1.2); band(cut(11), cut(12), 1.0, 2, 0.6); sting(at(12), (50, 57, 62, 66, 69), 1.0); band(at(12) + 0.4, cut(13), 1.2, 4, 0.8)
tip(cut(13), cut(14), 0); place(music, sousa(34, 1.0), at(15), 0.9); band(cut(16), cut(17), 1.3, 1, 0.8, 1.5); band(cut(17), cut(18), 1.75, 3, 0.9, 1.6); [place(music, bone(38 + k, 39 + k, 0.3), cut(18) + 0.24 * k, 0.8) for k in range(int((at(18, 3) - cut(18)) / 0.24))]; sting(at(18, 3), (44, 50, 56, 59, 62), 1.1)
band(cut(19), cut(20), 1.0, 0, 0.6); wah(at(20)); place(music, glock(94, 0.8), at(21), 0.4); place(music, pad([41, 48, 53, 56], cut(23) - cut(22)), cut(22), 1.2); place(music, bone(36, 34, 0.9), at(22), 0.8)
cumbia(cut(23), at(24, 1) - 0.05, 1.0); place(music, bone(50, 41, 0.6), at(24, 1), 0.8); tip(cut(25), cut(26), 5); cumbia(cut(26), cut(27), 0.8, -3, 0.5); sting(at(27, 2), (52, 57, 61, 64), 0.7); cumbia(at(27, 2) + 0.2, cut(28), 1.1); cumbia(cut(28), cut(29), 1.0, 5, 0.7); cumbia(cut(29), cut(31), 1.35, 2, 1.0); sting(at(30, 5), (50, 57, 62, 66), 0.8); sting(at(31), (44, 50, 56, 59), 0.9); cumbia(cut(32), cut(33), 1.1, 0, 0.8)
band(cut(33), cut(34), 0.8, 0, 0.7, 0.5); tip(cut(34), at(34, 1), 0); place(music, bone(41, 34, 0.7), at(34, 1) + 0.1, 0.9); sting(end(34) + 0.08, (46, 53, 58, 62, 70), 0.9)
P = lambda x, t, g=1.0: place(sfx, x, t, g)
def grunt(d=0.5, f=95): n = int(d * SR); t = tt(n); return lp(np.sign(np.sin(2 * np.pi * np.cumsum(f * (1 + 0.25 * np.sin(2 * np.pi * 3 * t))) / SR)) * (0.6 + 0.4 * np.sin(2 * np.pi * 27 * t)), 480) * env(n, 0.04, 0.15)
def crick(): n = int(0.35 * SR); t = tt(n); return np.sin(2 * np.pi * 4300 * t) * (np.sin(2 * np.pi * 28 * t) > 0) * env(n, 0.03, 0.05) * 0.3
def steps(a, b, d=0.2, g=0.6): [P(thump(), a + d * k, g) for k in range(int((b - a) / d))]
P(squeak(), 0.05, 0.3); P(flies(at(0, 5)), 0, 0.3); P(stamp(), at(0, 5), 1.2); P(stamp(), at(1), 0.6); P(boom(0.7), at(2), 0.5); P(grunt(), at(2) + 0.1, 0.9); [P(pop(), at(3, 2) + 0.16 * k, 0.7) for k in range(5)]; P(bubbles(1.0), cut(3), 0.3); [P(chomp(), cut(4) + 0.2 * k, 1.0) for k in range(int((cut(5) - cut(4)) / 0.2))]; P(ding(), at(5, 2), 0.3); [P(chomp(), at(5, 3) + 0.2 * k, 0.7) for k in range(3)]
[P(crick(), cut(6) + 0.1 + 0.6 * k, 0.8) for k in range(int((cut(7) - cut(6)) / 0.6))]; P(crowd(cut(8) - cut(7)), cut(7), 0.7); P(pop(), at(8, 6), 0.6); P(whoosh(0.3, 400, 2500), at(8, 8) - 0.15, 0.5); P(pop(), at(8, 9), 0.6); P(bang(), at(9, 5), 0.5); P(stamp(), at(9, 5), 1.0); [P(thump(), cut(10) + 0.11 * k, 0.6) for k in range(int((cut(11) - cut(10)) / 0.11))]; P(paper_rip(0.25), cut(11), 0.4); P(hiss(0.9), at(12), 0.4); P(grunt(0.4, 120), at(12) + 0.25, 0.6)
P(squeak(), at(13), 0.3); [P(tick(), cut(14) + 0.42 * k, 0.6) for k in range(int((cut(16) - cut(14)) / 0.42))]; P(boom(0.8), at(16), 0.6); P(horn(0.4), at(16, 6), 0.4); P(squeak(), at(16) + 0.4, 0.4); steps(cut(17), cut(18), 0.13, 0.9); P(growl(0.7), at(18), 0.8); P(growl(1.0), at(18, 3), 1.3); P(grunt(0.8, 80), at(18, 3), 1.4); P(thunder(), at(18, 3), 0.35); [P(tick(), cut(19) + 0.18 * k, 0.8) for k in range(int((cut(20) - cut(19)) / 0.18))]; steps(cut(20), cut(20) + 0.7, 0.23, 0.6); P(stamp(), at(21), 0.9)
P(bubbles(cut(23) - cut(22)), cut(22), 0.7); P(grunt(0.5, 80), at(22) + 0.3, 0.7); P(stamp(), at(23, 7), 0.8); [P(pop(), at(23, 9) + 0.12 * k, 0.7) for k in range(4)]; P(grunt(0.4), at(23, 9) + 0.5, 0.6); P(whoosh(0.35, 2500, 300), at(24, 1), 0.7); P(scrape(cut(26) - cut(25)), cut(25), 0.4); P(grunt(0.4, 110), at(25, 3), 0.7); steps(cut(26), cut(27), 0.21, 0.35); [P(splash(), cut(27) + 0.4 + 0.13 * k, 1.0) for k in range(4)]; P(squeak(), at(28, 3), 0.5); P(grunt(0.25, 190), at(28, 3) + 0.2, 0.6)
[P(pop(), t, 0.4) for t in np.linspace(cut(29), cut(31), 24)]; [P(grunt(0.25, f), t, 0.5) for t, f in zip(np.linspace(cut(29), cut(31) - 0.2, 7), (190, 150, 210, 130, 180, 160, 200))]; P(stamp(), at(30, 5), 1.3); P(growl(0.9), at(31), 1.3); P(grunt(0.8, 80), at(31), 1.3); steps(cut(32), cut(33), 0.25, 0.7); P(gull(), at(33), 0.12); P(whoosh(0.4, 200, 900), at(34, 1), 0.5); P(grunt(0.6, 85), end(34) - 0.1, 1.2)
master(ROOT, music, sfx)
