"""Eggnog riot: a tavern jig on fiddle and tin whistle with sleigh bells, stern snare for the boss, big drums for the riot."""
import os, sys, json; HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, os.path.join(ROOT, "..", "paper"))
from sound import *
S, c = [], []
for w in json.load(open(ROOT + "/voice/words.json")):
    c.append(w)
    if w["word"][-1] in ".!?": S.append(c); c = []
at = lambda i, j=0: S[i][min(j, len(S[i]) - 1)]["start"]; end = lambda i: S[i][-1]["end"]; cut = lambda i: (end(i - 1) + at(i)) / 2 if i else 0
DUR = round((end(len(S) - 1) + 1.2) * 30) / 30; N = int(DUR * SR); music, sfx = np.zeros(N), np.zeros(N)
def fid(m, d=0.25): n = int(d * SR); t = tt(n); f = m2f(m); ph = 2 * np.pi * f * t + 0.12 * np.sin(2 * np.pi * 5.5 * t); return bp(sum(np.sin(ph * k) / k for k in range(1, 9)), 260, 3600) * env(n, 0.018, 0.05) * 0.38
def sleigh(): n = int(0.09 * SR); t = tt(n); return sum(np.sin(2 * np.pi * f * t) for f in (5200, 6900, 8300)) * np.exp(-t * 45) * 0.12
CH = [(43, 59, 62), (43, 59, 62), (48, 60, 64), (50, 57, 66)]; T = [79, 78, 79, 83, 81, 79, 78, 76, 78, 74, None, None, 76, 78, 79, 84, 83, 81, 78, 81, 78, 79, None, None]
def jig(a, b, q=0.125, up=0, g=0.8, lead=fid, bell=0.8, dr=0.6):  # 6/8
    t, k = a, 0
    while t < b - 0.03:
        ch = CH[(k // 6) % 4]
        if k % 3 == 0: place(music, pizz((ch[0] if k % 6 == 0 else ch[0] + 7) + up), t, 0.95); (place(music, sleigh(), t, bell) if bell else None)
        if k % 3 == 2: [place(music, pluck(m + up, 0.2), t, 0.28) for m in ch[1:]]
        m = T[k % 24]
        if m and g: place(music, flute(m + up, q * 1.3) if lead is flute else lead(m + up, q * 1.35), t, g)
        if dr and k % 3 == 0: place(music, taiko(0.4, 85), t, 0.6 * dr)
        t += q; k += 1
def march(a, b, q=0.24): [(place(music, snare(), a + q * k, 0.5), place(music, taiko(0.5), a + q * k, 0.6 if k % 2 == 0 else 0), place(music, bass(38 if k % 4 < 2 else 33, 0.2), a + q * k, 0.5 if k % 2 == 0 else 0)) for k in range(int((b - a) / q))]
def tip(a, b, up=0, q=0.2): [place(music, pizz(m + up), a + q * k, 0.85) for k, m in enumerate([43, 46, 50, 49, 42, 45, 49, 48] * 9) if a + q * k < b - 0.05]
def stab(t, ms=(43, 55, 58, 62), g=1.0): [place(music, fid(m, 0.7), t, 0.9 * g) for m in ms]; place(music, taiko(1.0), t, g)
def glk(ms, t, q=0.09, g=0.4): [place(music, glock(m, 1.0), t + q * k, g) for k, m in enumerate(ms)]
def wild(a, b): jig(a, b, 0.095, 5, 1.0, fid, 0.5, 1.4); [place(music, taiko(0.7 if k % 2 else 1.1), a + 0.143 * k, 0.6) for k in range(int((b - a) / 0.143))]
wild(0.0, at(0, 4)); stab(at(0, 4), g=1.2); glk((79, 83, 86, 91), cut(1)); jig(cut(1) + 0.3, cut(2), 0.15, 0, 0.6, flute); jig(cut(2), cut(3), 0.15, 0, 0.8, flute, 1.2, 0.3); march(cut(3), cut(4)); stab(at(4, 1), (38, 50, 53, 57)); jig(cut(5), cut(6), 0.14, 0, 0.7, flute, 1.2, 0); stab(at(6), (38, 50, 54, 57), 0.8); stab(at(7), (37, 49, 53, 56), 1.1); tip(cut(8) + 0.2, at(8, 9)); jig(at(8, 9), cut(9), 0.135, 0, 0.9); [place(music, pizz(m), t, 1) for m, t in ((62, at(9)), (61, at(9, 2)), (60, at(10)), (59, at(10, 2)))]
jig(cut(11), cut(12), 0.105, 5, 1.0, fid, 1.2, 1.2); jig(cut(12), cut(13), 0.12, 5, 0.3, fid, 0, 0); tip(cut(12), cut(13), -5); jig(cut(13), at(14, 4) - 0.12, 0.1, 7, 0.9, fid, 0.4, 0.8); stab(at(14, 4) - 0.08, (37, 43, 49, 55), 1.1); tip(at(14, 6), cut(15), -7, 0.24); march(cut(15), cut(16), 0.18); place(music, snare_roll(max(0.4, at(16, 4) - cut(16))), cut(16), 0.5); stab(at(16, 4), (43, 50, 55, 59, 62, 67), 1.4); wild(at(16, 4) + 0.1, at(20, 3)); stab(at(20, 5), (50, 57, 62, 66, 69), 1.1)
[place(music, fid(m, 0.5), cut(21) + 0.42 * k, 0.6) for k, m in enumerate((67, 66, 65, 64, 63)) if cut(21) + 0.42 * k < cut(22) - 0.3]; march(cut(22), cut(23), 0.3); tip(cut(23), cut(24), 5); glk((79, 76, 72, 67), cut(24), 0.18, 0.35); jig(cut(25), cut(26), 0.13, 2, 0.8, flute, 0.8, 0.5); jig(cut(26), cut(27), 0.11, 5, 0.9, fid, 1.2, 1.0); tip(cut(27), at(27, 5), 5); stab(end(27) + 0.3, (43, 55, 59, 62), 0.8)
P = lambda x, t, g=1.0: place(sfx, x, t, g)
clink = lambda: chimes([2900, 4100], 0.02, 28, 0.4)
P(crowd(cut(1)), 0, 1.0); P(crash(0.9), 0.25, 0.7); P(stamp(), at(0, 4), 1.0); P(crash(0.8), at(0, 4) + 0.2, 0.6); P(pop(), cut(1) + 0.02, 0.8); P(sparkle(), cut(1) + 0.1, 0.5); P(wind(1.2), cut(2), 0.25); P(stamp(), at(2, 2), 0.7); [P(thump(), at(3, 3) + 0.35 * k, 0.6) for k in range(4)]; P(stamp(), at(4, 1), 1.2); P(squeak(), at(5, 1), 0.3); [P(squeak(), cut(8) + 0.4 * k, 0.15) for k in range(5)]; P(sea(cut(9) - at(8, 6)), at(8, 6), 0.4); [P(splash(), at(8, 6) + 0.6 * k, 0.25) for k in range(4)]; P(thump(), at(8, 9), 0.8); P(stamp(), at(8, 13), 0.7); P(clink(), at(10, 1), 0.6)
P(crowd(cut(12) - cut(11)), cut(11), 1.0); [P(clink(), cut(11) + 0.4 * k, 0.4) for k in range(5)]; P(crowd(cut(13) - cut(12)), cut(12), 0.25); [P(thump(), cut(13) + 0.12 * k, 0.45) for k in range(5)]; P(stamp(), at(14, 4) - 0.08, 1.2); P(growl(0.7), at(14, 7), 0.4); P(bang(), at(16, 4), 1.0); P(crash(1.5), at(16, 4) + 0.1, 0.9); P(crowd(cut(21) - at(16, 4)), at(16, 4), 1.1); [P(crash(0.9), at(17, j) - 0.1, 0.8) for j in (1, 2, 3)]; [P(crash(0.5), at(18) + 0.18 * k, 0.6) for k in range(5)]; P(paper_rip(0.4), at(19, 1), 0.9); P(crash(0.9), at(19, 4), 0.6); P(scrape(0.4), at(20, 2), 0.6); P(ding(), at(20, 5), 0.7)
P(wind(cut(22) - cut(21)), cut(21), 0.5); P(gull(), at(21, 3), 0.1); P(squeak(), at(21, 5), 0.3); [P(bang(), at(22) + 0.4 * k, 0.4) for k in range(3)]; P(stamp(), at(22), 0.6); P(whoosh(0.3), cut(23), 0.5); P(whoosh(0.6, 500, 200), at(24, 1), 0.4); P(ding(), at(25, 3), 0.6); P(crowd(cut(27) - cut(26)), cut(26), 0.7); P(clink(), at(26, 4), 0.5); P(squeak(), at(27, 3), 0.5); P(paper_rip(0.2), end(27), 0.8); P(crash(1.0), end(27) + 0.3, 1.0); P(thump(), end(27) + 0.3, 1.0)
master(ROOT, music, sfx)
