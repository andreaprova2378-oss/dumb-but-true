"""More instruments and effects on top of sound.py: from sound2 import *. Swing() plays a small swing band on a list of (from, to, letters)."""
from sound import *
R = np.random.default_rng(7)
def osc(m, d, H, vib=0.004, a=.02, r=.08): n = int(d * SR); t = tt(n); f = m2f(m); ph = 2 * np.pi * f * (t + vib / 5.5 * np.sin(2 * np.pi * 5.5 * t) / (2 * np.pi) * np.minimum(1, t * 4)); return sum(k_ * np.sin(k * ph) for k, k_ in H) * env(n, a, r)
def clar(m, d): return lp(osc(m, d, ((1, 1), (3, .42), (5, .2), (7, .08), (2, .05)), .006, .025, .06), 3800) * .5
def brass(m, d): x = osc(m, d, [(k, 1 / k ** .85) for k in range(1, 12)], .003, .03, .09); n = len(x); b = np.minimum(1, tt(n) * 14)[:]; return (lp(x, 1100) * (1 - b * .6) + lp(x, 3600) * b * .7) * .42
def whis(m, d): n = int(d * SR); t = tt(n); f = m2f(m); return (np.sin(2 * np.pi * f * t + .35 * np.sin(2 * np.pi * 5.8 * t) * np.minimum(1, t * 5)) + .05 * bp(R.standard_normal(n), f * .9, f * 1.1)) * env(n, .03, .06) * .5
def vibe(m, d=1.4): n = int(d * SR); t = tt(n); f = m2f(m); return (np.sin(2 * np.pi * f * t) * np.exp(-t * 2.4) + .3 * np.sin(2 * np.pi * 4 * f * t) * np.exp(-t * 9)) * (1 + .25 * np.sin(2 * np.pi * 5 * t)) * env(n, .003, .2) * .5
def strn(ms, d): n = int(d * SR); return sum(osc(m, d, [(k, 1 / k) for k in range(1, 9)], .006, min(.25, d / 3), min(.3, d / 3)) for m in ms) / len(ms) * .5
def skid(d=.8): n = int(d * SR); t = tt(n); return (bp(R.standard_normal(n), 900, 3200) * .5 + .4 * np.sin(2 * np.pi * np.cumsum(1250 - 420 * t / d + 60 * np.sin(2 * np.pi * 31 * t)) / SR)) * env(n, .02, .2)
def honk(f=392, d=.3): n = int(d * SR); t = tt(n); return lp(sum(np.sign(np.sin(2 * np.pi * f * k * t)) for k in (1, 1.26)), 2400) * env(n, .01, .05) * .35
def meow(): n = int(.52 * SR); t = tt(n); u = t / t[-1]; f = 560 + 330 * np.sin(np.pi * u ** .6) - 190 * u; ph = 2 * np.pi * np.cumsum(f) / SR; x = sum(np.sin(k * ph) / k ** .8 for k in range(1, 9)); return (bp(x, 700, 1500) * (1 - u) + bp(x, 1500, 3400) * np.sin(np.pi * u) + .5 * bp(x, 500, 1000) * u) * env(n, .05, .16) * .8
def purr(d): n = int(d * SR); t = tt(n); return bp(R.standard_normal(n), 90, 700) * np.abs(np.sin(2 * np.pi * 12.5 * t)) ** 1.5 * env(n, .08, .12)
def baa(f=290): n = int(.5 * SR); t = tt(n); ph = 2 * np.pi * np.cumsum(f * (1 + .05 * np.sin(2 * np.pi * 9 * t))) / SR; x = sum(np.sin(k * ph) / k ** .6 for k in range(1, 12)); return bp(x, 700, 2200) * (.6 + .4 * np.sin(2 * np.pi * 13 * t)) * env(n, .04, .12) * .5
def wail(d): n = int(d * SR); t = tt(n); f = 820 + 380 * np.sin(2 * np.pi * 1.35 * t); return lp(np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)), 2600) * env(n, .05, .4) * .3
def truck(d=.75): n = int(d * SR); t = tt(n); return lp(sum(np.sign(np.sin(2 * np.pi * f * t)) for f in (174, 220, 261)), 1500) * env(n, .02, .1) * .3
def flap(): n = int(.5 * SR); t = tt(n); return bp(R.standard_normal(n), 500, 3000) * np.abs(np.sin(2 * np.pi * 9 * t)) ** 3 * env(n, .01, .2)
def fwoom(d=.5): n = int(d * SR); return lp(R.standard_normal(n), 900) * np.sin(np.linspace(0, np.pi, n)) ** 1.5
def crick(): n = int(.5 * SR); t = tt(n); return np.sin(2 * np.pi * 4300 * t) * (np.sin(2 * np.pi * 28 * t) > .2) * ((t % .17) < .1) * env(n, .01, .05) * .3
def rattle(d): n = int(d * SR); x = np.zeros(n); [place(x, tick() * .8, k / 17, .8 if k % 2 else .5) for k in range(int(d * 17))]; return x + bp(R.standard_normal(n), 300, 900) * .05
def chalk(): n = int(.09 * SR); return bp(R.standard_normal(n), 2200, 7500) * env(n, .008, .05)
def boing(): n = int(.34 * SR); t = tt(n); return np.sin(2 * np.pi * np.cumsum(240 + 420 * np.minimum(1, t * 5) + 26 * np.sin(2 * np.pi * 17 * t)) / SR) * np.exp(-t * 8) * .7
def step(): n = int(.09 * SR); return lp(R.standard_normal(n), 1500) * np.exp(-tt(n) * 60)
def gasp(d=.55): n = int(d * SR); return bp(R.standard_normal(n), 900, 3800) * np.linspace(.1, 1, n) ** 1.6 * env(n, .1, .05)
def murmur(d, g): return crowd(d) * g
