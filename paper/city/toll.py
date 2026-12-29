"""Film "toll": tl_gate (posts at x +-1.9, sign beam at y 3), tl_arm striped barrier (hinge at 0, 3.7 m towards +x), tl_seat (parasol, stool, table, coin jar; origin between them), tl_book closed, tl_open open book facing +z 1.0 x .66, tl_camel (front +z, feet y 0, legs apart), tl_leg (hip at 0), tl_sad king's saddle, tl_tent, tl_fire logs and stones, tl_coin. python3 toll.py [name]"""
import sys; from room import *
R = random.Random(7); W, RW, SAND = "#fff4e0", "#d8382e", "#e8b878"
def striped(g, a, b, r, n, cols=(RW, W)):
    a, b = np.array(a, float), np.array(b, float); [g.cyl("gloss", a + (b - a) * k / n, a + (b - a) * (k + 1) / n, r, cols[k % 2], n=12, cap=k in (0, n - 1)) for k in range(n)]
def gate():
    g = Geo()
    for s in (-1, 1):
        x = s * 1.9; lathe(g, (x, -.1, 0), [(.0, .45), (.42, .42), (.52, .2), (.56, 0)], "#d8a878", 14, "stone"); [ell(g, (x + .45 * math.cos(a), .10, .45 * math.sin(a)), (.17, .14, .16), ["#c89878", "#b08068", "#e0b890"][k % 3], 8, 6, "stone") for k, a in enumerate(np.arange(7) * .9)]
        striped(g, (x, .3, 0), (x, 3.1, 0), .115, 7); lathe(g, (x, 3.1, 0), [(.15, 0), (.17, .05), (.12, .10), (.05, .12), (.13, .20), (.16, .30), (.10, .42), (0, .47)], ORO, 14, "gloss")
    wb(g, "wood", 0, 2.36, 0, 3.9, .16, .16, "#9a5c34", .02); wb(g, "wood", 0, 2.98, 0, 3.9, .14, .16, "#9a5c34", .02); wb(g, "wood", 0, 2.44, 0, 2.5, .60, .09, "#f8e4b8", .02); wb(g, "wood", 0, 2.40, .02, 2.62, .08, .12, "#7a4426", .015); wb(g, "wood", 0, 2.98, .02, 2.62, .08, .12, "#7a4426", .015)
    for k in range(12): x = -1.72 + k * .313; c = [RW, ORO, "#2a9a98", W][k % 4]; g.poly("plain", [(x - .13, 2.36, .10), (x, 2.08, .12), (x, 2.08, .12), (x + .13, 2.36, .10)], c); g.poly("plain", [(x + .13, 2.36, .09), (x, 2.08, .11), (x, 2.08, .11), (x - .13, 2.36, .09)], c)
    tube(g, [(1.9, 1.75, .12), (1.9, 1.80, .32), (1.9, 1.74, .42)], .02, K, 6, 3); lathe(g, (1.9, 1.46, .42), [(0, .26), (.07, .24), (.10, .12), (.16, .0)], ORO, 14, "gloss"); ell(g, (1.9, 1.45, .42), .04, K, 8, 6); return g
def arm(): g = Geo(); striped(g, (.0, 0, 0), (3.66, 0, 0), .07, 9); wb(g, "plain", -.38, -.17, 0, .42, .34, .30, "#4a4458", .03); striped(g, (-.2, 0, 0), (0, 0, 0), .07, 1); ell(g, (3.70, 0, 0), .11, RW, 12, 8, "gloss"); return g
def seat():
    g = Geo(); n = 16; [tube(g, [(.95, 0, -.42), (.95, 1.4, -.42), (.95, 2.72, -.42)], .035, "#8a5430", 8, 3, "wood")]
    for k in range(n):
        a, b = 2 * PI * k / n, 2 * PI * (k + 1) / n; c = [RW, W][k % 2]; f = lambda t, r, y: (.95 + r * math.cos(t), y, -.42 + r * math.sin(t))
        for (r0, y0), (r1, y1) in (((0, 2.78), (.7, 2.62)), ((.7, 2.62), (1.35, 2.30)), ((1.35, 2.30), (1.40, 2.12))):
            q = [f(a, r1, y1), f(a, r0, y0), f(b, r0, y0), f(b, r1, y1)]; g.poly("plain", q, c); g.poly("plain", [p for p in q[::-1]], lite(c, -.25))
    ell(g, (.95, 2.82, -.42), .07, ORO, 10, 7, "gloss"); wb(g, "wood", 0, .50, 0, .62, .08, .55, "#a8683c", .02); [wb(g, "wood", s * .24, 0, t * .2, .07, .5, .07, "#7a4426", .012) for s in (-1, 1) for t in (-1, 1)]
    wb(g, "wood", 1.0, .70, .1, .95, .07, .70, "#b8783c", .02); [wb(g, "wood", 1.0 + s * .38, 0, .1 + t * .26, .07, .7, .07, "#7a4426", .012) for s in (-1, 1) for t in (-1, 1)]
    wb(g, "plain", 1.0, .765, .1, .62, .012, .82, "#2a9a98", .004); lathe(g, (1.22, .78, .05), [(.0, 0), (.13, .0), (.17, .10), (.16, .22), (.10, .30), (.12, .34)], "#c8704a", 14); [g.cyl("gloss", (1.22 + .07 * math.cos(k * 2.2), 1.08 + .02 * k, .05 + .07 * math.sin(k * 2.2)), (1.22 + .07 * math.cos(k * 2.2), 1.095 + .02 * k, .05 + .07 * math.sin(k * 2.2)), .055, ORO, n=12) for k in range(5)]
    lathe(g, (.76, .78, .22), [(0, 0), (.05, 0), (.06, .10), (.05, .11)], "#5ab0c8", 12); return g
def book(): g = Geo(); wb(g, "gloss", 0, 0, 0, .62, .035, .84, "#1c1826", .012, .35); wb(g, "plain", .015, .035, 0, .57, .13, .78, "#f4e4c0", .008); wb(g, "gloss", 0, .165, 0, .62, .035, .84, "#1c1826", .012, .35); wb(g, "gloss", -.30, .0, 0, .04, .20, .84, "#2c2438", .012, .35); [wb(g, "gloss", s * .26, .195, t * .37, .10, .012, .10, ORO, .004) for s in (-1, 1) for t in (-1, 1)]; wb(g, "plain", .12, .02, .47, .06, .012, .22, RW, .003); return g
def opened():
    g = Geo(); wb(g, "gloss", 0, -.37, -.05, 1.10, .74, .03, "#1c1826", .01, .35)
    for s in (-1, 1):
        P = [[(s * u * .52, v, .02 + .075 * math.sin(PI * min(1, u * 1.15)) ** .6 * (1 - .4 * u)) for u in np.linspace(0, 1, 9)] for v in (-.33, .33)]; grid(g, "plain", P, "#fbeed0", ctr=[(0, -.33, -9), (0, .33, -9)])
        wb(g, "plain", s * .27, -.33, -.015, .50, .66, .05, "#e8d4a8", .004)
    return g
C1, C2 = "#d8a060", "#f0cc94"
def camel():
    g = Geo(); sl(g, [(0, 1.55, -1.05, .20, .24), (0, 1.62, -.75, .40, .42), (0, 1.62, -.1, .47, .47), (0, 1.60, .55, .42, .45), (0, 1.66, .95, .24, .32)], C1, 18, 5, belly=(C2, .35)); sl(g, [(0, 1.75, -.62, .22, .10), (0, 2.12, -.32, .25, .30), (0, 2.38, -.05, .20, .26), (0, 2.10, .22, .24, .30), (0, 1.75, .52, .22, .10)], "#c88a4c", 14, 5)
    sl(g, [(0, 1.62, .78, .24, .30), (0, 1.48, 1.18, .19, .25), (0, 1.66, 1.52, .15, .20), (0, 2.12, 1.70, .13, .16), (0, 2.52, 1.76, .13, .15)], C1, 14, 6, belly=(C2, .3)); sl(g, [(0, 2.62, 1.66, .15, .15), (0, 2.66, 1.86, .17, .17), (0, 2.58, 2.12, .13, .12), (0, 2.52, 2.30, .14, .115), (0, 2.50, 2.40, .10, .08)], C1, 14, 5, belly=(C2, .4))
    ell(g, (0, 2.82, 1.74), (.13, .11, .14), "#b87838", 10, 7); [sl(g, [(s * .13, 2.76, 1.66, .035, .03), (s * .23, 2.86, 1.60, .05, .03), (s * .29, 2.88, 1.56, .01, .01)], C1, 8, 3) for s in (-1, 1)]
    for s in (-1, 1): ell(g, (s * .145, 2.72, 1.96), (.055, .065, .065), "#fffdf5", 12, 8, "gloss"); ell(g, (s * .185, 2.715, 1.985), (.028, .038, .038), K, 10, 7, "gloss"); ell(g, (s * .15, 2.765, 1.95), (.062, .045, .075), "#c08848", 12, 7, part=(0, .55)); ell(g, (s * .06, 2.55, 2.42), (.018, .022, .02), K, 6, 5)
    tube(g, [(-.10, 2.44, 2.36), (0, 2.425, 2.44), (.10, 2.44, 2.36)], .012, K, 6, 4); tube(g, [(0, 1.62, -1.2), (0, 1.35, -1.34), (0, 1.0, -1.32)], .035, C1, 8, 4); ell(g, (0, .92, -1.31), (.07, .13, .07), "#8a5430", 8, 6)
    tube(g, [(-.15, 2.62, 2.05), (0, 2.71, 2.10), (.15, 2.62, 2.05), (0, 2.44, 2.16), (-.15, 2.62, 2.05)], .018, RW, 6, 4); return g
def leg(): g = Geo(); sl(g, [(0, .06, 0, .15, .19), (0, -.35, .02, .10, .12), (0, -.68, .0, .085, .09), (0, -.76, 0, .10, .10), (0, -1.05, .0, .058, .062), (0, -1.38, 0, .06, .065)], C1, 12, 4); sl(g, [(0, -1.42, -.07, .09, .055), (0, -1.42, .05, .12, .06), (0, -1.43, .16, .09, .04)], "#9a6a3c", 10, 3); return g
def saddle():
    g = Geo(); P = [[(1.02 * math.sin(a) * (.52 + .02 * abs(a)), 1.62 + .54 * math.cos(a) + (.20 * math.exp(-(z / .38) ** 2) if abs(a) < .6 else 0), -.05 + z) for z in np.linspace(-.62, .62, 9)] for a in np.linspace(-1.9, 1.9, 15)]; grid(g, "plain", P, "#c8283c", ctr=[(0, 1.6, 0)] * 15, two=True)
    for z in (-.66, .56): grid(g, "plain", [[(1.02 * math.sin(a) * (.535 + .02 * abs(a)), 1.625 + .555 * math.cos(a), z + d) for d in (0, .1)] for a in np.linspace(-1.9, 1.9, 15)], ORO, ctr=[(0, 1.6, 0)] * 15)
    [ell(g, (s * .56, 1.40, z), (.03, .09, .04), ORO, 8, 6) for s in (-1, 1) for z in np.linspace(-.6, .5, 6)]; sl(g, [(0, 2.36, -.52, .34, .20), (0, 2.42, -.10, .32, .10), (0, 2.38, .28, .30, .14)], "#8a1c3c", 16, 5); wb(g, "gloss", 0, 2.32, -.56, .72, .52, .10, ORO, .04); return g
def tent():
    g = Geo(); n = 14; H, X, Z = 2.7, 2.6, 2.2
    for s in (-1, 1): P = [[(s * u * X, H * (1 - u) ** .82 - .10 * math.sin(PI * u) + .02 * math.sin(v * 9), -Z + v * 2 * Z) for v in np.linspace(0, 1, 13)] for u in np.linspace(0, 1, 9)]; col = np.array([[srgb(["#e8d0a0", "#b84a3a"][(j // 2) % 2]) for j in range(13)] for i in range(9)]); grid(g, "plain", P, col, ctr=[(0, 0, 0)] * 9, two=True)
    P = [(-X, 0, -Z), (X, 0, -Z), (0, H, -Z)]; g.poly("plain", [*P, P[2]], "#8a5a48"); [tube(g, [(0, 0, z), (0, H + .25, z)], .045, "#7a4a2c", 8, 3, "wood") for z in (-Z, Z)]; ell(g, (0, H + .3, Z), .08, ORO, 8, 6)
    [tube(g, [(s * X, .05, z), (s * (X + .8), 0, z * 1.15)], .012, "#5a4030", 5, 2) for s in (-1, 1) for z in (-Z, 0, Z)]; wb(g, "plain", 0, .0, .2, 2.4, .035, 3.4, "#a83c4a", .01); [wb(g, "plain", 0, .036, -1.2 + .56 * k, 2.2, .006, .14, [ORO, "#2a9a98"][k % 2], .002) for k in range(6)]; [sl(g, [(-.42, .14, z, .16, .11), (0, .16, z, .19, .14), (.42, .14, z, .16, .11)], c, 12, 4) for z, c in ((-1.2, "#2a9a98"),)]; return g
def fire(): g = Geo(); [ell(g, (.52 * math.cos(a), .07, .52 * math.sin(a)), (.15, .12, .13), ["#8a7a84", "#a8949a", "#6a5e70"][k % 3], 8, 6, "stone") for k, a in enumerate(np.arange(10) * .628)]; [g.cyl("wood", (.42 * math.cos(a), .06, .42 * math.sin(a)), (-.06 * math.cos(a), .44, -.06 * math.sin(a)), .055, "#5a3020", n=8) for a in np.arange(5) * 1.257]; return g
def coin(): g = Geo(); g.cyl("gloss", (0, 0, -.012), (0, 0, .012), .085, ORO, n=22); g.cyl("gloss", (0, 0, .012), (0, 0, .018), .062, "#ffe48a", n=22); return g
build(dict(gate=gate, arm=arm, seat=seat, book=book, open=opened, camel=camel, leg=leg, sad=saddle, tent=tent, fire=fire, coin=coin), "tl_", (), sys.argv[1:])
