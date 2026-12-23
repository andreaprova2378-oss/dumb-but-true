"""The harbour, twice. port.bin = the real one; fake_<piece>.bin = the same harbour out of cardboard, broom handles and bedsheets; also bomber, cockpit, corridor, big switch. python3 port.py [name...]
Water y 0, seen from -z looking to +z. bulbs.json = every light bulb [x, y, z, order 0..1] of both harbours."""
import sys, random, json; from geo import *; from animals import loft
R = random.Random(8); PI = math.pi; CB, CB2, ST = "#cf9f68", "#a97842", "#e4bd7c"; B = []
bx = lambda g, m, x, y, z, w, h, d, c, **k: g.box(m, x, y, z, w, h, d, c, **k)
DOCK = (-17, -6, 6, 17)
def dock(g, x, real):
    c = "#8a8494" if real else CB; bx(g, "slab" if real else "plain", x, .0, 34, 3.4, .9, 46, c); [g.cyl("wood" if real else "plain", (x + s * 1.75, -.4, z), (x + s * 1.75, 1.15, z), .14, "#5a4438" if real else ST, n=7) for s in (-1, 1) for z in range(12, 57, 5)]
    for z in np.arange(12.5, 57, 3.6):
        for s in (-1, 1): g.cyl("plain", (x + s * 1.45, .9, z), (x + s * 1.45, 3.1, z), .05, "#3a3448" if real else ST, n=6); B.append([x + s * 1.45, 3.2, float(z), (z - 12) / 46])
    for k in range(9): z = 15 + 4.6 * k; s = 1 if k % 2 else -1; bx(g, "wood", x + s * .55, .9, z, .9, .7 + .3 * (k % 3), .9, "#a8743c" if real else CB2); k % 3 or g.cyl("plain", (x - s * .7, .9, z + 1.2), (x - s * .7, 1.75, z + 1.2), .32, "#3a7a8a" if real else "#d8cfc0", n=10)
def ship(g, x, z, real, c, L=17):
    if real:
        loft(g, [(x, 1.3, z - L * .5, .12, 1.5), (x, 1.2, z - L * .36, 1.35, 1.5), (x, 1.15, z, 2.1, 1.5), (x, 1.15, z + L * .38, 2.0, 1.5), (x, 1.3, z + L * .5, 1.3, 1.3)], c, 12); bx(g, "wood", x, 2.35, z, 3.0, .22, L * .74, "#a88a66")
        bx(g, "plain", x, 2.5, z + 3, 2.9, 1.9, 5, "#e8e0ea"); bx(g, "plain", x, 4.4, z + 2.2, 2.5, 1.5, 2.6, "#f6f0f4"); [bx(g, "glasslit", x + u, 5.0, z + .88, .5, .55, .06, "#ffe2a0") for u in (-.75, 0, .75)]; [bx(g, "glasslit", x + s * 1.46, 3.2, z + 1.4 + 1.1 * k, .06, .45, .45, "#ffe2a0") for s in (-1, 1) for k in range(4)]
        g.cyl("plain", (x, 4.4, z + 4.6), (x, 7.2, z + 4.8), .62, "#c8442e", n=14); g.cyl("plain", (x, 6.5, z + 4.75), (x, 7.0, z + 4.78), .64, "#2a2434", n=14); g.cyl("plain", (x, 2.4, z - 3.6), (x, 8, z - 3.6), .1, "#4a4458", n=7); [g.cyl("plain", (x, 7.8, z - 3.6), (x + u, 2.9, z - 3.6 + v), .025, "#4a4458", n=4) for u, v in ((-1.4, -2), (1.4, -2), (-1.4, 2), (1.4, 2))]; [bx(g, "wood", x + u, 2.55, z - 2 - k * 1.3, .9, .8, 1, "#b8824a") for k in range(3) for u in (-.6, .5)]
    else: # bedsheets on a washing line, held up by broom handles
        cols = ["#fdf6ea", "#f2a0a0", "#8fc0e8", "#fdf6ea", "#f6d67a"]
        for s in (-1, 1):
            for k in range(6): zz = z - L * .45 + k * L * .18; g.cyl("plain", (x + s * 1.9, -.3, zz), (x + s * 1.9, 3.0, zz), .06, ST, n=6)
            for k in range(5):
                a, b = z - L * .45 + k * L * .18, z - L * .45 + (k + 1) * L * .18
                for j in range(4): u, v = a + (b - a) * j / 4, a + (b - a) * (j + 1) / 4; q = lambda t, y: (x + s * (1.95 + .16 * math.sin(t * 5)), y - .22 * math.sin(PI * (t - a) / (b - a)), t); P = [q(u, .1), q(v, .1), q(v, 2.95), q(u, 2.95)]; g.poly("plain", P, cols[(k + (s > 0)) % 5]); g.poly("plain", P[::-1], cols[(k + (s > 0)) % 5])
        bx(g, "plain", x, 2.5, z + 3, 2.9, 1.9, .1, CB); bx(g, "plain", x, 2.5, z + 1.2, 2.6, 2.6, .1, CB); [bx(g, "plain", x + u, 3.9, z + 1.13, .5, .6, .03, "#6a4a2c") for u in (-.75, 0, .75)]; bx(g, "plain", x, 5.0, z + 3, .8, 2.2, .1, "#c8442e"); g.cyl("plain", (x, 2, z + 3.1), (x, 7, z + 3.1), .06, ST, n=6)
        [g.cyl("plain", (x, 2.0, zz), (x, 5.4, zz), .06, ST, n=6) for zz in (z - 3.6, z + 6)]
    for k in range(9): B.append([x - 2.1, 3.1, z - L * .42 + k * L * .1, .3 + z / 110]); B.append([x + 2.1, 3.1, z - L * .42 + k * L * .1, .32 + z / 110])
def crane(g, x, z, h, real):
    c = "#d8a02e" if real else ST; r = .16 if real else .07; f = lambda a, b, k=1: g.cyl("plain", a, b, r * k, c, n=5)
    for s in (-1, 1): [f((x + s * 1.3, .9, z + t), (x + s * .45, h * .62, z + t * .4)) for t in (-1.2, 1.2)]; f((x + s * 1.1, h * .2, z - 1), (x - s * .8, h * .42, z - .8), .7)
    bx(g, "plain", x, h * .6, z, 1.9, 1.5, 1.9, "#e8b83e" if real else CB); bx(g, "glasslit" if real else "plain", x, h * .64, z - .97, 1.2, .7, .05, "#ffe2a0" if real else "#6a4a2c")
    a, b = np.array([x, h * .6 + 1.4, z]), np.array([x + 7.5, h, z - 1.5]); [f(a + [0, o, 0], b + [0, o * .3, 0]) for o in (0, .9)]; n = 9
    for k in range(n): u, v = k / n, (k + 1) / n; f(a + (b - a) * u + [0, .9 * (1 - .7 * u) * (k % 2), 0], a + (b - a) * v + [0, .9 * (1 - .7 * v) * (1 - k % 2), 0], .6); q = a + (b - a) * v; B.append([float(q[0]), float(q[1] + 1.1), float(q[2]), .4 + z / 130])
    f(a, a + [-3, .8, 0]); bx(g, "plain", x - 2.8, h * .6 + 1.5, z, 1.3, 1.1, 1.3, "#5a5468" if real else CB2); g.cyl("plain", b, b - [0, 5, 0], .035, "#2a2434", n=4); bx(g, "wood", b[0], b[1] - 6, b[2], 1.3, 1, 1.3, "#a8743c" if real else CB2)
def houses(g, real):
    for k in range(22):
        x, w, h = -42 + k * 4.0, 3.4 + R.random(), 4 + 6 * R.random(); z = 64 + 5 * R.random(); c = R.choice(["#c8b49a", "#b89a8a", "#d8c8b0", "#a8a0b0"]) if real else R.choice([CB, "#c4935c", "#d8ab74"]); d = 5 if real else .12; bx(g, "plaster" if real else "plain", x, 0, z, w, h, d, c)
        if real: bx(g, "plain", x, h, z, w + .3, .3, d + .3, "#8a5a4a")
        else: [g.cyl("plain", (x + s, 0, z + 2.2), (x + s, h * .8, z + .1), .08, ST, n=5) for s in (-1, 1)]; bx(g, "plain", x + .5, h * .4, z - .07, w * .8, .16, .02, "#e8dcc0")
        for j in range(int(h / 1.6)):
            for u in (-1, 0, 1): R.random() > .3 and bx(g, "glasslit" if real else "plain", x + u * w * .3, .9 + j * 1.55, z - d / 2 - .03, .6, .85, .05, "#ffe2a0" if real else "#6a4a2c"); R.random() > .45 and B.append([x + u * w * .3, 1.2 + j * 1.55, z - d / 2 - .2, .7 + .3 * R.random()])
    bx(g, "slab" if real else "plain", 0, 0, 60, 100, 1.0, 7, "#8a8494" if real else CB2)
def tower(g, real):
    x, z = 28, 50; g.cyl("plaster" if real else "plain", (x, -.3, z), (x, 1.6, z), 4, "#7a7484" if real else CB2, 3.4, n=12)
    for k in range(6): r, q = 2.1 - .2 * k, 2.1 - .2 * (k + 1); g.cyl("plaster" if real else "plain", (x, 1.6 + k * 2.4, z), (x, 4.0 + k * 2.4, z), r, ("#d8483a" if k % 2 else "#f6ece0") if real else (CB if k % 2 else "#e8dcc0"), q, n=16)
    g.cyl("plain", (x, 16, z), (x, 16.3, z), 1.5, "#3a3448" if real else CB2, n=16); g.cyl("glasslit" if real else "plain", (x, 16.3, z), (x, 18, z), .8, "#fff0c0" if real else "#9ab0b8", n=12); g.cyl("plain", (x, 18, z), (x, 19.2, z), 1.1, "#d8483a" if real else "#8a94a0", .1, n=14)
def build(real, what): g = Geo(); R.seed(8); [dock(g, x, real) for x in DOCK if "d" in what]; [ship(g, *a) for a in ((-11.5, 38, real, "#4a6a9a"), (0, 27, real, "#8a3a3a"), (11.6, 44, real, "#3a7a6a")) if "s" in what]; [crane(g, x, z, h, real) for x, z, h in ((-17, 30, 14), (6, 38, 16), (-6, 50, 17)) if "c" in what]; "h" in what and houses(g, real); "t" in what and tower(g, real); return g
def bomber():
    """nose to +z, 14 m"""
    g = Geo(); C, D, Y = "#5a6474", "#3a4250", "#f0c040"; loft(g, [(0, .3, -7, .18, .3), (0, .15, -4, .55, .7), (0, 0, 0, .95, 1.05), (0, 0, 3.4, .95, 1.0), (0, -.1, 4.8, .7, .75)], C, 10); loft(g, [(0, -.1, 4.8, .7, .75), (0, -.15, 5.7, .42, .45), (0, -.2, 6.1, .08, .1)], "#bfe0f0", 10, "glass"); loft(g, [(0, 1.0, 1.4, .3, .2), (0, 1.25, 2.2, .45, .38), (0, 1.0, 3.6, .3, .2)], "#bfe0f0", 8, "glass")
    for s in (-1, 1):
        loft(g, [(s * .6, -.1, 1.4, 1.7, .22), (s * 4, .15, 1.2, 1.3, .16), (s * 8.2, .45, .8, .6, .06)], C, 6); loft(g, [(s * .1, .4, -6.2, .7, .08), (s * 2.9, .5, -6.4, .4, .04)], C, 6); loft(g, [(s * 3.1, .0, .4, .3, .35), (s * 3.1, -.05, 2.2, .55, .55), (s * 3.1, -.05, 3.2, .5, .5)], D, 10); g.ball("plain", (s * 3.1, -.05, 3.35), .2, Y, 8, 6)
        [g.cyl("plain", (s * 3.1, -.05, 3.3), (s * 3.1 + 1.35 * math.cos(a), -.05 + 1.35 * math.sin(a), 3.3), .07, "#20242c", n=4) for a in (.4, 2.5, 4.6)]; g.cyl("bulb", (s * 8.15, .45, .8), (s * 8.4, .45, .8), .09, "#ff5a4a" if s > 0 else "#7affa0", n=6)
    loft(g, [(0, .5, -6.3, .7, .07), (0, 2.3, -6.8, .4, .04)], C, 6); return g
def cockpit():
    """pilot's eye at 0,0,0 looking +z"""
    g = Geo(); D, F = "#2c3240", "#454e60"; [g.cyl("metal", (s * .0, .75, 1.0), (s * 1.0, -.42, 1.0), .035, F, n=6) for s in (-1, 1)]; g.cyl("metal", (0, .75, 1.0), (0, -.42, 1.02), .03, F, n=6); g.cyl("metal", (-1.1, -.42, 1.0), (1.1, -.42, 1.0), .05, F, n=6); g.cyl("metal", (-1.1, .72, .95), (1.1, .72, .95), .06, F, n=6)
    bx(g, "plain", 0, -1.15, .95, 2.4, .72, .3, D); r = ["#f6ecd0", "#ffb84a", "#f6ecd0", "#8fd0c0"]
    for k in range(8): x, y = -.78 + (k % 4) * .52, -.60 - .28 * (k // 4); g.cyl("metal", (x, y, .82), (x, y, .78), .12, "#8a94a4", n=16); g.cyl("plain", (x, y, .79), (x, y, .77), .10, r[k % 4], n=16); a = 2.4 * R.random(); g.cyl("plain", (x, y, .765), (x + .08 * math.cos(a), y + .08 * math.sin(a), .765), .008, "#2a1c28", n=4)
    for a in np.linspace(.35 * PI, 2.65 * PI, 13)[:-1]: b = a + 2.3 * PI / 12; g.cyl("plain", (.24 * math.cos(a), -.62 + .24 * math.sin(a), .5), (.24 * math.cos(b), -.62 + .24 * math.sin(b), .5), .032, "#1c1a26", n=6)
    g.cyl("metal", (0, -.62, .5), (0, -1.1, .8), .05, F, n=6); return g
def corridor():
    """walk towards +z, 2.4 wide; the lit wrong door is on the right wall (-x) at z 5, the bathroom door at the end"""
    g = Geo(); W, F = "#8a9ac0", "#a8683c"; bx(g, "wood", 0, -.1, 4, 2.6, .1, 9, F); bx(g, "plain", 0, 3, 4, 2.6, .1, 9, "#d8d8e8"); bx(g, "plain", 1.3, 0, 4, .1, 3, 9, W); bx(g, "plain", 0, 0, 8.5, 2.6, 3, .1, W); bx(g, "plain", -1.3, 0, 1.75, .1, 3, 4.5, W); bx(g, "plain", -1.3, 0, 7, .1, 3, 3, W); bx(g, "plain", -1.3, 2.35, 4.75, .1, .65, 1.5, W); bx(g, "plain", 0, 0, 1.0, .9, .012, 14, "#b83a4a")
    [bx(g, "wood", -1.24, 0, z, .1, 2.4, .1, "#f6ece0") for z in (4.0, 5.5)]; bx(g, "wood", -1.24, 2.35, 4.75, .1, .1, 1.6, "#f6ece0"); bx(g, "wood", 0, 0, 8.4, 1.0, 2.2, .08, "#6a4a3a"); g.ball("metal", (.36, 1.05, 8.3), .05, "#ffd23c", 8, 6); [bx(g, "wood", 1.23, 1.35, z, .05, .7, .55, "#d8a83c") for z in (3, 5, 6.6)]; [bx(g, "plain", 1.2, 1.41, z, .05, .58, .43, c) for z, c in ((3, "#7ab0d0"), (5, "#d89a7a"), (6.6, "#9ac08a"))]
    # the bright room behind: tiles and a shower curtain
    bx(g, "plain", -2.7, 0, 5.9, 2.8, 3, .1, "#e8f4f4"); bx(g, "plain", -3.6, 0, 4.75, .1, 3, 2.4, "#d8ecf0"); bx(g, "plain", -2.6, -.1, 4.75, 2.6, .1, 2.4, "#f0f8f8"); bx(g, "plain", -2.7, 0, 5.4, 1.7, .55, .8, "#ffffff"); [bx(g, "plain", -3.4 + .16 * k, .5, 5.05 + .04 * (k % 2), .15, 1.9, .03, "#ff9ab0" if k % 2 else "#ffe0e8") for k in range(5)]; g.cyl("metal", (-3.5, 2.4, 5.05), (-1.9, 2.4, 5.05), .025, "#d8dee6", n=6); return g
def switch():
    g = Geo(); bx(g, "metal", 0, 0, .12, 1.15, 1.7, .3, "#c8323c"); bx(g, "plain", 0, .1, -.05, .95, 1.5, .05, "#e8504a"); bx(g, "plain", 0, .3, -.085, .16, 1.1, .03, "#2a2438"); [g.cyl("metal", (x, y, -.06), (x, y, -.1), .05, "#ffd0a0", n=8) for x in (-.4, .4) for y in (.2, 1.5)]; [g.cyl("plain", (x, -.0, .15), (x, -.5, .15), .05, "#2a2438", n=7) for x in (-.3, 0, .3)]; return g
def lever(): g = Geo(); [g.cyl("metal", (s * .09, 0, 0), (s * .09, 0, -.62), .035, "#dfe6ee", n=8) for s in (-1, 1)]; g.cyl("plain", (-.30, 0, -.62), (.30, 0, -.62), .085, "#ffd23c", n=12); return g
M = {"port": lambda: build(1, "dscht"), "fake_d": lambda: build(0, "d"), "fake_s": lambda: build(0, "s"), "fake_c": lambda: build(0, "c"), "fake_h": lambda: build(0, "h"), "fake_t": lambda: build(0, "t"), "bomber": bomber, "cockpit": cockpit, "corridor": corridor, "switch": switch, "lever": lever}
for n in sys.argv[1:] or M:
    g = M[n](); n == "port" and json.dump([[round(v, 2) for v in b] for b in B], open("bulbs.json", "w")); A = g.arrays(); bake(A, 16, 1.6 if n[:4] in ("port", "fake") else .4, .7, skip=("bulb",)); save(A, n + ".bin")
