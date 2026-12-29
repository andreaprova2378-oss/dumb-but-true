"""Shared frame of a film's sound (29/12): from sound3 import *; F = Mix(ROOT, frames, n). F.A(sentence, word) = time, F.P(effect, t, gain), F.M(instrument, t, gain), F.band(...) plays the tune, F.done() writes audio/mix.wav."""
import json, os, sys, numpy as np
from sound2 import *
def reed(m, d): return lp(osc(m, d, [(k, 1 / k ** .75) for k in range(1, 10)], .003, .03, .06) + osc(m + .11, d, [(k, 1 / k ** .8) for k in range(1, 8)], .003, .04, .06), 3600) * .35
def recorder(m, d): n = int(d * SR); return osc(m, d, ((1, 1), (2, .16), (3, .10)), .005, .03, .05) * .5 + bp(R.standard_normal(n), 2500, 7000) * env(n, .004, .04) * .025
def boot(): x = np.zeros(int(.3 * SR)); place(x, thump()[: int(.3 * SR)], 0, .8); place(x, step(), 0, .9); return x
def bell(f=196, d=2.4): n = int(d * SR); t = tt(n); return sum(np.sin(2 * np.pi * f * q * t) * a * np.exp(-t * k) for q, a, k in ((.5, .5, 1.1), (1, 1, 1.5), (1.19, .6, 2), (1.5, .4, 2.6), (2, .6, 3), (2.74, .35, 5), (4.1, .2, 8))) * env(n, .002, .3) * .5
def creak(d=.4, f0=170): n = int(d * SR); f = f0 + 110 * tt(n) / d; return bp(np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * (R.random(n) > .3), 500, 2400) * env(n, .05, .1) * .4
def clank(f=900): n = int(.35 * SR); t = tt(n); return sum(np.sin(2 * np.pi * f * q * t) * np.exp(-t * k) for q, k in ((1, 12), (1.47, 16), (2.09, 20), (2.9, 28))) * .3
def engine(d, f0=60, f1=60): n = int(d * SR); f = np.linspace(f0, f1, n); return lp(np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) + .5 * np.sin(np.pi * np.cumsum(f) / SR), 420) * env(n, .08, .15) * .35
def ring(d=.7): n = int(d * SR); t = tt(n); return (np.sin(2 * np.pi * 1320 * t) + .7 * np.sin(2 * np.pi * 1660 * t)) * (np.sin(2 * np.pi * 22 * t) > 0) * env(n, .01, .12) * .3
def snore(d=.8): n = int(d * SR); t = tt(n); return bp(R.standard_normal(n), 130, 900) * (.35 + .65 * (np.sin(2 * np.pi * 27 * t) > 0)) * np.sin(np.linspace(0, np.pi, n)) ** 1.3
def giggle(k=5, f=520): x = np.zeros(int((k * .11 + .2) * SR)); [place(x, bp(osc(69 + 12 * np.log2(f / 440) + (3 if i % 2 == 0 else 0) - i * .6, .085, [(q, 1 / q) for q in range(1, 9)], .01, .012, .04), 500, 3600), i * .11, .9) for i in range(k)]; return x
def ya(d=.5, f0=190, f1=150): n = int(d * SR); f = np.linspace(f0, f1, n); ph = 2 * np.pi * np.cumsum(f * (1 + .02 * np.sin(2 * np.pi * 7 * tt(n)))) / SR; x = sum(np.sin(k * ph) / k ** .5 for k in range(1, 22)); return (bp(x, 550, 950) + .7 * bp(x, 1050, 1700) + .25 * bp(x, 2300, 3100)) * env(n, .03, .12) * .3
def squelch(d=.4): n = int(d * SR); t = tt(n); f = 380 + 700 * np.abs(np.sin(2 * np.pi * 5.5 * t)); return (np.sin(2 * np.pi * np.cumsum(f) / SR) * .5 + bp(R.standard_normal(n), 300, 1900)) * np.abs(np.sin(2 * np.pi * 9 * t)) * env(n, .01, .15)
def cheer(d, k=9): x = crowd(d) * .8; [place(x, ya(R.uniform(.3, .6), R.uniform(150, 330), R.uniform(140, 300)), R.uniform(0, max(.05, d - .6)), .30) for _ in range(int(k * d))]; return x[: int(d * SR)]
class Mix:
    def __init__(F, root, frames, n):
        F.root, F.S, c = root, [], []
        for w in json.load(open(os.path.join(root, "voice", "words.json"))):
            c.append(w)
            if w["word"].rstrip("\"'")[-1:] in tuple(".!?"): F.S.append(c); c = []
        assert len(F.S) == n and not c, len(F.S)
        F.DUR = frames / 30; F.N = int(F.DUR * SR); F.music, F.sfx = np.zeros(F.N), np.zeros(F.N)
    def A(F, i, j=0): return max(0, F.S[i][j]["start"] - .06)
    def end(F, i): return F.S[i][-1]["end"]
    def P(F, x, t, g=1.0): place(F.sfx, x, max(0, t), g)
    def M(F, x, t, g=1.0): place(F.music, x, max(0, t), g)
    def W(F, t, g=.45, d=.3, a=400, b=2600): F.P(whoosh(d, a, b), t - d * .5, g)
    def steps(F, a, b, dt=.19, g=.6): [F.P(step(), t, g) for t in np.arange(a, b, dt)]
    def band(F, L, e, beat, tune, bars, swing=0.0, per=8):
        """L = [(from, to, letters)], e = length of an eighth, beat = [(letter, f(bar, eighth) -> [(sound, gain)])], tune = {letter: f(note, seconds) -> (sound, gain)}, bars = the notes [(eighth, midi, length)] of one round of 8 bars"""
        on = lambda t, k: any(a <= t < b and k in s for a, b, s in L); at = lambda k: (k + (swing if k % 2 else 0)) * e
        for k in range(int(F.DUR / e)):
            for l, f in beat:
                if on(k * e, l): [F.M(x, at(k), g) for x, g in f(k // per % 8, k % per)]
        for r in range(int(F.DUR / (8 * per * e)) + 1):
            for b, m, d in bars:
                k = r * 8 * per + b
                for l, f in tune.items():
                    if on(k * e, l): x, g = f(m, d * e * .92); F.M(x, at(k), g)
    def stop(F, a, b): F.music[int(a * SR): int(b * SR)] = 0
    def dip(F, a, b, gm=.5, gs=.45): r = np.interp(np.arange(F.N) / SR, [a - .05, a, b, b + .05], [0, 1, 1, 0]); F.music *= 1 - (1 - gm) * r; F.sfx *= 1 - (1 - gs) * r
    def done(F): f = int(.04 * SR); F.music[-f:] *= np.linspace(1, 0, f); F.sfx[-f:] *= np.linspace(1, 0, f); F.music = eq(F.music, [(0, 0), (3000, 0), (5000, 4), (11000, 5), (24000, 5)]); F.sfx = eq(F.sfx, [(0, 0), (3500, 0), (6000, 2), (24000, 2)]); master(F.root, F.music, F.sfx); print("DUR", F.DUR)
