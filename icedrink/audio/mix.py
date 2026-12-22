"""Ice drink: sleigh bells and glassy celesta for the cold, steel pan and shaker for the tropics, ragtime piano for the bar, koto strings for India."""
import os, sys, json; HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, os.path.join(ROOT, "..", "paper"))
from sound import *
S, c = [], []
for w in json.load(open(ROOT + "/voice/words.json")):
    c.append(w)
    if w["word"][-1] in ".!?": S.append(c); c = []
at = lambda i, j=0: S[i][min(j, len(S[i]) - 1)]["start"]; end = lambda i: S[i][-1]["end"]; cut = lambda i: (end(i - 1) + at(i)) / 2 if i else 0
DUR = round((end(len(S) - 1) + 1.2) * 30) / 30; N = int(DUR * SR); music, sfx = np.zeros(N), np.zeros(N)
def cel(m, d=0.8): n = int(d * SR); t = tt(n); f = m2f(m); return (np.sin(2 * np.pi * f * t) * np.exp(-t * 5) + 0.3 * np.sin(2 * np.pi * f * 3 * t) * np.exp(-t * 12)) * env(n, 0.002, 0.05) * 0.5
def pan(m, d=0.55): n = int(d * SR); t = tt(n); f = m2f(m); return sum(a * np.sin(2 * np.pi * f * r * t + 0.15 * np.sin(2 * np.pi * 6 * t)) * np.exp(-t * k) for r, a, k in ((1, 1, 5), (2, 0.7, 8), (3.01, 0.3, 14), (4.1, 0.15, 20))) * env(n, 0.004, 0.05) * 0.42
def pno(m, d=0.4): n = int(d * SR); t = tt(n); f = m2f(m); return sum(np.sin(2 * np.pi * f * k * (1 + 0.0004 * k * k) * t) / k ** 1.3 * np.exp(-t * (3 + 1.5 * k)) for k in range(1, 7)) * env(n, 0.002, 0.05) * 0.5
def sleigh(): n = int(0.09 * SR); t = tt(n); return sum(np.sin(2 * np.pi * f * t) for f in (5200, 6900, 8300)) * np.exp(-t * 45) * 0.12
CH = [(48, 60, 64, 67), (45, 60, 64, 69), (41, 60, 65, 69), (43, 59, 62, 67)]
T = [72, None, 76, 79, None, 76, 81, 79, 77, None, 81, 84, None, 83, 81, 79, 76, None, 79, 84, None, 88, 86, 84, 83, 81, 79, None, 74, 77, 76, None]
def groove(a, b, q=0.16, lead=pan, comp=pan, up=0, g=0.75, bell=0, shk=1.0, off=True):
    t, k = a, 0
    while t < b - 0.04:
        ch = CH[(k // 8) % 4]
        if k % 4 == 0 or (off and k % 8 == 3): place(music, pizz(ch[0] + up), t, 0.95)
        if k % 4 == 2: [place(music, comp(m + up, 0.28), t, 0.3) for m in ch[1:]]
        m = T[k % 32]
        if m and g: place(music, lead(m + up), t, g)
        if shk: place(music, hat(), t, 0.16 * shk if k % 2 else 0.07 * shk)
        if bell: place(music, sleigh(), t, bell * (1.0 if k % 2 == 0 else 0.5))
        t += q; k += 1
def tip(a, b, i=pizz, up=0, q=0.2): [place(music, i(m + up), a + q * k, 0.8) for k, m in enumerate([48, 52, 55, 54, 47, 51, 54, 53] * 9) if a + q * k < b - 0.05]
def stab(t, ms=(48, 60, 64, 67, 72), i=pno, g=1.0): [place(music, i(m, 0.9), t, 0.65 * g) for m in ms]; place(music, taiko(0.9), t, 0.8 * g)
def run(t, ns, i=cel, q=0.07): [place(music, i(m), t + q * k, 0.6) for k, m in enumerate(ns)]
def wah(t): [place(music, pno(m, 0.35 if k < 3 else 1.0), t + 0.25 * k, 1.1) for k, m in enumerate((58, 57, 56, 55))]
stab(0.0, (48, 60, 64, 67, 79), cel); groove(0.2, at(0, 6) - 0.05, 0.17, cel, cel, 0, 0.9, 1.0, 0); stab(at(0, 6), (45, 57, 60, 63, 66), pno, 1.1); tip(at(0, 7) + 0.2, cut(1)); tip(cut(1), cut(2), cel, 12); stab(cut(2) + 0.02, (48, 60, 64, 67, 72), pan, 1.2); groove(cut(2) + 0.2, cut(3), 0.14, pan, pan, 0, 0.9, 0, 1.6)
groove(cut(3), cut(4), 0.13, pno, pno, -2, 0.8, 0, 0.8); groove(cut(4), cut(5), 0.12, pno, pno, 3, 0.8, 0, 1.0); stab(at(5), (43, 55, 58, 61)); stab(at(5, 3), (42, 54, 57, 60)); groove(cut(6), cut(7), 0.14, pan, pno, 5, 0.9, 0, 1.2); groove(cut(7), at(7, 9), 0.15, cel, cel, 0, 0.9, 1.0, 0); groove(at(7, 9), cut(9), 0.15, pan, pan, 0, 0.9, 0, 1.6); stab(at(8, 2), (48, 60, 64, 67, 72), pan, 0.7)
[place(music, pan(m, 0.9), t, 0.9) for m, t in ((67, at(9)), (66, at(10)), (65, at(10) + 0.35))]; groove(cut(11), cut(12), 0.17, pan, pizz, -3, 0.8, 0, 1.0); tip(cut(12), cut(14), pan, 12, 0.22); [place(music, pan(m, 0.7), cut(14) + 0.13 * k, 0.8) for k, m in enumerate((84, 82, 79, 77, 74, 72, 70, 67, 65))]; stab(at(14, 3), (41, 53, 56, 59)); wah(at(15) + 0.05); stab(at(16, 4), (38, 50, 53, 56), pno, 1.2); tip(cut(17), at(17, 3)); run(at(17, 3), (72, 76, 79, 84, 88, 91))
stab(at(18), (48, 55, 60, 64, 67)); run(at(19), (91, 88, 84, 79, 76, 72, 67, 64), pno, 0.06); groove(cut(20), cut(21), 0.13, cel, pno, 0, 0.9, 0.8, 0.6); stab(at(21), (50, 57, 62, 66, 69)); groove(cut(22), cut(23), 0.15, pno, pno, 2, 0.8, 0, 0.8); stab(at(22, 5), (50, 62, 66, 69, 74), pno, 0.7); tip(cut(23), at(23, 5) - 0.1, pno, 0); run(at(23, 5), (79, 84, 88, 91, 96, 100), cel, 0.06); place(music, pad([72, 76, 79, 84], max(0.5, cut(24) - at(23, 5))), at(23, 5), 1.2); groove(cut(24), cut(25), 0.14, pno, pno, 2, 0.8, 0, 0.8)
groove(cut(25), cut(26), 0.12, pan, pno, 5, 1.0, 0, 1.4); groove(cut(26), cut(27), 0.13, pan, pan, 5, 1.0, 0, 1.8); groove(cut(27), cut(28), 0.13, pno, pno, 7, 1.0, 0, 1.2); groove(cut(28), cut(29), 0.15, koto, koto, 0, 0.9, 0, 0.6); run(at(28, 6), (62, 63, 66, 67, 69, 70, 74), koto, 0.07); [(place(music, taiko(0.8 if k % 4 == 0 else 0.4), cut(29) + 0.19 * k, 0.8), place(music, koto([50, 57, 56, 53][k % 4], 0.4), cut(29) + 0.19 * k, 0.7)) for k in range(int((cut(30) - cut(29)) / 0.19))]; place(music, snare_roll(max(0.4, cut(31) - cut(30) - 0.1)), cut(30), 0.35); place(music, pad([48, 55, 58], cut(31) - cut(30)), cut(30), 0.9)
stab(cut(31), (48, 60, 64, 67, 72, 84), pno, 1.1); run(cut(31) + 0.05, (84, 88, 91, 96, 100), cel); groove(cut(31) + 0.2, cut(32), 0.13, cel, pno, 0, 0.9, 1.0, 1.0); groove(cut(32), cut(33), 0.13, pno, pno, 5, 0.9, 0, 1.0); tip(cut(33), at(33, 6), cel, 12); run(at(33, 6) + 0.33, (84, 91, 96)); [place(music, cel(m, 1.4), at(34) + 0.16 * k, 0.8) for k, m in enumerate((72, 76, 79, 84, 88, 84, 91))]
P = lambda x, t, g=1.0: place(sfx, x, t, g)
def clink(): return chimes([3300, 4700], 0.02, 30, 0.4)
P(stamp(), at(0, 6), 1.3); P(sparkle(), 0.05, 0.4); P(wind(1.6), 0.0, 0.25); P(clink(), at(1, 4), 0.8); P(sea(cut(3) - cut(2)), cut(2), 0.4); P(whoosh(0.3), cut(2) - 0.1, 0.7); P(hiss(0.7), at(2, 2), 0.35); P(crowd(cut(5) - cut(3)), cut(3), 0.9); [P(gag_snd(0.15), cut(3) + 0.18 * k, 0.2) for k in range(4)]; P(paper_rip(0.2), cut(4), 0.6); P(stamp(), at(5), 1.0); P(stamp(), at(5, 3), 1.0); P(gull(), at(5, 1), 0.25); P(horn(1.0), at(6, 4), 0.4); P(pop(), at(6, 3), 0.7); P(sea(cut(7) - cut(6)), cut(6), 0.4)
[P(scrape(0.22), cut(7) + 0.29 * k, 0.6) for k in range(int((at(7, 9) - cut(7)) / 0.29))]; P(sea(cut(8) - at(7, 9)), at(7, 9), 0.55); P(gull(), at(7, 13), 0.3); P(ding(), at(8, 2), 0.6); [P(pop(), at(10) + 0.07 * k, 0.4) for k in range(3)]; P(squeak(), at(11, 2), 0.4); P(squeak(), at(11, 5), 0.4); P(splash(), at(12, 5), 1.0); P(bubbles(cut(14) - at(12, 5) - 0.1), at(12, 5) + 0.1, 0.6); P(bubbles(0.9), cut(14), 0.7); P(splash(), at(14, 3), 0.7); P(flies(cut(16) - cut(15)), cut(15), 0.45); P(crash(0.9), at(16, 4) + 0.1, 0.7); P(bang(), at(16, 4) + 0.1, 0.6); P(ding(), at(17, 3), 0.8)
P(stamp(), at(18), 1.2); P(whoosh(0.7, 1500, 300), at(19) - 0.05, 0.6); P(sea(0.7), at(19), 0.5); P(scrape(0.4), cut(20), 0.4); [P(paper_rip(0.12), at(20, 4) + 0.3 * k, 0.5) for k in range(5)]; P(stamp(), at(21), 1.2); P(scrape(0.5), at(22, 1), 0.6); P(clink(), at(22, 4), 0.8); P(stamp(), at(22, 5), 0.8); P(clink(), at(23, 3), 0.7); P(sparkle(), at(23, 5), 0.8); P(wind(0.9), at(23, 5), 0.4); P(whoosh(0.3), at(24, 2), 0.7); P(crash(0.8), at(24, 2) + 0.6, 0.5); P(coins(), at(25, 1), 0.7); P(crowd(cut(28) - cut(25)), cut(25), 0.55); P(clink(), at(26, 2), 0.7); P(clink(), at(27, 3), 0.7); P(pop(), at(26), 0.6); P(pop(), at(27), 0.6)
P(whoosh(1.2, 300, 900), cut(28), 0.35); P(stamp(), at(28, 6), 0.6); P(sea(cut(30) - cut(29), 0.5), cut(29), 0.6); P(growl(0.8), at(30, 1), 0.35); P(squeak(), at(30, 2), 0.4); P(scrape(0.6), at(30, 1), 0.6); P(crowd(1.6), cut(31), 0.8); P(sparkle(), cut(31), 0.7); P(coins(), at(32, 1), 0.7); P(coins(), at(32, 5), 0.8); P(splash(), at(33, 6) + 0.35, 0.35); P(clink(), at(33, 6) + 0.35, 0.9); P(clink(), end(34) + 0.35, 0.6)
master(ROOT, music, sfx)
