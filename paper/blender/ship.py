"""A two-mast sailing ship, about 7 m long, bow towards +x, waterline at z = 0 (Blender z = film y). python3 paper/blender/ship.py"""
import os, sys, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from kit import *
start(); sin, pi = math.sin, math.pi
hull = mat("hull", "#7a4426", "#9a5a30", (0.6, 6, 6), 3, 0.17); band = mat("band", "#1f6f74", "#2a868a", (0.6, 6, 6), 3); gold = mat("gold", "#e0a63a", "#f2c45a", (1, 1, 1), 4); deck = mat("deck", "#c08a50", "#d8a468", (0.7, 8, 1), 3, 0.2, "y"); dark = mat("dark", "#4a2a1c", "#5e3824", (6, 6, 0.7), 4); cloth = mat("cloth", "#f3e3c0", "#fff4da", (1, 1, 1), 2.2); ropem = mat("rope", "#3a241a"); glass = mat("glass", "#ffd36a", "#ffe9a0"); red = mat("red", "#c23a34", "#d84e44", (1, 1, 1), 3); iron = mat("iron", "#2c2a34")
L0, L1 = -3.1, 3.3
beam = lambda u: 1.02 * min(1, (0.62 + 1.2 * u)) * (1 - max(0, (u - 0.52) / 0.48) ** 2.3) + 0.02
top = lambda u: 1.02 + 0.75 * max(0, 0.42 - u) ** 1.2 * 1.6 + 0.62 * max(0, u - 0.55) ** 1.6 * 1.9
X = lambda u: L0 + (L1 - L0) * u
def side(sg, a=0, b=1, out=0.0):
    def f(u, v):
        w = a + (b - a) * v; z = -0.55 + (top(u) + 0.55) * w; r = beam(u) * (0.32 + 0.68 * sin(min(1, w * 1.25) * pi / 2)) + out; return (X(u) + 0.55 * max(0, u - 0.7) * w * 1.6 - 0.25 * (1 - u) ** 6 * w, sg * r, z)
    return f
for sg in (1, -1):
    grid("hull", side(sg), 40, 12, hull); grid("wale", side(sg, 0.70, 0.80, 0.035), 40, 2, band, solid=0.05); grid("wale2", side(sg, 0.95, 1.0, 0.04), 40, 1, gold, solid=0.07); grid("wale3", side(sg, 0.45, 0.48, 0.03), 40, 1, gold, solid=0.05)
    for k in range(17): u = 0.03 + 0.93 * k / 16; p = side(sg, 1, 1)(u, 1); rod((p[0], p[1] * 0.97, p[2]), (p[0], p[1] * 0.97, p[2] + 0.3), 0.032, dark)
    rope([(lambda p: (p[0], p[1] * 0.97, p[2] + 0.32))(side(sg, 1, 1)(k / 40, 1)) for k in range(41)], 0.045, gold)
    for k in range(4): u = 0.3 + 0.13 * k; p = side(sg)(u, 0.6); box((p[0], p[1] + sg * 0.03, p[2]), (0.3, 0.07, 0.27), gold); box((p[0], p[1] + sg * 0.05, p[2]), (0.2, 0.07, 0.17), iron); rod((p[0], p[1], p[2]), (p[0], p[1] + sg * 0.28, p[2]), 0.07, iron, 0.085)
grid("transom", lambda u, v: (side(1)(0, v)[0] - 0.01, (2 * u - 1) * side(1)(0, v)[1], side(1)(0, v)[2]), 6, 10, hull)
grid("deck", lambda u, v: (X(u) + 0.12 * u, (2 * v - 1) * beam(u) * 0.97, 0.78 + 0.0 * u), 30, 6, deck)
# stern cabin with lit windows, poop deck, wheel
box((-2.35, 0, 1.25), (1.3, 1.45, 1.0), hull); box((-2.35, 0, 1.79), (1.5, 1.7, 0.1), gold); box((-2.35, 0, 1.85), (1.42, 1.62, 0.06), deck); box((-1.685, 0, 1.13), (0.05, 0.44, 0.72), dark); box((-1.67, 0, 1.13), (0.05, 0.34, 0.62), red); rod((-1.64, 0.1, 1.12), (-1.6, 0.1, 1.12), 0.03, gold)
for y in (-0.5, 0.5): box((-1.68, y, 1.32), (0.05, 0.32, 0.34), gold); box((-1.665, y, 1.32), (0.05, 0.24, 0.26), glass); box((-1.65, y, 1.32), (0.05, 0.03, 0.26), dark)
for y in (-0.45, 0, 0.45): box((-3.36, y, 1.15), (0.08, 0.34, 0.4), gold); box((-3.39, y, 1.15), (0.06, 0.26, 0.31), glass); box((-3.41, y, 1.15), (0.05, 0.03, 0.31), dark)
for sg in (1, -1): [rod((-3.0 + 0.26 * k, sg * 0.76, 1.88), (-3.0 + 0.26 * k, sg * 0.76, 2.16), 0.025, dark) for k in range(6)]; rod((-3.06, sg * 0.76, 2.18), (-1.66, sg * 0.76, 2.18), 0.04, gold)
W = Ve((-1.95, 0, 2.2)); rod((-1.95, 0, 1.85), W, 0.05, dark); rope([W + Ve((0, 0.2 * math.cos(a * pi / 8), 0.2 * sin(a * pi / 8))) for a in range(17)], 0.025, dark); [rod(W, W + Ve((0, 0.28 * math.cos(a * pi / 4), 0.28 * sin(a * pi / 4))), 0.014, gold) for a in range(8)]
rod((-3.3, 0, 1.9), (-3.42, 0, 2.5), 0.03, dark); box((-3.42, 0, 2.6), (0.16, 0.16, 0.24), glass); box((-3.42, 0, 2.75), (0.22, 0.22, 0.05), dark)
# masts, yards, full sails (wind from the stern), stays, ratlines
def sail(x, z, w0, w1, h, bulge):
    grid("sail", lambda u, v: (x + 0.1 + bulge * sin(pi * (0.12 + 0.88 * v)) ** 0.8 * (1 - 0.55 * (2 * u - 1) ** 2), (2 * u - 1) * (w0 + (w1 - w0) * v) / 2 * (1 - 0.05 * sin(pi * v)), z - h * v + 0.14 * v * (1 - (2 * u - 1) ** 2)), 16, 12, cloth, solid=0.03)
    for k in range(1, 6): u = k / 6; rope([(x + 0.125 + bulge * sin(pi * (0.12 + 0.88 * v / 10)) ** 0.8 * (1 - 0.55 * (2 * u - 1) ** 2), (2 * u - 1) * (w0 + (w1 - w0) * v / 10) / 2 * (1 - 0.05 * sin(pi * v / 10)), z - h * v / 10 + 0.014 * v * (1 - (2 * u - 1) ** 2)) for v in range(11)], 0.006, dark)
    rod((x + 0.06, -w0 / 2 - 0.15, z + 0.04), (x + 0.06, 0, z + 0.04), 0.03, dark, 0.055); rod((x + 0.06, w0 / 2 + 0.15, z + 0.04), (x + 0.06, 0, z + 0.04), 0.03, dark, 0.055)
for x, h in ((-0.75, 5.5), (1.35, 5.1)):
    rod((x, 0, 0.5), (x - 0.12, 0, h), 0.1, dark, 0.05); rod((x - 0.05, 0, h * 0.62), (x - 0.05, 0, h * 0.62 + 0.09), 0.26, gold, 0.34); sail(x, h * 0.62 - 0.15, 1.9, 2.5, h * 0.33, 0.5); sail(x - 0.05, h - 0.35, 1.3, 1.8, h * 0.29, 0.38)
    for sg in (1, -1):
        A = [Ve((x - 0.35 + 0.3 * k, sg * 1.0, 1.15)) for k in range(4)]; T = Ve((x - 0.05, sg * 0.1, h * 0.62)); [rope([a, T], 0.012, ropem) for a in A]
        for r in range(1, 9): rope([a.lerp(T, r / 10) for a in A], 0.008, ropem)
    grid("flag", lambda u, v, x=x, h=h: (x - 0.12 + 0.75 * u, 0.09 * sin(u * 7) * u, h + 0.02 + (0.36 - 0.36 * v) * (1 - 0.75 * u) - 0.06 * u + 0.14 * u), 12, 3, red, solid=0.012); rod((x - 0.12, 0, h), (x - 0.12, 0, h + 0.42), 0.018, dark)
rod((2.9, 0, 1.45), (4.5, 0, 2.25), 0.08, dark, 0.04); rope([(4.4, 0, 2.2), (1.25, 0, 4.9)], 0.012, ropem); rope([(1.23, 0, 5.0), (-0.85, 0, 5.4)], 0.012, ropem); rope([(-0.87, 0, 5.4), (-3.0, 0, 2.2)], 0.012, ropem)
mesh("jib", [(4.2, 0.02, 2.2), (2.1, 0.3, 1.9), (1.55, 0.02, 4.4), (3.0, 0.28, 2.1), (2.8, 0.22, 3.2), (1.75, 0.26, 3.1)], [(0, 3, 4), (3, 1, 5), (3, 5, 4), (4, 5, 2)], cloth, solid=0.025)
# things on deck
for x, y in ((0.35, 0.55), (0.62, 0.3), (0.3, -0.6)): rod((x, y, 0.78), (x, y, 1.0), 0.15, dark, 0.18, 14); rod((x, y, 1.0), (x, y, 1.22), 0.18, dark, 0.15, 14); [rod((x, y, z), (x, y, z + 0.04), 0.185, iron, n=14) for z in (0.86, 1.1)]
box((2.2, 0.25, 0.95), (0.42, 0.42, 0.36), deck, (0, 0, 0.3)); box((2.35, -0.25, 0.9), (0.34, 0.34, 0.26), hull, (0, 0, -0.2)); box((0.35, 0, 0.82), (0.7, 0.6, 0.1), dark)
bake(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "models", "ship"))
