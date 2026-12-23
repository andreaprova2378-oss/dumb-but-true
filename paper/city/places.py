"""Four rooms, each in two files: <name>_a.bin = walls (cast no shadow), <name>_b.bin = furniture (casts). bath, attic, van (inside), canteen. Floor y 0, open towards +z. python3 places.py [name...]"""
import sys, random; from geo import *
R = random.Random(12); rb = lambda g, m, x, y, z, w, h, d, c, **k: g.box(m, x, y, z, w, h, d, c, **k)
def walls(g, W, H, D, mat, col, floor, fcol, tile=2, fz=7):
    for P in ([(-W, 0, fz), (-W, 0, -D), (-W, H, -D), (-W, H, fz)], [(W, 0, -D), (W, 0, fz), (W, H, fz), (W, H, -D)], [(-W, 0, -D), (W, 0, -D), (W, H, -D), (-W, H, -D)]): g.poly(mat, P, col, tile=tile, nv=(22, 16))
    g.poly(floor, [(-W, 0, fz), (W, 0, fz), (W, 0, -D), (-W, 0, -D)], fcol, tile=2, nv=(24, 24))
def grid(g, x0, x1, y0, y1, z, s, col, t=.012):
    for x in np.arange(x0, x1 + .001, s): rb(g, "plain", x, y0, z, t, y1 - y0, .006, col)
    for y in np.arange(y0, y1 + .001, s): rb(g, "plain", (x0 + x1) / 2, y, z, x1 - x0, t, .006, col)
def view(g, P, kind="day", seed=1):
    """window with a real outside: P(u, v, d) -> point, u 0..1 across, v 0..1 up, d metres behind. Sky in bands, houses, deep sill"""
    r = random.Random(seed); C = dict(day=["#ffe2a0", "#ffd9a8", "#bfe0f4", "#8fc8f0"], night=["#4a4a98", "#34408a", "#263078", "#1a2260"])[kind]; Q = lambda u0, u1, v0, v1, d, c: [g.poly("bulb", q, c) for q in ([P(u0, v0, d), P(u1, v0, d), P(u1, v1, d), P(u0, v1, d)], [P(u0, v1, d), P(u1, v1, d), P(u1, v0, d), P(u0, v0, d)])]
    [Q(0, 1, k / 4, (k + 1) / 4, .0, c) for k, c in enumerate(C)]; u = 0; n = 0
    while u < .98:
        w = min(1 - u, r.uniform(.12, .22)); h = r.uniform(.28, .66); Q(u, u + w, 0, h, -.004, (["#c0705c", "#9a7ab0", "#d89a6a", "#7a86b8"] if kind == "day" else ["#232a62", "#2c2458", "#1c2250"])[n % 3]); [Q(u + w * a, u + w * (a + .2), b, b + .05, -.008, "#fff0b0" if kind == "night" or r.random() < .4 else "#6a5a80") for a in (.18, .6) for b in np.arange(.06, h - .08, .11) if r.random() < .75]; u += w; n += 1
def bath():
    a, b = Geo(), Geo(); W, H, D = 3.4, 4.2, 2.6; walls(a, W, H, D, "plain", "#f0dcae", "slab", "#c8d4d8"); a.poly("plain", [(-W, 0, -D + .06), (W, 0, -D + .06), (W, 2.9, -D + .06), (-W, 2.9, -D + .06)], "#2fa09a", nv=(26, 14)); [rb(a, "plain", -W + .12 + .24 * i + .0, .02 + .24 * j, -D + .065, .215, .215, .02, ["#3ab0a8", "#34a69e", "#46bcb2", "#2c988f"][(i * 7 + j * 3 + i * j) % 4], skip="bkt") for i in range(28) for j in range(12)]; rb(a, "plain", 0, 2.9, -D + .06, 2 * W, .12, .14, "#f4f0e4"); rb(a, "plain", 0, 1.42, -D + .075, 2 * W, .11, .03, "#e8b84a")
    x, y = -1.95, 2.0; view(a, lambda u, v, d: (x - .6 + 1.2 * u, y + 1.7 * v, -D + .1 - d), "day", 3); [rb(a, "wood", x + q, y - .05, -D + .14, .1, 1.8, .12, "#f8f2e4") for q in (-.62, 0, .62)]; [rb(a, "wood", x, y + q, -D + .14, 1.34, .1, .12, "#f8f2e4") for q in (-.08, .8, 1.66)]; rb(a, "wood", x, y - .18, -D + .22, 1.6, .1, .3, "#f8f2e4"); [a.cyl("plain", (x + q, y - .08, -D + .26), (x + q, y + .16, -D + .26), .06, c, .045, n=12) for q, c in ((-.4, "#d8432f"), (-.2, "#e8b84a"), (.35, "#4f82e0"))]
    [a.cyl("metal", (2.95, 0, -D + .2 + q), (2.95, 4.1, -D + .2 + q), .045, "#e8a84a", n=10) for q in (0, .16)]; a.cyl("metal", (-W, 3.3, -D + .2), (2.95, 3.3, -D + .2), .045, "#e8a84a", n=10)
    a.cyl("metal", (.3, 4.2, -1.2), (.3, 3.35, -1.2), .02, "#2a2438", n=6); a.cyl("plain", (.3, 3.1, -1.2), (.3, 3.4, -1.2), .34, "#f4f0e4", .1, n=24); a.ball("bulb", (.3, 3.1, -1.2), .13, "#fff0c0", 14, 10)
    for x in np.arange(-W, W, .5): # chequered floor
        for k, z in enumerate(np.arange(-D, 6.5, .5)): (int(round((x + W) / .5)) + k) % 2 and a.poly("plain", [(x, .006, z + .5), (x + .5, .006, z + .5), (x + .5, .006, z), (x, .006, z)], "#24485a")
    pr = [(.0, .30, .74), (.10, .22, .90), (.30, .20, 1.02), (.62, .18, 1.10), (.74, .18, 1.14), (.78, .18, 1.20), (.74, .18, 1.24)]; n = 48 # tub: rounded rectangle rings
    ring = lambda y, k, r, o=0: [(math.copysign(abs(math.cos(t)) ** .55, math.cos(t)) * (r + .42 - o), y, .1 + math.copysign(abs(math.sin(t)) ** .55, math.sin(t)) * (r * .52 + .02 - o)) for t in np.linspace(0, 2 * math.pi, n + 1)]
    Q = [ring(y + .22, k, r) for y, k, r in pr] + [ring(y + .22, 0, r, .10) for y, _, r in pr[-2::-1]]
    for p, q in zip(Q, Q[1:]):
        for i in range(n): b.poly("plain", [p[i + 1], p[i], q[i], q[i + 1]], "#f8f2e6", ctr=None)
    for sx in (-1, 1):
        for sz in (-1, 1): b.cyl("metal", (sx * .95, 0, .1 + sz * .32), (sx * 1.02, .3, .1 + sz * .36), .05, "#e8b84a", .09, n=10); b.ball("metal", (sx * .95, .05, .1 + sz * .32), .075, "#e8b84a")
    rb(b, "wood", 0, .985, .62, .9, .03, .2, "#c8864a"); rb(b, "plain", -.25, 1.015, .62, .16, .06, .1, "#ff9ab0"); b.cyl("plain", (.05, 1.015, .62), (.05, 1.17, .62), .045, "#4fae6a", .035, n=14); b.cyl("plain", (.27, 1.015, .62), (.27, 1.05, .62), .07, "#fffaf0", .085, n=16)
    b.cyl("metal", (1.75, 0, -.2), (1.75, 1.5, -.2), .035, "#e8b84a", n=10); b.cyl("metal", (1.75, 1.48, -.2), (1.35, 1.48, -.05), .035, "#e8b84a", n=10); b.cyl("metal", (1.35, 1.5, -.05), (1.35, 1.32, -.05), .045, "#e8b84a", n=12); [b.ball("metal", (1.75 + s * .1, 1.3, -.2), .05, "#f8f2e6") for s in (-1, 1)]
    for k in range(7): b.cyl("plain", (-2.75 + .17 * k, .15, -2.35), (-2.75 + .17 * k, 1.15, -2.35), .07, "#f0e8d8", n=12); b.ball("plain", (-2.75 + .17 * k, 1.15, -2.35), .07, "#f0e8d8", 10, 6)
    rb(b, "plain", -2.25, 1.0, -2.2, .9, .5, .05, "#d8432f"); rb(b, "plain", -2.25, 1.5, -2.28, .9, .04, .2, "#d8432f"); rb(b, "wood", 2.5, 0, .5, .55, .55, .55, "#b87a42"); [b.poly("plain", [(2.3, .553 + .001 * k, .7), (2.7, .553 + .001 * k, .7), (2.7, .553 + .001 * k, .4), (2.3, .553 + .001 * k, .4)], "#fffaf0") for k in (1,)]
    rb(b, "wood", 1.5, 1.75, -2.47, 1.15, 1.5, .08, "#e8b84a"); b.poly("plain", [(1.0, 1.83, -2.42), (2.0, 1.83, -2.42), (2.0, 3.17, -2.42), (1.0, 3.17, -2.42)], "#9ad0dc"); b.poly("plain", [(1.1, 2.0, -2.415), (1.3, 2.0, -2.415), (1.85, 3.1, -2.415), (1.6, 3.1, -2.415)], "#d8f4f8"); b.poly("plain", [(1.4, 1.9, -2.415), (1.48, 1.9, -2.415), (1.95, 2.85, -2.415), (1.95, 3.0, -2.415)], "#d8f4f8")
    b.cyl("metal", (2.35, 0, -1.9), (2.35, 2.0, -1.9), .04, "#8a5a34", n=8); [b.cyl("metal", (2.35, 1.9, -1.9), (2.35 + .22 * math.cos(q), 2.05, -1.9 + .22 * math.sin(q)), .025, "#8a5a34", n=6) for q in (0, 2.1, 4.2)]; rb(b, "plain", 2.5, 1.2, -1.75, .34, .8, .1, "#34405e"); rb(b, "plain", 2.22, 1.05, -1.72, .3, .9, .1, "#6a4a8a"); b.cyl("plain", (2.42, 2.05, -1.8), (2.42, 2.08, -1.8), .24, "#2c2540", n=20); b.cyl("plain", (2.42, 2.08, -1.8), (2.42, 2.36, -1.8), .15, "#2c2540", .16, n=20)
    for k, x in enumerate((-1.75, -1.5, 1.6)): rb(b, "plain", x, 0, .95 + .1 * k, .13, .09, .3, "#2a1c20")
    return a, b
def attic():
    a, b = Geo(), Geo(); W, H, D = 3.2, 4.4, 2.8; walls(a, W, 5, D, "wood", "#6a4a3a", "wood", "#7a5038"); [a.poly("wood", ([(s * W, 1.4, 7), (s * W, 1.4, -D), (s * .3, H, -D), (s * .3, H, 7)] if s < 0 else [(s * W, 1.4, -D), (s * W, 1.4, 7), (s * .3, H, 7), (s * .3, H, -D)]), "#5a3e38", nv=(16, 10)) for s in (-1, 1)]
    for z in np.arange(-2.5, 5, 1.3):
        for s in (-1, 1): L = [np.array([s * (W - .06), 1.36, z]), np.array([s * .28, H - .06, z])]; d = L[1] - L[0]; [b.cyl("wood", L[0] + d * i / 6, L[0] + d * (i + 1) / 6, .09, "#8a5a3a", n=6, cap=False) for i in range(6)]
        rb(b, "wood", 0, H - .45, z, 2.2, .14, .14, "#8a5a3a")
    a.cyl("plain", (0, 2.75, -D + .02), (0, 2.75, -D + .08), .74, "#e8dcc8", n=40); a.cyl("bulb", (0, 2.75, -D + .08), (0, 2.75, -D + .09), .62, "#7a9ad0", n=40); rb(a, "wood", 0, 2.1, -D + .12, .07, 1.3, .06, "#e8dcc8"); rb(a, "wood", 0, 2.72, -D + .12, 1.3, .07, .06, "#e8dcc8")
    b.cyl("wood", (.42, .74, -.72), (.42, .80, -.72), .24, "#b8743e", n=24); [b.cyl("wood", (.42 + .1 * math.cos(q), .74, -.72 + .1 * math.sin(q)), (.42 + .24 * math.cos(q), 0, -.72 + .24 * math.sin(q)), .025, "#8a5430", n=8) for q in (.6, 2.2, 3.8, 5.3)]
    rb(b, "wood", 0, .82, -1.6, 3.4, .1, 1.1, "#9a6238"); [rb(b, "wood", x, 0, -1.6, .12, .82, .9, "#6a4028") for x in (-1.55, 1.55)]
    rb(b, "wood", -.1, .92, -1.85, 1.9, 1.05, .55, "#8a3a2a"); rb(b, "plain", -.1, .98, -1.56, 1.78, .93, .02, "#2a2438"); rb(b, "metal", -.1, 1.97, -1.85, 2.0, .06, .62, "#e8b84a")
    b.cyl("plain", (-.65, 1.5, -1.56), (-.65, 1.5, -1.53), .27, "#ffe9a8", n=30); [b.cyl("plain", (-.65 + .2 * math.cos(t), 1.5 + .2 * math.sin(t), -1.53), (-.65 + .24 * math.cos(t), 1.5 + .24 * math.sin(t), -1.525), .01, "#2a2438", n=5) for t in np.linspace(-.6, 3.74, 12)]
    for k, (x, y, r) in enumerate([(0, 1.62, .11), (.32, 1.62, .11), (.6, 1.62, .08), (0, 1.25, .08), (.25, 1.25, .08), (.5, 1.25, .08), (-.45, 1.12, .06), (-.8, 1.12, .06)]): b.cyl("metal", (x, y, -1.56), (x, y, -1.47), r, "#d8c8a8", r * .85, n=18); rb(b, "plain", x, y, -1.465, .015, r * .8, .01, "#d8432f")
    for k in range(5): b.cyl("plain", (-.7 + .3 * k, 2.03, -1.9), (-.7 + .3 * k, 2.13, -1.9), .075, "#3a2a3a", n=14); b.cyl("bulb", (-.7 + .3 * k, 2.13, -1.9), (-.7 + .3 * k, 2.30, -1.9), .066, "#c8783a", .066, n=14, cap=False); b.ball("bulb", (-.7 + .3 * k, 2.30, -1.9), .066, "#d8883e", 14, 8); [b.cyl("bulb", (-.7 + .3 * k + q, 2.15, -1.828), (-.7 + .3 * k + q * .4, 2.31, -1.828), .008, "#fff4c8", n=5) for q in (-.03, .0, .03)]; b.cyl("plain", (-.7 + .3 * k, 2.36, -1.9), (-.7 + .3 * k, 2.40, -1.9), .018, "#3a2a3a", .008, n=6)
    rb(b, "plain", 1.25, .92, -1.4, .5, .03, .36, "#fffaf0"); [rb(b, "plain", 1.25, .951, -1.52 + .06 * q, .38, .003, .012, "#4a4a6a") for q in range(5)]; b.cyl("plain", (-1.3, .92, -1.35), (-1.3, 1.08, -1.35), .085, "#e8dcc8", n=18); b.cyl("plain", (-1.3, 1.081, -1.35), (-1.3, 1.082, -1.35), .07, "#4a2a1c", n=16)
    for q, (x0, y0, x1) in enumerate([(-1.0, 1.95, -2.6), (.8, 1.9, 2.5), (.75, 1.4, 1.6)]): L = [np.array([x0 + (x1 - x0) * u, y0 - .9 * math.sin(u * math.pi) * .6 + (2.7 - y0) * u, -1.95 - .5 * u]) for u in np.linspace(0, 1, 12)]; [b.cyl("plain", p, r, .022, ["#d8432f", "#3a7ab8", "#e8b84a"][q], n=6, cap=False) for p, r in zip(L, L[1:])]
    rb(a, "plain", -1.55, 1.75, -D + .04, 1.15, .85, .02, "#e8d8a8"); [rb(a, "plain", -1.55 + x, 1.75 + y, -D + .055, w, h, .012, c) for x, y, w, h, c in [(-.25, .2, .4, .35, "#8ab07a"), (.25, .35, .35, .38, "#8ab07a"), (.1, .1, .3, .16, "#7ab0c8")]]; [a.ball("plain", (-1.55 + x, 1.75 + y, -D + .08), .03, "#d8432f", 8, 6) for x, y in ((-.2, .4), (.28, .55), (.05, .2))]; b.cyl("plain", (1.2, .92, -1.85), (1.2, 1.1, -1.85), .08, "#d8432f", .09, n=16); [rb(b, "wood", x, 0, z, .7, h, .6, c) for x, z, h, c in [(-2.4, -2.1, .6, "#a8784a"), (-2.35, -2.15, 1.1, "#8a5e3a"), (2.4, -2.0, .8, "#a8784a"), (2.3, 1.2, .5, "#8a5e3a"), (-2.5, .9, .7, "#a8784a")]]; return a, b
def van():
    a, b = Geo(), Geo(); W, H, D = 1.35, 2.3, 2.6; walls(a, W, H, D, "plain", "#8a9aa8", "metal", "#4a4452", fz=5); a.poly("metal", [(-W, H, -D), (W, H, -D), (W, H, 5), (-W, H, 5)], "#7a8a9a", nv=(8, 14)); view(a, lambda u, v, d: (-.95 + 1.9 * u, .95 + v, -D + .03 - d), "night", 5)
    for q in (-.98, 0, .98): rb(a, "metal", q, .9, -D + .06, .09, 1.1, .08, "#2f3844")
    for q in (.9, 1.98): rb(a, "metal", 0, q, -D + .06, 2.05, .08, .08, "#2f3844")
    for z in np.arange(-2, 4, .9): [rb(a, "metal", s * (W - .03), 0, z, .06, H, .07, "#7a8898") for s in (-1, 1)]; rb(a, "metal", 0, H - .06, z, 2 * W, .06, .07, "#7a8898")
    for s in (-1, 1): # racks
        rb(b, "metal", s * 1.08, 0, -1.2, .5, 1.75, 2.1, "#3a4252")
        for j in range(3):
            for i in range(3):
                z = -2.0 + .72 * i; y = .35 + .48 * j; x = s * .82; b.box("plain", x, y, z, .03, .40, .62, ["#2a3040", "#4a3a5a", "#2f4a58"][(i + j) % 3])
                if (i * 2 + j) % 3 == 0: [b.cyl("plain", (x - s * .02, y + .2, z + q), (x - s * .06, y + .2, z + q), .13, "#d8c8a8", n=20) for q in (-.15, .15)]; [b.cyl("plain", (x - s * .06, y + .2, z + q), (x - s * .07, y + .2, z + q), .05, "#d8432f", n=12) for q in (-.15, .15)]
                elif (i * 2 + j) % 3 == 1: b.box("plain", x - s * .02, y + .1, z, .02, .22, .42, "#7af0b0"); 
                else: [b.cyl("bulb", (x - s * .02, y + .1 + .1 * q, z - .22 + .11 * k), (x - s * .035, y + .1 + .1 * q, z - .22 + .11 * k), .022, "#ff9a4a", n=8) for k in range(5) for q in range(3)]
    [b.cyl("plain", (s * 1.02, .02, .2), (s * 1.02, .55, .2), .2, "#4a5a3a", n=14) for s in (-1, 1)]; [b.cyl("plain", (s * 1.02, .55, .2), (s * 1.02, .64, .2), .24, "#a8743a", n=18) for s in (-1, 1)]; b.cyl("plain", (-1.0, 1.75, -.5), (-1.0, 1.9, -.5), .07, "#d8432f", .08, n=14)
    for s, c in ((-1, "#d8432f"), (1, "#e8b84a")): L = [np.array([s * (.8 - .75 * u), .3 - .28 * math.sin(u * 3.1), -1.0 - .7 * u + .1 * math.sin(u * 9)]) for u in np.linspace(0, 1, 14)]; [b.cyl("plain", p, r, .025, c, n=6, cap=False) for p, r in zip(L, L[1:])]
    rb(b, "plain", -.93, .55, .55, .5, 1.15, .95, "#c8b088"); rb(b, "plain", -.66, .62, .55, .03, 1.0, .85, "#3a3040"); [b.cyl("metal", (-.64, .74, .3 + .125 * q), (-.6, .74, .3 + .125 * q), .035, "#e8b84a", n=12) for q in range(5)]; rb(b, "plain", -.63, .86, .55, .02, .1, .3, "#fff0b8")
    rb(b, "wood", .95, .75, .5, .55, .06, .9, "#9a6238"); b.cyl("metal", (1.05, .81, .3), (1.05, 1.15, .3), .015, "#e8b84a", n=8); b.cyl("plain", (.98, 1.10, .3), (1.05, 1.24, .3), .14, "#d8432f", .05, n=18); b.ball("bulb", (.98, 1.1, .3), .055, "#fff0b0", 10, 8); b.cyl("plain", (.85, .81, .65), (.85, .93, .65), .05, "#fffaf0", n=14); rb(b, "plain", .9, .81, .45, .24, .02, .3, "#fffaf0")
    b.cyl("plain", (.12, H, -.5), (.12, 2.2, -.5), .012, "#1c1820", n=5); b.cyl("plain", (.12, 2.08, -.5), (.12, 2.2, -.5), .2, "#3f8a6a", .05, n=20); b.ball("bulb", (.12, 2.08, -.5), .07, "#fff0b0", 12, 8); [b.cyl("plain", (s * 1.0, 2.2, z), (s * 1.0, 2.2, z + .8), .03, c, n=6) for s, c in ((-1, "#d8432f"), (1, "#e8b84a")) for z in np.arange(-2.4, 3.5, .8)]
    b.cyl("metal", (0, 0, -1.7), (0, 1.0, -1.7), .05, "#8a94a4", n=10); b.cyl("metal", (0, 1.0, -1.7), (0, 1.12, -1.55), .05, "#8a94a4", n=10)
    for k in range(9): r0, r1 = .36 * (k / 9) ** .6, .36 * ((k + 1) / 9) ** .6; [b.poly("plain", [(r0 * math.cos(t), 1.25 + r0 * math.sin(t), -1.62 - r0 * r0), (r1 * math.cos(t), 1.25 + r1 * math.sin(t), -1.62 - r1 * r1), (r1 * math.cos(t + .27), 1.25 + r1 * math.sin(t + .27), -1.62 - r1 * r1), (r0 * math.cos(t + .27), 1.25 + r0 * math.sin(t + .27), -1.62 - r0 * r0)], "#e8dcc8") for t in np.arange(0, 6.28, .2618)]
    return a, b
def canteen():
    a, b = Geo(), Geo(); W, H, D = 4.2, 4.2, 15; walls(a, W, H, D, "plaster", "#b8c8a8", "slab", "#a8a4a8", fz=6); a.poly("plaster", [(-W, H, -D), (W, H, -D), (W, H, 6), (-W, H, 6)], "#98a890", nv=(10, 26)); [rb(a, "plain", s * (W - .02), 0, -4.5, .06, 1.5, 21, "#4a7a5a") for s in (-1, 1)]; rb(a, "plain", 0, 0, -D + .03, 2 * W, 1.5, .06, "#4a7a5a")
    for z in np.arange(-13, 5, 3): rb(a, "bulb", 0, H - .5, z, 2.6, .07, .22, "#fffbe8"); rb(a, "metal", 0, H - .43, z, 2.7, .06, .34, "#d8dcd8"); [a.cyl("metal", (x, H - .4, z), (x, H, z), .015, "#3a3a44", n=5) for x in (-1, 1)]
    for z in np.arange(-13, 5, 3.2):
        for s in (-1, 1): X = s * (W - .04); q = [(X, 1.9, z + s * .8), (X, 1.9, z - s * .8), (X, 3.5, z - s * .8), (X, 3.5, z + s * .8)]; view(a, (lambda X, z, s: lambda u, v, d: (X + s * d, 1.9 + 1.6 * v, z - .8 + 1.6 * u))(X, z, s), "day", int(z * 3 + s + 60)); [rb(a, "wood", X - s * .03, 1.85, z + e, .1, 1.7, .09, "#e8e0cc") for e in (-.8, 0, .8)]; [rb(a, "wood", X - s * .03, y, z, .1, .09, 1.7, "#e8e0cc") for y in (1.85, 2.65, 3.45)]
        for s in (-1, 1): c = ["#d8432f", "#e8b84a", "#3a7ab8", "#5a9a5a"][int(abs(z * 2)) % 4]; rb(a, "plain", s * (W - .05), 1.75, z + 1.6, .03, 1.15, .8, "#f4ead0"); rb(a, "plain", s * (W - .07), 1.95, z + 1.6, .03, .7, .55, c); a.cyl("plain", (s * (W - .08), 2.35, z + 1.6), (s * (W - .10), 2.35, z + 1.6), .17, "#f4ead0", n=20)
    rb(a, "plain", 0, 2.1, -D + .08, 3.6, 1.4, .06, "#c8322f"); a.cyl("plain", (0, 2.8, -D + .11), (0, 2.8, -D + .14), .45, "#ffd23c", n=8)
    [rb(b, "wood", -.6 + .3 * q, .78, -4.6, .29, .08, 17.4, ["#8a4e30", "#96583a", "#83482c", "#9a5c3c", "#884c30"][q], tile=1.4) for q in range(5)]; [rb(b, "wood", s * .76, .74, -4.6, .05, .13, 17.4, "#5e3220") for s in (-1, 1)]; [rb(b, "metal", s * 1.25, .44, -4.6, .42, .06, 17.4, "#8a6a4a") for s in (-1, 1)]; [rb(b, "metal", x, 0, z, .07, .8, .07, "#6a7078") for z in np.arange(-13, 4, 1.7) for x in (-.6, .6)]
    for z in np.arange(-12.6, 3.6, 1.05):
        for s in (-1, 1):
            k = R.randrange(4); q = R.uniform(-.06, .06); X = s * (.44 + R.uniform(-.03, .03)); Z = z + q; rb(b, "plain", X, .86, Z, .46, .02, .40, ["#d8432f", "#3a7ab8", "#e8b84a", "#5a9a5a"][R.randrange(4)]); b.cyl("plain", (X, .88, Z), (X, .905, Z), .12, "#fffaf0", .165, n=20)
            if k == 0: b.ball("plain", (X, .915, Z), .11, "#f4e0a0", 24, 12, .35); [b.ball("plain", (X + .05 * math.cos(t), .945, Z + .05 * math.sin(t)), .035, "#a84a2a", 8, 6) for t in (0, 2.1, 4.2)]
            if k == 1: b.cyl("plain", (X, .9, Z), (X, .99, Z), .10, "#f0e8d8", .14, n=30); b.cyl("plain", (X, .975, Z), (X, .98, Z), .128, "#c8482a", n=18); b.ball("plain", (X + .03, .98, Z), .035, "#fffaf0", 8, 6, .5)
            if k == 2: [b.cyl("plain", (X - .09, .93, Z - .05 + .05 * q), (X + .09, .93, Z - .05 + .05 * q), .025, "#c8603a", n=8) for q in range(3)]; b.ball("plain", (X, .92, Z + .08), .05, "#6aa84a", 8, 6, .6)
            if k == 3: b.ball("plain", (X, .94, Z), .10, "#d89a4a", 26, 16, .6); [b.ball("plain", (X + .05 * math.cos(q), .993, Z + .05 * math.sin(q)), .008, "#fff0c8", 6, 4) for q in (0, 1.3, 2.5, 3.8, 5)]; rb(b, "plain", X, .985, Z, .12, .012, .012, "#8a5428")
            b.cyl("plain", (X + s * .16, .88, Z - .13), (X + s * .16, 1.0 + .03 * (k % 2), Z - .13), .04, ["#bfe0ea", "#e8a83c", "#fffaf0", "#d8643a"][k], .048, n=12); [b.cyl("metal", (X + e, .886, Z - .10), (X + e, .886, Z + .10), .007, "#dfe6ee", n=5) for e in (-.19, -.165)]
        if R.random() < 0: b.ball("plain", (R.uniform(-.1, .1), .90, z + .4), .11, "#c8843a", 12, 8, .55)
    rb(b, "metal", 0, 0, -13.9, 5.2, 1.05, .7, "#8a949c"); rb(b, "metal", 0, 1.05, -13.9, 5.4, .06, .8, "#c8d0d6"); [b.cyl("metal", (x, 1.11, -13.9), (x, 1.5, -13.9), .26, "#a8b0b8", n=20) for x in (-1.6, .9, 1.7)]
    return a, b
for k in sys.argv[1:] or ["bath", "attic", "van", "canteen"]:
    a, b = globals()[k](); A, B = a.arrays(), b.arrays(); J = {f"{q}|{m}": v for q, X in (("a", A), ("b", B)) for m, v in X.items()}; bake(J, 32, 1.6, .85, dict(bath=(.30, .40, .46), attic=(.44, .33, .28), van=(.30, .36, .50), canteen=(.42, .37, .33))[k], skip=[q for q in J if q.endswith("bulb")]); [save({m.split("|")[1]: v for m, v in J.items() if m[0] == q}, f"{k}_{q}.bin") for q in "ab"]
