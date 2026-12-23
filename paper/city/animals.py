"""Low-poly animals (Andrea 23/12: animals are 3D, only the stick people are flat). Flat facets, y up, looking to +z, feet at y 0. python3 animals.py [name...]
Moving pieces are files of their own, with the joint at 0,0,0: *_head (neck), tail and wing (root). Sizes in metres, a little bigger than life so they read on a phone."""
import sys; from geo import *
PI = math.pi; O, O2, C, K, PK = "#f4983c", "#d0661e", "#fff0d8", "#2a1c28", "#f08a92"
def loft(g, S, col, n=6, m="plain", cap=True, rot=.5):
    """rings (x, y, z, rx, ry[, colour]) along the body, joined by flat facets; ring plane is square to the path"""
    P = [np.array(s[:3], float) for s in S]; R = []
    for i, s in enumerate(S):
        d = P[min(i + 1, len(S) - 1)] - P[max(i - 1, 0)]; d /= np.linalg.norm(d); r = np.cross([0, 1, 0], d) if abs(d[1]) < .95 else np.array([1, 0, 0.]); r /= np.linalg.norm(r); u = np.cross(d, r)
        R.append([P[i] + r * s[3] * math.cos(2 * PI * (k + rot) / n) + u * s[4] * math.sin(2 * PI * (k + rot) / n) for k in range(n)])
    def face(q, c, o): q = [np.array(x) for x in q]; N = np.cross(q[1] - q[0], q[2] - q[0]); q = q[::-1] if N @ (np.mean(q, 0) - o) < 0 else q; g.poly(m, q if len(q) == 4 else [*q, q[2]], c, tile=.8)
    for i in range(len(S) - 1):
        o = (P[i] + P[i + 1]) / 2; c = S[i][5] if len(S[i]) > 5 else col
        for k in range(n): j = (k + 1) % n; face([R[i][k], R[i][j], R[i + 1][j], R[i + 1][k]], c[k % len(c)] if isinstance(c, list) else c, o)
    if cap:
        for i, q in ((0, 1), (-1, -2)): [face([R[i][k], R[i][(k + 1) % n], P[i]], S[q if i else 0][5] if len(S[i]) > 5 and not isinstance(S[q if i else 0][5], list) else col, P[q]) for k in range(n)]
def cone(g, a, b, r, col, n=4, m="plain"): loft(g, [(*a, r, r), (*b, .002, .002)], col, n, m)
def eye(g, x, y, z, r, iris, look=0):
    for s in (-1, 1): g.cyl("plain", (s * x, y, z - .02), (s * x, y, z + .012), r * 1.18, K, n=12); g.cyl("plain", (s * x, y, z), (s * x, y, z + .02), r, iris, n=12); g.cyl("plain", (s * x + look, y, z + .01), (s * x + look, y, z + .028), r * .5, K, n=8); g.ball("plain", (s * x + r * .3, y + r * .38, z + .028), r * .2, "#ffffff", 6, 4)
def legs(g, L, w, h, col, foot): [loft(g, [(x, 0, z + w * .5, w * .75, w * .95, foot), (x, w * .8, z, w * .62, w * .62, col), (x, h, z, w * .85, w * .85)], col, 5) for x, z in L]
def cat():
    """sitting, .62 to the neck"""
    g = Geo(); loft(g, [(0, .02, -.10, .24, .22, O), (0, .20, -.10, .25, .23, O2), (0, .27, -.085, .23, .21, O), (0, .42, -.04, .175, .16, O2), (0, .48, -.02, .15, .14, O), (0, .64, .02, .11, .10)], O, 7)
    loft(g, [(0, .10, .10, .12, .05, C), (0, .30, .115, .11, .06, C), (0, .56, .085, .08, .05)], C, 6); legs(g, [(-.085, .13), (.085, .13)], .062, .40, O, C)
    for s in (-1, 1): loft(g, [(s * .20, .05, -.16, .075, .06), (s * .235, .08, .0, .10, .10), (s * .20, .05, .14, .06, .05)], O, 6); loft(g, [(s * .20, .035, .10, .05, .035, C), (s * .20, .035, .22, .035, .025)], C, 5)
    return g
def cat_head():
    g = Geo(); loft(g, [(0, .13, -.17, .09, .08), (0, .15, -.09, .19, .155), (0, .15, .05, .215, .17), (0, .135, .15, .15, .115), (0, .125, .175, .09, .06)], O, 8)
    loft(g, [(0, .075, .13, .10, .06, C), (0, .078, .215, .068, .042)], C, 6); loft(g, [(0, .108, .205, .02, .014, PK), (0, .108, .232, .012, .008)], PK, 3); eye(g, .092, .175, .152, .048, "#a8f43a")
    for s in (-1, 1):
        loft(g, [(s * .125, .25, -.01, .075, .04), (s * .165, .41, -.02, .004, .004)], O, 4, rot=0); loft(g, [(s * .125, .26, .022, .045, .018), (s * .160, .375, .005, .003, .003)], PK, 4, rot=0)
        for k in range(3): g.cyl("plain", (s * .07, .075 + .015 * k, .195), (s * .27, .045 + .035 * k, .17), .0035, "#ffffff", n=4, cap=False)
    for x in (-.055, 0, .055): g.box("plain", x, .285 - abs(x) * .35, .045, .02, .035, .13, O2, tile=1)
    g.cyl("plain", (0, .058, .219), (-.030, .070, .212), .005, K, n=4); g.cyl("plain", (0, .058, .219), (.030, .070, .212), .005, K, n=4)
    return g
def tail():
    """one eighth of a tail, .1 long, +y: chain eight of them"""
    g = Geo(); loft(g, [(0, -.012, 0, .042, .042), (0, .112, 0, .042, .042)], "#ffffff", 7); return g
def gull(b="#f2f2f6", w="#8a9ab8", bk="#f4a83c"):
    g = Geo(); loft(g, [(0, .19, -.30, .05, .012, w), (0, .19, -.17, .07, .05, b), (0, .18, .0, .105, .10, b), (0, .24, .13, .075, .075, b), (0, .33, .17, .062, .062, b), (0, .40, .18, .03, .03)], b, 7); cone(g, (0, .335, .22), (0, .325, .34), .026, bk)
    eye(g, .036, .352, .212, .015, "#fff8e8"); [g.cyl("plain", (s * .035, .0, .02), (s * .035, .11, .0), .009, bk, n=5) for s in (-1, 1)]; [g.box("plain", s * .035, 0, .045, .05, .012, .07, bk) for s in (-1, 1)]; return g
def pigeon(): return gull("#8a9ac8", "#5a6a9a", "#f4b03c")
def wing(): 
    """root at 0, spreads to +x"""
    g = Geo(); loft(g, [(0, 0, 0, .02, .10, "#ffffff"), (.20, .03, -.01, .016, .10, "#ffffff"), (.42, .0, -.07, .008, .05, "#5a6480"), (.52, -.03, -.12, .002, .01)], "#ffffff", 5); return g
def sheep():
    g = Geo(); W, B = "#fdf6e8", "#3a3040"; loft(g, [(0, .50, -.42, .12, .12), (0, .50, -.32, .25, .24), (0, .52, -.05, .32, .30), (0, .52, .22, .28, .27), (0, .54, .36, .14, .14)], W, 9)
    r = np.random.default_rng(3)
    for k in range(26): a, z = r.random() * 2 * PI, -.30 + .56 * r.random(); g.ball("plain", (.28 * math.cos(a), .52 + .25 * math.sin(a), z), .085 + .03 * r.random(), W, 6, 4)
    legs(g, [(x, z) for x in (-.14, .14) for z in (-.22, .20)], .05, .32, B, B); loft(g, [(0, .66, .30, .11, .11), (0, .64, .42, .115, .125), (0, .56, .58, .075, .075)], B, 7); eye(g, .062, .67, .505, .032, "#fffdf6")
    for s in (-1, 1): loft(g, [(s * .09, .70, .36, .03, .02), (s * .22, .66, .36, .035, .015), (s * .27, .64, .36, .005, .005)], B, 4)
    [g.ball("plain", (x, .78, .37), .07, W, 6, 4) for x in (-.05, .05)]; return g
def dog():
    g = Geo(); B, D = "#a8703c", "#3a2a2a"; loft(g, [(0, .03, -.14, .17, .15), (0, .22, -.12, .18, .16), (0, .46, .0, .14, .13), (0, .62, .06, .10, .10)], [B, B, B, D, D, B], 6) if 0 else loft(g, [(0, .03, -.14, .17, .15, D), (0, .22, -.12, .18, .16, B), (0, .46, .0, .14, .13, B), (0, .62, .06, .10, .10)], B, 7)
    legs(g, [(-.09, .10), (.09, .10)], .055, .42, B, B); [loft(g, [(s * .17, .06, -.12, .07, .06), (s * .19, .08, .04, .07, .07), (s * .17, .035, .18, .04, .03)], B, 6) for s in (-1, 1)]; loft(g, [(0, .57, .05, .115, .115, "#2a4aa8"), (0, .62, .06, .11, .11)], "#2a4aa8", 8); loft(g, [(0, .1, -.26, .03, .03), (0, .22, -.42, .025, .025), (0, .36, -.46, .006, .006)], D, 5); return g
def dog_head():
    g = Geo(); B, D = "#a8703c", "#3a2a2a"; loft(g, [(0, .11, -.13, .09, .09), (0, .13, -.02, .145, .135), (0, .12, .09, .11, .10), (0, .09, .12, .065, .06, D), (0, .07, .26, .05, .045)], B, 7); g.ball("plain", (0, .10, .275), .026, K, 7, 5); eye(g, .06, .165, .098, .03, "#fffdf6"); [loft(g, [(s * .09, .22, -.03, .055, .03), (s * .11, .40, -.04, .004, .004)], D, 4, rot=0) for s in (-1, 1)]; return g
def rabbit():
    g = Geo(); W = "#fdfaf4"; loft(g, [(0, .02, -.08, .12, .11), (0, .12, -.07, .13, .12), (0, .26, .0, .09, .09), (0, .31, .03, .06, .06)], W, 7); loft(g, [(0, .37, -.05, .06, .06), (0, .38, .03, .10, .09), (0, .355, .12, .05, .045)], W, 7); eye(g, .05, .40, .092, .021, "#ff9aa2"); g.ball("plain", (0, .37, .135), .014, PK, 5, 4); g.ball("plain", (0, .08, -.20), .05, W, 6, 5); legs(g, [(-.05, .06), (.05, .06)], .032, .16, W, W)
    for s in (-1, 1): loft(g, [(s * .035, .44, -.01, .028, .016), (s * .055, .58, -.03, .036, .016), (s * .06, .72, -.05, .004, .004)], W, 5); loft(g, [(s * .036, .47, .004, .014, .010), (s * .055, .58, -.013, .019, .010), (s * .058, .68, -.035, .002, .002)], PK, 4)
    return g
if __name__ == "__main__":
  for n in sys.argv[1:] or ["cat", "cat_head", "tail", "gull", "pigeon", "wing", "sheep", "dog", "dog_head", "rabbit"]:
    A = globals()[n]().arrays(); bake(A, 24, .3, .55); save(A, "an_" + n + ".bin")
