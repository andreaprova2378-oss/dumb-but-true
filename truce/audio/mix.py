"""Christmas truce: cold drones, then Silent Night (1818, public domain) hummed by one side, then both; accordion party; stiff snare for the generals; music box at the end."""
import os, sys, json; HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, os.path.join(ROOT, "..", "paper"))
from sound import *
S, c = [], []
for w in json.load(open(ROOT + "/voice/words.json")):
    c.append(w)
    if w["word"][-1] in ".!?": S.append(c); c = []
at = lambda i, j=0: S[i][min(j, len(S[i]) - 1)]["start"]; end = lambda i: S[i][-1]["end"]; cut = lambda i: (end(i - 1) + at(i)) / 2 if i else 0
DUR = round((end(len(S) - 1) + 1.3) * 30) / 30; N = int(DUR * SR); music, sfx = np.zeros(N), np.zeros(N)
def cel(m, d=0.9): n = int(d * SR); t = tt(n); f = m2f(m); return (np.sin(2 * np.pi * f * t) * np.exp(-t * 4) + 0.3 * np.sin(2 * np.pi * f * 3 * t) * np.exp(-t * 11)) * env(n, 0.002, 0.05) * 0.5
def acc(ms, d, g=1.0): n = int(d * SR); t = tt(n); return lp(sum(np.sin(2 * np.pi * m2f(m) * k * (1 + dt) * t) / k for m in ms for k in (1, 2, 3, 4, 5) for dt in (0, 0.004)) / len(ms), 2600) * env(n, 0.03, 0.06) * 0.24 * g
def hum(m, d, g=1.0):  # a row of men humming "oo"
    n = int(d * SR); t = tt(n); return sum(bp(sum(np.sin(2 * np.pi * m2f(m + o) * k * (1 + dt) * t + 0.25 * np.sin(2 * np.pi * (4.6 + i * 0.3) * t)) / k for k in range(1, 7)), 180, 1100) for i, (o, dt) in enumerate(((0, 0.002), (0, -0.003), (-12, 0.0)))) * env(n, 0.09, 0.14) * 0.2 * g
SN = [(67, 1.5), (69, 0.5), (67, 1), (64, 3), (67, 1.5), (69, 0.5), (67, 1), (64, 3), (74, 2), (74, 1), (71, 3), (72, 2), (72, 1), (67, 3), (69, 2), (69, 1), (72, 1.5), (71, 0.5), (69, 1), (67, 1.5), (69, 0.5), (67, 1), (64, 3)]
SC = [(48, 60, 64)] * 4 + [(43, 59, 62)] * 1 + [(43, 59, 62)] + [(48, 60, 64)] * 2 + [(41, 60, 65)] * 2 + [(48, 60, 64)] * 2
def silent(a, b, q, voice, g=1.0, start=0, chords=True, up=0):
    t = a; bar = 0.0
    for m, d in SN[start:]:
        if t >= b - 0.05: break
        place(music, voice(m + up, min(d * q * 1.05, b - t + 0.1)), t, g); t += d * q
    if chords:
        for k in range(int((b - a) / (3 * q)) + 1):
            ch = SC[(k + round(sum(x[1] for x in SN[:start]) / 3)) % 12]; tk = a + 3 * q * k
            if tk < b - 0.1: place(music, pad([m + up for m in ch], min(3 * q, b - tk + 0.1)), tk, 0.55)
def polka(a, b, q=0.13, up=0, g=1.0):
    t, k = a, 0; T = [79, 76, 79, 84, 83, 81, 79, None, 77, 74, 77, 81, 79, 77, 76, None, 79, 76, 79, 84, 88, 86, 84, None, 83, 79, 81, 83, 84, None, 84, None]
    while t < b - 0.04:
        ch = [(48, 60, 64), (43, 59, 65), (48, 60, 64), (43, 59, 62)][(k // 8) % 4]
        if k % 4 == 0: place(music, pizz(ch[0] + up), t, 1.0); place(music, taiko(0.5, 80), t, 0.6)
        if k % 4 == 2: place(music, acc([m + up for m in ch[1:]], q * 1.1), t, 0.7); place(music, hat(), t, 0.25)
        m = T[k % 32]
        if m: place(music, acc([m + up], q * 1.25), t, g)
        t += q; k += 1
def drone(ms, a, b, g=0.8): place(music, pad(list(ms), max(0.4, b - a)), a, g)
def stab(t, ms, g=1.0): [place(music, acc([m], 0.6), t, 1.1 * g) for m in ms]; place(music, taiko(1.0), t, g)
[place(music, snare(), 0.02 + 0.14 * k, 0.35 if k % 4 else 0.6) for k in range(int((at(0, 4) - 0.02) / 0.14))]; drone((38, 50, 53), 0, at(0, 4), 0.9); stab(at(0, 4), (43, 50, 55, 59), 0.9); [place(music, cel(m), at(1) + 0.09 * k, 0.8) for k, m in enumerate((67, 72, 76, 79, 84, 88))]
drone((45, 52, 57), cut(2), cut(4), 0.9); [place(music, cel(m, 1.4), cut(2) + 0.55 * k, 0.4) for k, m in enumerate((81, 76, 80, 76, 79, 74, 77, 72)) if cut(2) + 0.55 * k < cut(4) - 0.3]; drone((44, 50, 56, 59), cut(4), cut(6), 0.9); [place(music, taiko(0.5), at(5) + 0.21 * k, 0.5) for k in range(4)]; [place(music, cel(m, 1.2), at(8) - 0.1 + 0.1 * k, 0.7) for k, m in enumerate((72, 76, 79, 84, 88, 91))]; silent(cut(9), at(10, 5) - 0.05, 0.42, cel, 0.7)
silent(at(10, 5), at(13), 0.44, hum, 1.5); silent(at(13), at(14) - 0.05, 0.42, lambda m, d: hum(m, d, 1.2) + hum(m - 3, d, 0.7), 1.5, 8); [place(music, cel(m), at(14) + 0.08 * k, 0.8) for k, m in enumerate((76, 79, 84, 88))]; [place(music, pizz(m), t, 0.9) for m, t in ((67, at(15)), (66, at(15) + 0.25), (65, at(16)), (64, at(16) + 0.25))]
drone((45, 52, 57, 60), cut(17), at(18), 0.8); [place(music, taiko(0.6), cut(17) + 0.48 * k + 0.16 * j, 0.5 - 0.2 * j) for k in range(5) for j in (0, 1)]; stab(at(18), (44, 50, 56, 59), 0.6); drone((48, 55, 60, 64), at(19), cut(20), 1.1); polka(cut(20), at(24, 3), 0.125); place(music, snare_roll(0.5), at(24, 3) - 0.1, 0.4); polka(at(24, 4) + 0.1, cut(25), 0.115, 5, 1.1)
[(place(music, snare(), cut(25) + 0.22 * k, 0.55), place(music, bass(33 if k % 4 < 2 else 32, 0.2), cut(25) + 0.22 * k, 0.7 if k % 2 == 0 else 0)) for k in range(int((cut(29) - cut(25)) / 0.22))]; stab(at(26, 2), (39, 45, 51, 57), 1.0); stab(at(27, 2), (38, 44, 50, 56), 0.8); drone((45, 48, 52), cut(29), cut(30), 1.0); [place(music, cel(m, 1.4), cut(29) + 0.3 * k, 0.6) for k, m in enumerate((67, 69, 67, 63)) if cut(29) + 0.3 * k < cut(30)]
silent(cut(30), cut(31), 0.38, lambda m, d: hum(m, d, 1.0) + hum(m - 3, d, 0.6), 1.5, 0); silent(cut(30), cut(31), 0.38, cel, 0.6, 0, False); polka(cut(31), DUR - 0.5, 0.12, 5, 1.1); stab(DUR - 0.5, (48, 60, 64, 67, 72), 0.8)
P = lambda x, t, g=1.0: place(sfx, x, t, g)
P(wind(at(0, 4)), 0, 0.3); P(stamp(), at(0, 4), 1.2); P(whoosh(0.4), at(0, 4), 0.5); P(pop(), at(1), 0.7); P(crowd(0.8), at(1), 0.4); P(wind(cut(4) - cut(2)), cut(2), 0.6); P(whoosh(0.7, 300, 900), cut(3) + 0.1, 0.35); P(sparkle(), at(4, 4), 0.7); P(whoosh(0.4), at(4, 4), 0.4); P(squeak(), at(5, 3), 0.25); P(whoosh(0.4), at(7) + 0.2, 0.35); P(sparkle(), at(8), 0.5); P(hiss(0.3), at(9, 2), 0.4); P(whoosh(0.6, 300, 800), at(11, 1), 0.3); P(wind(cut(13) - cut(11)), cut(11), 0.3); P(crowd(0.8), at(14), 0.4); P(wind(cut(20) - cut(17)), cut(17), 0.35); [P(thump(), at(17, 4) + 0.36 * k, 0.45) for k in range(5)]; [P(squeak(), at(19, 1) + 0.12 * k, 0.15) for k in range(3)]
P(crowd(cut(25) - cut(20)), cut(20), 0.55); P(paper_rip(0.15), at(21, 2), 0.4); P(coins(), at(22, 2), 0.35); [P(snip(), at(23, 2) + 0.24 * k, 0.8) for k in range(6)]; P(whoosh(0.5, 1800, 400), at(24, 2), 0.6); [P(thump(), at(24, 2) + 0.55 + d, g) for d, g in ((0, 1.3), (0.52, 0.8), (1.0, 0.5))]; P(crowd(0.9), at(24, 5), 0.9); P(growl(0.7), cut(25) + 0.1, 0.4); [P(bang(), at(26, 0) + 0.35 * k, 0.5) for k in range(4)]; P(stamp(), at(27, 2) - 0.1, 0.9); P(paper_rip(0.2), at(27, 2) - 0.2, 0.5); [P(stamp(), at(28, 2) + 0.2 * k, 0.6) for k in range(3)]; P(wind(cut(30) - cut(29)), cut(29), 0.8); P(rumble(0.9), at(29, 3), 0.5); P(thump(), at(31, 3) + 0.05, 1.6); P(whoosh(0.7, 300, 1600), at(31, 3) + 0.1, 0.8); P(crowd(1.6), at(31, 3), 0.9)
master(ROOT, music, sfx)
