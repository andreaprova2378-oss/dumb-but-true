"""Santa's reindeer and sleigh (25/12), nose to +z, feet at y 0. Reindeer in pieces, joint of each piece at 0,0,0: see paper/sleigh.js. python3 deer.py [name...]"""
import sys; from smooth import *; from kitp import wb
FUR, FUR2, CRM, HOOF, ANT, ANT2, RED, GOLD, GOLD2, K = "#b87848", "#8e5632", "#f6e2c0", "#33242c", "#ffe6b8", "#d8aa6a", "#d8262a", "#ffc93c", "#e09a20", "#241820"
def bell(g, x, y, z, r=.05): ell(g, (x, y, z), r, GOLD, 12, 9); g.cyl("plain", (x, y - r * .15, z), (x, y + r * .02, z), r * 1.06, GOLD2, n=12); g.ball("plain", (x, y - r * .8, z), r * .28, K, 6, 5)
def body():
    g = Geo(); sl(g, [(0, 1.10, -.66, .10, .12), (0, 1.12, -.56, .235, .25), (0, 1.10, -.32, .275, .285), (0, 1.06, .0, .265, .285), (0, 1.08, .30, .275, .315), (0, 1.16, .50, .215, .27), (0, 1.25, .60, .13, .17)], FUR, 20, 5, belly=(CRM, .30))
    for s in (-1, 1): ell(g, (s * .15, 1.02, -.42), (.155, .27, .22), FUR, 14, 9); ell(g, (s * .16, 1.02, .36), (.135, .25, .17), FUR, 14, 9)
    sl(g, [(0, 1.20, -.62, .045, .05, CRM), (0, 1.27, -.74, .075, .065, CRM), (0, 1.36, -.80, .02, .02, "#ffffff")], CRM, 10) # tail, up
    for row, (y, R0, n, L) in enumerate(((.98, .17, 6, .22), (1.10, .16, 5, .26))):
        for k in range(n): a = (k - (n - 1) / 2) * (1.9 / n); b = L * (1 - .25 * abs(a)) * (1 + .12 * math.sin(k * 4 + row)); sl(g, [(R0 * 1.0 * math.sin(a), y + .06, .47 + .10 * math.cos(a), .075, .06), (R0 * 1.16 * math.sin(a), y - b * .45, .52 + .10 * math.cos(a), .065, .045), (R0 * 1.02 * math.sin(a + .1), y - b, .55 + .09 * math.cos(a), .004, .004)], CRM, 9, 4)
    return g
def harness():
    g = Geo()
    def hoop(z, rx, ry, cy, w, c, n=28, tilt=0, r=.0):
        P = lambda q, e, o: (math.cos(q) * (rx + o), cy + math.sin(q) * (ry + o), z + e + tilt * math.sin(q)); Q = np.linspace(0, 2 * PI, n + 1); grid(g, "plain", [[P(q, e, o) for q in Q] for e, o in ((-w, -.012), (-w, .022), (-w * .5, .03), (w * .5, .03), (w, .022), (w, -.012))], c, ctr=[(0, cy, z)] * 6, wrap=True)
    hoop(.02, .278, .292, 1.065, .055, RED); hoop(.02, .284, .298, 1.065, .012, GOLD); hoop(.47, .262, .315, 1.13, .05, RED, tilt=-.10); hoop(.47, .270, .323, 1.13, .012, GOLD, tilt=-.10)
    for s in (-1, 1): tube(g, [(s * .285, 1.10, .46), (s * .302, 1.08, .2), (s * .306, 1.06, 0), (s * .312, 1.05, -.3), (s * .30, 1.04, -.62)], .022, RED, 8, 3); g.cyl("plain", (s * .30, 1.06, .02), (s * .328, 1.06, .02), .062, GOLD, n=16); g.cyl("plain", (s * .328, 1.06, .02), (s * .334, 1.06, .02), .03, RED, n=12)
    # a blanket with golden border and the bells
    P = lambda q, z, o: (math.sin(q) * (.292 + o), 1.065 + math.cos(q) * (.302 + o), z); Q = np.linspace(-1.35, 1.35, 21)
    for z0, z1, o, c in ((-.40, -.04, .012, GOLD), (-.365, -.075, .022, RED)): q0 = 1 if c == GOLD else .93; grid(g, "plain", [[P(q * q0, z, o - (.03 if e else 0)) for q in Q] for z, e in ((z0, 1), (z0, 0), ((z0 + z1) / 2, 0), (z1, 0), (z1, 1))], c, ctr=[(0, 1.0, z0 + (z1 - z0) * i / 4) for i in range(5)])
    for q in np.linspace(-1.2, 1.2, 7): p = P(q, -.22, .05); ell(g, p, .028, "#fff6e0", 8, 6)
    for a in np.linspace(-1.15, 1.15, 7): bell(g, .285 * math.sin(a), 1.13 - .36 * math.cos(a), .575 - .04 * abs(a) + .05 * math.cos(a), .055)
    g.cyl("plain", (0, 1.36, .02), (0, 1.50, .02), .015, GOLD, n=8); bell(g, 0, 1.55, .02, .06); return g
def leg(P, hoof=False):
    g = Geo(); sl(g, P, FUR, 12, 4)
    if hoof: x, y, z = P[-1][:3]; [sl(g, [(s * .030, y + .03, z + .0, .036, .05, HOOF), (s * .034, y - .035, z + .018, .040, .066, HOOF), (s * .036, y - .085, z + .032, .044, .080, HOOF)], HOOF, 10, 3, pw=.85) for s in (-1, 1)]; sl(g, [(0, y + .10, z - .01, .055, .06, CRM), (0, y + .015, z + .0, .068, .072, CRM)], CRM, 12, 3)
    return g
# joints: front shoulder (±.15, 1.02, .38), knee .46 below; back hip (±.16, 1.04, -.42), hock .44 below and .10 behind
def fu(): return leg([(0, .03, 0, .10, .13), (0, -.15, .01, .088, .11), (0, -.32, .0, .066, .075), (0, -.46, 0, .056, .06)])
def fl(): return leg([(0, 0, 0, .056, .06), (0, -.10, 0, .046, .05, FUR2), (0, -.28, .0, .040, .044, FUR2), (0, -.46, 0, .044, .048, FUR2)], True)
def hu(): return leg([(0, .04, 0, .12, .17), (0, -.14, .03, .108, .15), (0, -.30, -.03, .072, .09), (0, -.44, -.10, .054, .062)])
def hl(): return leg([(0, 0, 0, .056, .066), (0, -.10, .01, .046, .052, FUR2), (0, -.30, .03, .040, .046, FUR2), (0, -.50, .05, .044, .048, FUR2)], True)
def antler(g, s, c=ANT, k=1.0, bend=0, lights=False):
    f = lambda x, y, z: (s * x * k, .42 + y * k, z * k - .05); M = [f(.075, 0, 0), f(.13, .12, -.07), f(.27, .28, -.13), f(.36, .50, -.09), f(.34 - bend, .74 - bend, .03)]; T = lambda P, r, r2: tube(g, P, r, c, 9, 5, r2=r2)
    T(M, .038, .014); T([M[1], f(.12, .20, .10), f(.10, .30, .24)], .026, .010); T([f(.23, .235, -.12), f(.40, .32, -.16), f(.50, .46, -.13)], .026, .010); T([M[2], f(.24, .44, -.03), f(.19, .60, .04)], .025, .009); T([M[3], f(.47, .62, -.08), f(.53, .74, -.02)], .022, .009); ell(g, f(.075, .0, 0), .05, ANT2, 10, 7)
    if lights: cols = ["#ff4a3c", "#ffd23c", "#4ade6a", "#4ab8ff", "#ff6ad0"]; Q = cr(M, 5); W = [Q[i] + .055 * np.array([math.cos(i * 1.5), .2 * math.sin(i), math.sin(i * 1.5)]) for i in range(2, len(Q))]; tube(g, W, .009, "#1f5a34", 6, 2); [ell(g, W[i], (.038, .048, .038), cols[i // 3 % 5], 9, 7, m="glow") for i in range(0, len(W), 3)]
def face(g, fur, lid, small=False):
    # neck from the joint (0,0,0) on the chest, then skull and muzzle
    sl(g, [(0, -.16, -.12, .15, .20), (0, -.02, .0, .155, .20), (0, .14, .08, .125, .165), (0, .28, .12, .105, .13), (0, .36, .13, .09, .10)], fur, 16, 4, belly=(CRM, .33))
    sl(g, [(0, .37, -.04, .06, .07), (0, .375, .03, .135, .125), (0, .36, .13, .152, .142), (0, .325, .24, .122, .118), (0, .285, .35, .102, .092, CRM), (0, .26, .45, .108, .094, CRM), (0, .25, .505, .082, .070, CRM)], fur, 18, 5)
    ell(g, (0, .318, .515), (.066, .048, .046), K, 14, 9); [ell(g, (s * .030, .315, .556), (.012, .010, .007), "#7a5a68", 6, 5) for s in (-1, 1)]; ell(g, (-.02, .342, .546), (.018, .009, .010), "#ffffff", 8, 5)
    sl(g, [(0, .47, .0, .05, .035, fur), (0, .52, .06, .06, .04, fur), (0, .50, .13, .012, .012, fur)], fur, 9, 3) # tuft
    for s in (-1, 1):
        sl(g, [(s * .13, .40, -.01, .035, .028), (s * .22, .43, -.02, .072, .035), (s * .31, .42, -.02, .062, .028), (s * .385, .385, -.01, .006, .006)], fur, 10, 4, up=(0, 0, 1)); sl(g, [(s * .175, .415, .018, .018, .014, "#f0a8a0"), (s * .24, .425, .022, .042, .014, "#f0a8a0"), (s * .335, .405, .016, .004, .004, "#f0a8a0")], "#f0a8a0", 8, 3, up=(0, 0, 1))
def eyes(g, lid, squint=0):
    for s in (-1, 1):
        c = np.array([s * .088, .425, .175]); r = .068; ell(g, c, r, "#fffdf6", 14, 10); d = np.array([s * .30 - squint * s * .55, .02, 1.]); d /= np.linalg.norm(d); p = c + d * r * .74 + np.array([0, -.012, 0]); ell(g, p, r * .50, K, 12, 8); ell(g, p + d * r * .44 + np.array([-.010, .006, 0]), .0115, "#ffffff", 8, 6)
        V = [[(c[0] + (r + .017) * math.sin(PI * t) * math.cos(q), c[1] + (r + .010) * (math.cos(PI * t) + math.sin(PI * t) * math.sin(q) * .16), c[2] - (r + .017) * math.sin(PI * t) * math.sin(q)) for q in np.linspace(0, 2 * PI, 17)] for t in np.linspace(0, .43, 7)]; grid(g, "plain", V, lid, ctr=[c] * 7, wrap=True) # heavy lid
        tube(g, [c + (-.055 * s, .098, .02), c + (0, .112, .035), c + (.055 * s, .090, .02)], .016, FUR2, 7, 3)
def head(): g = Geo(); face(g, FUR, FUR2); eyes(g, FUR2); [antler(g, s) for s in (-1, 1)]; return g
def headx(): # the odd one: one antler snapped, the other wrapped in Christmas lights, a gold tooth in the smile
    g = Geo(); face(g, FUR, FUR2); eyes(g, FUR2, .9); antler(g, 1, lights=True, k=1.12); f = lambda x, y, z: (-x, .42 + y, z - .05); tube(g, [f(.075, 0, 0), f(.12, .10, -.05), f(.18, .19, -.09)], .04, ANT, 9, 4, r2=.034); ell(g, f(.18, .195, -.09), (.034, .012, .034), "#fff6dc", 9, 5); ell(g, f(.075, 0, 0), .05, ANT2, 10, 7); wb(g, "plain", -.125, .505, -.105, .11, .035, .012, "#fff0e0", .004); wb(g, "plain", -.125, .490, -.10, .035, .07, .014, "#fff0e0", .004); return g
def _m(g, w, y, drop): # mouth line round the muzzle
    return [(s * w, y + drop * abs(s) ** 1.6, .50 - .11 * s * s * 1.1) for s in np.linspace(-1, 1, 9)]
def calm(): g = Geo(); tube(g, _m(g, .098, .212, .02), .0085, K, 6, 3); return g
def smile(gold=False): # wide open grin with big teeth
    g = Geo(); U = np.linspace(-1, 1, 17); f = lambda s, v, o: (s * (.108 + o), .212 + .058 * abs(s) ** 1.7 - v * .072 * (1 - abs(s) ** 4), .522 + o - .088 * s * s); grid(g, "plain", [[f(s, v, 0) for s in U] for v in (-.12, .5, 1.12)], K, ctr=[(0, .2, .2)] * 3)
    for k in range(8): s0, s1 = -1 + k / 4 + .022, -1 + (k + 1) / 4 - .022; c = GOLD if gold and k == 4 else "#fffdf4"; [grid(g, "plain", [[f(s, v, .008) for s in np.linspace(s0, s1, 4)] for v in q], c, ctr=[(0, .2, .2)] * 2) for q in ((.02, .47), (.53, .98))]
    return g
def smilex(): return smile(True)
def scarf():
    g = Geo(); Q = np.linspace(0, 2 * PI, 25); G = "#2f9a5a"
    for j, (y, r) in enumerate(((.05, .170), (.135, .152))): tube(g, [(r * math.cos(q), y - .055 * math.sin(q) + .012 * math.sin(5 * q), .045 + .035 * j + r * 1.22 * math.sin(q)) for q in np.linspace(0, 2 * PI, 17)], .058, G if j else "#f6f0dc", 9, 3, cap=False)
    sl(g, [(.09, .02, .27, .06, .05), (.13, -.12, .33, .075, .035), (.16, -.34, .32, .08, .03)], G, 10, 4, up=(0, 0, 1)); [ell(g, (.16 + .032 * k, -.40, .32), (.014, .06, .014), "#f6f0dc", 6, 5) for k in (-2, -1, 0, 1, 2)]; return g
# ---------------------------------------------------------------- sleigh: nose +z, runners on y 0, seat at (0, .98, -.35)
def prof(s): # s 0 back .. 1 front: z, y bottom, y top, half width bottom, half width top
    Z = cr([[-1.62, .74, 2.02, .60, .86], [-1.40, .56, 1.95, .66, .92], [-1.0, .46, 1.62, .70, .94], [-.45, .42, 1.22, .72, .93], [.15, .42, 1.02, .71, .90], [.70, .46, 1.12, .66, .86], [1.12, .60, 1.42, .56, .76], [1.38, .84, 1.72, .46, .64]], 5); x = s * (len(Z) - 1); i = min(int(x), len(Z) - 2); return Z[i] + (Z[i + 1] - Z[i]) * (x - i)
def side(s, v, o=0): # v -1 .. 1 across the hull (left rim .. bottom .. right rim)
    z, y0, y1, w0, w1 = prof(s); a = abs(v); q = max(0, (a - .42) / .58); x = w0 * min(1, a / .42) if a < .42 else w0 + (w1 - w0) * q + .10 * math.sin(q * PI); y = y0 + (.0 if a < .30 else .05 * ((min(a, .42) - .30) / .12) ** 2) if a < .42 else y0 + .05 + (y1 - y0 - .05) * q; return (math.copysign(x + o, v) if a > .02 else 0, y - (o if a < .42 else 0), z)
def sleigh():
    g = Geo(); S = np.linspace(0, 1, 34); VV = np.concatenate([np.linspace(-1, -.42, 9), np.linspace(-.36, .36, 7), np.linspace(.42, 1, 9)]); c = [(0, prof(s)[1] + .3, prof(s)[0]) for s in S]; R1, R2 = srgb("#d81e26"), srgb("#a01424")
    C = np.array([[R2 + (R1 - R2) * min(1, max(0, (abs(v) - .3) / .5)) for v in VV] for s in S]); grid(g, "gloss", [[side(s, v) for v in VV] for s in S], C, ctr=c)
    g2 = [[side(s, v, -.05) for v in VV] for s in S]; n0 = Geo(); grid(g, "plain", g2, "#7c1a30", ctr=[(0, 1, a[2]) for a in c]); g.m["plain"]["i"][-1] = g.m["plain"]["i"][-1][:, ::-1]; g.m["plain"]["n"][-1] = -g.m["plain"]["n"][-1]
    for e, s in ((-1, 0), (1, 1)): # back panel and dash: every row joins the two sides of the hull, then an arch on top
        z, y0, y1, w0, w1 = prof(s); X = np.linspace(-1, 1, 17); hi = lambda x: y1 + (.26 if e < 0 else .14) * (1 - x * x); pts = []
        for v in np.linspace(.02, 1, 13): q = side(s, v); h = (q[1] - y0) / (y1 - y0); pts.append([(x * q[0], q[1], z + e * .12 * math.sin(min(1, h) * PI * .8) * (1 - x * x)) for x in X])
        for q in (.35, .7, 1): pts.append([(x * w1, y1 + (hi(x) - y1) * q, z + e * .07 * (1 - q) * (1 - x * x)) for x in X])
        grid(g, "gloss", pts, "#d81e26", ctr=[(0, 1, 0)] * 16); grid(g, "plain", [[(a, b, d - e * .05) for a, b, d in r] for r in pts], "#7c1a30", ctr=[(0, 1, e * 5)] * 16)
        tube(g, [(x * w1, hi(x), z) for x in np.linspace(-1, 1, 11)], .050, GOLD, 10, 3)
        tube(g, [side(s, v, .012) for v in np.linspace(-1, 1, 25)], .034, GOLD, 9, 3)
    for s in (-1, 1):
        rim = [side(q, s) for q in np.linspace(0, 1, 14)]; z, y0, y1, w0, w1 = prof(1); x = s * w1; curl = [(x, y1 + .10 * k ** .5 * 0 + .20 * math.sin(k * .85) + .02, z + .20 * (1 - math.cos(k * .85)) * (1 - .10 * k) + .02) for k in range(1, 6)]
        tube(g, rim, .052, GOLD, 10, 3); bz, _, by, _, bw = prof(0)
        spir = lambda cx, cy, cz, r, a0, a1, n, d=1: [(cx, cy + r * (1 - .72 * k / n) * math.sin(a0 + (a1 - a0) * k / n), cz + d * r * (1 - .72 * k / n) * math.cos(a0 + (a1 - a0) * k / n)) for k in range(n + 1)]
        tube(g, spir(x, y1 + .04, z + .19, .19, PI, -1.6 * PI, 14), .046, GOLD, 9, 3, r2=.022); ell(g, (x, y1 + .04, z + .19), .055, GOLD, 10, 7)
        tube(g, spir(s * bw, by - .0, bz - .20, .20, 0, 2.7 * PI, 14), .048, GOLD, 9, 3, r2=.022); ell(g, (s * bw, by, bz - .20), .055, GOLD, 10, 7)
        # golden scrolls lying on the side
        def on(q, v, o=.018): return side(q, s * v, o)
        lo_ = [on(q, .50, .012) for q in np.linspace(.03, .97, 12)]; tube(g, lo_, .020, GOLD, 7, 3)
        for q0, v0, r, d in ((.17, .74, .20, 1), (.36, .72, .15, -1), (.80, .74, .15, -1), (.63, .75, .12, 1)): tube(g, [on(q0 + d * r * .30 * (1 - .75 * t / 12) * math.cos(t * .62), v0 + r * .95 * (1 - .75 * t / 12) * math.sin(t * .62)) for t in range(13)], .026, GOLD, 7, 2, r2=.012)
        p = on(.50, .75, .02); [ell(g, (p[0], p[1] + .085 * math.sin(a), p[2] + .085 * math.cos(a)), (.02, .045, .045), "#fff6e0", 8, 6) for a in np.arange(5) * 2 * PI / 5]; ell(g, p, (.03, .05, .05), GOLD, 10, 7)
        # runner: long, curled up in front, three carved struts
        rx = s * .80; tube(g, [(rx, .10, -1.95), (rx, .055, -1.70), (rx, .05, -1.0), (rx, .05, 0), (rx, .05, .9), (rx, .10, 1.45), (rx, .30, 1.90), (rx, .62, 2.12), (rx, .92, 2.02), (rx, 1.02, 1.80), (rx, .92, 1.62), (rx, .78, 1.66), (rx, .76, 1.78)], .055, GOLD, 10, 5, r2=.032); ell(g, (rx, .82, 1.76), .06, GOLD, 10, 7)
        for z0, z1 in ((-1.25, -1.0), (-.25, -.25), (.75, .60)): tube(g, [(rx, .06, z0 - .14), (rx - s * .02, .25, z0 - .03), (rx - s * .13, .47, z1)], .034, GOLD2, 8, 4); tube(g, [(rx, .06, z0 + .14), (rx - s * .02, .25, z0 + .03), (rx - s * .13, .47, z1)], .034, GOLD2, 8, 4); ell(g, (rx - s * .01, .25, z0), .055, GOLD, 9, 7)
        # lantern on a swan neck
        lx, ly, lz = s * 1.02, 1.62, 1.02; tube(g, [side(.80, s, .02), (s * .98, 1.60, .98), (s * 1.02, 1.86, 1.02), (lx, 1.98, lz + .10), (lx, 1.92, lz + .20)], .024, GOLD, 8, 4); lz += .20
        g.cyl("plain", (lx, ly - .06, lz), (lx, ly - .02, lz), .13, GOLD, n=6); g.cyl("glow", (lx, ly - .02, lz), (lx, ly + .20, lz), .092, "#ffd87a", .105, n=6); [g.cyl("plain", (lx + .108 * math.cos(a), ly - .04, lz + .108 * math.sin(a)), (lx + .12 * math.cos(a), ly + .21, lz + .12 * math.sin(a)), .012, GOLD2, n=5) for a in np.arange(6) * PI / 3]; g.cyl("plain", (lx, ly + .20, lz), (lx, ly + .31, lz), .155, GOLD, .03, n=6); g.ball("plain", (lx, ly + .32, lz), .028, GOLD, 8, 6)
    # tufted green bench
    GR = "#1f7a4c"; sl(g, [(-.70, .88, -.02, .30, .12), (0, .90, -.02, .31, .13), (.70, .88, -.02, .30, .12)], GR, 16, 5, up=(0, 1, 0), pw=.7); B = [[(x * .68, .92 + .70 * q, -.36 - .20 * q + .035 * math.sin(q * 3 * PI) * math.cos(x * 4 * PI)) for x in np.linspace(-1, 1, 33)] for q in np.linspace(0, 1, 13)]; grid(g, "plain", B, GR, ctr=[(0, 1.3, -3)] * 13); grid(g, "plain", [[(a, b, c - .10) for a, b, c in r] for r in B], "#5a2434", ctr=[(0, 1.3, 3)] * 13); tube(g, [(x * .70, 1.64 + .06 * (1 - x * x), -.60) for x in (-1, -.5, 0, .5, 1)], .045, GOLD, 9, 4); [g.ball("plain", (x, y, -.335 - .20 * (y - .92) / .7), .022, GOLD, 7, 5) for x in (-.34, 0, .34) for y in (1.16, 1.39)]
    for v in (-.68, -.34, 0, .34, .68): bell(g, v, 1.60 + .10 * (1 - v * v) - .03, 1.46, .05)
    return g
def gift(g, x, y, z, w, h, d, c, r, ry=0, rx=0):
    g.push(x, y, z, ry); wb(g, "plain", 0, 0, 0, w, h, d, c, .02, .25); wb(g, "plain", 0, -.004, 0, w * .20, h + .012, d + .012, r, .006, .2); wb(g, "plain", 0, -.004, 0, w + .012, h + .012, d * .20, r, .006, .2)
    for s in (-1, 1): tube(g, [(0, h + .01, 0), (s * .10, h + .10, 0), (s * .16, h + .07, 0), (s * .10, h + .02, 0), (0, h + .012, 0)], .022, r, 7, 4)
    ell(g, (0, h + .025, 0), .032, r, 8, 6); g.pop()
def bear(g, x, y, z, k=1.0):
    B, C = "#c8864a", "#f6dcb0"; ell(g, (x, y, z), .15 * k, B); [ell(g, (x + s * .11 * k, y + .125 * k, z), .055 * k, B, 10, 7) for s in (-1, 1)]; [ell(g, (x + s * .11 * k, y + .125 * k, z + .03 * k), .033 * k, C, 8, 6) for s in (-1, 1)]; ell(g, (x, y - .04 * k, z + .115 * k), (.075 * k, .055 * k, .06 * k), C, 10, 7); ell(g, (x, y - .018 * k, z + .172 * k), .022 * k, K, 8, 6); [ell(g, (x + s * .055 * k, y + .035 * k, z + .135 * k), .019 * k, K, 8, 6) for s in (-1, 1)]
def sack(): # stands at 0; put at (0, .55, -1.05) in the sleigh
    g = Geo(); C, D = "#b4622e", "#8a4422"; L = [(0, .04, 0, .50, .40), (0, .20, 0, .66, .48), (0, .55, 0, .74, .52), (0, .95, 0, .68, .48), (0, 1.22, 0, .50, .37), (0, 1.36, 0, .42, .31), (0, 1.50, .0, .54, .40)]; R = cr(L, 5); n = 40; q = np.linspace(0, 2 * PI, n + 1); f = lambda r, a: 1 + (.030 * math.cos(9 * a + r[1] * 2) + .018 * math.cos(5 * a - 3 * r[1])) * (1 if r[1] > .1 else 0)
    P = [[(r[0] + r[3] * f(r, a) * math.cos(a), r[1], r[2] - r[4] * f(r, a) * math.sin(a)) for a in q] for r in R]; grid(g, "plain", P, np.array([[srgb(C) * (1 + .10 * math.cos(9 * a + r[1] * 2)) for a in q] for r in R]).clip(0, 1), ctr=[r[:3] for r in R], wrap=True); I = [[(p[0] * k, 1.50 - d, p[2] * k) for p in P[-1]] for k, d in ((1, 0), (.9, .10), (.05, .16))]; grid(g, "plain", I, D, ctr=[(0, 9, 0)] * 3, wrap=True); g.m["plain"]["n"][-1] = np.tile([0, 1., 0], (len(g.m["plain"]["p"][-1]), 1))
    tube(g, [(.45 * math.cos(a), 1.355, .335 * math.sin(a)) for a in np.linspace(0, 2 * PI, 17)], .035, GOLD, 9, 3, cap=False); tube(g, [(.05, 1.35, .34), (.10, 1.18, .42), (.08, 1.02, .50)], .026, GOLD, 7, 4); ell(g, (.08, .98, .51), (.045, .06, .045), GOLD, 9, 7); tube(g, [(-.05, 1.35, .34), (-.12, 1.22, .42), (-.16, 1.10, .48)], .026, GOLD, 7, 4); ell(g, (-.16, 1.06, .49), (.045, .06, .045), GOLD, 9, 7)
    wb(g, "plain", .34, .55, .455, .30, .32, .03, "#8a4422", .01, .2) # a patch
    gift(g, -.22, 1.36, .02, .44, .42, .40, "#3aa0e0", "#fff6e0", .3); gift(g, .24, 1.38, .06, .36, .30, .36, "#f4c83c", "#d8262a", -.4); gift(g, .02, 1.40, -.20, .40, .62, .30, "#2f9a5a", "#ffd23c", .1); bear(g, .02, 1.70, .20, 1.15); gift(g, .24, 1.68, -.04, .26, .24, .26, "#e86aa8", "#ffffff", .5)
    for k in range(10): t0, t1 = k / 10, (k + 1) / 10; pth = lambda t: (-.42 - .02 * t, 1.45 + .62 * min(t / .7, 1) + (.10 * math.sin((t - .7) / .3 * PI) if t > .7 else 0), .12 + (.11 * (1 - math.cos((t - .7) / .3 * PI)) if t > .7 else 0)); tube(g, [pth(t0), pth((t0 + t1) / 2), pth(t1)], .038, "#fffdf6" if k % 2 else "#d8262a", 9, 3)
    return g
def sacke(): # the same sack, empty: a sad flat rag
    g = Geo(); q = np.linspace(0, 2 * PI, 41); R = [(.02, .74, .50), (.10, .72, .48), (.17, .56, .36), (.20, .40, .26), (.26, .34, .20), (.24, .20, .12)]; f = lambda y, a: 1 + .07 * math.cos(6 * a + y * 9) + .04 * math.cos(11 * a); P = [[(rx * f(y, a) * math.cos(a), y + .02 * math.cos(5 * a), -rz * f(y, a) * math.sin(a)) for a in q] for y, rx, rz in cr(R, 4)]; grid(g, "plain", P, np.array([[srgb("#b4622e") * (1 + .12 * math.cos(6 * a + p[1] * 9)) for a, p in zip(q, r)] for r in P]).clip(0, 1), ctr=[(0, 0, 0)] * len(P), wrap=True); tube(g, [(.36 * math.cos(a), .20, .23 * math.sin(a)) for a in np.linspace(0, 5.6, 15)], .028, GOLD, 8, 3); return g
M = ["body", "harness", "fu", "fl", "hu", "hl", "head", "headx", "calm", "smile", "smilex", "scarf", "sleigh", "sack", "sacke"]
if __name__ == "__main__":
    for n in sys.argv[1:] or M: A = globals()[n]().arrays(); bake(A, 24, .35, .55 if n not in ("sleigh", "sack") else .7, skip=("glow",)); save(A, "dr_" + n + ".bin")
