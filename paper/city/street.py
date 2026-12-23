"""Props for "The Empty Window": window (win), fire truck (fire), one ladder section (rung), hot dog cart (cart), film camera (cine), professor's room (lab_a, lab_b), meadow (meadow), front door (door). python3 street.py [name...]"""
import sys, random; from geo import *
R = random.Random(5); rb = lambda g, m, x, y, z, w, h, d, c, **k: g.box(m, x, y, z, w, h, d, c, **k); PI = math.pi
def out(name, g, n=20, dist=1.6, amt=.8, skip=("bulb",)): A = g.arrays(); bake(A, n, dist, amt, skip=skip); save(A, name + ".bin")
def win():
    """the window everybody stares at: centre of the sill at 0,0,0, looks to +z, 1.7 wide, 2.1 high"""
    g = Geo(); Y, T = "#ffdc66", "#1f8f86"
    for s in (-1, 1): rb(g, "plain", s * .92, -.05, .06, .17, 2.3, .2, Y); rb(g, "wood", s * 1.32, .0, .09, .58, 2.1, .07, T); [rb(g, "wood", s * 1.32, .12 + .17 * k, .135, .44, .09, .03, "#2fb0a4") for k in range(11)]
    rb(g, "plain", 0, 2.16, .06, 2.02, .2, .22, Y); rb(g, "wood", 0, 2.34, .1, 2.3, .12, .34, "#fff1c8"); rb(g, "wood", 0, -.17, .14, 2.3, .16, .44, "#fff1c8"); rb(g, "plain", 0, 1.06, .0, 1.7, .09, .08, Y)
    out("win", g, 24, .7)
def truck():
    """front = +z, ladder base at (0, 2.35, -1.2)"""
    g = Geo(); C, W, K = "#e0242a", "#fff6e6", "#2a2430"
    rb(g, "metal", 0, .55, -.9, 2.3, 1.45, 5.6, C, tile=5); rb(g, "plain", 0, 1.18, -.9, 2.34, .2, 5.62, W); rb(g, "metal", 0, .5, 2.75, 2.3, 2.15, 1.9, C, tile=5); rb(g, "plain", 0, 1.18, 2.75, 2.34, .2, 1.92, W); rb(g, "plain", 0, 2.65, 2.75, 2.2, .1, 1.8, W)
    rb(g, "glass", 0, 1.62, 3.71, 1.95, .82, .03, "#cfe4f0"); [rb(g, "glass", s * 1.16, 1.62, 2.95, .03, .78, 1.0, "#cfe4f0") for s in (-1, 1)]; rb(g, "plain", 0, 1.62, 3.72, .07, .84, .05, C)
    rb(g, "metal", 0, .42, 3.78, 2.35, .3, .22, "#dfe6ee"); [g.cyl("metal", (s * .78, .98, 3.7), (s * .78, .98, 3.78), .19, "#dfe6ee", n=18) for s in (-1, 1)]; [g.cyl("bulb", (s * .78, .98, 3.78), (s * .78, .98, 3.79), .145, "#fff2c0", n=18) for s in (-1, 1)]
    for k in range(7): rb(g, "metal", -.36 + .12 * k, .8, 3.72, .05, .42, .03, "#dfe6ee")
    for s in (-1, 1):
        for z in (2.45, -1.5, -2.75): g.cyl("plain", (s * .92, .5, z), (s * 1.2, .5, z), .5, K, n=22); g.cyl("metal", (s * 1.2, .5, z), (s * 1.215, .5, z), .27, "#dfe6ee", n=18); g.cyl("plain", (s * 1.215, .5, z), (s * 1.23, .5, z), .1, C, n=12)
        for k in range(4): z = 1.05 - 1.2 * k; rb(g, "metal", s * 1.16, 1.42, z, .03, .5, 1.05, "#c81c24" if k % 2 else "#d8dee6"); rb(g, "plain", s * 1.185, 1.6, z + .36, .03, .05, .14, "#ffd23c")
        rb(g, "metal", s * 1.02, 2.0, -.9, .1, .28, 5.4, "#dfe6ee"); [g.cyl("plain", (s * 1.18, .86, -.1 - .55 * k), (s * 1.2, .86, -.1 - .55 * k), .17, "#e8c46a", n=16) for k in range(3)]
    g.cyl("metal", (0, 2.0, -1.2), (0, 2.25, -1.2), .75, "#5a6272", .62, n=22); rb(g, "metal", 0, 2.25, -1.2, .95, .34, .8, C)
    [g.cyl("plain", (-.62 + .14 * k, 2.05, .9), (-.62 + .14 * k, 2.05, 1.65), .065, "#e8c46a", n=10) for k in range(10)]
    out("fire", g, 24, 1.2)
def rung():
    """one ladder section along +y, 3.6 m, rungs face +z"""
    g = Geo(); [rb(g, "metal", s * .33, 0, 0, .07, 3.6, .12, "#e6ecf2") for s in (-1, 1)]; [rb(g, "metal", 0, .18 + .36 * k, 0, .62, .05, .06, "#b8c2d0") for k in range(10)]; out("rung", g, 12, .4, .5)
def cart():
    g = Geo(); C = "#e0242a"
    rb(g, "metal", 0, .62, 0, 1.7, .62, .8, "#e8eef4"); rb(g, "plain", 0, .66, .41, 1.66, .2, .03, C); rb(g, "plain", 0, 1.0, .41, 1.66, .2, .03, "#ffd23c"); rb(g, "metal", 0, 1.24, 0, 1.84, .06, .94, "#f6f8fb"); rb(g, "metal", -.45, 1.3, -.05, .7, .1, .56, "#9aa4b2")
    for k in range(5): g.cyl("plain", (-.7 + .12 * k, 1.43, -.22), (-.7 + .12 * k, 1.43, .14), .045, "#c8512c", n=10)
    for x, c in ((.35, "#ffd23c"), (.52, "#e0242a")): g.cyl("plain", (x, 1.3, .2), (x, 1.52, .2), .055, c, n=12); g.cyl("plain", (x, 1.52, .2), (x, 1.62, .2), .03, c, .008, n=8)
    for s in (-1, 1): g.cyl("plain", (s * .55, .34, .36), (s * .55, .34, .46), .34, "#2a2430", n=24); g.cyl("metal", (s * .55, .34, .46), (s * .55, .34, .47), .2, "#dfe6ee", n=18); g.cyl("plain", (s * .55, .34, -.46), (s * .55, .34, -.36), .34, "#2a2430", n=24)
    g.cyl("metal", (.72, 1.3, -.3), (.72, 2.62, -.3), .03, "#dfe6ee", n=8); n = 10; c = (.5, -.2)
    for k in range(n): # umbrella
        a, b = 2 * PI * k / n, 2 * PI * (k + 1) / n; P = lambda t, r, y: (c[0] + r * math.cos(t), y, c[1] + r * math.sin(t)); col = C if k % 2 else "#ffd23c"
        for r0, r1, y0, y1 in ((.02, .7, 2.95, 2.78), (.7, 1.25, 2.78, 2.45)): Q = [P(a, r1, y1), P(b, r1, y1), P(b, r0, y0), P(a, r0, y0)]; g.poly("bulb", Q[::-1], "#a83034" if k % 2 else "#d8a848"); g.poly("plain", Q, col)
        Q = [P(a, 1.25, 2.3), P(b, 1.25, 2.3), P(b, 1.25, 2.45), P(a, 1.25, 2.45)]; g.poly("plain", Q[::-1], col); g.poly("plain", Q, col)
    out("cart", g, 24, .9)
def cine():
    """old film camera on a tripod, lens towards +z, lens axis at y 1.55"""
    g = Geo(); K, M = "#6f7694", "#eef3f8"
    rb(g, "metal", 0, 1.38, 0, .26, .36, .5, K, tile=9); g.cyl("metal", (0, 1.55, .25), (0, 1.55, .46), .085, M, n=18); g.cyl("metal", (0, 1.55, .46), (0, 1.55, .52), .115, K, n=18); g.cyl("glass", (0, 1.55, .52), (0, 1.55, .525), .085, "#7fb4e8", n=18); rb(g, "metal", 0, 1.44, -.29, .1, .1, .1, M)
    for z in (-.13, .2): g.cyl("metal", (-.05, 1.94, z - .0), (.05, 1.94, z), .19, "#565c78", n=26); g.cyl("metal", (.05, 1.94, z), (.056, 1.94, z), .13, "#e8b84a", n=22); g.cyl("metal", (-.056, 1.94, z), (-.05, 1.94, z), .13, "#e8b84a", n=22)
    g.cyl("bulb", (.135, 1.66, .18), (.14, 1.66, .18), .022, "#ff3a2a", n=10); rb(g, "metal", 0, 1.3, 0, .16, .08, .16, M)
    for k in range(3): a = 2 * PI * k / 3 + .5; g.cyl("wood", (0, 1.32, 0), (.5 * math.cos(a), 0, .5 * math.sin(a)), .03, "#b8763f", n=8)
    out("cine", g, 24, .5)
def lab():
    """the room behind the window. Window wall at z 0 (opening x -.85...85, y .95..3.05), room goes to z -5.4, floor y 0, x -4.2..1.35. Camera sits deep in the room and looks to +z, or the other way round."""
    a, b = Geo(), Geo(); X0, X1, H, D = -4.2, 1.35, 3.25, 5.4; W, F = "#3f4a78", "#8a5a3a"; q = lambda P, c, m="plain", nv=(12, 8): a.poly(m, P, c, nv=nv)
    q([(-.85, 0, 0), (X0, 0, 0), (X0, H, 0), (-.85, H, 0)], W); q([(X1, 0, 0), (.85, 0, 0), (.85, H, 0), (X1, H, 0)], W, nv=(3, 8)); q([(.85, 0, 0), (-.85, 0, 0), (-.85, .95, 0), (.85, .95, 0)], W, nv=(5, 4)); q([(.85, 3.05, 0), (-.85, 3.05, 0), (-.85, H, 0), (.85, H, 0)], W, nv=(5, 1))
    q([(X0, 0, 0), (X0, 0, -D), (X0, H, -D), (X0, H, 0)], W); q([(X1, 0, -D), (X1, 0, 0), (X1, H, 0), (X1, H, -D)], W); q([(X0, 0, -D), (X1, 0, -D), (X1, H, -D), (X0, H, -D)], W); a.poly("wood", [(X0, 0, 0), (X1, 0, 0), (X1, 0, -D), (X0, 0, -D)], F, tile=2.2, nv=(16, 16)); q([(X0, H, -D), (X1, H, -D), (X1, H, 0), (X0, H, 0)], "#5a6490")
    for s in (-1, 1): rb(a, "plain", s * .9, .9, -.05, .12, 2.2, .16, "#ffdc66")
    rb(a, "plain", 0, 3.03, -.05, 1.92, .12, .16, "#ffdc66"); rb(a, "plain", 0, .86, -.09, 2.0, .1, .3, "#ffdc66"); rb(a, "plain", 0, 1.98, .0, 1.7, .06, .06, "#ffdc66"); [rb(a, "wood", x, .0, z, w, .14, d, "#2c3358") for x, z, w, d in ((X0 + .04, -D / 2, .06, D), (X1 - .04, -D / 2, .06, D), ((X0 + X1) / 2, -D + .04, X1 - X0, .06))]
    # back wall: blackboard; left wall: shelves with film cans; desk with a green lamp
    rb(a, "wood", -1.5, .95, -D + .06, 3.5, 1.85, .08, "#b8763f"); a.poly("plain", [(-3.17, 1.03, -D + .105), (.17, 1.03, -D + .105), (.17, 2.72, -D + .105), (-3.17, 2.72, -D + .105)], "#1f4a40", nv=(14, 8)); rb(a, "wood", -1.5, .9, -D + .16, 3.3, .05, .14, "#b8763f"); [rb(a, "plain", -2.6 + .5 * k, .95, -D + .17, .12, .03, .03, "#fffaf0") for k in range(5)]
    for y in (1.05, 1.75, 2.45):
        rb(b, "wood", X0 + .22, y, -2.6, .4, .05, 2.4, "#b8763f")
        for k in range(9): r = R.uniform(.1, .17); z = -3.65 + .26 * k; g_ = R.random(); (b.cyl("metal", (X0 + .1, y + .05 + r, z), (X0 + .34, y + .05 + r, z), r, R.choice(["#c8d0dc", "#e8b84a", "#9aa8bc"]), n=18) if g_ < .6 else rb(b, "plain", X0 + .22, y + .05, z, .28, R.uniform(.3, .48), .16, R.choice(["#d8432f", "#2fa09a", "#fff1d6", "#6a4a9a"])))
    rb(b, "wood", -2.9, .72, -1.0, 1.7, .08, .8, "#c8864a"); [rb(b, "wood", -2.9 + s * .76, 0, -1.0 + t * .3, .08, .72, .08, "#8a5a34") for s in (-1, 1) for t in (-1, 1)]; rb(b, "wood", -2.35, .3, -1.0, .5, .42, .7, "#a86a3a"); b.cyl("metal", (-3.45, .8, -1.1), (-3.45, .84, -1.1), .13, "#e8b84a", n=16); b.cyl("metal", (-3.45, .84, -1.1), (-3.45, 1.25, -1.1), .02, "#e8b84a", n=8); b.cyl("plain", (-3.45, 1.2, -1.1), (-3.45, 1.38, -1.1), .2, "#2f8a5a", .1, n=18); b.ball("bulb", (-3.45, 1.2, -1.1), .07, "#fff0c0", 10, 8)
    for k in range(4): rb(b, "plain", -2.75, .8 + .03 * k, -.95, .5 - .02 * k, .03, .36, ["#fffaf0", "#ffe9a8", "#fffaf0", "#cfe4f4"][k])
    b.cyl("metal", (-2.25, .86, -1.05), (-2.25, .9, -1.05), .2, "#9aa8bc", n=22); b.cyl("metal", (-2.25, .9, -1.05), (-2.25, .94, -1.05), .2, "#e8b84a", n=22); b.cyl("metal", (.9, 3.25, -2.6), (.9, 2.75, -2.6), .015, "#2a2438", n=6); b.cyl("plain", (.9, 2.55, -2.6), (.9, 2.78, -2.6), .3, "#fff1d6", .08, n=20); b.ball("bulb", (.9, 2.56, -2.6), .1, "#fff0c0", 10, 8)
    rb(b, "wood", .95, 0, -4.4, .6, 1.25, .6, "#6a7690"); [rb(b, "metal", .64, .2 + .38 * k, -4.4, .03, .3, .5, "#8a96b0") for k in range(3)]; b.ball("leaf", (.95, 1.62, -4.4), .34, "#4f9a48", 12, 8, .9, .3, 3); b.cyl("plain", (.95, 1.25, -4.4), (.95, 1.45, -4.4), .15, "#d8653a", .19, n=14)
    out("lab_a", a, 20, 1.6); out("lab_b", b, 24, .9)
def meadow():
    g = Geo(); h = lambda x, z: .55 * math.sin(x * .16 + 1) * math.cos(z * .13) + .35 * math.sin(z * .21 + x * .07) + max(0, (-z - 14)) * .16 + max(0, abs(x) - 16) * .10; f = lambda x, z: h(x, z) * min(1, (abs(x) + abs(z + 0) * .7) / 7)
    n = 74; s = 1.5; C = ["#7cc04a", "#86c850", "#74b846"]
    for i in range(-n // 2, n // 2):
        for j in range(-46, 9): x, z = i * s, j * s; P = [(x, f(x, z + s), z + s), (x + s, f(x + s, z + s), z + s), (x + s, f(x + s, z), z), (x, f(x, z), z)]; g.poly("gravel", P, np.array(srgb(C[(i // 2 + j // 2) % 3])) * R.uniform(.96, 1.04), tile=6)
    for k in range(2600): # grass blades, denser near the middle
        x, z = R.gauss(0, 9), R.uniform(-20, 8); y = f(x, z); a = R.uniform(0, PI); t = R.uniform(.12, .3) * (1.3 if z > 2 else 1); w = .045; c = np.array(srgb(R.choice(["#8fd45a", "#a4e066", "#96d452", "#b4ea78"]))); dx, dz = w * math.cos(a), w * math.sin(a); l = R.uniform(-.08, .08); Q = [(x - dx, y - .02, z - dz), (x + dx, y - .02, z + dz), (x + l, y + t, z + l), (x + l, y + t, z + l)]; g.poly("plain", Q, c, ctr=(x, y - 6, z)); g.poly("plain", [Q[1], Q[0], Q[3], Q[2]], c, ctr=(x, y - 6, z))
    for k in range(90): x, z = R.gauss(0, 7), R.uniform(-12, 7); y = f(x, z) + R.uniform(.14, .26); c = R.choice(["#fffaf0", "#ffd23c", "#ff8ab0"]); [g.ball("plain", (x + .05 * math.cos(q), y, z + .05 * math.sin(q)), .038, c, 6, 4) for q in (0, 1.57, 3.14, 4.71)]; g.ball("plain", (x, y + .015, z), .03, "#f4a23c", 6, 4)
    for k in range(26): x, z = R.uniform(-46, 46), R.uniform(-58, -26); y = f(x, z); s = R.uniform(1.2, 2.0); g.cyl("wood", (x, y - .3, z), (x, y + 2 * s, z), .2 * s, "#7a5138", .12 * s, n=7); [g.ball("leaf", (x + s * .9 * math.cos(q * 2.4) * (q / 7) ** .5, y + (2.6 + .5 * R.random()) * s, z + s * .9 * math.sin(q * 2.4) * (q / 7) ** .5), s * R.uniform(.7, 1.0), np.array(srgb(R.choice(["#4f9a48", "#5fa83f", "#3f8a4a"]))) * R.uniform(.88, 1.1), 11, 7, .9, .2, R.randrange(999)) for q in range(8)]
    out("meadow", g, 10, 1.4, .7, ("bulb", "plain"))
def door():
    """street door of the building: steps, frame, canopy. Wall plane z 0, centre x 0"""
    g = Geo(); Y = "#ffdc66"; [rb(g, "stone", 0, .16 * k, .75 - .3 * k, 2.6, .16, 1.5 - .3 * k * 0, "#e8dcc8") for k in range(2)]
    rb(g, "wood", 0, .32, .06, 2.1, 2.75, .12, "#6a2a2a"); [rb(g, "wood", s * 1.05, .32, .14, .2, 2.8, .26, Y) for s in (-1, 1)]; rb(g, "wood", 0, 3.05, .14, 2.3, .22, .28, Y); [rb(g, "wood", s * .46, .4, .14, .84, 2.5, .06, "#8a3a34") for s in (-1, 1)]; [rb(g, "glasslit", s * .46, 1.45, .175, .56, 1.2, .02, "#ffe9b0") for s in (-1, 1)]; [g.ball("metal", (s * .1, 1.35, .2), .05, "#e8b84a", 10, 8) for s in (-1, 1)]
    g.poly("stripe", [(-1.5, 3.3, 1.7), (1.5, 3.3, 1.7), (1.5, 4.0, .1), (-1.5, 4.0, .1)], "#ffffff", uv=(0, 0, 1.4, 1)); g.poly("stripe", [(-1.5, 3.02, 1.7), (1.5, 3.02, 1.7), (1.5, 3.3, 1.7), (-1.5, 3.3, 1.7)], "#ffffff", uv=(0, 0, 1.4, .3)); g.poly("stripe", [(1.5, 3.3, 1.7), (-1.5, 3.3, 1.7), (-1.5, 4.0, .1), (1.5, 4.0, .1)], "#c8b0a8", uv=(0, 0, 1.4, 1))
    out("door", g, 20, .8)
def gala():
    """red carpet by night: carpet along z, facade at z -9"""
    g = Geo(); [g.poly("slab", [(-9, 0, z + 2), (9, 0, z + 2), (9, 0, z), (-9, 0, z)], "#4a3a6a", tile=2, nv=(12, 2)) for z in np.arange(-10, 10, 2)]; g.poly("plain", [(-1.6, .02, 8), (1.6, .02, 8), (1.6, .02, -5.6), (-1.6, .02, -5.6)], "#e0202c", nv=(6, 24)); [g.poly("plain", [(s * 1.5 - .06, .03, 8), (s * 1.5 + .06, .03, 8), (s * 1.5 + .06, .03, -5.6), (s * 1.5 - .06, .03, -5.6)], "#ffd23c") for s in (-1, 1)]
    for k in range(6): rb(g, "stone", 0, .2 * k, -6 - .38 * k, 9 - .1 * k, .2, 1.0, "#e8d8d0"); rb(g, "plain", 0, .2 * k + .2, -6 - .38 * k + .1, 3.2, .015, .8, "#e0202c"); rb(g, "plain", 0, .2 * k + .01, -5.49 - .38 * k, 3.2, .19, .02, "#c01824")
    for s in (-1, 1):
        for k in range(6): z = 5 - 2.0 * k; g.cyl("metal", (s * 1.95, 0, z), (s * 1.95, 1.0, z), .04, "#ffcf5a", n=12); g.ball("metal", (s * 1.95, 1.05, z), .08, "#ffcf5a", 12, 8); g.cyl("metal", (s * 1.95, 0, z), (s * 1.95, .05, z), .17, "#ffcf5a", n=16)
        for k in range(5):
            P = [(s * 1.95, .92 - .34 * math.sin(PI * q / 8), 5 - 2.0 * k - 2.0 * q / 8) for q in range(9)]; [g.cyl("plain", a, b, .045, "#b81a4a", n=8, cap=False) for a, b in zip(P, P[1:])]
        g.cyl("stone", (s * 3.0, 1.0, -8.4), (s * 3.0, 6.6, -8.4), .42, "#ffe2b8", n=20); rb(g, "stone", s * 3.0, 6.6, -8.4, 1.1, .3, 1.1, "#ffe2b8"); rb(g, "stone", s * 3.0, .9, -8.4, 1.1, .3, 1.1, "#ffe2b8")
    rb(g, "plaster", 0, 0, -9.6, 16, 11, .8, "#8a3a6a"); rb(g, "plain", 0, 1.2, -9.15, 3.6, 4.2, .1, "#ffb84a"); rb(g, "stone", 0, 6.9, -8.6, 8.4, 1.5, 1.4, "#ffe2b8"); rb(g, "plain", 0, 7.0, -7.88, 7.6, 1.3, .06, "#2a1438")
    for k in range(19): x = -4.05 + .45 * k; g.ball("bulb", (x, 6.88, -7.82), .09, "#fff0c0", 8, 6); g.ball("bulb", (x, 8.42, -7.82), .09, "#fff0c0", 8, 6)
    out("gala", g, 20, 1.6)
for f in (win, truck, rung, cart, cine, lab, meadow, door, gala): (len(sys.argv) < 2 or f.__name__ in sys.argv[1:]) and f()
