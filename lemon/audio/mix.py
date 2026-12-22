"""Lemon robber: a sneaky funk bass line with muted guitar and organ stabs; siren wobble; sad organ for the juice; bright vibes for the scientists."""
import os, sys, json; HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, os.path.join(ROOT, "..", "paper"))
from sound import *
S, c = [], []
for w in json.load(open(ROOT + "/voice/words.json")):
    c.append(w)
    if w["word"][-1] in ".!?": S.append(c); c = []
at = lambda i, j=0: S[i][min(j, len(S[i]) - 1)]["start"]; end = lambda i: S[i][-1]["end"]; cut = lambda i: (end(i - 1) + at(i)) / 2 if i else 0
DUR = round((end(len(S) - 1) + 1.4) * 30) / 30; N = int(DUR * SR); music, sfx = np.zeros(N), np.zeros(N)
def gtr(m, d=0.12): n = int(d * SR); t = tt(n); f = m2f(m); return bp(sum(np.sign(np.sin(2 * np.pi * f * k * t)) / k for k in (1, 2)), 500, 2800) * np.exp(-t * 28) * env(n, 0.002, 0.02) * 0.3
def fb(m, d=0.2): n = int(d * SR); t = tt(n); f = m2f(m); return lp(sum(np.sin(2 * np.pi * f * k * t) / k ** 0.8 * np.exp(-t * (3 + 2.5 * k)) for k in range(1, 8)), 1500) * env(n, 0.003, 0.04) * 0.75
def org(ms, d, g=1.0): n = int(d * SR); t = tt(n); return sum(np.sin(2 * np.pi * m2f(m) * h * t + 0.05 * np.sin(2 * np.pi * 6 * t)) * a for m in ms for h, a in ((1, 1), (2, 0.6), (3, 0.3), (4, 0.2))) / len(ms) * env(n, 0.008, 0.07) * 0.34 * g
def vib(m, d=0.9): n = int(d * SR); t = tt(n); f = m2f(m); return (np.sin(2 * np.pi * f * t) + 0.25 * np.sin(2 * np.pi * f * 4 * t) * np.exp(-t * 14)) * np.exp(-t * 4.5) * (1 + 0.25 * np.sin(2 * np.pi * 5.5 * t)) * env(n, 0.002, 0.05) * 0.4
BL = [40, None, 40, 43, None, 45, None, 46, 47, None, 45, None, 43, 40, None, 38]
def funk(a, b, q=0.125, up=0, drums=1.0, g=1.0, lead=None):
    t, k = a, 0; L = [76, None, None, 79, None, 81, 79, None, 76, None, 74, None, 76, None, None, None, 83, None, 81, 79, None, 76, None, 79, 81, None, 82, 81, None, 79, 76, None]
    while t < b - 0.03:
        m = BL[k % 16]
        if m: place(music, fb(m + up), t, g)
        if k % 4 == 2 or k % 16 == 11: [place(music, gtr(x + up), t, 0.6) for x in (64, 67, 71)]
        if drums: (place(music, kick(), t, 0.6 * drums) if k % 8 in (0, 5) else None); (place(music, snare(), t, 0.42 * drums) if k % 8 == 4 else None); place(music, hat(), t, (0.24 if k % 2 == 0 else 0.13) * drums)
        if lead and L[k % 32]: place(music, lead(L[k % 32] + up), t, 0.7)
        t += q; k += 1
def stab(t, ms=(52, 59, 64, 67, 71), g=1.0): place(music, org(ms, 0.5, 1.8), t, g); place(music, taiko(0.9), t, 0.8 * g)
def tip(a, b, up=0, q=0.21): [place(music, pizz(m + up), a + q * k, 0.85) for k, m in enumerate([40, 43, 47, 46, 39, 42, 46, 45] * 9) if a + q * k < b - 0.05]
def wah(t): [place(music, org([m, m - 5], 0.26 if k < 3 else 0.9, 1.6), t + 0.27 * k, 0.9) for k, m in enumerate((64, 63, 62, 61))]
funk(0.0, cut(2), 0.125, 0, 1.0); stab(at(2, 1), g=0.7); stab(at(3, 1), (53, 60, 65, 68, 72), 0.7); funk(cut(4), at(5, 5), 0.125, 0, 1.0, 1.0, vib); run = [place(music, vib(m), at(5, 5) + 0.07 * k, 0.8) for k, m in enumerate((88, 86, 83, 81, 79, 76, 74, 71))]
tip(cut(6), cut(10), 12); place(music, pad([52, 58, 63], cut(10) - at(9, 3)), at(9, 3), 0.8); [place(music, vib(m), at(10) + 0.06 * k, 0.9) for k, m in enumerate((64, 68, 71, 76, 80, 83, 88))]; stab(at(10, 2), (52, 59, 64, 68, 76), 0.9); funk(cut(11), at(13, 13), 0.125, 3, 0.8, 1.0); place(music, snare_roll(0.5), at(13, 13) - 0.15, 0.3); [place(music, vib(m, 1.3), at(14) + 0.09 * k, 0.9) for k, m in enumerate((76, 80, 83, 87, 92))]; [place(music, pizz(m), t, 1) for m, t in ((55, at(15)), (54, at(15, 1)), (53, at(15, 2)), (52, at(15, 4)))]
funk(cut(16), cut(17), 0.12, 0, 1.1); [place(music, org([76 + (k % 2), 71], 0.09, 1.4), cut(17) + 0.09 * k, 0.7) for k in range(int((cut(18) - cut(17)) / 0.09))]; funk(cut(18), cut(19), 0.105, 5, 1.3, 1.0, vib); stab(at(18, 9), (57, 64, 69, 73, 76), 0.8)
[place(music, vib(m, 0.5), cut(19) + 0.13 * k, 0.6) for k, m in enumerate([79, 79, 79, 76, 83, 83, 83, 79] * 2) if cut(19) + 0.13 * k < cut(20) - 0.1]; tip(cut(20), at(20, 4) - 0.1, 0, 0.16); [place(music, org([69 if k % 2 else 74], 0.24, 1.3), at(20, 4) - 0.1 + 0.25 * k, 0.7) for k in range(int((cut(21) - at(20, 4) + 0.1) / 0.25))]
place(music, pad([45, 52, 57, 60], cut(23) - cut(21)), cut(21), 1.0); [place(music, org([m], 0.45, 1.2), cut(21) + 0.4 * k, 0.6) for k, m in enumerate((72, 71, 69)) if cut(21) + 0.4 * k < cut(23)]; tip(cut(23), cut(24), 5); wah(cut(24)); funk(cut(25), at(25, 11), 0.14, 5, 0.5, 0.8); stab(at(25, 12), (51, 57, 63, 66), 0.8); stab(at(26, 2), (52, 59, 64, 68, 71), 0.8); tip(cut(27), cut(28), 12); [place(music, vib(m, 0.7), at(28) + 0.11 * k, 0.8) for k, m in enumerate((64, 71, 76, 83, 88, 83, 79, 76, 72, 71, 71, 72, 74, 76)) if at(28) + 0.11 * k < cut(29)]
funk(cut(29), at(29, 8), 0.125, 0, 0.9, 1.0, vib); place(music, pad([52, 59, 64], cut(30) - at(29, 8)), at(29, 8), 0.7); stab(at(30, 1), (51, 57, 60, 66, 72), 1.1); wah(end(30) + 0.12)
P = lambda x, t, g=1.0: place(sfx, x, t, g)
P(crowd(1.5), 0.0, 0.35); P(squeak(), 0.1, 0.3); P(splash(), at(1, 2), 0.35); P(stamp(), at(2, 1), 0.9); P(stamp(), at(3, 1), 0.9); P(whoosh(0.4), at(4, 2) - 0.2, 0.5); [P(beep(1500, 0.06), at(4, 3) + 0.4 * k, 0.12) for k in range(4)]; P(sparkle(), at(5, 5), 0.7); P(hiss(0.5), at(7, 6), 0.35); P(whoosh(0.3), at(8) - 0.15, 0.4); P(growl(0.4), at(9, 5), 0.2); P(ding(), at(10, 2), 0.8); P(pop(), at(10, 2), 0.6); [P(squeak(), at(13, 1) + 0.16 * k, 0.35) for k in range(7)]; [P(splash(), at(13, 3) + 0.4 * k, 0.3) for k in range(3)]; P(snip(), at(13, 11), 1.0); P(bang(), at(13, 11), 0.25); P(whoosh(0.3), at(14) - 0.15, 0.6); P(sparkle(), at(14, 1), 0.5); P(whoosh(0.4), at(15, 2), 0.4); P(pop(), at(15, 4), 0.5)
[P(thump(), cut(16) + 0.2 * k, 0.4) for k in range(5)]; P(hiss(cut(18) - cut(17)), cut(17), 0.7); P(coins(), at(18, 3), 0.8); [P(thump(), at(18, 4) + 0.17 * k, 0.5) for k in range(7)]; P(stamp(), at(18, 9), 1.1); P(coins(), at(18, 9) + 0.1, 0.6); P(buzz(), cut(19) + 0.05, 0.2); P(whoosh(0.4), at(19, 4) - 0.1, 0.4); [P(bang(), at(20, 3) + 0.17 * k, 0.6) for k in range(3)]; P(crash(0.5), at(20, 4) - 0.1, 0.4); P(squeak(), at(21), 0.3); P(whoosh(0.3), at(23, 1), 0.4); P(stamp(), at(24, 4), 0.7); P(paper_rip(0.2), cut(25), 0.5); P(stamp(), at(25, 12), 1.0); P(stamp(), at(26, 2), 1.0); P(ding(), at(26, 2), 0.4); P(scrape(0.7), at(28), 0.35); P(splash(), at(29, 5), 0.25); P(ding(), at(29, 6), 0.6); P(snip(), at(30, 1), 0.9); P(gag_snd(0.4), at(30, 2) + 0.1, 0.5)
master(ROOT, music, sfx)
