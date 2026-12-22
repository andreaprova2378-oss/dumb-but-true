"""The 1904 marathon: ragtime piano (stride left hand, syncopated right) that trips, falls asleep, breaks down and staggers with the runners."""
import os, sys, json; HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, os.path.join(ROOT, "..", "paper"))
from sound import *
S, c = [], []
for w in json.load(open(ROOT + "/voice/words.json")):
    c.append(w)
    if w["word"][-1] in ".!?": S.append(c); c = []
at = lambda i, j=0: S[i][j]["start"]; end = lambda i: S[i][-1]["end"]; cut = lambda i: (end(i - 1) + at(i)) / 2
DUR = round((end(29) + 0.9) * 30) / 30; N = int(DUR * SR); music, sfx = np.zeros(N), np.zeros(N); beat = 60 / 116 / 2
def piano(m, d=0.6, g=1.0):
    n = int(d * SR); t = tt(n); f = m2f(m); x = sum(np.sin(2 * np.pi * f * k * (1 + 0.0004 * k * k) * t + k) * (0.62 ** (k - 1)) * np.exp(-t * (3 + 1.6 * k)) for k in range(1, 8)); x += 0.5 * np.sin(2 * np.pi * f * 1.004 * t) * np.exp(-t * 4)
    return g * (x + 0.25 * bp(rng.standard_normal(n), 800, 3000) * np.exp(-t * 90)) * env(n, 0.002, 0.06)
MAJ = [(36, [52, 55, 60]), (43, [53, 55, 59]), (36, [52, 55, 60]), (41, [53, 57, 60]), (36, [52, 55, 60]), (45, [52, 55, 61]), (38, [54, 57, 60]), (43, [53, 55, 59])]
MIN = [(45, [52, 57, 60]), (40, [52, 56, 59]), (45, [52, 57, 60]), (38, [53, 57, 62])]
RAG = [76, 79, None, 76, 79, None, 84, 83, 81, None, 79, 76, None, 74, 72, None, 76, 77, 78, 79, None, 84, None, 81, 79, None, 76, 74, None, 72, None, 71]
SAD = [69, None, 72, 71, None, 69, 68, None, 69, None, 76, 75, None, 72, None, 71]
def rag(a, b, prog=MAJ, tune=RAG, g=0.5, bpm=1.0, up=0, drum=0.35, bend=0.0):
    t, k, q = a, 0, beat / 2 / bpm
    while t < b - 0.03:
        root, ch = prog[(k // 8) % len(prog)]
        if k % 4 == 0: place(music, piano(root + (0 if k % 8 == 0 else 7 if root < 43 else -5), 0.5), t, 0.7); place(music, bass(root, 0.25), t, 0.35)
        if k % 4 == 2: [place(music, piano(m, 0.25), t, 0.3) for m in ch]
        n = tune[k % len(tune)]
        if n: place(music, piano(n + up, 0.5), t, g); place(music, piano(n + up + 12, 0.4), t, g * 0.35)
        if drum and k % 4 == 2: place(music, snare(), t, drum * 0.5)
        if drum and k % 4 == 0: place(music, kick(), t, drum)
        t += q * (1 + bend * (t - a) / max(b - a, 0.1)); k += 1
rag(0, cut(4)); rag(cut(4), cut(6), MIN, SAD, 0.5, 0.85, 0, 0.2); rag(cut(6), cut(7), MIN, SAD, 0.55, 1.5, 12, 0.6)
rag(cut(7), cut(10), MAJ, RAG, 0.45, 1.0, 0, 0.3); [place(music, piano(m, 1.2), at(10, 2), 0.6) for m in (39, 45, 51, 54)]; rag(cut(11), at(11, 1), MAJ, RAG, 0.4, 0.7, 0, 0)
[place(music, glock(m, 1.0), at(11, 1) + 0.2 + i * 0.28, 0.35) for i, m in enumerate((79, 76, 74, 72))]; place(music, pad([48, 55, 60], cut(12) - at(11, 1)), at(11, 1), 0.5)
rag(cut(12), cut(13), MIN, SAD, 0.5, 0.9, 0, 0.25); rag(cut(13), at(14, 4) - 0.1, MAJ, RAG, 0.55, 1.25, 0, 0.45)
[place(music, piano(m, 0.5), at(14, 4) + i * 0.09, 0.6) for i, m in enumerate((72, 69, 66, 61, 57, 52, 47, 41))]
rag(cut(15), at(16), MAJ, RAG, 0.55, 1.25, 0, 0.5); rag(at(16), at(18, 1), MAJ, RAG, 0.6, 1.15, 12, 0.6)
place(music, piano(61, 1.4), at(18, 3), 0.6); place(music, piano(60, 1.4), at(18, 3), 0.6); place(music, pad([45, 51, 57], cut(20) - at(18, 3)), at(18, 3), 0.7)
rag(cut(20), at(22, 5), MIN, SAD, 0.5, 0.72, 0, 0.15); rag(at(22, 5), at(23), MIN, SAD, 0.45, 0.8, -5, 0.2); rag(at(23), cut(24), MAJ, RAG, 0.5, 2.0, 12, 0.6)
rag(cut(24), cut(25), MIN, SAD, 0.5, 0.9, 0, 0.45); place(music, pad([48, 55, 60, 64], cut(27) - cut(25)), cut(25), 0.6); [place(music, glock(m, 1.0), cut(25) + 0.1 + i * 0.4, 0.35) for i, m in enumerate((79, 76, 74, 72, 74))]
rag(at(27), DUR - 0.55, MAJ, RAG, 0.6, 1.3, 0, 0.6); [place(music, piano(m, 1.2), DUR - 0.55, 0.6) for m in (36, 48, 60, 64, 67, 72)]; place(music, kick(), DUR - 0.55, 0.8)
# effects
for i in [1, 2, 4, 5, 6, 7, 9, 10, 11, 12, 13, 14, 15, 16, 18, 20, 22, 24, 25, 27, 29]: place(sfx, paper_rip(), cut(i) - 0.12, 0.4)
def engine(d, f=62): n = int(d * SR); t = tt(n); return lp((np.sin(2 * np.pi * f * t) > 0.7) * 1.0 + 0.4 * rng.standard_normal(n), 700) * (0.55 + 0.45 * (np.sin(2 * np.pi * 9 * t) > 0)) * env(n, 0.05, 0.1)
def honk(): n = int(0.22 * SR); t = tt(n); return lp(np.sign(np.sin(2 * np.pi * 330 * t)) + np.sign(np.sin(2 * np.pi * 415 * t)), 2200) * env(n, 0.01, 0.06) * 0.5
def bark(): n = int(0.16 * SR); t = tt(n); f = 420 * np.exp(-t * 5) + 90 * np.sin(2 * np.pi * 30 * t); return lp(np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * 0.7 + 0.8 * rng.standard_normal(n), 2400) * env(n, 0.008, 0.08)
def snore(): n = int(0.8 * SR); t = tt(n); return lp(rng.standard_normal(n), 420) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 27 * t))) * np.sin(np.pi * t / 0.8) ** 2 * 2.5
def steps(a, b, g=0.35, r=0.13):
    t = a
    while t < b: place(sfx, stamp(), t, g); t += r
place(sfx, engine(cut(1)), 0, 0.7); place(sfx, honk(), at(0, 7), 0.7); place(sfx, honk(), at(0, 7) + 0.26, 0.6); place(sfx, crowd(cut(2) - cut(1)), cut(1), 0.3); place(sfx, bark(), at(1, 7), 0.6); place(sfx, bark(), at(1, 8) + 0.1, 0.6); place(sfx, snore(), cut(1), 0.5)
place(sfx, bang(), at(2, 1), 0.8); steps(at(2, 1), cut(4)); place(sfx, crowd(1.4), at(2, 1), 0.5); place(sfx, hiss(0.7), at(3), 0.3); place(sfx, whoosh(0.8, 300, 1600), at(3, 1), 0.6)
place(sfx, thump(), cut(4) + 0.1, 0.6); place(sfx, buzz(), at(4, 4), 0.35); place(sfx, bubbles(1.6), cut(5) + 0.4, 0.5); [place(sfx, thump(), at(5, 1) + 0.25 + 0.4 * i, 0.8) for i in range(2)]
steps(cut(6), cut(7), 0.5, 0.1); [place(sfx, bark(), cut(6) + 0.25 + 0.43 * i, 0.75) for i in range(7)]
place(sfx, ding(), at(7), 0.4); [place(sfx, snip(), at(7) + 0.12 * i, 0.3) for i in range(6)]; steps(at(8), cut(9), 0.6, 0.17); place(sfx, pop(), at(9, 2), 0.4); [place(sfx, chomp(), at(9, 6) + 0.17 * i, 1.0) for i in range(6)]
place(sfx, gag_snd(), at(10), 0.7); place(sfx, buzz(), at(10, 2), 0.6); place(sfx, thump(), at(11, 1) + 0.25, 1.0); place(sfx, snore(), at(11, 4), 0.9)
steps(cut(12), at(12, 3), 0.4); place(sfx, squeak(), at(12, 3), 0.5); place(sfx, buzz(), at(12, 3) + 0.1, 0.35)
place(sfx, whoosh(0.4, 400, 2000), cut(13), 0.6); place(sfx, engine(at(14, 4) - cut(13), 74), cut(13), 0.8); place(sfx, honk(), at(13, 5), 0.6); place(sfx, honk(), at(13, 5) + 0.3, 0.6); place(sfx, crowd(1.2), at(13, 4), 0.5)
place(sfx, bang(), at(14, 4) - 0.06, 1.2); place(sfx, crash(1.4), at(14, 4), 0.6); place(sfx, spindown(1.2), at(14, 4), 0.6); [place(sfx, tick(), at(14, 4) + 0.3 + 0.16 * i, 0.4) for i in range(4)]
steps(cut(15) + 0.4, at(16, 1), 0.5, 0.13); place(sfx, crowd(at(18, 1) - at(16)), at(16), 1.2); place(sfx, ding(), at(16), 0.6); [place(sfx, pop(), at(16, 1) + 0.1 * i, 0.35) for i in range(8)]
place(sfx, scrape(0.7), at(18, 1) - 0.1, 0.8); place(sfx, gag_snd(0.3), at(19, 5) + 0.2, 0.4); place(sfx, ding(), at(20, 1), 0.5); [place(sfx, squeak(), at(21) + 0.3 * i, 0.2) for i in range(4)]
place(sfx, bubbles(1.0), at(22, 6), 0.8); place(sfx, bubbles(0.8), at(22, 8), 0.8); [place(sfx, pop(), at(22, j), 0.5) for j in (6, 8)]; steps(at(23), cut(24), 0.6, 0.055); place(sfx, whoosh(0.9, 400, 3500), at(23), 0.5)
steps(cut(24), cut(25), 0.35, 0.3); [place(sfx, snip(), cut(24) + 0.2 + 0.07 * i, 0.3) for i in range(42)]; place(sfx, crowd(1.6), at(24, 6), 0.7); place(sfx, pop(), at(24, 6), 0.5)
place(sfx, snore(), at(25), 0.9); place(sfx, snore(), at(26, 1), 0.9); [place(sfx, squeak(), at(26, 3) + 0.14 * i, 0.25) for i in range(3)]
place(sfx, whoosh(0.3, 500, 3000), at(27), 0.7); place(sfx, ding(), at(27), 0.5); steps(at(28), at(29, 3), 0.55, 0.12); place(sfx, crowd(DUR - at(29, 1)), at(29, 1), 1.2); place(sfx, ding(), at(29, 4), 0.6); place(sfx, chomp(), DUR - 0.3, 1.0)
master(ROOT, music, sfx)
