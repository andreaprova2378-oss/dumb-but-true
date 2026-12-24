"""The baker who steals the bank one inch a night. Seen from -z looking to +z (screen right is -x). Bakery x 0..6.5, bank 0..-6.4, back wall z 2.6, front cut z -1.6, floor y 0.
mv_set (cutaway of the two shops), mv_wall (the wall, centre x 0), mv_wheel, mv_desk, mv_tiny, mv_vdoor (hinge at 0), mv_vwheel, mv_street, mv_bed, mv_bwall, mv_jail, mv_bars. python3 movewall.py [name...]"""
import sys, random; from geo import *; from kitp import wb, lite, crate, barrel, armchair, lampost, bench
R = random.Random(4); PI = math.pi; VX, VY = -3.2, 1.32
ORO, STEEL, GREEN, RED = "#f4c83c", "#8a9ab4", "#3f8a78", "#d8382e"
def bread(g, x, y, z, k):
    c = ["#d8924a", "#c87a38", "#e8b060"][k % 3]
    if k % 3 == 0: g.ball("plain", (x, y + .11, z), .17, c, 12, 8, .7); [g.box("plain", x + u, y + .20, z - .03, .025, .025, .16, "#f8dca0") for u in (-.06, .02, .09)]
    elif k % 3 == 1: [g.cyl("plain", (x - .1 + .1 * q, y, z), (x - .06 + .1 * q, y + .62, z + .1), .05, c, .035, n=10) for q in range(3)]
    else: wb(g, "plain", x, y, z, .36, .20, .2, c, .06, .3)
def sack(g, x, z, s=1.0, y=0):
    g.ball("plain", (x, y + .34 * s, z), .34 * s, "#efe2c8", 14, 9, 1.05, .08, 3); g.cyl("plain", (x, y + .62 * s, z), (x, y + .80 * s, z), .10 * s, "#efe2c8", .19 * s, n=12); g.cyl("plain", (x, y + .62 * s, z), (x, y + .66 * s, z), .12 * s, "#b8783c", n=12)
    wb(g, "plain", x, y + .22 * s, z - .33 * s, .30 * s, .2 * s, .03, RED, .01)
def set_():
    g = Geo(); D, H = 2.6, 3.7; P = lambda m, q, c, nv=(10, 10), **k: g.poly(m, q, c, nv=nv, **k)
    # floors: chequered tiles / parquet with a carpet
    for i in range(13):
        for j in range(8): a, z = .5 * i, -1.25 + .5 * j; P("plain", [(a, 0, min(z + .5, D)), (a + .5, 0, min(z + .5, D)), (a + .5, 0, z), (a, 0, z)], "#f4e4c4" if (i + j) % 2 else "#d8785a", (3, 3))
    P("wood", [(-6.4, 0, D), (0, 0, D), (0, 0, -1.25), (-6.4, 0, -1.25)], "#a86a48", (26, 14), tile=1.6)
    # trench with the rail, planks edge, earth
    P("plain", [(-6.6, -.42, -1.25), (6.7, -.42, -1.25), (6.7, -.42, -1.62), (-6.6, -.42, -1.62)], "#4a3a4a", (40, 1)); P("plain", [(6.7, -.42, -1.25), (-6.6, -.42, -1.25), (-6.6, 0, -1.25), (6.7, 0, -1.25)], "#8a5a50", (40, 3)); wb(g, "plain", 0, -.42, -1.46, 13.2, .07, .09, "#c8d0e0", .015, .5); [g.box("wood", x, -.43, -1.45, .16, .05, .34, "#7a5238") for x in np.arange(-6.3, 6.5, .55)]
    g.box("plaster", 0, -3.2, 1, 13.4, 2.78, 5.24, "#7a4e44", tile=3); [g.ball("stone", (R.uniform(-6.4, 6.4), R.uniform(-1.8, -.7), -1.6), R.uniform(.08, .22), R.choice(["#a87a68", "#5a3a3c", "#c8a088"]), 8, 5, .8, .2, k) for k in range(34)]
    for k in range(3): x = (-4.6, -.6, 3.4)[k]; g.cyl("plain", (x - .32, -1.05, -1.64), (x + .32, -1.05, -1.64), .055, "#fbf2dc", n=8); [g.ball("plain", (x + s * .36, -1.05 + t * .05, -1.64), .075, "#fbf2dc", 8, 6) for s in (-1, 1) for t in (-1, 1)] # bones
    # back walls
    for i in range(26):
        for j in range(5): g.box("plain", .125 + .25 * i, .02 + .25 * j, D - .02, .235, .235, .04, ["#fbf2e0", "#f4e6cc", "#fbf2e0", "#f0dcb8"][(i * 3 + j * 5) % 4], skip="bkt")
    P("plaster", [(0, 0, D), (6.5, 0, D), (6.5, H, D), (0, H, D)][::-1], "#f0b45c", (26, 14)); P("plaster", [(6.5, 0, D), (0, 0, D), (0, H, D), (6.5, H, D)], "#f0b45c", (26, 14)); g.box("wood", 3.25, 1.27, D - .05, 6.5, .1, .1, "#a8542e")
    a, b = VX - .85, VX + .85; W = lambda x0, x1, y0, y1, c: P("plaster", [(x1, y0, D), (x0, y0, D), (x0, y1, D), (x1, y1, D)], c, (max(2, int((x1 - x0) * 4)), max(2, int((y1 - y0) * 4))))
    W(-6.4, a, 0, H, "#5aa890"); W(b, 0, 0, H, "#5aa890"); W(a, b, 0, VY - .85, "#5aa890"); W(a, b, VY + .85, H, "#5aa890")
    for x in (-6.0, -5.3, -1.35, -.62): wb(g, "wood", x, .12, D - .05, .56, .86, .07, "#8a5636", .03, .25)
    for x0, x1 in ((-6.4, VX - 1.5), (VX + 1.5, 0)): wb(g, "wood", (x0 + x1) / 2, 1.05, D - .06, x1 - x0, .09, .13, "#6a3c28", .02, .3); wb(g, "wood", (x0 + x1) / 2, 0, D - .05, x1 - x0, .11, .10, "#6a3c28", .02, .3)
    [g.box("plain", x, 1.16, D - .012, .07, H - 1.16, .02, "#6ab8a0") for x in np.arange(-6.2, 0, .36) if abs(x - VX) > 1.55]
    # steel frame of the vault
    for s in (-1, 1): wb(g, "plain", VX + s * 1.17, .0, D - .10, .62, 2.85, .22, "#6a7a96", .04, .4); wb(g, "plain", VX, 1.32 + s * 1.17 - .31, D - .10, 1.72, .62, .22, "#6a7a96", .04, .4)
    [g.ball("plain", (VX + 1.36 * math.cos(t) * k, VY + 1.36 * math.sin(t) * k, D - .22), .05, "#c8d4e8", 8, 6) for t, k in ((PI / 4 + PI / 2 * q, 1.0) for q in range(4))]; wb(g, "plain", VX, 2.86, D - .14, 1.7, .34, .10, ORO, .03, .4)
    # inside the vault
    S, z0, z1, y0 = "#7a88a4", D + .02, D + 3.4, VY - .85
    for x in np.arange(-1.6, 1.6, .4): [P("plain", q, "#6e7c98" if int(round(x / .4)) % 2 else S, (2, 8)) for q in ([(VX + x + .4, y0, z1), (VX + x, y0, z1), (VX + x, 3.2, z1), (VX + x + .4, 3.2, z1)],)]
    P("plain", [(VX - 1.6, y0, z0), (VX - 1.6, y0, z1), (VX + 1.6, y0, z1), (VX + 1.6, y0, z0)], "#4a546c", (8, 8)); P("plain", [(VX - 1.6, 3.2, z1), (VX - 1.6, 3.2, z0), (VX + 1.6, 3.2, z0), (VX + 1.6, 3.2, z1)], "#5a667e", (8, 8))
    for s in (-1, 1): q = [(VX + s * 1.6, y0, z0), (VX + s * 1.6, y0, z1), (VX + s * 1.6, 3.2, z1), (VX + s * 1.6, 3.2, z0)]; P("plain", q if s > 0 else q[::-1], S, (8, 8)); P("plain", [(VX + s * 1.6, y0, z0), (VX + s * .85, y0, z0), (VX + s * .85, 3.2, z0), (VX + s * 1.6, 3.2, z0)][::-s], S, (3, 8))
    P("plain", [(VX - .85, VY + .85, z0), (VX + .85, VY + .85, z0), (VX + .85, 3.2, z0), (VX - .85, 3.2, z0)], S)
    for s in (-1, 1):
        for y in (.95, 1.55, 2.15):
            wb(g, "plain", VX + s * 1.33, y, D + 1.8, .5, .05, 2.8, "#aebcd4", .01)
            for k in range(8):
                z = D + .55 + .34 * k
                if (k + int(y * 3)) % 3: [wb(g, "plain", VX + s * (1.33 + .10 * u), y + .05 + .09 * v, z, .16 if v == 0 else .15, .085, .28, ORO, .02, .45) for v in range(2) for u in (-1, 1)]
                else: [wb(g, "plain", VX + s * 1.33, y + .05 + .07 * v, z, .34, .065, .2, "#7ac07a", .01, .3) for v in range(3)]
    for k in range(5): sack(g, VX - .7 + .36 * k, z1 - .4, .62 + .1 * (k % 2), y0)
    # outer walls, ceiling slab, upstairs
    for s, x, c in ((1, 6.62, "#e8a070"), (-1, -6.52, "#c8b8d0")): wb(g, "brick" if s > 0 else "stone", x, 0, .5, .24, H, 4.24, c, .02)
    P("plaster", [(-6.4, H - .02, -1.6), (6.5, H - .02, -1.6), (6.5, H - .02, D), (-6.4, H - .02, D)], "#e8ccb0", (30, 10)); g.box("wood", .05, H, .5, 13.4, .30, 4.26, "#7a4a38"); wb(g, "plain", .05, H - .02, -1.66, 13.5, .34, .12, "#fbe8c8", .03)
    g.box("brick", 3.3, H + .3, .6, 6.7, 3.3, 4.2, "#e88a5a"); g.box("stone", -3.3, H + .3, .6, 6.5, 3.9, 4.2, "#b8b0d0"); wb(g, "plain", 3.3, H + 3.6, .5, 7.0, .3, 4.6, "#fbe8c8", .04); wb(g, "plain", -3.3, H + 4.2, .5, 6.8, .36, 4.6, "#e8e0f0", .04)
    for x in (1.3, 3.3, 5.3): wb(g, "plain", x, H + 1.75, -1.52, 1.0, 1.4, .08, "#fbf2dc", .02); g.box("glasslit", x, H + 1.83, -1.57, .8, 1.22, .04, "#ffd890"); g.box("plain", x, H + 1.83, -1.6, .05, 1.22, .03, "#fbf2dc"); g.box("plain", x, H + 2.4, -1.6, .8, .05, .03, "#fbf2dc"); wb(g, "plain", x, H + 1.62, -1.62, 1.1, .16, .24, "#8a5636", .02); [g.ball("leaf", (x - .4 + .2 * k, H + 1.84, -1.66), .11, ["#5aa84a", "#e8506a", "#5aa84a", "#ffd23c", "#5aa84a"][k], 7, 5) for k in range(5)]
    for x in (-5.4, -3.3, -1.2): wb(g, "stone", x, H + 1.8, -1.52, 1.05, 1.7, .1, "#d8d0e8", .02); g.box("glass", x, H + 1.9, -1.58, .8, 1.5, .04, "#5a6aa0"); [g.box("plain", x + u, H + 1.9, -1.61, .04, 1.5, .03, "#3a3a5a") for u in (-.2, 0, .2)]
    for k in range(4): g.ball("plain", (-3.3, H + 4.4, -.9 + k * .0), .01, ORO, 4, 3)
    # bakery furniture at the back: oven, shelves, sacks, counter
    wb(g, "brick", 5.35, 0, 1.75, 1.8, 2.3, 1.6, "#d8785a", .04); g.cyl("brick", (5.35, 2.3, 1.9), (5.35, 3.7, 1.9), .42, "#d8785a", .30, n=12); wb(g, "stone", 5.35, .78, .93, 1.3, .1, .14, "#e8d8c0", .02)
    g.poly("bulb", [(5.85, .9, .945), (4.85, .9, .945), (4.85, 1.45, .945), (5.85, 1.45, .945)], "#ff9a3a"); [wb(g, "stone", 5.35 + .62 * math.cos(t), 1.42 + .34 * math.sin(t), .92, .2, .2, .12, "#e8d8c0", .03) for t in np.linspace(0, PI, 8)]; [g.cyl("wood", (4.95 + .26 * k, .25, 1.0), (4.95 + .26 * k, .25, .8), .1, "#8a5636", n=9) for k in range(4)]
    for j, y in enumerate((1.55, 2.2, 2.85)):
        wb(g, "wood", 2.55, y, 2.32, 2.9, .07, .46, "#b86a3a", .015); [bread(g, 1.3 + .42 * k, y + .07, 2.3, k * 2 + j) for k in range(7) if not (j == 2 and k > 4)]; [g.box("wood", x, y - .22, 2.45, .06, .22, .24, "#8a4a2a") for x in (1.4, 3.7)]
    sack(g, 3.95, 1.9); sack(g, 3.35, 2.05, .9); sack(g, 3.7, 1.55, .75)
    wb(g, "wood", 2.2, .78, 1.7, 1.8, .1, .8, "#e8b070", .02); [wb(g, "wood", 2.2 + s * .75, 0, 1.7 + t * .28, .12, .78, .12, "#a8683c", .02) for s in (-1, 1) for t in (-1, 1)]; g.ball("plain", (1.8, .95, 1.6), .2, "#fbf0d8", 12, 8, .6); g.cyl("wood", (2.2, .94, 1.5), (2.7, .94, 1.6), .06, "#c87a3c", n=10); wb(g, "plain", 2.8, .88, 1.8, .4, .3, .34, "#e8f0f4", .03)
    # bank: clock
    g.cyl("wood", (-5.5, 2.5, D - .02), (-5.5, 2.5, D - .12), .42, "#8a5636", n=28); g.cyl("plain", (-5.5, 2.5, D - .12), (-5.5, 2.5, D - .135), .35, "#fff8e8", n=28); g.box("plain", -5.5, 2.5, D - .16, .04, .26, .02, "#2a2438"); g.box("plain", -5.41, 2.49, D - .16, .2, .04, .02, "#2a2438")
    # lamps
    for x, c in ((2.2, RED), (-4.4, "#e8b84a")): g.cyl("plain", (x, 3.7, .2), (x, 3.05, .2), .015, "#2a2438", n=6); g.cyl("plain", (x, 2.82, .2), (x, 3.08, .2), .30, c, .07, n=20); g.ball("bulb", (x, 2.83, .2), .10, "#fff0c0", 10, 8)
    return g
def wall():
    g = Geo(); H, z0, z1 = 3.62, -1.62, 2.40; zc, dz = (z0 + z1) / 2, z1 - z0
    g.box("brick", .07, .06, zc, .20, H - .06, dz, "#e8a07a", tile=1.5); g.box("plaster", -.10, .06, zc, .14, H - .06, dz, "#5aa890")
    # section of the wall towards us: big bricks
    for j in range(15): o = .0 if j % 2 else .1; [wb(g, "plain", x, .08 + .235 * j, z0 - .02, w, .20, .08, ["#d8583c", "#c84a34", "#e2684a"][(j * 5 + i) % 3], .02, .35) for i, (x, w) in enumerate(((.10 - o * .6, .20), (-.12 - o * .2, .14)) if j % 2 else ((0, .36),))]
    [wb(g, "wood", -.20, .16, z, .06, .82, .86, "#8a5636", .03, .25) for z in (-.95, .05, 1.05, 1.95)]; wb(g, "wood", -.20, 1.05, zc, .08, .09, dz, "#6a3c28", .02, .3)
    # manager's portrait on the bank side, hooks with tools on ours
    wb(g, "wood", -.21, 1.65, .4, .07, 1.1, .9, ORO, .03, .4); g.box("plain", -.25, 1.73, .4, .02, .94, .74, "#5a3a5a"); g.cyl("plain", (-.25, 2.3, .4), (-.265, 2.3, .4), .22, "#1c1220", n=24); g.cyl("plain", (-.265, 2.3, .4), (-.28, 2.3, .4), .195, "#fffaf0", n=24); [g.box("plain", -.285, 2.28, .4 + s * .07, .012, .05, .035, "#1c1220") for s in (-1, 1)]; g.box("plain", -.285, 2.18, .4, .012, .02, .09, "#1c1220"); wb(g, "plain", -.25, 1.75, .4, .06, .34, .44, "#8a3a4a", .03)
    wb(g, "plain", 0, .0, zc, .40, .12, dz, "#4a5474", .02, .4); [wb(g, "plain", x, -.22, z, .06, .30, .16, "#5a6684", .015, .4) for x in (-.13, .13) for z in (-1.46,)]
    return g
def wheel():
    g = Geo(); g.cyl("plain", (0, 0, .05), (0, 0, -.06), .15, "#aeb8cc", n=20); g.cyl("plain", (0, 0, -.06), (0, 0, -.075), .11, "#5a6684", n=18); [g.box("plain", .06 * math.cos(a), .06 * math.sin(a) - .015, -.08, .03, .03, .02, ORO) for a in np.arange(5) * 2 * PI / 5]; g.ball("plain", (0, 0, -.08), .035, RED, 8, 6); return g
def desk():
    g = Geo(); C = "#8a4a2c"; wb(g, "wood", 0, .74, 0, 1.9, .10, .86, "#a85c34", .03, .35); [wb(g, "wood", s * .68, 0, 0, .46, .74, .76, C, .02) for s in (-1, 1)]; wb(g, "wood", 0, .2, .3, 1.0, .54, .06, C, .02)
    for s in (-1, 1): [(wb(g, "wood", s * .68, .06 + .23 * k, -.39, .38, .19, .04, "#a85c34", .015, .3), g.ball("plain", (s * .68, .155 + .23 * k, -.42), .025, ORO, 8, 6)) for k in range(3)]
    g.cyl("plain", (-.7, .84, .1), (-.7, .87, .1), .11, ORO, n=16); g.cyl("plain", (-.7, .87, .1), (-.7, 1.18, .1), .016, ORO, n=8); g.cyl("plain", (-.95, 1.2, .1), (-.45, 1.2, .1), .09, "#2f9a68", n=14); [wb(g, "plain", .55, .84 + .035 * k, .1 + .01 * k, .42 - .03 * k, .03, .3, ["#fffaf0", "#ffe4a0", "#cfe4f4", "#fffaf0"][k % 4], .004) for k in range(6)]
    return g
def tiny():
    g = Geo(); wb(g, "wood", 0, .52, 0, .56, .05, .42, "#ffb84a", .015, .35); [g.cyl("plain", (s * .23, 0, t * .16), (s * .22, .52, t * .15), .022, RED, n=8) for s in (-1, 1) for t in (-1, 1)]; wb(g, "plain", .12, .57, 0, .2, .025, .15, "#fffaf0", .004); g.cyl("plain", (-.16, .57, .02), (-.16, .68, .02), .035, "#4a9ad8", n=10); [g.cyl("plain", (-.16 + .01 * k, .64, .02), (-.18 + .03 * k, .80, .02), .009, c, n=6) for k, c in enumerate((RED, ORO, "#5aa84a"))]; return g
def vdoor():
    g = Geo(); c = -1.22
    for r0, z, col in ((1.24, 0, "#aebcd4"), (1.06, -.09, "#8494b4"), (.84, -.15, "#b8c6de"), (.40, -.20, "#7a88a8")): g.cyl("plain", (c, 0, z + .10), (c, 0, z), r0, col, r0 - .04, n=44)
    g.cyl("plain", (c, 0, .10), (c, 0, .20), 1.0, "#8494b4", .92, n=40); g.cyl("plain", (c, 0, .20), (c, 0, .24), .55, "#b8c6de", .5, n=30)
    for k in range(16): t = k * PI / 8; g.ball("plain", (c + 1.14 * math.cos(t), 1.14 * math.sin(t), -.005), .045, "#e4ecf8", 8, 6)
    for k in range(8): t = k * PI / 4 + PI / 8; g.cyl("plain", (c + .72 * math.cos(t), .72 * math.sin(t), .15), (c + 1.02 * math.cos(t), 1.02 * math.sin(t), .15), .06, ORO, n=10)
    [g.cyl("plain", (-.02, y, -.04), (-.02, y + .3, -.04), .08, "#5a6684", n=12) for y in (-.75, .45)]; return g
def vwheel():
    g = Geo(); n = 24; P = [(.46 * math.cos(2 * PI * k / n), .46 * math.sin(2 * PI * k / n), 0) for k in range(n + 1)]; [g.cyl("plain", a, b, .04, ORO, n=9, cap=False) for a, b in zip(P, P[1:])]
    for k in range(5): t = 2 * PI * k / 5 + .3; g.cyl("plain", (0, 0, 0), (.62 * math.cos(t), .62 * math.sin(t), 0), .03, "#fbe08a", n=8); g.ball("plain", (.62 * math.cos(t), .62 * math.sin(t), 0), .06, RED, 10, 8)
    g.ball("plain", (0, 0, -.02), .12, ORO, 14, 10); return g
def house(g, x, z, w, h, c, s, k):
    """s -1 front towards -z, 1 towards +z"""
    d = 7; zf = z; m = "brick" if k % 2 else "plaster"; g.box(m, x, 0, zf - s * d / 2, w, h, d, c); wb(g, "plain", x, h, zf - s * d / 2, w + .3, .3, d + .5, "#fbe8c8", .04)
    y0, y1, a, b = h + .3, h + 2.2, zf + s * .2, zf - s * (d + .2); m2 = (a + b) / 2; q = [(x - w / 2, y0, a), (x + w / 2, y0, a), (x + w / 2, y1, m2), (x - w / 2, y1, m2)]; g.poly("wood", q if s > 0 else q[::-1], ["#8a4a5a", "#5a5a8a", "#a85a48"][k % 3], nv=(6, 3)); q = [(x + w / 2, y0, a), (x + w / 2, y0, b), (x + w / 2, y1, m2), (x + w / 2, y1, m2)]; [g.poly("plaster", Q, c) for Q in ([(x + e * w / 2, y0, a), (x + e * w / 2, y0, b), (x + e * w / 2, y1, m2), (x + e * w / 2, y1, m2)][:: (1 if e * s > 0 else 1)] for e in (-1, 1))]
    n = max(2, int(w / 2.2))
    for i in range(n):
        u = x - w / 2 + (i + .5) * w / n
        for y in np.arange(3.6, h - 1.2, 2.6): wb(g, "plain", u, y - .1, zf + s * .03, 1.15, 1.75, .1, "#fbf2dc", .02); g.box("glasslit" if (i + int(y) + k) % 3 else "glass", u, y, zf + s * .07, .9, 1.55, .06, "#ffd890"); wb(g, "plain", u, y - .2, zf + s * .16, 1.3, .12, .3, "#a86a48", .02)
        if i == k % n: wb(g, "wood", u, 0, zf + s * .05, 1.2, 2.5, .14, ["#3a7a8a", "#c8463a", "#4a8a5a"][k % 3], .03)
        else: wb(g, "plain", u, .8, zf + s * .03, 1.5, 1.6, .1, "#fbf2dc", .02); g.box("glasslit", u, .9, zf + s * .07, 1.25, 1.4, .06, "#ffd890")
def street():
    g = Geo(); g.poly("slab", [(-90, 0, 0), (90, 0, 0), (90, 0, -3.4), (-90, 0, -3.4)], "#c8b8b0", nv=(90, 4)); g.poly("asphalt", [(-90, -.12, -3.4), (90, -.12, -3.4), (90, -.12, -10.4), (-90, -.12, -10.4)], "#5a566e", nv=(60, 6), tile=3); g.poly("slab", [(-90, 0, -10.4), (90, 0, -10.4), (90, 0, -13.6), (-90, 0, -13.6)], "#c8b8b0", nv=(90, 4)); [wb(g, "stone", 0, -.12, z, 180, .13, .22, "#e8dcd0", .03) for z in (-3.45, -10.35)]; [g.box("plain", x, -.115, -6.9, 1.6, .01, .16, "#f8f0d8") for x in np.arange(-60, 60, 3.6)]
    # bakery
    g.box("brick", 3.5, 0, 3.5, 7, 6.8, 7, "#e88a5a"); wb(g, "plain", 3.5, 6.8, 3.4, 7.3, .35, 7.4, "#fbe8c8", .05); wb(g, "wood", 2.4, .5, -.06, 3.6, 2.2, .16, RED, .03); g.box("glasslit", 2.4, .68, -.13, 3.2, 1.84, .06, "#ffd890"); wb(g, "wood", 2.4, .5, -.30, 3.8, .14, .5, RED, .03); [bread(g, 1.1 + .43 * k, .64, -.34, k) for k in range(7)]; wb(g, "wood", 5.6, 0, -.05, 1.5, 2.75, .16, "#fbf2dc", .03); g.box("glasslit", 5.6, .95, -.14, 1.0, 1.5, .05, "#ffd890"); wb(g, "wood", 5.6, .1, -.15, 1.1, .7, .06, RED, .03); g.ball("plain", (5.05, 1.1, -.22), .06, ORO, 10, 8)
    for k in range(14): x = .1 + .49 * k; c = RED if k % 2 else "#fffaf0"; q = [(x, 2.95, -1.7), (x + .49, 2.95, -1.7), (x + .49, 3.65, -.05), (x, 3.65, -.05)]; g.poly("plain", [q[1], q[0], q[3], q[2]], c); g.poly("plain", q, "#a87a70"); g.poly("plain", [(x + .49, 2.7, -1.7), (x, 2.7, -1.7), (x, 2.95, -1.7), (x + .49, 2.95, -1.7)], c)
    for x in (1.3, 3.5, 5.7): wb(g, "plain", x, 4.75, -.03, 1.15, 1.65, .1, "#fbf2dc", .02); g.box("glasslit", x, 4.85, -.08, .9, 1.45, .05, "#ffd890"); wb(g, "plain", x, 4.62, -.16, 1.3, .14, .34, "#8a5636", .02)
    # bank
    g.box("stone", -4.6, 0, 3.9, 9.2, 8.2, 7, "#b8b0d0"); [wb(g, "stone", -4.6, .18 * k, -.55 + .16 * k, 9.4 - .3 * k, .18, 1.9 - .32 * k, "#d8d0e4", .03) for k in range(3)]
    for x in (-8.4, -6.5, -2.7, -.8): g.cyl("stone", (x, .8, -.35), (x, 5.6, -.35), .40, "#ece4f4", .34, n=18); wb(g, "stone", x, .52, -.35, 1.0, .3, 1.0, "#ece4f4", .04); wb(g, "stone", x, 5.55, -.35, 1.0, .3, 1.0, "#ece4f4", .04)
    wb(g, "stone", -4.6, 5.85, .1, 9.6, 1.3, 1.9, "#d8d0e4", .05); wb(g, "stone", -4.6, 7.15, .1, 9.9, .3, 2.1, "#ece4f4", .05); wb(g, "wood", -4.6, .54, .33, 2.2, 3.5, .16, "#3f7a6a", .04); [wb(g, "wood", -4.6 + s * .5, .7, .24, .8, 3.1, .08, "#4f9a84", .03) for s in (-1, 1)]; [g.ball("plain", (-4.6 + s * .12, 2.1, .16), .09, ORO, 10, 8) for s in (-1, 1)]
    PAL = ["#e8b48a", "#8fb0c8", "#f0d8a8", "#b8a0c8", "#e89a84", "#9ac0a8"]
    for d in (-1, 1):
        x = 7.2 if d > 0 else -9.4
        for k in range(8): w = R.choice([7, 8.5, 6]); house(g, x + d * w / 2, 0, w - .2, R.choice([8.8, 11.4, 9.6]), PAL[(k + (d > 0) * 2) % 6], -1, k + (d > 0)); x += d * w
    x = -58
    for k in range(16): w = R.choice([7, 8.5, 6]); house(g, x + w / 2, -13.8, w - .2, R.choice([8.8, 11.4, 9.6]), PAL[(k * 5 + 1) % 6], 1, k); x += w
    for e in (-1, 1): # the ends of the street: a church square with trees and hills
        [g.ball("leaf", (e * (66 + 26 * R.random()), 1 + 3 * R.random(), -34 + 52 * R.random()), 4 + 3 * R.random(), R.choice(["#5a9a6a", "#6aac6e", "#4a8a72"]), 9, 6, 1, .2, k) for k in range(20)]
        [g.ball("leaf", (e * 130, -12, -60 + 34 * k), 42, ["#5a7a9a", "#6a86a4"][k % 2], 14, 9, .9, .1, k) for k in range(5)]; g.box("stone", e * 74, 0, -7, 6, 14, 6, "#e8d0c0"); g.cyl("wood", (e * 74, 14, -7), (e * 74, 24, -7), 4.4, "#7a4a6a", .1, n=4)
    for x in (-13, 8.2, 20, -26): lampost(g, x, -2.9, 4.0)
    [lampost(g, x, -10.9, 4.0) for x in (-18, -4, 11, 26)]; bench(g, 10.5, -1.2); [(barrel(g, x, 0, -.8, .7, "#8a5a3c"), g.ball("leaf", (x, 1.05, -.8), .5, "#5aa84a", 11, 8, 1, .2, 3)) for x in (.35, 6.75)]
    return g
def bed():
    g = Geo(); D = 2.6; g.poly("wood", [(-5, 0, D), (5, 0, D), (5, 0, -3), (-5, 0, -3)][::-1][::-1], "#7a5a8a", nv=(20, 12)); g.poly("wood", [(-5, 0, D), (5, 0, D), (5, 0, -3), (-5, 0, -3)], "#7a5a8a", nv=(20, 12)); g.poly("plaster", [(5, 0, D), (-5, 0, D), (-5, 4.4, D), (5, 4.4, D)], "#5a6ab8", nv=(30, 14)); [g.ball("plain", (-4.7 + .55 * i + .27 * (j % 2), .9 + .5 * j, D), .05, "#f4d87a", 6, 4) for i in range(18) for j in range(7)]
    wb(g, "wood", 0, 0, 2.3, 2.5, 1.75, .16, "#b86a3a", .06, .3); wb(g, "wood", 0, .1, .9, 2.3, .34, 2.8, "#a85c34", .04); wb(g, "plain", 0, .42, .9, 2.16, .26, 2.66, "#fffaf0", .09); [wb(g, "plain", s * .54, .66, 1.75, .8, .24, .5, "#ffffff", .09) for s in (-1, 1)]; [g.ball("wood", (s * 1.2, 1.85, 2.3), .13, ORO, 10, 8) for s in (-1, 1)]
    return g
def quilt(): # drawn in front of the two people
    g = Geo(); wb(g, "plain", 0, .40, .35, 2.4, .42, 1.75, "#e2584a", .12, .2); [wb(g, "plain", -.95 + .475 * i, .83, -.3 + .43 * j, .40, .02, .36, ["#ffd87a", "#fff4dc", "#7ac0c8"][(i + j) % 3], .008) for i in range(5) for j in range(4)]; [wb(g, "plain", -.95 + .475 * i, .46, -.54, .40, .30, .02, ["#fff4dc", "#7ac0c8", "#ffd87a"][i % 3], .008) for i in range(5)]; return g
def bwall():
    g = Geo(); g.box("plaster", 0, 0, .2, .3, 4.3, 5.2, "#6a7ac8"); [wb(g, "plain", 0, .1 + .28 * j, -2.44, .34 if j % 2 else .28, .24, .08, ["#d8583c", "#e2684a"][j % 2], .02, .35) for j in range(15)]; return g
def jail():
    g = Geo(); D = 2.2; g.poly("slab", [(-3, 0, D), (3, 0, D), (3, 0, -3), (-3, 0, -3)], "#7a7a94", nv=(14, 10)); g.poly("stone", [(3, 0, D), (-3, 0, D), (-3, 4.2, D), (3, 4.2, D)], "#7a88b0", nv=(18, 12)); [g.poly("stone", q, "#7a88b0", nv=(12, 12)) for q in ([(-3, 0, D), (-3, 0, -3), (-3, 4.2, -3), (-3, 4.2, D)], [(3, 0, -3), (3, 0, D), (3, 4.2, D), (3, 4.2, -3)])]
    g.box("bulb", .9, 2.5, D - .02, .9, .9, .02, "#9ab8ff"); [g.cyl("plain", (.9 + u, 2.45, D - .1), (.9 + u, 3.45, D - .1), .035, "#2a2a44", n=8) for u in (-.3, 0, .3)]; wb(g, "stone", .9, 2.36, D - .06, 1.2, .14, .2, "#a8b4d0", .02)
    wb(g, "wood", -1.3, .5, 1.5, 2.2, .12, 1.0, "#8a5a3a", .02); wb(g, "plain", -1.3, .62, 1.5, 2.1, .1, .95, "#d8dce8", .04); [g.box("plain", 1.6 + .09 * k, 1.5 - .3 * j, D - .02, .03, .22, .02, "#e8ecf8") for j in range(3) for k in range(5)]; return g
def bars():
    g = Geo(); [g.cyl("plain", (x, 0, 0), (x, 4.2, 0), .055, "#5a6684", n=12) for x in np.arange(-2.8, 2.81, .40)]; [wb(g, "plain", 0, y, 0, 6, .12, .1, "#6a7898", .02, .4) for y in (.25, 2.75)]; return g
M = dict(set=set_, wall=wall, wheel=wheel, desk=desk, tiny=tiny, vdoor=vdoor, vwheel=vwheel, street=street, bed=bed, quilt=quilt, bwall=bwall, jail=jail, bars=bars)
for n in sys.argv[1:] or M: A = M[n]().arrays(); bake(A, 24, 1.6 if n in ("set", "street", "jail") else .9, .78, skip=("bulb",)); save(A, "mv_" + n + ".bin")
