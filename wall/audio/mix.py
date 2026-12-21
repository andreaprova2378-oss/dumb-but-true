"""The Giant Wall: koto + taiko score that follows the story, effects on the picture's cues."""
import os, sys, json; HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, os.path.join(ROOT, "..", "paper"))
from sound import *
S, c = [], []
for w in json.load(open(ROOT + "/voice/words.json")):
    c.append(w)
    if w["word"][-1] in ".!?": S.append(c); c = []
at = lambda i, j=0: S[i][j]["start"]; end = lambda i: S[i][-1]["end"]; cut = lambda i: (end(i - 1) + at(i)) / 2
DUR = round((end(25) + 0.5) * 30) / 30; N = int(DUR * SR); music, sfx = np.zeros(N), np.zeros(N); beat = 60 / 126
PENT = [62, 64, 67, 69, 71, 74, 76, 79, 81]  # D E G A B: bright; the sad parts use D Eb G A Bb
SAD = [62, 63, 67, 69, 70, 74, 75, 79, 81]
def groove(a, b, scale, pat, drum=0.6, g=0.5, bassn=(38, 43, 45, 43)):
    k, t = 0, a
    while t < b - 0.05:
        n = pat[k % len(pat)]
        if n is not None: place(music, koto(scale[n], 0.9), t, g); place(music, koto(scale[n] - 12, 0.9), t, g * 0.35)
        if k % 4 == 0: place(music, bass(bassn[(k // 8) % 4], beat * 1.7), t, 0.6)
        if drum and k % 8 in (0, 3, 6): place(music, taiko(drum if k % 8 == 0 else drum * 0.5), t, 1)
        if drum and k % 2: place(music, hat(), t, 0.1)
        t += beat / 2; k += 1
groove(0, cut(3), PENT, [0, 2, 4, 5, 4, 2, 3, None, 1, 3, 4, 6, 5, 4, 2, None])
place(music, taiko(1.2), at(3, 2) - 0.05); groove(at(4), cut(5), PENT, [0, 0, 3, 0, 4, 3], 0.9)
groove(cut(5), cut(8), SAD, [7, None, 5, None, 4, None, 1, None, 0, None, 3, None], 0.35, 0.4, (38, 39, 38, 43)); place(music, pad([50, 57, 62], cut(8) - cut(5)), cut(5), 0.7); place(music, pad([51, 58, 63], 2.2), at(5, 6), 0.6)
groove(cut(8), at(11), PENT, [0, 2, 4, 5, 7, 5, 4, 2, 1, 3, 5, 6, 8, 6, 5, 3], 0.7)
# "nothing happened": the music stops dead, single lonely notes
for t0, m in [(at(12) + 0.3, 74), (at(14) + 0.1, 69), (at(16) + 0.35, 62)]: place(music, koto(m, 1.6), t0, 0.7)
place(music, flute(74, 1.4), at(13), 0.22); place(music, flute(70, 1.6), at(15), 0.22); place(music, pad([50, 57], 3.6), cut(15), 0.35)
a, b = at(17, 6), at(21, 4); place(music, pad([38, 45, 50, 51], b - a), a, 1.0); t = a; k = 0
while t < b: place(music, taiko(0.6 + 0.6 * (t - a) / (b - a), 55), t, 1); t += beat * (1 if t < at(19) else 0.5); k += 1
place(music, taiko(1.6, 45), b, 1.2)
place(music, pad([50, 57, 62, 66], 2.4), at(23), 0.8); groove(at(23, 2), cut(25), PENT, [0, 2, 4, 7, 5, 4, 5, 8], 0.7)
place(music, pad([50, 57, 62, 66], DUR - cut(25)), cut(25), 0.9); L = [(0, 69), (0.55, 71), (1.1, 74), (1.9, 76), (2.5, 74), (3.0, 78)]
for d, m in L: place(music, flute(m, 0.8 if d < 2.9 else 1.0), cut(25) + d, 0.3); place(music, koto(m - 12, 1.4), cut(25) + d, 0.5)
# effects
for i in [1, 3, 5, 6, 8, 9, 10, 13, 15, 17, 19, 20, 21, 24, 25]: place(sfx, paper_rip(), cut(i) - 0.12, 0.6)
H = at(0, 12) - 0.06; place(sfx, paper_rip(), H - 0.1, 0.6); place(sfx, crash(cut(1) - H + 0.3), H, 1.1); place(sfx, rumble(cut(1) - H + 0.2), H, 1.0); place(music, taiko(1.5, 48), H, 1.2)
place(sfx, thump(), 0.0, 0.5); place(sfx, whoosh(0.5, 300, 2500), 0.05, 0.35); place(sfx, crowd(1.4), at(0, 8), 0.6)
for k in range(7): place(sfx, ding() * 0.4, at(2) + 0.1 + k * 0.1, 0.35)
place(sfx, pop(), at(1, 4), 0.5); place(sfx, bang(), at(4), 0.35); place(sfx, sea(cut(6) - cut(5), 1), cut(5), 0.7); place(sfx, crash(1.6), at(5, 9), 0.7)
for k in range(30): place(sfx, snip(), cut(6) + k * 0.13 + rng.uniform(0, 0.06), 0.16)
place(sfx, whoosh(0.6, 200, 1500), at(7) - 0.2, 0.5); place(sfx, pop(), at(7), 0.6)
for k in range(10): place(sfx, stamp(), cut(8) + k * 0.115, 0.55)
place(sfx, bang(), at(8, 5) + 0.15, 0.6); place(sfx, whoosh(0.5, 400, 1800), at(9, 4), 0.4)
for k in range(12): place(sfx, tick(), cut(10) + k * 0.115, 0.3)
place(sfx, gull(), at(12) + 0.75, 0.3); place(sfx, gull(), at(14) + 0.35, 0.3); place(sfx, sea(cut(17) - at(11)), at(11), 0.25); place(sfx, hiss(1.9), cut(15), 0.1)
place(sfx, rumble(1.7), at(17, 6), 1.0); [place(sfx, stamp(), at(17, 6) + k * 0.09, 0.3) for k in range(12)]
place(sfx, whoosh(1.4, 2500, 300), at(18), 0.6); place(sfx, rumble(b - at(19)), at(19), 1.2); place(sfx, sea(b - at(19), 1), at(19), 1.0)
for k in range(9): place(sfx, stamp(), cut(20) + 0.5 + k * 0.17, 0.4)
place(sfx, crash(3.2), b, 1.6); place(sfx, bang(), b, 1.0); place(sfx, flush(1.8), at(22), 0.7); place(sfx, crowd(1.6), at(23, 2), 0.7); place(sfx, ding(), at(23, 2), 0.4)
place(sfx, gull(), at(24) + 0.6, 0.2); place(sfx, gull(), DUR - 0.75, 0.16)
master(ROOT, music, sfx)
