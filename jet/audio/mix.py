"""Soda Jet short sound: original synthesized score + SFX, ducked under the voice, mastered to about -14 LUFS.
usage: python mix.py  (reads ../voice/voice.wav + words.json, writes mix.wav next to this file)"""
import json, os, subprocess
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt

SR = 48000
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DUR = 1660 / 30
N = int(DUR * SR)
rng = np.random.default_rng(1996)

def tt(n): return np.arange(n) / SR
def env(n, a=0.005, r=0.2):
    e = np.ones(n); na, nr = max(1, int(a * SR)), max(1, int(r * SR))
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

# ---------------- score: sections by story time ----------------
music = np.zeros(N)
BPM = 116; beat = 60 / BPM
PROG_BRIGHT = [(48, [60, 64, 67]), (45, [57, 60, 64]), (41, [57, 60, 65]), (43, [59, 62, 67])]   # C Am F G
PROG_TENSE = [(45, [57, 60, 64]), (44, [56, 59, 64]), (41, [57, 60, 65]), (40, [56, 59, 64])]    # Am E/G# F E
MEL = [72, 74, 76, 79, 76, 74, 72, 67]
def section(t0, t1, prog, mode):
    t = t0; bar = 0
    while t < t1:
        root, ch = prog[bar % len(prog)]
        place(music, pad([m + 12 for m in ch], 4 * beat + 0.3), t, 0.18 if mode != "tense" else 0.26)
        for b in range(4):
            tb = t + b * beat
            if tb >= t1: break
            if mode in ("bright", "hope"):
                place(music, bass(root if b % 2 == 0 else root + 7, beat * 0.9), tb, 0.55)
                place(music, pluck(ch[b % 3] + 12), tb + beat / 2, 0.22)
                place(music, hat(), tb + beat / 2, 0.12)
                if b % 2 == 0: place(music, kick(), tb, 0.5)
                else: place(music, snare(), tb, 0.25)
                if mode == "hope" or bar % 2 == 1: place(music, glock(MEL[(bar * 4 + b) % 8]), tb, 0.16)
            elif mode == "tense":
                place(music, bass(root - 12, beat * 1.8), tb, 0.6 if b % 2 == 0 else 0)
                place(music, pluck(ch[(b * 2) % 3] + 12, 0.25, 0.6), tb + beat * 0.75, 0.15)
                place(music, hat(), tb, 0.08)
            elif mode == "light":
                place(music, pluck(ch[b % 3] + 12, 0.4), tb, 0.2)
                place(music, pluck(ch[(b + 1) % 3] + 24, 0.3), tb + beat / 2, 0.12)
                if b == 0: place(music, bass(root, beat * 2), tb, 0.45)
        t += 4 * beat; bar += 1

section(0.0, 5.2, PROG_BRIGHT, "bright")
section(5.2, 16.8, PROG_BRIGHT, "hope")
section(16.8, 20.5, PROG_BRIGHT, "light")
section(20.5, 32.3, PROG_TENSE, "light")
section(32.3, 37.65, PROG_BRIGHT, "bright")
section(37.65, 42.3, PROG_TENSE, "tense")
section(42.3, 47.4, PROG_TENSE, "tense")
section(47.4, DUR, PROG_BRIGHT, "light")
place(music, pad([60, 64, 67, 72], 3.0), 53.2, 0.35)
# ---------------- SFX ----------------
sfx = np.zeros(N)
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

T_SHOT = 13.8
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
for t0 in [5.2, 16.8, 20.5, 26.3, 32.3, 36.2, 37.65, 42.3, 47.4]: place(sfx, whoosh(0.35, 400, 4500), t0 - 0.15, 0.55)
for t0 in [1.9, 7.9, 10.2, 15.4, 25.1, 28.1, 30.5, 36.4, 38.9, 42.8, 45.1, 50.5, 53.3]: place(sfx, pop(), t0, 0.45)
place(sfx, ding(), 7.2, 0.25); place(sfx, ding(), 9.4, 0.25)
place(sfx, jet(2.2), 11.2, 0.6); place(sfx, thump(), 13.1, 0.6)
place(sfx, crowd(2.5), 17.4, 0.35)
for k in range(12): place(sfx, tick(), 18.4 + k * 0.15, 0.12)
place(sfx, ding(), 24.3, 0.3)
for k in range(6): place(sfx, tick(), 28.0 + k * 0.1, 0.15)
place(sfx, whoosh(0.5, 800, 3000), 37.7, 0.4); place(sfx, stamp(), 38.7, 0.5)
place(sfx, crowd(1.8), 40.6, 0.3)
place(sfx, bang(), 44.2, 0.6)
place(sfx, buzz(), 50.3, 0.35)
place(sfx, glock(96, 1.2), 53.3, 0.25); place(sfx, spindown(1.6), 53.6, 0.25)

# ---------------- voice, duck, mix ----------------
sr, v = wavfile.read(os.path.join(ROOT, "voice", "voice.wav"))
v = v.astype(np.float64) / 32768.0
voice = np.zeros(N); voice[: min(N, len(v))] = v[:N]
words = json.load(open(os.path.join(ROOT, "voice", "words.json")))
duck = np.zeros(N)
for w in words: duck[int(w["start"] * SR): int((w["end"] + 0.15) * SR)] = 1
k = int(0.12 * SR); duck = np.convolve(duck, np.ones(k) / k, mode="same")
mus_g = 10 ** (-3 / 20) * (1 - 0.35 * duck)  # music dips ~3.7 dB under speech

def rms(x): return np.sqrt(np.mean(x[np.abs(x) > 1e-4] ** 2) + 1e-12)
music = hp(music, 140); music = music - 0.35 * bp(music, 250, 600); music *= 0.18 / rms(music)  # clear room for the voice
sfx *= 0.2 / max(rms(sfx), 1e-6)
mix = voice / rms(voice) * 0.25 + music * mus_g * 0.55 + sfx * 0.6
mix *= 0.95 / np.max(np.abs(mix))
tmp = os.path.join(HERE, "mix_raw.wav")
wavfile.write(tmp, SR, (mix * 32767).astype(np.int16))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-af", "loudnorm=I=-14:LRA=7:TP=-1.0", "-ar", "48000", os.path.join(HERE, "mix.wav")], check=True)
# one-pass loudnorm lands ~1 dB low on this mix: lift and brick-limit at -1 dBTP to reach about -14 LUFS
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(HERE, "mix.wav"), "-af", "volume=1.1dB,alimiter=limit=0.891:level=false", "-ar", "48000", os.path.join(HERE, "mix14.wav")], check=True)
print("mix.wav / mix14.wav", DUR, "s")
