"""Spy cat: 1960s spy-film band (surf guitar with tremolo, walking bass, bongos, vibraphone, muted brass), meows, stamps, van, taxi."""
import os, sys, json; HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, os.path.join(ROOT, "..", "paper"))
from sound import *
S, c = [], []
for w in json.load(open(ROOT + "/voice/words.json")):
    c.append(w)
    if w["word"][-1] in ".!?": S.append(c); c = []
at = lambda i, j=0: S[i][min(j, len(S[i]) - 1)]["start"]; end = lambda i: S[i][-1]["end"]; cut = lambda i: (end(i - 1) + at(i)) / 2 if i else 0
DUR = round((end(len(S) - 1) + 0.8) * 30) / 30; N = int(DUR * SR); music, sfx = np.zeros(N), np.zeros(N); BT = 60 / 132
def surf(m, d=0.4): x = koto(m, d); n = len(x); t = tt(n); return hp(np.tanh(2.2 * x), 200) * (0.75 + 0.25 * np.sin(2 * np.pi * 7 * t)) * 0.6
def vib(m, d=0.7): n = int(d * SR); t = tt(n); f = m2f(m); return (np.sin(2 * np.pi * f * t) + 0.25 * np.sin(8 * np.pi * f * t) * np.exp(-t * 14)) * np.exp(-t * 4) * (0.8 + 0.2 * np.sin(2 * np.pi * 5 * t)) * env(n, 0.002, 0.05) * 0.6
def brass(ms, d=0.3): n = int(d * SR); t = tt(n); return lp(sum(2 * ((m2f(m) * t + 0.01 * k) % 1) - 1 for k, m in enumerate(ms)), 900 + 1600 * np.exp(-3)) / len(ms) * env(n, 0.03, 0.1)
def bongo(f=300): n = int(0.14 * SR); t = tt(n); return np.sin(2 * np.pi * np.cumsum(f + 120 * np.exp(-t * 60)) / SR) * np.exp(-t * 28)
WALK = [40, 40, 43, 44, 45, 45, 44, 43, 40, 40, 43, 44, 45, 47, 46, 45]; RIFF = [64, None, 67, 64, 66, None, 63, None, 64, None, 67, 71, 70, None, 66, None]
def spy(a, b, sp=1.0, up=0, g=0.45, vb=0.0, dr=1.0, riff=True):
    t, k, q = a, 0, BT / sp / 2
    while t < b - 0.03:
        place(music, bass(WALK[(k // 2) % 16] + up, q * 1.8), t, 0.7) if k % 2 == 0 else None
        m = RIFF[k % 16]
        if riff and m: place(music, surf(m + up, q * 1.9), t, g)
        if vb and k % 4 == 2: [place(music, vib(x + up, 0.6), t, vb) for x in (64, 67, 71)]
        place(music, bongo([300, 220, 340, 340][k % 4]), t, 0.3 * dr); place(music, hat(), t, 0.16 * dr)
        if k % 4 == 2: place(music, snare(), t, 0.3 * dr)
        if k % 8 == 0: place(music, kick(), t, 0.8 * dr)
        t += q; k += 1
def sting(t, ms=(52, 59, 64, 67, 71, 78), g=0.9): place(music, brass(ms, 0.45), t, g); place(music, surf(40, 0.9), t, 0.8); place(music, kick(), t, 1.0)
def creep(a, b, up=0): [(place(music, pluck(m + up, 0.2), a + k * 0.21, 0.5), place(music, bongo(260), a + k * 0.21, 0.2)) for k, m in enumerate([52, 55, 58, 55] * 20) if a + k * 0.21 < b - 0.05]
spy(0, cut(1), 1.05); sting(at(1, 5)); spy(cut(2), cut(4), 1.0, 0, 0.4, 0.25)
[sting(t, ms, 0.6) for t, ms in ((at(4, 4), (52, 59, 64)), (at(4, 9), (53, 60, 65)), (at(4, 15), (54, 61, 66, 72)))]; spy(cut(4), at(4, 4) - 0.05, 1.0, 0, 0.3)
creep(cut(5), at(6, 2)); spy(cut(7), at(8) - 0.05, 1.0, 0, 0.3, 0, 0.6, False); place(music, vib(52, 0.8), at(8), 0.7); spy(cut(9), cut(11), 1.0, 2, 0.4, 0.2)
[place(music, vib(m, 1.0), cut(11) + 0.25 * k, 0.45) for k, m in enumerate((67, 66, 64))]; creep(cut(12), cut(13), 3); spy(cut(13), cut(14), 1.3, 3, 0.45, 0, 1.2)
[place(music, vib(m, 1.2), cut(14) + 0.3 * k, 0.4) for k, m in enumerate((64, 62, 59))]; [place(music, bongo(200 + 14 * k), cut(15) + (at(16) - cut(15)) * k / 12, 0.4) for k in range(12)]; sting(at(16, 1)); spy(at(16, 2), cut(17), 1.0, 0, 0.5)
creep(cut(17), cut(20)); [place(music, vib(m, 1.4), at(19) + 0.12 * k, 0.4) for k, m in enumerate((64, 70, 75))]; spy(cut(20), at(22), 0.8, 0, 0.0, 0, 0.7, False); sting(at(22), g=0.7)
spy(cut(23), cut(26), 1.0, 0, 0.5, 0.2); sting(at(26), (50, 56, 62, 68, 74), 1.2)
[place(music, vib(m, 1.6), cut(27) + 0.5 * k, 0.4) for k, m in enumerate((59, 58, 57, 52))]; place(music, vib(40, 1.4), at(28, 1), 0.6); sting(at(29), (52, 55, 58), 0.6)
place(music, vib(76, 0.8), at(30), 0.6); [place(music, vib(m, 0.8), at(30) + 0.1 * k, 0.5) for k, m in enumerate((64, 68, 71, 76))]; spy(cut(31), cut(33), 0.85, 0, 0.0, 0.45, 0.4, False)
creep(cut(33), at(35, 3), 2); sting(at(35, 3), (52, 58, 63), 0.6); spy(cut(36), end(36) + 0.05, 1.0, 0, 0.55, 0.2); sting(end(36) + 0.12, g=1.0)
# effects
def meow(d=0.5, f=620, bend=0.35): n = int(d * SR); t = tt(n) / d; fr = f * (1 + bend * np.sin(np.pi * t) - 0.25 * t); ph = 2 * np.pi * np.cumsum(fr) / SR; x = np.sin(ph) + 0.5 * np.sin(2 * ph) + 0.3 * np.sin(3 * ph); return bp(x, 500, 1100 + 1400 * 0.6) * env(n, 0.05, 0.18)
def purr(d): n = int(d * SR); t = tt(n); return lp(rng.standard_normal(n), 260) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 25 * t))) * env(n, 0.2, 0.3) * 3
def engine(d): n = int(d * SR); t = tt(n); return lp((2 * ((62 * t) % 1) - 1) + 0.4 * rng.standard_normal(n), 420) * env(n, 0.2, 0.3)
def honk(d=0.5): n = int(d * SR); t = tt(n); return lp(np.sign(np.sin(2 * np.pi * 415 * t)) + np.sign(np.sin(2 * np.pi * 523 * t)), 2600) * env(n, 0.01, 0.08) * 0.5
P = lambda x, t, g=1.0: place(sfx, x, t, g)
[P(paper_rip(0.1), 0.1 * k, 0.25) for k in range(int(cut(1) / 0.1))]; P(ding(), at(0, 3), 0.4); P(whoosh(0.3, 500, 3000), at(1, 5) - 0.25, 0.6); P(stamp(), at(1, 5), 1.0); P(ding(), at(2, 3), 0.6); P(meow(0.35), at(3, 4), 0.5)
[(P(pop(), t, 0.8), P(beep(1400, 0.06), t + 0.12, 0.2)) for t in (at(4, 4), at(4, 9), at(4, 15))]; P(scrape(at(6, 2) - cut(5)), cut(5), 0.35); P(crash(0.7), at(6, 2) + 0.35, 0.5); P(stamp(), at(7), 0.8); P(meow(0.3, 520, 0.1), at(8) + 0.25, 0.6)
P(ding(), at(9), 0.3); P(meow(0.4, 700), at(10, 1), 0.4); P(meow(0.7, 480, 0.2), at(11, 1), 0.5); P(meow(0.6, 760, 0.5), at(12, 1), 0.7); [P(stamp(), cut(13) + 0.17 * k, 0.4) for k in range(7)]; [P(paper_rip(0.1), cut(14) + 0.13 * k, 0.3) for k in range(8)]
P(engine(at(16, 2) - cut(15)), cut(15), 0.8); P(squeak(), at(16, 1), 0.7); P(hiss(0.4), at(16, 1), 0.5); P(paper_rip(0.2), at(19), 0.5); P(gull(), at(17), 0.0); P(scrape(0.5), at(20, 1), 0.7); P(thump(), at(20, 3), 0.8); [P(beep(900 + 200 * (k % 3), 0.05), cut(20) + 0.23 * k, 0.12) for k in range(8)]
P(meow(0.3, 560), at(22) + 0.2, 0.5); P(whoosh(0.3), at(23, 2), 0.4); P(engine(cut(26) - cut(25)), cut(25), 0.4); P(honk(0.55), at(26) - 0.05, 0.9); P(scrape(0.7), at(26) + 0.1, 0.9)
P(hiss(at(28) - cut(27)), cut(27), 0.35); P(beep(760, max(0.3, cut(29) - at(28))), at(28), 0.14); P(stamp(), at(29), 1.2); P(ding(), at(30), 0.7); P(meow(0.45, 720), at(30, 1), 0.7); P(squeak(), at(31, 2), 0.2)
P(hiss(cut(33) - cut(32)), cut(32), 0.12); P(crash(0.5), at(32, 3) + 0.3, 0.4); P(purr(cut(33) - at(32, 6)), at(32, 6), 0.6); [P(meow(0.25, 1100 + 150 * k), at(32, 7) + 0.15 * k, 0.35) for k in range(3)]
P(stamp(), at(34, 3), 1.5); P(stamp(), at(35, 3), 1.8); P(thump(), at(35, 3), 0.6); [P(tick(), cut(36) + 0.11 * k, 0.2) for k in range(int((at(36, 6) - cut(36)) / 0.11))]; P(ding(), at(36, 6), 0.5); P(meow(0.5, 600, 0.25), end(36) + 0.15, 0.7)
master(ROOT, music, sfx)
