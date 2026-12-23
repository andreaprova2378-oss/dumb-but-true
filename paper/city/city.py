"""The living city: one crossroads at 0,0 and four streets full of houses, shops, roofs, trees; towers behind. python3 city.py -> city.bin, lines.bin (road paint, can disappear), lights.bin"""
import random, math, numpy as np, sys
from geo import *
R = random.Random(11); g = Geo(); RW, SW = 7.0, 4.6 # half road, pavement
BR = ["#b4503c", "#c9673f", "#a8473c", "#d58a5a", "#8f4038", "#c2583f"]; PL = ["#f0dfbe", "#e8c98f", "#d9b8a0", "#9fc4b4", "#7fb0c4", "#e6d6d0", "#e9a78a"]; TR = ["#f4ead6", "#e9dcc4", "#fff4e2"]; AW = ["stripe"]; NAMES = 0
def window(x, y, w, h, tr, sill, lit, arch=False):
    d = .26; g.poly("glasslit" if lit else "glass", [(x - w / 2, y, -d), (x + w / 2, y, -d), (x + w / 2, y + h, -d), (x - w / 2, y + h, -d)], R.choice(["#cfe0ee", "#b8cde0", "#dfe9f2"]), uv=(0, 0, 1, 1))
    for P in ([(x - w / 2, y, 0), (x - w / 2, y, -d), (x - w / 2, y + h, -d), (x - w / 2, y + h, 0)][::1], [(x + w / 2, y, -d), (x + w / 2, y, 0), (x + w / 2, y + h, 0), (x + w / 2, y + h, -d)], [(x - w / 2, y + h, -d), (x + w / 2, y + h, -d), (x + w / 2, y + h, 0), (x - w / 2, y + h, 0)], [(x - w / 2, y, 0), (x + w / 2, y, 0), (x + w / 2, y, -d), (x - w / 2, y, -d)]): g.poly("plain", P, "#8f7f8a")
    f = .07; g.box("plain", x, y, -d + .04, f, h, .08, tr, skip="bk"); g.box("plain", x, y + h * .5, -d + .05, w, f, .09, tr, skip="kb")
    for s in (-1, 1): g.box("plain", x + s * (w / 2 - f / 2), y, -d + .04, f, h, .1, tr, skip="bk")
    g.box("plain", x, y + h - f, -d + .04, w, f, .1, tr, skip="k")
    if R.random() < .55: q = R.uniform(.2, .6) * h; g.poly("plain", [(x - w / 2 + f, y + h - q, -d + .02), (x + w / 2 - f, y + h - q, -d + .02), (x + w / 2 - f, y + h - f, -d + .02), (x - w / 2 + f, y + h - f, -d + .02)], R.choice(["#efe6d2", "#d8c7a4", "#c8d3dc"]))
    if sill: g.box("stone", x, y - .16, .07, w + .3, .16, .22, tr, skip="k"); g.box("stone", x, y + h, .05, w + .3, .26, .14, tr, skip="k")
def facade(W, F, wall, col, tr, shop, fh=3.3, gh=4.3, awn=None, near=True):
    """front at z = 0 looking to +z, x from 0 to W, y up from 0"""
    n = max(2, round(W / 2.9)); p = W / n; ww, wh = min(1.45, p * .52), 1.9; y0 = 0
    if shop:
        g.poly(wall, [(0, 0, 0), (.45, 0, 0), (.45, gh, 0), (0, gh, 0)], col); g.poly(wall, [(W - .45, 0, 0), (W, 0, 0), (W, gh, 0), (W - .45, gh, 0)], col); sc = R.choice(["#2f5a4a", "#7a2f38", "#24406a", "#d8a83c", "#3a3a48", "#b8543a", "#2f7a7a"])
        g.box("plain", W / 2, gh - .95, .08, W - .9, .95, .3, sc, skip="k"); g.box("plain", W / 2, gh - .06, .16, W + .1, .22, .5, tr, skip="k"); g.poly("plain", [(.45, 0, -.35), (W - .45, 0, -.35), (W - .45, gh - .9, -.35), (.45, gh - .9, -.35)], sc)
        k = max(2, round((W - .9) / 2.6)); q = (W - .9) / k; dr = R.randrange(k)
        for i in range(k):
            x = .45 + q * (i + .5); door = i == dr; bot = .08 if door else .7
            g.poly("glasslit" if R.random() < .75 else "glass", [(x - q / 2 + .16, bot, -.3), (x + q / 2 - .16, bot, -.3), (x + q / 2 - .16, gh - 1.1, -.3), (x - q / 2 + .16, gh - 1.1, -.3)], "#d8e8f0", uv=(0, 0, 1.4, 1)); g.box("plain", x - q / 2, 0, -.2, .2, gh - .9, .34, sc, skip="k")
            if door: g.box("plain", x, 0, -.27, .1, gh - 1.1, .08, sc, skip="k"); g.box("plain", x + .16, 1.1, -.2, .05, .5, .08, "#e9b94a")
            else: # goods in the window
                for j in range(3): c = R.choice(["#e2483d", "#ffd23c", "#4fa84a", "#4f82e0", "#f4a23c", "#fff6e2"]); g.box("plain", x + (j - 1) * q * .24, .72, -.26, q * .16, R.uniform(.25, .8), .06, c, skip="k")
        for x in (.0 + .2, W - .2): g.box("stone", x, 0, .06, .5, gh - .1, .24, tr, skip="k")
        if awn:
            a, b = .5, W - .5; m = max(1, round((b - a) / 3)); g.poly(awn, [(a, gh - 1.55, 1.75), (b, gh - 1.55, 1.75), (b, gh - .75, .2), (a, gh - .75, .2)], "#ffffff", uv=(0, 0, m, 1)); g.poly(awn, [(a, gh - 1.85, 1.76), (b, gh - 1.85, 1.76), (b, gh - 1.55, 1.75), (a, gh - 1.55, 1.75)], "#f2e6ea", uv=(0, 0, m, .3))
            for x in (a, b): g.poly("plain", [(x, gh - 1.55, 1.75), (x, gh - 1.55, .2), (x, gh - .75, .2), (x, gh - .75, .21)][::(1 if x == b else -1)], "#c8b8b0")
        y0 = gh
    for f in range(F):
        a = y0 + f * fh; s, t = a + .95, a + .95 + wh; g.poly(wall, [(0, a, 0), (W, a, 0), (W, s, 0), (0, s, 0)], col, nv=(n * 2, 1)); g.poly(wall, [(0, t, 0), (W, t, 0), (W, a + fh, 0), (0, a + fh, 0)], col, nv=(n * 2, 1)); x = 0
        for i in range(n): c = p * (i + .5); g.poly(wall, [(x, s, 0), (c - ww / 2, s, 0), (c - ww / 2, t, 0), (x, t, 0)], col); x = c + ww / 2; window(c, s, ww, wh, tr, near, R.random() < .4)
        g.poly(wall, [(x, s, 0), (W, s, 0), (W, t, 0), (x, t, 0)], col)
    top = y0 + F * fh; g.box("stone", W / 2, top - .1, .16, W + .16, .3, .42, tr, skip="k"); g.box("stone", W / 2, top + .2, .3, W + .5, .3, .74, tr, skip="k"); g.box(wall, W / 2, top + .5, -.12, W, .75, .3, col); g.box("stone", W / 2, top + 1.25, -.12, W + .1, .14, .46, tr)
    for i in range(int(W / .8)): g.box("stone", .4 + i * .8, top - .06, .36, .22, .26, .3, tr, skip="kt") if near else None
    return top
def escape(x, w, y0, F, fh):
    c = "#33303f"
    for f in range(F):
        y = y0 + f * fh + .8; g.box("metal", x, y, .75, w, .07, 1.2, c)
        for h in (.55, 1.05): g.box("plain", x, y + h, 1.33, w, .05, .05, c); [g.box("plain", x + s * w / 2, y + h, .75, .05, .05, 1.2, c) for s in (-1, 1)]
        for k in range(int(w / .28) + 1): g.box("plain", x - w / 2 + k * .28, y, 1.33, .03, 1.05, .03, c, skip="tb")
        if f < F - 1:
            for q in range(9): t = q / 9; g.box("plain", x - w * .3 + t * w * .6, y + t * fh, .95, .3, .05, .5, c)
            for z in (.7, 1.2): g.cyl("plain", (x - w * .3, y, z), (x + w * .3, y + fh, z), .035, c, n=5, cap=False)
def roof(W, D, top, col, tr, tank):
    g.poly("gravel", [(0, top + .5, 0), (W, top + .5, 0), (W, top + .5, -D), (0, top + .5, -D)], R.choice(["#e9e2d8", "#d8d2cc", "#c4c0c4", "#f0e8dc"]), tile=3, nv=(6, 6)); y = top + .5
    for a, b, c, d in ((W / 2, -D + .12, W, .3), (.14, -D / 2, .3, D), (W - .14, -D / 2, .3, D)): g.box("stone", a, y - .5, b, c, 1.25, d, tr)
    for k in range(R.randint(2, 4)):
        x, z = R.uniform(2, W - 2), -R.uniform(3, D - 2.5); w = R.uniform(1.2, 2.2); g.box("metal", x, y + .15, z, w, 1.1, w * .8, "#cdd3da"); g.cyl("metal", (x, y + 1.25, z), (x, y + 1.36, z), w * .32, "#5a5f6c", n=10); [g.box("plain", x + s * w * .4, y, z, .12, .16, w * .7, "#5a5560") for s in (-1, 1)]
    x, z = R.choice([W * .22, W * .75]), -D * .62; g.box("brick", x, y, z, 2.6, 2.5, 3, col); g.box("stone", x, y + 2.5, z, 2.9, .16, 3.3, tr); g.box("plain", x, y, z + 1.52, .95, 2, .06, "#4a5a6a")
    if tank:
        x, z = W * R.uniform(.35, .6), -D * .4; [g.cyl("plain", (x + a * 1.0, y, z + b * 1.0), (x + a * .85, y + 2.4, z + b * .85), .08, "#4a3a3a", n=6) for a in (-1, 1) for b in (-1, 1)]; g.box("wood", x, y + 2.4, z, 2.7, .14, 2.7, "#7a5238"); g.cyl("wood", (x, y + 2.5, z), (x, y + 4.8, z), 1.25, "#a8703f", n=16); [g.cyl("plain", (x, y + h, z), (x, y + h + .07, z), 1.29, "#4a3a3a", n=16, cap=False) for h in (2.8, 3.6, 4.4)]; g.cyl("wood", (x, y + 4.8, z), (x, y + 5.9, z), 1.4, "#6a4a3a", .05, n=16, cap=False)
def building(W, D, F, corner=None, kind=None, near=True):
    """fronts at z = 0 (and the side towards the crossing when corner = 'l' or 'r')"""
    br = R.random() < .62; wall, col = ("brick", R.choice(BR)) if br else (R.choice(["plaster", "stone"]), R.choice(PL)); tr = R.choice(TR); fh, gh = 3.3, 4.3
    if kind: wall, col, tr = kind
    awn = lambda: "stripe" if R.random() < .6 else None; top = facade(W, F, wall, col, tr, True, awn=awn(), near=near); H = top
    for side in "lr":
        g.push(W if side == "r" else 0, 0, 0 if side == "r" else -D, math.pi / 2 if side == "r" else -math.pi / 2)
        if corner == side: facade(D, F, wall, col, tr, True, awn=awn(), near=near)
        else: g.poly(wall, [(0, 0, 0), (D, 0, 0), (D, H + .5, 0), (0, H + .5, 0)], np.array(srgb(col)) * .92, nv=(5, 8))
        g.pop()
    g.poly(wall, [(W, 0, -D), (0, 0, -D), (0, H + .5, -D), (W, H + .5, -D)], np.array(srgb(col)) * .9, nv=(5, 8)); roof(W, D, H, col if br else "#b4503c", tr, F >= 4 and R.random() < .75)
    if near and F >= 3 and R.random() < .55: escape(W * R.choice([.3, .7]), min(W * .36, 5), gh, F, fh)
def tree(x, z, s=1.0):
    g.box("plain", x, 0, z, 1.7, .16, 1.7, "#6a4a3a"); [g.box("stone", x + a * .85, 0, z + b * .85, 1.8 if b else .12, .22, 1.8 if a else .12, "#d8d2c8") for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))]; g.cyl("wood", (x, .1, z), (x + .1, 2.6 * s, z), .16, "#7a5138", .1, n=7); c = R.choice(["#5fa83f", "#4f9a48", "#74b83f"])
    for k in range(13): a, q = k * 2.4, 1.15 * s * (k / 13) ** .5; g.ball("leaf", (x + q * math.cos(a), 3.4 * s + .9 * s * (1 - (k / 13)) + .3 * R.random(), z + q * math.sin(a)), R.uniform(.7, 1.0) * s, np.array(srgb(c)) * R.uniform(.84, 1.12), n=11, m=7, sq=.86, wob=.22, seed=R.randrange(999))
def lamp(x, z, dx, dz):
    c = "#2f3a44"; g.cyl("plain", (x, 0, z), (x, .5, z), .17, c, n=8); g.cyl("plain", (x, .5, z), (x, 7.2, z), .09, c, .07, n=7); g.cyl("plain", (x, 7.1, z), (x + dx * 2, 7.5, z + dz * 2), .05, c, n=6); g.box("plain", x + dx * 2.1, 7.4, z + dz * 2.1, .9 if dx else .34, .16, .9 if dz else .34, c); g.box("bulb", x + dx * 2.1, 7.35, z + dz * 2.1, .7 if dx else .24, .05, .7 if dz else .24, "#fff2cc")
def bits(x, z, k):
    if k == 0: g.cyl("plain", (x, 0, z), (x, .62, z), .15, "#d8432f", n=10); g.ball("plain", (x, .64, z), .16, "#d8432f", n=10); g.cyl("plain", (x - .26, .42, z), (x + .26, .42, z), .075, "#d8432f", n=8); g.cyl("plain", (x, 0, z), (x, .07, z), .21, "#8a2a28", n=10)
    if k == 1: g.box("plain", x, .25, z, .6, .75, .55, "#2f5ac0"); g.cyl("plain", (x - .3, 1.0, z), (x + .3, 1.0, z), .275, "#3a68d0", n=14); [g.box("plain", x + a * .22, 0, z + b * .2, .07, .26, .07, "#24406a") for a in (-1, 1) for b in (-1, 1)]; g.box("plain", x, .98, z + .27, .4, .06, .04, "#1c2440")
    if k == 2: g.cyl("metal", (x, 0, z), (x, .95, z), .3, "#3f6a58", .34, n=12, cap=False); g.cyl("plain", (x, .95, z), (x, 1.05, z), .37, "#2f4a40", n=12)
    if k == 3: [g.box("wood", x, .46 + .0 * j, z + .13 * j - .13, 1.8, .06, .11, "#b0703f") for j in range(3)]; [g.box("wood", x, .62 + .17 * j, z - .28, 1.8, .13, .06, "#b0703f") for j in range(2)]; [g.box("plain", x + a * .75, 0, z - .08, .08, .48, .46, "#33303f") for a in (-1, 1)]
def road():
    L = 150; A = "#94919b"; n = 50
    def strip(x0, x1, z0, z1, mat, c, y, t, nx, nz): g.poly(mat, [(x0, y, z1), (x1, y, z1), (x1, y, z0), (x0, y, z0)], c, tile=t, nv=(nx, nz))
    strip(-RW, RW, -L, L, "asphalt", A, 0, 5, 7, 150)
    for s in (-1, 1): a, b = sorted((s * RW, s * L)); strip(a, b, -RW, RW, "asphalt", A, 0, 5, 72, 7)
    for sx in (-1, 1):
        for sz in (-1, 1): # pavement blocks with a kerb, rounded corner
            c = "#e4ddd6"; k = "#cfc8c4"; h = .18
            a, b = sorted((sx * RW, sx * L)); z0, z1 = sorted((sz * RW, sz * (RW + SW + .5))); strip(a, b, z0, z1, "slab", c, h, 3, 70, 3); a2, b2 = sorted((sx * RW, sx * (RW + SW + .5))); z2, z3 = sorted((sz * (RW + SW + .5), sz * L)); strip(a2, b2, z2, z3, "slab", c, h, 3, 3, 70)
            za, zb = sorted((sz * RW, sz * L)); g.box("stone", sx * (RW + .12), 0, (za + zb) / 2, .3, h + .03, zb - za, k, skip="b"); g.box("stone", (a + b) / 2, 0, sz * (RW + .12), b - a, h + .03, .3, k, skip="b")
    for k in range(60): x, z = (R.uniform(-RW + 1, RW - 1), R.uniform(-90, 90)); x, z = (x, z) if k % 2 else (z, x); w, d = R.uniform(1.4, 3), R.uniform(2, 5); g.poly("asphalt", [(x - w / 2, .008, z + d / 2), (x + w / 2, .008, z + d / 2), (x + w / 2, .008, z - d / 2), (x - w / 2, .008, z - d / 2)], R.choice(["#8d8a95", "#a09da6", "#918e98"]), tile=5)
    for x, z in ((2, 13), (-3.4, -19), (16, 2.2), (-24, -3), (3.3, -42)): g.cyl("metal", (x, 0, z), (x, .02, z), .42, "#5a5a68", n=18); g.cyl("metal", (x, 0, z), (x, .026, z), .34, "#77778a", n=18)
def skids(): # tyre marks, drains, litter
    for k in range(12):
        a = R.uniform(4, 40); L = R.uniform(2.5, 7); o = R.choice([-5, -4, -2.6, -1.2, 1.2, 2.6, 4, 5]); d = R.uniform(-.25, .25); c = "#8a8792"
        for w in (-.72, .72):
            P = [(o + w - .1, .011, a + L), (o + w + .1, .011, a + L), (o + w + .1 + d, .011, a), (o + w - .1 + d, .011, a)]; s = R.choice([1, -1]); P = [(x * s, y, z * s) for x, y, z in P]
            g.poly("asphalt", P if k % 2 else [(z, y, -x) for x, y, z in P], c, tile=3)
    for sx in (-1, 1):
        for sz in (-1, 1):
            for k in range(4): x, z = sx * (RW - .35), sz * (14 + 17 * k); g.box("metal", x, 0, z, .5, .02, .9, "#4a4854"); g.box("metal", z, 0, x, .9, .02, .5, "#4a4854")
    for k in range(46): x, z = R.choice([-1, 1]) * R.uniform(7.4, 11.2), R.uniform(-60, 60); x, z = (x, z) if k % 2 else (z, x); y = .185 if max(abs(x), abs(z)) > 7.3 else .01; w = R.uniform(.1, .22); g.poly("plain", [(x - w, y, z + w * .7), (x + w * .8, y, z + w), (x + w, y, z - w * .6), (x - w * .7, y, z - w)], R.choice(["#f6f0e2", "#e8c98f", "#d8432f", "#b8d0e0"]))
def lines():
    w = "#f6f3ea"; y = "#f0b93a"; P = lambda x0, x1, z0, z1, c, h=.014: g.poly("asphalt", [(x0, h, z1), (x1, h, z1), (x1, h, z0), (x0, h, z0)], c, tile=2)
    for s in (-1, 1):
        for d in (-.16, .16): P(d - .06, d + .06, *sorted((s * 12.5, s * 150)), y); P(*sorted((s * 12.5, s * 150)), d - .06, d + .06, y)
        for q in (-3.5, 3.5):
            for k in range(22): a = 13 + k * 6; P(q - .07, q + .07, *sorted((s * a, s * (a + 2.6))), w); P(*sorted((s * a, s * (a + 2.6))), q - .07, q + .07, w)
        P(*((.4, 6.7) if s > 0 else (-6.7, -.4)), s * 12 - .2, s * 12 + .2, w); P(s * 12 - .2, s * 12 + .2, *((-6.7, -.4) if s > 0 else (.4, 6.7)), w)
        for k in range(10): a = -6.4 + k * 1.33; P(a, a + .72, s * 9.4 - 1.5, s * 9.4 + 1.5, w); P(s * 9.4 - 1.5, s * 9.4 + 1.5, a, a + .72, w)
def street():
    E0 = RW + SW # front line of the houses
    K = {(1, -1): ("plaster", "#2f9a8a", "#f4ead6"), (-1, -1): ("brick", "#b4503c", "#f4ead6"), (1, 1): ("brick", "#d58a5a", "#fff4e2"), (-1, 1): ("stone", "#f0dfbe", "#d9b8a0")}
    for sx in (-1, 1):
        for sz in (-1, 1): # corner house, then rows along both streets
            W, D = 17, 15; F = {(1, -1): 3, (-1, -1): 5, (1, 1): 4, (-1, 1): 3}[(sx, sz)]
            # corner at (sx*E0, sz*E0); front faces the crossing road along z (towards -sz)
            g.push(sx * E0 if (sx > 0) == (sz < 0) else sx * (E0 + W) if sz < 0 else sx * E0 + 0, 0, sz * E0, 0 if sz < 0 else math.pi)
            if sz < 0: g.pop(); g.push(E0 if sx > 0 else -E0 - W, 0, -E0, 0); building(W, D, F, corner="l" if sx > 0 else "r", kind=K[(sx, sz)])
            else: g.pop(); g.push(E0 + W if sx > 0 else -E0, 0, E0, math.pi); building(W, D, F, corner="r" if sx > 0 else "l", kind=K[(sx, sz)])
            g.pop(); x = E0 + W + .02
            while x < 118: w = R.uniform(11, 17); near = x < 70; g.push(sx * x if sx * sz < 0 and sx > 0 else -x - w if sz < 0 else (x + w if sx > 0 else -x), 0, sz * E0, 0 if sz < 0 else math.pi); building(w, 14, R.randint(2, 6), near=near); g.pop(); x += w + (.02 if R.random() < .8 else 3)
            z = E0 + D + .02 + 1.5
            while z < 128: w = R.uniform(11, 17); near = z < 75; g.push(sx * E0, 0, sz * (z + w) if (sx > 0) == (sz < 0) else sz * z, 0); g.pop(); a0, a1 = sorted((sz * z, sz * (z + w))); g.push(sx * E0, 0, a0 if sx > 0 else a1, -math.pi / 2 if sx > 0 else math.pi / 2); building(w, 14, R.randint(2, 6), near=near); g.pop(); z += w + (.02 if R.random() < .8 else 3)
            for k in range(8): d = 21 + k * 13.5; tree(sx * d, sz * (RW + 1.25), R.uniform(.9, 1.15)); tree(sx * (RW + 1.25), sz * d, R.uniform(.9, 1.15))
            for k in range(5): d = 15 + k * 24; lamp(sx * (d + 12), sz * (RW + .7), 0, -sz); lamp(sx * (RW + .7), sz * (d + 12), -sx, 0)
            for k in range(7): bits(sx * (17.5 + k * 8), sz * (RW + .75 + .9 * (k % 4 == 3)), (k * 3 + (sx > 0)) % 4); bits(sx * (RW + .75), sz * (17 + k * 8.3), (k + 2 * (sz > 0)) % 3)
def towers():
    for k in range(120):
        a, r = R.uniform(0, 6.283), R.uniform(150, 420); x, z = r * math.cos(a), r * math.sin(a); w, d, h = R.uniform(18, 34), R.uniform(18, 34), R.uniform(24, 60) + (R.random() < .45) * R.uniform(30, 90) * (r > 190)
        if min(abs(x), abs(z)) < 22: x, z = (x + 40 * (1 if x > 0 else -1), z) if abs(x) < 22 else (x, z + 40 * (1 if z > 0 else -1))
        t = R.choice(["far1", "far2", "far2", "far3"]); c = R.choice(["#d9a088", "#e8d8c0", "#c8d4e0", "#a8bccc", "#c98a70", "#dfe6ec", "#93a8bc"]); g.box(t, x, 0, z, w, h, d, c, tile=18, skip="bt"); g.poly("gravel", [(x - w / 2, h, z + d / 2), (x + w / 2, h, z + d / 2), (x + w / 2, h, z - d / 2), (x - w / 2, h, z - d / 2)], "#d8d2cc", tile=6); g.box("stone", x, h - .5, z, w + .8, 1.4, d + .8, c, skip="t"); g.box("metal", x + w * .1, h, z, w * .35, 4, d * .3, "#aab2bc")
    g.poly("gravel", [(-600, -.3, 600), (600, -.3, 600), (600, -.3, -600), (-600, -.3, -600)], "#b8b4bc", tile=20)
road(); skids(); street(); A = g.arrays(); q = "q" in sys.argv; bake(A, 8 if q else 32, 3.5, skip=("bulb",)); g.m = {}; towers(); T = g.arrays()
for k in T: A[k] = {c: (np.concatenate([A[k][c], T[k][c] + (len(A[k]["p"]) if c == "i" else 0)]) if k in A else T[k][c]) for c in "punci"}
save(A, "city.bin"); g.m = {}; lines(); save(g.arrays(), "lines.bin")
