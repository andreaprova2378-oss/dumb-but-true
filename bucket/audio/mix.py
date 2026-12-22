"""War of the bucket: a medieval saltarello (shawm, drone, tabor, tambourine), epic low drums for the armies, a small comic flute for the bucket itself."""
import os, sys, json; HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, os.path.join(ROOT, "..", "paper"))
from sound import *
S, c = [], []
for w in json.load(open(ROOT + "/voice/words.json")):
    c.append(w)
    if w["word"][-1] in ".!?": S.append(c); c = []
at = lambda i, j=0: S[i][min(j, len(S[i]) - 1)]["start"]; end = lambda i: S[i][-1]["end"]; cut = lambda i: (end(i - 1) + at(i)) / 2 if i else 0
DUR = round((end(len(S) - 1) + 1.0) * 30) / 30; N = int(DUR * SR); music, sfx = np.zeros(N), np.zeros(N)
def shawm(m, d): n = int(d * SR); t = tt(n); f = m2f(m) * (1 + 0.004 * np.sin(2 * np.pi * 6 * t)); p = 2 * np.pi * np.cumsum(f) / SR; return bp(sum(np.sin(k * p) / k ** 0.7 for k in range(1, 9)), 500, 3200) * env(n, 0.015, 0.05) * 0.4
def horns(ms, d=0.4): n = int(d * SR); t = tt(n); return lp(sum(2 * ((m2f(m) * t) % 1) - 1 for m in ms), 1300) / len(ms) * env(n, 0.03, 0.1) * 0.9
def tabor(f=150): n = int(0.18 * SR); t = tt(n); return (np.sin(2 * np.pi * np.cumsum(f + 90 * np.exp(-t * 50)) / SR) + 0.35 * bp(rng.standard_normal(n), 800, 5000) * np.exp(-t * 40)) * np.exp(-t * 17)
def tamb(g=1.0): n = int(0.1 * SR); t = tt(n); return g * hp(rng.standard_normal(n), 6500) * np.exp(-t * 34)
A = [69, 71, 72, 74, 72, 71, 69, None, 67, 69, 71, 69, 74, None, 76, 74, 72, 71, 72, 74, 71, 69, 67, None, 69, 67, 65, 67, 69, None, 69, None]
def salt(a, b, sp=1.0, up=0, g=0.7, dr=1.0, dro=0.35):
    t, k, q = a, 0, 0.165 / sp
    if dro and b > a + 0.1: d = b - a; n = int(d * SR); x = tt(n); place(music, lp(sum(2 * ((m2f(m + up) * x) % 1) - 1 for m in (45, 52)), 500) * env(n, 0.05, 0.08) * 0.35, a, dro)
    while t < b - 0.03:
        m = A[k % 32]
        if m and g: place(music, shawm(m + up, q * 0.95), t, g); place(music, koto(m + up - 12, 0.3), t, 0.25)
        if k % 6 in (0, 3, 5): place(music, tabor(150 if k % 6 == 0 else 210), t, 0.7 * dr)
        place(music, tamb(0.3 if k % 3 == 0 else 0.13), t, dr); t += q; k += 1
def bk(a, b, up=0): [place(music, flute(m + up, 0.13, 0.5), a + 0.2 * k, 0.8) or place(music, pluck(m + up - 12, 0.2), a + 0.2 * k, 0.4) for k, m in enumerate([69, 72, 76, 72, 74, 71, 74, 77, 76, 72, 69, 68] * 6) if a + 0.2 * k < b - 0.05]
def drums(a, b, sp=1.0, g=1.0, hrn=None):
    t, k, q = a, 0, 0.22 / sp
    while t < b - 0.03:
        if k % 4 in (0, 3): place(music, taiko(g), t, 0.9)
        else: place(music, taiko(0.6 * g, 95), t, 0.5)
        if hrn and k % 8 == 0: place(music, horns([m + (k // 8) % 3 for m in hrn], q * 6), t, 0.6)
        t += q; k += 1
def tip(a, b, up=0): [place(music, pluck(m + up, 0.2), a + 0.21 * k, 0.65) for k, m in enumerate([45, 48, 52, 48, 44, 47, 50, 47] * 9) if a + 0.21 * k < b - 0.05]
def sting(t, ms=(45, 52, 57, 60, 64), g=0.9): place(music, horns(ms, 0.5), t, g); place(music, taiko(1.0), t, 1.0); place(music, tamb(0.6), t)
def wah(t): [place(music, shawm(m - 12, 0.22 if k < 2 else 0.6), t + 0.22 * k, 0.8) for k, m in enumerate((64, 63, 57))]
sting(0.02, (57, 61, 64), 0.5); bk(0.15, cut(1)); drums(cut(1), cut(2), 1.1, 1.0, (45, 52, 57)); salt(cut(2), cut(4), 1.05, 0, 0.8); salt(cut(4), cut(5), 1.35, 2, 0.8, 1.3); tip(cut(5), cut(6)); salt(cut(6), cut(7), 1.6, 0, 0.9, 1.2); sting(at(7), (44, 50, 56, 59), 0.9); bk(at(8), cut(9), 5); bk(cut(9), cut(10), -5)
drums(cut(10), cut(11), 1.3, 1.1, (45, 52, 57, 61)); sting(at(10, 5), (45, 52, 57, 61, 64), 0.9); place(music, flute(69, 0.3, 0.6), at(11), 0.9); place(music, flute(68, 0.4, 0.6), at(11, 2), 0.9); tip(cut(12), cut(14), 0); drums(cut(14), cut(15), 0.8, 0.9); [place(music, horns([m, m + 7, m + 12], d), at(15) + q, 0.9) for m, q, d in ((57, 0, 0.18), (57, 0.22, 0.18), (57, 0.44, 0.6))]; drums(cut(16), cut(17), 1.9, 1.2, (47, 54, 59))
bk(cut(17), cut(18), 0); salt(cut(18), cut(19), 1.8, 2, 0.9, 1.3); salt(cut(19), cut(20), 1.5, 5, 0.9, 1.2); [sting(t, ms, 0.8) for t, ms in ((at(20, 4), (48, 55, 60, 64)), (at(21), (50, 57, 62, 66)), (at(22), (52, 59, 64, 68)))]; tip(cut(23), cut(24), 5); sting(at(24), (57, 61, 64, 69, 73), 1.1); salt(at(24) + 0.3, cut(25), 1.5, 5, 1.0, 1.3)
tip(cut(25), cut(26), 0); bk(cut(26), cut(27), 0); salt(cut(27), cut(28), 0.95, 0, 0.7, 0.7); sting(at(28), (57, 61, 64, 69), 0.7); tip(cut(29), end(30) - 0.15, -3); wah(end(30) + 0.0)
P = lambda x, t, g=1.0: place(sfx, x, t, g)
def steps(a, b, d=0.16, g=0.4): [P(thump(), a + d * k, g) for k in range(int((b - a) / d))]
def clank(f=1500): n = int(0.3 * SR); t = tt(n); return sum(np.sin(2 * np.pi * f * r * t) for r in (1, 1.51, 2.34, 3.1)) * np.exp(-t * 16) * 0.25
P(pop(), 0.05, 0.6); P(clank(900), 0.1, 0.4); P(crowd(cut(2) - cut(1)), cut(1), 0.6); steps(cut(1), cut(2), 0.14, 0.3); P(paper_rip(0.2), cut(2), 0.4); P(stamp(), at(2) + 0.1, 0.7); P(stamp(), at(2) + 0.3, 0.7); P(stamp(), at(3), 0.9); P(gag_snd(0.4), at(4, 3), 0.3); steps(cut(5), cut(6), 0.42, 0.25); P(squeak(), at(5, 9), 0.4); P(squeak(), at(6), 0.6); steps(cut(6), cut(7), 0.13, 0.5); P(clank(), at(6, 1), 0.6)
P(clank(900), at(8), 0.4); P(ding(), at(9, 4), 0.3); P(rumble(1.6), at(10), 0.6); steps(at(10), cut(11), 0.24, 0.8); P(stamp(), at(10, 5), 1.3); P(clank(900), at(11, 2), 0.5); [P(clank(2100 + 300 * (k % 3)), cut(12) + 0.13 * k, 0.12) for k in range(14)]; steps(cut(14), cut(15), 0.2, 0.8); P(horn(0.7), at(15), 0.4); P(crowd(cut(17) - cut(16)), cut(16), 1.0); steps(cut(16), cut(16) + 0.7, 0.07, 0.8); P(crash(1.6), cut(16) + 0.7, 0.8); [P(clank(1200 + 400 * hh_), cut(17) + 0.14 * k, 0.35) for k, hh_ in enumerate((0, 1, 2, 1, 0, 2, 1, 0))]
steps(cut(18), cut(20), 0.09, 0.6); P(crowd(cut(19) - cut(18)), cut(18), 0.5); P(boom(0.6), at(19, 10), 0.5); [P(ding(), at(21) + 0.05 * k, 0.25) for k in range(6)]; P(stamp(), at(22), 0.8); P(tick(), at(23, 2), 0.6); P(crowd(0.9), at(24), 0.7); P(clank(900), at(24, 1), 0.7); P(paper_rip(0.25), cut(25), 0.4); P(squeak(), cut(26) + 0.1, 0.3); P(stamp(), at(27), 0.7); P(gull(), at(27, 4), 0.1); P(ding(), at(28, 1), 0.7); P(squeak(), at(30), 0.35); P(pop(), end(30) - 0.1, 0.7); P(clank(900), end(30), 0.6)
master(ROOT, music, sfx)
