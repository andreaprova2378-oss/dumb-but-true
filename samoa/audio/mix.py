"""Samoa: steel pan, plucked ukulele and log drums; church pads, a ticking clock, big bells at midnight."""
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
def uke(m, d=0.35): return pizz(m + 12) * 0.9
def log(f=180): n = int(0.16 * SR); t = tt(n); return np.sin(2 * np.pi * f * t * (1 - 0.6 * t)) * np.exp(-t * 28) * env(n, 0.001, 0.03)
def isl(a, b, q=0.14, lead=pan, comp=uke, up=0, g=0.85, sh=1.4):
    groove(a, b, q, lead, comp, up, g, 0, sh)
    t, k = a, 0
    while t < b - 0.04:
        if k % 8 in (0, 3, 6): place(music, log(150 if k % 8 == 0 else 230), t, 0.8)
        t += q; k += 1
bell = lambda t, g=0.8: place(sfx, chimes([523, 1310, 2090, 2900], 0.0, 4, 1.6), t, g)
# hook, bed, Saturday
stab(0.0, (48, 60, 64, 67, 79), pan); isl(0.2, at(0, 2) - 0.05, 0.14); stab(at(0, 2) + 0.1, (42, 54, 57, 60, 63), pno, 1.1); isl(cut(1), at(1, 3), 0.17, cel, cel, 0, 0.7, 0.3); [place(music, cel(m, 1.0), at(1, 3) + 0.19 * k, 0.7) for k, m in enumerate((76, 72, 67, 64))]; tip(cut(2), at(2, 4) - 0.05, cel, 12, 0.18); stab(at(2, 4), (48, 60, 64, 67, 76, 84), pan, 1.2); isl(at(2, 4) + 0.2, cut(4), 0.14)
# the line, the empty phone, the beach, the church
isl(cut(4), cut(5), 0.15, pan, uke, 0, 0.9, 1.2); stab(at(5, 2), (43, 55, 58, 61), pno, 0.9); isl(cut(6), at(6, 8), 0.15, pan, uke, -3, 0.8, 0.8); isl(at(6, 8), cut(7), 0.13, pan, uke, 5, 1.0, 1.8)
isl(at(9), cut(11), 0.13, pan, uke, 5, 1.0, 1.8); groove(cut(11), cut(12), 0.15, pno, pno, 2, 0.8, 0, 0.8); [place(music, pad(ch, 0.75), cut(12) + 0.6 * k, 1.5) for k, ch in enumerate(([60, 64, 67, 72], [60, 65, 69, 72]))]
# prime minister, pull
tip(cut(13), at(13, 5) - 0.05, pizz, 0, 0.18); isl(at(13, 5), at(13, 10) - 0.05, 0.14, pno, uke, 5, 0.8, 1.0); stab(at(13, 10), (46, 58, 62, 65, 68), pno, 0.8); run(at(14), (60, 62, 64, 65, 67, 69, 71, 72, 74, 76), pan, 0.045)
# midnight
place(music, pad([48, 55, 60, 63], at(15, 8) - cut(15)), cut(15), 1.0); [place(music, cel(84 if k % 2 == 0 else 79, 0.3), cut(15) + 0.25 * k, 0.6) for k in range(int((at(15, 8) - cut(15)) / 0.25))]; isl(at(15, 8), cut(16), 0.12, pan, pan, 5, 1.0, 1.8); stab(cut(16) + 0.02, (53, 65, 69, 72, 77), pan, 1.2); isl(cut(16) + 0.15, cut(17), 0.12, pan, pan, 5, 1.0, 1.8)
# birthday, pay
stab(at(17), (41, 53, 56, 59), pno, 1.0); [place(music, pno(m, 0.5), at(18) + 0.17 * k, 0.8) for k, m in enumerate((67, 67, 69, 67, 72, 71))]; wah(at(19)); tip(cut(20), cut(21), pizz, 5, 0.17); stab(at(21), (48, 60, 64, 67, 72), pan, 1.1); isl(at(21) + 0.2, cut(23), 0.13, pno, uke, 2, 0.9, 1.4)
# last, first
[place(music, pan(m, 0.9), cut(23) + 0.3 * k, 0.8) for k, m in enumerate((67, 66, 65, 63, 62, 60))]; run(at(24), (60, 64, 67, 72, 76, 79, 84), pan, 0.08); stab(at(24, 4), (48, 60, 64, 67, 72, 84), pan, 1.3); isl(at(24, 4) + 0.15, cut(25), 0.12, pan, pan, 0, 1.0, 1.8)
# 1892, twice, even
groove(cut(25), cut(26), 0.17, pno, pno, 0, 0.7, 0, 0.5); isl(cut(26), cut(27), 0.14, pno, uke, -2, 0.8, 0.9); stab(at(27, 2), (50, 62, 66, 69), pan, 0.9); isl(at(27, 2) + 0.15, at(27, 5), 0.13, pan, uke, 2, 0.8, 1.2); stab(at(27, 5), (52, 64, 68, 71), pan, 1.2); isl(at(27, 5) + 0.15, cut(28), 0.12, pan, pan, 4, 1.0, 1.6)
tip(cut(28), at(28, 3), pan, 12, 0.18); [place(music, pan(m, 1.2), at(28, 3) + 0.15 * k, 0.9) for k, m in enumerate((72, 76, 79, 84, 79, 84))]; stab(at(28, 3) + 1.0, (48, 60, 64, 67, 84), pan, 0.9)
P = lambda x, t, g=1.0: place(sfx, x, t, g)
P(sea(cut(3)), 0.0, 0.35); P(paper_rip(0.35), at(0, 2) + 0.08, 1.2); P(whoosh(0.35), at(0, 2) + 0.2, 0.6); P(growl(0.7), at(1, 3), 0.25); P(pop(), at(2, 0), 0.6); P(gull(), at(2, 2), 0.3); P(stamp(), at(2, 4), 0.8); P(stamp(), at(3, 1), 0.9)
P(sea(cut(7) - cut(3)), cut(3), 0.4); P(gull(), at(4, 3), 0.25); P(whoosh(0.7, 300, 900), at(4, 6), 0.4); P(stamp(), at(5, 2), 0.7); P(whoosh(0.5), at(6, 7), 0.6); P(ding(), cut(7), 0.5); P(sea(cut(9) - cut(7)), cut(7), 0.18); P(squeak(), end(7) + 0.05, 0.35); P(whoosh(0.3), cut(9), 0.6); P(sea(cut(11) - cut(9)), cut(9), 0.55); P(gull(), at(10), 0.35); P(ding(), at(11, 3), 0.5); P(stamp(), at(11, 7), 0.6); bell(cut(12), 0.5); bell(cut(12) + 0.55, 0.4)
P(sea(cut(15) - cut(13)), cut(13), 0.3); P(squeak(), at(13, 7), 0.4); P(pop(), at(13, 10), 0.5); P(scrape(0.5), at(14), 0.9); P(splash(), at(14) + 0.3, 0.5)
[P(tick(), cut(15) + 0.5 * k, 0.6) for k in range(int((at(15, 8) - cut(15)) / 0.5))]; [bell(at(15, 8) + 0.33 * k, 0.75) for k in range(5)]; P(crowd(cut(17) - at(15, 10)), at(15, 10), 0.8); P(sparkle(), cut(16), 0.7); [P(bang(), at(15, 8) + 0.55 * k, 0.22) for k in range(7)]
P(stamp(), at(17), 1.0); P(pop(), at(18, 2), 0.5); P(squeak(), end(19), 0.4); P(squeak(), at(20, 2), 0.35); P(coins(), at(21), 0.9); P(coins(), at(22, 3), 0.7); P(paper_rip(0.12), at(22, 1), 0.4); P(whoosh(0.4, 1200, 300), at(22, 7), 0.4)
P(sea(cut(25) - cut(23)), cut(23), 0.35); [P(bang(), cut(23) + 0.6 * k, 0.12) for k in range(4)]; P(whoosh(0.5), at(24), 0.8); P(stamp(), at(24, 4), 1.1); P(crowd(cut(25) - at(24, 4) + 0.2), at(24, 4), 0.8); P(sparkle(), at(24, 4), 0.7)
P(sea(cut(28) - cut(25)), cut(25), 0.3); P(stamp(), at(26, 1), 0.7); P(scrape(0.6), at(26, 3), 0.8); P(splash(), end(26) - 0.2, 0.5); P(stamp(), at(27, 2), 0.9); P(stamp(), at(27, 5), 1.1); P(crowd(0.9), at(27, 5), 0.6); [P(squeak(), cut(28) + 0.28 * k, 0.3) for k in range(3)]; P(ding(), at(28, 3), 0.9); P(sea(DUR - cut(28)), cut(28), 0.3)
master(ROOT, music, sfx)
