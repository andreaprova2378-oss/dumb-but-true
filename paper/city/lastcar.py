"""The race where the last car wins. Road along +z: start line z 0 (cars z -3.8..0), gorge and bridge z 62..98, climb z 105..150 up to y 7, finish line z 150. Height of the road = hy(z), the same in videos/lastcar.js.
lc_valley, five cars nose +z on the ground without wheels (lc_racer, lc_truck, lc_limo, lc_buggy, lc_old + lc_hood, hinge at 0, + lc_flower under it), lc_wheel (axis x), lc_tractor, lc_case, lc_grill, lc_tent, lc_diner. python3 lastcar.py [name...]"""
import sys, random; from geo import *; from kitp import wb, lite, crate, barrel, lampost; from animals import loft
import importlib.util, os
_a, sys.argv = sys.argv, ["movewall.py", "-"]; _s = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "movewall.py")).read().split("\nM = dict(")[0]; _g = {}; exec(_s, _g); sys.argv = _a; house = _g["house"]
R = random.Random(11); PI = math.pi; RED, ORO, K = "#d8382e", "#f4c83c", "#2a2636"
def hy(z): u = min(1, max(0, (z - 105) / 45)); return 7 * u * u * (3 - 2 * u)
W = 7.6 # half road
def valley():
    g = Geo(); P = lambda m, q, c, nv=(1, 1), **k: g.poly(m, q, c, nv=nv, **k)
    Z = [-70, -40, -20, -8, 0, 12, 28, 45, 62]; Z2 = [98, 105, 111, 117, 123, 129, 135, 141, 147, 150, 160, 175, 200, 240]
    for zs in (Z, Z2):
        for a, b in zip(zs, zs[1:]):
            ya, yb = hy(a), hy(b); n = max(2, int((b - a) / 3)); P("asphalt", [(-W, yb, b), (W, yb, b), (W, ya, a), (-W, ya, a)], "#5e5a70", (8, n), tile=3)
            for s in (-1, 1):
                q = [(s * W, yb + .02, b), (s * (W + .5), yb + .02, b), (s * (W + .5), ya + .02, a), (s * W, ya + .02, a)]; P("plain", q if s > 0 else q[::-1], "#f4ead8", (1, n))
                for i, (x0, x1, d0, d1) in enumerate(((W + .5, 16, 0, 0), (16, 34, 0, .8), (34, 70, .8, 5), (70, 130, 5, 16))):
                    c = [["#8cc45a", "#9ccc5e"], ["#e8c254", "#8cc45a"], ["#7cb858", "#e0b84c"], ["#6aa860", "#6aa860"]][i][(int(a) // 9 + (s > 0)) % 2]; q = [(s * x0, yb + d0, b), (s * x1, yb + d1, b), (s * x1, ya + d1, a), (s * x0, ya + d0, a)]; P("leaf", q if s > 0 else q[::-1], c, (4 + 2 * i, n), tile=4)
        for z in np.arange(zs[0] + 2, zs[-1] - 1, 4): z > 1 and [g.poly("plain", [(x - .09, hy(z + 1.8) + .015, z + 1.8), (x + .09, hy(z + 1.8) + .015, z + 1.8), (x + .09, hy(z) + .015, z), (x - .09, hy(z) + .015, z)], "#f8f0d8") for x in (-4.2, -1.4, 1.4, 4.2)]
    # gorge: cliffs, river, bridge with arches
    for s, z in ((1, 62), (-1, 98)):
        for x in range(-130, 130, 10):
            y = lambda q: 0 if abs(q) < 16 else .8 * min(1, (abs(q) - 16) / 18) if abs(q) < 34 else .8 + 4.2 * (abs(q) - 34) / 36 if abs(q) < 70 else 5 + 11 * (abs(q) - 70) / 60
            for k, (d0, d1, o0, o1) in enumerate(((0, 5, 0, 1.2), (5, 11, 1.2, 2.0), (11, 18, 2.0, 5.5))): j = lambda q, k_: 1.1 * math.sin(q * .37 + k_ * 2); q = [(x, y(x) - d1 if k else -d1, z + s * (o1 + j(x, k + 1))), (x + 10, -d1, z + s * (o1 + j(x + 10, k + 1))), (x + 10, (y(x + 10) if k == 0 else -d0), z + s * (o0 + (j(x + 10, k) if k else 0))), (x, (y(x) if k == 0 else -d0), z + s * (o0 + (j(x, k) if k else 0)))]; q[0] = (x, -d1, q[0][2]); [P("stone", Q, ["#d8906a", "#c07858", "#a86450"][k], (4, 3), tile=5) for Q in (q, q[::-1])]
    P("plain", [(-130, -17.5, 100), (130, -17.5, 100), (130, -17.5, 60), (-130, -17.5, 60)], "#4aa0d0", (40, 8)); [P("plain", [(x, -17.45, z + .3), (x + 3, -17.45, z + .3), (x + 3, -17.45, z), (x, -17.45, z)], "#bfe8f8") for x, z in ((R.uniform(-60, 60), R.uniform(68, 92)) for _ in range(60))]
    P("asphalt", [(-W, 0, 98), (W, 0, 98), (W, 0, 62), (-W, 0, 62)], "#6a6680", (10, 20), tile=3); g.box("wood", 0, -.7, 80, 2 * W + .8, .68, 36, "#a85a40")
    for s in (-1, 1):
        wb(g, "plain", s * (W + .25), 0, 80, .3, .3, 36, RED, .04); [wb(g, "plain", s * (W + .25), .3, z, .16, .8, .16, "#fbf2dc", .02) for z in np.arange(63, 98, 2.33)]; wb(g, "plain", s * (W + .25), 1.05, 80, .22, .14, 36, RED, .03)
        A = [(s * (W + .3), -13 + 12.4 * math.sin(PI * k / 16), 62 + 36 * k / 16) for k in range(17)]; [g.cyl("plain", p, q, .34, "#c8503e", n=8, cap=False) for p, q in zip(A, A[1:])]; [g.cyl("plain", p, (p[0], -.4, p[2]), .14, "#d86a50", n=7, cap=False) for p in A[1:-1]]
    [g.cyl("plain", (-W, -13 + 12.4 * math.sin(PI * k / 16), 62 + 36 * k / 16), (W, -13 + 12.4 * math.sin(PI * k / 16), 62 + 36 * k / 16), .16, "#c8503e", n=7, cap=False) for k in range(2, 15, 2)]
    # lines on the road: start (chequers) and finish
    for z, y in ((0.1, .02), (149.6, 7.02)): [P("plain", [(x, y, z + .5 * j + .5), (x + .5, y, z + .5 * j + .5), (x + .5, y, z + .5 * j), (x, y, z + .5 * j)], "#fffdf5" if (i + j) % 2 else "#1c1826") for i, x in enumerate(np.arange(-7.5, 7.5, .5)) for j in range(2)]
    # gantries: towers + beam, the words are drawn in the film
    for z, y, c in ((1.2, 0, "#3a8ac8"), (151, 7, RED)):
        for s in (-1, 1): [wb(g, "plain", s * (W + 1.2) + u, y, z + v, .16, 6.6, .16, "#e8ecf4", .02) for u in (-.4, .4) for v in (-.4, .4)]; [g.cyl("plain", (s * (W + 1.2) - .4, y + .3 + 1.25 * k, z - .4), (s * (W + 1.2) + .4, y + 1.5 + 1.25 * k, z - .4), .045, "#c8d0dc", n=6) for k in range(5)]; wb(g, "stone", s * (W + 1.2), y, z, 1.3, .3, 1.3, "#c8b8b0", .04)
        wb(g, "plain", 0, y + 6.3, z, 2 * W + 3.6, 1.7, .5, c, .06, .3); [g.ball("bulb", (x, y + 8.12, z), .13, "#fff0c0", 8, 6) for x in np.arange(-8.6, 8.7, .95)]
        for k in range(26): x = -8.4 + .67 * k; g.poly("plain", [(x, y + 6.25, z - .3), (x + .5, y + 6.25, z - .3), (x + .25, y + 5.6, z - .3), (x + .25, y + 5.6, z - .3)], [RED, ORO, "#4aa0d8", "#5ab86a"][k % 4]); g.poly("plain", [(x + .5, y + 6.25, z - .3), (x, y + 6.25, z - .3), (x + .25, y + 5.6, z - .3), (x + .25, y + 5.6, z - .3)], [RED, ORO, "#4aa0d8", "#5ab86a"][k % 4])
    # stands at the start and on the hill
    for z0, y0 in ((-5, 0), (156, 7)):
        for s in (-1, 1): [wb(g, "wood", s * (9.9 + .9 * k), y0, z0, .9, .5 + .55 * k, 11, ["#e8b070", "#d89a5a"][k % 2], .03) for k in range(4)]; wb(g, "plain", s * 9.42, y0, z0, .08, .9, 11, "#4a8ac8", .02)
    # town behind the start: two rows, church and hills close the street
    PAL = ["#e8b48a", "#8fb0c8", "#f0d8a8", "#b8a0c8", "#e89a84", "#9ac0a8"]
    for s in (-1, 1):
        z = -13
        for k in range(7): w = [7, 8, 6][k % 3]; g.push(s * 12.5, 0, z - w / 2, -s * PI / 2); house(g, 0, 0, w - .2, [8.8, 11.4, 9.6][(k + (s > 0)) % 3], PAL[(k * 2 + (s > 0)) % 6], 1, k + (s > 0)); g.pop(); z -= w
    g.box("stone", 0, 0, -66, 13, 12, 10, "#f0dcc8"); wb(g, "stone", 0, 0, -60, 4.6, 19, 4.6, "#f4e4d0", .08); g.cyl("wood", (0, 19, -60), (0, 28, -60), 3.6, "#7a4a6a", .1, n=4); g.cyl("plain", (0, 15.5, -57.75), (0, 15.5, -57.6), 1.4, "#fffaf0", n=24); wb(g, "wood", 0, 0, -57.7, 2.2, 3.8, .2, "#8a4a34", .04); [lampost(g, s * 8.9, z, 4) for s in (-1, 1) for z in (-14, -28, -42)]
    # country: poles, fences, hay, barns, trees, far hills
    for z in list(range(12, 62, 12)) + list(range(100, 200, 12)): y = hy(z); g.cyl("wood", (12.5, y, z), (12.5, y + 6.4, z), .13, "#7a5640", .09, n=7); g.box("wood", 12.5, y + 5.6, z, 1.6, .12, .12, "#7a5640")
    for z in np.concatenate([np.arange(10, 61, 2.5), np.arange(100, 144, 2.5)]): y = hy(z); y2 = hy(z + 2.5); [(wb(g, "wood", s * 9.4, y, z, .14, 1.1, .14, "#fbf2dc", .02), [g.cyl("wood", (s * 9.4, y + h, z), (s * 9.4, y2 + h, z + 2.5), .045, "#fbf2dc", n=5, cap=False) for h in (.45, .85)]) for s in (-1, 1)]
    for x, z in ((-20, 24), (24, 40), (-26, 112), (28, 128)): y = hy(z) + .4; g.box("wood", x, y - .5, z, 8, 5, 10, "#c8483a"); [g.poly("wood", q, "#7a4a5a") for q in ([(x - 4.4, y + 4.4, z + 5.3), (x, y + 7.6, z + 5.3), (x, y + 7.6, z - 5.3), (x - 4.4, y + 4.4, z - 5.3)], [(x, y + 7.6, z + 5.3), (x + 4.4, y + 4.4, z + 5.3), (x + 4.4, y + 4.4, z - 5.3), (x, y + 7.6, z - 5.3)])]; [g.poly("wood", q, "#c8483a") for e in (-1, 1) for q in ([(x - 4, y + 4.5, z + e * 5), (x + 4, y + 4.5, z + e * 5), (x, y + 7.5, z + e * 5), (x, y + 7.5, z + e * 5)][::e],)]; [wb(g, "wood", x, y - .3, z + e * 5.05, 3, 3.6, .12, "#fbf2dc", .02) for e in (-1, 1)]
    for k in range(34): s = R.choice((-1, 1)); x, z = s * R.uniform(13.5, 32), R.choice((R.uniform(8, 56), R.uniform(102, 146))); g.cyl("plain", (x - .7, hy(z) + .85, z), (x + .7, hy(z) + .85, z), .75, "#f0c85a", n=14)
    for k in range(70):
        s = R.choice((-1, 1)); x, z = s * R.uniform(18, 66), R.choice((R.uniform(-60, 57), R.uniform(103, 230))); y = hy(z) + (0 if abs(x) < 34 else 4 * (abs(x) - 34) / 36); q = R.uniform(.8, 1.5)
        if z < -8 and abs(x) < 24: continue
        g.cyl("wood", (x, y - .3, z), (x, y + 2 * q, z), .22 * q, "#7a5138", .14 * q, n=7); [g.ball("leaf", (x + .9 * q * math.cos(j * 2.4), y + (2.6 + .35 * j) * q, z + .9 * q * math.sin(j * 2.4)), q * R.uniform(.9, 1.35), R.choice(["#4f9a58", "#6ab04e", "#3f8a5a"]), 10, 7, .9, .2, k * 5 + j) for j in range(4)]
    for k in range(26): a = 2 * PI * k / 26; x, z = 215 * math.cos(a), 85 + 235 * math.sin(a); g.ball("leaf", (x, -16, z), R.uniform(40, 62), ["#5a8a8a", "#6a94a0", "#5a7a9a"][k % 3], 16, 9, .85, .08, k)
    return g
def tire(): # radius .5, axis x
    g = Geo(); g.cyl("plain", (-.18, 0, 0), (.18, 0, 0), .5, K, n=24); g.cyl("plain", (.18, 0, 0), (-.18, 0, 0), .5, K, n=24)
    for s in (-1, 1): g.cyl("plain", (s * .17, 0, 0), (s * .20, 0, 0), .30, "#e8ecf4", n=20); g.cyl("plain", (s * .20, 0, 0), (s * .22, 0, 0), .10, ORO, n=12); [g.cyl("plain", (s * .21, 0, 0), (s * .21, .26 * math.cos(a), .26 * math.sin(a)), .03, "#8a94a8", n=5) for a in np.arange(5) * 2 * PI / 5]
    return g
def lights(g, x, y, z, r=.17): [(g.cyl("plain", (s * x, y, z - .1), (s * x, y, z + .04), r + .04, "#dfe6f0", n=18), g.cyl("bulb", (s * x, y, z + .04), (s * x, y, z + .06), r, "#fff6d0", n=18)) for s in (-1, 1)]
def seat(g, y, z, c, w=1.2): wb(g, "plain", 0, y, z, w, .2, .6, c, .06); wb(g, "plain", 0, y + .1, z - .34, w, .8, .18, c, .07)
def shield(g, w, y, z, h=.5): # frame only, no glass: the face stays clean
    [g.cyl("plain", (s * w, y, z), (s * (w - .06), y + h, z - .22), .035, "#dfe6f0", n=8) for s in (-1, 1)]; g.cyl("plain", (-w + .06, y + h, z - .22), (w - .06, y + h, z - .22), .035, "#dfe6f0", n=8)
def swheel(g, x, y, z): P = [(x + .19 * math.cos(t), y + .17 * math.sin(t), z - .08 * math.sin(t)) for t in np.linspace(0, 2 * PI, 17)]; [g.cyl("plain", a, b, .025, K, n=6, cap=False) for a, b in zip(P, P[1:])]
def tub(g, w, y0, y1, z0, z1, c, t=.14): # open cabin: floor and four walls
    wb(g, "plain", 0, y0, (z0 + z1) / 2, 2 * w, .12, z1 - z0, lite(c, -.0), .03); [wb(g, "plain", s * (w - t / 2), y0, (z0 + z1) / 2, t, y1 - y0, z1 - z0, c, .05, .3) for s in (-1, 1)]; wb(g, "plain", 0, y0, z0 + t / 2, 2 * w, y1 - y0, t, c, .05, .3)
def racer():
    g = Geo(); C = "#e8342a"; tub(g, .78, .28, .78, -1.5, .3, C); loft(g, [(0, .52, .25, .80, .28), (0, .50, .9, .72, .24), (0, .44, 1.5, .52, .17), (0, .38, 1.98, .30, .10)], C, 14); wb(g, "plain", 0, .18, 1.95, 1.9, .07, .42, "#fffaf0", .02); [wb(g, "plain", s * .93, .18, 1.95, .06, .26, .46, C, .02) for s in (-1, 1)]
    wb(g, "plain", 0, .30, -1.72, 1.5, .5, .5, C, .08); [wb(g, "plain", s * .6, .78, -1.8, .07, .5, .22, "#fffaf0", .02) for s in (-1, 1)]; wb(g, "plain", 0, 1.26, -1.84, 1.9, .08, .5, C, .03, .4); [g.cyl("plain", (s * .36, .42, -1.9), (s * .36, .42, -2.2), .10, "#c8d0dc", n=12) for s in (-1, 1)]
    for s in (-1, 1): wb(g, "plain", s * .16, .755, .62, .10, .02, .9, "#fffaf0", .005); g.cyl("plain", (s * .79, .53, -.7), (s * .80, .53, -.7), .20, "#fffaf0", n=20)
    seat(g, .36, -.75, K, 1.1); shield(g, .62, .74, .26, .26); swheel(g, 0, .86, -.02); [g.cyl("metal", (-1.0, .42, z), (1.0, .42, z), .06, "#8a94a8", n=8) for z in (1.25, -1.35)]; lights(g, .30, .52, 1.66, .08); return g
def truck():
    g = Geo(); C = "#3a78d0"; wb(g, "plain", 0, .75, 0, 1.3, .18, 3.7, K, .03); wb(g, "plain", 0, .9, 1.25, 1.75, .72, 1.2, C, .10, .3); tub(g, .92, .9, 1.55, -.65, .72, C); wb(g, "plain", 0, .9, -1.3, 1.84, .14, 1.3, C, .03); [wb(g, "plain", s * .86, .9, -1.3, .12, .55, 1.3, C, .04, .3) for s in (-1, 1)]; wb(g, "plain", 0, .9, -1.92, 1.84, .55, .12, C, .04)
    wb(g, "plain", 0, .95, 1.87, 1.3, .55, .06, "#dfe6f0", .02); [wb(g, "plain", -.5 + .2 * k, 1.0, 1.91, .07, .45, .04, K, .01) for k in range(6)]; wb(g, "plain", 0, .68, 1.95, 2.0, .22, .2, "#dfe6f0", .05); lights(g, .72, 1.28, 1.86, .15); seat(g, 1.0, -.2, "#8a5a3a", 1.5); shield(g, .82, 1.58, .62, .62); swheel(g, 0, 1.68, .38); [g.cyl("plain", (s * .78, 1.4, -.78), (s * .78, 2.6, -.78), .07, "#dfe6f0", n=10) for s in (-1, 1)]; [g.cyl("metal", (-1.05, .62, z), (1.05, .62, z), .08, "#8a94a8", n=8) for z in (1.25, -1.2)]; crate(g, .2, 1.05, -1.4, .5); return g
def limo():
    g = Geo(); C = "#8a4ab8"; tub(g, .88, .36, .92, -1.1, .55, C); loft(g, [(0, .66, .5, .88, .32), (0, .66, 1.3, .78, .30), (0, .62, 1.95, .62, .26)], C, 14); loft(g, [(0, .64, -1.05, .88, .30), (0, .64, -1.7, .78, .26), (0, .60, -2.1, .52, .16)], C, 14); wb(g, "plain", 0, .34, 2.02, 1.0, .62, .10, ORO, .03, .4); [wb(g, "plain", -.36 + .144 * k, .38, 2.08, .05, .52, .03, "#fffaf0", .01) for k in range(6)]
    [wb(g, "plain", s * .98, .46, z, .30, .12, 1.25, "#f4ead8", .05) for s in (-1, 1) for z in (1.35, -1.35)]; [wb(g, "plain", s * .92, .60, -.1, .04, .07, 3.4, ORO, .01) for s in (-1, 1)]; lights(g, .62, .92, 1.86, .17); seat(g, .46, -.5, "#f4ead8", 1.4); shield(g, .74, .92, .50, .5); swheel(g, 0, 1.02, .22); g.ball("plain", (0, 1.06, 1.98), .07, ORO, 10, 8); g.cyl("plain", (0, 1.06, 1.98), (0, 1.26, 1.92), .02, ORO, n=6); return g
def buggy():
    g = Geo(); C = "#f8c028"; tub(g, .74, .42, .80, -1.0, .6, C); loft(g, [(0, .66, .55, .74, .26), (0, .66, 1.15, .62, .24), (0, .58, 1.6, .38, .16)], C, 14); wb(g, "plain", 0, .5, -1.35, 1.1, .62, .6, K, .06); [g.cyl("plain", (s * .3, .8, -1.5), (s * .3, 1.6, -1.8), .08, "#dfe6f0", n=10) for s in (-1, 1)]
    for s in (-1, 1): A = [(s * .72, .8, .5), (s * .66, 1.95, .1), (s * .66, 1.95, -.85), (s * .72, .7, -1.3)]; [g.cyl("plain", p, q, .055, K, n=9) for p, q in zip(A, A[1:])]
    [g.cyl("plain", (-.66, 1.95, z), (.66, 1.95, z), .055, K, n=9) for z in (.1, -.85)]; lights(g, .34, 1.02, 1.1, .15); seat(g, .5, -.45, K, 1.1); swheel(g, 0, .98, .20); [wb(g, "plain", 0, .915 - .02 * k, .75 + .24 * k, .9 - .1 * k, .02, .10, K, .005) for k in range(3)]; [g.cyl("metal", (-1.0, .5, z), (1.0, .5, z), .06, "#8a94a8", n=8) for z in (1.15, -1.15)]; return g
def old():
    g = Geo(); C = "#ff8ab4"; tub(g, .70, .42, 1.02, -1.0, .52, C); [wb(g, "plain", s * .56, .42, 1.02, .14, .55, 1.0, C, .05, .3) for s in (-1, 1)]; wb(g, "plain", 0, .42, 1.55, 1.26, .55, .12, "#dfe6f0", .04); [wb(g, "plain", -.4 + .16 * k, .48, 1.62, .06, .42, .03, K, .01) for k in range(6)]; wb(g, "plain", 0, .42, 1.0, 1.1, .08, 1.0, "#6a4a48", .02); lights(g, .66, 1.02, 1.42, .16)
    for s in (-1, 1): [wb(g, "plain", s * .86, .62 - .03 * abs(k), z + .22 * k, .32, .09, .26, "#fff0e0", .03) for z in (1.05, -.85) for k in (-2, -1, 0, 1, 2)]; [g.ball("plain", (s * .705, y, z), .09, "#b8683c", 8, 6, .8, .3, 3) for y, z in ((.55, -.5), (.62, .2), (.5, .0))]
    wb(g, "plain", .71, .62, -.25, .02, .24, .34, "#a8c8d8", .005); wb(g, "plain", -.71, .62, -.6, .02, .24, .34, "#a8c8d8", .005); seat(g, .70, -.45, "#5a9a8a", 1.1); shield(g, .58, 1.0, .48, .5); swheel(g, 0, 1.12, .16); wb(g, "plain", 0, .5, -1.25, .9, .4, .4, "#b8783c", .05); g.cyl("plain", (-.5, .4, -1.2), (-.5, .34, -1.65), .06, "#8a6a5a", n=9)
    return g
def flower(): # where the engine should be: origin on the floor of the bonnet, the film makes it pop up
    g = Geo(); T = [(a, .16 * math.cos(a), .52 + .08 * math.sin(3 * a), .13 * math.sin(a)) for a in np.arange(5) * 1.26]; g.cyl("plain", (0, 0, 0), (0, .26, 0), .14, "#d8703c", .20, n=16); g.cyl("plain", (0, .26, 0), (0, .31, 0), .23, "#e88a50", n=16)
    for a, x, y, z in T: g.cyl("plain", (0, .28, 0), (x, y, z), .018, "#4a9a4a", n=5); g.ball("plain", (x, y, z), .06, ORO, 8, 6); [g.ball("plain", (x + .10 * math.cos(b), y + .10 * math.sin(b), z - .02), .062, ["#ff5a7a", "#fffaf0", "#a86ae0"][int(a * 3) % 3], 7, 5) for b in np.arange(5) * 1.26]
    [g.ball("leaf", (.16 * math.cos(a), .32, .16 * math.sin(a)), .10, "#4a9a4a", 7, 5, .5) for a in (0, 2, 4)]; wb(g, "plain", .40, 0, .12, .3, .16, .3, "#f0d090", .04); wb(g, "plain", .40, .06, .12, .33, .05, .33, "#6ac05a", .01); return g
def hood(): g = Geo(); wb(g, "plain", 0, 0, .52, 1.22, .09, 1.06, "#ff8ab4", .04, .3); wb(g, "plain", 0, .08, .52, .12, .03, .9, "#fff0e0", .01); g.ball("plain", (0, .12, .98), .06, "#dfe6f0", 8, 6); return g
def tractor():
    g = Geo(); C = "#4a9a4a"; wb(g, "plain", 0, .75, .8, .8, .75, 1.7, C, .08, .3); wb(g, "plain", 0, .8, 1.68, .66, .6, .05, "#dfe6f0", .02); wb(g, "plain", 0, .7, -.5, 1.1, .25, 1.2, C, .05); wb(g, "plain", 0, .95, -.75, .6, .14, .5, K, .04); wb(g, "plain", 0, 1.05, -1.0, .6, .5, .1, K, .04); swheel(g, 0, 1.55, -.1); g.cyl("plain", (0, .95, -.05), (0, 1.5, -.1), .04, K, n=7); g.cyl("plain", (.25, 1.5, 1.1), (.25, 2.3, 1.1), .06, K, n=9); lights(g, .3, 1.3, 1.68, .12)
    for s in (-1, 1): g.cyl("plain", (s * .6, .85, -.7), (s * 1.0, .85, -.7), .85, K, n=26); g.cyl("plain", (s * 1.0, .85, -.7), (s * 1.03, .85, -.7), .48, ORO, n=20); g.cyl("plain", (s * .45, .42, 1.2), (s * .72, .42, 1.2), .42, K, n=22); g.cyl("plain", (s * .72, .42, 1.2), (s * .75, .42, 1.2), .24, ORO, n=16)
    return g
def case(): # glass box with the million, on top of a paper shredder; front towards -z
    g = Geo(); wb(g, "plain", 0, 0, 0, 1.5, 1.05, 1.0, "#5a6684", .06, .3); wb(g, "plain", 0, .10, -.51, 1.2, .5, .05, K, .03); [wb(g, "plain", -.5 + .125 * k, .14, -.54, .05, .42, .03, "#fffaf0", .005) for k in range(9)]; [g.cyl("plain", (-.6, 1.09, z), (.6, 1.09, z), .09, "#c8d0dc", n=10) for z in (-.16, .16)]; [g.cyl("plain", (-.55 + .11 * k, 1.09, z), (-.51 + .11 * k, 1.09, z), .15, "#e8ecf4", n=10) for k in range(11) for z in (-.16, .16)]
    [wb(g, "plain", s * .68, 1.05, t * .43, .07, 1.35, .07, ORO, .01) for s in (-1, 1) for t in (-1, 1)]; wb(g, "plain", 0, 2.4, 0, 1.5, .12, 1.0, ORO, .04, .4); [wb(g, "plain", s * .5, .82, -.52, .14, .14, .05, c, .02) for s, c in ((1, "#5ae06a"), (-1, "#ff3a2a"))]
    for y in range(6): [(wb(g, "plain", -.40 + .27 * i, 1.42 + .13 * y, -.14 + .28 * j, .25, .11, .24, "#7ac07a", .015, .3), g.box("plain", -.40 + .27 * i, 1.42 + .13 * y, -.14 + .28 * j, .07, .115, .25, "#fffaf0")) for i in range(4) for j in range(2) if y < 5 or i in (1, 2)]
    return g
def grill(): g = Geo(); g.cyl("plain", (0, .72, 0), (0, 1.0, 0), .28, "#d8382e", .46, n=22); g.cyl("bulb", (0, .99, 0), (0, 1.0, 0), .42, "#ff8a3a", n=22); [g.cyl("plain", (.4 * math.cos(a), 0, .4 * math.sin(a)), (.15 * math.cos(a), .8, .15 * math.sin(a)), .03, K, n=6) for a in (.5, 2.6, 4.7)]; [g.box("plain", x, 1.03, 0, .02, .02, .84 * math.sqrt(max(.05, 1 - (x / .46) ** 2)), "#c8d0dc") for x in np.arange(-.4, .41, .1)]; [(g.cyl("plain", (x, 1.07, z - .13), (x, 1.07, z + .13), .055, "#a8482c", n=9)) for x, z in ((-.2, 0), (-.05, .05), (.12, -.04))]; g.ball("plain", (.28, 1.07, .05), .09, "#7a3a24", 9, 6, .5); return g
def tent():
    g = Geo(); A, B = [(-1.2, 0, -1), (0, 1.9, -1), (0, 1.9, 1.3), (-1.2, 0, 1.3)], [(0, 1.9, -1), (1.2, 0, -1), (1.2, 0, 1.3), (0, 1.9, 1.3)]
    for q, c in ((A, "#ff9a3a"), (B, "#f0b43a")): g.poly("plain", q, c, nv=(6, 6)); g.poly("plain", q[::-1], "#a8602a", nv=(6, 6))
    g.poly("plain", [(1.2, 0, 1.3), (-1.2, 0, 1.3), (0, 1.9, 1.3), (0, 1.9, 1.3)], "#a8602a"); [g.cyl("wood", (0, 0, z), (0, 2.1, z), .04, "#7a5640", n=6) for z in (-1, 1.3)]; return g
def diner(): # door in the middle, looks to -z
    g = Geo(); g.poly("slab", [(-6, 0, 0), (6, 0, 0), (6, 0, -5), (-6, 0, -5)], "#b8a8b4", nv=(16, 8)); g.box("brick", 0, 0, 1.6, 12, 6.4, 3, "#4a8a88"); wb(g, "wood", 0, 0, .08, 2.1, 3.0, .2, "#fbf2dc", .04); g.box("glasslit", 0, .1, -.04, 1.7, 2.75, .05, "#ffd890"); wb(g, "wood", 0, .1, -.08, 1.74, .5, .05, RED, .02); [wb(g, "wood", s * .82, .1, -.08, .12, 2.75, .06, RED, .02) for s in (-1, 1)]; wb(g, "wood", 0, 2.72, -.08, 1.74, .14, .06, RED, .02); g.cyl("plain", (-.55, 1.1, -.14), (-.55, 1.7, -.14), .04, ORO, n=8)
    for s in (-1, 1): wb(g, "wood", s * 3.1, .9, .04, 2.6, 1.9, .16, "#fbf2dc", .03); g.box("glasslit", s * 3.1, 1.0, -.06, 2.35, 1.7, .05, "#ffd890"); wb(g, "wood", s * 3.1, .72, -.14, 2.8, .18, .34, RED, .03); [g.ball("leaf", (s * 3.1 - 1.1 + .28 * k, 1.0, -.18), .17, ["#5aa84a", "#e8506a", "#5aa84a"][k % 3], 7, 5) for k in range(9)]; lampost(g, s * 4.7, -1.2, 3.4)
    for k in range(16): x = -4.4 + .55 * k; c = RED if k % 2 else "#fffaf0"; q = [(x, 3.15, -1.3), (x + .55, 3.15, -1.3), (x + .55, 3.8, .02), (x, 3.8, .02)]; g.poly("plain", [q[1], q[0], q[3], q[2]], c); g.poly("plain", q, "#a87a70"); g.poly("plain", [(x + .55, 2.92, -1.3), (x, 2.92, -1.3), (x, 3.15, -1.3), (x + .55, 3.15, -1.3)], c)
    return g
M = dict(valley=valley, racer=racer, truck=truck, limo=limo, buggy=buggy, old=old, hood=hood, flower=flower, wheel=tire, tractor=tractor, case=case, grill=grill, tent=tent, diner=diner)
for n in sys.argv[1:] or M: A = M[n]().arrays(); bake(A, 16 if n == "valley" else 24, 3 if n == "valley" else .8, .72, skip=("bulb",)); save(A, "lc_" + n + ".bin")
