"""Carrots: 1940s swing (walking bass, brushes, clarinet, brass stabs), sonar pings for the radar, a lazy music box for mom."""
import os, sys, json; HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, os.path.join(ROOT, "..", "paper"))
from sound import *
S, c = [], []
for w in json.load(open(ROOT + "/voice/words.json")):
    c.append(w)
    if w["word"][-1] in ".!?": S.append(c); c = []
at = lambda i, j=0: S[i][min(j, len(S[i]) - 1)]["start"]; end = lambda i: S[i][-1]["end"]; cut = lambda i: (end(i - 1) + at(i)) / 2 if i else 0
DUR = round((end(len(S) - 1) + 1.3) * 30) / 30; N = int(DUR * SR); music, sfx = np.zeros(N), np.zeros(N)
def cla(m, d=0.25): n = int(d * SR); t = tt(n); f = m2f(m); ph = 2 * np.pi * f * t + 0.15 * np.sin(2 * np.pi * 5.5 * t); return lp(sum(np.sin(ph * k) / k for k in (1, 3, 5, 7)), 3200) * env(n, 0.02, 0.05) * 0.36
def brs(ms, d=0.3, g=1.0): n = int(d * SR); t = tt(n); return lp(sum(np.sin(2 * np.pi * m2f(m) * k * t + 0.1 * np.sin(2 * np.pi * 6 * t)) / k ** 0.8 for m in ms for k in range(1, 9)), 2800) / len(ms) * env(n, 0.012, 0.07) * 0.42 * g
def wb(m, d=0.26): n = int(d * SR); t = tt(n); f = m2f(m); return (np.sin(2 * np.pi * f * t) + 0.5 * np.sin(4 * np.pi * f * t)) * np.exp(-t * 7) * env(n, 0.004, 0.04) * 0.9
def ping(m=88): n = int(1.0 * SR); t = tt(n); return np.sin(2 * np.pi * m2f(m) * t) * np.exp(-t * 6) * env(n, 0.003, 0.1) * 0.4
WALK = [43, 47, 50, 52, 53, 52, 50, 47, 48, 52, 55, 57, 50, 54, 57, 54]
T = [79, None, 82, 83, None, 86, None, 83, 79, None, 76, None, 74, None, None, None, 76, None, 79, 81, None, 84, None, 81, 78, None, 81, None, 74, 76, 78, None]
def swing(a, b, q=0.29, up=0, g=0.8, lead=cla, brass=0.6, dr=1.0):  # q = one beat; swung eighths
    t, k = a, 0
    while t < b - 0.03:
        place(music, wb(WALK[k % 16] + up), t, 0.95); (place(music, hat(), t, 0.3 * dr), place(music, hat(), t + q * 0.67, 0.18 * dr)) if dr else None
        if dr and k % 2: place(music, snare(), t, 0.16 * dr)
        for j, off in ((0, 0), (1, q * 0.67)):
            m = T[(2 * k + j) % 32]
            if m and g and t + off < b - 0.05: place(music, lead(m + up), t + off, g)
        if brass and k % 4 == 3: ch = [(59, 62, 65), (59, 62, 65), (60, 64, 67), (60, 62, 66)][(k // 4) % 4]; place(music, brs([m + up for m in ch], 0.16), t + q * 0.67, brass)
        t += q; k += 1
def stab(t, ms=(55, 59, 62, 65, 69), g=1.0, d=0.4): place(music, brs(ms, d, 1.5), t, g); place(music, taiko(0.9), t, 0.8 * g)
def tip(a, b, up=0, q=0.21): [place(music, pizz(m + up), a + q * k, 0.85) for k, m in enumerate([43, 46, 50, 49, 42, 45, 49, 48] * 9) if a + q * k < b - 0.05]
def glk(ms, t, q=0.1, g=0.4): [place(music, glock(m, 1.0), t + q * k, g) for k, m in enumerate(ms)]
def wah(t): [place(music, brs([m, m - 4], 0.26 if k < 3 else 0.8, 1.4), t + 0.27 * k, 0.9) for k, m in enumerate((65, 64, 63, 62))]
glk((79, 83, 86, 83), 0.0, 0.14, 0.35); swing(0.45, cut(1), 0.27, 0, 0.7, cla, 0, 0.6); tip(cut(1), at(1, 5), 5); stab(at(1, 6), (50, 57, 62, 66), 0.7)
n = int((cut(4) - cut(2)) * SR); t = tt(n); siren = lp(np.sin(2 * np.pi * np.cumsum(330 + 130 * np.sin(2 * np.pi * 0.33 * t - 1.5)) / SR) * 1.0, 1600) * env(n, 0.4, 0.4) * 0.14; place(music, siren, cut(2), 1.0); place(music, pad([43, 50, 55, 58], cut(4) - cut(2)), cut(2), 1.0); [place(music, taiko(0.6), cut(2) + 0.55 * k, 0.45) for k in range(int((cut(4) - cut(2)) / 0.55))]
stab(at(4, 1), g=0.9); swing(at(4, 1) + 0.2, cut(7), 0.22, 5, 1.0, cla, 0.9, 1.3); tip(cut(7), cut(8), -2); place(music, pad([50, 57, 62, 64], cut(10) - cut(8)), cut(8), 0.9); [place(music, ping(), cut(8) + 0.62 * k, 0.9) for k in range(int((cut(10) - cut(8)) / 0.62))]; tip(cut(8), at(9), 7, 0.31); stab(at(9), (50, 57, 62, 66, 69), 0.6)
swing(cut(10), cut(12), 0.19, 2, 0.7, cla, 0.6, 1.2); [place(music, pizz(m), t, 1.0) for m, t in ((62, at(12)), (61, at(12) + 0.28), (60, at(12) + 0.56))]; stab(at(13), (48, 55, 60, 64), 0.6); stab(at(14), (50, 56, 62, 65, 68), 1.0); swing(cut(15), at(16, 2), 0.24, 0, 0.8, cla, 0.5, 1.0); place(music, snare_roll(0.45), at(16, 2) - 0.1, 0.35); stab(at(16, 3), (55, 59, 62, 67, 71), 1.0); swing(cut(17), at(20, 3), 0.235, 5, 1.0, cla, 1.0, 1.2); wah(at(20, 3))
[place(music, brs([m], 0.3, 1.1), cut(21) + 0.27 * k, 0.6) for k, m in enumerate((43, 46, 45, 42)) if cut(21) + 0.27 * k < cut(22)]; swing(cut(22), cut(23), 0.27, -5, 0.8, lambda m: brs([m - 12], 0.22), 0.4, 0.9); stab(at(23, 3), (42, 48, 54, 57), 1.0); glk((86, 83, 79, 76), at(23, 3) + 0.1, 0.09)
swing(cut(24), cut(27), 0.27, 0, 0.8, cla, 0.5, 0.8); swing(cut(27), at(28, 4), 0.25, 5, 0.9, cla, 0.7, 1.0); [place(music, pizz(m), t, 1.0) for m, t in ((55, at(29)), (54, at(30)), (53, at(30, 1)))]; place(music, pad([43, 49, 55], cut(31) - at(28, 4)), at(28, 4), 0.7); glk((79, 83, 86, 91, 86, 83), at(31), 0.16, 0.4); swing(at(32) - 0.05, DUR - 0.35, 0.25, 0, 0.8, cla, 0.6, 0.8); stab(DUR - 0.32, (55, 59, 62, 65, 69), 0.8, 0.3)
P = lambda x, t, g=1.0: place(sfx, x, t, g)
P(ding(), at(0, 2), 0.4); P(whoosh(0.3), at(1, 5), 0.4); P(stamp(), at(1, 6), 0.6); P(rumble(cut(4) - cut(2)), cut(2), 0.45); P(wind(cut(4) - cut(3)), cut(3), 0.3); P(squeak(), at(3, 14), 0.3); [(P(bang(), t0, 0.9), P(boom(1.2), t0, 0.7)) for t0 in (at(4, 4), at(4, 5) + 0.1, at(5, 2))]; P(whoosh(0.9, 1500, 200), at(5, 2) + 0.1, 0.5); [P(pop(), at(6, 1) + 0.085 * k, 0.3) for k in range(12)]; P(ding(), at(6, 4), 0.4); P(whoosh(0.4), at(7) - 0.1, 0.4); P(growl(0.5), at(7, 3), 0.2); P(hiss(0.8), cut(8), 0.12); [P(beep(1250, 0.07), cut(8) + 0.4 * k, 0.1) for k in range(7)]
P(crash(0.5), cut(10), 0.3); [P(thump(), cut(10) + 0.16 * k, 0.4) for k in range(5)]; P(whoosh(0.3), at(11, 4), 0.35); P(squeak(), at(12), 0.25); P(chomp(), at(13), 0.8); P(stamp(), at(14), 0.8); P(paper_rip(0.25), at(16, 2) - 0.1, 0.7); P(stamp(), at(16, 3), 1.0); P(crowd(cut(21) - cut(17)), cut(17), 0.5); P(pop(), at(18), 0.6); P(ding(), at(18, 1), 0.3); P(pop(), at(19), 0.6); P(chomp(), at(19, 1), 0.6); P(chomp(), at(20, 3), 0.7); P(gag_snd(0.5), at(20, 5), 0.8); [P(chomp(), at(22, 6) + 0.27 * k, 0.8) for k in range(5)]; P(stamp(), at(23, 3), 1.2); P(crash(0.7), at(23, 3), 0.5); P(whoosh(0.3), at(25) - 0.1, 0.3); P(whoosh(0.3), at(26) - 0.1, 0.3); P(ding(), at(26, 3), 0.4)
P(snip(), at(28, 4) - 0.05, 0.8); P(bang(), at(29), 0.4); P(crash(0.6), at(30), 0.35); P(snip(), cut(31), 0.7); P(sparkle(), at(32), 0.5); P(pop(), at(32) - 0.05, 0.7); P(beep(1250, 0.1), at(32, 3), 0.2); P(beep(1250, 0.1), end(32) + 0.45, 0.2)
master(ROOT, music, sfx)
