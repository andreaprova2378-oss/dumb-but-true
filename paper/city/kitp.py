"""Prop kit with worn edges: every box has a chamfer in a lighter colour, so it catches the light like a painted object and stops looking like a cardboard box. from kitp import wb, ...  |  python3 kitp.py -> kp_*.bin; sheet: videos/zz_kit.js
wb(g, mat, x, y, z, w, h, d, col, r=.03, edge=.28) = same call as Geo.box plus r (chamfer, metres) and edge (0 none .. 1 white)."""
import sys, random; from geo import *; from animals import loft
PI = math.pi
def lite(c, k): a = srgb(c); return "#%02x%02x%02x" % tuple(int(255 * v) for v in a + (np.array([1, .97, .88]) - a) * k)
def wb(g, m, x, y, z, w, h, d, col, r=.03, edge=.28, top=None):
    r = min(r, w * .3, h * .3, d * .3); C = np.array([x, y + h / 2, z]); H = np.array([w, h, d]) / 2; E = lite(col, edge); I = H - r
    def f(P, c): P = [np.array(p, float) for p in P]; N = np.cross(P[1] - P[0], P[2] - P[0]); P = P[::-1] if N @ (np.mean(P, 0)) < 0 else P; P = [p + C for p in P]; g.poly(m, P if len(P) == 4 else [*P, P[2]], c)
    for a in range(3):
        b, c = (a + 1) % 3, (a + 2) % 3
        for s in (-1, 1):
            q = []
            for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1)): p = np.zeros(3); p[a], p[b], p[c] = s * H[a], u * I[b], v * I[c]; q.append(p)
            f(q, top if top and a == 1 and s > 0 else col)
        for s in (-1, 1): # the four chamfers parallel to axis a
            for t in (-1, 1):
                q = []
                for u, k in ((-1, 0), (1, 0), (1, 1), (-1, 1)): p = np.zeros(3); p[a] = u * I[a]; p[b] = s * (I[b] if k else H[b]); p[c] = t * (H[c] if k else I[c]); q.append(p)
                f(q, E)
    for sx in (-1, 1):
        for sy in (-1, 1):
            for sz in (-1, 1): S = np.array([sx, sy, sz]); f([S * np.where(np.arange(3) == k, H, I) for k in range(3)], E)
def crate(g, x, y, z, s=1.0, c="#c8904e"):
    wb(g, "wood", x, y, z, s * .92, s * .92, s * .92, c, .01, .0)
    for a in (-1, 1):
        for b in (-1, 1): wb(g, "wood", x + a * s * .44, y, z + b * s * .44, .12 * s, s, .12 * s, lite(c, .12), .015); [wb(g, "wood", x, y + h * s, z + b * s * .465, s * .84, .12 * s, .07 * s, lite(c, .12), .012) for h in (0, .88)]; [wb(g, "wood", x + a * s * .465, y + h * s, z, .07 * s, .12 * s, s * .84, lite(c, .12), .012) for h in (0, .88)]
    [g.cyl("plain", (x + a * s * .44, y + h * s, z - s * .50), (x + a * s * .44, y + h * s, z - s * .52), .018 * s, "#5a5468", n=6) for a in (-1, 1) for h in (.06, .94)]
def barrel(g, x, y, z, h=1.0, c="#a8683c"):
    n = 14
    for k in range(6): u, v = k / 6, (k + 1) / 6; R = lambda t: h * (.30 + .09 * math.sin(PI * t)); g.cyl("wood", (x, y + h * u, z), (x, y + h * v, z), R(u), c, R(v), n=n, cap=k == 5)
    [g.cyl("plain", (x, y + h * t, z), (x, y + h * (t + .055), z), h * (.312 + .09 * math.sin(PI * t)), "#5a6070", h * (.312 + .09 * math.sin(PI * (t + .055))), n=n) for t in (.08, .30, .66, .87)]
def safe(g, x, y, z, s=1.0):
    wb(g, "plain", x, y + .1 * s, z, s, 1.25 * s, .9 * s, "#4a5a6a", .05, .35); wb(g, "plain", x, y + .2 * s, z - .46 * s, .84 * s, 1.05 * s, .06 * s, "#5a6c80", .03, .45); [wb(g, "plain", x + a * .4 * s, y, z + b * .34 * s, .16 * s, .12 * s, .16 * s, "#2e3444", .02) for a in (-1, 1) for b in (-1, 1)]
    g.cyl("plain", (x + .12 * s, y + .82 * s, z - .49 * s), (x + .12 * s, y + .82 * s, z - .56 * s), .13 * s, "#e8d8a0", .11 * s, n=20); g.cyl("plain", (x + .12 * s, y + .82 * s, z - .56 * s), (x + .12 * s, y + .82 * s, z - .60 * s), .05 * s, "#8a94a4", n=12)
    for k in range(3): a = k * 2 * PI / 3 + .4; g.cyl("plain", (x - .18 * s, y + .62 * s, z - .56 * s), (x - .18 * s + .19 * s * math.cos(a), y + .62 * s + .19 * s * math.sin(a), z - .56 * s), .022 * s, "#d8dee6", n=8); g.ball("plain", (x - .18 * s + .19 * s * math.cos(a), y + .62 * s + .19 * s * math.sin(a), z - .56 * s), .035 * s, "#f4c83c", 8, 6)
    [g.cyl("plain", (x + .46 * s, y + h * s, z - .47 * s), (x + .46 * s, y + (h + .16) * s, z - .47 * s), .035 * s, "#8a94a4", n=8) for h in (.35, 1.0)]
def lampost(g, x, z, h=4.0):
    c = "#2e3a4a"; g.cyl("plain", (x, 0, z), (x, .18, z), .24, c, .20, n=8); g.cyl("plain", (x, .18, z), (x, .8, z), .13, c, .09, n=8); g.cyl("plain", (x, .8, z), (x, h, z), .06, c, .045, n=8); [g.cyl("plain", (x, t, z), (x, t + .06, z), .10, lite(c, .3), n=8) for t in (.8, h * .7, h - .05)]
    g.cyl("bulb", (x, h + .06, z), (x, h + .55, z), .13, "#ffe2a0", .21, n=6); [g.cyl("plain", (x + .14 * math.cos(a), h + .05, z + .14 * math.sin(a)), (x + .23 * math.cos(a), h + .57, z + .23 * math.sin(a)), .016, c, n=5) for a in np.arange(6) * PI / 3 + PI / 6]; g.cyl("plain", (x, h + .55, z), (x, h + .82, z), .29, c, .05, n=6); g.ball("plain", (x, h + .87, z), .05, "#f4c83c", 8, 6)
def bench(g, x, z, w=1.8):
    [wb(g, "wood", x, .46, z - .22 + .15 * k, w, .05, .12, "#b8783c", .012) for k in range(4)]; [wb(g, "wood", x, .66 + .15 * k, z + .32 + .03 * k, w, .11, .045, "#b8783c", .012) for k in range(3)]
    for s in (-1, 1): q = x + s * w * .4; wb(g, "plain", q, 0, z - .2, .06, .46, .07, "#2e3a4a", .01); wb(g, "plain", q, 0, z + .34, .06, 1.08, .06, "#2e3a4a", .01); wb(g, "plain", q, .40, z + .06, .06, .06, .56, "#2e3a4a", .01); wb(g, "plain", q, .72, z - .02, .07, .05, .62, "#2e3a4a", .015)
def phonebox(g, x, z):
    R = "#d8302a"; wb(g, "plain", x, 0, z, 1.0, .16, 1.0, "#5a5468", .03); [wb(g, "plain", x + a * .43, .16, z + b * .43, .12, 2.1, .12, R, .02, .35) for a in (-1, 1) for b in (-1, 1)]; wb(g, "plain", x, 2.26, z, 1.02, .30, 1.02, R, .04, .35); wb(g, "plain", x, 2.56, z, .84, .14, .84, R, .05, .35)
    for a, b in ((0, -1), (0, 1), (1, 0), (-1, 0)):
        wx, wz = (.76, .03) if b else (.03, .76); g.box("glass", x + a * .45, .5, z + b * .45, wx, 1.7, wz, "#bfe0f0"); wb(g, "plain", x + a * .45, .16, z + b * .45, wx + .02, .36, wz + .03, R, .01); [wb(g, "plain", x + a * .46, .72 + .28 * k, z + b * .46, wx, .035, wz + .015, R, .006) for k in range(6)]; [g.box("plain", x + a * .46 + (u if b else 0), .5, z + b * .46 + (0 if b else u), .035 if b else .045, 1.72, .045 if b else .035, R) for u in (-.14, .14)]; g.box("glasslit", x + a * .515, 2.34, z + b * .515, .62 if b else .01, .13, .01 if b else .62, "#fff3d8")
def armchair(g, x, z, c="#3a7a6a"):
    wb(g, "plain", x, .16, z, 1.05, .30, .95, c, .07, .18); wb(g, "plain", x, .44, z - .06, .70, .18, .74, lite(c, .14), .07, .2); wb(g, "plain", x, .42, z + .38, .98, .86, .24, c, .09, .18); [wb(g, "plain", x + s * .44, .42, z - .04, .22, .34, .86, c, .09, .22) for s in (-1, 1)]; [g.ball("plain", (x + s * .44, .60, z - .475), .02, "#f4c83c", 6, 5) for s in (-1, 1)]; [g.ball("plain", (x + u, .92 + v, z + .258), .022, lite(c, -.25), 6, 5) for u in (-.24, 0, .24) for v in (0, .2)]; [g.cyl("wood", (x + a * .42, 0, z + b * .36), (x + a * .42, .17, z + b * .36), .035, "#4a2c24", .05, n=8) for a in (-1, 1) for b in (-1, 1)]
def sheet(): g = Geo(); crate(g, -2.6, 0, 0); crate(g, -2.45, 1.0, .05, .7, "#d8a868"); barrel(g, -1.35, 0, 0, 1.15); safe(g, 0, 0, 0); armchair(g, 1.5, 0); phonebox(g, 2.9, .4); bench(g, -1.6, 2.6); lampost(g, .4, 2.6); return g
M = {"sheet": sheet}
if __name__ == "__main__":
    for n in sys.argv[1:] or M: A = M[n]().arrays(); bake(A, 24, .8, .75, skip=("bulb",)); save(A, "kp_" + n + ".bin")
