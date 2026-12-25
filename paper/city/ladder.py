"""The man with the ladder. la_gate: prison wall on z 0 (gate x -1.7..1.7, y 0..3.7), yard z 0..15, cell house with its front on z 15, road and fields at z < 0. la_leaf gate leaf (hinge at 0, 3.3 towards -x), la_wins one row of lit windows of the cell house (y 0, z 0).
la_lad ladder 8 m along x (centre 0), la_hall corridor along +z (x -2.2..2.2, z -4..14), la_det metal detector, la_lamp hanging lamp (hook at 0), la_cells cell block along +z, la_cd cell door (hinge at 0, 1.5 towards +x, front to -z),
la_cine cinema seen from the screen, la_stad goal and stands, la_ball, la_vault vault room (round hole at 0, 1.4, 0), la_gold. python3 ladder.py [name...]"""
import sys, random, os; from geo import *; from kitp import wb, lite, crate, barrel, lampost, bench, safe
_a, sys.argv = sys.argv, ["letter.py", "-"]; _s = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "letter.py")).read().split("\nM = dict(")[0]; _g = {"__file__": os.path.abspath(__file__)}; exec(_s, _g); sys.argv = _a; house, tree, tuft, hang = _g["house"], _g["tree"], _g["tuft"], _g["hang"]
R = random.Random(5); PI = math.pi; RED, ORO, K, CREAM, IRON = "#d8382e", "#f4c83c", "#2a2636", "#fbf2dc", "#4a566e"
def fl(g, m, x0, x1, z0, z1, y, c, nv, tile=2): g.poly(m, [(x0, y, z1), (x1, y, z1), (x1, y, z0), (x0, y, z0)], c, nv=nv, tile=tile)
def wz(g, m, x0, x1, y0, y1, z, c, nv, tile=2): g.poly(m, [(x1, y0, z), (x0, y0, z), (x0, y1, z), (x1, y1, z)], c, nv=nv, tile=tile) # faces -z
def wzb(g, m, x0, x1, y0, y1, z, c, nv, tile=2): g.poly(m, [(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)], c, nv=nv, tile=tile) # faces +z
def wx(g, m, x, y0, y1, z0, z1, c, nv, s, tile=2): # s = 1 faces +x, -1 faces -x
    g.poly(m, [(x, y0, z1), (x, y0, z0), (x, y1, z0), (x, y1, z1)] if s > 0 else [(x, y0, z0), (x, y0, z1), (x, y1, z1), (x, y1, z0)], c, nv=nv, tile=tile)
def barwin(g, x, y, z, w=1.2, h=1.5, s=-1): # frame, dark pane, bars; the light is in la_wins
    wb(g, "stone", x, y - .14, z + s * .03, w + .4, h + .3, .16, "#e4dcec", .03); g.box("glass", x, y, z + s * .13, w, h, .04, "#3a4670"); [g.cyl("plain", (x + u, y, z + s * .24), (x + u, y + h, z + s * .24), .045, K, n=7, cap=False) for u in (-w / 4, 0, w / 4)]; wb(g, "stone", x, y - .24, z + s * .16, w + .5, .14, .34, "#d0c4dc", .02)
def tower(g, x, z):
    g.cyl("stone", (x, 0, z), (x, 8.6, z), 1.9, "#a898b8", 1.7, n=12); g.cyl("stone", (x, 8.6, z), (x, 9.0, z), 2.3, "#d0c4dc", n=12); [g.cyl("plain", (x + 1.9 * math.cos(a), 9, z + 1.9 * math.sin(a)), (x + 1.9 * math.cos(a), 11, z + 1.9 * math.sin(a)), .07, IRON, n=6, cap=False) for a in np.arange(8) * PI / 4]; g.cyl("glasslit", (x, 9.7, z), (x, 11, z), 1.6, "#ffd890", n=12); g.cyl("stone", (x, 9, z), (x, 9.7, z), 1.75, "#8a7ca0", n=12); g.cyl("wood", (x, 11, z), (x, 12.8, z), 2.5, RED, .1, n=12)
    g.cyl("plain", (x, 9.2, z - 2.3), (x, 9.2, z - 2.0), .34, IRON, n=14); g.cyl("bulb", (x, 9.2, z - 2.32), (x, 9.2, z - 2.3), .28, "#fff6d0", n=14)
def wire(g, x0, x1, y, z):
    n = int(abs(x1 - x0) / .16); P = [(x0 + (x1 - x0) * k / n, y + .28 * math.sin(k * .9), z + .28 * math.cos(k * .9)) for k in range(n + 1)]; [g.cyl("plain", a, b, .02, "#5a6278", n=4, cap=False) for a, b in zip(P, P[1:])]
def gate():
    g = Geo(); W = "#b09cbc"
    for s in (-1, 1): # wall in courses, buttresses, coping, wire
        g.box("stone", s * 11.85, 0, 0, 20.3, 6.4, 1.0, W); wb(g, "stone", s * 11.85, 6.4, 0, 20.3, .35, 1.4, "#e0d4e8", .05); wb(g, "stone", s * 11.85, 0, 0, 20.3, .7, 1.3, "#8a7ca0", .05); [wb(g, "stone", s * x, 0, 0, .9, 6.4, 1.5, "#c4b4d0", .05) for x in (6.4, 11, 15.6, 20.2)]; wire(g, s * 2.5, s * 22, 7.05, 0); [g.cyl("plain", (s * x, 6.7, 0), (s * x, 7.4, 0), .05, IRON, n=6) for x in range(3, 22, 3)]; tower(g, s * 22.6, 0)
        wb(g, "stone", s * 2.3, 0, 0, 1.2, 5.2, 1.7, "#d0c0dc", .07); [wb(g, "stone", s * 2.3, .5 + .9 * k, 0, 1.3, .42, 1.8, "#e4d8ec", .05) for k in range(5)]; g.cyl("plain", (s * 2.3, 3.2, -1.05), (s * 2.3, 3.2, -.85), .1, K, n=8); g.ball("bulb", (s * 2.3, 3.0, -1.1), .2, "#fff0c0", 10, 8); g.ball("bulb", (s * 2.3, 3.0, 1.1), .2, "#fff0c0", 10, 8)
    wb(g, "stone", 0, 3.75, 0, 3.6, 2.9, 1.3, W, .05); wb(g, "stone", 0, 6.65, 0, 7.0, .5, 1.8, "#e4d8ec", .06); [wb(g, "stone", x, 7.15, 0, .7, .6, 1.5, "#d0c0dc", .04) for x in (-2.8, -1.4, 0, 1.4, 2.8)]
    fl(g, "slab", -24, 24, 0, 15, .01, "#c0b0b8", (36, 14)); fl(g, "gravel", -3, 3, -7, .6, .012, "#d8b898", (8, 8)); fl(g, "asphalt", -90, 90, -13, -7, .0, "#7a7084", (80, 6), 3); fl(g, "leaf", -90, 90, -7, 0, -.01, "#8cc45a", (90, 6), 3); [fl(g, "plain", x, x + 1.6, -10.1, -9.9, .012, "#f8f0d8", (1, 1)) for x in np.arange(-60, 60, 3.6)]
    for a, b, c in ((-34, -13, "#7cb858"), (-70, -34, "#e0b84c"), (-130, -70, "#6aa860")): fl(g, "leaf", -140, 140, a, b, -.02, c, (50, 8), 4)
    # yard: guard hut, benches, basketball hoop, washing line posts, painted lines
    fl(g, "plain", -1.5, -1.4, 1, 14, .02, "#fff4d8", (1, 8)); fl(g, "plain", 1.4, 1.5, 1, 14, .02, "#fff4d8", (1, 8)); g.box("wood", 5.6, 0, 3.2, 2.4, 2.9, 2.4, "#5a8a9a"); g.box("glasslit", 5.6, 1.3, 1.96, 1.6, 1.1, .06, "#ffd890"); g.box("glasslit", 4.36, 1.3, 3.2, .06, 1.1, 1.6, "#ffd890"); wb(g, "wood", 5.6, 2.9, 3.2, 3.0, .25, 3.0, RED, .06); bench(g, -5.2, 6.0); g.cyl("plain", (-8.5, 0, 8), (-8.5, 3.6, 8), .1, IRON, n=8); wb(g, "wood", -8.5, 3.1, 7.8, 1.6, 1.1, .1, CREAM, .02); [g.cyl("plain", (-8.5 + .3 * math.cos(a), 3.25, 7.45 + .3 * math.sin(a)), (-8.5 + .3 * math.cos(a + .8), 3.25, 7.45 + .3 * math.sin(a + .8)), .03, RED, n=5, cap=False) for a in np.arange(8) * PI / 4]; [barrel(g, 3.9, 0, z, .9, "#7a8aa8") for z in (5.6, 6.5)]; crate(g, -3.6, 0, 1.6, .8)
    # cell house
    g.box("brick", 0, 0, 18.5, 30, 12.4, 7, "#a86a70"); wb(g, "stone", 0, 12.4, 18.4, 30.8, .5, 7.8, "#e4d8ec", .06); wb(g, "stone", 0, 0, 15, 30.2, 1.0, .5, "#8a7ca0", .05); [wb(g, "stone", x, 0, 14.95, .8, 12.4, .5, "#c8a0a0", .04) for x in (-15, -10.2, -5.4, 5.4, 10.2, 15)]
    [barwin(g, x, y, 15) for y in (2.0, 5.4, 8.8) for x in WX if not (y == 2.0 and abs(x) < 3)]; wb(g, "stone", 0, 0, 14.9, 3.4, 4.2, .5, "#d0c0dc", .05); wb(g, "wood", 0, 0, 14.6, 2.3, 3.4, .16, "#4a5a7a", .04); [g.ball("plain", (x, y, 14.5), .06, ORO, 7, 5) for x in (-.9, -.3, .3, .9) for y in (.5, 1.6, 2.7)]
    # outside: trees, lamps, poles, village, hills
    for x in (-9, -5.2, 5.2, 9, 14): lampost(g, x, -6.4, 4.0)
    for x, z, q in ((-6.8, -3.4, 1.0), (7.2, -3.0, 1.1), (-13, -3.6, 1.2), (12.6, -3.8, .9), (-4, -18, 1.3), (5, -17, 1.5), (11, -21, 1.6), (-11, -20, 1.7), (-19, -17, 1.4), (19, -18, 1.3), (0, -25, 1.8), (-7, -30, 1.7), (9, -32, 1.8), (26, -26, 1.9), (-27, -27, 1.8)): tree(g, x, z, q)
    [tuft(g, R.uniform(-22, 22), R.uniform(-6.6, -.9), R.uniform(.2, .4)) for _ in range(70)]
    for k, x in enumerate((-32, -24, -16.5, 14, 22, 30, 38)): house(g, x, -50, [7, 6, 7][k % 3], [7, 9.6, 6.4][k % 3], ["#e8b48a", "#8fb0c8", "#f0d8a8", "#b8a0c8", "#e89a84"][k % 5], 1, k)
    [g.ball("leaf", (x, -10, -118 + 14 * (k % 2)), 34, ["#5a8a8a", "#6a94a0", "#5a7a9a"][k % 3], 16, 9, .8, .08, k) for k, x in enumerate(range(-130, 131, 32))]; [g.ball("leaf", (s * 105, -10, z), 36, "#5a8a8a", 14, 8, .8, .08, k) for s in (-1, 1) for k, z in enumerate((-70, -20, 40))]; fl(g, "leaf", -90, 90, 22, 60, -.02, "#6aa860", (20, 6), 4); fl(g, "leaf", -90, -24, 0, 22, -.02, "#7cb858", (10, 5), 4); fl(g, "leaf", 24, 90, 0, 22, -.02, "#7cb858", (10, 5), 4); return g
WX = [-12.6, -7.8, -3.0, 0, 3.0, 7.8, 12.6]
def wins(): g = Geo(); [g.box("bulb", x, 0, -.16, 1.2, 1.5, .03, "#ffd070") for x in WX]; [g.cyl("plain", (x + u, 0, -.24), (x + u, 1.5, -.24), .045, K, n=7, cap=False) for x in WX for u in (-.3, 0, .3)]; return g
def leaf():
    g = Geo(); [g.cyl("plain", (-.1 - .31 * k, .1, 0), (-.1 - .31 * k, 3.55, 0), .045, IRON, n=8) for k in range(11)]; [wb(g, "plain", -1.65, y, 0, 3.3, .14, .12, "#6a7898", .02, .4) for y in (.12, .92, 3.35)]; wb(g, "plain", -3.0, .72, 0, .34, .5, .2, ORO, .03); return g
def lad():
    g = Geo(); C = "#ffd23a"
    for s in (-1, 1): wb(g, "plain", 0, s * .235 - .06, 0, 8, .13, .08, C, .025, .6); [wb(g, "plain", e * 3.9, s * .235 - .06, 0, .24, .12, .09, RED, .015, .4) for e in (-1, 1)]
    [g.cyl("plain", (-3.6 + .36 * k, -.23, 0), (-3.6 + .36 * k, .23, 0), .036, "#ffe07a", n=7, cap=False) for k in range(21)]; return g
def hall():
    g = Geo(); H = 4.4; X = 2.4; z0, z1 = -5, 14
    for i in range(12):
        for j in range(24): fl(g, "slab", -X + .4 * i, -X + .4 * i + .4, z0 + .8 * j, z0 + .8 * j + .8, 0, ["#d8dcc8", "#6a8a86"][(i + j) % 2], (1, 2))
    for s in (-1, 1): wx(g, "plaster", s * X, 0, 1.5, z0, z1, "#4a8a80", (24, 3), -s); wx(g, "plaster", s * X, 1.5, H, z0, z1, "#e4dcc0", (24, 6), -s); wb(g, "plain", s * (X - .02), 1.46, (z0 + z1) / 2, .08, .1, z1 - z0, "#2a4a50", .01); wb(g, "plain", s * (X - .03), 0, (z0 + z1) / 2, .08, .2, z1 - z0, "#2a4a50", .01)
    g.poly("plaster", [(-X, H, z0), (X, H, z0), (X, H, z1), (-X, H, z1)], "#c8c4b4", nv=(6, 24)); [wb(g, "plain", 0, H - .3, z, 2 * X, .3, .3, "#a8a89c", .03) for z in (-2, 2, 6, 10)]
    for s, y, r, c in ((-1, 3.75, .10, RED), (-1, 3.45, .07, "#4a8ac8"), (1, 3.7, .12, "#c8a43c")): g.cyl("plain", (s * (X - .18), y, z0), (s * (X - .18), y, z1), r, c, n=10, cap=False); [g.cyl("plain", (s * (X - .18), y, z), (s * (X - .18), y, z + .14), r + .035, lite(c, .3), n=10) for z in range(-4, 14, 3)]
    for z in (1.0, 5.0, 9.0): # side doors with a hatch, notice boards
        for s in (-1, 1): wb(g, "plain", s * (X - .03), 0, z, .14, 2.7, 1.3, "#3a5a78", .03, .3); wb(g, "plain", s * (X - .11), 1.6, z, .08, .4, .6, K, .02); g.ball("plain", (s * (X - .14), 1.15, z - .45), .06, ORO, 8, 6)
    [wb(g, "wood", s * (X - .05), 1.75, z, .06, .9, 1.1, "#b8784a", .02) for s, z in ((-1, 3), (1, 7), (-1, 7))]; [wb(g, "plain", s * (X - .10), 1.9 + .32 * (k % 2), z - .3 + .3 * (k % 3), .02, .26, .2, [CREAM, ORO, "#a8d0e0"][k % 3], .004) for s, z in ((-1, 3), (1, 7), (-1, 7)) for k in range(5)]
    wzb(g, "plaster", -X, X, 0, H, z0, "#6a8a86", (10, 10)); wb(g, "plain", 0, 0, z0 + .06, 2.0, 3.1, .16, "#3a5a78", .04, .3); [g.box("glasslit", s * .5, 1.7, z0 + .16, .5, .9, .03, "#ffe8b0") for s in (-1, 1)]; wb(g, "plain", 0, 0, z0 + .16, .05, 3.0, .04, K, .01)
    wz(g, "plaster", -X, X, 0, H, z1, "#5a6a80", (10, 10)); wb(g, "stone", 0, 0, z1 - .1, 3.0, 3.7, .3, "#a8b4d0", .04); g.box("plain", 0, 0, z1 - .27, 2.3, 3.3, .05, "#141226"); [g.cyl("plain", (x, 0, z1 - .36), (x, 3.3, z1 - .36), .05, "#8a96b4", n=8) for x in np.arange(-1.05, 1.1, .3)]; [wb(g, "plain", 0, y, z1 - .36, 2.3, .12, .1, "#8a96b4", .02) for y in (.2, 1.6, 3.1)]
    [(wb(g, "plain", x, 1.35, .9 * 0 + 3.2, .5, .1, 1.2, "#8a96a8", .02), wb(g, "plain", x, 0, 3.2, .4, 1.35, 1.0, "#5a6684", .04)) for x in (1.95,)]; [wb(g, "wood", -1.95, .45, z, .5, .1, 1.6, "#b8784a", .02) for z in (-2.5,)]; [g.box("plain", -1.95, 0, z, .4, .45, .1, K) for z in (-3.1, -1.9)]; g.cyl("plain", (1.95, 0, -2.4), (1.95, .7, -2.4), .22, "#7a8aa8", .26, n=14); return g
def det():
    g = Geo(); [wb(g, "plain", s * 1.05, 0, 0, .34, 2.75, .7, "#dfe6f0", .06, .4) for s in (-1, 1)]; wb(g, "plain", 0, 2.6, 0, 2.44, .5, .7, "#dfe6f0", .07, .4); [wb(g, "plain", s * 1.05, .2 + .36 * k, -.36, .2, .2, .04, ["#5a6a8a", "#8a9ac0"][k % 2], .01) for s in (-1, 1) for k in range(6)]; wb(g, "plain", 0, 2.7, -.37, 1.5, .3, .04, K, .01); return g
def bell(): g = Geo(); [g.cyl("bulb", (s * .85, 0, 0), (s * .85, .26, 0), .15, "#ff3a2a", .10, n=14) for s in (-1, 1)]; return g
def lampm(): g = Geo(); g.cyl("plain", (0, 0, 0), (0, -.62, 0), .025, K, n=6); g.cyl("plain", (0, -.62, 0), (0, -.86, 0), .12, "#3a8a6a", .44, n=20); g.cyl("plain", (0, -.86, 0), (0, -.88, 0), .44, "#2a6a52", n=20); g.ball("bulb", (0, -.92, 0), .15, "#fff0c0", 12, 8); return g
def cells():
    g = Geo(); X = 3.4; D = 1.8; z0, z1 = 0, 15; S = "#8a96b8"
    fl(g, "slab", -X, X, -5, z1, 0, "#8a8aa4", (14, 40)); wz(g, "stone", -X - D, X + D, 0, 9, z1, "#6a789c", (16, 14)); wb(g, "stone", 0, 5.4, z1 - .1, 2.6, 2.6, .2, "#a8b4d0", .04); g.box("bulb", 0, 5.6, z1 - .22, 2.2, 2.2, .03, "#a8c0ff"); [g.cyl("plain", (u, 5.6, z1 - .3), (u, 7.8, z1 - .3), .05, K, n=7) for u in (-.75, -.25, .25, .75)]; wb(g, "stone", 0, 0, z1 - .1, 2.4, 3.2, .3, "#a8b4d0", .05); g.box("plain", 0, 0, z1 - .28, 1.8, 2.9, .04, "#3a4a6a")
    for s in (-1, 1):
        for f in (0, 1):
            y = 3.5 * f
            for k in range(8): # pillar between cells, dark recess, lintel
                z = z0 - 2 + 2.1 * k; wb(g, "stone", s * (X + .2), y, z, .5, 3.0, .56, S, .04); wx(g, "stone", s * (X + D), y, y + 3, z, z + 2.1, "#3c4468", (4, 5), -s); fl(g, "slab", *sorted((s * X, s * (X + D))), z, z + 2.1, y + .01, "#565e80", (3, 3)); wb(g, "plain", s * (X + D - .35), y + .5, z + 1.05, .6, .12, 1.5, "#c8ccd8", .03); wzb(g, "stone", *sorted((s * X, s * (X + D))), y, y + 3, z + .28, "#4a547a", (3, 4)); wz(g, "stone", *sorted((s * X, s * (X + D))), y, y + 3, z - .28, "#4a547a", (3, 4))
            wb(g, "stone", s * (X + .2), y + 3.0, 6, .56, .5, 18, S, .04)
        wb(g, "metal", s * (X - .6), 3.42, 5.5, 1.3, .1, 19, "#5a6684", .02); g.cyl("plain", (s * (X - 1.2), 4.55, -4), (s * (X - 1.2), 4.55, z1), .05, ORO, n=8, cap=False); [g.cyl("plain", (s * (X - 1.2), 3.5, z), (s * (X - 1.2), 4.55, z), .03, ORO, n=6, cap=False) for z in np.arange(-3.6, z1, .7)]
    [wb(g, "stone", 0, 8.6, z, 2 * X + 1, .4, .4, "#5a6684", .03) for z in (1, 5, 9, 13)]; g.poly("stone", [(-X - 1, 9, -5), (X + 1, 9, -5), (X + 1, 9, z1), (-X - 1, 9, z1)], "#4a547a", nv=(8, 16)); return g
def cd(): g = Geo(); [g.cyl("plain", (.06 + .21 * k, .05, 0), (.06 + .21 * k, 2.92, 0), .036, "#b4c0dc", n=7) for k in range(8)]; [wb(g, "plain", .78, y, 0, 1.56, .1, .09, "#c8d4ee", .02, .4) for y in (.05, 1.45, 2.82)]; wb(g, "plain", 1.35, 1.25, 0, .26, .4, .14, ORO, .03); return g
def cine(): # audience looks to -z, rows climb towards +z
    g = Geo()
    for r in range(7):
        y, z = .34 * r, 1.45 * r; g.box("wood", 0, -.4, z + .72, 13, y + .4, 1.45, "#5a2a44"); wb(g, "plain", 0, y - .02, z + .02, 13, .06, .08, ORO, .01)
        for k in range(12): x = -5.5 + k; wb(g, "plain", x, y + .30, z + .75, .84, .2, .62, "#d83a44", .07, .25); wb(g, "plain", x, y + .34, z + 1.12, .84, .95, .2, "#d83a44", .08, .25); [wb(g, "plain", x + s * .47, y + .1, z + .8, .09, .62, .6, "#4a2030", .02) for s in (-1, 1)]
    fl(g, "wood", -6.5, 6.5, -4, 0, -.02, "#4a2440", (16, 6)); H = 8
    for s in (-1, 1): wx(g, "plaster", s * 6.5, 0, H, -4, 11, "#c03a54", (20, 12), -s); [g.cyl("plain", (s * 6.4, 0, z), (s * 6.4, H, z), .28, ["#d83a50", "#b02c46"][k % 2], n=10) for k, z in enumerate(np.arange(-3.6, 11, .5))]; [(g.cyl("plain", (s * 6.0, 3.6, z), (s * 6.0, 4.1, z), .08, ORO, .22, n=10), g.ball("bulb", (s * 6.0, 4.2, z), .18, "#ffd890", 9, 7)) for z in (1, 4.5, 8)]
    wz(g, "plaster", -6.5, 6.5, 0, H, 11, "#a83a5a", (18, 12)); wb(g, "wood", 0, 4.4, 10.9, 3.0, 1.5, .2, "#3a1830", .04); g.box("bulb", .4, 4.8, 10.76, .7, .6, .04, "#fff6d0"); [wb(g, "wood", s * 4.6, 2.3, 10.9, 1.6, 2.9, .2, "#8a4a34", .04) for s in (-1, 1)]; g.poly("plaster", [(-6.5, H, -4), (6.5, H, -4), (6.5, H, 11), (-6.5, H, 11)], "#7a3058", nv=(12, 12)); return g
def fans(g, x, y, z, k): c = ["#d8382e", "#fffaf0", "#3a78d0", "#f4c83c", "#d8382e", "#5ab86a"][k % 6]; g.ball("plain", (x, y + .30, z), .26, c, 7, 5, 1.2); g.ball("plain", (x, y + .80, z), .24, "#fffaf0", 8, 6); g.ball("plain", (x, y + .90, z + .03), .235, ["#3a2420", "#8a4a2a", "#d8a83c", "#2a2430", "#d8382e"][(k * 7) % 5], 7, 4, .8)
def stad(): # goal line z 0, goal mouth looks to -z, stand behind it
    g = Geo()
    for k in range(12): fl(g, "leaf", -34, 34, -44 + 4 * k, -40 + 4 * k, 0, ["#5cb84a", "#74cc58"][k % 2], (30, 4), 3)
    fl(g, "plain", -34, 34, -.06, .06, .015, "#fffdf5", (4, 1)); [fl(g, "plain", *q, .015, "#fffdf5", (1, 1)) for q in ((-8, -7.9, -7, 0), (7.9, 8, -7, 0), (-8, 8, -7.1, -7))]
    [g.cyl("plain", (s * 3.0, 0, 0), (s * 3.0, 2.9, 0), .09, "#fffdf5", n=10) for s in (-1, 1)]; g.cyl("plain", (-3.05, 2.9, 0), (3.05, 2.9, 0), .09, "#fffdf5", n=10); [g.cyl("plain", (x, 2.9, 0), (x, 0, 1.6), .012, "#e8f0f8", n=3, cap=False) for x in np.arange(-3, 3.1, .3)]; [g.cyl("plain", (-3, 2.9 * (1 - u), 1.6 * u), (3, 2.9 * (1 - u), 1.6 * u), .012, "#e8f0f8", n=3, cap=False) for u in np.arange(.1, 1, .1)]
    fl(g, "asphalt", -40, 40, 4, 8, .0, "#c8684a", (24, 3), 3); wb(g, "plain", 0, 0, 4.6, 60, .95, .12, "#3a78d0", .02); [wb(g, "plain", x, .12, 4.52, 6.2, .7, .05, c, .01) for x, c in zip(range(-28, 29, 7), (RED, CREAM, ORO, CREAM, RED, ORO, CREAM, RED, ORO))]
    k = 0
    for r in range(11):
        g.box("stone", 0, 0, 9 + 1.0 * r, 56, 1.0 + .6 * r, 1.0, ["#a8a8c0", "#b8b4c8"][r % 2])
        for x in np.arange(-15, 15.1, .74): k += 1; (k * 31) % 11 and fans(g, x + .2 * (r % 2), 1.0 + .6 * r, 9 + r, k * 13 + r)
    wb(g, "plain", 0, 12.4, 17, 58, .5, 9, "#dfe6f0", .1); [g.cyl("plain", (x, 7, 20), (x, 12.4, 20), .2, IRON, n=8) for x in range(-28, 29, 8)]; g.box("stone", 0, 0, 21, 58, 12, 1, "#8a86a8")
    for s in (-1, 1): g.cyl("plain", (s * 17, 0, 7), (s * 17, 17, 7), .22, IRON, n=8); wb(g, "plain", s * 17, 16.5, 6.8, 4, 2.4, .3, "#3a4256", .05); [g.cyl("bulb", (s * 17 - 1.4 + .95 * i, 17.1 + 1.1 * j, 6.62), (s * 17 - 1.4 + .95 * i, 17.1 + 1.1 * j, 6.58), .38, "#fffbe8", n=12) for i in range(4) for j in range(2)]
    return g
def ballm():
    g = Geo(); g.ball("plain", (0, 0, 0), .24, "#fffdf5", 16, 11); [g.ball("plain", (.17 * math.cos(a) * math.cos(b), .17 * math.sin(b), .17 * math.sin(a) * math.cos(b)), .10, K, 7, 5) for a, b in [(k * 1.256, .5 * (-1) ** k) for k in range(5)] + [(0, 1.57), (0, -1.57), (.6, 0), (2.2, 0), (3.8, 0), (5.2, 0)]]; return g
def vault(): # looks towards +z through the round door
    g = Geo(); n = 40; C = (0, 1.42); r = 1.30; Z0, Z1 = 0, .8; O = [(C[0] + r * math.cos(2 * PI * k / n), C[1] + r * math.sin(2 * PI * k / n)) for k in range(n + 1)]
    def edge(a): c, s = math.cos(a), math.sin(a); t = min(4.2 / max(1e-6, abs(c)), ((3.4 - C[1]) if s > 0 else C[1] + .02) / max(1e-6, abs(s))) if True else 0; return (C[0] + c * t, C[1] + s * t)
    for k in range(n):
        a, b = 2 * PI * k / n, 2 * PI * (k + 1) / n; p, q = O[k], O[k + 1]; e, f = edge(a), edge(b); g.poly("plain", [(p[0], p[1], 0), (q[0], q[1], 0), (f[0], f[1], 0), (e[0], e[1], 0)], "#8a94b0", nv=(1, 5)); g.poly("plain", [(q[0], q[1], Z0), (p[0], p[1], Z0), (p[0], p[1], Z1), (q[0], q[1], Z1)][::-1], "#e8c050")
        g.cyl("plain", (p[0] * 1.06, C[1] + (p[1] - C[1]) * 1.06, -.04), (q[0] * 1.06, C[1] + (q[1] - C[1]) * 1.06, -.04), .09, "#dfe6f0", n=8, cap=False); k % 4 == 0 and g.ball("plain", (C[0] + 1.62 * math.cos(a), C[1] + 1.62 * math.sin(a), -.02), .07, ORO, 8, 6)
    wz(g, "plaster", -4.2, 4.2, 3.4, 4.6, 0, "#3a6a60", (12, 3)); wb(g, "wood", 0, 3.35, -.06, 8.4, .14, .14, ORO, .02); fl(g, "wood", -4.2, 4.2, -6, .1, 0, "#a8543a", (16, 12)); fl(g, "plain", -1.0, 1.0, -6, 0, .012, RED, (4, 10)); [wx(g, "plaster", s * 4.2, 0, 4.6, -6, 0, "#3a7a70", (12, 8), -s) for s in (-1, 1)]; g.poly("plaster", [(-4.2, 4.6, -6), (4.2, 4.6, -6), (4.2, 4.6, .1), (-4.2, 4.6, .1)], "#c8b898", nv=(8, 6)); [wb(g, "wood", s * 4.1, 0, -3, .1, 1.1, 6, "#6a3a30", .02) for s in (-1, 1)]
    # inside: shelves full of gold and money
    D = 5; fl(g, "plain", -2.6, 2.6, Z1 - .8, D, .05, "#7a84a0", (10, 10)); wz(g, "metal", -2.6, 2.6, 0, 3.4, D, "#6a7490", (10, 8)); [wx(g, "metal", s * 2.6, 0, 3.4, .1, D, "#6a7490", (10, 8), -s) for s in (-1, 1)]; g.poly("plain", [(-2.6, 3.4, .1), (2.6, 3.4, .1), (2.6, 3.4, D), (-2.6, 3.4, D)], "#4a5470", nv=(6, 6)); g.box("bulb", 0, 3.3, 2.6, 1.4, .06, 2.2, "#fff0c8")
    for y in (.35, 1.1, 1.85): wb(g, "plain", 0, y - .06, D - .4, 5, .06, .8, "#c8d0dc", .01); [(wb(g, "plain", -2.2 + .32 * k, y + .13 * j, D - .5, .28, .12, .5, [ORO, "#ffd860"][(j + k) % 2], .025, .5) if (k // 5) % 2 == 0 else wb(g, "plain", -2.2 + .32 * k, y + .13 * j, D - .5, .28, .12, .36, "#7ac07a", .015, .3)) for k in range(15) for j in range(2 + (k * 7) % 3)]
    for s in (-1, 1): [wb(g, "plain", s * (1.95 - .0) + .22 * u, .05 + .14 * j, 1.6 + .5 * k, .2, .13, .42, [ORO, "#ffd860"][(j + k) % 2], .025, .5) for u in (-1, 0, 1) for k in range(5) for j in range(5 - abs(u) - (k % 2))]
    [(g.cyl("plain", (x, 0, -2.2), (x, .95, -2.2), .05, ORO, n=9), g.cyl("plain", (x, 0, -2.2), (x, .05, -2.2), .2, ORO, n=14), g.ball("plain", (x, 1.0, -2.2), .08, ORO, 9, 7)) for x in (-1.9, 1.9, -3.2, 3.2)]; [g.cyl("plain", (a, .85 - .2 * 0, -2.2), (b, .85, -2.2), .04, RED, n=7) for a, b in ((-3.2, -1.9), (1.9, 3.2))]; return g
def vest():
    g = Geo(); Y = "#fff25a"
    for s in (-1, 1): wb(g, "plain", s * .13, 0, -.05, .24, .62, .03, Y, .01); wb(g, "plain", s * .13, .16, -.055, .245, .12, .035, "#f4f8ff", .008); wb(g, "plain", s * .16, .28, -.055, .06, .34, .035, "#f4f8ff", .008); wb(g, "plain", s * .19, .58, 0, .12, .05, .14, Y, .01)
    wb(g, "plain", 0, 0, .06, .52, .62, .03, Y, .01); wb(g, "plain", 0, .16, .065, .525, .12, .035, "#f4f8ff", .008); return g
def bin_():
    g = Geo(); g.cyl("plain", (0, 0, 0), (0, .95, 0), .27, "#5a6a8a", .31, n=20); [g.cyl("plain", (0, y, 0), (0, y + .06, 0), .32, "#8a9ac0", n=20) for y in (.1, .84)]; g.ball("plain", (0, .97, 0), .31, "#7a8ab0", 18, 8, .5); g.cyl("plain", (-.08, 1.14, 0), (.08, 1.14, 0), .03, K, n=7); return g
M = dict(vest=vest, bin=bin_, gate=gate, wins=wins, leaf=leaf, lad=lad, hall=hall, det=det, bell=bell, lamp=lampm, cells=cells, cd=cd, cine=cine, stad=stad, ball=ballm, vault=vault)
for n in sys.argv[1:] or M: A = M[n]().arrays(); big = n in ("gate", "stad", "cells", "cine", "hall", "vault"); bake(A, 16 if big else 24, 2.5 if big else .8, .75, skip=("bulb",)); save(A, "la_" + n + ".bin")
