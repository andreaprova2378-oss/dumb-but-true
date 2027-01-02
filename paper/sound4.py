"""One small band and more effects on top of sound3 (2/1/2027): song(F, CH, TU, e, sections, ...) plays 8 bars of chords and a tune with the instruments named by letters. Example: border/audio/mix.py"""
from sound3 import *
def shing(): n = int(.7 * SR); t = tt(n); return (sum(np.sin(2 * np.pi * f * t) for f in (3100, 4170, 5230)) * .2 + hp(R.standard_normal(n), 5000) * .25 * np.exp(-t * 18)) * np.exp(-t * 6) * env(n, .03, .1)
def needles(): n = int(.05 * SR); t = tt(n); return (np.sin(2 * np.pi * 2350 * t) + .6 * np.sin(2 * np.pi * 3730 * t)) * np.exp(-t * 95) * .5
def crackle(d): n = int(d * SR); x = np.zeros(n); [place(x, tick() * R.uniform(.2, .8), R.uniform(0, max(.01, d - .1))) for _ in range(int(d * 16))]; return x + lp(R.standard_normal(n), 500) * .10
def chirp(f=3200, k=3): x = np.zeros(int((k * .11 + .1) * SR)); [place(x, (lambda n: np.sin(2 * np.pi * np.cumsum(np.linspace(f * 1.25, f * .9, n)) / SR) * env(n, .008, .03) * .25)(int(.07 * SR)), .11 * i) for i in range(k)]; return x
def zip_(d=.45): n = int(d * SR); t = tt(n); return bp(R.standard_normal(n), 1500, 6500) * (np.sin(2 * np.pi * (38 + 50 * t / d) * t) > 0) * env(n, .02, .06) * .5
def twang(f=150): n = int(.7 * SR); t = tt(n); return np.sin(2 * np.pi * np.cumsum(f + 260 * np.exp(-t * 9)) / SR + 2.5 * np.sin(2 * np.pi * 24 * t)) * np.exp(-t * 6) * .8
def stretch(d): n = int(d * SR); f = np.linspace(150, 520, n); return bp(np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * (R.random(n) > .45), 500, 2600) * np.linspace(.25, 1, n) * env(n, .05, .02) * .5
def pfff(d=.75): n = int(d * SR); t = tt(n); return bp(R.standard_normal(n), 700, 3600) * np.exp(-t * 4.5) * (.7 + .3 * np.sin(2 * np.pi * (34 - 22 * t / d) * t)) * env(n, .01, .2) * .8
def chuff(d, dt=.13): x = np.zeros(int(d * SR)); [place(x, bp(R.standard_normal(int(.10 * SR)), 180, 2200) * env(int(.10 * SR), .004, .07), t, .9) for t in np.arange(0, d - .12, dt)]; return x
def toot(d): return sum(reed(m, d) for m in (65, 69, 72, 74)) * .5 + bp(R.standard_normal(int(d * SR)), 900, 5000) * env(int(d * SR), .03, .2) * .12
def laugh(d, k=3): x = np.zeros(int((d + .4) * SR)); [place(x, ya(.13, f * (1 + .05 * np.sin(j)), f * .82), t0 + .17 * j, .5) for i, f in enumerate((170, 215, 260)[:k]) for t0 in (.06 * i,) for j in range(int((d - t0) / .17))]; return x[: int(d * SR)]
def roar(d=.9): n = int(d * SR); t = tt(n); f = 78 + 30 * np.sin(np.pi * t / d); return (bp(np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * (1 + .6 * R.standard_normal(n)), 120, 1900) + lp(R.standard_normal(n), 500)) * env(n, .06, .3) * .45
def rain(d): n = int(d * SR); return bp(R.standard_normal(n), 1500, 9000) * .18 * env(n, .2, .3)


INST = {"g": lambda m, d: (glock(m, .6), .26), "z": lambda m, d: (pizz(m - 12, .3), .62), "c": lambda m, d: (clar(m - 12, d), .42), "r": lambda m, d: (recorder(m, d), .36), "M": lambda m, d: (brass(m - 12, d), .42), "s": lambda m, d: (strn((m - 12, m), d), .22), "w": lambda m, d: (whis(m, d), .32),
        "v": lambda m, d: (vibe(m - 12, .9), .45), "a": lambda m, d: (reed(m - 12, d), .50), "l": lambda m, d: (string(m - 12, .6, .45, 5200), .60), "k": lambda m, d: (piano(m - 12, .8), .50), "t": lambda m, d: (brass(m - 24, d), .48)}


def song(F, CH, TU, e, L, per=8, on=(0, 4), off=(2, 6), swing=0.0, low="tuba", mid="pizz", drum="march"):
    """L = [(from, to, letters)]: b bass, p chords, d drums, h brushes, x ticks, plus the letters of INST for the tune"""
    B = {"tuba": lambda m: lp(brass(m, .2), 900), "bass": lambda m: bass(m, .24) * 1.1, "low": lambda m: string(m, .7, .55, 1700), "pizz": lambda m: pizz(m, .35) * 1.1}[low]
    C = {"pizz": lambda m: pizz(m, .16) * .30, "lute": lambda m: string(m, .3, .45, 4600) * .38, "reed": lambda m: reed(m, .12) * .30, "piano": lambda m: piano(m, .22) * .26, "pluck": lambda m: pluck(m, .2) * .34}[mid]
    D = {"march": lambda k: (kick() * .5 if k in on else snare() * .28 if k in off else snare() * .10), "tabor": lambda k: taiko(.6, 95) * .6 if k == 0 else taiko(.3, 150) * .35 if k in off else np.zeros(9), "clop": lambda k: tick() * (1.2 if k in on else .7)}[drum]
    beat = [("b", lambda b, k: [(B(CH[b][0] + (0 if k == on[0] else 7 if CH[b][0] < 38 else -5)), .85)] if k in on else []), ("p", lambda b, k: [(C(m), 1) for m in CH[b][1]] if k in off else []), ("d", lambda b, k: [(D(k), 1)]), ("h", lambda b, k: [(brush(), .4)] if k in off else []), ("x", lambda b, k: [(tick(), 1.1 if k == 0 else .6)] if k % 2 == 0 else [])]
    F.band(L, e, beat, INST, TU, swing, per)


def last(F, ms, g=.8):
    """short final chord, .8 s before the end"""
    F.P(lp(brass(ms[0], .3), 900), F.DUR - .8, g); [F.P(pizz(m, .35), F.DUR - .8, g * .6) for m in ms[1:]]; F.P(glock(ms[-1] + 24, .7), F.DUR - .8, g * .4)
