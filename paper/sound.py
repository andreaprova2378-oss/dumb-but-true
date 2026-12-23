"""Sound library for the shorts: synthesized instruments + effects, ducked mix at about -14 LUFS. Use: from sound import *"""
import json, os, subprocess
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt, firwin2, fftconvolve
SR = 48000
rng = np.random.default_rng(1996)
def tt(n): return np.arange(n) / SR
def env(n, a=0.005, r=0.2):
    e = np.ones(n); na, nr = min(n, max(1, int(a * SR))), min(n, max(1, int(r * SR)))
    e[:na] = np.linspace(0, 1, na); e[-nr:] *= np.linspace(1, 0, nr); return e
def place(buf, x, t0, g=1.0):
    i = int(t0 * SR); j = min(len(buf), i + len(x))
    if i < len(buf): buf[i:j] += g * x[: j - i]
def lp(x, f): return sosfilt(butter(2, f, "low", fs=SR, output="sos"), x)
def hp(x, f): return sosfilt(butter(2, f, "high", fs=SR, output="sos"), x)
def bp(x, a, b): return sosfilt(butter(2, [a, b], "band", fs=SR, output="sos"), x)
def m2f(m): return 440 * 2 ** ((m - 69) / 12)

# ---------------- instruments ----------------
def pluck(m, d=0.35, bright=1.0):
    n = int(d * SR); t = tt(n); f = m2f(m)
    x = sum(np.sin(2 * np.pi * f * k * t) * (0.6 ** (k - 1)) * bright ** (k - 1) for k in range(1, 6))
    return x * np.exp(-t * 9) * env(n, 0.002, 0.05)
def glock(m, d=0.6):
    n = int(d * SR); t = tt(n); f = m2f(m)
    x = np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t * 12)
    return x * np.exp(-t * 5) * env(n, 0.001, 0.05)
def bass(m, d=0.3):
    n = int(d * SR); t = tt(n); f = m2f(m)
    x = np.sin(2 * np.pi * f * t) + 0.3 * np.sin(4 * np.pi * f * t)
    return x * np.exp(-t * 4) * env(n, 0.004, 0.06)
def pad(ms, d):
    n = int(d * SR); t = tt(n)
    x = sum(np.sin(2 * np.pi * m2f(m) * t + np.sin(2 * np.pi * 0.3 * t + i)) for i, m in enumerate(ms))
    return lp(x, 1800) * env(n, 0.4, 0.6) / len(ms)
def kick():
    n = int(0.25 * SR); t = tt(n); f = 120 * np.exp(-t * 30) + 45
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 14)
def snare():
    n = int(0.18 * SR); t = tt(n)
    return (bp(rng.standard_normal(n), 900, 6000) * 0.8 + 0.3 * np.sin(2 * np.pi * 190 * t)) * np.exp(-t * 22)
def hat():
    n = int(0.05 * SR); t = tt(n); return hp(rng.standard_normal(n), 7000) * np.exp(-t * 80)

def whoosh(d=0.6, f0=400, f1=3000):
    n = int(d * SR); x = rng.standard_normal(n); out = np.zeros(n); seg = n // 16
    for k in range(16):
        f = f0 + (f1 - f0) * (k / 15); s = slice(k * seg, (k + 1) * seg); out[s] = bp(x, f * 0.7, min(f * 1.4, 20000))[s]
    return out * np.sin(np.linspace(0, np.pi, n)) ** 2
def pop():
    n = int(0.12 * SR); t = tt(n); f = 600 + 900 * np.exp(-t * 40)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 30)
def beep(f=1250, d=0.12):
    n = int(d * SR); t = tt(n); return np.sign(np.sin(2 * np.pi * f * t)) * 0.5 * env(n, 0.003, 0.01)
def spindown(d=2.2):
    n = int(d * SR); t = tt(n); f = 900 * np.exp(-t * 1.4) + 60
    tone = np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.3 * np.sin(2 * np.pi * np.cumsum(f * 2.01) / SR)
    roar = lp(rng.standard_normal(n), 1500) * np.exp(-t * 2.2)
    return (0.5 * tone + roar) * np.exp(-t * 1.1)
def thump():
    n = int(0.5 * SR); t = tt(n); f = 70 * np.exp(-t * 6) + 35
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 7) + 0.4 * lp(rng.standard_normal(n), 400) * np.exp(-t * 10)
def scrape(d):
    n = int(d * SR); t = tt(n)
    x = bp(rng.standard_normal(n), 1800, 7000) * (0.6 + 0.4 * np.sin(2 * np.pi * 13 * t) ** 2)
    return x * env(n, 0.02, 0.6) * np.linspace(1, 0.3, n)
def crowd(d):
    n = int(d * SR); x = bp(rng.standard_normal(n), 300, 3000)
    for k in range(8): x += 0.3 * np.sin(2 * np.pi * (220 + 40 * k) * tt(n) * (1 + 0.02 * np.sin(tt(n) * 3 + k)))
    return x * env(n, 0.25, 0.4)
def tick():
    n = int(0.25 * SR); t = tt(n); return (glock(84, 0.25)[:n] + 0.7 * glock(88, 0.25)[:n])

def splash():
    n = int(0.6 * SR); t = tt(n); return lp(rng.standard_normal(n), 2500) * np.exp(-t * 7) + 0.5 * np.sin(2 * np.pi * np.cumsum(500 + 900 * np.exp(-t * 20)) / SR) * np.exp(-t * 18)
def buzz():
    n = int(0.3 * SR); t = tt(n); return np.sign(np.sin(2 * np.pi * 140 * t)) * 0.4 * env(n, 0.005, 0.05)
def bubbles(d):
    out = np.zeros(int(d * SR))
    for k in range(int(d * 9)): place(out, pop() * 0.5, rng.uniform(0, d - 0.15), 0.6)
    return out
def sea(d, storm=0.0):
    n = int(d * SR); t = tt(n); x = lp(rng.standard_normal(n), 600 + 900 * storm)
    return x * (0.6 + 0.4 * np.sin(2 * np.pi * 0.25 * t)) * env(n, 0.3, 0.3)
def hiss(d):
    n = int(d * SR); return hp(rng.standard_normal(n), 3000) * env(n, 0.05, 0.3)
def thunder():
    n = int(1.6 * SR); t = tt(n); return lp(rng.standard_normal(n), 300) * np.exp(-t * 2.2) * 1.5
def bang():
    n = int(0.9 * SR); t = tt(n)
    return np.tanh(3 * (lp(rng.standard_normal(n), 3000) * np.exp(-t * 9) + 0.8 * np.sin(2 * np.pi * np.cumsum(90 * np.exp(-t * 8) + 40) / SR) * np.exp(-t * 6)))
def ding():
    return glock(88, 0.8) + 0.6 * glock(95, 0.8)
def horn(d=1.4):
    n = int(d * SR); t = tt(n); x = sum(np.sin(2 * np.pi * f * t) * a for f, a in [(98, 1), (196, 0.5), (147, 0.4)])
    return lp(x, 900) * env(n, 0.15, 0.4)
def snare_roll(d):
    out = np.zeros(int(d * SR))
    for k in range(int(d / 0.25)): place(out, snare(), k * 0.25, 0.6 if k % 4 == 0 else 0.35)
    return out
def oink():
    n = int(0.35 * SR); t = tt(n); f = 260 + 120 * np.sin(np.pi * t / 0.35)
    x = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * 0.5 + bp(rng.standard_normal(n), 300, 1500) * 0.6
    return lp(x, 1800) * env(n, 0.01, 0.1)
def chomp():
    n = int(0.1 * SR); t = tt(n); return bp(rng.standard_normal(n), 400, 2500) * np.exp(-t * 40)
def growl(d=0.6):
    n = int(d * SR); t = tt(n); f = 90 + 30 * np.sin(2 * np.pi * 3 * t)
    x = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * 0.4 + lp(rng.standard_normal(n), 600)
    return lp(x, 900) * env(n, 0.05, 0.2)
def boom(d=1.2):
    n = int(d * SR); t = tt(n); return lp(rng.standard_normal(n), 250) * np.exp(-t * 3) * 1.4
def stamp():
    n = int(0.15 * SR); t = tt(n); return lp(rng.standard_normal(n), 1500) * np.exp(-t * 35)
def gag_snd(d=0.35):
    n = int(d * SR); t = tt(n); f = 180 + 60 * np.sin(2 * np.pi * 9 * t)
    return lp(np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * 0.4 + bp(rng.standard_normal(n), 300, 1800), 1600) * env(n, 0.02, 0.1)
def flush(d=1.6):
    n = int(d * SR); t = tt(n); x = bp(rng.standard_normal(n), 300, 2500) * (0.5 + 0.5 * np.sin(2 * np.pi * 3 * t) ** 2)
    return x * env(n, 0.05, 0.6) * np.linspace(1, 0.2, n)
def flies(d):
    n = int(d * SR); t = tt(n); return np.sign(np.sin(2 * np.pi * (230 + 30 * np.sin(2 * np.pi * 7 * t)) * t)) * 0.3 * env(n, 0.1, 0.3)
def squeak():
    n = int(0.12 * SR); t = tt(n); f = 2400 + 900 * np.sin(np.pi * t / 0.12)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.005, 0.04)
def snip():
    n = int(0.08 * SR); t = tt(n); return hp(rng.standard_normal(n), 4000) * np.exp(-t * 60)
def jet(d=2.0):
    n = int(d * SR); t = tt(n); roar = bp(rng.standard_normal(n), 300, 5000) * env(n, 0.3, 0.6)
    return roar + 0.3 * np.sin(2 * np.pi * np.cumsum(900 - 300 * t / d) / SR) * env(n, 0.3, 0.6)

def koto(m, d=1.1):
    """plucked string (Karplus-Strong), soft attack"""
    n, p = int(d * SR), int(SR / m2f(m)); b = lp(rng.uniform(-1, 1, p), 5000); x = np.zeros(n + p); x[:p] = b
    for i in range(p, n + p, p): j = min(i + p, n + p); s = x[i - p: j - p]; x[i:j] = 0.985 * 0.5 * (s + np.roll(x[i - p: i], 1)[: j - i])
    x = x[:n]; return x / (np.max(np.abs(x)) + 1e-9) * env(n, 0.002, 0.3)
def taiko(g=1.0, f=62):
    n = int(0.9 * SR); t = tt(n); return g * (np.sin(2 * np.pi * np.cumsum(f + 60 * np.exp(-t * 28)) / SR) * np.exp(-t * 5) + 0.35 * lp(rng.standard_normal(n), 900) * np.exp(-t * 30))
def flute(m, d, g=1.0):
    n = int(d * SR); t = tt(n); f = m2f(m) * (1 + 0.006 * np.sin(2 * np.pi * 5 * t) * np.clip(t * 2, 0, 1)); ph = 2 * np.pi * np.cumsum(f) / SR
    return g * (np.sin(ph) + 0.18 * np.sin(2 * ph) + 0.03 * bp(rng.standard_normal(n), 1500, 5000)) * env(n, 0.09, min(0.35, d / 2))
def rumble(d):
    n = int(d * SR); return lp(rng.standard_normal(n), 160) * env(n, d * 0.5, d * 0.3) * 5
def crash(d=2.6):
    n = int(d * SR); t = tt(n); return (bp(rng.standard_normal(n), 120, 7000) * np.exp(-t * 1.7) + 1.6 * lp(rng.standard_normal(n), 220) * np.exp(-t * 2.4)) * env(n, 0.01, 0.8)
def paper_rip(d=0.24):
    n = int(d * SR); t = tt(n); return hp(rng.standard_normal(n), 1800) * (0.35 + 0.65 * (rng.random(n // 240 + 1).repeat(240)[:n])) * env(n, 0.02, 0.09)
def gull():
    n = int(0.32 * SR); t = tt(n); f = 1500 - 700 * t / 0.32 + 120 * np.sin(2 * np.pi * 22 * t); return lp(np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)), 3500) * env(n, 0.03, 0.14)

def pizz(m, d=0.3): n = int(d * SR); t = tt(n); f = m2f(m); return (np.sin(2 * np.pi * f * t) + 0.4 * np.sin(4 * np.pi * f * t)) * np.exp(-t * 14) * env(n, 0.002, 0.05)
def wind(d, g=1.0): n = int(d * SR); x = bp(rng.standard_normal(n), 300, 1600); return x * (0.6 + 0.4 * np.sin(2 * np.pi * 0.7 * tt(n))) * env(n, min(0.2, d / 4), min(0.3, d / 3)) * g
def chimes(fs, step, k, d): out = np.zeros(int(d * SR)); [place(out, np.sin(2 * np.pi * f * tt(int(0.3 * SR))) * np.exp(-tt(int(0.3 * SR)) * k), step * i, 0.35) for i, f in enumerate(fs)]; return out
def coins(): return chimes([2637, 3520, 2960, 3951, 3136, 4186], 0.055, 22, 0.7)
def sparkle(): return chimes([1568, 2093, 2637, 3136, 4186], 0.06, 10, 0.7)
# ---------------- our fixed theme (23/12): plucked strings, upright bass, soft piano, brushes; D minor, sly walk. Same tune in every video, only tempo and colour change ----------------
def string(m, d=0.7, damp=0.5, bright=5000):
    """plucked string (Karplus-Strong): real wood-and-gut sound instead of sine beeps"""
    n = int(d * SR); p = max(2, int(round(SR / m2f(m)))); a = np.zeros(p + 1); a[0] = 1; a[p - 1] = a[p] = -0.5 * (0.988 + 0.011 * (1 - damp)); x = np.zeros(n); x[:p] = np.random.default_rng(m).uniform(-1, 1, p); from scipy.signal import lfilter
    y = lfilter([1], a, lp(x, bright)); return y / (np.max(np.abs(y)) + 1e-9) * env(n, 0.001, min(0.12, d / 3))
def piano(m, d=1.2):
    n = int(d * SR); t = tt(n); f = m2f(m); return sum(np.sin(2 * np.pi * f * k * (1 + 0.0004 * k * k) * t) * 0.55 ** (k - 1) * np.exp(-t * (2.2 + 1.1 * k)) for k in range(1, 7)) * env(n, 0.003, 0.1) * 0.6
def brush(g=1.0): n = int(0.16 * SR); return bp(rng.standard_normal(n), 2500, 9000) * env(n, 0.03, 0.11) * 0.35 * g
TUNE = ((0, 62), (0.67, 65), (1, 69), (2, 68), (2.67, 69), (3, 65), (4, 67), (4.67, 64), (5, 60), (6, 61), (7, 62), (8, 62), (8.67, 65), (9, 69), (10, 72), (10.67, 70), (11, 69), (12, 67), (12.67, 65), (13, 64), (14, 61), (15, 62)) # (beat, midi) in 16 beats, swung
WALK = (38, 45, 41, 44, 36, 43, 40, 37, 38, 45, 46, 45, 43, 40, 45, 37)
def theme(total, bpm=112, stops=(), low=(), up=0):
    """bed for a whole film. stops = [(t0, t1)]: total silence (the reveal, ONE per film); low = [(t0, t1)]: bass and brushes only (danger, night)"""
    out = np.zeros(int(total * SR)); q = 60 / bpm; inn = lambda t, L: any(a <= t < b for a, b in L)
    for k in range(int(total / q)):
        t = k * q
        if inn(t, stops): continue
        place(out, string(WALK[k % 16] + up, 0.62, 0.6, 1400), t, 0.95); place(out, brush(), t, 0.5 if k % 2 else 0.22); place(out, brush(0.6), t + 0.67 * q, 0.3)
        if k % 2 and not inn(t, low): root = WALK[k % 16 - 1] + up; [place(out, piano(n, 0.5), t, 0.2) for n in ((62, 65, 69) if root % 12 in (2, 5, 9, 10) else (61, 64, 67) if root % 12 in (1, 4, 7) else (60, 64, 67))]
    for bar in range(int(total / (16 * q)) + 1):
        for b, m in TUNE:
            t = (bar * 16 + b) * q
            if t < total - 0.1 and not inn(t, stops) and not inn(t, low): place(out, string(m + up + (12 if bar % 2 else 0), 0.55, 0.35, 5200), t, 0.55); bar % 2 and place(out, piano(m + up, 0.7), t, 0.22)
    for a, b in stops: i, j = int(a * SR), min(len(out), int(b * SR)); f = min(int(0.05 * SR), i); out[i - f: i] *= np.linspace(1, 0, f); out[i:j] = 0
    return out
# Target curve of a CLEAR voice (dB, relative to the mean of 1-4 kHz), median of the loud moments of 6 Ricks films, 23/12. Our Sebastian had +8.5 dB at 700 Hz (voice in a box: "ovattato") and +10 at 11 kHz (hiss)
CURVE = ((125, 22.8), (180, 25.5), (250, 22.8), (350, 19.8), (500, 16.7), (700, 10), (1000, 6.5), (1400, 2.3), (2000, -0.4), (2800, -3.5), (4000, -5.1), (5600, -5.4), (8000, -7.4), (11000, -9.4), (14000, -14.7))
def spectrum(v):
    """level per band of the loud 35% of the frames, relative to 1-4 kHz"""
    from scipy.signal import welch
    h = SR // 25; F = v[: len(v) // h * h].reshape(-1, h); r = (F ** 2).mean(1); f, P_ = welch(F[r > np.percentile(r, 65)].ravel(), SR, nperseg=8192)
    b = np.array([10 * np.log10(P_[(f >= c / 1.19) & (f < c * 1.19)].mean() + 1e-20) for c, _ in CURVE]); return b - b[6:11].mean()
def clear(v):
    """measure this voice, bring it to CURVE. Lows are hardly raised (the rest of Rick's lows is music), harsh highs only lowered a little"""
    pts = np.zeros(len(CURVE)); T = np.array([d for _, d in CURVE]); C = [c for c, _ in CURVE]; top = np.array([2 if c <= 250 else 3 if c <= 1400 else 5 for c in C]); low = np.array([-10 if 350 <= c <= 1000 else -7 for c in C])
    for _ in range(3): x = eq(v, [(0, -12), (70, -6)] + list(zip(C, pts)) + [(20000, pts[-1]), (24000, 0)]) if pts.any() else v; pts = np.clip(pts + 0.8 * (T - spectrum(x)), low, top)
    print("voice EQ:", " ".join(f"{c}:{p:+.1f}" for c, p in zip(C, pts))); return eq(v, [(0, -12), (70, -6)] + list(zip(C, pts)) + [(20000, pts[-1]), (24000, 0)])
AIR = ((3000, 5000, -14.2), (5000, 8000, -12.8), (8000, 12000, -13.6), (12000, 15500, -18.2)) # peaks of the "s" sounds in 5 Rick films, dB under the voice (music does not reach them)
def esses(v):
    h = SR // 50; r = lambda x: np.sqrt((x[: len(x) // h * h].reshape(-1, h) ** 2).mean(1)); ref = np.percentile(r(v), 90)
    return np.array([20 * np.log10(np.percentile(r(hp(v, a) - hp(v, b)), 95) / ref + 1e-9) for a, b, _ in AIR])
def air(v):
    """ElevenLabs voices arrive dark above 5 kHz (the "muffled" sound Andrea hears): lift the "s" to Rick's level. At most +10 dB: the file is a 128k mp3, more would lift its noise"""
    g = np.zeros(4); C = [np.sqrt(a * b) for a, b, _ in AIR]; T = np.array([t for *_, t in AIR]); f = lambda: eq(v, [(0, 0), (2500, 0)] + list(zip(C, g)) + [(16000, g[-1]), (24000, 0)])
    for _ in range(5): g = np.clip(g + 0.8 * (T - esses(f())), -4, 10)
    print("voice air:", " ".join(f"{c / 1000:.1f}k:{x:+.1f}" for c, x in zip(C, g))); return f()
def eq(x, pts):
    """linear-phase EQ through (Hz, dB) points"""
    pts = pts if pts[0][0] == 0 else [(0, pts[0][1])] + list(pts); f = np.linspace(0, SR / 2, 2001); g = np.interp(np.log(f + 20), [np.log(a + 20) for a, _ in pts], [b for _, b in pts]); h = firwin2(4001, f, 10 ** (g / 20), fs=SR); return fftconvolve(x, h, mode="same")
def master(root, music, sfx, music_db=-4.0, out="mix.wav", voice_eq=True, width=0.35):
    """voice (EQ) + ducked music (slightly wide) + effects -> root/audio/<out>, stereo, loudness to -14 LUFS, true peak -1.2. No compressor on the sum: with loud music it made the voice sound dirty (Andrea, 22/12)"""
    N = len(music); sr, v = wavfile.read(os.path.join(root, "voice", "voice.wav")); v = v.astype(np.float64) / 32768; voice = np.zeros(N); voice[: min(N, len(v))] = v[:N]
    if voice_eq: voice = air(clear(voice))
    duck = np.zeros(N)
    for w in json.load(open(os.path.join(root, "voice", "words.json"))): duck[int(w["start"] * SR): int((w["end"] + 0.12) * SR)] = 1
    k = int(0.1 * SR); duck = np.convolve(duck, np.ones(k) / k, mode="same"); rms = lambda x: np.sqrt(np.mean(x[np.abs(x) > 1e-4] ** 2) + 1e-12) if (np.abs(x) > 1e-4).any() else 1.0
    music = hp(music, 60); music = (music - 0.35 * bp(music, 300, 700)) * 0.18 / rms(music); sfx = sfx * 0.2 / max(rms(sfx), 1e-6)
    bed = music * 10 ** (music_db / 20) * 0.5 * (1 - 0.5 * duck) + sfx * 0.6 * (1 - 0.25 * duck); d = int(0.011 * SR); side = hp(np.concatenate([np.zeros(d), bed[:-d]]), 300) * width # the voice stays in the middle; summed to mono the side cancels
    x = (voice / rms(voice) * 0.25 + bed)[:, None] + np.stack([side, -side], 1); x *= 0.95 / np.max(np.abs(x))
    d = os.path.join(root, "audio"); os.makedirs(d, exist_ok=True); raw = os.path.join(d, "mix_raw.wav"); wavfile.write(raw, SR, (x * 32767).astype(np.int16))
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", raw, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    I = float(r.rsplit("I:", 1)[1].split("LUFS")[0]); subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-af", f"volume={-13.8 - I}dB,aresample=192000,alimiter=limit=0.82:attack=2:release=80:level=false", "-ar", "48000", os.path.join(d, out)], check=True)
if __name__ == "__main__": # self-check: right length, no clipping to NaN, silent stop
    x = theme(12, stops=[(5, 6)]); assert len(x) == 12 * SR and np.isfinite(x).all() and np.abs(x[int(5.05 * SR): int(5.95 * SR)]).max() == 0 and np.abs(x[: SR]).max() > 0.2; print("theme ok")
