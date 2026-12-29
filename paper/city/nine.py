"""Film "nine": hotel. nn_hall corridor x -1.7..1.7, z -4..16 (doors on x -1.7: 5 z 13, 6 z 10.4, 7 z 7.8, 8 z 5.2, 9 z 2.6; openings only for 6 and 9), lift behind z 16 (opening x -1..1, y 0..2.5).
nn_door leaf (hinge at 0, 1.1 towards -z, face +x), nn_lift one lift leaf (centre bottom, 1 wide), nn_n5..n9 brass digits (.34 high, face +z), nn_needle, nn_cart luggage cart, nn_party room 9 (x -9..-1.7, z -2.5..7), nn_cake, nn_bed room 6 (x -6.6..-1.7, z 7.9..12.9), nn_gem, nn_desk police desk, nn_pizza box, nn_pie open box. python3 nine.py [name...]"""
import sys; from room import *
R = random.Random(9); X, H = 1.7, 3.4; DZ = {5: 13.0, 6: 10.4, 7: 7.8, 8: 5.2, 9: 2.6}; W1, W2, OAK, BR = "#1f6a68", "#e8d2a4", "#8a4630", "#e8b23c"
def frame(g, z, x=-X, s=1): # door frame, lamp on each side
    for u in (-.64, .64): wb(g, "wood", x + s * .05, 0, z + u, .20, 2.42, .16, lite(OAK, .08), .025, .35)
    wb(g, "wood", x + s * .06, 2.38, z, .24, .20, 1.52, lite(OAK, .08), .03, .35); wb(g, "wood", x + s * .08, 2.56, z, .30, .07, 1.66, lite(OAK, .22), .02, .4)
def sconce(g, x, y, z, s): g.ball("gloss", (x + s * .05, y, z), .07, BR, 8, 6); tube(g, [(x + s * .05, y, z), (x + s * .17, y - .05, z), (x + s * .19, y + .08, z)], .018, BR, 6, 4, "gloss"); lathe(g, (x + s * .19, y + .06, z), [(.055, 0), (.075, .05), (.12, .20)], "#fff0c8", 14, "bulb")
def leafg(g, z, x=-X - .02, s=1): # closed door in the wall
    wb(g, "wood", x, 0, z, .08, 2.38, 1.12, OAK, .02, .25)
    for y, h in ((.18, .78), (1.30, .88)): wb(g, "wood", x + s * .045, y, z, .03, h, .78, lite(OAK, .10), .015, .3); wb(g, "wood", x + s * .058, y + .10, z, .02, h - .20, .58, lite(OAK, -.0), .01, .2)
    g.ball("gloss", (x + s * .13, 1.12, z - .45), .055, BR, 12, 8); g.cyl("gloss", (x + s * .04, 1.12, z - .45), (x + s * .12, 1.12, z - .45), .025, BR, n=8); wb(g, "gloss", x + s * .05, .99, z - .45, .02, .26, .10, BR, .008)
def hall():
    g = Geo(); z0, z1 = -4, 16
    for i in range(12): # carpet: teal runner, gold lines, red heart
        a, b = z0 + (z1 - z0) * i / 12, z0 + (z1 - z0) * (i + 1) / 12; fl(g, "wood", -X, X, a, b, 0, "#6a3a30", (6, 3)); fl(g, "leaf", -1.15, 1.15, a, b, .012, "#a8283a", (6, 4), .8); [fl(g, "leaf", u, u + .07, a, b, .018, BR, (1, 4), .8) for u in (-1.06, .99)]
        for q in range(2): z = a + .42 + .84 * q; g.poly("leaf", [(-.26, .02, z), (0, .02, z + .30), (.26, .02, z), (0, .02, z - .30)], "#d8963a", tile=.8); g.poly("leaf", [(-.13, .024, z), (0, .024, z + .15), (.13, .024, z), (0, .024, z - .15)], "#7a1a30", tile=.8)
    segs = []; a = z0
    for z in (DZ[9], DZ[6]): segs.append((a, z - .56)); a = z + .56
    segs.append((a, z1))
    for s, S in ((-1, segs), (1, [(z0, z1)])): # panelled wall: dark teal below, damask above
        for a, b in S: n = max(2, int((b - a) * 1.6)); wx(g, "wood", s * X, 0, 1.05, a, b, W1, (n, 4), -s); wx(g, "damask", s * X, 1.05, H, a, b, W2, (n, 7), -s, 1.1); wb(g, "wood", s * (X - .03), 1.03, (a + b) / 2, .10, .09, b - a, lite(W1, .25), .02, .4); wb(g, "wood", s * (X - .02), 0, (a + b) / 2, .08, .20, b - a, lite(W1, .0), .02, .3)
        if s < 0: [wx(g, "damask", -X, 2.4, H, DZ[k] - .56, DZ[k] + .56, W2, (3, 3), 1, 1.1) for k in (6, 9)]
        wb(g, "plaster", s * (X - .09), H - .16, (z0 + z1) / 2, .20, .18, z1 - z0, "#f4e6c8", .04, .4)
        for z in np.arange(z0 + .5, z1, 1.3):
            if s > 0 or min(abs(z - q) for q in DZ.values()) > .95: wb(g, "wood", s * (X - .02), .28, z, .05, .66, .95, lite(W1, .10), .02, .3)
    cl(g, "plaster", -X, X, z0, z1, H, "#e8dcc4", (6, 26))
    for z in np.arange(-2.4, 16, 2.6): wb(g, "plaster", 0, H - .14, z, 2 * X, .14, .22, "#d8c8a8", .03, .3)
    for k in (5, 6, 7, 8, 9): frame(g, DZ[k]); k in (5, 7, 8) and leafg(g, DZ[k]); wb(g, "leaf", -X + .55, .014, DZ[k], .62, .03, .95, "#3a5a78", .008, .2)
    for z in (11.7, 9.1, 6.5, 3.9, 1.0, -1.6, 14.6): sconce(g, -X, 1.95, z, 1)
    # window side: three tall windows with curtains, things between them
    for z in (12.6, 7.4, 0.6):
        g.box("glass", X - .02, .75, z, .04, 1.95, 1.25, "#5a7ac0"); [wb(g, "wood", X - .06, .72, z + u, .12, 2.02, .09, CREAM, .02, .5) for u in (-.64, 0, .64)]; [wb(g, "wood", X - .06, y, z, .12, .08, 1.34, CREAM, .02, .5) for y in (.70, 1.70, 2.68)]; g.cyl("gloss", (X - .16, 2.86, z - 1.05), (X - .16, 2.86, z + 1.05), .03, BR, n=8)
        for s in (-1, 1): sl(g, [(X - .15, 2.84, z + s * .72, .27, .07), (X - .15, 2.0, z + s * .76, .24, .07), (X - .14, 1.25, z + s * .90, .12, .06), (X - .15, .6, z + s * .84, .19, .07), (X - .15, .06, z + s * .82, .23, .08)], "#a8283a", 16, 4, "leaf", up=(1, 0, 0)); g.ball("gloss", (X - .2, 1.25, z + s * .90), .05, BR, 8, 6)
    for z, c in ((9.9, "#4a8ac0"), (4.8, "#c86a4a"), (15.1, "#6a9a5a")): # paintings: a hill, a boat, a moon
        wb(g, "gloss", X - .05, 1.45, z, .08, .95, 1.25, BR, .03, .5); g.box("plain", X - .10, 1.55, z, .02, .75, 1.05, c); g.box("plain", X - .115, 1.55, z, .012, .28, 1.05, lite(c, .35)); g.cyl("plain", (X - .125, 2.05, z + .22), (X - .11, 2.05, z + .22), .11, "#fff0c0", n=14); g.box("plain", X - .12, 1.72, z - .2, .012, .22, .34, K)
    for z in (9.9, 4.8): # console, vase, flowers, telephone
        wb(g, "wood", X - .22, .74, z, .42, .06, 1.2, lite(OAK, .15), .02, .4); [wb(g, "wood", X - .22 + a, 0, z + b, .05, .74, .05, OAK, .012) for a in (-.16, .16) for b in (-.52, .52)]; lathe(g, (X - .22, .80, z + .25), [(.05, 0), (.10, .10), (.07, .24), (.045, .30), (.07, .34)], "#3a7ab8", 16)
        for k in range(9): a = k * 2.4; p = (X - .24 + .13 * math.cos(a), 1.26 + .10 * (k % 3), z + .25 + .16 * math.sin(a)); g.cyl("leaf", (X - .22, 1.12, z + .25), p, .010, "#3a8a4a", n=4, cap=False); g.ball("plain", p, .055, ["#ffd8e0", "#f4c83c", "#fbf2dc"][k % 3], 7, 5)
    armchair(g, X - .55, -1.3, "#2f7a72")
    wzb(g, "damask", -X, X, 0, H, z0, W2, (8, 8), 1.1)
    # lift: marble frame, dial, cabin
    M = "#e0d4c8"; [wb(g, "marble", s * 1.36, 0, 15.94, .70, 3.0, .24, M, .04, .4) for s in (-1, 1)]; wb(g, "marble", 0, 2.5, 15.94, 2.02, .9, .24, M, .04, .4); [wb(g, "gloss", s * 1.03, 0, 15.84, .06, 2.5, .10, BR, .015) for s in (-1, 1)]; wb(g, "gloss", 0, 2.47, 15.84, 2.1, .07, .10, BR, .015)
    P = [(.56 * math.cos(a), 2.66 + .56 * math.sin(a)) for a in np.linspace(0, PI, 17)]; [g.poly("plain", [(0, 2.66, 15.80), (0, 2.66, 15.80), (q[0], q[1], 15.80), (p[0], p[1], 15.80)][::1], "#fff4d4") for p, q in zip(P, P[1:])]; tube(g, [(x, y, 15.79) for x, y in P], .035, BR, 8, 1, "gloss"); wb(g, "gloss", 0, 2.62, 15.79, 1.22, .06, .06, BR, .01)
    for k in range(7): a = PI * k / 6; g.ball("bulb" if k == 6 else "plain", (-.45 * math.cos(a), 2.66 + .45 * math.sin(a), 15.78), .036, "#ffb030" if k == 6 else K, 7, 5)
    wb(g, "gloss", 1.32, 1.0, 15.80, .14, .34, .05, BR, .02); g.ball("bulb", (1.32, 1.22, 15.76), .04, "#ff6a3a", 8, 6)
    fl(g, "marble", -1, 1, 16, 18, .0, "#c8b0a0", (4, 4)); cl(g, "wood", -1, 1, 16, 18, 2.6, "#e8d0a0", (4, 4)); wz(g, "gloss", -1, 1, 0, 2.6, 18, "#a87a48", (6, 6)); [wx(g, "wood", s * 1, 0, 2.6, 16, 18, "#8a4630", (5, 6), -s) for s in (-1, 1)]; g.cyl("bulb", (0, 2.56, 17), (0, 2.59, 17), .42, "#fff0c0", n=20); g.cyl("gloss", (-.95, 1, 17.9), (.95, 1, 17.9), .03, BR, n=8)
    return g
def door(): g = Geo(); g.push(0, 0, -.56); leafg(g, 0, 0, 1); leafg(g, 0, -.02, -1); g.pop(); return g
def lift():
    g = Geo(); wb(g, "gloss", 0, 0, 0, 1.0, 2.5, .06, "#c89038", .015, .5)
    for s in (-1, 1): [wb(g, "gloss", 0, y, s * .035, .74, h, .02, "#e8b850", .015, .6) for y, h in ((.2, .9), (1.3, 1.0))]; [wb(g, "plain", u, 1.4, s * .05, .03, .8, .012, "#7a4a20", .004) for u in (-.2, 0, .2)]; g.ball("gloss", (0, .65, s * .045), .12, "#ffe08a", 12, 8, .9)
    return g
def digit(P, r=.030, close=False):
    g = Geo(); tube(g, [(x, y, 0) for x, y in P], r, "#ffd05a", 10, 6, "gloss"); return g
arc = lambda cx, cy, rx, ry, a, b, n=9: [(cx + rx * math.cos(math.radians(t)), cy + ry * math.sin(math.radians(t))) for t in np.linspace(a, b, n)]
def ring(g, cx, cy, rx, ry, r=.030, n=36, m=12): grid(g, "gloss", [[(cx + (rx + r * math.cos(b)) * math.cos(a), cy + (ry + r * math.cos(b)) * math.sin(a), r * math.sin(b)) for b in np.linspace(0, 2 * PI, m + 1)] for a in np.linspace(0, 2 * PI, n + 1)], "#ffd05a", ctr=[(cx + rx * math.cos(a), cy + ry * math.sin(a), 0) for a in np.linspace(0, 2 * PI, n + 1)], wrap=True)
def six(s=1): g = Geo(); tube(g, [(s * x, s * y, 0) for x, y in arc(.025, -.02, .13, .20, 62, 178, 8)], .030, "#ffd05a", 12, 6, "gloss", cap=False); e = arc(.025, -.02, .13, .20, 62, 178, 8); [ell(g, (s * x, s * y, 0), .030, "#ffd05a", 12, 8, "gloss") for x, y in (e[0], e[-1])]; ring(g, 0, s * -.07, .105, .10); return g
def n6(): return six()
def n9(): return six(-1)
def n5(): g = digit([(.10, .17), (0, .17), (-.075, .17), (-.08, .10), (-.09, .02)]); tube(g, [(x, y, 0) for x, y in [(-.09, .02)] + arc(0, -.065, .11, .10, 120, -150, 10)], .030, "#ffd05a", 10, 6, "gloss"); return g
def n7(): g = digit([(-.10, .17), (0, .17), (.10, .17)]); tube(g, [(.10, .17, 0), (.03, .02, 0), (-.03, -.17, 0)], .030, "#ffd05a", 10, 6, "gloss"); return g
def n8(): g = Geo(); ring(g, 0, .092, .078, .076); ring(g, 0, -.078, .10, .092); return g
def needle(): g = Geo(); g.cyl("plain", (0, 0, 0), (0, .46, 0), .028, RED, .008, n=8); g.ball("gloss", (0, 0, -.01), .06, BR, 10, 7); return g
def cart():
    g = Geo(); wb(g, "leaf", 0, .22, 0, 1.0, .08, .60, "#a8283a", .02, .3); wb(g, "gloss", 0, .17, 0, 1.06, .06, .66, BR, .02); [g.cyl("plain", (a * .42, .07, b * .22 - .03), (a * .42, .07, b * .22 + .03), .07, K, n=12) for a in (-1, 1) for b in (-1, 1)]
    for s in (-1, 1): tube(g, [(-.48, .2, s * .27), (-.48, 1.2, s * .27), (-.36, 1.62, s * .2), (0, 1.78, s * .08), (.36, 1.62, s * .2), (.48, 1.2, s * .27), (.48, .2, s * .27)], .024, BR, 8, 5, "gloss")
    g.cyl("gloss", (0, 1.74, -.14), (0, 1.74, .14), .024, BR, n=8)
    for x, y, w, h, d, c in ((-.18, .30, .52, .38, .44, "#c8783a"), (.28, .30, .30, .56, .42, "#3a6a9a"), (-.2, .68, .44, .26, .36, "#5a9a6a"), (.26, .86, .26, .20, .30, "#e8c878")): wb(g, "wood", x, y, 0, w, h, d, c, .035, .3); [wb(g, "plain", x + u * w * .28, y - .002, 0, .05, h + .008, d + .012, lite(c, -.0) if u else c, .008) for u in (-1, 1)]; wb(g, "plain", x, y + h, 0, .16, .035, .04, K, .01)
    return g
def balloons(g, x, y, z, k=3):
    for i in range(k): p = (x + .24 * math.cos(i * 2.2), y + .20 * (i % 2) + .08 * i, z + .22 * math.sin(i * 2.2)); ell(g, p, (.19, .23, .19), [RED, "#3a8ad8", ORO, "#5ab86a", "#e87ab0"][(i + int(x * 3 + z)) % 5], 14, 9, "gloss"); g.cyl("plain", (p[0], p[1] - .23, p[2]), (x, y - 1.2, z), .008, CREAM, n=4, cap=False)
def party():
    g = Geo(); x0, x1, z0, z1, h = -9.5, -X - .12, -2.6, 7.2, 3.6; C = "#7a86c8"
    for i in range(16):
        for j in range(10): fl(g, "marble", x1 - .49 * (i + 1), x1 - .49 * i, z0 + .98 * j, z0 + .98 * j + .98, 0, ["#e8dcc8", "#4a5a8a"][(i + j) % 2], (1, 2))
    wx(g, "damask", x0, 0, h, z0, z1, C, (14, 8), 1, 1.2); wzb(g, "damask", x0, x1, 0, h, z0, C, (12, 8), 1.2); wz(g, "damask", x0, x1, 0, h, z1, C, (12, 8), 1.2); cl(g, "plaster", x0, x1, z0, z1, h, "#e8e0d4", (10, 12))
    [wx(g, "damask", x1, a, b, c, d, C, (6, 6), -1, 1.2) for a, b, c, d in ((0, h, z0, DZ[9] - .56), (0, h, DZ[9] + .56, z1), (2.4, h, DZ[9] - .56, DZ[9] + .56))]
    for z in (-1.0, 5.6): g.box("glass", x0 + .04, 1.0, z, .04, 1.9, 1.5, "#5a7ac0"); [wb(g, "wood", x0 + .08, .95, z + u, .12, 2.0, .10, CREAM, .02) for u in (-.76, 0, .76)]
    # long table with cloth and food
    for z in (.2, 5.0): wb(g, "plain", -5.6, 0, z, 2.6, .80, .9, "#fbf2dc", .04, .3); wb(g, "plain", -5.6, .80, z, 2.7, .05, 1.0, RED, .02, .3); [(g.cyl("plain", (-6.6 + .5 * k, .85, z), (-6.6 + .5 * k, .87, z), .16, CREAM, n=14), g.ball("plain", (-6.6 + .5 * k, .92, z), .10, ["#e8a03c", "#d8584a", "#8ac05a"][k % 3], 8, 5, .7)) for k in range(5)]
    for k, (z, y) in enumerate(((-2.4, 3.3), (0, 3.0), (2.4, 3.3), (4.8, 3.0), (7.0, 3.3))): pass
    for a, b in (((-9.3, 3.4, -2.4), (-2.0, 3.4, 7.0)), ((-9.3, 3.4, 7.0), (-2.0, 3.4, -2.4))): # paper chains
        for k in range(26): t = k / 25; p = [a[i] + (b[i] - a[i]) * t for i in range(3)]; p[1] -= .55 * math.sin(PI * ((t * 2) % 1)); lathe(g, (p[0], p[1] - .06, p[2]), [(.10, 0), (.10, .12)], [RED, ORO, "#3a8ad8", "#5ab86a"][k % 4], 8)
    for x, y, z in ((-9.1, 2.2, 2.3), (-8.9, 2.3, -2.0), (-8.9, 2.3, 6.6), (-2.3, 2.6, -1.6), (-2.3, 2.6, 6.4), (-4.2, 2.5, 7.0), (-4.2, 2.5, -2.4)): balloons(g, x, y, z, 4)
    g.cyl("gloss", (-5.4, 3.6, 2.4), (-5.4, 3.0, 2.4), .03, BR, n=6); [(tube(g, [(-5.4, 3.0, 2.4), (-5.4 + .3 * math.cos(a), 2.86, 2.4 + .3 * math.sin(a)), (-5.4 + .5 * math.cos(a), 3.02, 2.4 + .5 * math.sin(a))], .018, BR, 6, 4, "gloss"), g.ball("bulb", (-5.4 + .5 * math.cos(a), 3.12, 2.4 + .5 * math.sin(a)), .08, "#fff0c0", 8, 6)) for a in np.arange(6) * PI / 3]
    return g
def cake():
    g = Geo(); g.cyl("gloss", (0, 0, 0), (0, .03, 0), .62, BR, n=28); y = .03
    for r, h, c in ((.54, .30, "#fff4e4"), (.40, .28, "#9ac8f0"), (.26, .24, "#fff4e4")):
        g.cyl("plain", (0, y, 0), (0, y + h, 0), r, c, n=30); [g.ball("plain", (r * math.cos(a), y + h - .01, r * math.sin(a)), .050, RED if c != "#9ac8f0" else CREAM, 8, 5) for a in np.linspace(0, 2 * PI, int(r * 34), endpoint=False)]; [g.ball("plain", (r * math.cos(a), y + .04, r * math.sin(a)), .045, "#4a7ac8", 8, 5) for a in np.linspace(0, 2 * PI, int(r * 30), endpoint=False)]; y += h
    for k in range(5): a = k * 2 * PI / 5; g.cyl("plain", (.15 * math.cos(a), y, .15 * math.sin(a)), (.15 * math.cos(a), y + .16, .15 * math.sin(a)), .018, [RED, ORO, "#5ab86a"][k % 3], n=7); ell(g, (.15 * math.cos(a), y + .20, .15 * math.sin(a)), (.020, .042, .020), "#ffd040", 8, 6, "bulb")
    P = [(.13 * (1 if k % 2 else .5) * math.sin(k * PI / 5), y + .16 + .13 * (1 if k % 2 else .5) * math.cos(k * PI / 5)) for k in range(10)]; [g.poly("gloss", [(0, y + .16, s * .03), (0, y + .16, s * .03), (*q, 0), (*p, 0)][::s], ORO) for s in (-1, 1) for p, q in zip(P, P[1:] + P[:1])]; return g
def bed():
    g = Geo(); x0, x1, z0, z1, h = -6.8, -X - .12, 7.9, 12.9, 3.2; C = "#c88aa0"
    fl(g, "wood", x0, x1, z0, z1, 0, "#8a5a48", (12, 12)); fl(g, "leaf", -5.6, -2.6, 9.2, 12.0, .015, "#e8c8b0", (6, 6), .8); wx(g, "damask", x0, 0, h, z0, z1, C, (12, 8), 1, 1.1); wzb(g, "damask", x0, x1, 0, h, z0, C, (12, 8), 1.1); wz(g, "damask", x0, x1, 0, h, z1, C, (12, 8), 1.1); cl(g, "plaster", x0, x1, z0, z1, h, "#d8c8c0", (8, 8))
    [wx(g, "damask", x1, a, b, c, d, C, (6, 6), -1, 1.1) for a, b, c, d in ((0, h, z0, DZ[6] - .56), (0, h, DZ[6] + .56, z1), (2.4, h, DZ[6] - .56, DZ[6] + .56))]
    # bed: head on the wall z1, foot towards -z, centre x -4.6
    wb(g, "wood", -4.6, .18, 11.6, 1.9, .22, 2.3, OAK, .04, .3); wb(g, "wood", -4.6, 0, 12.78, 2.1, 1.55, .12, OAK, .05, .35); wb(g, "wood", -4.6, 0, 10.42, 2.0, .72, .10, OAK, .04, .35); [g.ball("gloss", (-4.6 + s * 1.0, y, z), .07, BR, 10, 7) for s in (-1, 1) for y, z in ((1.62, 12.78), (.80, 10.42))]
    wb(g, "plain", -4.6, .38, 11.62, 1.8, .22, 2.2, CREAM, .07, .2); ell(g, (-4.6, .74, 12.42), (.52, .16, .28), "#ffffff", 18, 10)
    for x in (-3.3, -5.9): wb(g, "wood", x, 0, 12.5, .52, .62, .48, lite(OAK, .1), .03, .35); wb(g, "wood", x, .62, 12.5, .58, .05, .54, lite(OAK, .25), .02, .4); g.ball("gloss", (x, .36, 12.24), .03, BR, 7, 5)
    lathe(g, (-5.9, .67, 12.5), [(.10, 0), (.05, .06), (.03, .26)], BR, 14, "gloss"); lathe(g, (-5.9, .90, 12.5), [(.22, 0), (.13, .26)], "#ffe8b8", 18, "bulb")
    g.box("glass", x0 + .04, .9, 10.0, .04, 1.9, 1.5, "#5a7ac0"); [wb(g, "wood", x0 + .08, .85, 10.0 + u, .12, 2.0, .10, CREAM, .02) for u in (-.76, 0, .76)]; [sl(g, [(x0 + .16, 2.95, 10 + s * .9, .26, .07), (x0 + .16, 1.4, 10 + s * 1.05, .16, .06), (x0 + .16, .06, 10 + s * 1.0, .22, .08)], "#7a4a8a", 14, 4, "leaf", up=(1, 0, 0)) for s in (-1, 1)]
    wb(g, "wood", -3.0, 0, 8.25, 1.3, 1.0, .5, lite(OAK, .08), .04, .3); [wb(g, "wood", -3.0, .1 + .3 * k, 8.52, 1.1, .24, .04, lite(OAK, .2), .015) for k in range(3)]; [wb(g, "gloss", -3.0 + .30 * k, 1.0, 8.2, .20, .26 + .06 * k, .04, BR, .02) for k in (-1, 0, 1)]; armchair(g, -5.9, 8.6, "#7a4a8a")
    return g
def quilt():
    g = Geo(); U = np.linspace(-1, 1, 25); V = np.linspace(0, 1, 21)
    f = lambda u, v: (.98 * u, (.30 + .20 * max(0, 1 - (u / .42) ** 2) ** .5 * (1 - .4 * abs(v - .45))) * (1 - max(0, abs(u) - .86) / .14 * 1.0) + .025 * math.sin(u * 9 + v * 4) * (1 - abs(u)), -1.75 * v)
    C = np.array([[srgb([["#e8586a", "#fbf2dc"], ["#5a9ac8", "#f4c83c"]][int(v * 7.99) % 2][int((u + 1) * 3.99) % 2]) for v in V] for u in U]); grid(g, "leaf", [[f(u, v) for v in V] for u in U], C, two=True); return g
def gem():
    g = Geo(); wb(g, "leaf", 0, 0, 0, .30, .07, .24, "#5a2a6a", .02, .3); r = .15; T = [(r * .62 * math.cos(a), .30, r * .62 * math.sin(a)) for a in np.arange(9) * PI / 4]; M_ = [(r * math.cos(a), .24, r * math.sin(a)) for a in np.arange(9) * PI / 4]
    for k in range(8): c = ["#bff4ff", "#ffffff", "#8ad8f8"][k % 3]; g.poly("gloss", [M_[k + 1], M_[k], T[k], T[k + 1]], c); g.poly("gloss", [(0, .075, 0), (0, .075, 0), M_[k], M_[k + 1]], ["#6ac8f0", "#d8faff"][k % 2]); g.poly("gloss", [(0, .30, 0), (0, .30, 0), T[k + 1], T[k]], "#e8fcff")
    return g
def desk():
    g = Geo(); fl(g, "marble", -4, 4, -3, 4, 0, "#8a90a8", (12, 12)); wz(g, "plaster", -4, 4, 0, 3.6, 3.2, "#5a78a8", (12, 8)); [wx(g, "plaster", s * 4, 0, 3.6, -3, 3.2, "#5a78a8", (10, 8), -s) for s in (-1, 1)]; wb(g, "plain", 0, 1.1, 3.14, 8, .10, .10, "#2a3a5a", .02)
    wb(g, "wood", 0, 0, .9, 3.4, 1.02, .8, "#a8683c", .04, .3); wb(g, "wood", 0, 1.02, .85, 3.6, .08, 1.0, "#c8884c", .025, .4); [wb(g, "wood", -1.2 + 1.2 * k, .15, .48, 1.0, .72, .05, "#b8783c", .02, .3) for k in range(3)]; g.cyl("gloss", (0, .55, .44), (0, .55, .47), .24, ORO, n=8)
    for k, x in enumerate((-2.9, -1.9)): wb(g, "plain", x, 0, 2.85, .9, 1.9, .55, "#7a8a9a", .03, .35); [wb(g, "plain", x, .12 + .45 * j, 2.55, .78, .40, .04, "#93a4b4", .015, .4) for j in range(4)]
    wb(g, "wood", 1.7, 1.45, 3.14, 1.9, 1.2, .07, "#c89a5a", .02, .3); [wb(g, "plain", 1.05 + .42 * (k % 4), 1.62 + .5 * (k // 4), 3.09, .30, .36, .015, [CREAM, "#ffe27a", "#a8d8e8", "#ffc0b0"][k % 4], .004) for k in range(8)]
    # telephone, mug, paper pile, hat on a stand
    wb(g, "plain", .15, 1.10, .75, .44, .14, .34, K, .04, .4); g.cyl("plain", (.15, 1.24, .70), (.15, 1.26, .66), .11, CREAM, n=16); g.cyl("plain", (-.85, 1.10, .7), (-.85, 1.28, .7), .09, "#e8f0f4", n=14); [wb(g, "plain", 1.05, 1.10 + .035 * k, .8, .40, .03, .5, [CREAM, "#f0e0c0"][k % 2], .005) for k in range(6)]; wb(g, "plain", 0, 0, 2.0, .6, .5, .6, "#3a4a6a", .06); wb(g, "plain", 0, .5, 2.28, .7, .9, .12, "#3a4a6a", .06, .3)
    g.cyl("plain", (0, 3.6, 1), (0, 3.0, 1), .02, K, n=6); g.cyl("plain", (0, 3.0, 1), (0, 2.78, 1), .10, "#3a8a6a", .42, n=20); g.ball("bulb", (0, 2.76, 1), .13, "#fff0c0", 10, 7); return g
def recv(): g = Geo(); tube(g, [(-.24, 0, 0), (-.18, .07, 0), (0, .09, 0), (.18, .07, 0), (.24, 0, 0)], .035, K, 8, 4); [g.cyl("plain", (s * .23, .02, 0), (s * .23, -.05, 0), .06, K, .07, n=14) for s in (-1, 1)]; return g
def pizza(): g = Geo(); wb(g, "plain", 0, 0, 0, .56, .075, .56, "#f0e0c0", .008, .3); wb(g, "plain", 0, .076, 0, .30, .004, .30, RED, .001, .1); [wb(g, "plain", 0, .03, s * .281, .5, .012, .004, "#c8a888", .001, 0) for s in (-1, 1)]; return g
def pie():
    g = Geo(); wb(g, "plain", 0, 0, 0, .60, .03, .60, "#f0e0c0", .006, .3); [wb(g, "plain", a * .29, 0, b * .29, .60 if b else .02, .08, .02 if b else .60, "#e0cca8", .004) for a, b in ((0, 1), (0, -1), (1, 0), (-1, 0))]; g.push(0, .04, .29); wb(g, "plain", 0, 0, .16, .60, .58, .02, "#f0e0c0", .006, .3); g.pop()
    g.cyl("plain", (0, .03, 0), (0, .06, 0), .26, "#d8943c", n=26); g.cyl("plain", (0, .055, 0), (0, .07, 0), .225, "#f8c848", n=26); [g.cyl("plain", (r * math.cos(a), .068, r * math.sin(a)), (r * math.cos(a), .080, r * math.sin(a)), .040, "#c8382e", n=10) for r, a in ((.14, .3), (.15, 1.6), (.13, 2.9), (.15, 4.1), (.14, 5.3), (.03, 1))]; return g
M = {k: globals()[k] for k in "hall door lift n5 n6 n7 n8 n9 needle cart party cake bed quilt gem desk recv pizza pie".split()}
build(M, "nn_", ("hall", "party", "bed", "desk"), sys.argv[1:])
