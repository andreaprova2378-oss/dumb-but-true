"""The chess robot: harpsichord and pizzicato over a hip hop beat; clockwork, wooden arm, chess pieces, ghost, night crickets."""
import os, sys, json; HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, os.path.join(ROOT, "..", "paper"))
from sound import *
S, c = [], []
for w in json.load(open(ROOT + "/voice/words.json")):
    c.append(w)
    if w["word"][-1] in ".!?": S.append(c); c = []
at = lambda i, j=0: S[i][j]["start"]; end = lambda i: S[i][-1]["end"]; cut = lambda i: (end(i - 1) + at(i)) / 2
DUR = round((end(33) + 0.9) * 30) / 30; N = int(DUR * SR); music, sfx = np.zeros(N), np.zeros(N); BT = 60 / 100
def harp(m, d=0.3): n = int(d * SR); t = tt(n); f = m2f(m); return sum(np.sin(2 * np.pi * f * h * t) * np.exp(-t * (5 + 1.4 * h)) / h ** 0.75 for h in range(1, 9)) * env(n, 0.002, 0.04) * 0.42
def pizz(m, d=0.25): n = int(d * SR); t = tt(n); f = m2f(m); return (np.sin(2 * np.pi * f * t) + 0.4 * np.sin(4 * np.pi * f * t)) * np.exp(-t * 14) * env(n, 0.003, 0.03)
def sub(m, d=0.4): n = int(d * SR); t = tt(n); f = m2f(m) * (1 + 0.6 * np.exp(-t * 45)); return np.tanh(1.6 * np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.3 * np.sin(4 * np.pi * np.cumsum(f) / SR)) * np.exp(-t * 3.4) * env(n, 0.004, 0.06)
CH = [(38, [62, 65, 69, 74]), (36, [60, 64, 67, 72]), (34, [58, 62, 65, 70]), (33, [57, 61, 64, 69])]; ARP = [0, 1, 2, 3, 2, 1, 2, 3, 0, 2, 3, 2, 1, 3, 2, 1]
def beat(a, b, sp=1.0, up=0, hp_=0.34, dr=0.5, pz=0.3, half=False):
    t, k, q = a, 0, BT / sp / 4
    while t < b - 0.03:
        root, c = CH[(k // 16) % 4]
        if hp_ and (not half or k % 2 == 0): place(music, harp(c[ARP[k % 16]] + 12 + up, 0.32), t, hp_ * (1 if k % 4 == 0 else 0.72))
        if k % 16 in (0, 6, 10): place(music, sub(root + up, 0.42), t, 0.72 * min(1, dr * 2)); place(music, kick(), t, dr * 1.4)
        if k % 8 == 4: place(music, snare(), t, dr * 1.1)
        if k % 2 == 0: place(music, hat(), t, dr * 0.5)
        elif k % 16 in (7, 15): place(music, hat(), t, dr * 0.35)
        if pz and k % 4 == 2: [place(music, pizz(m + up, 0.2), t, pz * 0.5) for m in c[:3]]
        t += q; k += 1
hit = lambda t, ms=(50, 57, 62, 65, 69), g=0.6: [[place(music, harp(m + 12, 0.7), t, g * 0.5) for m in ms], place(music, sub(ms[0] - 12, 0.6), t, 0.9), place(music, kick(), t, 1.0), place(music, snare(), t, 0.5)]
tip = lambda a, b, ms, r=0.24, g=0.5: [place(music, pizz(ms[k % len(ms)], 0.3), a + r * k, g) for k in range(max(0, int((b - a) / r)))]
beat(0, at(1), 1.0); hit(at(1, 1)); beat(at(1, 1) + 0.3, cut(4), 1.0, 0, 0.3, 0.45); tip(cut(4), cut(5), (50, 53, 57, 53, 56, 53)); beat(cut(5), at(8), 0.95, 0, 0.26, 0.3, 0.3, True); hit(at(8), (45, 51, 57, 60, 63), 0.45); tip(cut(9), at(10), (50, 51, 52, 53, 54, 55, 56, 57), 0.12, 0.5); hit(at(10, 1) - 0.1, (50, 57, 62, 65, 69), 0.7)
beat(cut(11), cut(12), 1.0, 0, 0.0, 0.3, 0.5); beat(cut(12), at(13), 1.0, 0, 0.32, 0.45); beat(at(13), cut(14), 1.08, 1, 0.0, 0.35, 0.5); beat(cut(14), at(15), 1.08, 1, 0.34, 0.5); beat(at(15), cut(16), 1.2, 2, 0.0, 0.45, 0.55); place(music, snare_roll(max(0.2, at(16, 3) - cut(16))), cut(16), 0.4); tip(cut(16), at(16, 3), (62, 63, 65, 66, 68, 69), 0.1, 0.4); hit(at(16, 3) - 0.05, (45, 51, 57, 60, 66), 0.8); beat(at(16, 3) + 0.35, cut(17), 1.3, 0, 0.36, 0.6)
beat(cut(17), cut(18), 1.25, 5, 0.38, 0.6); place(music, pad([50, 57, 61, 65, 68], at(19) - cut(18)), cut(18), 0.8); [place(music, glock(m, 0.7), cut(18) + 0.15 * k, 0.24) for k, m in enumerate([86, 89, 93, 97, 93, 89, 86, 85, 89, 92][: int((at(19) - cut(18)) / 0.15)])]; place(music, pad([38, 44, 50, 56], cut(20) - at(19)), at(19), 1.0); hit(at(19, 4), (44, 50, 56, 59, 65), 0.45)
place(music, pad([38, 50, 57, 65], cut(22) - cut(20)), cut(20), 0.7); tip(cut(20), cut(22) - 0.1, (62, 57, 65, 57, 61, 57, 64, 57), 0.3, 0.34); [place(music, pizz(m, 0.3), at(22) + 0.22 * k, 0.45) for k, m in enumerate((50, 51, 53))]; hit(at(22, 3), (50, 57, 62, 66, 69), 0.75); hit(at(23), (50, 56, 62, 65), 0.4)
beat(cut(24), cut(25), 0.95, 0, 0.32, 0.45); beat(cut(25), cut(26), 1.2, 3, 0.36, 0.55); beat(cut(26), cut(30), 1.1, 3, 0.3, 0.5, 0.4); place(music, pad([45, 52, 57, 60], cut(31) - cut(30)), cut(30), 0.7); tip(cut(30), cut(31) - 0.1, (69, 64, 72, 64), 0.33, 0.3); beat(cut(31), cut(32), 1.15, 0, 0.3, 0.5); beat(cut(32), cut(33), 1.25, 5, 0.38, 0.6); tip(cut(33), at(33, 6) - 0.1, (50, 53, 57, 53, 56, 53), 0.24, 0.5); hit(at(33, 6), (50, 57, 62, 66, 69), 0.6); beat(at(33, 6) + 0.3, DUR - 0.15, 1.0, 0, 0.36, 0.5)
# effects
def ratchet(d, r=0.045, g=0.4): [None for _ in ()]; o = np.zeros(int(d * SR) + SR // 4); [o.__setitem__(slice(int(k * r * SR), int(k * r * SR) + len(tick())), o[int(k * r * SR): int(k * r * SR) + len(tick())] + tick() * g) for k in range(int(d / r))]; return o
def wood_(f=210): n = int(0.12 * SR); t = tt(n); return (np.sin(2 * np.pi * f * t) + 0.6 * np.sin(2 * np.pi * f * 2.7 * t)) * np.exp(-t * 45) + 0.4 * lp(rng.standard_normal(n), 2500) * np.exp(-t * 90)
def servo(d=0.4, a=180, b=420): n = int(d * SR); t = tt(n); f = a + (b - a) * np.sin(np.pi * t / d); return lp(np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)), 1500) * env(n, 0.02, 0.05) * 0.22 + np.pad(ratchet(d), (0, 0))[:n] * 0.6
def creak(d=0.45): n = int(d * SR); t = tt(n); f = 240 + 160 * t / d + 40 * np.sin(2 * np.pi * 9 * t); return bp(2 * ((np.cumsum(f) / SR) % 1) - 1, 500, 2600) * (0.5 + 0.5 * np.sin(2 * np.pi * 23 * t)) * env(n, 0.03, 0.1) * 0.5
def boo(d=1.0): n = int(d * SR); t = tt(n); f = 420 + 160 * np.sin(np.pi * t / d) + 18 * np.sin(2 * np.pi * 6 * t); return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.15, 0.35) * 0.6
def cricket(): n = int(0.16 * SR); t = tt(n); return np.sin(2 * np.pi * 4300 * t) * (np.sin(2 * np.pi * 32 * t) > 0) * env(n, 0.01, 0.03) * 0.3
def whistle(ms): return np.concatenate([np.sin(2 * np.pi * np.cumsum(m2f(m) * np.ones(int(0.17 * SR))) / SR) * env(int(0.17 * SR), 0.02, 0.04) for m in ms]) * 0.4
skip = (1, 3, 6, 8, 10, 13, 15, 19, 22, 27, 28, 29); [place(sfx, whoosh(0.2, 700, 2600), cut(i) - 0.12, 0.3) for i in range(2, 34) if i not in skip]
place(sfx, servo(0.35), 0.05, 0.9); place(sfx, wood_(170), 0.45, 1.4); place(sfx, bang(), at(0, 3), 0.45); place(sfx, crowd(1.3), at(0, 4), 0.35); place(sfx, ding(), at(1, 1), 0.5); [place(sfx, buzz(), at(i, 1) + 0.22, 0.6) for i in (2, 3)]; [place(sfx, pop(), at(i), 0.6) for i in (2, 3)]
[place(sfx, wood_(300), cut(4) + 0.22 * k, 0.4) for k in range(4)]; place(sfx, creak(), at(5, 4) - 0.05, 0.7); place(sfx, ratchet(cut(7) - at(5, 6), 0.09), at(5, 6), 0.8); place(sfx, creak(), at(7, 2) - 0.05, 0.7); [place(sfx, whoosh(0.07, 900, 1600), at(8) + 0.09 * k, 0.25) for k in range(5)]; place(sfx, ratchet(at(10) - cut(9), 0.055, 0.8), cut(9), 1.0); place(sfx, servo(0.5, 120, 700), at(10, 1) - 0.12, 1.2); place(sfx, ding(), at(10, 1), 0.5)
place(sfx, scrape(0.5), at(11, 1), 0.35); place(sfx, servo(0.7), at(12, 2), 1.0); place(sfx, scrape(0.4), at(12, 2) + 0.15, 0.3); place(sfx, wood_(240), at(12, 5), 1.2); place(sfx, whistle((86, 88, 86, 83)), at(13), 0.35); place(sfx, scrape(0.3), at(13) + 0.1, 0.3); place(sfx, servo(0.35), at(14, 2), 1.0); place(sfx, whoosh(0.4, 600, 1800), at(14, 5), 0.6); place(sfx, wood_(320), cut(15) - 0.05, 0.7)
[place(sfx, wood_(260 + 40 * k), at(15) + 0.11 * k, 0.9) for k in range(5)]; place(sfx, servo(max(0.3, at(16, 3) - cut(16)), 200, 900), cut(16), 1.2); [place(sfx, hiss(0.3), cut(16) + 0.25 * k, 0.4) for k in range(3)]; place(sfx, bang(), at(16, 3) - 0.05, 0.8); [place(sfx, wood_(180 + 300 * float(rng.random())), at(16, 3) + 0.1 + 0.055 * k + 0.05 * float(rng.random()), 0.8 * (1 - k / 30)) for k in range(20)]; place(sfx, crowd(1.0), at(16, 4), 0.45)
[place(sfx, wood_(170), cut(17) + 0.36 * k + 0.15, 0.9) for k in range(int((cut(18) - cut(17)) / 0.36))]; [place(sfx, ding(), cut(17) + 0.36 * k + 0.2, 0.25) for k in range(int((cut(18) - cut(17)) / 0.36))]; place(sfx, whoosh(1.2, 500, 2400), cut(18), 0.4); place(sfx, boo(1.1), at(19, 4) - 0.35, 0.9); place(sfx, crowd(0.6), at(19, 4), 0.4)
[place(sfx, cricket(), cut(20) + 0.42 * k, 0.6) for k in range(int((cut(22) - cut(20)) / 0.42))]; place(sfx, creak(0.7), at(21, 4), 0.9); place(sfx, creak(0.4), at(22), 0.5); place(sfx, pop(), at(22, 3) - 0.05, 1.2); place(sfx, hiss(0.4), at(22, 3), 0.4); place(sfx, cricket(), at(23) + 0.2, 0.5)
[place(sfx, wood_(240), at(24, 2) + 0.42 * k, 0.5) for k in range(5)]; [place(sfx, whoosh(0.32, 500, 1300), cut(25) + 0.35 * k, 0.6) for k in range(4)]; [place(sfx, squeak(), cut(25) + 0.35 * k, 0.2) for k in range(4)]
for i in (26, 28): place(sfx, creak(0.3), at(i, 2) - 0.1, 0.8); place(sfx, whoosh(0.3, 500, 1500), at(i, 2) - 0.05, 0.8); place(sfx, stamp(), at(i, 2) + 0.2, 0.6); place(sfx, ratchet(0.4, 0.05), at(i, 2), 0.6)
place(sfx, hiss(0.6), at(30, 5), 0.25); place(sfx, crowd(cut(32) - cut(31)), cut(31), 0.3); place(sfx, paper_rip(), cut(31) + 0.1, 0.3); place(sfx, crowd(cut(33) - cut(32)), cut(32), 0.55); [place(sfx, ding(), at(32, 1) + 0.13 * k, 0.3) for k in range(8)]; [place(sfx, beep(1250 + 300 * k, 0.09), cut(33) + 0.12 + 0.16 * k, 0.5) for k in range(2)]; place(sfx, creak(0.3), at(33, 6) - 0.1, 0.7); place(sfx, pop(), at(33, 6), 1.0); place(sfx, ratchet(DUR - at(33, 6) - 0.3, 0.09), at(33, 6), 0.5); place(sfx, squeak(), at(33, 9), 0.4)
master(ROOT, music, sfx)
