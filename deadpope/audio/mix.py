"""Dead pope: a spooky little church organ and a comic bassoon, choir pads for the miracle, low drums for the angry city."""
import os, sys, json; HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, os.path.join(ROOT, "..", "paper"))
from sound import *
S, c = [], []
for w in json.load(open(ROOT + "/voice/words.json")):
    c.append(w)
    if w["word"][-1] in ".!?": S.append(c); c = []
at = lambda i, j=0: S[i][min(j, len(S[i]) - 1)]["start"]; end = lambda i: S[i][-1]["end"]; cut = lambda i: (end(i - 1) + at(i)) / 2 if i else 0
DUR = round((end(len(S) - 1) + 1.1) * 30) / 30; N = int(DUR * SR); music, sfx = np.zeros(N), np.zeros(N)
def org(ms, d, bright=1.0): n = int(d * SR); t = tt(n); return sum(np.sin(2 * np.pi * m2f(m) * h * t + 0.02 * np.sin(2 * np.pi * 5 * t)) * a for m in ms for h, a in ((0.5, 0.5), (1, 1), (2, 0.6 * bright), (3, 0.25 * bright), (4, 0.3 * bright), (8, 0.1 * bright))) / len(ms) * env(n, 0.02, 0.09) * 0.4
def bsn(m, d): n = int(d * SR); t = tt(n); f = m2f(m); return bp(sum(np.sin(2 * np.pi * f * k * t) / k ** 0.6 for k in range(1, 9)), 120, 1400) * env(n, 0.015, 0.06) * 0.5
def bell(m, d=2.4): n = int(d * SR); t = tt(n); f = m2f(m); return sum(a * np.sin(2 * np.pi * f * r * t) * np.exp(-t * k) for r, a, k in ((0.5, 0.5, 1.2), (1, 1, 1.8), (1.2, 0.5, 2.5), (2, 0.4, 3), (2.7, 0.25, 5))) * env(n, 0.003, 0.3) * 0.5
BL = [38, 45, 41, 45, 37, 45, 40, 45]; CH = [[62, 65, 69], [61, 64, 69], [62, 65, 70], [61, 64, 67]]; T = [74, None, 77, None, 81, 80, 81, None, 79, 77, 76, None, 73, None, None, None, 74, None, 70, None, 77, 76, 77, None, 76, 74, 73, None, 74, None, None, None]
def spook(a, b, sp=1.0, up=0, g=0.6, dr=0.6):  # bassoon bass, organ chords, organ tune
    t, k, q = a, 0, 0.19 / sp
    while t < b - 0.03:
        if k % 2 == 0: place(music, bsn(BL[(k // 2) % 8] + up, q * 1.2), t, 0.9)
        else: place(music, org([m + up for m in CH[(k // 8) % 4]], q * 0.6, 0.6), t, 0.5)
        m = T[k % 32]
        if m and g: place(music, org([m + up], q * 1.1, 1.0), t, g)
        if dr: place(music, tick(), t, 0.2 * dr); (place(music, taiko(0.4, 90), t, 0.4 * dr) if k % 4 == 0 else None)
        t += q; k += 1
def hold(ms, a, b, g=0.6): place(music, org(ms, max(0.3, b - a), 0.8), a, g)
def stab(t, ms=(50, 57, 62, 65, 68), g=1.0): place(music, org(ms, 0.7, 1.4), t, g); place(music, taiko(1.0), t, 1.0)
def tip(a, b, up=0): [place(music, bsn(m + up, 0.12), a + 0.23 * k, 0.8) for k, m in enumerate([50, 53, 57, 56, 49, 52, 55, 54] * 9) if a + 0.23 * k < b - 0.05]
def wah(t): [place(music, bsn(m, 0.24 if k < 3 else 0.7), t + 0.25 * k, 1.0) for k, m in enumerate((53, 52, 51, 50))]
def choir(ms, a, b, g=1.0): place(music, pad(list(ms), max(0.4, b - a)), a, g)
stab(0.02, (50, 57, 62, 65), 0.7); spook(0.35, cut(1)); tip(cut(1), cut(2)); stab(at(2, 2), (44, 50, 56, 59, 62), 1.1); spook(cut(3), cut(4), 0.9, -5, 0.5); [place(music, taiko(0.7), cut(4) + 0.4 * k, 0.7) for k in range(3)]; hold([50, 56, 62], at(4, 4), cut(5), 0.7); stab(at(5), (45, 51, 57, 60, 63)); spook(cut(6), cut(7), 1.4, 0, 0.6)
spook(cut(7), cut(9), 1.05, 5, 0.6); stab(at(9, 3) + 0.12, (50, 57, 62, 66), 0.9); stab(at(10), (44, 50, 56, 59), 0.9); place(music, bell(50, 1.8), at(11) + 0.3, 0.35); tip(cut(12), cut(14), 3); [place(music, bsn(m, 0.2), t, 0.8) for m, t in ((62, at(14)), (61, at(15) + 0.3), (62, at(15) + 0.8))]; stab(at(16), (43, 49, 55, 58, 61), 1.2)
spook(cut(17), cut(18), 1.25, 2, 0.7); tip(cut(18), at(18, 5), 0); stab(at(18, 5), (56, 62, 65), 0.5); spook(cut(19), at(19, 3), 1.4, 3, 0.7); [place(music, org([m], 0.12), at(19, 3) + 0.06 * k, 0.6) for k, m in enumerate((86, 83, 80, 77, 74, 71, 68, 65))]; hold([50, 57, 62, 66], cut(20), cut(22) - 0.05, 0.6); stab(at(22, 2), (38, 44, 50, 53), 0.9); spook(cut(23), cut(24), 0.95, 0, 0.5)
choir((62, 66, 69, 74), cut(24), cut(25), 1.4); [place(music, glock(m, 1.5), cut(24) + 0.2 * k, 0.4) for k, m in enumerate((86, 90, 93, 98, 93, 90, 86, 90, 93)) if cut(24) + 0.2 * k < cut(25) - 0.1]; [place(music, taiko(1.0 if k % 4 == 0 else 0.6), cut(25) + 0.17 * k, 0.8) for k in range(int((cut(26) - cut(25)) / 0.17))]; hold([45, 51, 57, 60], cut(25), cut(26), 0.7); spook(cut(26), cut(27), 1.6, 3, 0.8, 1.0); stab(at(27, 2) + 0.12, (43, 50, 55, 58), 1.0)
choir((62, 65, 69, 74), cut(28), cut(30), 1.1); hold([50, 57, 62, 66], cut(28), cut(30), 0.45); place(music, bell(62), at(29), 0.4); wah(at(30) - 0.1); spook(cut(31), cut(32), 1.0, 0, 0.6); tip(cut(32), at(33, 1), 0); stab(at(33, 2), (50, 57, 62, 66, 74), 0.9); place(music, bell(74, 1.0), end(33) + 0.08, 0.4)
P = lambda x, t, g=1.0: place(sfx, x, t, g)
def steps(a, b, d=0.2, g=0.5): [P(thump(), a + d * k, g) for k in range(int((b - a) / d))]
P(stamp(), at(0, 3), 0.7); [P(flies(cut(j) - cut(i)), cut(i), g) for i, j, g in ((1, 2, 0.35), (3, 4, 0.25), (11, 12, 0.5), (6, 7, 0.4))]; P(squeak(), at(1, 3), 0.4); P(thump(), at(2, 2), 1.2); [P(paper_rip(0.1), at(3, 2) + (end(3) - at(3, 2)) / 7 * k, 0.45) for k in range(7)]; P(growl(0.6), at(4, 4), 0.6); P(hiss(0.5), at(4, 5), 0.4); P(scrape(0.3), cut(5) + 0.1, 0.5); P(scrape(0.4), cut(6), 0.9); P(crash(0.8), cut(6) + 0.35, 0.4); P(gag_snd(0.4), cut(6) + 0.4, 0.8)
P(ding(), at(7, 3), 0.4); P(hiss(0.25), at(7, 1), 0.4); P(thump(), cut(8), 1.0); P(squeak(), at(8, 2), 0.3); [P(bang(), at(9, 3) + 0.12 + 0.18 * k, 0.45) for k in range(2)]; P(whoosh(0.5, 200, 800), at(11) + 0.2, 0.25); P(pop(), at(12, 3), 0.6); P(squeak(), at(14), 0.4); [P(squeak(), at(15) + 0.25 * k, 0.18) for k in range(4)]; P(stamp(), at(16) + 0.08, 1.5); P(bang(), at(16), 0.5); P(paper_rip(0.35), at(17, 3), 0.8); [P(snip(), at(18, 5) - 0.6 + 0.3 * k, 0.9) for k in range(3)]; P(pop(), at(18, 5) + 0.02, 0.6)
P(whoosh(0.5, 1800, 300), at(19, 3), 0.8); P(splash(), at(19, 3) + 0.55, 1.4); P(ding(), at(20), 0.5); P(bubbles(cut(23) - cut(22)), cut(22), 0.9); P(splash(), at(22, 3), 0.4); P(sea(cut(24) - cut(23)), cut(23), 0.4); P(gull(), at(23), 0.2); P(crowd(1.0), at(24, 5), 0.35); P(crowd(cut(27) - cut(25)), cut(25), 1.0); steps(cut(25), cut(26), 0.13, 0.6); P(paper_rip(0.35), at(26, 2), 0.8); P(crash(0.9), at(27, 2) + 0.12, 0.8); P(stamp(), at(27, 2) + 0.12, 1.2); P(stamp(), at(31, 3), 1.0); P(paper_rip(0.2), at(31, 3) - 0.1, 0.4); P(pop(), at(33, 2), 0.8)
master(ROOT, music, sfx)
