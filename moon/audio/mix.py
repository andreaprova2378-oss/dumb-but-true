"""Moon hoax: a street brass-and-banjo ragtime for New York, a glassy theremin waltz for the Moon, a sleepy marimba for South Africa."""
import os, sys, json; HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, os.path.join(ROOT, "..", "paper"))
from sound import *
S, c = [], []
for w in json.load(open(ROOT + "/voice/words.json")):
    c.append(w)
    if w["word"][-1] in ".!?": S.append(c); c = []
at = lambda i, j=0: S[i][min(j, len(S[i]) - 1)]["start"]; end = lambda i: S[i][-1]["end"]; cut = lambda i: (end(i - 1) + at(i)) / 2 if i else 0
DUR = round((end(len(S) - 1) + 1.7) * 30) / 30; N = int(DUR * SR); music, sfx = np.zeros(N), np.zeros(N)
def there(m0, m1, d): n = int(d * SR); t = tt(n); g = np.clip(t / 0.12, 0, 1); f = m2f(m0 + (m1 - m0) * g) * (1 + 0.012 * np.sin(2 * np.pi * 5.6 * t)); p = 2 * np.pi * np.cumsum(f) / SR; return (np.sin(p) + 0.15 * np.sin(2 * p)) * env(n, 0.06, 0.12) * 0.42
def horns(ms, d=0.3): n = int(d * SR); t = tt(n); return lp(sum(2 * ((m2f(m) * t) % 1) - 1 for m in ms), 1600) / len(ms) * env(n, 0.02, 0.1) * 0.8
def marim(m, d=0.4): n = int(d * SR); t = tt(n); f = m2f(m); return (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(2 * np.pi * 3.9 * f * t) * np.exp(-t * 40)) * np.exp(-t * 11) * 0.8
L = [36, 43, 38, 43, 41, 36, 43, 36]; CH = [[60, 64, 67], [59, 62, 67], [60, 64, 69], [59, 62, 65]]; R = [76, None, 79, 76, None, 72, 74, 76, 77, None, 81, 77, 76, 74, 72, None]
def rag(a, b, sp=1.0, up=0, lead=0.6, dr=1.0):
    t, k, q = a, 0, 0.19 / sp
    while t < b - 0.03:
        if k % 2 == 0: place(music, bass(L[(k // 2) % 8] + up, q * 1.6), t, 0.8)
        else: [place(music, pluck(m + up, 0.16), t, 0.28) for m in CH[(k // 4) % 4]]; place(music, snare(), t, 0.14 * dr)
        m = R[k % 16]
        if m and lead: place(music, pluck(m + up, 0.3), t, lead); place(music, koto(m + up, 0.4), t + q / 2, lead * 0.3)
        place(music, hat(), t, 0.12 * dr); t += q; k += 1
MW = [76, 79, 83, 81, 78, 74, 76, 71, 74, 79, 78, 76]
def moon(a, b, up=0, g=0.8):
    t, k, q = a, 0, 0.3; place(music, pad([52 + up, 59 + up, 64 + up, 67 + up], max(b - a, 0.5)), a, 0.6)
    while t < b - 0.05:
        place(music, glock([88, 91, 95][k % 3] + up, 0.8), t, 0.25)
        if k % 3 == 0: place(music, bass([40, 45, 43, 38][(k // 3) % 4] + up, 0.5), t, 0.5)
        if k % 2 == 0: place(music, there(MW[(k // 2 - 1) % 12] + up, MW[(k // 2) % 12] + up, min(0.62, b - t + 0.05)), t, g)
        t += q; k += 1
def cape(a, b, g=0.8): [(place(music, marim(m), a + 0.19 * k, g), place(music, tick(), a + 0.19 * k, 0.08)) for k, m in enumerate([60, 67, 64, 72, 67, 64, 69, 65] * 12) if a + 0.19 * k < b - 0.05]
def sneak(a, b, up=0): [place(music, pluck(m + up, 0.2), a + 0.2 * k, 0.6) for k, m in enumerate([48, 51, 54, 51, 47, 50, 53, 50] * 8) if a + 0.2 * k < b - 0.05]
def sting(t, ms=(48, 55, 60, 64, 67), g=0.9): place(music, horns(ms, 0.45), t, g); place(music, kick(), t, 1.0); place(music, glock(ms[-1] + 24, 0.8), t, 0.3)
sting(at(0), (55, 60, 64), 0.6); sting(at(1), (57, 62, 65), 0.7); moon(cut(2), cut(3), 0, 1.0); sting(at(2), (52, 59, 64, 68, 71), 0.8); rag(cut(3), cut(4), 1.0); rag(cut(4), cut(5), 1.1, 2); sneak(cut(5), at(5, 6)); sting(at(5, 6), (55, 59, 62, 67), 0.6); moon(at(5, 7), cut(6), 0, 0.7)
moon(cut(6), cut(8), 0); moon(cut(8), cut(10), 2); sting(at(10), (59, 64, 68, 71, 76), 0.7); moon(cut(10) + 0.2, cut(11), 5, 1.0); moon(cut(11), cut(13), 3); rag(cut(13), cut(15), 1.0, 7, 0.5, 0.5); place(music, koto(40, 1.5), at(15), 0.9); place(music, there(64, 76, max(0.3, cut(16) - at(15))), at(15), 0.6)
moon(cut(16), cut(17), 0, 1.0); rag(cut(17), cut(19), 1.5, 3, 0.8, 1.6); sneak(cut(19), cut(20)); sting(at(20), (48, 51, 54, 60), 0.8); [place(music, koto(m, 0.5), t, 0.6) for m, t in ((47, at(21)), (46, at(21) + 0.35))]; rag(cut(22), cut(24), 1.35, 0, 0.7); [place(music, koto(m, 0.5), t, 0.6) for m, t in ((48, at(24)), (47, at(24) + 0.35))]
rag(cut(25), cut(26), 1.35, 1, 0.7); rag(cut(26), cut(27), 1.8, 2, 0.8, 1.2); [place(music, horns([m, m + 3], 0.3), cut(27) + 0.35 * k, 0.4) for k, m in enumerate((55, 54, 53, 48))]; sneak(cut(28), cut(29), 2); sting(at(29, 2), (57, 61, 64, 69), 0.9); rag(at(29, 2) + 0.2, cut(30), 1.2, 9, 0.6)
sneak(cut(30), cut(31), 5); cape(cut(31), cut(34)); place(music, marim(48, 0.8), at(34), 0.9); [place(music, marim(m), at(35) + 0.3 * k, 0.5) for k, m in enumerate((60, 60, 63, 60)) if at(35) + 0.3 * k < end(35)]; sting(end(35) - 0.05, (49, 55, 58, 64), 0.6)
rag(cut(36), cut(38), 1.0, 0, 0.5, 0.6); rag(cut(38), cut(39), 1.25, 5, 0.8, 1.2); sting(at(39), (48, 52, 55, 60), 0.9); moon(at(39) + 0.4, DUR - 0.15, 0, 0.9); sting(at(40), (52, 59, 64, 68, 71), 0.6)
# effects
P = lambda x, t, g=1.0: place(sfx, x, t, g)
def flap(): return whoosh(0.16, 250, 900)
def bell2(): n = int(0.5 * SR); t = tt(n); return sum(np.sin(2 * np.pi * f * t) for f in (1900, 2870, 4100)) * np.exp(-t * 9) * 0.2
def steps(a, b, d=0.16, g=0.35): [P(thump(), a + d * k, g) for k in range(int((b - a) / d))]
P(bell2(), 0.0, 0.5); P(bell2(), at(1), 0.5); P(paper_rip(0.2), at(1), 0.3); [P(flap(), cut(2) + 0.14 * k, 0.5) for k in range(int((cut(3) - cut(2)) / 0.14))]; [P(scrape(0.2), cut(3) + 0.5 * k, 0.4) for k in range(2)]; P(stamp(), at(3, 4), 1.3); P(crowd(0.7), at(4), 0.35); P(whoosh(0.4, 300, 2500), at(5, 6) - 0.1, 0.6); P(boom(0.6), at(5, 6), 0.35); P(ding(), at(5, 13), 0.4)
for i in (6, 8, 11): P(tick(), cut(i), 0.7); P(stamp(), at(i), 0.6)
[P(pop(), at(7) + 0.05 * k, 0.35) for k in range(12)]; [P(oink(), at(9) + 0.25 * k, 0.3) for k in range(2)]; P(ding(), at(10, 2), 0.6); [P(thump(), cut(10) + 0.3 * k, 0.3) for k in range(5)]; P(chomp(), at(12), 0.8); P(chomp(), at(12) + 0.18, 0.7); steps(cut(13), cut(15), 0.31, 0.35); P(squeak(), at(14, 2), 0.35); [P(flap(), cut(16) + 0.15 * k, 0.45) for k in range(int((at(16, 7) - cut(16)) / 0.15))]; [P(chomp(), at(16, 7) + 0.2 * k, 0.6) for k in range(4)]
P(crowd(cut(19) - cut(17)), cut(17), 0.6); [P(paper_rip(0.18), cut(17) + 0.4 * k, 0.4) for k in range(int((cut(19) - cut(17)) / 0.4))]; [P(ding(), at(18, 1) + 0.17 * k, 0.18) for k in range(5)]; steps(cut(19), cut(20), 0.33, 0.6); P(stamp(), at(20), 0.9); P(squeak(), at(21), 0.4); P(whoosh(0.3, 400, 2500), cut(23), 0.6); steps(cut(23), cut(24), 0.13); P(squeak(), at(24), 0.4)
steps(cut(26), cut(27), 0.11, 0.4); [P(whoosh(0.25, 500, 2500), cut(26) + 0.42 * k, 0.5) for k in range(int((cut(27) - cut(26)) / 0.42) + 1)]; P(gag_snd(0.4), at(27, 3), 0.3); steps(at(27, 4), cut(28), 0.42, 0.25); [P(scrape(0.1), cut(28) + 0.17 * k, 0.35) for k in range(6)]; P(pop(), at(29, 2), 0.8); P(flap(), at(29, 3), 0.5); P(whoosh(0.5, 300, 1500), cut(31), 0.4); P(stamp(), at(31, 3), 1.0); [P(gull(), at(31) + 0.9 * k, 0.12) for k in range(2)]
P(bubbles(0.5), at(32), 0.3); [P(pop(), at(33, 1 + i), 0.6) for i in range(2)]; P(gag_snd(0.35), end(35) - 0.1, 0.5); [P(ding(), cut(38) + 0.09 * k, 0.2) for k in range(int((cut(39) - cut(38)) / 0.09))]; P(stamp(), at(39), 1.4); P(stamp(), at(40), 1.2); [P(flap(), end(40) - 0.3 + 0.13 * k, 0.6) for k in range(6)]
master(ROOT, music, sfx)
