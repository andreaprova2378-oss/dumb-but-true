"""Carved wooden eagle on a round plaque (our own design), hollow head with a small metal drum inside -> eagle.bin. Centre of the plaque at 0,0,0, facing +z, plaque radius .62. The beak opening is at (0, .19, .47)."""
from geo import *
import random; R = random.Random(4); g = Geo(); W1, W2, W3, W4 = "#b87a42", "#9a5f30", "#7a4826", "#d79a58"
def leaf(x, y, z, a, l, w, col, t=.035):
    """one carved feather: pointed slab from (x, y) in direction a"""
    d, s = np.array([math.cos(a), math.sin(a)]), np.array([-math.sin(a), math.cos(a)]); O = np.array([x, y]); P = [O - s * w * .35, O + d * l * .55 - s * w * .5, O + d * l * .88 - s * w * .30, O + d * l, O + d * l * .88 + s * w * .30, O + d * l * .55 + s * w * .5, O + s * w * .35]; c = O + d * l * .45
    for p, q in zip(P, P[1:] + P[:1]):
        g.poly("plain", [(c[0], c[1], z + t), (p[0], p[1], z + t * .35), (q[0], q[1], z + t * .35), (q[0], q[1], z + t * .35)], col, tile=.8); g.poly("plain", [(p[0], p[1], z - t), (q[0], q[1], z - t), (q[0], q[1], z + t * .35), (p[0], p[1], z + t * .35)], W3, tile=.8)
g.cyl("wood", (0, 0, -.06), (0, 0, .02), .62, W3, n=48, tile=.6); g.cyl("wood", (0, 0, .02), (0, 0, .045), .55, W2, n=48, tile=.6)
for k in range(40): a = k / 40 * 2 * math.pi; g.ball("wood", (.585 * math.cos(a), .585 * math.sin(a), .03), .026, W4, 8, 6)
for s in (-1, 1): # wings: three rows of feathers fanning up and out
    for r, (n, l, w, z, c) in enumerate([(9, .40, .105, .05, W2), (7, .29, .10, .085, W1), (5, .19, .095, .12, W4)]):
        for k in range(n): u = k / (n - 1); a = math.radians(78 - 118 * u); a = a if s > 0 else math.pi - a; leaf(s * (.10 + .05 * u), .10 - .14 * u, z + .004 * k, a, l * (1 - .22 * abs(u - .35)), w, c)
for k in range(5): leaf(0, -.20, .05 + .006 * (2 - abs(k - 2)), math.radians(-90 + 17 * (k - 2)), .30 - .02 * abs(k - 2), .10, W2 if k % 2 else W1)
g.ball("plain", (0, -.06, .13), .17, W1, 22, 16, 1.35)
for r in range(5): # breast scales
    for k in range(-2, 3): x = k * .062 + (.031 if r % 2 else 0); y = .08 - .06 * r; d = .17 ** 2 - x * x - ((y + .06) / 1.35) ** 2; d > .003 and leaf(x, y + .02, .13 + math.sqrt(d) - .012, -math.pi / 2, .072, .062, W4 if (r + k) % 2 else W1, .012)
# head: a hollow shell, open at the beak
def shell(c, r, col, back=False, hole=.62):
    n, m = 96, 64
    for j in range(m):
        for i in range(n):
            f = lambda i, j: np.array([c[0] + r * math.sin(math.pi * j / m) * math.cos(2 * math.pi * i / n), c[1] + r * math.cos(math.pi * j / m) * 1.02, c[2] + r * math.sin(math.pi * j / m) * math.sin(2 * math.pi * i / n)])
            q = [f(i, j), f(i, j + 1), f(i + 1, j + 1), f(i + 1, j)]; o = np.mean(q, 0) - c
            if o[2] > r * .72 and abs(o[0]) < r * hole * .8 and -r * .78 < o[1] < r * .22: continue
            g.poly("plain", q[::-1] if not back else q, col, tile=.5, ctr=c)
H = np.array([0, .20, .27]); shell(H, .15, W1); shell(H, .138, "#4a2c18", True)
for s in (-1, 1): g.ball("plain", H + [s * .088, .045, .098], .034, "#fff3d0", 14, 10); g.ball("plain", H + [s * .094, .043, .124], .017, "#1a1218", 10, 8); g.cyl("plain", H + [s * .02, .075, .145], H + [s * .135, .10, .10], .018, W3, .014, n=8)
def beak(up, col): # half of the beak: a curved gutter that ends in a hook
    n, m = 10, 9
    P = lambda i, j: (lambda u, a: H + np.array([math.cos(a) * .082 * (1 - u) ** .7, (up * math.sin(a) * (.062 if up > 0 else .034) * (1 - u) ** .6) + (.028 if up > 0 else -.085) - (.075 * u ** 2.6 if up > 0 else .045 * u), .105 + (.19 if up > 0 else .12) * u]))(i / m, j / n * math.pi)
    for i in range(m):
        for j in range(n): q = [P(i, j), P(i + 1, j), P(i + 1, j + 1), P(i, j + 1)]; g.poly("plain", q if up < 0 else q[::-1], col, tile=.4); g.poly("plain", q[::-1] if up < 0 else q, "#6a3a1c", tile=.4)
beak(1, "#e8a83c"); beak(-1, "#c98a2c")
# the secret: a metal drum with a thin skin and an antenna rod
c = H + [0, -.012, -.02]; g.cyl("plain", c - [0, 0, .05], c + [0, 0, .015], .052, "#aeb8c6", n=30); r = [c + np.array([.052 * math.cos(a), .052 * math.sin(a), .017]) for a in np.linspace(0, 2 * math.pi, 31)]; [g.cyl("metal", a, b, .006, "#e6ecf4", n=6, cap=False) for a, b in zip(r, r[1:])]; g.cyl("metal", c + [0, -.05, -.02], c + [0, -.135, -.02], .006, "#d8a84a", n=8)
A = g.arrays(); bake(A, 40, .35, .8); save(A, "eagle.bin")
