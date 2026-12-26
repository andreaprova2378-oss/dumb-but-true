"""Test film "sawbridge": a gorge along z (|x| < 6.4) with a beam bridge along x (deck top y 0), village on -x, tax hill on +x (crest x 40). H() is copied in videos/sawbridge.js for the grass.
sb_land, sb_deck, sb_saw, sb_pig (nose to -x, wheels apart), sb_wheel, sb_sails, sb_loaf. python3 sawbridge.py [name...]"""
import sys, random, math; from geo import *; from kitp import wb, lite, crate, barrel; from smooth import ell, tube, sl
import os; _a, sys.argv = sys.argv, ["letter.py", "-"]; _s = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "letter.py")).read().split("\nM = dict(")[0]; _g = {"__file__": __file__}; exec(_s, _g); sys.argv = _a; tree, pfence, window, house = (_g[k] for k in ("tree", "pfence", "window", "house"))
R = random.Random(11); PI = math.pi; sm = lambda x: (lambda t: t * t * (3 - 2 * t))(min(1, max(0, x)))
edge = lambda z: 6.4 + 1.5 * (1 - math.exp(-(z / 3) ** 2)) * (.55 + .45 * math.sin(z * .55 + 1))
def H(x, z):
    if x < 0: return .10 * math.sin(x * .7) * math.sin(z * .6) * sm((abs(z) - 1.2) / 2) * sm((-x - 7) / 3)
    return 9 * sm((x - 9) / 31) - 7 * sm((x - 40) / 22) + (.18 * math.sin(x * .6) * math.sin(z * .5) + .02 * abs(z)) * sm((abs(z) - 1.4) / 2) * sm((x - 8) / 4)
road = lambda x, z: abs(z) < 1.25 + .18 * math.sin(x * 1.3)
def ground(g, s, X, Z):
    for a, b in zip(X, X[1:]):
        for c, d in zip(Z, Z[1:]):
            q = [(edge(k) if u == X[0] else u) * s for u, k in ((a, d), (b, d), (b, c), (a, c))]; z4 = (d, d, c, c); P = [(q[i], H(q[i], z4[i]), z4[i]) for i in range(4)]; P = P if s > 0 else P[::-1]
            m = sum(p[0] for p in P) / 4; n = (c + d) / 2; r = road(m, n)
            g.poly("gravel" if r else "leaf", P, lite("#d2a468", .10 * R.random()) if r else lite(["#8fbf4a", "#7fb346", "#9cc750", "#87b84c"][R.randrange(4)], .06 * R.random()), tile=2.2)
def land():
    g = Geo(); Z = [-90, -60, -42, -30, -22, -16, -12, -9.5, -8, -6.8, -5.6, -4.6, -3.7, -2.9, -2.2, -1.6, -1.15, -.55, 0, .55, 1.15, 1.6, 2.2, 2.9, 3.7, 4.6, 5.6, 6.8, 8, 9.5, 12, 16, 22, 30, 42, 60, 90]
    ground(g, -1, [6.4, 9, 9.8, 10.6, 11.6, 12.8, 14, 15.5, 17, 19, 21, 24, 28, 34, 42, 55, 75, 100], Z); ground(g, 1, [6.4, 9, 10.2, 11.5, 13, 14.6, 16.4, 18.4, 20.5, 22.5, 24.5, 26.5, 28.5, 30, 31.5, 33, 34.5, 36, 37.5, 39, 40.5, 42, 44, 47, 52, 60, 75, 100], Z)
    # cliffs in layers: lip of earth, warm rock, cool rock
    D = [(0, 0, "#6f9c3c"), (.25, -.35, "#7a4a2e"), (-.05, -1.1, "#8a5636"), (.55, -2.3, "#d08a50"), (.15, -4.2, "#b8703f"), (.9, -6.2, "#c47c4c"), (.5, -9, "#7f6a78"), (1.5, -12.5, "#5f6c88"), (2.4, -17, "#4a6484")]; ZZ = np.arange(-60, 60.1, 1.25)
    for s in (-1, 1):
        J = {(i, k): (0 if i == 0 else R.uniform(-.38, .38), 0 if i == 0 else R.uniform(-.3, .3)) for i in range(len(D)) for k in range(len(ZZ))}; p = lambda i, k: (s * (edge(ZZ[k]) - D[i][0] + J[i, k][0]), D[i][1] + J[i, k][1], ZZ[k])
        for i in range(len(D) - 1):
            for k in range(len(ZZ) - 1): P = [p(i, k), p(i, k + 1), p(i + 1, k + 1), p(i + 1, k)]; g.poly("stone" if i > 1 else "gravel", P if s < 0 else P[::-1], lite(D[i + 1][2], .13 * R.random()), tile=2.6)
        for k in range(26): z = R.uniform(-26, 26); y = -R.choice([2.4, 6.3, 9.2]); g.ball("stone", (s * (edge(z) - 1.0), y, z), R.uniform(.35, .9), lite("#c0805a" if y > -5 else "#6a7490", .1), 8, 6, .7, .35, k)
        for k in range(46): z = R.uniform(-24, 24); x = s * (edge(z) - .12); n = R.uniform(.5, 1.5); abs(z) > 1.6 and [g.ball("leaf", (x - s * .12 * j, -.12 - .26 * j, z + .1 * math.sin(j * 2 + k)), .19 - .018 * j, ["#5c9a3e", "#6fae48", "#4c8a44"][k % 3], 6, 4, .8, .2, j + k) for j in range(int(n * 4))]
    g.poly("plain", [(-9, -16, 70), (9, -16, 70), (9, -16, -70), (-9, -16, -70)], "#3fa8b8", nv=(8, 60)); [g.poly("plain", [(x, -15.95, z + w), (x + .13, -15.95, z + w), (x + .13, -15.95, z), (x, -15.95, z)], "#d8f6f4") for x, z, w in ((R.uniform(-4.5, 4.5), R.uniform(-50, 50), R.uniform(1.5, 5)) for _ in range(90))]; [g.ball("stone", (R.uniform(-4, 4), -16.1, R.uniform(-30, 30)), R.uniform(.4, 1.1), "#6a7890", 8, 6, .8, .3, k) for k in range(26)]
    # village: street along x, houses on both sides, church at the end, mill tower on a mound
    C = ["#f0d8a8", "#e8a878", "#a8c4b8", "#f4e4c4", "#dc9474", "#b8c8a0"]
    for k, (x, w, h) in enumerate(((-16.5, 5.4, 4.7), (-23.5, 6, 6.2), (-31, 6, 5.2), (-39, 7, 6.6))):
        for s in (-1, 1): house(g, x - (2 if s > 0 else 0), s * -(4.6 + .3 * (k % 2)), w, h + .4 * (s > 0), C[(k * 2 + (s > 0)) % 6], s, k + (s > 0) * 2); [g.ball("leaf", (x + u, .28, s * -(4.1 + .2 * (k % 2))), .34, ["#5a9a48", "#e8506a", "#6fb04c", "#ffcf3c", "#f08ab0"][int(u * 3 + k) % 5], 8, 6, .8, .2, k) for u in np.arange(-2.4, 2.5, .6)]
    for wx, wz, hs in ((-13.8, 8.1, 4.7), (-15.8, -8.4, 5.1)): # the walls that face the bridge: windows, beams, ivy
        for u in (-1.75, 1.75):
            for y in (1.35, 3.3): g.push(wx, 0, wz + u, -PI / 2); window(g, 0, y, -.04, 1.0, 1.05); g.pop()
        [wb(g, "wood", wx + .05, y, wz, .12, .16, 7.05, "#7a4a30", .02) for y in (.05, 2.75, hs - .1)]; [wb(g, "wood", wx + .05, 0, wz + u, .12, hs, .18, "#7a4a30", .02) for u in (-3.4, 0, 3.4)]; [g.ball("leaf", (wx + .1, .15 + .3 * j, wz + 3.0 - .13 * j + .2 * math.sin(j * 2)), .3 - .012 * j, ["#5c9a3e", "#6fae48"][j % 2], 7, 5, .8, .2, j) for j in range(12)]
    wb(g, "stone", -50, 0, 0, 5, 13, 5, "#f4e2c4", .08); g.cyl("wood", (-50, 13, 0), (-50, 22, 0), 3.9, "#b8563e", .1, n=4); g.cyl("plain", (-47.4, 10.4, 0), (-47.25, 10.4, 0), 1.3, "#fffaf0", n=24); g.box("plain", -47.2, 10.4, 0, .06, 1.0, .14, "#2a2636"); g.box("plain", -47.2, 10.35, .32, .06, .13, .7, "#2a2636"); wb(g, "wood", -47.45, 0, 0, .2, 3.2, 2, "#7a4230", .04); [wb(g, "glasslit", -47.45, y, z, .1, 1.9, 1.0, "#ffd890", .02) for y, z in ((4.4, 0), (7.2, 0))]
    mx, mz = -15.5, 13.5; g.ball("leaf", (mx, -3.2, mz), 6.2, "#86b84a", 22, 10, .72, .05, 3); g.cyl("plaster", (mx, .8, mz), (mx, 9.2, mz), 2.0, "#f6e8cc", 1.35, n=16); g.cyl("wood", (mx, 9.2, mz), (mx, 11.2, mz), 1.75, "#b8563e", .15, n=16); [g.cyl("wood", (mx, y, mz), (mx, y + .18, mz), 2.06 - .08 * y, "#8a5a38", n=16, cap=False) for y in (3.2, 6.2)]; g.cyl("wood", (mx + 1.2, 8.5, mz), (mx + 2.25, 8.5, mz), .16, "#7a4a30", n=10); wb(g, "wood", mx + 1.86, 1.2, mz, .16, 2.2, 1.1, "#7a4230", .03); [g.cyl("glasslit", (mx + r, y, mz), (mx + r + .1, y, mz), .34, "#ffd890", n=14) for y, r in ((5.0, 1.62),)]
    # foreground dressing of the village bank
    pfence(g, 2.2, 8.4, -9.6, "z"); pfence(g, -8.4, -2.2, -9.6, "z"); crate(g, -11.0, 0, 2.6, .8); crate(g, -11.1, .8, 2.65, .55, "#d8a868"); barrel(g, -11.6, 0, 3.6, 1.0); [g.cyl("plain", (x, .62, z - .55), (x, .62, z + .55), .62, "#eebf52", n=16) for x, z in ((-13.4, -3.4), (-13.6, -4.7), (30, 8), (24, -9), (47, 9))]
    for x, z, q in ((-10.6, 6.4, 1.15), (-10.8, -7.4, 1.3), (-12.5, 9.2, 1.4), (-14, -10.5, 1.6), (-20, 11, 1.5), (-26, -12, 1.7), (-34, 13, 1.8), (-8.8, 13, 1.3), (-9.6, -14, 1.6), (12, 7, 1.3), (12.5, -6.5, 1.5), (18, 11, 1.6), (20, -10, 1.7), (27, 13, 1.5), (31, -9.5, 1.6), (36, 12, 1.5), (14, -14, 1.8), (10.5, 15, 1.6)): tree(g, x, z, q, H(x, z), ("#5f9a3e", "#86b544", "#4c8a4c", "#a4c04c"), 6)
    for k in range(60): x, z = R.uniform(9, 42) * R.choice([-1, 1]), R.uniform(1.6, 9) * R.choice([-1, 1]); (x > -13 or abs(z) < 3) and g.ball("stone", (x, H(x, z) + .02, z), R.uniform(.09, .32), ["#c8b49c", "#a89a98", "#dcc8a8"][k % 3], 7, 5, .7, .4, k)
    for x in np.arange(12, 40, 2.6): [(wb(g, "wood", x, H(x, s * 2.0) - .1, s * 2.0, .13, 1.0, .13, "#9a6a40", .02), g.cyl("wood", (x, H(x, 2) + .62, s * 2.0), (x + 2.6, H(x + 2.6, 2) + .62, s * 2.0), .045, "#b8824c", n=6)) for s in (-1, 1)]
    for k in range(26):
        a = 2 * PI * k / 26; x, z = 104 * math.cos(a), 96 * math.sin(a)
        if x < 40: g.ball("leaf", (x, -10, z), R.uniform(24, 36), ["#6a9a6a", "#7aa86c", "#5a8a88"][k % 3], 16, 9, .8, .08, k)
    return g
def deck(lo=-9, hi=9):
    g = Geo(); c = ["#b87a44", "#a86a3a", "#c48a50"]
    for i, z in enumerate((-.72, 0, .72)):
        for k in [k for k in range(4) if lo <= -7.4 + 3.7 * k + 1.85 <= hi]: a = -7.4 + 3.7 * k; wb(g, "wood", a + 1.85, -.24, z, 3.68, .24, .66, lite(c[(i + k) % 3], .05 * ((i * 3 + k) % 3)), .035, .32); [g.cyl("plain", (a + u, 0, z + v), (a + u, .02, z + v), .03, "#3a3440", n=8) for u in (.2, 3.5) for v in (-.2, .2)]
    for x in [x for x in np.arange(-7, 7.1, 1.75) if lo <= x <= hi]: g.cyl("wood", (x, -.36, -1.35), (x, -.36, 1.35), .13, "#7a4a2c", n=9); [(g.cyl("wood", (x, -.4, s * 1.2), (x, 1.02, s * 1.2), .075, "#8a5634", .06, n=8), g.ball("wood", (x, 1.03, s * 1.2), .10, "#c48a50", 8, 6)) for s in (-1, 1)]
    for s in (-1, 1):
        for h in (.42, .86):
            for x in [x for x in np.arange(-7, 6.9, 1.75) if lo <= x + .87 <= hi]: tube(g, [(x, h, s * 1.2), (x + .87, h - .13, s * 1.2), (x + 1.75, h, s * 1.2)], .032, "#dcb878", 7, 4)
        for q in [q for q in (-1, 1) if lo <= q * 4 <= hi]: g.cyl("wood", (q * 6.9, -5.4, s * .9), (q * 2.4, -.4, s * .9), .15, "#7a4a2c", n=9)
    for x, z in [(x, z) for x, z in ((-3.4, .95), (2.2, -.95), (4.6, .9)) if lo <= x <= hi]: [g.ball("leaf", (x + .12 * k, .03, z), .09, "#7aa848", 6, 4, .5, .3, k) for k in range(4)]
    return g
def saw():
    """blade along z from 0 to -1.15, teeth down at y 0, handle at z 0 .. .35"""
    g = Geo(); B = lambda z: .27 - .13 * (z / 1.15); n = 23
    for s in (-1, 1):
        q = [(s * .008, .0, 0), (s * .008, 0, -1.15), (s * .008, B(1.15), -1.15), (s * .008, B(0), 0)]; g.poly("gloss", q if s > 0 else q[::-1], "#dfe8f0")
        for k in range(n): a, b = -1.15 * k / n, -1.15 * (k + 1) / n; t = [(s * .008, 0, a), (s * .008, -.045, (a + b) / 2), (s * .008, 0, b), (s * .008, 0, b)]; g.poly("plain", t if s > 0 else t[::-1], "#f4f8ff")
    g.box("plain", 0, .262, -.02, .03, .03, .1, "#8a94a4"); tube(g, [(0, .02, .02), (0, .05, .26), (0, .25, .30), (0, .30, .06), (0, .12, -.02)], .042, "#d8322f", 10, 6); g.box("wood", 0, .02, -.05, .06, .26, .14, "#d8322f"); [g.cyl("plain", (-.04, y, -.05), (.04, y, -.05), .022, "#f4c83c", n=8) for y in (.09, .2)]
    return g
def pig():
    g = Geo(); O, L, K = "#f6b52c", "#ffd45a", "#2a1a20"; m = "gloss"
    sl(g, [(-1.75, 2.9, 0, .55, .52), (-1.35, 3.0, 0, 1.0, .98), (-.5, 3.1, 0, 1.45, 1.4), (.6, 3.1, 0, 1.5, 1.42), (1.6, 3.0, 0, 1.05, 1.05), (2.0, 2.95, 0, .5, .5)], O, 26, 5, m, belly=("#e08a24", .25))
    g.cyl(m, (-1.7, 2.62, 0), (-2.22, 2.55, 0), .42, L, .46, n=22); g.cyl("plain", (-2.21, 2.55, 0), (-2.24, 2.55, 0), .38, "#ffe08a", n=22); [g.cyl("plain", (-2.23, 2.57, s * .16), (-2.27, 2.57, s * .16), .095, K, n=14) for s in (-1, 1)]
    for s in (-1, 1): # ears, angry eyes, cheeks
        sl(g, [(-1.05, 3.85, s * .62, .10, .36), (-1.25, 4.25, s * .82, .08, .28), (-1.52, 4.42, s * .92, .04, .05)], L, 12, 4, m); ell(g, (-1.62, 3.34, s * .60), (.24, .30, .28), "#fffaf0"); ell(g, (-1.84, 3.28, s * .54), (.06, .13, .11), K); tube(g, [(-1.90, 3.46, s * .28), (-1.72, 3.78, s * .92)], .085, K, 8, 3); ell(g, (-1.30, 2.75, s * .92), (.24, .2, .16), "#f08a5a")
        for x in (-1.0, 1.1): sl(g, [(x, 2.2, s * .75, .36, .36), (x, 1.62, s * .8, .33, .33), (x, 1.50, s * .8, .37, .37)], O, 14, 3, m, up=(1, 0, 0))
    tube(g, [(2.0, 3.1, 0), (2.35, 3.3, .15), (2.45, 3.0, -.12), (2.6, 3.25, 0), (2.8, 3.5, .1)], .08, L, 9, 5, m)
    g.box("plain", .5, 4.47, 0, 1.1, .06, .24, K); r2 = random.Random(3); [g.cyl(m, (x, y, z), (x + .03, y + .05, z + .02), .2, ["#ffe27a", "#ffc93c"][k % 2], n=14) for k, (x, y, z) in enumerate((r2.uniform(-.2, 1.3), 4.5 + r2.random() * .12, r2.uniform(-.55, .55)) for _ in range(16))]
    # wagon: iron-bound planks, ropes over the pig, lanterns, chest of ledgers
    wb(g, "wood", 0, 1.2, 0, 4.7, .3, 2.5, "#8a4a2c", .05); [wb(g, "wood", x, 1.16, 0, .16, .4, 2.6, "#5a3428", .03) for x in np.arange(-2.1, 2.2, .84)]; [wb(g, "plain", s * 2.35, 1.12, 0, .1, .46, 2.62, "#4a5064", .02, .4) for s in (-1, 1)]; [g.cyl("plain", (x, .95, -1.7), (x, .95, 1.7), .1, "#4a5064", n=10) for x in (-1.45, 1.45)]
    for x in (-.35, 1.15): tube(g, [(x, 1.4, -1.25), (x, 2.6, -1.56), (x, 4.05, -1.15), (x, 4.58, 0), (x, 4.05, 1.15), (x, 2.6, 1.56), (x, 1.4, 1.25)], .06, "#c8483a", 8, 5)
    [g.cyl("bulb", (-2.45, 1.5, s * 1.12), (-2.45, 1.9, s * 1.12), .12, "#ffd890", .14, n=8) for s in (-1, 1)]; [g.cyl("plain", (-2.45, y, s * 1.12), (-2.45, y + .07, s * 1.12), .17, "#3a3a4a", n=8) for y in (1.45, 1.9) for s in (-1, 1)]
    [tube(g, [(-2.4, 1.3, s * .5), (-3.2, .95, s * .4), (-3.9, 1.05, s * .3)], .06, "#7a4a2c", 7, 4) for s in (-1, 1)]
    return g
def wheel():
    g = Geo(); r = .95
    for k in range(20): a, b = 2 * PI * k / 20, 2 * PI * (k + 1) / 20; p = lambda t, q, z: (q * math.cos(t), q * math.sin(t), z); [g.poly(m, P, c) for m, P, c in (("plain", [p(a, r, .13), p(a, r, -.13), p(b, r, -.13), p(b, r, .13)], "#5a6274"), ("wood", [p(a, r * .8, .11), p(a, r, .13), p(b, r, .13), p(b, r * .8, .11)], "#c8483a"), ("wood", [p(b, r * .8, -.11), p(b, r, -.13), p(a, r, -.13), p(a, r * .8, -.11)], "#c8483a"), ("wood", [p(a, r * .8, -.11), p(a, r * .8, .11), p(b, r * .8, .11), p(b, r * .8, -.11)], "#8a3428"))]
    [g.cyl("wood", (0, 0, 0), (r * .84 * math.cos(a), r * .84 * math.sin(a), 0), .07, "#e0a050", .055, n=7) for a in np.arange(8) * PI / 4]; g.cyl("gloss", (0, 0, -.2), (0, 0, .2), .2, "#ffc93c", n=14); return g
def sails():
    """turn around x, hub at the origin"""
    g = Geo()
    for k in range(4):
        a = k * PI / 2; f = lambda u, v, x=0: (x, u * math.cos(a) - v * math.sin(a), u * math.sin(a) + v * math.cos(a)); g.cyl("wood", f(0, 0), f(5.0, 0), .085, "#7a4a30", .05, n=6)
        q = [f(1.0, .1, .05), f(4.9, .1, .05), f(4.9, 1.15, .16), f(1.0, 1.15, .16)]; [g.poly("plain", P, "#fff2d8", nv=(6, 2)) for P in (q, q[::-1])]; [g.cyl("wood", f(u, .05, .1), f(u, 1.17, .19), .03, "#8a5a38", n=5) for u in np.arange(1.0, 5, .65)]
    g.cyl("wood", (-.3, 0, 0), (.3, 0, 0), .24, "#c8483a", n=12); return g
def loaf():
    g = Geo(); sl(g, [(-.42, .0, 0, .05, .05), (-.3, .02, 0, .15, .13), (0, .03, 0, .19, .17), (.3, .02, 0, .15, .13), (.42, 0, 0, .05, .05)], "#d8873a", 16, 4, "plain", belly=("#f0c078", .2)); [tube(g, [(x - .05, .16, -.10), (x, .205, 0), (x + .05, .16, .10)], .022, "#ffe2a8", 6, 4) for x in (-.24, -.08, .08, .24)]; return g
M = dict(land=land, deck=deck, saw=saw, pig=pig, wheel=wheel, sails=sails, loaf=loaf, deckw=lambda: deck(-9, 0), decke=lambda: deck(0, 9))
if __name__ == "__main__":
    for n in sys.argv[1:] or M: A = M[n]().arrays(); bake(A, 14 if n == "land" else 22, 3 if n == "land" else .8, .74, skip=("bulb",)); save(A, "sb_" + n + ".bin")
