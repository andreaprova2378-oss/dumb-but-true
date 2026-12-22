"""Wrong way: an Irish session band (tin whistle, fiddle, bodhran, squeezebox, tenor banjo), a jig in 6/8; propeller, stamps, waves, sheep, cheering."""
import os, sys, json; HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, os.path.join(ROOT, "..", "paper"))
from sound import *
S, c = [], []
for w in json.load(open(ROOT + "/voice/words.json")):
    c.append(w)
    if w["word"][-1] in ".!?": S.append(c); c = []
at = lambda i, j=0: S[i][j]["start"]; end = lambda i: S[i][-1]["end"]; cut = lambda i: (end(i - 1) + at(i)) / 2
DUR = round((end(len(S) - 1) + 0.8) * 30) / 30; N = int(DUR * SR); music, sfx = np.zeros(N), np.zeros(N); E8 = 60 / 122 / 3
def whistle(m, d): n = int(d * SR); t = tt(n); f = m2f(m) * (1 + 0.004 * np.sin(2 * np.pi * 5.5 * t)); f[: int(0.018 * SR)] *= 1.12; ph = 2 * np.pi * np.cumsum(f) / SR; return (np.sin(ph) + 0.22 * np.sin(2 * ph) + 0.05 * bp(rng.standard_normal(n), 2000, 6000)) * env(n, 0.012, 0.04) * 0.5
def fiddle(m, d): n = int(d * SR); t = tt(n); ph = (m2f(m) * (1 + 0.005 * np.sin(2 * np.pi * 6 * t)) * t) % 1; return bp(2 * ph - 1, 350, 4200) * env(n, 0.03, 0.05) * 0.6
def box_(ms, d): n = int(d * SR); t = tt(n); return lp(sum(np.sign(np.sin(2 * np.pi * m2f(m) * k * t)) for m in ms for k in (1, 1.006)), 1700) / (2 * len(ms)) * env(n, 0.02, 0.05) * 0.7
def bod(f=78, g=1.0): n = int(0.22 * SR); t = tt(n); return g * (np.sin(2 * np.pi * np.cumsum(f + 60 * np.exp(-t * 45)) / SR) * np.exp(-t * 17) + 0.3 * lp(rng.standard_normal(n), 1500) * np.exp(-t * 60))
def tb(m, d=0.3): return koto(m, d) * 0.8
JIG = [74, 71, 67, 71, 74, 79, 78, 74, 69, 74, 78, 81, 79, 78, 76, 74, 71, 67, 69, 71, 72, 71, 69, 67, 76, 72, 67, 72, 76, 79, 74, 71, 67, 71, 74, 79, 78, 76, 74, 72, 69, 66, 67, 71, 74, 79, 79, 79]
CH = [(43, [59, 62, 67]), (38, [57, 62, 66]), (43, [59, 62, 67]), (38, [57, 62, 66]), (48, [60, 64, 67]), (43, [59, 62, 67]), (38, [60, 62, 66]), (43, [59, 62, 67])]
MIN = {71: 70, 64: 63, 76: 75, 59: 58}
def jig(a, b, sp=1.0, up=0, lead="w", dr=1.0, g=0.34, minor=False, ch=0.4):
    t, k, q = a, 0, E8 / sp; mm = lambda m: (MIN.get(m, m) if minor else m) + up
    while t < b - 0.03:
        root, cs = CH[(k // 6) % 8]; m = mm(JIG[k % 48])
        if "w" in lead: place(music, whistle(m + 12, q * 0.92), t, g)
        if "f" in lead: place(music, fiddle(m, q * 0.95), t, g * 1.1)
        if "b" in lead: place(music, tb(m - 12, 0.35), t, g)
        if k % 3 == 0: place(music, bod(72, 1.0 * dr), t); place(music, bass(root + up - (0 if k % 6 else 0), 0.3), t, 0.55)
        elif k % 3 == 2: place(music, bod(105, 0.5 * dr), t)
        if ch and k % 6 in (2, 5): place(music, box_([mm(x) for x in cs], q * 0.9), t, ch)
        t += q; k += 1
def hit(t, ms=(55, 59, 62, 67), g=0.8): place(music, box_(list(ms), 0.4), t, g); [place(music, tb(m, 0.6), t, g * 0.5) for m in ms]; place(music, bod(60, 1.6), t); place(music, bass(ms[0] - 12, 0.5), t, 0.8)
def drone(a, b, m=43, g=0.35, bad=False): place(music, box_([m, m + 7] + ([m + 13] if bad else [m + 12]), max(0.2, b - a)), a, g)
bad = (50, 56, 59, 65)
jig(0, cut(2), 1.08, 0, "wf", 1.0, 0.34); hit(at(1, 3), g=0.9)
jig(cut(2), cut(3), 0.8, 0, "b", 0.5, 0.3, ch=0.25); drone(cut(3), cut(4), 43, 0.25); [place(music, bod(80, 0.7), cut(3) + 0.35 * k) for k in range(3)]
jig(cut(4), cut(7), 0.95, 0, "b", 0.9, 0.42); hit(at(4, 5), bad, 0.6); place(music, tb(79, 0.5), at(6, 1), 0.8)
jig(cut(7), cut(8), 0.8, 0, "f", 0.3, 0.4, True, 0.2); hit(at(8), bad); jig(cut(9), cut(10), 1.0, 2, "b", 0.8, 0.4); hit(at(10), (52, 58, 61, 67))
[place(music, bod(70 + 3 * k, 0.8 + 0.08 * k), cut(11) + (at(12) - cut(11)) * k / 10) for k in range(10)]; [place(music, fiddle(55 + k, 0.13), cut(11) + (at(12) - cut(11)) * k / 10, 0.4) for k in range(10)]; hit(at(12), (38, 44, 50, 56), 1.3)
jig(cut(13) + 0.1, cut(16), 0.72, 0, "f", 0.3, 0.34, False, 0.2); place(music, whistle(86, 0.25), at(15, 1), 0.4)
drone(cut(16), at(16, 5), 43, 0.3); jig(at(16, 3), cut(18), 1.0, 0, "w", 0.8, 0.36); jig(cut(18), cut(19), 0.7, 0, "b", 0.4, 0.4, True, 0.2); hit(at(18, 3), (55, 58, 62, 67), 0.5)
drone(cut(19), cut(20), 40, 0.4, True); [place(music, fiddle(76 + (k % 2), 0.07), cut(19) + 0.08 * k, 0.16) for k in range(int((cut(20) - cut(19)) / 0.08))]
jig(cut(20), at(22, 1), 1.25, 3, "f", 1.0, 0.4, True); [hit(at(22, 1) + 0.196 * k, bad, 0.45) for k in range(3)]; jig(at(22, 4), cut(23), 1.15, 0, "wf", 1.0, 0.34)
place(music, pad([55, 62, 67, 71], cut(24) - cut(23) + 0.3), cut(23), 0.9); place(music, whistle(83, 0.8), at(23), 0.25); jig(cut(24), cut(26), 0.75, 0, "b", 0.5, 0.36, True, 0.2)
[place(music, bod(70, 0.3 + 0.1 * k), cut(26) + 0.065 * k) for k in range(8)]; hit(at(27), (55, 62, 67, 71), 1.1); jig(at(27) + 0.1, cut(29), 1.05, 0, "wf", 1.0, 0.36)
drone(cut(29), at(30) - 0.03, 50, 0.25); hit(at(30), g=0.7); hit(at(31), bad, 0.8); jig(cut(32), cut(33), 0.8, 0, "b", 0.4, 0.38, ch=0.2); place(music, tb(91, 0.5), at(32, 4), 0.8)
jig(cut(33), cut(34), 1.2, 1, "f", 1.3, 0.4, True); hit(at(33, 3), (51, 57, 60, 66), 0.8); jig(cut(34), cut(35), 1.05, 0, "bf", 0.8, 0.32, True)
drone(cut(35), at(36) - 0.03, 38, 0.45, True); hit(at(36), bad, 0.8); jig(at(36, 3), cut(37), 0.8, 0, "b", 0.4, 0.34, ch=0.2); jig(cut(37), cut(39), 0.78, 0, "w", 0.5, 0.36, ch=0.35)
jig(cut(39), cut(41), 1.2, 2, "wfb", 1.3, 0.32); hit(at(39, 6), (57, 61, 64, 69), 0.8); [place(music, whistle(m + 12, 0.1), at(41) + 0.09 * k, 0.4) for k, m in enumerate(reversed(JIG[:6]))]; hit(at(41), (57, 61, 64, 69), 0.6)
place(music, pad([55, 59, 62, 67], cut(43) - cut(42)), cut(42), 0.8); jig(cut(42), cut(43), 0.6, 0, "f", 0.15, 0.3, ch=0.0); place(music, tb(67, 0.5), at(43), 0.7); place(music, tb(71, 0.5), at(43, 1), 0.7); hit(end(43) + 0.12, (55, 59, 62, 67, 79), 0.8)
# effects
def prop(d, f=95): n = int(d * SR); t = tt(n); return lp((2 * ((f * t) % 1) - 1) * (0.7 + 0.3 * np.sin(2 * np.pi * 19 * t)) + 0.3 * rng.standard_normal(n), 900) * env(n, 0.08, 0.12)
def wind(d, g=1.0): n = int(d * SR); x = bp(rng.standard_normal(n), 300, 1600); return x * (0.6 + 0.4 * np.sin(2 * np.pi * 0.7 * tt(n))) * env(n, 0.2, 0.3) * g
def baa(d=0.45, f=330): n = int(d * SR); t = tt(n); return bp(np.sign(np.sin(2 * np.pi * np.cumsum(f * (1 + 0.05 * np.sin(2 * np.pi * 11 * t))) / SR)), 500, 2400) * (0.65 + 0.35 * np.sin(2 * np.pi * 11 * t)) * env(n, 0.03, 0.12)
def boing(): n = int(0.5 * SR); t = tt(n); return np.sin(2 * np.pi * np.cumsum(260 + 160 * np.sin(2 * np.pi * 14 * t) * np.exp(-t * 6)) / SR) * np.exp(-t * 6)
def cough(): return np.concatenate([lp(rng.standard_normal(int(0.07 * SR)), 1200) * env(int(0.07 * SR), 0.004, 0.05), np.zeros(int(0.05 * SR))])
P = lambda x, t, g=1.0: place(sfx, x, t, g)
for a, b, g in ((0, cut(1), 0.6), (at(9, 3), cut(10), 0.2), (at(16, 2), cut(19), 0.45), (cut(19), cut(26), 0.3), (cut(26), cut(28), 0.35)): P(prop(b - a, 88 + 20 * g), a, g)
P(whoosh(0.5, 500, 3000), at(0, 4) - 0.1, 0.8); P(prop(0.6), cut(1), 0.4); [P(thump(), cut(1) + 0.15 + 0.28 * k, 0.7 - 0.15 * k) for k in range(3)]; P(baa(), cut(1) + 0.3, 0.6); P(baa(0.4, 410), at(1, 3) + 0.35, 0.45); P(stamp(), at(1, 3), 0.8)
[P(snip(), cut(2) + 0.32 * k, 0.8) for k in range(4)]; P(baa(0.5, 280), end(3) - 0.05, 0.4); P(bang(), at(4, 2) + 0.42, 0.45); P(scrape(0.4), at(4, 2) + 0.5, 0.3); P(stamp(), at(4, 4), 1.2); P(ding(), at(4, 4), 0.4)
P(boing(), at(6, 1), 0.7); P(stamp(), at(8), 1.6); P(thump(), at(8), 0.7); [P(glock(92, 0.2), cut(9) + 0.14 + 0.285 * k, 0.5) for k in range(3)]; P(ding(), at(9, 3), 0.3); P(stamp(), at(10), 1.5); P(buzz(), at(10), 0.3)
[P(paper_rip(0.12), cut(11) + 0.13 * k, 0.35) for k in range(9)]; P(whoosh(0.3, 2500, 300), at(12) - 0.25, 0.7); P(bang(), at(12), 0.8); P(thump(), at(12), 1.0); P(scrape(0.3), at(14, 1), 0.15); P(squeak(), at(15, 1), 0.4)
[P(cough(), cut(16) + 0.16 * k, 0.8) for k in range(4)]; P(whoosh(0.9, 300, 1500), at(17), 0.5); P(whoosh(0.4, 600, 2600), at(18, 1), 0.6); P(ding(), at(18, 3), 0.5)
P(wind(cut(20) - cut(19)), cut(19), 0.5); P(bubbles(cut(22) - at(19, 4)), at(19, 4), 0.5); P(splash(), at(20, 6), 0.7); P(ding(), at(21, 4), 0.7); P(scrape(0.2), at(21, 4) - 0.05, 0.4); [P(bang(), at(22, 1) + 0.196 * k, 0.4) for k in range(3)]; P(hiss(cut(23) - at(22, 4)), at(22, 4), 0.5); P(bubbles(0.8), at(22, 4), 0.5)
P(wind(1.0, 0.8), cut(23), 0.5); P(stamp(), at(23, 1), 0.7); P(chomp(), at(24, 1), 1.0); P(chomp(), at(24, 1) + 0.18, 1.0); P(wind(cut(26) - cut(25), 1.3), cut(25), 0.7); P(crowd(0.5), at(27), 0.25); P(gull(), at(27) + 0.1, 0.3)
P(spindown(0.9), cut(28), 0.4); P(bang(), at(28, 1) + 0.18, 0.5); P(baa(), at(28, 3), 0.4); P(squeak(), at(29), 0.3); P(baa(0.5, 300), at(30) + 0.25, 0.4); P(gag_snd(0.25), at(31), 0.5); [P(tick(), cut(32) + 0.07 * k, 0.12) for k in range(11)]; P(boing(), at(32, 4), 0.9)
P(hiss(1.4), cut(33) + 0.1, 0.5); P(growl(0.8), at(33), 0.4); P(stamp(), at(33, 3), 1.0); P(paper_rip(0.5), at(34, 3), 0.5); [P(beep(900, 0.05), at(34, 3) + 0.08 * k, 0.12) for k in range(9) if k not in (2, 5)]; [P(whoosh(0.18, 700, 2500), at(34, 6) + 0.2 * k, 0.45) for k in range(5)]; P(baa(0.5, 380), at(34, 9), 0.5)
P(thump(), at(35), 0.6); P(stamp(), at(36), 1.6); P(sea(cut(39) - cut(37)), cut(37), 0.8); P(horn(0.9), at(37) + 0.2, 0.35); P(gull(), at(38), 0.35); P(horn(0.8), at(38, 1), 0.3)
P(crowd(cut(42) - cut(39)), cut(39), 0.5); P(beep(420, 0.12), at(39, 2), 0.2); P(beep(420, 0.2), at(39, 2) + 0.18, 0.2); [P(pop(), at(39, 3) + 0.17 * k, 0.3) for k in range(7)]; P(paper_rip(0.3), at(40, 1), 0.6); P(squeak(), at(41) + 0.2, 0.4)
P(squeak(), at(42, 1), 0.15); P(squeak(), at(42, 6), 0.15); P(boing(), at(43, 1), 0.35); P(ding(), end(43) + 0.12, 0.3)
master(ROOT, music, sfx)
