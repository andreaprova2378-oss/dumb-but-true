"""The farm the police dug up for free. Garden x -5..5, z 0..8 (y 0); house x 1.5..9.5 z 14..21, front towards -z; pond/pool x -17..-8, z 3..10; the barn stands at (15, 8) and hides the lake and the mountains (+x).
lt_land, garden: lt_rocky lt_holes lt_rows, lt_barn lt_rubble lt_crane lt_ball, lt_pond lt_pool, lt_scare lt_coats lt_mound, lt_shovel lt_tray lt_glass lt_bag lt_note lt_sheet lt_plank lt_bar lt_vane, rooms: lt_mail lt_kitchen lt_office, lt_park lt_bench. python3 letter.py [name...]"""
import sys, random, os; from geo import *; from kitp import wb, lite, crate, barrel, lampost; from animals import loft
_a, sys.argv = sys.argv, ["movewall.py", "-"]; _s = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "movewall.py")).read().split("\nM = dict(")[0]; _g = {}; exec(_s, _g); sys.argv = _a; house, sack = _g["house"], _g["sack"]
R = random.Random(7); PI = math.pi; RED, ORO, K, CREAM = "#d8382e", "#f4c83c", "#2a2636", "#fbf2dc"
PITS = [(-3.4, 1.6), (-.9, 2.3), (1.9, 1.5), (3.7, 2.9), (-2.6, 4.2), (.6, 4.5), (3.0, 5.4), (-4.0, 6.4), (-1.2, 6.7), (1.4, 7.0)]
def terr(g, m, x0, x1, z0, z1, n, k, f, c, tile=2.5):
    X, Z = np.linspace(x0, x1, n + 1), np.linspace(z0, z1, k + 1)
    for a, b in zip(X, X[1:]):
        for d, e in zip(Z, Z[1:]): g.poly(m, [(a, f(a, e), e), (b, f(b, e), e), (b, f(b, d), d), (a, f(a, d), d)], c((a + b) / 2, (d + e) / 2), tile=tile)
def tree(g, x, z, q=1.0, y=0, c=("#4f9a58", "#6ab04e", "#3f8a5a"), n=5):
    g.cyl("wood", (x, y - .2, z), (x + .1 * q, y + 2.1 * q, z), .24 * q, "#7a5138", .14 * q, n=8); [g.ball("leaf", (x + .95 * q * math.cos(j * 2.4), y + (2.7 + .36 * j) * q, z + .95 * q * math.sin(j * 2.4)), q * (1.0 + .3 * ((j * 7) % 3) / 2), c[j % len(c)], 10, 7, .9, .2, j + abs(int(x * 3))) for j in range(n)]
def tuft(g, x, z, h=.4, c="#5aa84a", y=0): [g.cyl("plain", (x, y, z), (x + h * .5 * math.cos(a), y + h * (.7 + .3 * math.sin(a * 3)), z + h * .5 * math.sin(a)), .03, c, .004, n=4, cap=False) for a in np.arange(5) * 1.26]
def pfence(g, x0, x1, z, along="x"):
    n = max(1, int(abs(x1 - x0) / .42))
    for k in range(n + 1):
        u = x0 + (x1 - x0) * k / n; x, zz = (u, z) if along == "x" else (z, u); wb(g, "wood", x, 0, zz, .16 if along == "x" else .06, .95, .06 if along == "x" else .16, CREAM, .015); g.cyl("wood", (x, .95, zz), (x, 1.10, zz), .10, CREAM, .005, n=4)
    m, w = (x0 + x1) / 2, abs(x1 - x0); [wb(g, "wood", *((m, h, z + .05) if along == "x" else (z + .05, h, m)), *((w, .10, .05) if along == "x" else (.05, .10, w)), "#e8dcc0", .01) for h in (.3, .7)]
def window(g, x, y, z, w=1.1, h=1.4, flower=True):
    wb(g, "wood", x, y - .1, z, w + .24, h + .22, .12, CREAM, .02); g.box("glasslit", x, y, z - .06, w, h, .05, "#ffd890"); g.box("plain", x, y, z - .10, .05, h, .03, CREAM); g.box("plain", x, y + h * .5, z - .10, w, .05, .03, CREAM); [wb(g, "wood", x + s * (w / 2 + .32), y - .06, z - .02, .36, h + .12, .06, "#3a7a8a", .015) for s in (-1, 1)]
    if flower: wb(g, "wood", x, y - .30, z - .16, w + .1, .2, .24, "#a8542e", .02); [g.ball("leaf", (x - w / 2 + .1 + k * w / 5, y - .05, z - .18), .12, ["#5aa84a", "#e8506a", "#ffd23c"][k % 3], 7, 5) for k in range(6)]
def farmhouse(g):
    X0, X1, Z = 1.5, 9.5, 14; m = 5.5
    g.box("wood", m, 0, Z + 3.5, 8, 4.6, 7, "#f6ead0"); [g.box("plain", m, .3 + .33 * k, Z - .012, 8.02, .03, .03, "#d8c4a4") for k in range(13)]; wb(g, "stone", m, 0, Z + 3.4, 8.2, .3, 7.2, "#a89c98", .04)
    for a, b in ((Z - .5, Z + 3.5), (Z + 7.5, Z + 3.5)): q = [(X0 - .4, 4.5, a), (X1 + .4, 4.5, a), (X1 + .4, 7.6, b), (X0 - .4, 7.6, b)]; [g.poly("wood", Q, "#b8463a", nv=(8, 4)) for Q in (q, q[::-1])]
    for x in (X0, X1): q = [(x, 4.55, Z), (x, 4.55, Z + 7), (x, 7.4, Z + 3.5), (x, 7.4, Z + 3.5)]; [g.poly("wood", Q, "#f6ead0") for Q in (q, [q[1], q[0], q[2], q[2]])]
    wb(g, "brick", 8.0, 5.6, Z + 3.2, .9, 3.2, .9, "#c8684a", .03); wb(g, "stone", 8.0, 8.7, Z + 3.2, 1.1, .18, 1.1, "#e8d8c0", .03) # chimney
    [window(g, x, 1.5, Z) for x in (2.9, 8.1)]; wb(g, "wood", 5.5, .3, Z - .03, 1.25, 2.4, .12, "#c8463a", .03); g.box("glasslit", 5.5, 1.7, Z - .11, .7, .7, .04, "#ffd890"); g.ball("plain", (5.95, 1.35, Z - .16), .06, ORO, 8, 6)
    # dormer with a round window
    g.box("wood", 5.5, 5.2, Z + 1.3, 1.9, 1.5, 2.4, "#f6ead0"); g.cyl("glasslit", (5.5, 5.95, Z + .08), (5.5, 5.95, Z + .04), .45, "#ffd890", n=18); [g.poly("wood", Q, "#a83c34") for s in (-1, 1) for q in ([(5.5 + s * 1.25, 6.5, Z - .1), (5.5, 7.5, Z - .1), (5.5, 7.5, Z + 2.8), (5.5 + s * 1.25, 6.5, Z + 2.8)],) for Q in (q, q[::-1])]; g.poly("wood", [(6.45, 6.68, Z + .09), (4.55, 6.68, Z + .09), (5.5, 7.45, Z + .09), (5.5, 7.45, Z + .09)], "#f6ead0")
    # porch
    wb(g, "wood", 5.5, 0, Z - 1.1, 7.4, .3, 2.2, "#b87a4a", .03); [wb(g, "wood", x, .3, Z - 2.0, .16, 2.7, .16, CREAM, .02) for x in (2.0, 4.3, 6.7, 9.0)]; q = [(1.6, 2.95, Z - 2.4), (9.4, 2.95, Z - 2.4), (9.4, 3.6, Z), (1.6, 3.6, Z)]; [g.poly("wood", Q, "#a83c34", nv=(8, 2)) for Q in (q, q[::-1])]; wb(g, "wood", 5.5, 2.86, Z - 2.3, 7.8, .16, .1, CREAM, .02)
    [(wb(g, "wood", m2, .95, Z - 2.0, 2.2, .08, .08, CREAM, .01), [g.box("wood", m2 - 1 + .25 * k, .3, Z - 2.0, .05, .66, .05, CREAM) for k in range(9)]) for m2 in (3.15, 7.85)]; [wb(g, "wood", 5.5, .15 * k - .15, Z - 2.35 - .3 * (2 - k), 1.8, .15, .34, "#b87a4a", .01) for k in (1, 2)]
    # rocking chair on the porch
    [wb(g, "wood", 7.6 + s * .28, .34, Z - 1.1, .07, .07, .9, "#8a4a2a", .01) for s in (-1, 1)]; wb(g, "wood", 7.6, .72, Z - 1.1, .66, .07, .6, "#a85c34", .01); wb(g, "wood", 7.6, .75, Z - .82, .66, .85, .07, "#a85c34", .02); [g.box("wood", 7.6 + s * .28, .38, Z - 1.1 + t * .24, .06, .36, .06, "#8a4a2a") for s in (-1, 1) for t in (-1, 1)]
def land():
    g = Geo(); X = [-70, -50, -36, -26, -17, -12.5, -8, -5, 0, 5, 10, 16, 24, 30]; Z = [-70, -50, -36, -26, -20, -14, -8, -4, 0, 3, 8, 10, 14, 20, 28, 40, 56, 80]
    for a, b in zip(X, X[1:]):
        for c, d in zip(Z, Z[1:]):
            x, z = (a + b) / 2, (c + d) / 2
            if (-5 < x < 5 and 0 < z < 8) or (-17 < x < -8 and 3 < z < 10): continue
            near = abs(x) < 20 and -14 < z < 22; col = ["#86c257", "#7cba50"][(int(a) + int(c)) % 2] if near else ["#e8c254", "#9ccc5e", "#c8a058", "#7cb858", "#e0b84c"][(int(a * 3) + int(c * 5)) % 5]
            if -20 < z < -14: g.poly("asphalt", [(a, .01, d), (b, .01, d), (b, .01, c), (a, .01, c)], "#8a7a78", nv=(6, 5), tile=3); continue
            g.poly("leaf", [(a, 0, d), (b, 0, d), (b, 0, c), (a, 0, c)], col, nv=(max(2, int((b - a) / 1.2)), max(2, int((d - c) / 1.2))) if near else (4, 4), tile=4)
    for a, b in ((30, 38), (38, 52), (52, 70)): [g.poly("leaf", [(a, 0, d), (b, 0, d), (b, 0, c), (a, 0, c)], "#7cb858", nv=(3, 3), tile=4) for c, d in zip(Z, Z[1:]) if a < 38 or c > 40 or d < -26]
    # +x side: the hidden view: lake, snowy mountains, sailing boat
    g.poly("plain", [(38, .02, 40), (130, .02, 40), (130, .02, -26), (38, .02, -26)], "#58b8e0", nv=(20, 14)); [g.poly("plain", [(x, .05, z + .22), (x + w, .05, z + .22), (x + w, .05, z), (x, .05, z)], "#d8f2fc") for x, z, w in ((R.uniform(42, 100), R.uniform(-22, 38), R.uniform(1.5, 5)) for _ in range(70))]
    for x, z, r, h in ((128, -34, 36, 40), (140, 4, 44, 56), (132, 40, 38, 44), (150, 74, 46, 50), (124, 70, 26, 26), (120, -66, 34, 32)):
        n = 9; pts = lambda q, y, j: [(x + q * (1 + .16 * math.sin(k * 2.3 + j)) * math.cos(2 * PI * k / n), y + (1.8 * math.sin(k * 3.1 + j) if 0 < y < h else 0), z + q * (1 + .16 * math.sin(k * 2.3 + j)) * math.sin(2 * PI * k / n)) for k in range(n)]
        L = [pts(r, 0, 1), pts(r * .62, h * .42, 1), pts(r * .30, h * .74, 1), [(x, h, z)] * n]
        for i, c in enumerate(("#5a8a8a", "#7a86a8", "#f8faff")): [g.poly("plaster" if i < 2 else "plain", [L[i][k], L[i + 1][k], L[i + 1][(k + 1) % n], L[i][(k + 1) % n]], lite(c, .08 * (k % 2)), tile=6) for k in range(n)]
    wb(g, "wood", 58, .1, 6, 1.6, .7, 4.4, RED, .2); g.cyl("wood", (58, .7, 6), (58, 7, 6), .08, "#8a5a3a", n=6); [g.poly("plain", Q, "#fffaf0") for q in ([(58, 1.2, 6.2), (58, 1.2, 9.4), (58, 6.8, 6.2), (58, 6.8, 6.2)], [(58, 1.2, 5.8), (58, 1.2, 3.6), (58, 5.6, 5.8), (58, 5.6, 5.8)]) for Q in (q, [q[1], q[0], q[2], q[2]])]
    # path from the road to the porch, stones, mailbox
    terr(g, "gravel", 5.6, 7.2, -14, 11.6, 3, 24, lambda x, z: .02, lambda x, z: "#d8b888"); [g.ball("stone", (5.55 if k % 2 else 7.25, .05, -13.4 + .62 * k), .15, ["#c8bcb8", "#e0d4c8"][k % 3 > 0], 7, 5, .8, .2, k) for k in range(40)]
    wb(g, "wood", 8.0, 0, -12.6, .14, 1.05, .14, CREAM, .02); g.cyl("plain", (8.0, 1.25, -13.0), (8.0, 1.25, -12.3), .24, RED, n=14); wb(g, "plain", 8.0, 1.0, -12.65, .48, .24, .7, RED, .02); wb(g, "plain", 8.27, 1.3, -12.5, .04, .42, .2, ORO, .01)
    pfence(g, -6, 5, 9.6); pfence(g, 8, 20, -9); pfence(g, -20, -7, -9); farmhouse(g)
    # silo, wind pump tower (vane apart), hay, trees
    g.cyl("stone", (-5.2, 0, 24), (-5.2, 8.5, 24), 2.2, "#d8dce8", n=18); g.ball("plain", (-5.2, 8.5, 24), 2.2, RED, 16, 8, .7); [g.cyl("plain", (-5.2, y, 24), (-5.2, y + .16, 24), 2.25, "#8a94b0", n=18, cap=False) for y in (2, 4.2, 6.4)]
    for s in (-1, 1):
        for t in (-1, 1): g.cyl("wood", (-11 + s * 1.1, 0, 19 + t * 1.1), (-11 + s * .25, 8.2, 19 + t * .25), .09, "#8a5a3a", .06, n=6)
        [g.cyl("wood", (-11 - (1.1 - .1 * y), y, 19 + s * (1.1 - .1 * y)), (-11 + (1.1 - .1 * y), y, 19 + s * (1.1 - .1 * y)), .05, "#8a5a3a", n=5) for y in (1.5, 3.4, 5.3, 7.0)]
    [g.cyl("plain", (x - .6, .75, z), (x + .6, .75, z), .75, "#f0c85a", n=16) for x, z in ((-14, 13), (-12.2, 13.6), (11.8, 14), (22, 0), (-22, 6), (-26, 14), (-30, 8), (0, 27), (6, 30), (-18, 28))]
    for x, z, q in ((-7.3, 11.6, 1.0), (11.8, 18, 1.5), (-1.6, 17.5, 1.25), (-18.5, 15, 1.4), (-20, -4, 1.3), (-15, 20, 1.2), (21, 18, 1.4), (24, 24, 1.5), (-9, 28, 1.6), (12, 28, 1.5), (3, 26, 1.2), (24, -12, 1.4), (-24, -10, 1.5), (10.6, -11.6, 1.0), (-8, -24, 1.6), (6, -26, 1.5), (16, -25, 1.4), (-18, -27, 1.6), (0, -30, 1.7)): tree(g, x, z, q)
    for x, q in ((-9.6, 1), (-8.4, .9), (0, .8), (10.2, 1), (-6.4, .8)): z = 11.4; [g.ball("leaf", (x + .4 * u, .35 * q, z + .2 * u), .5 * q, ["#5aa84a", "#4a9a58", "#78b84c"][u + 1], 9, 6, .85, .2, u + 3) for u in (-1, 0, 1)]; [g.ball("plain", (x + .3 * u, .7 * q, z - .38), .08, ["#ff8ab4", "#ffd23c", "#fffaf0"][u % 3], 6, 5) for u in (-1, 0, 1, 2)]
    for k in range(150):
        x, z = R.uniform(-22, 28), R.uniform(-13, 22)
        if (-5.3 < x < 5.3 and -1.6 < z < 8.4) or (-18 < x < -7 and 2 < z < 11) or (5 < x < 8 or (10 < x < 20 and 3 < z < 13)) or (0 < x < 10 and z > 11): continue
        tuft(g, x, z, R.uniform(.2, .4), R.choice(["#5aa84a", "#8ccc5a", "#4a9a4a"])); k % 4 == 0 and g.ball("plain", (x + .15, .25, z), .055, R.choice(["#fffaf0", "#ffd23c", "#ff8ab4"]), 6, 5)
    # over the road: telegraph poles, then a village with a church; hills all round
    for x in range(-60, 61, 15): g.cyl("wood", (x, 0, -21), (x, 6.6, -21), .13, "#7a5640", .09, n=7); g.box("wood", x, 5.8, -21, 1.7, .12, .12, "#7a5640")
    for k, x in enumerate((-33, -25, -17.5, 10, 18, 26, 34)): house(g, x, -44, [7, 6, 7][k % 3], [7, 9.6, 6.4][k % 3], ["#e8b48a", "#8fb0c8", "#f0d8a8", "#b8a0c8", "#e89a84"][k % 5], 1, k)
    wb(g, "stone", -3, 0, -48, 5, 14, 5, "#f4e4d0", .08); g.cyl("wood", (-3, 14, -48), (-3, 23, -48), 3.8, "#7a4a6a", .1, n=4); g.cyl("plain", (-3, 11, -45.45), (-3, 11, -45.3), 1.3, "#fffaf0", n=24); [g.box("plain", -3 + u, 11 + v, -45.25, w, h, .06, K) for u, v, w, h in ((0, 0, .14, .95), (.3, -.05, .7, .14))]; g.box("stone", -3, 0, -54, 9, 8, 9, "#ecd8c0"); [wb(g, "glasslit", -3, y, -45.44, 1.0, 1.8, .1, "#ffd890", .02) for y in (4.6, 7.6)]; wb(g, "wood", -3, 0, -45.4, 1.9, 3.2, .2, "#8a4a34", .04)
    for k in range(20):
        a = 2 * PI * (k + .5) / 20; x, z = 112 * math.cos(a), 6 + 100 * math.sin(a)
        if x < 60: g.ball("leaf", (x, -9, z), R.uniform(26, 38), ["#5a8a7a", "#6a9a7a", "#5a7a9a"][k % 3], 16, 9, .8, .08, k)
    for k in range(60):
        a = R.uniform(.35 * PI, 1.7 * PI); q = R.uniform(46, 66); x, z = q * math.cos(a), 6 + q * math.sin(a)
        if x < 24 and not (-60 < z < -36 and -38 < x < 38): tree(g, x, z, R.uniform(1.3, 2.1), n=3)
    return g
dirt = lambda x, z, k=0: lite(["#8a5a3a", "#7c4e34", "#966544"][(int(x * 3.1 + 50) + int(z * 2.7) * 2) % 3], k)
def rocky():
    g = Geo(); terr(g, "gravel", -5, 5, 0, 8, 20, 16, lambda x, z: .04 * math.sin(x * 3) * math.sin(z * 2.3) if abs(x) < 4.9 and .1 < z < 7.9 else 0, lambda x, z: ["#c8a070", "#b88e62", "#d0ac7c"][(int(x * 2 + 20) * 3 + int(z * 2)) % 3])
    for k in range(34): x, z, q = R.uniform(-4.5, 4.5), R.uniform(.5, 7.6), R.uniform(.12, .42); g.ball("stone", (x, q * .4, z), q, R.choice(["#a89ca0", "#c0b4b0", "#8a8494"]), 8, 6, .75, .3, k)
    for k in range(40): tuft(g, R.uniform(-4.7, 4.7), R.uniform(.3, 7.7), R.uniform(.3, .75), R.choice(["#a8b04a", "#8a9a4a", "#c8b050"]))
    for k in range(9): # cracks
        x, z = R.uniform(-4, 4), R.uniform(.6, 7)
        for j in range(4): u, v = x + R.uniform(-.5, .5), z + R.uniform(.15, .4); n = np.array([-(v - z), u - x]); n = n / np.linalg.norm(n) * .03; g.poly("plain", [(x - n[0], .06, z - n[1]), (u - n[0], .06, v - n[1]), (u + n[0], .06, v + n[1]), (x + n[0], .06, z + n[1])], "#6a4a3a"); g.poly("plain", [(x - n[0], .06, z - n[1]), (u - n[0], .06, v - n[1]), (u + n[0], .06, v + n[1]), (x + n[0], .06, z + n[1])][::-1], "#6a4a3a"); x, z = u, v
    return g
def hf(x, z):
    e = min(1, max(0, min(5 - abs(x), z, 8 - z) / .35)); y = 0
    for a, b in PITS: d = math.hypot(x - a, z - b); y += -.62 * math.exp(-(d / .55) ** 4) + .20 * math.exp(-((d - .95) / .26) ** 2)
    return e * (y + .05 * math.sin(x * 5.1) * math.sin(z * 4.3))
def holes():
    g = Geo(); terr(g, "gravel", -5, 5, 0, 8, 56, 44, hf, lambda x, z: dirt(x, z, .10 if hf(x, z) > .1 else 0) if hf(x, z) > -.25 else "#5a3626")
    for k, (a, b) in enumerate(PITS): t = k * 1.7; x, z = a + 1.15 * math.cos(t), b + .95 * math.sin(t); abs(x) < 4.6 and .4 < z < 7.6 and [g.ball("gravel", (x + .22 * u, .12 + .12 * (u == 0), z + .1 * u), .38 - .06 * abs(u), dirt(x + u, z, .06), 9, 6, .75, .18, k + u + 1) for u in (-1, 0, 1)]
    return g
def rows():
    g = Geo(); f = lambda x, z: (.17 * max(0, math.cos((x - .5) * 2 * PI)) if abs(x) < 4.8 and .15 < z < 7.85 else 0); terr(g, "gravel", -5, 5, 0, 8, 60, 16, f, lambda x, z: "#7c4e34" if f(x, z) > .06 else "#5e3a2a")
    for i in range(10):
        for j in range(10):
            x, z = -4.5 + i, .55 + .78 * j; q = .9 + .25 * math.sin(i * 3 + j * 5); [g.ball("leaf", (x + .13 * math.cos(a) * q, .30 * q, z + .13 * math.sin(a) * q), .17 * q, ["#4a9a4a", "#5fb04c", "#3f8a48"][(i + j + int(a)) % 3], 7, 5, .7, .25, i + j) for a in (0, 2.1, 4.2)]
            if (i * 3 + j) % 4 == 0: g.ball("plain", (x, .46 * q, z), .055, "#fffaf0", 6, 5)
            if (i + 2 * j) % 7 == 0: g.ball("plain", (x + .3, .13, z + .1), .11, "#d8a868", 8, 6, .8, .1, i)
    return g
def barn():
    g = Geo(); W, D, H = 8.4, 7, 4.8; lean = lambda x, y, z: (x + .10 * y, y, z)
    for i in range(24):
        x0 = -W / 2 + i * W / 24; w = W / 24 - .02; c = ["#8a7a78", "#7a6a6c", "#988880", "#6e6066"][(i * 5) % 4]; top = H + 3.0 * (1 - abs(x0 + w / 2) / (W / 2)); lo = R.choice([0, 0, .12, .3]) # vertical planks, some short, some missing
        if i in (4, 19): top -= 1.6
        if -1.7 < x0 + w / 2 < 1.7: lo = 3.4
        for z, o in ((-D / 2, 1), (D / 2, -1)): q = [lean(x0 + w, lo, z), lean(x0, lo, z), lean(x0, top, z), lean(x0 + w, top, z)]; [g.poly("wood", Q, c, nv=(1, 5)) for Q in (q, q[::-1])]
    g.box("plain", 0, 0, 0, W - .5, H - .4, D - .5, "#2a2028")
    for s in (-1, 1): [g.poly("wood", Q, ["#8a7a78", "#7a6a6c"][k % 2], nv=(2, 4)) for k in range(14) for q in ([lean(s * W / 2, 0, -D / 2 + k * .5), lean(s * W / 2, 0, -D / 2 + k * .5 + .47), lean(s * W / 2, H, -D / 2 + k * .5 + .47), lean(s * W / 2, H, -D / 2 + k * .5)],) for Q in (q, q[::-1])]
    for s in (-1, 1):
        for i in range(6):
            for j in range(4):
                if (i * 3 + j * 7 + s) % 11 == 0: continue
                u, v = -D / 2 - .4 + i * 1.3, j / 4; p = lambda t, z: lean(s * (W / 2 + .5) * (1 - t), H - .35 + 3.5 * t, z); q = [p(v, u), p(v, u + 1.28), p(v + .27, u + 1.28), p(v + .27, u)]; [g.poly("metal", Q, ["#a8583c", "#8a6a6c", "#b86a44"][(i + 2 * j) % 3], nv=(2, 2)) for Q in (q, q[::-1])]
    for s in (-1, 1): g.push(s * 1.75, 0, -D / 2 - .1, s * .28); wb(g, "wood", s * .0, 0, 0, 1.6, 3.3, .1, "#7a3c34", .02); [wb(g, "wood", 0, y, -.07, 1.6, .16, .06, "#a89c90", .01) for y in (.2, 1.6, 3.0)]; g.pop()
    [wb(g, "wood", x, y, -D / 2 - .08, 1.7, .22, .06, "#c8a880", .01) for x, y in ((-3.0, 1.6), (3.1, 2.4), (-2.9, 3.4))]; wb(g, "wood", .5, 5.1, -D / 2 - .05, 1.3, 1.2, .08, "#4a3a40", .02)
    [g.ball("leaf", (-4.25 + .10 * (.4 + .5 * k) + .15 * math.sin(k), .4 + .5 * k, -D / 2 - .1), .36, ["#4a8a4a", "#5fa04c"][k % 2], 7, 5, .8, .3, k) for k in range(8)]; [tuft(g, x, -D / 2 - .4, .6, "#8a9a4a") for x in np.arange(-4, 4.2, .5) if abs(x) > 1]; barrel(g, 2.9, 0, -4.2, 1.0); crate(g, -3.2, 0, -4.4, .9, "#a8805a"); return g
def plank(): g = Geo(); wb(g, "wood", 0, -.06, 0, .30, .08, 2.6, "#9a8a80", .015); return g
def rubble():
    g = Geo(); g.ball("gravel", (0, -.6, 0), 3.4, "#a89a90", 14, 7, .42, .15, 2)
    for k in range(64):
        a, q = R.uniform(0, 6.28), R.uniform(0, 3.8); x, z, y = q * math.cos(a), q * math.sin(a), max(.05, 1.0 - q * .24) + R.uniform(-.1, .25); d = np.array([math.cos(a * 3 + k), R.uniform(-.25, .3), math.sin(a * 3 + k)]) * R.uniform(.7, 1.5); c = R.choice(["#8a7a78", "#988880", "#7a3c34", "#c8a880", "#6e6066"]); g.cyl("wood", (x - d[0], max(.05, y - d[1]), z - d[2]), (x + d[0], max(.05, y + d[1]), z + d[2]), .15, c, n=4)
    return g
def crane(): # nose (boom) towards -x, tip at (-5.6, 9.4, 0)
    g = Geo(); [(wb(g, "plain", 0, 0, s * 1.15, 4.0, .95, .75, K, .25, .15), [g.cyl("plain", (x, .48, s * 1.15 + s * .38), (x, .48, s * 1.15 + s * .42), .3, "#6a7290", n=14) for x in (-1.4, -.5, .5, 1.4)]) for s in (-1, 1)]; wb(g, "plain", 0, .95, 0, 2.6, .3, 2.2, "#3a3a4c", .05); wb(g, "plain", .7, 1.25, 0, 2.8, 1.7, 2.3, ORO, .12, .3); wb(g, "plain", 1.9, 1.5, 0, .9, 1.3, 2.1, "#d8a82c", .10)
    wb(g, "plain", -1.0, 1.25, -.55, 1.2, 2.1, 1.1, ORO, .08, .3); g.box("glass", -1.62, 2.0, -.55, .05, 1.05, .9, "#9ac8e0"); g.box("glass", -1.0, 2.0, -1.12, .95, 1.05, .05, "#9ac8e0"); [g.box("plain", .1 + .5 * k, 1.6, -1.17, .28, .2, .03, K) for k in range(4)]
    A, B = np.array([-.6, 1.8, .4]), np.array([-5.6, 9.4, 0]); o = [np.array(v) * .28 for v in ((.8, .5, 1), (.8, .5, -1), (-.8, -.5, 1), (-.8, -.5, -1))]
    for v in o: g.cyl("plain", A + v, B + v * .4, .055, RED, n=6, cap=False)
    for k in range(12): u, w = k / 12, (k + 1) / 12; p = lambda t, v: A + (B - A) * t + v * (1 - .6 * t); g.cyl("plain", p(u, o[0]), p(w, o[1]), .035, RED, n=5, cap=False); g.cyl("plain", p(u, o[1]), p(w, o[3]), .035, RED, n=5, cap=False); g.cyl("plain", p(u, o[2]), p(w, o[0]), .035, RED, n=5, cap=False)
    g.cyl("plain", (-5.6, 9.4, -.2), (-5.6, 9.4, .2), .28, "#3a3a4c", n=14); return g
def ball(): g = Geo(); g.ball("plain", (0, 0, 0), .85, "#4a4a5e", 18, 12); g.cyl("plain", (0, .8, 0), (0, 1.1, 0), .16, "#8a94a8", n=10); [g.ball("plain", (.84 * math.cos(a), .1, .84 * math.sin(a)), .07, "#8a94a8", 6, 5) for a in np.arange(8) * PI / 4]; return g
PX, PZ = -12.5, 6.5
def basin(g, m, c, dep, tile=1.0): # vertical sides + bottom of the hole left in lt_land
    a, b, d, e = -17, -8, 3, 10; P = lambda q, n: g.poly(m, q, c, nv=n, tile=tile); P([(a, -dep, e), (b, -dep, e), (b, -dep, d), (a, -dep, d)], (12, 10)); P([(a, -dep, d), (b, -dep, d), (b, 0, d), (a, 0, d)], (12, 3)); P([(b, -dep, e), (a, -dep, e), (a, 0, e), (b, 0, e)], (12, 3)); P([(a, -dep, e), (a, -dep, d), (a, 0, d), (a, 0, e)], (10, 3)); P([(b, -dep, d), (b, -dep, e), (b, 0, e), (b, 0, d)], (10, 3))
def pond():
    g = Geo(); basin(g, "gravel", "#6a5a3a", .5); rag = lambda t: 1 + .10 * math.sin(3 * t) + .06 * math.sin(7 * t)
    # muddy bank from the ellipse to the square hole, then the green water
    n = 40
    for k in range(n):
        T = [2 * PI * (k + i) / n for i in (0, 1)]; I = [(PX + 3.7 * rag(t) * math.cos(t), -.12, PZ + 2.8 * rag(t) * math.sin(t)) for t in T]; O = [(PX + max(-4.5, min(4.5, 6.4 * math.cos(t))), .01, PZ + max(-3.5, min(3.5, 5.0 * math.sin(t)))) for t in T]; g.poly("gravel", [I[0], I[1], O[1], O[0]][::-1], ["#8a7048", "#7a6440"][k % 2], nv=(2, 3)); g.poly("gravel", [I[0], I[1], O[1], O[0]], ["#8a7048", "#7a6440"][k % 2], nv=(2, 3))
    g.poly("plain", [(-16.6, -.16, 9.8), (-8.4, -.16, 9.8), (-8.4, -.16, 3.2), (-16.6, -.16, 3.2)], "#5a7a3a", nv=(14, 10)); [g.cyl("plain", (x, -.15, z), (x, -.13, z), q, "#8ab048", n=9) for x, z, q in ((R.uniform(-15.4, -9.6), R.uniform(4.6, 8.6), R.uniform(.15, .4)) for _ in range(22))]
    for k in range(46): a = 2 * PI * k / 46; q = R.uniform(1.0, 1.15); x, z = PX + 3.7 * q * math.cos(a), PZ + 2.8 * q * math.sin(a); (z > 4.6 or k % 3 == 0) and [(g.cyl("plain", (x + .1 * u, -.1, z), (x + .22 * u, R.uniform(.8, 1.5), z), .03, "#6a8a3a", .008, n=4, cap=False), u == 0 and g.cyl("plain", (x, 1.1, z), (x, 1.42, z), .06, "#7a4a2a", n=7)) for u in (-1, 0, 1)]
    g.push(-13.6, -.30, 7.0, .5); [wb(g, "wood", s * .55, 0, 0, .1, .5, 2.8, "#8a6a4a", .02) for s in (-1, 1)]; wb(g, "wood", 0, 0, 0, 1.0, .1, 2.7, "#6a4e3a", .01); [wb(g, "wood", 0, .38, z, 1.1, .06, .26, "#a8805a", .01) for z in (-.6, .6)]; g.pop(); g.cyl("plain", (-10.6, -.1, 5.6), (-10.6, .1, 5.5), .42, K, n=16); g.cyl("plain", (-10.6, .1, 5.5), (-10.6, .11, 5.5), .24, "#5a7a3a", n=14); return g
def pool():
    g = Geo(); basin(g, "plain", "#9ae0f0", 1.5)
    for i in range(18):
        for j in range(14): (i + j) % 2 and g.poly("plain", [(-17 + .5 * i, -.23, 3.5 + .5 * j), (-16.5 + .5 * i, -.23, 3.5 + .5 * j), (-16.5 + .5 * i, -.23, 3 + .5 * j), (-17 + .5 * i, -.23, 3 + .5 * j)], "#62cde8")
    g.poly("plain", [(-17, -.24, 10), (-8, -.24, 10), (-8, -.24, 3), (-17, -.24, 3)], "#4ec0e4", nv=(18, 14)); [g.poly("plain", [(x, -.21, z + .10), (x + w, -.21, z + .10), (x + w, -.21, z), (x, -.21, z)], "#f0fcff") for x, z, w in ((R.uniform(-16.6, -9.2), R.uniform(3.3, 9.6), R.uniform(.4, 1.1)) for _ in range(34))]
    for x, z, w, d in ((-12.5, 2.6, 10.6, .9), (-12.5, 10.4, 10.6, .9), (-17.4, 6.5, .9, 7), (-7.6, 6.5, .9, 7)): wb(g, "slab", x, -.02, z, w, .14, d, "#fff4e0", .04)
    [wb(g, "plain", -12.5, -.10 - .13 * k, 10 - .02, 9, .12, .03, ["#fffaf0", "#3a8ac8"][k % 2], .005) for k in range(2)]
    # diving board (over the water from +x side), ladder
    [wb(g, "plain", -7.3, 0, 6.5 + s * .3, .9, 1.05, .10, "#e8ecf4", .02) for s in (-1, 1)]; wb(g, "plain", -8.6, 1.06, 6.5, 3.6, .09, .62, "#3a8ac8", .03, .4); wb(g, "plain", -10.2, 1.155, 6.5, .4, .01, .62, RED, .002); [wb(g, "plain", -6.85, .18 + .28 * k, 6.5, .2, .06, .6, "#c8d0dc", .01) for k in range(3)]
    [g.cyl("plain", (-15.6 + s * .28, -.6, 9.9), (-15.6 + s * .28, .85, 9.95), .045, "#dfe6f0", n=8) for s in (-1, 1)]; [g.cyl("plain", (-15.88, y, 9.9), (-15.32, y, 9.9), .035, "#dfe6f0", n=6) for y in (.1, .4)]
    # parasol, two loungers, flamingo ring, beach ball
    g.cyl("wood", (-14.4, 0, 11.7), (-14.4, 3.0, 11.7), .06, CREAM, n=8); [g.poly("plain", Q, [RED, "#fffaf0"][k % 2]) for k in range(12) for q in ([(-14.4 + 1.8 * math.cos(k * PI / 6), 2.45, 11.7 + 1.8 * math.sin(k * PI / 6)), (-14.4 + 1.8 * math.cos((k + 1) * PI / 6), 2.45, 11.7 + 1.8 * math.sin((k + 1) * PI / 6)), (-14.4, 3.1, 11.7), (-14.4, 3.1, 11.7)],) for Q in (q, [q[1], q[0], q[2], q[2]])]
    for x in (-13.0, -10.9): wb(g, "wood", x, .3, 11.6, .8, .08, 1.3, "#b8783c", .01); wb(g, "plain", x, .38, 11.5, .74, .12, 1.3, "#ff9a7a", .04); g.push(x, .4, 12.25, 0); q = [(-.37, 0, 0), (.37, 0, 0), (.37, .85, .4), (-.37, .85, .4)]; [g.poly("plain", Q, "#ff9a7a") for Q in (q, q[::-1])]; g.pop(); [g.box("wood", x + s * .34, 0, 11.6 + t * .5, .07, .3, .07, "#8a5a3a") for s in (-1, 1) for t in (-1, 1)]
    C = (-13.9, -.12, 5.4); P = [(C[0] + .5 * math.cos(a), C[1], C[2] + .5 * math.sin(a)) for a in np.linspace(0, 2 * PI, 17)]; [g.cyl("plain", a, b, .17, ["#ff8ab4", "#ff9ec4"][k % 2], n=9, cap=False) for k, (a, b) in enumerate(zip(P, P[1:]))]; N = [(C[0], .0, C[2] - .5), (C[0], .45, C[2] - .72), (C[0], .85, C[2] - .55), (C[0], .98, C[2] - .78), (C[0], .85, C[2] - .98)]; [g.cyl("plain", a, b, .09, "#ff8ab4", n=8) for a, b in zip(N, N[1:])]; g.cyl("plain", N[-1], (C[0], .72, C[2] - 1.06), .07, K, .02, n=7)
    g.ball("plain", (-10.4, -.02, 8.3), .34, "#fffaf0", 12, 8); [g.cyl("plain", (-10.4, -.02, 8.3), (-10.4 + .35 * math.cos(a), .06, 8.3 + .35 * math.sin(a)), .12, c, n=8) for a, c in ((-1.6, RED), (.4, ORO), (2.5, "#3a8ac8"))]; return g
def scare(): # origin at the foot, face towards -z
    g = Geo(); W = "#8a5a3a"; g.ball("gravel", (0, -.02, 0), .62, "#8a5a3a", 12, 6, .36, .2, 3); g.cyl("wood", (0, 0, 0), (0, 2.0, 0), .06, W, .05, n=8); g.cyl("wood", (-.92, 1.45, 0), (.92, 1.45, 0), .045, W, n=8); loft(g, [(0, 1.48, 0, .20, .16), (0, 1.30, 0, .33, .22), (0, .95, 0, .30, .22), (0, .62, 0, .36, .24)], "#4a8ab8", 14)
    for s in (-1, 1): g.cyl("plain", (s * .22, 1.42, 0), (s * .72, 1.45, 0), .14, "#4a8ab8", .16, n=12); [g.cyl("plain", (s * .70, 1.45, 0), (s * (.98 + .04 * (k % 2)), 1.45 + .20 * math.sin(k * 1.26), .18 * math.cos(k * 1.26)), .022, "#f0c85a", n=4) for k in range(9)]
    [g.cyl("plain", (.06 * u, .66, .0), (.13 * u, .34 + .05 * (u % 2), .12 * math.sin(u * 2)), .025, "#f0c85a", n=4) for u in range(-3, 4)]; [wb(g, "plain", x, y, -.235, .17, .17, .03, c, .01) for x, y, c in ((-.12, .92, RED), (.14, 1.12, ORO), (.10, .74, "#fffaf0"))]
    g.ball("plain", (0, 1.80, 0), .33, "#e8d0a0", 16, 11, .98, .04, 2); [g.ball("plain", (s * .12, 1.86, -.30), .055, K, 9, 7) for s in (-1, 1)]; g.ball("plain", (0, 1.77, -.34), .05, "#e8803c", 7, 5); S = [(-.16 + .08 * k, 1.66 - .05 * math.sin(PI * k / 4), -.305 + .03 * abs(k - 2)) for k in range(5)]; [g.cyl("plain", a, b, .014, K, n=5) for a, b in zip(S, S[1:])]; [g.cyl("plain", (a[0], a[1] - .04, a[2] - .01), (a[0], a[1] + .04, a[2] - .01), .010, K, n=4) for a in S]
    P = [(.24 * math.cos(a), 1.50, .20 * math.sin(a)) for a in np.linspace(0, 2 * PI, 13)]; [g.cyl("plain", a, b, .075, RED, n=8) for a, b in zip(P, P[1:])]; wb(g, "plain", .16, 1.12, -.26, .13, .38, .05, RED, .02)
    g.cyl("plain", (0, 2.02, 0), (0, 2.05, 0), .56, "#f0d068", n=20); g.cyl("plain", (0, 2.05, 0), (0, 2.34, 0), .30, "#e8c458", .24, n=16); g.cyl("plain", (0, 2.05, 0), (0, 2.13, 0), .31, RED, .30, n=16); return g
def kepi(g, x, y, z, k=1): g.cyl("plain", (x, y, z), (x, y + .15 * k, z), .20 * k, "#2a4278", .25 * k, n=16); g.cyl("plain", (x, y + .15 * k, z), (x, y + .17 * k, z), .25 * k, "#3a5a9a", n=16); g.cyl("plain", (x, y - .01, z), (x, y + .04 * k, z), .21 * k, K, n=16); wb(g, "plain", x, y - .02, z - .22 * k, .3 * k, .03, .16 * k, K, .01); g.ball("plain", (x, y + .11 * k, z - .23 * k), .05 * k, ORO, 8, 6)
def coats(): # what the policemen hang on it while they dig
    g = Geo(); B = "#34529a"
    for s, w, ln in ((-1, .66, .0), (1, .62, .10)):
        x = s * w; loft(g, [(x, 1.56, 0, .07, .09), (x, 1.48, 0, .20, .12), (x, 1.30, 0, .23, .15), (x, .95, 0, .20, .15), (x, .58 + ln, 0, .28, .19)], B, 14); [g.cyl("plain", (x + u * .17, 1.46, 0), (x + u * .30, .84 + ln, -.03), .075, "#2c4684", .085, n=10) for u in (-1, 1)]; [g.cyl("plain", (x + u * .295, .86 + ln, -.03), (x + u * .305, .80 + ln, -.03), .09, ORO, n=10) for u in (-1, 1)]
        [g.cyl("plain", (x + u * .02, 1.30, -.165), (x + u * .11, 1.52, -.09), .032, "#5a7ad0", n=6) for u in (-1, 1)]; g.cyl("plain", (x, 1.30, -.16), (x, .62 + ln, -.195), .010, K, n=5); [g.ball("plain", (x + .035, y, -.175), .024, ORO, 7, 5) for y in (.74, .90, 1.06, 1.22)]; g.cyl("plain", (x - .11, 1.24, -.145), (x - .11, 1.24, -.165), .055, ORO, n=6)
    kepi(g, 0, 2.28, 0, 1.15); kepi(g, .02, 2.47, 0, 1.0); kepi(g, .92, 1.60, 0, .8); return g
def mound(): g = Geo(); g.ball("gravel", (0, -.05, 0), .8, "#8a5a3a", 13, 7, .5, .2, 5); [g.ball("gravel", (x, .1, z), .16, "#7c4e34", 7, 5, .8, .3, k) for k, (x, z) in enumerate(((.8, .1), (-.7, .3), (.3, -.7), (-.5, -.5)))]; return g
def shovel(): g = Geo(); g.cyl("wood", (0, .42, 0), (0, 1.38, 0), .032, "#c8904e", n=8); g.cyl("wood", (-.13, 1.40, 0), (.13, 1.40, 0), .035, "#a8683c", n=8); wb(g, "plain", 0, .12, 0, .28, .34, .035, "#b8c0d0", .012, .4); q = [(-.14, .13, -.02), (.14, .13, -.02), (0, -.04, -.02), (0, -.04, -.02)]; [g.poly("plain", Q, "#b8c0d0") for Q in (q, [q[1], q[0], q[2], q[2]])]; return g
LEM, GL = "#fff08a", "#f4f8d0"
def cup(g, x, y, z, k=1.0): g.cyl("plain", (x, y, z), (x, y + .17 * k, z), .055 * k, LEM, .072 * k, n=14); g.cyl("plain", (x, y + .17 * k, z), (x, y + .21 * k, z), .072 * k, GL, .078 * k, n=14); g.cyl("plain", (x + .02 * k, y + .1 * k, z), (x + .07 * k, y + .34 * k, z), .009 * k, RED, n=6); g.cyl("plain", (x - .07 * k, y + .20 * k, z - .02), (x - .07 * k, y + .20 * k, z + .0), .05 * k, "#ffd020", n=12)
def tray():
    g = Geo(); wb(g, "wood", 0, 0, 0, .78, .035, .46, "#c8463a", .012, .3); [wb(g, "wood", *v, "#e05a4a", .01) for v in ((0, .0, -.225, .78, .07, .03), (0, .0, .225, .78, .07, .03), (-.385, .0, 0, .03, .07, .46), (.385, .0, 0, .03, .07, .46))]
    g.cyl("plain", (.02, .035, .04), (.02, .34, .04), .105, LEM, .125, n=18); g.cyl("plain", (.02, .34, .04), (.02, .41, .04), .125, GL, .115, n=18); H = [(.13, .33, .04), (.24, .30, .04), (.24, .15, .04), (.13, .10, .04)]; [g.cyl("plain", a, b, .018, GL, n=7) for a, b in zip(H, H[1:])]; [g.cyl("plain", (.02 + u, .37, .04 + v), (.02 + u, .385, .04 + v), .05, "#ffd020", n=12) for u, v in ((-.04, -.03), (.05, .03))]
    [(g.cyl("plain", (.02 + u, y, -.075), (.02 + u, y, -.092), .052, "#ffd020", n=12), g.cyl("plain", (.02 + u, y, -.09), (.02 + u, y, -.097), .038, "#fff6b0", n=12)) for u, y in ((-.045, .13), (.05, .21), (-.03, .29))]; [g.ball("leaf", (.0 + u, .43, .02), .04, "#4aa84a", 6, 4, .5) for u in (-.05, 0, .05)]
    [cup(g, x, .035, z) for x, z in ((-.27, -.09), (-.22, .10), (.28, -.11))]; return g
def glass(): g = Geo(); cup(g, 0, 0, 0, 1.55); return g
def note(): g = Geo(); wb(g, "plain", 0, 0, 0, .34, .16, .012, "#7ac07a", .003, .3); g.cyl("plain", (0, .08, -.008), (0, .08, -.012), .05, "#e8f4d8", n=12); return g
def bag():
    g = Geo(); g.ball("plain", (0, .40, 0), .44, "#d8b878", 16, 10, .95, .06, 3); g.cyl("plain", (0, .76, 0), (0, .98, 0), .11, "#d8b878", .24, n=14); g.cyl("plain", (0, .76, 0), (0, .82, 0), .14, "#8a4a2a", n=14)
    for k in range(7): a = k * .9; g.push(.10 * math.cos(a), .88 + .03 * (k % 2), .08 * math.sin(a), a); wb(g, "plain", 0, 0, 0, .15, .26, .012, ["#7ac07a", "#8fd08a"][k % 2], .003, .3); g.box("plain", 0, .1, -.008, .06, .06, .004, "#e8f4d8"); g.pop()
    return g
def sheet(): g = Geo(); wb(g, "plain", 0, 0, 0, 1.0, 1.3, .015, "#fff6e0", .004, .3); wb(g, "plain", 0, .0, .02, 1.02, .01, .02, "#e8dcc0", .002); return g
def bar(): g = Geo(); wb(g, "plain", 0, 0, 0, 1.0, .06, .22, K, .01); wb(g, "plain", -.28, .05, 0, .40, .14, .2, RED, .03, .4); wb(g, "plain", .28, .05, 0, .40, .14, .2, "#3a7af0", .03, .4); return g
def vane(): # wheel of the wind pump, axis z, centre 0
    g = Geo(); [g.poly("plain", Q, [RED, CREAM][k % 2]) for k in range(12) for a in (k * PI / 6,) for q in ([(.35 * math.cos(a), .35 * math.sin(a), 0), (1.5 * math.cos(a), 1.5 * math.sin(a), 0), (1.5 * math.cos(a + .36), 1.5 * math.sin(a + .36), .16), (.35 * math.cos(a + .36), .35 * math.sin(a + .36), .05)],) for Q in (q, q[::-1])]; g.cyl("plain", (0, 0, .12), (0, 0, -.12), .16, K, n=12); return g
def room(g, w, h, d, wall, floor, fl="wood"): # back wall at z d, open towards -z
    P = lambda m, q, c, nv: g.poly(m, q, c, nv=nv); P(fl, [(-w, 0, d), (w, 0, d), (w, 0, -4), (-w, 0, -4)], floor, (24, 16)); P("plaster", [(w, 0, d), (-w, 0, d), (-w, h, d), (w, h, d)], wall, (24, 12)); P("plaster", [(-w, 0, d), (-w, 0, -4), (-w, h, -4), (-w, h, d)], wall, (12, 12)); P("plaster", [(w, 0, -4), (w, 0, d), (w, h, d), (w, h, -4)], wall, (12, 12)); P("plaster", [(-w, h, -4), (w, h, -4), (w, h, d), (-w, h, d)], lite(wall, .1), (12, 8)); wb(g, "wood", 0, 0, d - .05, 2 * w, .16, .08, "#5a4a5a", .01)
def hang(g, x, y, z, c="#3a8a6a"): g.cyl("plain", (x, y + .3, z), (x, y + 3, z), .02, K, n=5); g.cyl("plain", (x, y, z), (x, y + .32, z), .42, c, .08, n=18); g.ball("bulb", (x, y, z), .13, "#fff0c0", 10, 7)
def mail(): # prison mail room; counter in front of the two guards
    g = Geo(); room(g, 3.2, 4.2, 2.6, "#7a90a8", "#5a6478", "slab")
    for i in range(8):
        for j in range(5):
            x, y = -2.0 + .56 * i, 1.0 + .46 * j; wb(g, "wood", x, y, 2.45, .54, .44, .3, "#a8784a", .02); g.box("plain", x, y + .05, 2.29, .44, .34, .02, "#3a2a2c"); [wb(g, "plain", x + R.uniform(-.06, .06), y + .06 + .05 * k, 2.26, .36, .04, .12, R.choice(["#fff6e0", "#f0dcc0", "#d8e8f4", "#f4c8b8"]), .004) for k in range((i * 3 + j * 5) % 5)]
    wb(g, "wood", 0, .9, .15, 4.6, .12, 1.2, "#b8804a", .03); wb(g, "wood", 0, 0, .25, 4.3, .9, .9, "#7a5238", .03); [wb(g, "wood", x, .15, -.22, 1.2, .6, .05, "#8a6040", .02) for x in (-1.4, 0, 1.4)]
    for x, n in ((-1.75, 11), (-1.2, 6), (1.35, 14), (1.85, 8)): [wb(g, "plain", x + R.uniform(-.04, .04), 1.02 + .045 * k, .15 + R.uniform(-.04, .04), .46, .04, .32, ["#fff6e0", "#f0dcc0", "#d8e8f4", "#f4c8b8"][(k * 3 + n) % 4], .004) for k in range(n)]
    wb(g, "plain", .75, 1.02, -.15, .22, .06, .16, K, .01); g.cyl("wood", (.75, 1.08, -.15), (.75, 1.24, -.15), .04, RED, .06, n=10); hang(g, 0, 3.0, .3); [g.cyl("plain", (2.5 + .16 * k, 2.2, 2.5), (2.5 + .16 * k, 3.4, 2.5), .03, K, n=6) for k in range(4)]; g.box("bulb", 2.74, 2.2, 2.56, .62, 1.2, .02, "#9ab8ff"); return g
def kitchen():
    g = Geo(); room(g, 3.4, 4.2, 2.6, "#e8b878", "#a86a44"); [g.box("plain", x, 1.3, 2.585, .10, 2.9, .01, "#f4d09a") for x in np.arange(-3.2, 3.3, .5)]; wb(g, "wood", 0, 1.2, 2.54, 6.8, .1, .1, "#8a4e30", .01); wb(g, "plain", 0, .1, 2.56, 6.8, 1.1, .05, "#c87a50", .01)
    wb(g, "wood", -1.2, 1.55, 2.55, 1.7, 1.6, .12, CREAM, .03); g.box("bulb", -1.2, 1.65, 2.48, 1.5, 1.4, .02, "#5a6ac8"); g.box("plain", -1.2, 1.65, 2.45, .06, 1.4, .03, CREAM); g.box("plain", -1.2, 2.32, 2.45, 1.5, .06, .03, CREAM); [wb(g, "plain", -1.2 + s * .82, 1.5, 2.40, .42, 1.8, .10, RED, .04) for s in (-1, 1)]; [g.ball("plain", (-1.2 + u, 1.65 + v, 2.47), .035, "#fff8d8", 6, 5) for u, v in ((-.5, 1.1), (-.2, .9), (.4, 1.2), (.55, .7), (.15, 1.25))]
    wb(g, "wood", 0, .86, .2, 2.9, .10, 1.2, "#c8844a", .03); [wb(g, "wood", s * 1.25, 0, .2 + t * .42, .13, .86, .13, "#9a5a34", .02) for s in (-1, 1) for t in (-1, 1)]; g.cyl("plain", (-1.05, .96, .1), (-1.05, 1.16, .1), .11, "#4a8ab8", .12, n=14); cup(g, .95, .96, -.1, 1.1)
    wb(g, "plain", 1.7, 0, 2.05, 1.2, 1.2, 1.0, "#e8ecf0", .05); [g.cyl("plain", (1.7 + u, 1.2, 2.0), (1.7 + u, 1.23, 2.0), .2, K, n=14) for u in (-.3, .3)]; wb(g, "plain", 1.7, .2, 1.53, .9, .6, .04, "#8a94a8", .02); g.cyl("plain", (2.0, 1.23, 2.0), (2.0, 1.5, 2.0), .2, RED, .17, n=14); g.cyl("plain", (1.4, 1.23, 2.0), (1.4, 4.2, 2.3), .01, K, n=4)
    wb(g, "wood", 1.6, 2.35, 2.5, 1.0, 1.1, .08, ORO, .03, .3); g.box("plain", 1.6, 2.45, 2.44, .8, .9, .02, "#f4d8b8"); hang(g, 0, 3.05, .1, RED); return g
def office():
    g = Geo(); room(g, 3.4, 4.2, 2.6, "#5a6a98", "#6a5058"); wb(g, "wood", -.2, 1.1, 2.54, 4.6, 2.6, .1, "#8a5a3a", .03); g.box("plain", -.2, 1.22, 2.47, 4.36, 2.36, .02, "#d8a468")
    wb(g, "wood", .9, .80, .0, 2.4, .10, 1.1, "#8a5236", .03); [wb(g, "wood", .9 + s * .95, 0, 0, .4, .8, .9, "#6a3c2c", .02) for s in (-1, 1)]; g.cyl("plain", (1.75, .9, .1), (1.75, 1.35, .1), .025, ORO, n=7); g.cyl("plain", (1.75, 1.3, .1), (1.75, 1.52, .1), .20, "#3a8a6a", .08, n=14); [wb(g, "plain", .3, .9 + .03 * k, .1, .5, .025, .36, ["#fff6e0", "#f0dcc0"][k % 2], .004) for k in range(5)]; g.cyl("plain", (1.1, .9, -.2), (1.1, 1.06, -.2), .07, "#fffaf0", n=12)
    wb(g, "plain", 2.8, 0, 2.1, .9, 1.9, .8, "#6a7a98", .03); [(wb(g, "plain", 2.8, .1 + .6 * k, 1.68, .8, .54, .04, "#7a8ab0", .02), wb(g, "plain", 2.8, .4 + .6 * k, 1.64, .24, .05, .04, "#c8d0dc", .01)) for k in range(3)]; hang(g, .2, 3.35, .2); return g
def pbench(): # freshly painted park bench, wet and shiny, with the sign's board on a string and the paint pot
    g = Geo(); C = "#2fae5a"; [wb(g, "plain", 0, .46, -.22 + .15 * k, 2.4, .06, .13, C, .015, .5) for k in range(4)]; [wb(g, "plain", 0, .68 + .16 * k, .32 + .03 * k, 2.4, .12, .05, C, .015, .5) for k in range(3)]
    for s in (-1, 1): q = s * .98; wb(g, "plain", q, 0, -.2, .07, .46, .08, K, .01); wb(g, "plain", q, 0, .34, .07, 1.15, .07, K, .01); wb(g, "plain", q, .40, .06, .07, .07, .6, K, .01); wb(g, "plain", q, .74, -.02, .09, .06, .66, C, .015, .5)
    [g.cyl("plain", (x, y, z), (x, y - h, z), .022, C, .03, n=7) for x, y, z, h in ((-.7, .66, .30, .12), (.5, .46, -.29, .16), (.1, .46, -.29, .1), (.86, .46, -.29, .2))]; g.cyl("plain", (1.55, 0, -.2), (1.55, .30, -.2), .17, "#c8d0dc", .18, n=16); g.cyl("plain", (1.55, .30, -.2), (1.55, .31, -.2), .16, C, n=16); g.cyl("wood", (1.62, .28, -.2), (1.85, .62, -.1), .03, "#c8904e", n=7); [g.cyl("plain", (x, .01, z), (x, .02, z), r, C, n=10) for x, z, r in ((1.2, -.5, .1), (1.0, -.3, .06), (1.75, -.55, .08))]; return g
def park():
    g = Geo(); g.poly("leaf", [(-30, 0, 34), (30, 0, 34), (30, 0, -14), (-30, 0, -14)], "#8ac858", nv=(30, 24), tile=4); terr(g, "slab", -12, 12, -4, 2.2, 24, 6, lambda x, z: .02, lambda x, z: "#e8d0b0"); terr(g, "slab", -1.6, 1.6, 2.2, 8, 4, 6, lambda x, z: .02, lambda x, z: "#e8d0b0")
    [g.cyl("stone", (0, y, 10.5), (0, y + h, 10.5), r, c, r2, n=20) for y, h, r, c, r2 in ((0, .6, 3.0, "#d8c8c0", 3.0), (.6, .02, 2.75, "#6ac8e8", 2.75), (.5, 1.5, .4, "#d8c8c0", .3), (1.9, .22, .4, "#d8c8c0", 1.3), (2.1, .9, .22, "#d8c8c0", .16), (2.9, .15, .2, "#d8c8c0", .7))]; [g.cyl("plain", (1.2 * math.cos(a), 2.12, 10.5 + 1.2 * math.sin(a)), (1.6 * math.cos(a), .62, 10.5 + 1.6 * math.sin(a)), .05, "#d8f4ff", n=5) for a in np.arange(12) * PI / 6]
    for s in (-1, 1): [tree(g, s * x, z, q) for x, z, q in ((5.0, 5, 1.2), (8.6, 9, 1.4), (6.2, 13, 1.5), (3.6, 16.5, 1.3), (11, 3.5, 1.3))]; lampost(g, s * 2.6, 2.6, 3.4); [g.ball("leaf", (s * (2.4 + .5 * k), .3, 3.6 + .2 * (k % 2)), .38, ["#4a9a58", "#e8506a", "#5aa84a", "#ffd23c"][k % 4], 8, 6, .8, .2, k) for k in range(9)]
    for k in range(9): house(g, -28 + 7.1 * k, 23, 7, [8.8, 11.4, 9.6][k % 3], ["#e8b48a", "#8fb0c8", "#f0d8a8", "#b8a0c8", "#e89a84", "#9ac0a8"][(k * 2) % 6], -1, k)
    wb(g, "stone", -4, 0, 32, 4.4, 16, 4.4, "#f4e4d0", .08); g.cyl("wood", (-4, 16, 32), (-4, 24, 32), 3.4, "#7a4a6a", .1, n=4); g.cyl("plain", (-4, 13, 29.75), (-4, 13, 29.6), 1.2, "#fffaf0", n=22); g.box("plain", -4, 13, 29.55, .12, .9, .05, K); g.box("plain", -3.7, 12.95, 29.55, .65, .12, .05, K)
    for x, z, r in ((-46, 60, 30), (-10, 70, 36), (30, 64, 32), (58, 44, 28), (-62, 30, 28)): g.ball("leaf", (x, -6, z), r, "#5a8a7a", 14, 8, .7, .08, int(r))
    return g
M = dict(land=land, rocky=rocky, holes=holes, rows=rows, barn=barn, plank=plank, rubble=rubble, crane=crane, ball=ball, pond=pond, pool=pool, scare=scare, coats=coats, mound=mound, shovel=shovel, tray=tray, glass=glass, note=note, bag=bag, sheet=sheet, bar=bar, vane=vane, mail=mail, kitchen=kitchen, office=office, bench=pbench, park=park)
if __name__ == "__main__":
    for n in sys.argv[1:] or M: big = n in ("land", "park"); A = M[n]().arrays(); bake(A, 14 if big else 22, 3 if big else 1.2 if n in ("mail", "kitchen", "office", "barn", "holes", "pond", "pool") else .7, .72, skip=("bulb",)); save(A, "lt_" + n + ".bin")
