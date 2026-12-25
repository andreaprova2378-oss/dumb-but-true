"""Tug of war against a train. Rope along z. ro_town: square x -12..12, z -9..32, brick wall on z -9 (hole x -2.6..2.6, y 0..3.5, filled by the film), rails along x on z -15.5, clock tower at (5.6, -9.8) with faces at y 8.2 (to +z), town hall at z 33 with a clock at (0, 9.4, 32.3) to -z.
ro_stand ro_awn fruit stand, ro_lamp street lamp with its clod, ro_loco (nose +x) ro_wag ro_wheel, ro_yard laundry yard, ro_sheet, ro_wed wedding, ro_land railway along +z, ro_class, ro_volc, ro_table, ro_case. python3 rope.py [name...]"""
import sys, random, os; from geo import *; from kitp import wb, lite, crate, barrel, lampost, bench; from animals import loft
_a, sys.argv = sys.argv, ["letter.py", "-"]; _s = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "letter.py")).read().split("\nM = dict(")[0]; _g = {"__file__": os.path.abspath(__file__)}; exec(_s, _g); sys.argv = _a; house, tree, tuft, pfence, window = (_g[k] for k in ("house", "tree", "tuft", "pfence", "window"))
R = random.Random(9); PI = math.pi; RED, ORO, K, CREAM, IRON = "#d8382e", "#f4c83c", "#2a2636", "#fbf2dc", "#4a566e"; PAL = ["#e8b48a", "#8fb0c8", "#f0d8a8", "#b8a0c8", "#e89a84", "#9ac0a8"]
def fl(g, m, x0, x1, z0, z1, y, c, nv, tile=2): g.poly(m, [(x0, y, z1), (x1, y, z1), (x1, y, z0), (x0, y, z0)], c, nv=nv, tile=tile)
def clockface(g, x, y, z, r, s): # s = 1 looks to +z
    g.cyl("plain", (x, y, z - s * .1), (x, y, z), r + .12, ORO, n=30); g.cyl("plain", (x, y, z - s * .05), (x, y, z + s * .03), r, "#fffdf5", n=30); [wb(g, "plain", x + r * .82 * math.sin(a), y + r * .82 * math.cos(a) - .06 * r, z + s * .04, .07 * r + .02, .13 * r, .03, K, .004) for a in np.arange(12) * PI / 6]
def bunting(g, a, b, sag=1.0, n=16):
    P = [(a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n - sag * 4 * (k / n) * (1 - k / n), a[2] + (b[2] - a[2]) * k / n) for k in range(n + 1)]
    for k, (p, q) in enumerate(zip(P, P[1:])): g.cyl("plain", p, q, .02, K, n=4, cap=False); m = [(p[i] + q[i]) / 2 for i in range(3)]; t = [p, q, (m[0], m[1] - .55, m[2]), (m[0], m[1] - .55, m[2])]; c = [RED, ORO, "#4aa0d8", CREAM, "#5ab86a"][k % 5]; g.poly("plain", t, c); g.poly("plain", [q, p, t[2], t[2]], c)
def rails(g, x0, x1, z): # along x
    fl(g, "gravel", x0, x1, z - 1.7, z + 1.7, .02, "#a89488", (int((x1 - x0) / 2), 3)); [wb(g, "wood", x, .02, z, .32, .12, 2.5, "#7a5a44", .02) for x in np.arange(x0 + .4, x1, .85)]; [wb(g, "plain", (x0 + x1) / 2, .14, z + s * .72, x1 - x0, .14, .1, "#aab4c8", .02, .5) for s in (-1, 1)]
def town():
    g = Geo()
    for i in range(24):
        for j in range(41): x, z = -12 + i, -9 + j; fl(g, "slab", x, x + 1, z, z + 1, 0, ["#d8c0a8", "#ccb29c", "#e0ccb4"][(i * 7 + j * 5 + i * j) % 3], (1, 1), 2)
    # wall, copings, posters are drawn in the film
    for s in (-1, 1): g.box("brick", s * 7.55, 0, -9.2, 9.9, 3.5, .5, "#c8684a"); wb(g, "stone", s * 7.55, 3.5, -9.2, 9.9, .25, .8, "#f0dcc8", .05); wb(g, "stone", s * 7.55, 0, -9.2, 9.9, .4, .7, "#c8b0a4", .04); wb(g, "stone", s * 2.9, 0, -9.2, .7, 4.1, .8, "#f0dcc8", .06); g.ball("stone", (s * 2.9, 4.4, -9.2), .36, "#fff0dc", 12, 9)
    # clock tower
    wb(g, "stone", 5.6, 0, -10.6, 3.0, 6.8, 2.2, "#f0dcc8", .08); wb(g, "stone", 5.6, 6.8, -10.6, 3.5, .3, 2.7, "#fff0dc", .06); g.box("stone", 5.6, 7.1, -10.6, 2.9, 2.6, 2.1, "#f0dcc8"); clockface(g, 5.6, 8.35, -9.5, 1.05, 1); clockface(g, 5.6, 8.35, -11.7, 1.05, -1); wb(g, "stone", 5.6, 9.7, -10.6, 3.5, .3, 2.7, "#fff0dc", .06); g.cyl("wood", (5.6, 10, -10.6), (5.6, 13.6, -10.6), 2.5, "#3a7a8a", .08, n=4); g.ball("plain", (5.6, 13.7, -10.6), .16, ORO, 8, 6); wb(g, "wood", 5.6, 0, -9.45, 1.3, 2.7, .12, "#8a4a34", .04); [g.box("glasslit", 5.6, y, -9.46, .7, 1.2, .05, "#ffd890") for y in (3.7, 5.3)]
    # behind the wall: platform, station, rails
    fl(g, "slab", -40, 40, -12.8, -9.4, .0, "#c8b8b0", (50, 4)); wb(g, "stone", 0, 0, -12.6, 80, .32, 1.8, "#d8ccc4", .04); wb(g, "plain", 0, .32, -13.35, 80, .02, .22, ORO, .004); rails(g, -90, 90, -15.5); fl(g, "leaf", -90, 90, -90, -17.2, -.01, "#8cc45a", (50, 30), 4); rails(g, -90, 90, -20)
    for x in np.arange(-30, 31, 6): abs(x) > 1 and g.cyl("plain", (x, .3, -11.4), (x, 3.5, -11.4), .08, "#3a7a8a", n=8); x < 30 and int(x) not in (-6, 0) and (wb(g, "wood", x + 3, 3.5, -11.7, 6.1, .12, 3.2, RED, .03), [g.poly("plain", [(x + .5 * k, 3.5, -13.31), (x + .5 * k + .5, 3.5, -13.31), (x + .5 * k + .25, 3.2, -13.31), (x + .5 * k + .25, 3.2, -13.31)][::d] if d > 0 else [(x + .5 * k + .5, 3.5, -13.31), (x + .5 * k, 3.5, -13.31), (x + .5 * k + .25, 3.2, -13.31), (x + .5 * k + .25, 3.2, -13.31)], [CREAM, RED][k % 2]) for k in range(12) for d in (1, -1)])
    [bench(g, x, -10.6) for x in (-8, -16, 12)]; [lampost(g, x, -12.2, 3.0) for x in (-21, 21)]
    # two rows of houses
    for s in (-1, 1):
        z = -8
        for k in range(6): w = [7, 8, 6][k % 3]; g.push(s * 12.2, 0, z + w / 2, -s * PI / 2); house(g, 0, 0, w - .15, [8.8, 11.4, 9.6][(k + (s > 0)) % 3], PAL[(k * 2 + (s > 0)) % 6], 1, k + (s > 0)); g.pop(); z += w
        for k in range(3): x, z = s * 10.4, 2 + 8 * k; [g.poly("plain", Q, [RED, CREAM][j % 2]) for j in range(8) for q in ([(x + s * 1.7, 3.3, z + .5 * j), (x + s * 1.7, 3.3, z + .5 * j + .5), (x - s * .1, 2.7, z + .5 * j + .5), (x - s * .1, 2.7, z + .5 * j)],) for Q in (q, q[::-1])]
        [lampost(g, s * 9.2, z, 3.8) for z in (-4, 6, 16, 26)]; [(barrel(g, s * 10.6, 0, z, .8, "#8a5a3c"), g.ball("leaf", (s * 10.6, 1.15, z), .55, "#5aa84a", 11, 8, 1, .2, 3)) for z in (-1, 12.5, 21)]; bench(g, s * 10.3, -6.5); crate(g, s * 9.8, 0, 9.4, .9); crate(g, s * 10.4, .9, 9.5, .6, "#d8a868")
    # town hall at the end, church, hills
    g.box("stone", 0, 0, 37, 17, 8, 8, "#f0dcc0"); wb(g, "stone", 0, 8, 36.8, 17.6, .4, 9, "#fff4e0", .06); [g.cyl("stone", (x, .6, 32.6), (x, 5.6, 32.6), .42, "#fff4e4", .36, n=16) for x in (-6, -3.6, 3.6, 6)]; [wb(g, "stone", 0, .2 * k, 31.6 + .4 * k, 15, .2, 1.6, "#d8c8bc", .02) for k in range(3)]; wb(g, "stone", 0, 5.6, 32.8, 14.4, 1.0, 1.6, "#fff4e0", .06); wb(g, "wood", 0, .6, 32.9, 2.2, 3.8, .2, "#3a7a8a", .04); [window(g, x, 1.5, 32.98, 1.3, 2.2, False) for x in (-4.8, 4.8)]
    wb(g, "stone", 0, 8, 34.6, 4.4, 4.4, 4.2, "#f4e4d0", .08); clockface(g, 0, 10.1, 32.4, 1.35, -1); g.cyl("wood", (0, 12.4, 34.6), (0, 17.4, 34.6), 3.5, "#3a7a8a", .1, n=4)
    for z in (4, 13, 22): bunting(g, (-11.8, 6.6, z), (11.8, 6.6, z), 1.1, 22)
    [g.ball("leaf", (18 * math.cos(a) * 2.2, 1.5, 44 + 10 * math.sin(a * 3)), 4.5, ["#5a9a6a", "#6aac6e"][k % 2], 9, 6, 1, .2, k) for k, a in enumerate(np.arange(0, PI, .35))]; [g.ball("leaf", (x, -14, z), 40, ["#5a8a8a", "#6a94a0", "#5a7a9a"][k % 3], 16, 9, .85, .08, k) for k, (x, z) in enumerate(((-90, 110), (-40, 130), (15, 135), (70, 120), (110, 80), (-120, 60), (-110, -70), (-50, -100), (10, -105), (70, -95), (120, -50)))]
    [tree(g, x, z, q) for x, z, q in ((-6, -24, 1.5), (4, -26, 1.7), (13, -24, 1.4), (-15, -25, 1.6), (22, -28, 1.8), (-25, -27, 1.7), (-10, -34, 1.8), (9, -36, 1.9), (0, -32, 1.6))]; fl(g, "leaf", -90, 90, 32, 100, -.02, "#7cb858", (20, 10), 4); return g
def stand():
    g = Geo(); wb(g, "wood", 0, .75, 0, 3.0, .1, 1.0, "#c8904e", .02); [wb(g, "wood", x, 0, z, .1, .78, .1, "#a8683c", .015) for x in (-1.4, 1.4) for z in (-.4, .4)]; [wb(g, "plain", -1.31 + .375 * k, .3, -.52, .36, .5, .03, [RED, CREAM][k % 2], .005) for k in range(8)]
    for i, c in enumerate(("#ff8a2a", "#e2382e", "#ffd83c", "#6ac04a")): x = -1.1 + .73 * i; wb(g, "wood", x, .85, -.05, .66, .16, .8, "#a8683c", .015); [g.ball("plain", (x - .2 + .2 * (k % 3), 1.05 + .13 * (k // 6), -.3 + .24 * ((k // 3) % 3)), .12, c, 8, 6) for k in range(11)]
    return g
def awn():
    g = Geo(); [wb(g, "wood", x, .85, .45, .08, 1.6, .08, "#a8683c", .015) for x in (-1.45, 1.45)]
    for k in range(10): x = -1.6 + .32 * k; c = [RED, CREAM][k % 2]; q = [(x, 2.25, -.8), (x + .32, 2.25, -.8), (x + .32, 2.65, .6), (x, 2.65, .6)]; g.poly("plain", [q[1], q[0], q[3], q[2]], c); g.poly("plain", q, "#a87a70"); q = [(x + .32, 2.0, -.8), (x, 2.0, -.8), (x, 2.25, -.8), (x + .32, 2.25, -.8)]; g.poly("plain", q, c); g.poly("plain", q[::-1], c)
    return g
def lampm(): g = Geo(); lampost(g, 0, 0, 3.6); g.ball("gravel", (0, -.35, 0), .5, "#8a6a54", 11, 7, .75, .3, 4); [g.ball("stone", (.35 * math.cos(a), -.25, .35 * math.sin(a)), .14, "#c8b0a0", 7, 5, .8, .3, k) for k, a in enumerate((0, 1.4, 2.9, 4.2))]; return g
def loco():
    g = Geo(); C = "#d8342e"; D = "#2a3048"; wb(g, "plain", -.2, .62, 0, 7.4, .28, 1.9, D, .05); g.cyl("plain", (-1.0, 2.0, 0), (3.1, 2.0, 0), .92, C, n=26); [g.cyl("plain", (x, 2.0, 0), (x + .12, 2.0, 0), .96, ORO, n=26) for x in (-.7, .7, 2.0)]; g.cyl("plain", (3.1, 2.0, 0), (3.45, 2.0, 0), .96, D, .90, n=26); g.cyl("plain", (3.45, 2.0, 0), (3.5, 2.0, 0), .5, "#8a94a8", n=20); g.ball("plain", (3.5, 2.0, 0), .12, ORO, 9, 7)
    g.cyl("plain", (2.6, 2.8, 0), (2.6, 3.7, 0), .26, D, .30, n=16); g.cyl("plain", (2.6, 3.7, 0), (2.6, 4.05, 0), .32, ORO, .52, n=16); g.ball("plain", (1.4, 2.95, 0), .42, ORO, 14, 9); g.cyl("plain", (.2, 2.85, 0), (.2, 3.2, 0), .09, ORO, n=9); g.cyl("plain", (.2, 3.2, 0), (.2, 3.34, 0), .15, ORO, n=10) # chimney, dome, whistle
    g.cyl("bulb", (3.42, 3.05, 0), (3.52, 3.05, 0), .2, "#fff6d0", n=14); g.cyl("plain", (3.1, 3.05, 0), (3.44, 3.05, 0), .24, ORO, n=14)
    wb(g, "plain", -2.3, .9, 0, 2.2, 1.2, 2.2, C, .06, .3); [wb(g, "plain", x, 2.1, s * 1.04, .16, 1.5, .12, C, .03) for x in (-3.3, -1.3) for s in (-1, 1)]; wb(g, "plain", -2.3, 3.55, 0, 2.7, .16, 2.6, D, .05, .4); wb(g, "plain", -1.28, 2.1, 0, .1, 1.5, 2.1, C, .03); [wb(g, "plain", 0, 1.32, s * 1.0, 6.2, .08, .3, ORO, .02) for s in (-1, 1)]
    for k in range(7): s = -.9 + .3 * k; g.cyl("plain", (3.6, .95, s), (4.25, .22, s * .75), .05, ORO, n=6)
    wb(g, "plain", 3.55, .55, 0, .2, .4, 2.0, RED, .04); [g.cyl("plain", (3.6, .85, s * .65), (3.85, .85, s * .65), .15, "#8a94a8", n=12) for s in (-1, 1)]; [wb(g, "plain", .6, .80, s * 1.16, 3.4, .12, .08, "#c8d0dc", .02) for s in (-1, 1)]; return g
def wheel(): # axis z, radius .5
    g = Geo(); g.cyl("plain", (0, 0, -.09), (0, 0, .09), .5, "#2a3048", n=24); g.cyl("plain", (0, 0, .09), (0, 0, -.09), .5, "#2a3048", n=24)
    for s in (-1, 1): g.cyl("plain", (0, 0, s * .08), (0, 0, s * .11), .42, RED, n=22); [g.cyl("plain", (0, 0, s * .12), (.4 * math.cos(a), .4 * math.sin(a), s * .12), .04, ORO, n=5) for a in np.arange(6) * PI / 3]; g.cyl("plain", (0, 0, s * .1), (0, 0, s * .16), .1, ORO, n=10)
    return g
def wag():
    g = Geo(); C = "#2f7a68"; wb(g, "plain", 0, .62, 0, 7.6, .26, 2.0, "#2a3048", .05); wb(g, "wood", 0, .88, 0, 7.4, 1.0, 2.2, C, .05, .3); wb(g, "wood", 0, 2.85, 0, 7.4, .3, 2.2, C, .04, .3); wb(g, "plain", 0, 3.15, 0, 7.8, .22, 2.6, "#f0e0c0", .08); wb(g, "plain", 0, 3.35, 0, 7.0, .2, 1.6, "#f0e0c0", .08); wb(g, "plain", 0, 1.86, 0, 7.5, .07, 2.3, ORO, .02)
    for k in range(6): x = -3.0 + 1.2 * k; g.box("glasslit", x, 1.95, 0, .95, .85, 2.1, "#ffe0a0"); [wb(g, "wood", x + .6, 1.9, s * 1.05, .22, .98, .12, C, .02) for s in (-1, 1)]
    [wb(g, "wood", -3.68, 1.9, s * 1.05, .1, .98, .12, C, .02) for s in (-1, 1)]; [wb(g, "wood", e * 3.7, .88, 0, .08, 2.2, .9, "#8a4a34", .02) for e in (-1, 1)]; [(wb(g, "plain", e * 4.1, .7, 0, .8, .1, 2.0, "#2a3048", .02), [g.cyl("plain", (e * 4.45, .75, z), (e * 4.45, 1.6, z), .035, ORO, n=6) for z in (-.9, -.45, .45, .9)], g.cyl("plain", (e * 4.45, 1.6, -.9), (e * 4.45, 1.6, .9), .045, ORO, n=7), g.cyl("plain", (e * 4.4, .55, 0), (e * 4.8, .55, 0), .09, "#8a94a8", n=9)) for e in (-1, 1)]; return g
def yard(): # men come along z from +z to -z; lines across x at z 0, 2, 4
    g = Geo()
    for i in range(12):
        for j in range(16): fl(g, "slab", -6 + i, -5 + i, -6 + j, -5 + j, 0, ["#c8a890", "#bc9a84", "#d4b89c"][(i * 5 + j * 3) % 3], (1, 1))
    for s in (-1, 1):
        g.box("brick" if s > 0 else "plaster", s * 8, 0, 3, 4, 11, 22, ["#d88a6a", "#e8c898"][s > 0])
        for z in (-3, .5, 4, 7.5):
            for y in (1.2, 4.6, 8): wb(g, "wood", s * 5.95, y - .1, z, .14, 1.8, 1.4, CREAM, .02); g.box("glasslit" if (int(z) + int(y)) % 2 else "glass", s * 5.88, y, z, .05, 1.55, 1.1, "#ffd890"); wb(g, "wood", s * 5.8, y - .2, z, .4, .16, 1.5, "#a86a48", .02); [g.ball("leaf", (s * 5.75, y + .05, z - .5 + .25 * k), .15, ["#5aa84a", "#ff6a8a", "#ffd23c"][k % 3], 6, 5) for k in range(5)]
        for y in (3.9, 7.3): wb(g, "plain", s * 5.4, y, 2, 1.2, .1, 8, IRON, .02); [g.cyl("plain", (s * 4.85, y, z), (s * 4.85, y + .9, z), .025, IRON, n=5, cap=False) for z in np.arange(-2, 6.1, .4)]; g.cyl("plain", (s * 4.85, y + .9, -2), (s * 4.85, y + .9, 6), .035, IRON, n=6)
    g.box("brick", 0, 0, 15, 14, 12, 4, "#b8607a"); [(wb(g, "wood", x, y - .1, 12.95, 1.6, 2.0, .14, CREAM, .02), g.box("glasslit", x, y, 12.86, 1.3, 1.75, .05, "#ffd890")) for x in (-3.6, 0, 3.6) for y in (4.2, 7.6)]; g.cyl("stone", (0, 0, 12.9), (0, 3.2, 12.9), .01, K, n=3)
    for z in (0, 2.4, 4.8): [g.cyl("wood", (s * 4.2, 0, z), (s * 4.2, 3.3, z), .07, "#a8683c", n=8) for s in (-1, 1)]; g.cyl("plain", (-4.2, 3.15, z), (4.2, 3.15, z), .02, K, n=5, cap=False)
    g.cyl("wood", (3.3, 0, -2.2), (3.3, .6, -2.2), .5, "#c8904e", .6, n=18); g.cyl("plain", (3.3, .52, -2.2), (3.3, .56, -2.2), .54, "#bfe8f8", n=18); barrel(g, -4.6, 0, -2.6, .9); crate(g, -4.5, 0, 6.8, .9); return g
def sheet(): # hangs from y 0, 1.5 wide, cloth folds
    g = Geo(); n = 12; X = [-.75 + 1.5 * k / n for k in range(n + 1)]; f = lambda x, y: .07 * math.sin(x * 9) * (.3 - y / 1.6) + .05 * math.sin(x * 4 + 1)
    for a, b in zip(X, X[1:]):
        for k in range(6): u, v = -1.75 * k / 6, -1.75 * (k + 1) / 6; q = [(a, v, f(a, v)), (b, v, f(b, v)), (b, u, f(b, u)), (a, u, f(a, u))]; [g.poly("plain", Q, "#fffaf0") for Q in (q, q[::-1])]
    [wb(g, "wood", x, -.08, 0, .06, .2, .08, "#c8904e", .01) for x in (-.6, 0, .6)]; return g
def wed(): # aisle along z, altar at z 5, seen from -z
    g = Geo(); fl(g, "leaf", -40, 40, -16, 30, 0, "#86c257", (40, 24), 3); fl(g, "plain", -1.0, 1.0, -14, 5, .02, "#ff8aa8", (3, 14))
    g.box("stone", 0, 0, 14, 9, 7, 9, "#f8ecd8"); [g.poly("wood", Q, "#b8463a", nv=(4, 4)) for q in ([(-5, 6.8, 9.2), (0, 11, 9.2), (0, 11, 19), (-5, 6.8, 19)], [(0, 11, 9.2), (5, 6.8, 9.2), (5, 6.8, 19), (0, 11, 19)]) for Q in (q, q[::-1])]; g.poly("stone", [(4.5, 7, 9.5), (-4.5, 7, 9.5), (0, 10.7, 9.5), (0, 10.7, 9.5)], "#f8ecd8"); wb(g, "stone", 0, 0, 9.0, 3.0, 13, 3.0, "#fff4e4", .08); g.cyl("wood", (0, 13, 9), (0, 19, 9), 2.4, "#3a7a8a", .08, n=4); g.cyl("glasslit", (0, 9.6, 7.5), (0, 9.6, 7.44), .8, "#ffd890", n=20); wb(g, "wood", 0, 0, 7.45, 1.8, 3.2, .14, "#8a4a34", .04); [wb(g, "glasslit", x, 2, 9.42, 1.0, 2.8, .1, "#ffd890", .02) for x in (-3.2, 3.2)]; wb(g, "plain", 0, 19, 9, .12, 1.1, .12, ORO, .02); wb(g, "plain", 0, 19.5, 9, .6, .12, .12, ORO, .02)
    for a in np.arange(0, PI + .01, PI / 16): p = (1.7 * math.cos(a), 1.7 + 1.6 * math.sin(a), 4.6); g.ball("leaf", p, .28, ["#4a9a4a", "#6ab84a"][int(a * 9) % 2], 8, 6, .9, .2, int(a * 20)); g.ball("plain", (p[0], p[1], p[2] - .25), .13, ["#ff8ab4", "#fffaf0", "#ffd23c"][int(a * 16 / PI) % 3], 8, 6)
    for s in (-1, 1):
        for y in np.arange(.1, 1.8, .26): g.ball("leaf", (s * 1.7, y, 4.6), .25, "#4a9a4a", 8, 6, .9, .2, int(y * 9)); g.ball("plain", (s * 1.7, y + .1, 4.36), .11, ["#ff8ab4", "#fffaf0"][int(y * 4) % 2], 7, 5)
        for z in (-3.5, -1.6, .3, 2.2): [wb(g, "wood", s * 2.9, .42, z, 3.0, .08, .5, CREAM, .02), wb(g, "wood", s * 2.9, .55, z - .28, 3.0, .5, .07, CREAM, .02)]; [wb(g, "wood", s * 2.9 + u, 0, z, .1, .44, .4, "#e0d0b8", .02) for u in (-1.35, 1.35)]; g.ball("plain", (s * 1.35, .9, z - .28), .16, "#ff8ab4", 8, 6)
        pfence(g, s * 6, s * 26, 7.2); [tree(g, s * x, z, q) for x, z, q in ((9, 10, 1.4), (14, 6, 1.2), (12, 16, 1.6), (20, 12, 1.5), (8.5, -2, 1.0))]; [g.ball("leaf", (s * x, -10, z), 34, "#5a8a8a", 14, 8, .8, .08, 3) for x, z in ((60, 70), (20, 90), (90, 20))]
    [tuft(g, R.uniform(-14, 14), R.uniform(-9, 6), R.uniform(.2, .4)) for _ in range(60)]; return g
def land(): # rails along z, from -60 to 260
    g = Geo(); z = -60
    while z < 260:
        d = 12 if z < 60 else 25; fl(g, "gravel", -1.9, 1.9, z, z + d, .02, "#a89488", (4, 6))
        for s in (-1, 1):
            for x0, x1, i in ((1.9, 9, 0), (9, 30, 1), (30, 80, 2)): a, b = sorted((s * x0, s * x1)); fl(g, "leaf", a, b, z, z + d, 0, [["#86c257", "#7cba50"], ["#e8c254", "#8cc45a"], ["#9ccc5e", "#c8a058"]][i][(int(z) // 12 + (s > 0)) % 2], (4, 4), 4)
        z += d
    [wb(g, "wood", 0, .02, z, 2.5, .12, .32, "#7a5a44", .02) for z in np.arange(-50, 120, .85)]; [wb(g, "plain", s * .72, .14, 100, .1, .14, 320, "#aab4c8", .02, .5) for s in (-1, 1)]
    for z in range(-40, 130, 14): g.cyl("wood", (3.6, 0, z), (3.6, 6.2, z), .12, "#7a5640", .08, n=7); wb(g, "wood", 3.6, 5.4, z, 1.6, .12, .12, "#7a5640", .02)
    [tree(g, s * R.uniform(7, 30), z + R.uniform(-3, 3), R.uniform(1, 1.7), n=4) for z in range(-40, 200, 9) for s in (-1, 1)]; [g.cyl("plain", (x - .7, .75, z), (x + .7, .75, z), .75, "#f0c85a", n=14) for x, z in ((-8, 6), (-11, 9), (9, 22), (12, 14), (-14, 30))]
    [g.ball("leaf", (x, -12, z), 38, ["#5a8a8a", "#6a94a0", "#5a7a9a"][k % 3], 16, 9, .9, .08, k) for k, (x, z) in enumerate(((-70, 250), (-25, 290), (30, 285), (75, 240), (-100, 150), (105, 140), (-100, 40), (100, 30), (-60, -110), (0, -130), (60, -110)))]
    [wb(g, "wood", 2.35 + u * .8, 0, 3, .14, 2.6, .14, CREAM, .02) for u in (-1.2, 1.2)]; house(g, -16, 38, 7, 7, "#e89a84", 1, 1); house(g, 18, 52, 8, 9, "#8fb0c8", 1, 2); return g
def klass():
    g = Geo(); [fl(g, "wood", -4 + i, -3 + i, -4 + j, -3 + j, 0, ["#d8a060", "#cc9454"][(i + j) % 2], (1, 1)) for i in range(8) for j in range(8)]; P = lambda m, q, c, nv: g.poly(m, q, c, nv=nv); P("plaster", [(4, 0, 4), (-4, 0, 4), (-4, 4.4, 4), (4, 4.4, 4)], "#8ac0b0", (12, 8)); P("plaster", [(-4, 0, 4), (-4, 0, -4), (-4, 4.4, -4), (-4, 4.4, 4)], "#7ab0a4", (10, 8)); P("plaster", [(4, 0, -4), (4, 0, 4), (4, 4.4, 4), (4, 4.4, -4)], "#7ab0a4", (10, 8)); P("plaster", [(-4, 4.4, -4), (4, 4.4, -4), (4, 4.4, 4), (-4, 4.4, 4)], "#f0e8d8", (8, 8))
    wb(g, "wood", 0, 1.35, 3.95, 4.6, 2.2, .1, "#a8683c", .03); wb(g, "plain", 0, 1.45, 3.88, 4.35, 2.0, .06, "#2f6a52", .01); wb(g, "wood", 0, .0, 3.96, 8, .3, .08, "#5a8a80", .01)
    for x, z in ((-2.8, 2.2), (2.8, 2.2), (-2.9, -.2), (2.9, -.2)): wb(g, "wood", x, .72, z, 1.2, .08, .7, "#e0a868", .02); [g.cyl("plain", (x + a * .5, 0, z + b * .28), (x + a * .5, .72, z + b * .28), .03, IRON, n=6) for a in (-1, 1) for b in (-1, 1)]; wb(g, "plain", x, .8, z, .4, .1, .3, [RED, "#4a8ac8"][int(z) % 2], .02)
    for z in (-2, 1.4): wb(g, "wood", -3.95, 1.4, z, .1, 2.0, 1.8, CREAM, .02); g.box("glasslit", -3.88, 1.5, z, .05, 1.8, 1.6, "#d8f0ff")
    g.ball("plain", (3.4, 1.05, 3.4), .3, "#4aa0d8", 16, 11); g.cyl("wood", (3.4, 0, 3.4), (3.4, .75, 3.4), .2, "#a8683c", .1, n=10); return g
def volc(): # school volcano on a board, 3 m wide
    g = Geo(); wb(g, "wood", 0, 0, 0, 3.4, .14, 1.8, "#c8904e", .03); n = 14
    for (r0, y0), (r1, y1), c in (((1.15, .14), (.78, .75), "#7a5a44"), ((.78, .75), (.42, 1.3), "#8a6a50"), ((.42, 1.3), (.30, 1.32), "#5a3a34")): g.cyl("stone", (0, y0, 0), (0, y1, 0), r0, c, r1, n=n, cap=False)
    g.cyl("plain", (0, 1.24, 0), (0, 1.3, 0), .33, "#ff5a2a", n=14); [g.cyl("plain", (.34 * math.cos(a), 1.32, .34 * math.sin(a)), (q * math.cos(a), 1.32 - (q - .3) * 1.32, q * math.sin(a)), .08, "#ff6a2a", .05, n=7) for a, q in ((-1.9, .95), (-1.2, .75), (.6, .8), (2.8, .85))]; [(g.cyl("wood", (x, .14, z), (x, .3, z), .03, "#7a5138", n=5), g.cyl("leaf", (x, .3, z), (x, .62, z), .15, "#4a9a4a", .01, n=8)) for x, z in ((-1.45, -.5), (-1.3, .4), (1.4, -.4), (1.5, .3), (1.25, .6))]; return g
def table():
    g = Geo(); wb(g, "wood", 0, .72, 0, 2.6, .08, 1.0, "#c8904e", .02); [g.cyl("wood", (x, 0, s * .55), (x, .74, -s * .3), .05, "#a8683c", n=7) for x in (-1, 1) for s in (-1, 1)]; wb(g, "plain", 0, .80, 0, 2.0, .015, 1.04, RED, .004); [wb(g, "plain", -.75 + .5 * k, .803, 0, .2, .018, 1.05, CREAM, .004) for k in range(4)]
    g.cyl("plain", (-.8, .82, 0), (-.8, .86, 0), .3, "#fffdf5", n=18); g.ball("plain", (-.8, .98, 0), .24, "#c87a3c", 12, 8, .7); [g.ball("plain", (-.8 + s * .2, 1.0, -.12), .09, "#d88a4a", 8, 6, .8) for s in (-1, 1)]
    g.cyl("plain", (.1, .82, .05), (.1, .92, .05), .36, "#f0c85a", n=22); g.cyl("plain", (.1, .92, .05), (.1, 1.02, .05), .30, "#ff8ab4", n=22); g.ball("plain", (.1, 1.06, .05), .06, RED, 8, 6); [(g.cyl("plain", (x, .82, z), (x, 1.1, z), .09, "#d8a24a", n=12), g.cyl("plain", (x, 1.1, z), (x, 1.16, z), .10, "#fffdf5", n=12)) for x, z in ((.62, -.2), (.9, .15), (1.1, -.25))]; return g
def case():
    g = Geo(); wb(g, "plain", 0, 0, 0, 1.0, .66, .32, "#8a5a3a", .05, .35); [wb(g, "plain", s * .34, -.01, 0, .09, .69, .35, "#5a3420", .015) for s in (-1, 1)]; wb(g, "plain", 0, .5, -.17, .16, .1, .04, ORO, .01); g.cyl("plain", (-.15, .66, 0), (-.12, .78, 0), .03, "#5a3420", n=6); g.cyl("plain", (-.12, .78, 0), (.12, .78, 0), .03, "#5a3420", n=6); g.cyl("plain", (.12, .78, 0), (.15, .66, 0), .03, "#5a3420", n=6); return g
M = {"town": town, "stand": stand, "awn": awn, "lamp": lampm, "loco": loco, "wheel": wheel, "wag": wag, "yard": yard, "sheet": sheet, "wed": wed, "land": land, "class": klass, "volc": volc, "table": table, "case": case}
for n in sys.argv[1:] or M: A = M[n]().arrays(); big = n in ("town", "yard", "wed", "land", "class"); bake(A, 16 if big else 24, 2.5 if big else .8, .75, skip=("bulb",)); save(A, "ro_" + n + ".bin")
