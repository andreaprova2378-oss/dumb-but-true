"""Film "plug": a fishing village on a beach. Water y 0, sea towards -z, shoreline z 0, houses at z 14+. H() is copied in videos/plug.js.
pl_land, pl_boat (bow +x, keel y 0, floor .24, hole at x HX), pl_cut (far half of the boat, section at z 0), pl_candy, pl_wrap, pl_ship (bow +x), pl_chest, pl_tub, pl_lock, pl_cup, pl_hide, pl_stall, pl_box, pl_mallet, pl_deep. python3 plug.py [name...]"""
import sys, random, math; from geo import *; from kitp import wb, lite, crate, barrel, lampost; from smooth import ell, tube, sl, grid
R = random.Random(5); PI = math.pi; HX = .3; sm = lambda x: (lambda t: t * t * (3 - 2 * t))(min(1, max(0, x)))
def H(x, z): return (-.30 * -z if z < 0 else .115 * z if z < 9 else 1.035 + .02 * (z - 9)) + (.05 * math.sin(x * .9 + z * .4) * math.sin(z * .8) * sm(z / 1.5) * sm((11 - z) / 2)) + (0 if abs(x) < 26 else .012 * (abs(x) - 26) ** 1.6 * sm((z + 14) / 16))
def lathe(g, c, prof, col, n=22, m="plain"): grid(g, m, [[(c[0] + r * math.cos(a), c[1] + y, c[2] + r * math.sin(a)) for a in np.linspace(0, 2 * PI, n + 1)] for r, y in prof], col, ctr=[(c[0], c[1] + y, c[2]) for _, y in prof], wrap=True)
def face(g, m, P, d, c, **k): P = [np.array(p, float) for p in P]; n = np.cross(P[1] - P[0], P[2] - P[0]); n = np.cross(P[2] - P[0], P[3] - P[0]) if np.linalg.norm(n) < 1e-9 else n; g.poly(m, P if n @ np.array(d, float) >= 0 else P[::-1], c, **k)
def hull(g, L, B, D, cols, trim, inner, floor=.24, fw=.66, half=False, sheer=.3, hole=None, N=30, mat="wood", rim=.055, fc=("#c8935a", "#b9824c")):
    U = np.linspace(-1, 1, N + 1); m = len(cols); b = lambda u: B / 2 * ((1 - max(0, (u - .05) / .95) ** 2.4) * (1 - .30 * max(0, (-u - .15) / .85) ** 2)); top = lambda u: D + sheer * u * u * (1.5 if u > 0 else .7); kl = lambda u: .55 * D * max(0, (u - .6) / .4) ** 2.2 + .10 * D * max(0, (-u - .6) / .4) ** 2
    def P(i, j, s, o=0): u = U[i]; q = j / m * PI / 2; k = kl(u); return np.array([u * L / 2, k + o + (top(u) - k - o) * (1 - math.cos(q)) ** .85, s * max(0, b(u) * math.sin(q) ** .55 - o * .9)])
    for s in ((-1,) if half else (-1, 1)):
        for i in range(N):
            for j in range(m):
                w = .02 if j else 0; a, d, c, e = P(i, j, s), P(i + 1, j, s), P(i + 1, j + 1, s), P(i, j + 1, s); a[2] += s * w; d[2] += s * w; face(g, mat, [a, e, c, d], (0, -.3, s), lite(cols[j], .07 * ((i // 4 + j) % 3)), uv=(j * .13, U[i] * L / 4, j * .13 + .11, U[i + 1] * L / 4))
                j and face(g, mat, [P(i, j, s), P(i + 1, j, s), d, a], (0, -1, 0), lite(cols[j], .25)); face(g, mat, [P(i, j, s, .06), P(i, j + 1, s, .06), P(i + 1, j + 1, s, .06), P(i + 1, j, s, .06)], (0, .3, -s), lite(inner, .08 * ((i // 5 + j) % 3)), uv=(j * .13, U[i] * L / 4, j * .13 + .11, U[i + 1] * L / 4))
        tube(g, [(U[i] * L / 2, top(U[i]) + .01, s * (b(U[i]) - .02)) for i in range(0, N + 1, 2)], rim, trim, 8, 2)
        for i in range(2, N - 3, 3): tube(g, [P(i, j, s, .07) for j in range(1, m + 1)], rim * .7, lite(inner, .2), 6, 2)
    for j in range(m): # stern
        a, d, c, e = P(0, j, 1), P(0, j, -1), P(0, j + 1, -1), P(0, j + 1, 1); z0 = 0 if half else None; q = [(*p[:2], min(p[2], 0)) if half else p for p in (a, d, c, e)]; [face(g, mat, [(p[0] + o, p[1], p[2]) for p in q], (v, 0, 0), k) for o, v, k in ((0, -1, cols[j]), (.08, 1, inner))]
    F = np.linspace(-1, 1, 7); fb = lambda u: 0 if kl(u) > floor - .02 else max(0, min(b(u) * fw, b(u) * math.sin(math.acos(max(0, 1 - (max(0, (floor - .03 - kl(u)) / (top(u) - kl(u)))) ** (1 / .85)))) ** .55 - .05))
    for i in range(1, N - 2):
        x0, x1 = U[i] * L / 2, U[i + 1] * L / 2
        for k in range(6):
            if half and k > 2: continue
            z = [F[k] * fb(U[i]), F[k + 1] * fb(U[i]), F[k + 1] * fb(U[i + 1]), F[k] * fb(U[i + 1])]; z[0] != z[1] and face(g, mat, [(x0, floor, z[0]), (x0, floor, z[1] - .012), (x1, floor, z[2] - .012), (x1, floor, z[3])], (0, 1, 0), lite(fc[k % 2], .06 * ((i // 6 + k) % 3)), uv=(k * .13, x0 / 2, k * .13 + .11, x1 / 2))
    if half:
        X = np.linspace(-L / 2, L / 2, 90)
        for x0, x1 in zip(X, X[1:]):
            if hole is not None and abs((x0 + x1) / 2 - hole) < .2: continue
            y = [(kl(2 * x / L), max(floor, kl(2 * x / L) + .16)) for x in (x0, x1)]; face(g, mat, [(x0, y[0][0], 0), (x1, y[1][0], 0), (x1, y[1][1], 0), (x0, y[0][1], 0)], (0, 0, 1), "#f0c88c")
        wb(g, mat, -L / 2 + .06, .1, -.03, .16, top(-1) - .1, .06, "#f0c88c", .01); tube(g, [(L / 2 - .02, top(1), -.02), (L / 2 - .1, kl(1) + .1, -.02), (L * .42, kl(.84), -.02)], .06, "#f0c88c", 7, 4)
    if hole is not None and not half: g.cyl("plain", (hole, floor + .002, 0), (hole, floor + .01, 0), .25, "#f4d29a", n=22); g.cyl("plain", (hole, floor + .01, 0), (hole, floor + .014, 0), .195, "#1a0c10", n=22)
    return b, top
BC = ["#1c5f74", "#22758a", "#2a8ea0", "#36a6b0", "#fff2d6", "#f4c23c"]
def boatx(half):
    g = Geo(); hull(g, 6.4, 2.5, 1.15, BC, "#8a5230", "#d49a5c", half=half, hole=HX)
    for x in (-2.75,): [wb(g, "wood", x, .66, z, .30, .06, w, "#a86a3a", .015) for z, w in (((-.52, 1.04),) if half else ((0, 2.1 if x < 0 else 1.7),))]
    if not half:
        tube(g, [(-3.23, .75, 0), (-3.36, .72, .0), (-3.42, .55, 0), (-3.34, .42, 0), (-3.22, .42, 0)], .045, "#8a94a4", 9, 5); tube(g, [(3.1, 1.5, 0), (3.2, 1.72, 0)], .07, "#8a5230", 8, 3)
        for s in (-1, 1): g.cyl("plain", (-.7, 1.14, s * 1.2), (-.7, 1.32, s * 1.2), .03, "#8a94a4", n=7); g.cyl("wood", (-1.9, .75, s * .55), (1.6, .78, s * .72), .035, "#e0b070", n=7); wb(g, "wood", 1.85, .73, s * .74, .65, .04, .2, "#e0b070", .01)
    return g
def candy(): # ball with a white swirl, like a boiled sweet
    g = Geo(); n, a = 240, 96; r = .235; V, C = [], []
    for i in range(a):
        t = i / (a - 1); V.append([(r * math.sin(PI * t) * math.cos(q), r * .94 * math.cos(PI * t), -r * math.sin(PI * t) * math.sin(q)) for q in np.linspace(0, 2 * PI, n + 1)]); C.append([srgb("#f0122c") + (srgb("#fff0ee") - srgb("#f0122c")) * sm((math.sin(5 * q + 7.0 * (t - .5)) - .62) / .14) * sm((min(t, 1 - t) - .03) / .05) for q in np.linspace(0, 2 * PI, n + 1)])
    grid(g, "gloss", V, np.array(C), ctr=[(0, 0, 0)] * a, wrap=True); return g
def ends(): # the two twisted ends of the wrapper, along z
    g = Geo(); [grid(g, "gloss", [[((.03 + .19 * u ** 1.1) * (1 + .16 * math.sin(9 * a)) * math.cos(a), (.03 + .19 * u ** 1.1) * (1 + .16 * math.sin(9 * a)) * math.sin(a), s * (.20 + .25 * u)) for a in np.linspace(0, 2 * PI, 73)] for u in np.linspace(0, 1, 9)], np.array([[srgb("#ff8c9c") if math.sin(9 * a) < -.2 else srgb("#fff6f2") for a in np.linspace(0, 2 * PI, 73)] for u in np.linspace(0, 1, 9)]), two=True) for s in (-1, 1)]; return g
def wrap(): # the open wrapper: two fans joined by a crumpled band
    g = Geo(); f = lambda u, v: (u * .42, .05 * math.sin(v * 9) * abs(u) ** 1.2 + .03 * math.sin(u * 7 + v * 3), v * (.10 + .20 * abs(u) ** 1.4)); grid(g, "gloss", [[f(u, v) for v in np.linspace(-1, 1, 25)] for u in np.linspace(-1, 1, 21)], np.array([[srgb("#ff8a9a") if int((v + 1) * 6) % 2 else srgb("#fff4f0") for v in np.linspace(-1, 1, 25)] for u in np.linspace(-1, 1, 21)]), two=True); return g
def ship():
    g = Geo(); K = ["#2a2036", "#30253e", "#382b48", "#30253e", "#41324f", "#d8a83c", "#2a2036", "#4a3858"]; b, top = hull(g, 20, 6, 3.8, K, "#d8a83c", "#6a4a3a", floor=2.7, fw=.92, sheer=1.1, rim=.14, N=26)
    for s in (-1, 1): [(wb(g, "wood", x, 1.75, s * (b(x / 10) + .02), .75, .7, .12, "#d8a83c", .03), g.cyl("plain", (x, 2.1, s * b(x / 10)), (x, 2.1, s * (b(x / 10) + .55)), .19, "#15101c", n=10)) for x in (-5.4, -3.1, -.8, 1.5, 3.8)]
    wb(g, "wood", -8.2, 3.6, 0, 3.6, 1.8, 4.3, "#4a3858", .08); wb(g, "wood", -8.2, 5.4, 0, 4.0, .22, 4.7, "#d8a83c", .05); [wb(g, "glasslit", -10.05, 3.9, z, .08, 1.1, .8, "#ffd890", .02) for z in (-1.4, 0, 1.4)]; [g.box("glasslit", -6.36, 4.0, z, .06, .9, .7, "#ffd890") for z in (-1.3, 1.3)]
    g.cyl("wood", (9.0, 5.1, 0), (14.4, 7.6, 0), .20, "#7a4a30", .08, n=9); ell(g, (10.4, 4.7, 0), (.7, .8, .55), "#e8b83e", 14, 9); [g.cyl("bulb", (x, y, z), (x, y + .5, z), .16, "#ffd890", .2, n=8) for x, y, z in ((-10.2, 5.8, 0), (-6.3, 5.7, 1.9), (-6.3, 5.7, -1.9))]
    for x, h, w in ((3.6, 16, 1), (-3.8, 18, 1.08)):
        g.cyl("wood", (x, 2.6, 0), (x, h, 0), .27, "#7a4a30", .12, n=10)
        for y0, y1, a, c in ((4.9, 10.0, 4.5, 3.9), (10.5, 14.2, 3.5, 2.5)):
            a *= w; c *= w; [g.cyl("wood", (x + .3, y, -q - .3), (x + .3, y, q + .3), .11, "#7a4a30", n=7) for y, q in ((y0, a), (y1, c))]
            grid(g, "plain", [[(x + .35 + 1.5 * math.sin(PI * v) ** .8 * (1 - .55 * u * u), y0 + (y1 - y0) * v + .35 * (1 - v) * u * u, u * (a + (c - a) * v)) for u in np.linspace(-1, 1, 17)] for v in np.linspace(0, 1, 13)], np.array([[srgb("#2c2836" if int((u + 1) * 5) % 2 else "#373244") for u in np.linspace(-1, 1, 17)] for v in np.linspace(0, 1, 13)]), two=True)
        wb(g, "wood", x, h - 1.7, 0, 1.2, .7, 1.2, "#8a5a38", .05); [g.cyl("plain", (x, h - 1.6, 0), (x - 1.6, 4.4, s * 2.8), .035, "#c8a878", n=4) for s in (-1, 1)]; grid(g, "plain", [[(x - .1 - 2.4 * u, h - .3 - .35 * u + (.9 - .55 * u) * v, .25 * math.sin(u * 7)) for v in (0, .5, 1)] for u in np.linspace(0, 1, 9)], "#2c2836", two=True)
    # skull on the front sails: round, a bit silly
    X = 3.6 + 1.95; Y = 7.9; W = "#fffaf0"; Q = "#1c1626"; ell(g, (X, Y, 0), (.22, 1.15, 1.25), W, 20, 12); wb(g, "plain", X + .04, Y - 1.55, 0, .3, .8, 1.25, W, .1); [ell(g, (X + .2, Y - .1, s * .47), (.1, .34, .32), Q, 14, 8) for s in (-1, 1)]; ell(g, (X + .24, Y - .55, 0), (.06, .13, .10), Q, 10, 6); [g.box("plain", X + .21, Y - 1.45, z, .04, .55, .05, Q) for z in (-.28, 0, .28)]
    for s in (-1, 1): tube(g, [(X - .35, Y - 2.5, -s * 1.9), (X - .05, Y - 2.05, 0), (X - .35, Y - 1.6, s * 1.9)], .16, W, 9, 4); [ell(g, (X - .38, Y + q, z), (.22, .26, .26), W, 9, 6) for q, z in ((-2.6, -s * 2.05), (-1.5, s * 2.05))]
    return g
def chest():
    g = Geo(); wb(g, "wood", 0, 0, 0, 1.15, .55, .75, "#8a5230", .03); [wb(g, "plain", x, -.01, 0, .10, .58, .79, "#d8a83c", .015) for x in (-.45, 0, .45)]; n = 9
    for k in range(n):
        a, b = PI * k / n, PI * (k + 1) / n; m = (a + b) / 2; Q = lambda t, r, x: (x, .935 + r * math.cos(t), -.38 - .82 * r * math.sin(t)); face(g, "wood", [Q(a, .375, -.57), Q(a, .375, .57), Q(b, .375, .57), Q(b, .375, -.57)], (0, math.cos(m), -math.sin(m)), "#9a6038"); face(g, "wood", [Q(a, .32, -.57), Q(a, .32, .57), Q(b, .32, .57), Q(b, .32, -.57)], (0, -math.cos(m), math.sin(m)), "#8a5a40"); [face(g, "plain", [Q(a, .32, x), Q(a, .385, x), Q(b, .385, x), Q(b, .32, x)], (x, 0, 0), "#d8a83c") for x in (-.575, .575)]
    r = random.Random(2); [g.cyl("gloss", (x, y, z), (x + r.uniform(-.03, .03), y + .035, z + r.uniform(-.03, .03)), .085, ["#ffd23c", "#ffe88a", "#f4b428"][k % 3], n=10) for k, (x, y, z) in enumerate((x, .54 + .26 * max(0, 1 - (x / .55) ** 2 - (z / .36) ** 2) * r.uniform(.8, 1.1), z) for x, z in ((r.uniform(-.5, .5), r.uniform(-.32, .32)) for _ in range(110)))]; [ell(g, (x, .76, z), .065, c, 9, 6, "gloss") for x, z, c in ((-.25, .1, "#4ad0c0"), (.2, -.05, "#8a6af0"), (.05, .2, "#4ad0c0"))]; g.cyl("gloss", (.30, .72, .05), (.36, .96, .10), .07, "#ffd23c", .13, n=12); return g
def tub():
    g = Geo(); W, G2 = "#f8fbff", "#d8a83c"; O = lambda k, s: [[(s * (.80 + .22 * v + .10 * v * v) * math.cos(a) * 1.0, .18 + .62 * v + .14 * v * max(0, math.cos(a)) ** 2, s * (.40 + .14 * v) * math.sin(a)) for a in np.linspace(0, 2 * PI, 33)] for v in k]
    grid(g, "gloss", O(np.linspace(0, 1, 9), 1.0), W, ctr=[(0, .18 + .62 * v, 0) for v in np.linspace(0, 1, 9)], wrap=True); I = O(np.linspace(0, 1, 9), .92); P = np.array(I); grid(g, "plain", P[::-1], "#d8e6f0", wrap=True, two=True); tube(g, [tuple(p) for p in O([1], .965)[0]], .05, W, 9, 2, "gloss", cap=False); g.poly("plain", [(-.72, .24, .33), (.72, .24, .33), (.72, .24, -.33), (-.72, .24, -.33)], "#c8dce8")
    [(ell(g, (x, .05, z), (.09, .06, .07), G2, 10, 6), tube(g, [(x, .06, z), (x * 1.12, .16, z * 1.15), (x * .95, .26, z * .95)], .045, G2, 7, 3)) for x in (-.55, .55) for z in (-.28, .28)]; tube(g, [(1.0, .8, 0), (1.0, 1.08, 0), (.80, 1.12, 0), (.74, 1.0, 0)], .035, G2, 8, 4); [ell(g, (1.0, .92, z), .05, G2, 8, 6) for z in (-.12, .12)]; return g
def foam(): g = Geo(); r = random.Random(4); [ell(g, (.80 * q * math.cos(a), .80 + .10 * r.random(), .40 * q * math.sin(a)), r.uniform(.10, .19), "#ffffff" if k % 3 else "#dff2ff", 10, 7) for k, (a, q) in enumerate((r.uniform(0, 7), r.random() ** .5) for _ in range(34))]; return g
def lock():
    g = Geo(); wb(g, "plain", 0, 0, 0, 1.1, .95, .42, "#e8b83e", .07, .4); tube(g, [(-.36, .9, 0), (-.36, 1.35, 0), (0, 1.62, 0), (.36, 1.35, 0), (.36, .9, 0)], .10, "#c0c8d4", 12, 6, "gloss"); g.cyl("plain", (0, .52, .21), (0, .52, .23), .13, "#1c1626", n=16); g.box("plain", 0, .18, .22, .10, .3, .02, "#1c1626"); [g.cyl("plain", (x, y, .2), (x, y, .24), .045, "#8a6a1c", n=8) for x in (-.43, .43) for y in (.12, .82)]; return g
def chain():
    g = Geo(); P = [(-2.6 + 5.2 * k / 21, .55 + .42 * math.cos(PI * (2 * k / 21 - 1)) * -1 * .6, .0) for k in range(22)]
    for k, p in enumerate(P): e = (0, .5, 1) if k % 2 else (0, 1, -.35); L = np.linalg.norm(e); e = np.array(e) / L; tube(g, [(p[0] + .17 * math.cos(a), p[1] + .10 * math.sin(a) * e[1], p[2] + .10 * math.sin(a) * e[2]) for a in np.linspace(0, 2 * PI, 9)], .035, "#a8b0c0", 6, 2, "gloss", cap=False)
    return g
def post(): g = Geo(); g.cyl("wood", (0, -.5, 0), (0, 1.7, 0), .20, "#8a5a38", .17, n=12); [g.cyl("plain", (0, y, 0), (0, y + .10, 0), .215, "#e8d8b0", n=12) for y in (.7, .82, .94)]; return g
def key(): g = Geo(); tube(g, [(.13 * math.cos(a), .13 * math.sin(a) + .13, 0) for a in np.linspace(0, 2 * PI, 13)], .035, "#e8b83e", 8, 2, "gloss", cap=False); g.cyl("gloss", (0, .02, 0), (0, -.42, 0), .035, "#e8b83e", n=9); [g.box("gloss", .07, y, 0, .13, .05, .04, "#e8b83e") for y in (-.40, -.29)]; return g
def cup():
    """table top y 0, tea at y 2.0 radius 5"""
    g = Geo(); W, D = "#f4fbff", "#2a8ea0"; lathe(g, (0, 0, 0), [(2.2, .25), (2.6, .25), (4.2, .9), (5.2, 1.9), (5.6, 3.1), (5.72, 3.2), (5.6, 3.24), (5.45, 3.1), (5.05, 2.0), (4.9, 1.8)], W, 56, "gloss"); lathe(g, (0, 0, 0), [(3, .14), (6.8, .36), (8.4, .85), (8.5, .95), (8.3, .95), (6.6, .5), (2.5, .3)], W, 56, "gloss")
    [lathe(g, (0, 0, 0), [(r + .02, y), (r2 + .02, y2)], D, 56) for r, y, r2, y2 in ((5.45, 2.65, 5.52, 2.85), (5.555, 2.95, 5.575, 3.0))]; tube(g, [(5.45, 2.7, 0), (7.4, 2.9, 0), (7.6, 1.6, 0), (4.6, 1.1, 0)], .3, W, 12, 8, "gloss")
    g.poly("wood", [(-40, 0, 40), (40, 0, 40), (40, 0, -40), (-40, 0, -40)], "#c88a50", nv=(20, 20), tile=9); [g.box("plain", x, .01, 0, .10, .02, 80, "#8a5a38") for x in np.arange(-36, 37, 6)]
    tube(g, [(-8.6, 1.15, 3.0), (-3, 1.05, 6.8), (1.6, .9, 8.0)], .16, "#dfe8f0", 9, 6, "gloss"); ell(g, (3.0, .95, 8.1), (1.5, .22, .85), "#dfe8f0", 16, 9, "gloss")
    tube(g, [(-1.5, 2.05, 4.2), (-2.0, 3.25, 5.3), (-2.3, 2.5, 5.75), (-2.4, 1.9, 5.7)], .035, "#fffaf0", 6, 6); wb(g, "plain", -2.42, .85, 5.72, 1.0, 1.1, .08, "#f4c23c", .02); wb(g, "plain", -2.42, 1.1, 5.77, .7, .6, .06, "#fffaf0", .01)
    for x, z, a in ((-10.5, -4, .3), (-11.6, -1.4, .9), (-10.8, -2.8, .1)): g.push(x, 1.7 if a == .1 else 0, z, a); wb(g, "plain", 0, 0, 0, 1.7, 1.7, 1.7, "#ffffff", .16, .0); g.pop()
    ell(g, (13, 3.4, -11), (4.4, 3.5, 4.4), "#f4c23c", 26, 14, "gloss"); tube(g, [(9.4, 3.4, -9), (7.2, 4.0, -7.6), (6.0, 6.2, -6.8)], .6, "#f4c23c", 12, 6, "gloss", r2=.35); lathe(g, (13, 6.7, -11), [(2.2, 0), (1.6, .5), (.4, .7), (.45, 1.1), (.7, 1.4), (.02, 1.75)], "#e8a83a", 24, "gloss"); [g.cyl("plain", (x, 0, z), (x, .5, z), 1.9, "#e0a860", 1.95, n=22) for x, z in ((-13, 8), (-10.6, 10.4))]; [ell(g, (x + .9 * math.cos(a), .62, z + .9 * math.sin(a)), .2, "#5a3420", 7, 5) for x, z in ((-13, 8), (-10.6, 10.4)) for a in np.arange(5) * 1.26]; return g
def hide(): # barrel lying open towards the sea, lid off: he looks out of the top
    g = Geo(); n = 18; r = lambda t: .62 + .14 * math.sin(PI * t); h = 1.25
    for k in range(8):
        u, v = k / 8, (k + 1) / 8
        for i in range(n):
            a, b = 2 * PI * i / n, 2 * PI * (i + 1) / n; f = lambda t, q, o=0: ((r(t) - o) * math.cos(q), h * t, (r(t) - o) * math.sin(q)); m = (math.cos((a + b) / 2), 0, math.sin((a + b) / 2)); c = lite(["#a8683c", "#b87848", "#985a32"][i % 3], .05 * (i % 2)); face(g, "wood", [f(u, a), f(u, b), f(v, b), f(v, a)], m, c); face(g, "wood", [f(u, a, .06), f(u, b, .06), f(v, b, .06), f(v, a, .06)], tuple(-q for q in m), "#5a3420")
    for t in (.10, .32, .68, .90): tube(g, [((r(t) + .012) * math.cos(a), h * t, (r(t) + .012) * math.sin(a)) for a in np.linspace(0, 2 * PI, 25)], .035, "#5a6274", 6, 1, cap=False)
    return g
def stall():
    g = Geo(); wb(g, "wood", 0, .0, 0, 3.2, 1.0, .8, "#c8904e", .03); [wb(g, "wood", x, .05, .41, .5, .88, .05, lite("#d8a868", .1 * (k % 2)), .012) for k, x in enumerate(np.arange(-1.35, 1.4, .54))]; wb(g, "wood", 0, 1.0, 0, 3.5, .08, 1.05, "#e8c088", .02); [g.cyl("wood", (x, 0, -.4), (x, 3.1, -.4), .07, "#8a5a38", n=8) for x in (-1.6, 1.6)]; [g.cyl("wood", (x, 0, .5), (x, 2.7, .5), .06, "#8a5a38", n=8) for x in (-1.6, 1.6)]
    for k in range(10): x = -1.8 + .36 * k; c = "#2a8ea0" if k % 2 else "#fff6e0"; q = [(x, 2.68, .95), (x + .36, 2.68, .95), (x + .36, 3.15, -.6), (x, 3.15, -.6)]; g.poly("plain", q, c, nv=(1, 3)); g.poly("plain", q[::-1], c); ell(g, (x + .18, 2.66, .95), (.18, .17, .02), c, 12, 7)
    return g
def box_(): # tin of sweets
    g = Geo(); g.cyl("plain", (0, 0, 0), (0, .42, 0), .34, "#fff2d6", n=26); [g.cyl("plain", (0, y, 0), (0, y + .05, 0), .35, "#f4c23c", n=26) for y in (0, .37)]; r = random.Random(3); [ell(g, (.24 * math.cos(a) * q, .44 + .05 * r.random(), .24 * math.sin(a) * q), .085, "#f0122c", 10, 7, "gloss") for a, q in ((r.uniform(0, 7), r.random() ** .5) for _ in range(12))]
    for k in range(9): a = k * .7; x, y, z = .20 * math.cos(a) * (k % 3) / 2, .53 + .02 * (k % 2), .20 * math.sin(a) * (k % 3) / 2; q = k * 1.3; [g.cyl("plain", (x + o * .06 * math.cos(q), y, z + o * .06 * math.sin(q)), (x + o * .17 * math.cos(q), y + .02, z + o * .17 * math.sin(q)), .012, "#fff0ee", .062, n=9) for o in (-1, 1)]
    return g
def mallet(): g = Geo(); g.cyl("wood", (0, 0, 0), (.95, .0, 0), .035, "#c8904e", .045, n=9); g.cyl("wood", (.95, -.26, 0), (.95, .26, 0), .15, "#e0b070", n=16); [g.cyl("plain", (.95, y, 0), (.95, y + .06, 0), .158, "#5a6274", n=16) for y in (-.24, .18)]; return g
def deep(): # what is under the water: only for the cutaway
    g = Geo(); r = random.Random(9); B = ["#1a5a78", "#236a86", "#2f7f96"]
    for k in range(3): z = -9 - 7 * k; g.poly("plain", [(-60, -14, z - 30), (60, -14, z - 30), (60, -.02, z - 30), (-60, -.02, z - 30)], ["#2c86a0", "#2c86a0", "#2c86a0"][k])
    grid(g, "gravel", [[(x, -5.2 + .35 * math.sin(x * .7) * math.cos(z * .5), z) for z in np.linspace(3, -40, 24)] for x in np.linspace(-40, 40, 50)], "#5aa0a0"); [ell(g, (r.uniform(-9, 9), -5.1, r.uniform(-11, -1.2)), (r.uniform(.3, 1.1), r.uniform(.3, .8), r.uniform(.3, .9)), ["#3a7488", "#4a8494", "#2f6478"][k % 3], 11, 7) for k in range(22)]
    for k in range(26): x, z = r.uniform(-8, 8), r.uniform(-9, -1.5); n = r.uniform(.8, 2.2); tube(g, [(x + .18 * math.sin(q * 2 + k), -5.2 + n * q / 4, z) for q in range(5)], .07, ["#3a9a78", "#58b088", "#2f8a80"][k % 3], 6, 3, r2=.015)
    return g
def cottage(g, x, z, w, h, c, k, ry=0):
    y0 = H(x, z) - .3; g.push(x, y0, z, ry); g.box("plain", 0, 0, 2.5, w, h, 5, c, skip="bt"); rc = ["#4f6f8c", "#c88a4a", "#5a8a8a", "#d8a052"][k % 4]; r = 2.0
    for s in (-1, 1): # gable towards the sea, roof slopes left and right
        q = [(s * (w / 2 + .35), h - .25, -.4), (s * (w / 2 + .35), h - .25, 5.3), (0, h + r, 5.3), (0, h + r, -.4)]; face(g, "shingle", q, (s, 1, 0), rc, nv=(6, 4), tile=1.6); face(g, "wood", q, (-s, -1, 0), "#8a5a38"); face(g, "plain", [(s * (w / 2 + .35), h - .42, -.42), (s * (w / 2 + .35), h - .22, -.42), (0, h + r + .05, -.42), (0, h + r - .18, -.42)], (0, 0, -1), "#fff6e0")
    face(g, "plain", [(-w / 2, h, 0), (w / 2, h, 0), (0, h + r - .15, 0), (0, h + r - .15, 0)], (0, 0, -1), c); wb(g, "stone", w * .28, h + .3, 3.2, .7, 2.1, .7, "#e0d0c0", .04)
    d = -1 if k % 2 else 1; wb(g, "wood", d * w * .22, 0, -.02, 1.15, 2.3, .14, "#fff6e0", .03); wb(g, "wood", d * w * .22, .05, -.08, .92, 2.1, .12, ["#2a8ea0", "#e8a83a", "#3f6fa0"][k % 3], .03); g.ball("plain", (d * w * .22 + .32, 1.1, -.17), .05, "#f4c83c", 7, 5); wb(g, "stone", d * w * .22, 0, -.45, 1.5, .18, .7, "#d8c8b8", .03)
    for u, y in ((-d * w * .24, 1.05), (0, h - .1)) + (((-d * w * .24, 3.0), (d * w * .24, 3.0)) if h > 4 else ()):
        ww = .7 if y > h - .5 else 1.0; wb(g, "wood", u, y - .1, 0, ww + .24, ww + .3, .12, "#fff6e0", .02); g.box("glasslit", u, y, -.07, ww, ww + .1, .05, "#ffd890"); g.box("plain", u, y, -.11, .05, ww + .1, .03, "#fff6e0"); g.box("plain", u, y + ww * .5, -.11, ww, .05, .03, "#fff6e0"); y < h - .5 and [wb(g, "wood", u + s * (ww / 2 + .30), y - .06, -.03, .32, ww + .2, .06, ["#2a8ea0", "#e8a83a", "#3f6fa0"][k % 3], .015) for s in (-1, 1)]
        if y < 2: wb(g, "wood", u, y - .3, -.18, ww + .2, .2, .26, "#8a5a38", .02); [g.ball("leaf", (u - ww / 2 + q * ww / 4, y - .04, -.2), .13, ["#5aa84a", "#ff9ac0", "#fff0a0"][q % 3], 7, 5) for q in range(5)]
    g.pop()
def land():
    g = Geo(); X = [-120, -80, -56, -42, -34, *np.arange(-28, 28.1, 1.6), 34, 42, 56, 80, 120]; Z = [-60, -34, -18, -10, -6, -3.5, -2, -1, -.4, 0, .4, .9, 1.5, 2.2, 3, 3.9, 4.8, 5.8, 6.8, 7.8, 9, 10.2, 11.6, 13, 15, 18, 23, 30, 45, 80]; n = 0
    for x0, x1 in zip(X, X[1:]):
        for z0, z1 in zip(Z, Z[1:]):
            m, q = (x0 + x1) / 2, (z0 + z1) / 2; wet = sm((1.5 - q) / 1.3); c = "#5a9aa0" if q < -1.4 else "#c89a68" if wet > .6 else "#e0b47c" if wet > .1 else ["#f4d29a", "#f0ca90", "#f6d8a4"][R.randrange(3)]; c = c if q < 12 else ["#9cb85a", "#8fae52", "#a8c064"][R.randrange(3)]; face(g, "leaf" if q > 12 else "gravel", [(x0, H(x0, z0), z0), (x0, H(x0, z1), z1), (x1, H(x1, z1), z1), (x1, H(x1, z0), z0)], (0, 1, 0), c, tile=3.5)
    # promenade wall with steps
    for k in range(34): x = -28 + k * 1.7; abs(x) > 1.6 and wb(g, "stone", x, .7, 11.6, 1.66, 1.05 + .05 * (k % 3), .6, lite(["#d8c0a0", "#c8b098", "#e0ccb0"][k % 3], .05), .06)
    [wb(g, "stone", 0, .75 + .13 * k, 10.9 + .34 * k, 2.9, .2, .5, "#e0ccb0", .03) for k in range(4)]
    for k, (x, z, w, h, c, a) in enumerate(((-23, 16.5, 5, 4.6, "#fff4e0", .18), (-16.2, 15.6, 4.6, 3.6, "#ffe2b0", .06), (-6.2, 15.2, 5.0, 4.8, "#fffaf0", 0), (6.4, 15.0, 4.8, 3.6, "#d8ecec", -.02), (12.6, 15.8, 5.2, 5.0, "#fff0d0", -.08), (19.6, 16.6, 4.8, 3.8, "#fffaf0", -.2), (-1, 25, 5.4, 4.6, "#ffe8c0", 0), (16, 27, 5.2, 5.2, "#fffaf0", 0), (-12, 29, 5.4, 5.0, "#d8ecec", 0), (25.5, 25, 5.2, 4.6, "#ffe2b0", -.2), (-24, 28, 5.2, 4.8, "#fffaf0", .1))): cottage(g, x, z, w, h, c, k, -a)
    y = H(-11, 20); g.push(-11.2, y - .3, 18.5); wb(g, "plain", 0, 0, 0, 3.6, 10.5, 3.6, "#fff0d8", .08); [wb(g, "stone", s * 1.75, 0, -1.75, .35, 10.6, .35, "#e0ccb0", .04) for s in (-1, 1)]; wb(g, "stone", 0, 7.9, 0, 4.0, .3, 4.0, "#e0ccb0", .05); wb(g, "stone", 0, 10.4, 0, 4.1, .35, 4.1, "#e0ccb0", .05); g.cyl("shingle", (0, 10.7, 0), (0, 14.2, 0), 2.8, "#4f6f8c", .1, n=4); wb(g, "plain", 0, 14.1, 0, .12, 1.4, .12, "#e8b83e", .02); wb(g, "plain", 0, 14.8, 0, .7, .12, .12, "#e8b83e", .02); wb(g, "wood", 0, 0, -1.85, 1.7, 3.1, .2, "#8a5a38", .04)
    g.box("plain", 0, 8.35, -1.80, 1.7, 1.9, .06, "#241a30"); g.cyl("bulb", (0, 6.1, -1.75), (0, 6.1, -1.88), 1.15, "#fff6e0", n=30); tube(g, [(1.17 * math.cos(a), 6.1 + 1.17 * math.sin(a), -1.85) for a in np.linspace(0, 2 * PI, 25)], .09, "#e8b83e", 7, 1, cap=False); [g.box("plain", .92 * math.sin(a), 6.04 + .92 * math.cos(a), -1.90, .09, .13, .03, "#1c1626") for a in np.arange(12) * PI / 6]; g.box("plain", 0, 6.08, -1.93, .12, .82, .03, "#1c1626"); g.box("plain", .02, 6.08, -1.95, .16, .58, .03, "#1c1626"); g.pop()
    # wooden pier on the right
    for k in range(34): z = 7.5 - .62 * k; wb(g, "wood", 9.6, .92, z, 2.7, .12, .58, ["#b98a58", "#a87a4c", "#c89a68"][k % 3], .02)
    for k in range(7): [g.cyl("wood", (9.6 + s * 1.3, -4.5, 6 - 3.2 * k), (9.6 + s * 1.3, 1.65, 6 - 3.2 * k), .15, "#7a5238", n=9) for s in (-1, 1)]
    for s in (-1, 1): [tube(g, [(9.6 + s * 1.3, 1.5, 6 - 3.2 * k), (9.6 + s * 1.3, 1.2, 4.4 - 3.2 * k), (9.6 + s * 1.3, 1.5, 2.8 - 3.2 * k)], .04, "#e8d0a0", 6, 4) for k in range(6)]
    lampost(g, 8.6, -12.6, 3.6); lampost(g, -3.4, 12.4, 4.4); lampost(g, 3.4, 12.4, 4.4); lampost(g, -19.6, 12.4, 4.4); lampost(g, 16, 12.4, 4.4)
    # beach life
    for x, z, s, c in ((-5.4, 7.2, .8, "#c8904e"), (-6.2, 6.6, .7, "#d8a868"), (-5.7, 7.1, .5, "#c8904e"), (5.6, 7.6, .8, "#d8a868"), (6.4, 8.2, .7, "#c8904e")): crate(g, x, H(x, z) + (.78 if s == .5 else -.03), z, s, c)
    barrel(g, 6.0, H(6, 6.9) - .03, 6.6, 1.0); barrel(g, -6.9, H(-7, 7.4) - .03, 7.6, 1.05)
    for x in (-13.5, -9.6): [g.cyl("wood", (x, .3, 6.8 + q), (x, 3.0, 6.8 + q * .1), .06, "#8a5a38", n=6) for q in (-.8, .8)]
    g.cyl("wood", (-13.8, 2.95, 6.8), (-9.3, 2.95, 6.8), .05, "#8a5a38", n=6); sag = lambda u: .28 * math.sin(PI * u * 3) ** 2
    for i in range(27): u = i / 26; x = -13.4 + 3.7 * u; g.cyl("plain", (x, 2.95, 6.8), (x, 1.15 + sag(u), 6.75), .012, "#4a8a9a", n=3)
    for j in range(9): tube(g, [(-13.4 + 3.7 * u, 2.95 - (1.8 - sag(u)) * (j + 1) / 9, 6.78) for u in np.linspace(0, 1, 13)], .012, "#4a8a9a", 3, 1)
    for k in range(5): x = -4.2 - .12 * k; tube(g, [(3.6 + (.42 - .05 * k) * math.cos(a), H(3.6, 8.3) + .06 + .08 * k, 8.3 + (.42 - .05 * k) * math.sin(a)) for a in np.linspace(0, 2 * PI, 17)], .045, "#e8d0a0", 6, 1, cap=False)
    tube(g, [(-7.8, H(-7.8, 3.5) + .1, 3.5), (-7.2, H(-7, 3.5) + 1.3, 3.7)], .09, "#5a6274", 8, 3); tube(g, [(-8.5, .95, 3.2), (-7.9, .42, 3.4), (-7.0, .75, 3.9)], .09, "#5a6274", 8, 5, r2=.03); g.cyl("plain", (-7.6, 1.5, 3.25), (-7.0, 1.42, 4.1), .06, "#5a6274", n=7)
    for k in range(150): x, z = R.uniform(-22, 22), R.uniform(.3, 10.6); abs(x) + abs(z - 4) < 2.6 or g.ball("stone", (x, H(x, z) + .01, z), R.uniform(.03, .13), ["#c8b49c", "#a8a0a8", "#fff0dc", "#e8c8b0"][k % 4], 7, 5, .6, .4, k)
    for k in range(16): x, z = R.uniform(-9, 9), R.uniform(.8, 6); y = H(x, z) + .03; abs(x) < 1.8 or ([tube(g, [(x, y, z), (x + .15 * math.cos(a), y, z + .15 * math.sin(a))], .035, "#f4a04a", 6, 2, r2=.012) for a in np.arange(5) * 1.257 + k] if k % 3 == 0 else ell(g, (x, y, z), (.09, .04, .075), "#fff0e4", 9, 6))
    for k in range(80): x, z = R.uniform(-26, 26), R.uniform(9.4, 11.2); abs(x) > 2 and [g.cyl("plain", (x, H(x, z), z), (x + .22 * math.cos(a), H(x, z) + R.uniform(.35, .7), z + .22 * math.sin(a)), .025, ["#8fae52", "#a8c064", "#c8c86a"][k % 3], .003, n=3, cap=False) for a in np.arange(6) * 1.05]
    # headlands, hills, island
    for x, z, r, q, c in ((-46, 6, 13, .8, "#8a9a62"), (-56, -10, 12, .7, "#7f9468"), (-38, 22, 14, .8, "#8fae62"), (46, 8, 14, .8, "#8a9a62"), (58, -8, 11, .8, "#7f9468"), (38, 26, 15, .8, "#8fae62"), (0, 58, 26, .55, "#86a868"), (-30, 60, 26, .7, "#7a9c70"), (32, 62, 27, .7, "#7a9c70"), (-70, 40, 30, .8, "#6f9080"), (72, 40, 30, .8, "#6f9080")): g.ball("leaf", (x, -1.5, z), r, c, 20, 12, q, .10, int(x + z) % 97)
    for k in range(60): s = R.choice([-1, 1]); a = R.uniform(-2.6, .3); cx, cz, r = R.choice([(46, 6, 13), (57, -9, 12)]); g.ball("stone", (s * (cx - r * .92 * math.cos(a * .8)), R.uniform(-.8, 1.6), cz + r * .95 * math.sin(a)), R.uniform(1.0, 2.6), ["#b89a88", "#a88c84", "#c8ac94"][k % 3], 8, 6, .9, .35, k)
    g.push(52, 7.5, -8); [g.cyl("plaster", (0, k * 2, 0), (0, k * 2 + 2, 0), 1.7 - .13 * k, "#fffaf0" if k % 2 else "#2a8ea0", 1.57 - .13 * k, n=18) for k in range(5)]; g.cyl("bulb", (0, 10.2, 0), (0, 11.6, 0), .8, "#fff0c0", n=12); g.cyl("plain", (0, 10, 0), (0, 10.2, 0), 1.4, "#3a3448", n=16); g.cyl("plain", (0, 11.6, 0), (0, 12.8, 0), 1.1, "#e8a83a", .1, n=14); g.pop()
    import os; s = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "letter.py")).read(); i = s.index("def tree("); ns = dict(globals()); exec(s[i:s.index("\ndef ", i + 5)], ns); [ns["tree"](g, x, z, q, H(x, z), ("#5f9a4e", "#86b554", "#4c8a5c"), 6) for x, z, q in ((-28, 14, 1.4), (-19.8, 21, 1.5), (2.4, 20, 1.5), (9.8, 21, 1.4), (23.6, 15, 1.4), (-6, 32, 1.8), (8, 33, 1.9), (28, 18, 1.6), (-31, 20, 1.7))]
    return g
M = dict(land=land, boat=lambda: boatx(False), cut=lambda: boatx(True), candy=candy, ends=ends, wrap=wrap, ship=ship, chest=chest, tub=tub, foam=foam, lock=lock, chain=chain, post=post, key=key, cup=cup, hide=hide, stall=stall, box=box_, mallet=mallet, deep=deep)
if __name__ == "__main__":
    for n in sys.argv[1:] or M: R.seed(5); A = M[n]().arrays(); bake(A, 14 if n in ("land", "ship", "cup") else 22, 1.6 if n in ("land", "ship") else .5, .35 if n in ("candy", "ends", "wrap", "foam", "deep") else .72, skip=("bulb",)); save(A, "pl_" + n + ".bin")
