"""Film "glue": gl_hall throne room (x -6.5..6.5, back wall z -2.6 with two open windows, front wall z 15 with the big door opening x -1.6..1.6 y 0..4.4; throne stands on the dais y .6 at 0,.6,-.6 and looks to +z), gl_throne, gl_leaf door leaf (hinge at 0, 1.6 towards +x), gl_crown, gl_bucket, gl_paper pile 1 m, gl_curt curtain (centre top y 5, 2.2 wide),
gl_land hills, road and forest outside with the castle front on z 0 (faces +z, gate opening x -1.7..1.7, y 0..4), gl_gate gate leaf (hinge at 0, 1.7 towards +x), gl_log ram, gl_horse (front +z), gl_chair beach chair, gl_brolly, gl_key, gl_desk. python3 glue.py [name...]"""
import sys; from room import *
R = random.Random(4); ST, ST2, WOOD = "#cfc6d0", "#a89cac", "#7a4a2c"
def candle(g, x, y, z, s=1): g.cyl("plain", (x, y, z), (x, y + .16 * s, z), .03 * s, CREAM, n=8); ell(g, (x, y + .21 * s, z), (.022 * s, .05 * s, .022 * s), "#ffd050", 8, 6, "bulb")
def armor(g, x, z, ry=0):
    g.push(x, 0, z, ry); C = "#9aa8bc"; wb(g, "stone", 0, 0, 0, .8, .22, .8, ST2, .03, .3); [sl(g, [(s * .13, .22, 0, .09, .10), (s * .13, .6, 0, .08, .08), (s * .13, .66, 0, .10, .10), (s * .13, 1.05, 0, .12, .12)], C, 12, 3, "gloss") for s in (-1, 1)]
    sl(g, [(0, 1.0, 0, .22, .16), (0, 1.25, 0, .24, .18), (0, 1.55, 0, .30, .20), (0, 1.72, 0, .16, .13)], C, 16, 4, "gloss"); [ell(g, (s * .33, 1.60, 0), (.13, .11, .13), lite(C, .2), 12, 8, "gloss") for s in (-1, 1)]; [tube(g, [(s * .36, 1.56, 0), (s * .42, 1.25, .04), (s * .30, 1.05, .20)], .055, C, 8, 4, "gloss") for s in (-1, 1)]
    ell(g, (0, 1.95, 0), (.17, .22, .19), lite(C, .15), 16, 10, "gloss"); wb(g, "plain", 0, 1.93, .18, .24, .035, .04, K, .005); sl(g, [(0, 2.14, 0, .03, .03), (0, 2.36, -.06, .07, .09), (0, 2.34, -.24, .05, .07), (0, 2.16, -.34, .02, .03)], RED, 10, 4, "leaf"); g.cyl("wood", (-.34, .22, .24), (-.34, 2.7, .24), .022, WOOD, n=7); g.cyl("gloss", (-.34, 2.7, .24), (-.34, 3.0, .24), .06, C, .005, n=8); g.pop()
def hall():
    g = Geo(); X, Z0, Z1, H = 6.5, -2.6, 15, 7.6
    for i in range(13):
        for j in range(18): fl(g, "marble", -X + i, -X + i + 1, Z0 + j * .98, Z0 + j * .98 + .98, 0, ["#e6dcd0", "#5a5a88"][(i + j) % 2], (2, 2))
    for j in range(12): a = 1.6 + j * 1.12; fl(g, "leaf", -1.3, 1.3, a, a + 1.12, .015, "#a8263a", (5, 2), .8); [fl(g, "leaf", u, u + .09, a, a + 1.12, .02, ORO, (1, 2), .8) for u in (-1.18, 1.09)]
    # dais, carpet on the steps
    for k in range(3): wb(g, "stone", 0, .2 * k, -.9 - .0, 6.4 - 1.1 * k, .20, 3.4 + 1.4 - .75 * k * 1.3, lite(ST, .12 * k), .03, .4)
    fl(g, "leaf", -1.0, 1.0, -1.6, .56, .612, "#a8263a", (5, 5), .8); [wb(g, "leaf", 0, .2 * k + .004, [1.50, 1.01, .52][k] + .012, 2.0, .20, .03, "#a8263a", .004, .1) for k in range(3)]; [fl(g, "leaf", -1.0, 1.0, z, z + .5, y, "#a8263a", (4, 2), .8) for z, y in ((1.02, .212), (.53, .412))]
    # back wall with two windows
    W = [(-4.1, 1.0), (4.1, 1.0)]; Y0, Y1 = 1.5, 5.4; C = "#aaa4b8"
    xs = [-X, -5.1, -3.1, 3.1, 5.1, X]
    for a, b in ((-X, -5.1), (-3.1, 3.1), (5.1, X)): wzb(g, "stone", a, b, 0, H, Z0, C, (max(3, int((b - a) * 1.4)), 10), 2)
    for s in (-1, 1):
        a, b = sorted((s * 3.1, s * 5.1)); wzb(g, "stone", a, b, 0, Y0, Z0, C, (4, 3)); wzb(g, "stone", a, b, Y1, H, Z0, C, (4, 4)); [wb(g, "stone", s * 4.1 + u * 1.04, Y0 - .1, Z0 + .06, .22, Y1 - Y0 + .3, .5, lite(ST, .2), .04, .4) for u in (-1, 1)]; wb(g, "stone", s * 4.1, Y0 - .22, Z0 + .10, 2.6, .2, .7, lite(ST, .25), .04, .4); wb(g, "stone", s * 4.1, Y1, Z0 + .06, 2.4, .24, .5, lite(ST, .2), .04, .4); wb(g, "plain", s * 4.1, Y0, Z0, .08, Y1 - Y0, .10, K, .01); [wb(g, "plain", s * 4.1, y, Z0, 2.0, .07, .10, K, .01) for y in (2.8, 4.1)]
    # side walls, columns, banners, armours
    for s in (-1, 1):
        wx(g, "stone", s * X, 0, H, Z0, Z1, C, (24, 10), -s)
        for z in (-1.9, 2.6, 7.1, 11.6): wb(g, "stone", s * 5.4, 0, z, 1.1, .5, 1.1, ST, .06, .4); lathe(g, (s * 5.4, .5, z), [(.46, 0), (.40, .25), (.40, 5.2), (.48, 5.5)], ST, 18, "marble"); wb(g, "stone", s * 5.4, 6.0, z, 1.2, .45, 1.2, lite(ST, .15), .06, .4)
        for k, z in enumerate((4.8, 9.3)): # banner with a gold crown
            wb(g, "leaf", s * (X - .10), 2.6, z, .05, 3.6, 1.6, ["#a8263a", "#2a4a8a"][k], .01, .15); g.cyl("wood", (s * (X - .12), 6.25, z - 1.0), (s * (X - .12), 6.25, z + 1.0), .05, ORO, n=8); g.poly("leaf", [(s * (X - .13), 2.6, z - s * -.8), (s * (X - .13), 2.6, z + s * -.8), (s * (X - .13), 1.9, z), (s * (X - .13), 1.9, z)], ["#a8263a", "#2a4a8a"][k]); [wb(g, "gloss", s * (X - .15), 4.2, z + u * .3, .03, .7 if u else .85, .2, ORO, .02) for u in (-1, 0, 1)]; wb(g, "gloss", s * (X - .15), 4.0, z, .03, .22, .86, ORO, .02)
            armor(g, s * 5.3, z, -s * PI / 2)
        for z in (.4, 7.1): tube(g, [(s * (X - .1), 2.6, z), (s * (X - .45), 2.5, z), (s * (X - .5), 2.8, z)], .035, K, 8, 4); lathe(g, (s * (X - .5), 2.8, z), [(.06, 0), (.16, .16)], K, 10); ell(g, (s * (X - .5), 3.12, z), (.12, .24, .12), "#ffb040", 10, 8, "bulb")
    # front wall and door frame
    for a, b in ((-X, -1.6), (1.6, X)): wz(g, "stone", a, b, 0, H, Z1, C, (6, 10))
    wz(g, "stone", -1.6, 1.6, 4.4, H, Z1, C, (4, 4)); [wb(g, "stone", s * 1.8, 0, Z1 - .1, .5, 4.6, .6, lite(ST, .2), .05, .4) for s in (-1, 1)]; wb(g, "stone", 0, 4.4, Z1 - .1, 4.2, .5, .6, lite(ST, .2), .05, .4)
    cl(g, "wood", -X, X, Z0, Z1, H, "#8a5a3a", (12, 16)); [wb(g, "wood", 0, H - .35, z, 2 * X, .35, .4, "#5a3420", .04, .3) for z in np.arange(-1.9, 15, 2.25)]
    for z in (5.0, 10.2): # iron ring with candles
        g.cyl("plain", (0, H, z), (0, 5.0, z), .02, K, n=6); P = [(1.0 * math.cos(a), 4.9, z + 1.0 * math.sin(a)) for a in np.linspace(0, 2 * PI, 25)]; tube(g, P, .05, K, 8, 1); [candle(g, 1.0 * math.cos(a), 4.95, z + 1.0 * math.sin(a), 1.3) for a in np.arange(8) * PI / 4]; [g.cyl("plain", (0, 5.7, z), (1.0 * math.cos(a), 4.9, z + 1.0 * math.sin(a)), .012, K, n=4) for a in np.arange(4) * PI / 2]
    for s in (-1, 1): wb(g, "wood", s * 2.75, .0, 1.9, .5, .9, .5, WOOD, .04, .3); lathe(g, (s * 2.75, .9, 1.9), [(.12, 0), (.04, .06), (.03, .5), (.14, .56)], ORO, 14, "gloss"); candle(g, s * 2.75, 1.45, 1.9, 1.6)
    return g
def throne():
    g = Geo(); G = "#f0b83a"; V = "#b0283c"
    wb(g, "gloss", 0, .18, 0, 1.36, .30, 1.10, G, .05, .5); [sl(g, [(sx * .56, 0, sz * .42, .09, .09), (sx * .56, .08, sz * .42, .11, .11), (sx * .56, .2, sz * .42, .06, .06)], G, 12, 4, "gloss") for sx in (-1, 1) for sz in (-1, 1)]; wb(g, "leaf", 0, .46, .02, 1.10, .15, .98, V, .06, .2)
    wb(g, "gloss", 0, .48, -.50, 1.36, 1.75, .16, G, .05, .5); wb(g, "leaf", 0, .72, -.41, 1.02, 1.30, .08, V, .05, .2); [g.ball("gloss", (x, y, -.36), .032, G, 7, 5) for x in (-.3, 0, .3) for y in (1.0, 1.35, 1.7)]
    for s in (-1, 1): wb(g, "gloss", s * .66, .88, .04, .18, .11, 1.02, G, .04, .5); sl(g, [(s * .66, .46, .46, .07, .07), (s * .66, .7, .48, .05, .05), (s * .66, .9, .48, .08, .08)], G, 12, 4, "gloss"); g.ball("gloss", (s * .66, .94, .54), .11, lite(G, .2), 12, 8); wb(g, "gloss", s * .64, .46, -.50, .20, 2.05, .22, G, .04, .5); ell(g, (s * .64, 2.62, -.50), (.13, .15, .13), RED, 12, 9, "gloss")
    P = [(x, 2.20 + y) for x, y in ((-.55, 0), (-.40, .28), (-.22, .10), (0, .50), (.22, .10), (.40, .28), (.55, 0))]; [g.poly("gloss", [(p[0], 2.1, -.42), (q[0], 2.1, -.42), (q[0], q[1], -.42), (p[0], p[1], -.42)], G) for p, q in zip(P, P[1:])]; [g.poly("gloss", [(q[0], 2.1, -.58), (p[0], 2.1, -.58), (p[0], p[1], -.58), (q[0], q[1], -.58)], G) for p, q in zip(P, P[1:])]; [g.ball("gloss", (p[0], p[1] + .04, -.5), .065, "#5fd0f0" if k % 2 else RED, 9, 7) for k, p in enumerate(P)]; return g
def leaf():
    g = Geo(); wb(g, "wood", .8, 0, 0, 1.58, 4.36, .14, "#6a3e24", .03, .3); [wb(g, "wood", .28 + .35 * k, .1, s * .08, .30, 4.16, .04, "#8a5432", .02, .3) for k in range(4) for s in (-1, 1)]; [wb(g, "plain", .8, y, s * .11, 1.5, .20, .04, K, .01, .3) for y in (.6, 2.1, 3.6) for s in (-1, 1)]; [g.ball("plain", (.16 + .32 * k, y + .10, s * .14), .04, "#8a94a8", 7, 5) for k in range(5) for y in (.6, 2.1, 3.6) for s in (-1, 1)]; [(lambda c: tube(g, [(c[0] + .13 * math.cos(a), c[1] + .13 * math.sin(a), s * .17) for a in np.linspace(0, 2 * PI, 13)], .022, "#c8a040", 6, 1, "gloss"))((1.38, 1.7)) for s in (-1, 1)]; return g
def crown():
    g = Geo(); r = .20; lathe(g, (0, 0, 0), [(r, 0), (r + .012, .02), (r, .04), (r + .01, .11)], "#ffc83a", 28, "gloss"); lathe(g, (0, 0, 0), [(r - .02, .11), (r - .02, .01)], "#c88a20", 28, "gloss"); ell(g, (0, .06, 0), (r - .03, .13, r - .03), "#a8263a", 16, 8, "leaf", (0, .5))
    for k in range(6):
        a = k * PI / 3; b = PI / 6 * .92; P = [(math.cos(a + u), math.sin(a + u)) for u in (-b, 0, b)]; tip = (1.12 * r * P[1][0], .30, 1.12 * r * P[1][1]); g.poly("gloss", [(r * P[2][0], .10, r * P[2][1]), (r * P[0][0], .10, r * P[0][1]), tip, tip], "#ffc83a"); g.poly("gloss", [(r * P[0][0], .10, r * P[0][1]), (r * P[2][0], .10, r * P[2][1]), tip, tip], "#e0a028"); g.ball("gloss", (tip[0], .315, tip[2]), .032, [RED, "#5fd0f0"][k % 2], 9, 7); g.ball("gloss", ((r + .012) * P[1][0], .06, (r + .012) * P[1][1]), .024, ["#5ae08a", RED][k % 2], 8, 6)
    return g
def bucket(): g = Geo(); lathe(g, (0, 0, 0), [(.0, .0), (.17, .0), (.24, .40), (.255, .40), (.255, .43), (.225, .43), (.16, .04)], "#9aa6b8", 24, "gloss"); [lathe(g, (0, 0, 0), [(.185 + .05 * k, .06 + .24 * k), (.20 + .05 * k, .10 + .24 * k)], "#c8d2e0", 24, "gloss") for k in (0, 1)]; wb(g, "plain", 0, .14, .215, .26, .18, .02, CREAM, .005); return g
def goo(): g = Geo(); g.cyl("gloss", (0, .0, 0), (0, .02, 0), .215, "#58d84a", n=24); return g
def paper(): g = Geo(); [wb(g, "plain", R.uniform(-.03, .03), .02 * k, R.uniform(-.03, .03), .46, .018, .62, [CREAM, "#fffdf5", "#f0e2c0", "#fffaf0"][k % 4], .003, .1) for k in range(50)]; [wb(g, "plain", .06 * (-1) ** k, .02 * k + .004, .33, .12, .010, .10, [RED, "#3a8ad8", ORO][k % 3], .001) for k in range(3, 50, 6)]; return g
def curt():
    g = Geo(); U = np.linspace(-1.1, 1.1, 45); V = np.linspace(0, 1, 13); grid(g, "leaf", [[(u, 5 - 4.86 * v, .10 * math.sin(u * 17) * (.6 + .6 * v)) for v in V] for u in U], np.array([[srgb("#a8263a") * (.82 + .28 * (math.sin(u * 17) * .5 + .5)) for v in V] for u in U]).clip(0, 1), two=True, tile=.6); g.cyl("gloss", (-1.35, 5.05, 0), (1.35, 5.05, 0), .05, ORO, n=10); [g.ball("gloss", (s * 1.38, 5.05, 0), .10, ORO, 10, 7) for s in (-1, 1)]; [tube(g, [(-1.1 + 2.2 * k / 22, .16, .10 * math.sin((-1.1 + 2.2 * k / 22) * 17) * 1.2) for k in range(23)], .035, ORO, 6, 1, "leaf")]; return g
def pine(g, x, y, z, s): g.cyl("wood", (x, y, z), (x, y + .9 * s, z), .14 * s, "#6a4430", n=7); [g.cyl("leaf", (x, y + (.6 + .75 * k) * s, z), (x, y + (1.9 + .75 * k) * s, z), (1.0 - .25 * k) * s, ["#2f7a4a", "#3a8a52", "#4a9a5a"][k], .03, n=9) for k in range(3)]
def hy(x, z): d = abs(x - 1.5 * math.sin(z * .06)); return -.055 * max(0, z - 6) - .0006 * max(0, z - 6) ** 2 * .6 + .010 * max(0, d - 4) ** 1.5 * (1 if z > 2 else .3) + .10 * math.sin(x * .3 + z * .2) * min(1, d / 5)
def land():
    g = Geo(); XS = np.concatenate([np.arange(-70, -16, 6), np.arange(-16, 16.1, 1.6), np.arange(22, 71, 6)]); ZS = np.concatenate([np.arange(-60, 0, 6), np.arange(0, 60, 2), np.arange(60, 151, 10)]); cx = lambda z: 1.5 * math.sin(z * .06)
    col = lambda x, z: srgb("#b09a80" if abs(x - cx(z)) < 2.4 else "#62a848" if (int(x // 9) + int(z // 11)) % 2 else "#7cba4c") * (1 if abs(x - cx(z)) > 3 or abs(x - cx(z)) < 2.2 else .92)
    grid(g, "leaf", [[(x, hy(x, z), z) for z in ZS] for x in XS], np.array([[col(x, z) for z in ZS] for x in XS]).clip(0, 1), tile=.12); g.m["leaf"]["n"] = [n * (1 if n[:, 1].mean() > 0 else -1) for n in g.m["leaf"]["n"]]
    # castle front
    C = "#aca4b8"
    for s in (-1, 1):
        g.box("stone", s * 7.4, 0, -1.0, 11.4, 8.4, 2.0, C); [wb(g, "stone", s * (2.3 + 1.5 * k), 8.4, -.3, .85, .9, .7, lite(C, .15), .05, .4) for k in range(7)]; wb(g, "stone", s * 7.4, 8.1, -.2, 11.6, .3, 1.0, lite(C, .2), .05, .4)
        for x, r, h in ((2.9, 1.25, 10.6), (13.6, 2.2, 13)): g.cyl("stone", (s * x, -.4, .1), (s * x, h, .1), r, lite(C, .06), r * .94, n=18); g.cyl("stone", (s * x, h, .1), (s * x, h + .5, .1), r * 1.18, lite(C, .2), n=18); [wb(g, "stone", s * x + r * 1.05 * math.cos(a), h + .5, .1 + r * 1.05 * math.sin(a), .5, .7, .5, lite(C, .2), .04, .4) for a in np.arange(8) * PI / 4]; g.cyl("wood", (s * x, h + .5, .1), (s * x, h + 3.6 + r, .1), r * .95, "#4a6a9a", .05, n=14); g.cyl("plain", (s * x, h + 3.6 + r, .1), (s * x, h + 5.0 + r, .1), .04, K, n=5); g.poly("leaf", [(s * x, h + 4.9 + r, .1), (s * x, h + 4.3 + r, .1), (s * x + 1.1, h + 4.6 + r, .1), (s * x + 1.1, h + 4.6 + r, .1)], RED); g.poly("leaf", [(s * x, h + 4.3 + r, .09), (s * x, h + 4.9 + r, .09), (s * x + 1.1, h + 4.6 + r, .09), (s * x + 1.1, h + 4.6 + r, .09)], RED)
        [(wb(g, "stone", s * x, 4.4, .02, 1.0, 1.9, .16, lite(C, .25), .03, .4), g.box("plain", s * x, 4.55, .12, .6, 1.55, .03, "#2a2236")) for x in (5.6, 8.6, 11.0)]; wb(g, "leaf", s * 6.9 + s * .2, 3.0, .08, 1.0, 3.6, .04, "#a8263a", .01); [wb(g, "stone", s * R.uniform(4.5, 12), R.uniform(.6, 7.5), .02, .8, .32, .06, lite(C, R.uniform(-.0, .3)), .02, .3) for _ in range(26)]
    wb(g, "stone", 0, 4.0, -.6, 3.6, 4.4, 1.6, C, .05, .3); [wb(g, "stone", -1.5 + .75 * k, 8.4, -.3, .5, .9, .7, lite(C, .15), .05, .4) for k in range(5)]; [wb(g, "stone", 1.95 * math.cos(a), 3.9 + .55 * math.sin(a) * 1.0, .24, .5, .42, .2, lite(C, .3), .04, .4) for a in np.linspace(.0, PI, 9)]; wb(g, "gloss", 0, 5.4, .22, 1.3, 1.5, .10, ORO, .06, .5); wb(g, "plain", 0, 5.55, .28, 1.0, 1.2, .04, "#2a4a8a", .02)
    fl(g, "slab", -1.7, 1.7, -4, .3, .02, "#a8988a", (4, 5)); [wx(g, "stone", s * 1.7, 0, 4, -4, 0, "#8a7a70", (4, 4), -s) for s in (-1, 1)]; wzb(g, "plain", -1.8, 1.8, 0, 4.2, -4, "#3a2c3c", (2, 2)); cl(g, "stone", -1.7, 1.7, -4, 0, 4, "#8a7a70")
    # trees, bushes, stones, far hills
    for k in range(120):
        x = R.choice([-1, 1]) * R.uniform(8, 60); z = R.uniform(10, 120); pine(g, x, hy(x, z) - .1, z, R.uniform(1.3, 2.5))
    for k in range(260): z = R.uniform(1.5, 48); x = cx(z) + R.choice([-1, 1]) * R.uniform(2.6, 9); y = hy(x, z); (g.ball("stone", (x, y, z), R.uniform(.08, .24), "#b0a8a8", 6, 4, .7, .4, k) if k % 4 == 0 else [g.poly("leaf", [(x + u - .05, y - .03, z), (x + u + .05, y - .03, z), (x + u * 1.8, y + R.uniform(.25, .5), z), (x + u * 1.8, y + .3, z)], ["#6aa83c", "#a8d058"][k % 2]) for u in (-.12, 0, .12)])
    [g.ball("leaf", (x, -22, 165 + 14 * (k % 2)), 44, ["#6a9a8a", "#7aa49a", "#8ab0a8"][k % 3], 18, 9, .8, .06, k) for k, x in enumerate(range(-170, 171, 40))]; return g
def gate():
    g = Geo(); wb(g, "wood", .85, 0, 0, 1.68, 4.0, .18, "#5a3420", .03, .3); [wb(g, "wood", .22 + .31 * k, .06, .10, .27, 3.86, .05, "#7a4a2c", .02, .35) for k in range(5)]; [wb(g, "plain", .85, y, .15, 1.62, .22, .05, K, .012, .35) for y in (.5, 1.9, 3.3)]; [g.ball("gloss", (.16 + .34 * k, y + .11, .19), .05, "#a8b0c0", 8, 6) for k in range(5) for y in (.5, 1.9, 3.3)]; return g
def log():
    g = Geo(); g.cyl("wood", (0, 0, -2.6), (0, 0, 2.6), .34, "#9a6a40", .36, n=16); g.cyl("wood", (0, 0, 2.6), (0, 0, 2.62), .30, "#e8c890", n=16); [g.cyl("wood", (0, 0, 2.62 + .004 * k), (0, 0, 2.63 + .004 * k), .22 - .08 * k, ["#c89a60", "#e8c890"][k % 2], n=14) for k in range(3)]; [g.cyl("plain", (0, 0, z), (0, 0, z + .14), .375, K, n=16) for z in (-1.8, 0, 1.9)]; [g.cyl("wood", (.28 * s, .1, z), (.62 * s, .35, z + .1), .06, "#8a5a34", .03, n=7) for s, z in ((1, -.9), (-1, 1.0))]; return g
def horse():
    g = Geo(); C, D, M_ = "#a8683c", "#8a5030", "#3a2420"
    sl(g, [(0, 1.18, -.78, .16, .20), (0, 1.22, -.62, .27, .30), (0, 1.17, -.2, .29, .32), (0, 1.18, .25, .28, .33), (0, 1.26, .55, .22, .30), (0, 1.40, .72, .14, .20)], C, 18, 5, belly=("#c88a58", .3)); sl(g, [(0, 1.24, .48, .18, .30), (0, 1.46, .80, .15, .24), (0, 1.70, 1.08, .125, .18), (0, 1.86, 1.24, .115, .14)], C, 16, 5)
    sl(g, [(0, 1.94, 1.14, .12, .13), (0, 1.90, 1.32, .15, .175), (0, 1.72, 1.56, .115, .135), (0, 1.54, 1.76, .11, .115), (0, 1.48, 1.86, .09, .09, "#e8c8a8")], C, 16, 5); [sl(g, [(s * .08, 2.02, 1.16, .042, .03), (s * .10, 2.17, 1.13, .038, .024), (s * .09, 2.26, 1.15, .008, .008)], D, 8, 4) for s in (-1, 1)]; [g.ball("plain", (s * .125, 1.90, 1.42), .050, "#fffaf0", 10, 7) for s in (-1, 1)]; [g.ball("plain", (s * .160, 1.90, 1.435), .026, K, 8, 6) for s in (-1, 1)]; [g.ball("plain", (s * .05, 1.52, 1.915), .018, K, 6, 5) for s in (-1, 1)]
    sl(g, [(0, 2.10, 1.24, .04, .06), (0, 2.00, 1.02, .05, .12), (0, 1.76, .78, .055, .14), (0, 1.52, .48, .03, .08)], M_, 10, 5); sl(g, [(0, 1.32, -.80, .05, .05), (0, 1.20, -1.02, .08, .08), (0, .85, -1.10, .09, .09), (0, .50, -1.06, .02, .02)], M_, 10, 5)
    for s in (-1, 1):
        sl(g, [(s * .17, 1.10, .46, .11, .13), (s * .18, .74, .52, .07, .085), (s * .18, .62, .52, .07, .075), (s * .18, .22, .58, .048, .055), (s * .18, .10, .62, .06, .07)], C, 12, 4); g.cyl("plain", (s * .18, 0, .64), (s * .18, .11, .62), .085, K, .068, n=12)
        sl(g, [(s * .17, 1.12, -.55, .14, .20), (s * .18, .80, -.52, .09, .12), (s * .18, .58, -.70, .062, .075), (s * .18, .24, -.72, .048, .055), (s * .18, .10, -.68, .06, .07)], C, 12, 4); g.cyl("plain", (s * .18, 0, -.66), (s * .18, .11, -.68), .085, K, .068, n=12)
    g.cyl("leaf", (0, 1.47, -.25), (0, 1.49, .25), .30, RED, n=14); wb(g, "leaf", 0, 1.44, -.02, .62, .09, .62, RED, .03, .3); [wb(g, "leaf", s * .305, 1.0, -.02, .03, .5, .6, RED, .01, .2) for s in (-1, 1)]; [wb(g, "leaf", s * .31, .98, -.02, .035, .06, .62, ORO, .01) for s in (-1, 1)]; tube(g, [(-.125, 1.68, 1.60), (0, 1.83, 1.57), (.125, 1.68, 1.60), (0, 1.55, 1.64), (-.125, 1.68, 1.60)], .016, "#c8a040", 6, 4); lathe(g, (0, 0, 0), [(.0, 0)] * 2, C, 4) if 0 else None; return g
def chair():
    g = Geo(); W_ = "#e8b070"
    for s in (-1, 1): wb(g, "wood", s * .42, .40, .05, .07, .07, 1.1, W_, .015, .4); g.cyl("wood", (s * .42, 0, .48), (s * .42, .46, .34), .035, W_, n=8); g.cyl("wood", (s * .42, 0, -.42), (s * .42, .46, -.20), .035, W_, n=8); g.cyl("wood", (s * .42, .42, -.38), (s * .42, 1.45, -.92), .035, W_, n=8); wb(g, "wood", s * .46, .66, .02, .12, .05, .80, W_, .015, .4); g.cyl("wood", (s * .46, .42, .30), (s * .46, .68, .30), .028, W_, n=7)
    for k in range(7): c = ["#fbf6ea", "#3aa0d0"][k % 2]; wb(g, "leaf", 0, .43, -.32 + .13 * k, .80, .035, .13, c, .008, .1)
    for k in range(8): t = (k + .5) / 8; c = ["#3aa0d0", "#fbf6ea"][k % 2]; y0, z0 = .46 + 1.0 * k / 8, -.36 - .52 * k / 8; y1, z1 = .46 + 1.0 * (k + 1) / 8, -.36 - .52 * (k + 1) / 8; [g.poly("leaf", q, c, tile=.8) for q in ([(-.40, y0, z0), (.40, y0, z0), (.40, y1, z1), (-.40, y1, z1)], [(.40, y0, z0 - .02), (-.40, y0, z0 - .02), (-.40, y1, z1 - .02), (.40, y1, z1 - .02)])]
    return g
def brolly():
    g = Geo(); g.cyl("wood", (0, 0, 0), (0, 2.7, 0), .035, CREAM, n=8)
    for k in range(10): a, b = k * PI / 5, (k + 1) * PI / 5; c = [RED, CREAM][k % 2]; P = [(1.45 * math.cos(a), 2.05, 1.45 * math.sin(a)), (1.45 * math.cos(b), 2.05, 1.45 * math.sin(b)), (.75 * math.cos(b), 2.52, .75 * math.sin(b)), (.75 * math.cos(a), 2.52, .75 * math.sin(a))]; Q = [P[3], P[2], (0, 2.72, 0), (0, 2.72, 0)]; [g.poly("leaf", q, c, tile=.8) for q in (P[::-1], P, Q[::-1] if 0 else [Q[1], Q[0], Q[2], Q[2]], [Q[0], Q[1], Q[2], Q[2]])]
    g.ball("gloss", (0, 2.76, 0), .06, ORO, 8, 6); return g
def table(): g = Geo(); g.cyl("wood", (0, 0, 0), (0, .5, 0), .05, WOOD, n=8); g.cyl("wood", (0, .5, 0), (0, .55, 0), .30, "#e8b070", n=22); lathe(g, (0, .55, 0), [(.05, 0), (.015, .02), (.015, .12), (.09, .18), (.10, .34)], "#ff9a4a", 16, "gloss"); g.cyl("plain", (.03, .75, 0), (.09, 1.08, 0), .012, RED, n=6); g.cyl("plain", (-.10, .90, .0), (-.10, .90, .02), .07, "#f8e048", n=14); return g
def key(): g = Geo(); g.cyl("gloss", (0, 0, 0), (0, 0, .42), .028, ORO, n=10); tube(g, [(.10 * math.cos(a), .10 * math.sin(a), -.08) for a in np.linspace(0, 2 * PI, 15)], .026, ORO, 8, 1, "gloss"); [wb(g, "gloss", .07, -.02, z, .12, .045, .04, ORO, .008) for z in (.30, .39)]; return g
def desk():
    g = Geo(); wb(g, "wood", 0, .74, 0, 2.2, .09, .95, "#a8683c", .03, .35); [wb(g, "wood", s * .95, 0, z, .12, .74, .12, WOOD, .02, .3) for s in (-1, 1) for z in (-.36, .36)]; wb(g, "wood", 0, .30, .42, 1.8, .44, .04, "#8a5432", .02, .3); lathe(g, (.62, .83, .1), [(.07, 0), (.08, .06), (.04, .12)], K, 14); candle(g, -.85, .83, .2, 1.5); return g
M = {k: globals()[k] for k in "hall throne leaf crown bucket goo paper curt land gate log horse chair brolly table key desk".split()}
if __name__ == "__main__": build(M, "gl_", ("hall", "land"), sys.argv[1:])
