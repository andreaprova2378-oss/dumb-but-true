"""Lawn chair: 1982 synth-pop (square-wave arpeggios, octave synth bass, gated drums, brassy stabs), balloon squeaks, pops, wind, jet, zaps."""
import os, sys, json; HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, os.path.join(ROOT, "..", "paper"))
from sound import *
S, c = [], []
for w in json.load(open(ROOT + "/voice/words.json")):
    c.append(w)
    if w["word"][-1] in ".!?": S.append(c); c = []
at = lambda i, j=0: S[i][j]["start"]; end = lambda i: S[i][-1]["end"]; cut = lambda i: (end(i - 1) + at(i)) / 2
DUR = round((end(len(S) - 1) + 0.9) * 30) / 30; N = int(DUR * SR); music, sfx = np.zeros(N), np.zeros(N); BT = 60 / 124
def sq(m, d=0.12, duty=0.5, cut=3200): n = int(d * SR); t = tt(n); ph = (m2f(m) * t) % 1; return lp(np.where(ph < duty, 1.0, -1.0), cut) * env(n, 0.003, 0.03) * 0.35
def sbass(m, d=0.2): n = int(d * SR); t = tt(n); ph = (m2f(m) * t) % 1; x = 2 * ph - 1; return (lp(x, 700) + 0.5 * lp(x, 3000) * np.exp(-t * 18)) * env(n, 0.003, 0.04) * 0.9
def stab(ms, d=0.25): n = int(d * SR); t = tt(n); x = sum(lp(2 * ((m2f(m) * (1 + 0.003 * k) * t) % 1) - 1, 2600) for k, m in enumerate(ms)) / len(ms); return x * env(n, 0.01, 0.12) * 0.8
def gsnare(): n = int(0.3 * SR); t = tt(n); return (bp(rng.standard_normal(n), 700, 7000) + 0.4 * np.sin(2 * np.pi * 180 * t)) * np.where(t < 0.22, 1.0, 0.0) * np.exp(-t * 4)
CH = [(45, [57, 60, 64, 69]), (41, [57, 60, 65, 69]), (43, [55, 59, 62, 67]), (40, [56, 59, 64, 68])]
def pop80(a, b, sp=1.0, up=0, dr=1.0, arp=0.3, bs=0.8):
    t, k, q = a, 0, BT / sp / 4
    while t < b - 0.02:
        root, ch = CH[(k // 16) % 4]
        place(music, sbass(root + up + (12 if k % 2 else 0), q * 0.9), t, bs)
        if arp: place(music, sq(ch[(k * 3) % 4] + 12 + up, q * 0.95, 0.3), t, arp)
        if k % 2 == 0: place(music, hat(), t, 0.25 * dr)
        if k % 8 == 0: place(music, kick(), t, 1.0 * dr)
        if k % 8 == 4: place(music, gsnare(), t, 0.55 * dr)
        if k % 16 == 14: place(music, kick(), t, 0.7 * dr)
        t += q; k += 1
hit = lambda t, ms=(57, 60, 64, 69), g=0.6: [place(music, stab(ms), t, g), place(music, kick(), t, 1.0), place(music, gsnare(), t, 0.5), place(music, sbass(ms[0] - 24, 0.4), t, 0.9)]
rise = lambda a, b, m0=48, g=0.3: [place(music, sq(m0 + k, 0.08, 0.5, 2400), a + (b - a) * k / 24, g) for k in range(24)]
fall = lambda a, b, m0=76, g=0.3: [place(music, sq(m0 - k, 0.09, 0.4, 2000), a + (b - a) * k / 16, g) for k in range(16)]
# music by section
pop80(0, cut(3), 1.0, 0, 1.0, 0.32); hit(at(0, 3)); hit(at(1, 2), (60, 64, 67, 72), 0.5)
pop80(cut(3), cut(4), 0.9, 2, 0.6, 0.28); hit(at(4, 5), (52, 55, 58, 61), 0.7); pop80(cut(4) + 0.3, cut(6), 0.85, 0, 0.4, 0.0, 0.7)
pop80(cut(6), cut(9), 1.0, 0, 1.0, 0.32); [place(music, sq(72 + (k % 5) * 2, 0.07, 0.5), at(6, 1) + k * (at(6, 5) - at(6, 1)) / 20, 0.22) for k in range(20)]
pop80(cut(9), cut(11), 1.05, 2, 0.8, 0.3); hit(at(10, 2), (59, 62, 66, 71), 0.5)
pop80(cut(11), at(12, 4), 0.9, 0, 0.5, 0.0, 0.6); hit(at(12, 4), (52, 58, 64, 70), 0.8); rise(at(13), at(13, 5), 50, 0.35)
pop80(cut(14), cut(16), 1.25, 5, 1.0, 0.34); hit(at(14), g=0.4); hit(at(15), (62, 65, 69, 74), 0.5)
place(music, pad([69, 73, 76, 81], cut(17) - cut(16)), cut(16), 0.5); [place(music, glock(88 + (k % 3) * 3, 0.5), cut(16) + 0.12 * k, 0.15) for k in range(7)]
pop80(cut(17), cut(19), 1.1, 3, 0.9, 0.3); hit(at(19, 5), (55, 59, 62, 65), 0.6); pop80(at(19, 5) + 0.3, cut(20), 1.1, 3, 0.7, 0.2)
pop80(cut(20), cut(23), 1.15, 0, 1.0, 0.32); hit(at(22, 2), (60, 64, 67, 72), 0.5)
place(music, pad([57, 60, 63], at(24) - cut(23)), cut(23), 0.6); hit(at(24, 1), (50, 56, 62, 68), 0.75); fall(at(24, 1) + 0.1, cut(25), 76, 0.3)
pop80(cut(25), at(25, 7), 0.75, -2, 0.4, 0.2, 0.6); hit(at(25, 7), (51, 57, 63, 69), 0.6); pop80(cut(26), at(26, 5) - 0.05, 1.2, -2, 0.8, 0.3)
pop80(cut(27), cut(29), 0.95, 0, 0.8, 0.28); hit(at(28), (57, 61, 64, 69), 0.5)
place(music, pad([64, 68, 71, 76], 1.0), cut(29), 0.5); pop80(cut(30), DUR - 0.25, 1.05, 0, 1.0, 0.34); hit(at(31, 4), (57, 61, 64, 69, 76), 0.7)
# effects
def squeal(d=0.25): n = int(d * SR); t = tt(n); return np.sin(2 * np.pi * np.cumsum(900 + 500 * np.sin(np.pi * t / d * 3)) / SR) * env(n, 0.01, 0.05) * 0.3
def zap(d=0.5): n = int(d * SR); t = tt(n); return (np.sign(np.sin(2 * np.pi * (60 + 40 * rng.random()) * t)) * 0.5 + hp(rng.standard_normal(n), 2500) * 0.6) * (0.6 + 0.4 * np.sign(np.sin(2 * np.pi * 23 * t))) * env(n, 0.005, 0.1)
def wind(d, g=1.0): n = int(d * SR); x = bp(rng.standard_normal(n), 300, 1600); return x * (0.6 + 0.4 * np.sin(2 * np.pi * 0.7 * tt(n))) * env(n, 0.3, 0.4) * g
skip = (1, 2, 5, 8, 10, 12, 13, 15, 21, 22, 24, 28, 31); [place(sfx, whoosh(0.2, 700, 2600), cut(i) - 0.12, 0.3) for i in range(2, len(S)) if i not in skip]
place(sfx, wind(cut(3)), 0, 0.5); place(sfx, squeak(), 0.3, 0.3); place(sfx, whoosh(0.5, 400, 2000), at(1), 0.4)
place(sfx, jet(1.6), cut(3), 0.25); place(sfx, stamp(), at(4, 5), 1.5); place(sfx, thump(), at(4, 5), 0.6); place(sfx, squeak(), at(5, 1), 0.2)
[place(sfx, squeal(0.18), at(6, 1) + k * (at(6, 5) - at(6, 1)) / 12, 0.35) for k in range(12)]; place(sfx, hiss(1.0), at(6, 1), 0.2); place(sfx, crowd(0.6), at(8, 6), 0.15)
place(sfx, pop(), at(9, 2), 0.5); place(sfx, pop(), at(9, 4), 0.5); place(sfx, ding(), at(10, 2), 0.4); place(sfx, pop(), at(10, 5), 0.6)
place(sfx, snip(), at(11, 2), 1.2); place(sfx, crowd(0.7), at(11, 3), 0.3); place(sfx, bang(), at(12, 4), 0.6); place(sfx, pop(), at(13, 3) - 0.05, 1.3); place(sfx, whoosh(1.0, 300, 3500), at(13), 0.7); place(sfx, crowd(1.0), at(13), 0.3)
place(sfx, wind(cut(16) - cut(14), 1.2), cut(14), 0.7); place(sfx, wind(cut(17) - cut(16), 0.8), cut(16), 0.6); [place(sfx, glock(96, 0.3), cut(16) + 0.2 + 0.18 * k, 0.12) for k in range(4)]
place(sfx, jet(2.6), cut(17), 0.9); place(sfx, beep(1000, 0.1), cut(18) + 0.1, 0.25); place(sfx, beep(1000, 0.1), cut(18) + 0.3, 0.25); place(sfx, gag_snd(0.35), at(19, 5), 0.8); place(sfx, splash(), at(19, 5), 0.5)
place(sfx, ding(), at(20, 2) - 0.08, 0.2); place(sfx, pop(), at(20, 2), 1.3); place(sfx, pop(), at(21), 1.3); place(sfx, pop(), at(21, 1), 1.1); place(sfx, wind(cut(23) - cut(22), 0.6), cut(22), 0.5)
place(sfx, whoosh(0.8, 2500, 300), at(24, 1), 0.6); place(sfx, wind(end(25) - cut(25), 0.4), cut(25), 0.4)
place(sfx, zap(0.6), at(25, 7), 0.9); place(sfx, buzz(), at(25, 7) + 0.4, 0.5); place(sfx, zap(0.9), cut(26), 0.6); place(sfx, thump(), at(26, 5), 1.0); place(sfx, spindown(1.2), at(26, 5), 0.5); place(sfx, crowd(0.8), at(26, 5) + 0.1, 0.25)
place(sfx, stamp(), at(27, 3), 1.0); place(sfx, ding(), at(28), 0.3); place(sfx, crowd(DUR - cut(29)), cut(29), 0.1); place(sfx, squeak(), at(31, 4), 0.2)
master(ROOT, music, sfx)
