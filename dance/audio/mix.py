"""Dancing city: a medieval street dance in 6/8 (lute, pipe, frame drum, tambourine) that keeps getting faster; the band IS the story. Bells and a soft drone at the shrine."""
import os, sys, json; HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, os.path.join(ROOT, "..", "paper"))
from sound import *
S, c = [], []
for w in json.load(open(ROOT + "/voice/words.json")):
    c.append(w)
    if w["word"][-1] in ".!?": S.append(c); c = []
at = lambda i, j=0: S[i][min(j, len(S[i]) - 1)]["start"]; end = lambda i: S[i][-1]["end"]; cut = lambda i: (end(i - 1) + at(i)) / 2 if i else 0
DUR = round((end(len(S) - 1) + 0.8) * 30) / 30; N = int(DUR * SR); music, sfx = np.zeros(N), np.zeros(N)
def tamb(g=1.0): n = int(0.1 * SR); t = tt(n); return g * hp(rng.standard_normal(n), 6500) * np.exp(-t * 34) * (0.7 + 0.3 * np.sin(2 * np.pi * 60 * t))
def fram(f=95): n = int(0.22 * SR); t = tt(n); return np.sin(2 * np.pi * np.cumsum(f + 70 * np.exp(-t * 50)) / SR) * np.exp(-t * 15)
def bell(m, d=2.2): n = int(d * SR); t = tt(n); f = m2f(m); return sum(a * np.sin(2 * np.pi * f * r * t) * np.exp(-t * k) for r, a, k in ((0.5, 0.5, 1.2), (1, 1, 1.8), (1.2, 0.5, 2.5), (2, 0.4, 3), (2.7, 0.25, 5))) * env(n, 0.003, 0.3) * 0.5
def horns(ms, d=0.35): n = int(d * SR); t = tt(n); return lp(sum(2 * ((m2f(m) * t) % 1) - 1 for m in ms), 1400) / len(ms) * env(n, 0.03, 0.1) * 0.8
A = [74, None, 77, 76, None, 74, 73, None, 76, 74, None, 69, 74, None, 77, 81, None, 79, 77, 76, 73, 74, None, None]; Z = [38, 33, 38, 33, 38, 43, 33, 38]; CH = [[62, 65, 69], [61, 64, 69], [62, 65, 69], [61, 64, 69], [62, 65, 69], [62, 67, 70], [61, 64, 69], [62, 65, 69]]
def dance(a, b, sp=1.0, up=0, lead=0.8, lute=0.55, dr=1.0):  # eighth notes in 6/8
    t, k, q = a, 0, 0.155 / sp
    while t < b - 0.03:
        m = A[k % 24]
        if m and lead: place(music, flute(m + up, q * 1.7, 0.45), t, lead)
        if lute: place(music, koto(CH[(k // 3) % 8][k % 3] + up, 0.5), t, lute)
        if k % 3 == 0: place(music, bass(Z[(k // 3) % 8] + up, q * 2.6), t, 0.7); place(music, fram(95 if k % 6 == 0 else 130), t, 0.7 * dr)
        place(music, tamb(0.32 if k % 3 == 0 else 0.15), t, dr); t += q; k += 1
def tip(a, b, up=0, sp=0.23): [place(music, koto(m + up, 0.3), a + k * sp, 0.7) for k, m in enumerate([50, 53, 57, 53, 49, 52, 57, 52] * 9) if a + k * sp < b - 0.05]
def sting(t, ms=(50, 57, 62, 65, 69), g=0.9): place(music, horns(ms, 0.5), t, g); place(music, fram(70), t, 1.2); place(music, tamb(0.6), t); place(music, glock(ms[-1] + 24, 0.7), t, 0.3)
def wah(t): [place(music, horns([m, m + 3], 0.25 if k < 2 else 0.7), t + 0.22 * k, 0.6) for k, m in enumerate((55, 54, 50))]
dance(0, cut(1), 1.0); dance(cut(1), cut(2), 1.1, 1, 0.6); [place(music, fram(90 if k % 3 else 70), cut(2) + 0.155 * k, 0.55) for k in range(40) if cut(2) + 0.155 * k < cut(4) and k % 3 != 2]  # "no music": only the feet
dance(cut(4), cut(5), 1.1, 0, 0.8); dance(cut(5), cut(6), 1.1, 0, 0.0, 0.4); sting(at(6), (49, 55, 58, 64), 0.7); dance(cut(7), cut(8), 1.25, 2, 0.9); dance(cut(8), cut(10), 1.25, 0, 0.35, 0.5, 0.7); dance(cut(10), cut(11), 1.45, 0, 0.9)
tip(cut(11), cut(12)); place(music, koto(38, 1.2), at(12), 0.9); sting(at(13), (50, 56, 62), 0.6); tip(cut(14), at(15) - 0.1, 5, 0.16); sting(at(15), (57, 62, 66, 69, 74), 1.0); dance(at(15) + 0.1, cut(16), 1.4, 5); wah(at(16))
dance(cut(17), cut(18), 1.15, 0, 0.0, 0.5, 1.2); sting(at(17, 1) + 0.15, (50, 57, 62), 0.6); dance(cut(18), cut(20), 1.3, 0, 1.0, 0.7, 1.2); tip(cut(20), cut(21), 1, 0.17); dance(cut(21), cut(22), 1.2, 0, 0.35, 0.3, 0.4); dance(cut(22), cut(23), 1.5, 2, 1.0, 0.6, 1.3); dance(cut(23), cut(24), 1.75, 3, 1.0, 0.7, 1.6); sting(at(23, 5), (53, 60, 65, 69, 77), 0.9)
sting(at(24), (49, 55, 58, 64), 0.9); [sting(t, ms, 0.7) for t, ms in ((at(25), (50, 56, 62)), (at(25, 2), (51, 57, 63)), (at(26), (52, 58, 64)), (at(26, 1), (53, 59, 65, 71)))]
[place(music, koto(m, 1.0), t, 0.7) for m, t in ((50, at(27)), (49, at(28)), (48, at(29)))]; place(music, bell(62, 1.6), end(29) - 0.3, 0.3)
W = cut(32) - cut(30); place(music, pad([50, 57, 62, 66], cut(31) - cut(30)), cut(30), 0.9); place(music, pad([50, 55, 62, 67], cut(32) - cut(31)), cut(31), 0.9); [place(music, glock(m, 1.4), cut(30) + 0.42 * k, 0.32) for k, m in enumerate([86, 81, 78, 81, 83, 79, 78, 74] * 4) if cut(30) + 0.42 * k < cut(32) - 0.2]; place(music, bell(74), at(31), 0.35)
place(music, bell(50, 3), at(32), 0.7); place(music, bell(57, 3), at(33), 0.6); tip(cut(34), cut(35), 0, 0.22); dance(at(35, 3), cut(36), 0.9, 0, 0.7, 0.5, 0.6); dance(cut(36), end(36) - 0.1, 1.4, 0, 0.9, 0.6, 1.0); sting(end(36) + 0.05, (50, 57, 62, 66, 74), 0.9)
P = lambda x, t, g=1.0: place(sfx, x, t, g)
def steps(a, b, d=0.33, g=0.25): [P(thump(), a + d * k, g) for k in range(int((b - a) / d))]
def sob(): n = int(0.4 * SR); t = tt(n); return np.sin(2 * np.pi * np.cumsum(620 - 260 * t + 25 * np.sin(2 * np.pi * 9 * t)) / SR) * env(n, 0.05, 0.15) * 0.3
steps(0, cut(11), 0.33, 0.22); P(ding(), 0.05, 0.3); P(crowd(0.6), at(0, 6), 0.2); [P(stamp(), at(i, 1), 0.6) for i in (2, 3)]; [P(gag_snd(0.3), at(i, 1) + 0.05, 0.3) for i in (2, 3)]; P(whoosh(cut(5) - cut(4), 300, 1500), cut(4), 0.3); P(squeak(), at(5), 0.3)
P(crowd(cut(8) - cut(7)), cut(7), 0.35); [P(pop(), c0, 0.3) for c0 in np.linspace(cut(7) + 0.1, cut(7) + 1.3, 14)]; P(stamp(), at(7, 3), 1.0); [P(sob(), cut(8) + 0.35 * k, 0.6) for k in range(int((cut(9) - cut(8)) / 0.35))]; [P(paper_rip(0.18), cut(9) + 0.28 * k, 0.4) for k in range(int((cut(10) - cut(9)) / 0.28))]; steps(cut(10), cut(11), 0.12, 0.4)
P(squeak(), at(11, 3), 0.2); P(bubbles(0.8), cut(11), 0.25); P(hiss(0.5), at(13), 0.35); P(crowd(0.8), at(15), 0.5); P(pop(), at(15), 0.8); P(whoosh(0.3, 1500, 300), at(17, 1) - 0.12, 0.5); P(boom(0.7), at(17, 1) + 0.18, 0.5); P(stamp(), at(17, 1) + 0.18, 1.2); [P(tick(), cut(17) + 0.55 * k, 0.6) for k in range(4)]
P(thump(), at(19, 2), 0.4); P(gag_snd(0.3), at(20), 0.3); [P(tick(), at(21, 3) + 0.22 * k, 0.4) for k in range(4) if at(21, 3) + 0.22 * k < cut(22)]; P(crowd(cut(24) - cut(22)), cut(22), 0.6); steps(cut(22), cut(24), 0.1, 0.35); P(stamp(), at(23, 5), 1.4); P(scrape(0.3), at(24), 0.5)
[P(stamp(), t + 0.06, 1.3) for t in (at(25), at(25, 2), at(26), at(26, 1))]; P(oink(), at(26, 1), 0.15); [P(stamp(), at(i, 1), 0.8) for i in (27, 28)]; P(flies(end(29) - at(29)), at(29), 0.25); [P(thump(), cut(30) + 0.3 * k, 0.2) for k in range(int((at(30, 11) - cut(30)) / 0.3))]; [P(pop(), at(30, 13) + 0.1 * k, 0.5) for k in range(2)]; d = (cut(32) - cut(31)) / 5
[P(thump(), cut(31) + d * (i + 0.6), 0.45) for i in range(5)]; P(whoosh(0.7, 200, 1200), cut(32), 0.3); P(paper_rip(0.2), cut(34), 0.3); [P(pop(), at(34, 5) + 0.12 * k, 0.4) for k in range(5)]; [P(thump(), at(35, 3) + 0.42 * k, 0.7) for k in range(int((cut(36) - at(35, 3)) / 0.42) + 1)]; P(squeak(), end(36) - 0.1, 0.5)
master(ROOT, music, sfx)
