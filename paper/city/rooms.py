"""Two interiors: the mayor's office (office.bin, with a model of the crossing on the desk, desk top at y .92) and the town hall (hall.bin). Floor y 0, open towards +z."""
from geo import *
import random; R = random.Random(8)
def shell(g, W, H, D, wall, floor, dado):
    g.poly("wood", [(-W, 0, 8), (W, 0, 8), (W, 0, -D), (-W, 0, -D)], floor, tile=2, nv=(24, 20)); g.poly("plaster", [(-W, H, -D), (W, H, -D), (W, H, 8), (-W, H, 8)], "#efe6dc", nv=(8, 8))
    for P in ([(-W, 0, 8), (-W, 0, -D), (-W, H, -D), (-W, H, 8)], [(W, 0, -D), (W, 0, 8), (W, H, 8), (W, H, -D)], [(-W, 0, -D), (W, 0, -D), (W, H, -D), (-W, H, -D)]): g.poly("plaster", P, wall, nv=(20, 14))
    g.box("wood", 0, 0, -D + .05, 2 * W, 1.05, .1, dado); g.box("wood", 0, 1.05, -D + .08, 2 * W, .09, .18, "#5a3424"); g.box("wood", 0, H - .28, -D + .1, 2 * W, .28, .22, "#f2e8d8")
    for x in np.arange(-W + .5, W, .9): g.box("wood", x, .16, -D + .11, .66, .74, .05, "#a5643c")
    for s in (-1, 1): g.box("wood", s * (W - .05), 0, 0, .1, 1.05, 16, dado)
def window(g, x, y, z, w, h, sky="#a9dcff"):
    g.poly("plain", [(x - w / 2, y, z), (x + w / 2, y, z), (x + w / 2, y + h, z), (x - w / 2, y + h, z)], sky)
    k = 0
    while k < 5: a = x - w / 2 + (k + .5) * w / 5; t = h * [.45, .7, .36, .6, .5][k]; g.poly("plain", [(a - w / 10, y, z + .01), (a + w / 10, y, z + .01), (a + w / 10, y + t, z + .01), (a - w / 10, y + t, z + .01)], ["#c0705c", "#8a94c8", "#d89a6a", "#7a86b8", "#b8685a"][k]); [g.poly("plain", [(a + q, y + r, z + .015), (a + q + w * .035, y + r, z + .015), (a + q + w * .035, y + r + .13, z + .015), (a + q, y + r + .13, z + .015)], "#ffe9b0") for q in (-w * .06, w * .025) for r in np.arange(.2, t - .15, .3)]; k += 1
    f = "#f7f0e4"
    for a in (x - w / 2, x, x + w / 2): g.box("wood", a, y - .05, z + .06, .1, h + .1, .12, f)
    for b in (y - .08, y + h * .6, y + h): g.box("wood", x, b, z + .06, w + .2, .1, .14, f)
    g.box("wood", x, y - .16, z + .14, w + .4, .09, .32, f)
def curtain(g, x, y, z, w, h, c):
    n = 7
    for k in range(n): g.cyl("plain", (x - w / 2 + (k + .5) * w / n, y, z + .05 * (k % 2)), (x - w / 2 + (k + .5) * w / n, y + h, z + .05 * (k % 2)), w / n * .62, c, n=9, cap=False)
# ---- office
g = Geo(); W, H, D = 5.0, 4.6, 3.6; shell(g, W, H, D, "#3f7a72", "#b87a4a", "#8a4e30"); window(g, 0, 1.25, -D + .06, 2.5, 2.5); [curtain(g, s * 1.62, .5, -D + .3, .72, 3.6, "#b0263c") for s in (-1, 1)]; g.cyl("metal", (-2.2, 4.12, -D + .3), (2.2, 4.12, -D + .3), .06, "#e8b84a", n=10)
for s in (-1, 1):
    g.box("wood", s * 3.6, 0, -D + .35, 1.7, 3.5, .5, "#7a4428", skip="f"); [g.box("wood", s * 3.6, y, -D + .4, 1.6, .07, .48, "#9a5c38") for y in (.1, .95, 1.75, 2.55, 3.4)]
    for y in (1.02, 1.82, 2.62):
        x = -.74
        while x < .7: w = R.uniform(.07, .15); g.box("plain", s * 3.6 + x + w / 2, y, -D + .42, w * .92, R.uniform(.42, .64), .34, R.choice(["#d8432f", "#4f82e0", "#f0b93a", "#5a9a4a", "#6a4a9a", "#e8dcc8", "#2f8a8a"])); x += w
for s in (-1, 1): g.cyl("metal", (s * 2.35, 0, -2.5), (s * 2.35, 2.7, -2.5), .035, "#e8b84a", n=8); g.ball("metal", (s * 2.35, 2.76, -2.5), .08, "#ffd86a"); [g.cyl("plain", (s * 2.35 + .07 * k, .75 + .1 * k, -2.46 + .03 * (k % 2)), (s * 2.35 + .03 * k, 2.6, -2.46), .07, "#d8323c" if s < 0 else "#2f62c4", n=8, cap=False) for k in range(-3, 4)]
g.cyl("plain", (0, 0, .6), (0, .015, .6), 3.0, "#a02a3e", n=40); g.cyl("plain", (0, .015, .6), (0, .02, .6), 2.7, "#d8a84a", n=40); g.cyl("plain", (0, .02, .6), (0, .026, .6), 2.55, "#8a2436", n=40)
g.box("wood", 0, .82, 0, 3.0, .1, 1.7, "#a8623a"); g.box("wood", 0, .12, .66, 2.7, .7, .08, "#8a4a2a"); [g.box("wood", x, .2, .72, .78, .52, .05, "#b87244") for x in (-.88, 0, .88)]; [g.box("wood", s * 1.3, 0, 0, .3, .82, 1.4, "#7a4026") for s in (-1, 1)]
y = .92; g.box("plain", 0, y, .1, 1.9, .03, 1.2, "#7ab85a"); a = y + .032
g.box("plain", 0, y, .1, 1.9, .034, .34, "#6a6874"); g.box("plain", 0, y, .1, .34, .0345, 1.2, "#6a6874")
for s in (-1, 1):
    [g.box("plain", s * (.27 + .11 * k), a, .1, .05, .006, .018, "#fff6e0") for k in range(6)]; [g.box("plain", 0, a, .1 + s * (.25 + .11 * k), .018, .006, .05, "#fff6e0") for k in range(3)]
for x, z, w, h, d, c in [(q[0], q[1], q[2], q[3] * .58, q[4], q[5]) for q in [(-.62, -.28, .34, .52, .24, "#c4523c"), (-.33, -.3, .18, .36, .2, "#e8c88a"), (.4, -.3, .26, .44, .2, "#6a86c8"), (.72, -.28, .26, .62, .24, "#d88a4a"), (-.72, .52, .3, .2, .2, "#e8dcc8")]]:
    g.box("brick" if c == "#c4523c" else "plaster", x, a, z, w, h, d, c, tile=.6); [g.box("plain", x + q, a + r, z + d / 2, w * .16, .055, .008, "#3a4a7a") for q in (-w * .28, 0, w * .28) for r in np.arange(.06, h - .07, .11)]
for x, z in [(.33, .5), (.58, .56), (-.36, .56), (.85, .5)]: g.cyl("wood", (x, a, z), (x, a + .07, z), .012, "#7a4a2a", n=6); g.ball("plain", (x, a + .12, z), .07, "#4fa84a", n=8, m=6)
g.box("plain", 1.25, .92, .3, .34, .16, .46, "#fffaf0"); g.box("plain", 1.25, 1.08, .3, .32, .02, .44, "#dfe8f4"); g.cyl("metal", (-1.24, .92, .25), (-1.24, .97, .25), .12, "#2a6a4a", n=16); g.cyl("metal", (-1.24, .97, .25), (-1.24, 1.4, .25), .02, "#e8b84a", n=8); g.cyl("metal", (-1.24, 1.38, .25), (-1.24, 1.52, .25), .2, "#2f9a6a", .1, n=16)
A = g.arrays(); bake(A, 40, 2.2, .85, skip=("bulb",)); save(A, "office.bin")
# ---- town hall
g = Geo(); W, H, D = 7.5, 6.4, 7.5; shell(g, W, H, D, "#e0b070", "#a86a40", "#7a4028")
for x in (-4.6, 0, 4.6): window(g, x, 2.0, -D + .06, 2.0, 3.0, "#ffd9a0"); [curtain(g, x + s * 1.3, 1.5, -D + .3, .5, 4.0, "#2f5a9a") for s in (-1, 1)]
for x in (-2.3, 2.3): g.cyl("stone", (x, 0, -D + .5), (x, 6.1, -D + .5), .28, "#f4ead8", n=18); g.box("stone", x, 5.8, -D + .5, .8, .35, .7, "#fff6e4"); g.box("stone", x, 0, -D + .5, .8, .3, .7, "#fff6e4")
for x in (-3.6, 3.6, 0):
    g.cyl("metal", (x, H, -2), (x, 5.2, -2), .025, "#3a2a20", n=6); g.cyl("metal", (x, 5.1, -2), (x, 5.2, -2), .72, "#e8b84a", n=22)
    for k in range(8): q = k * math.pi / 4; g.ball("bulb", (x + .66 * math.cos(q), 5.32, -2 + .66 * math.sin(q)), .1, "#fff0c0", n=8, m=6)
for r in range(4):
    z = -5.2 + 1.55 * r; y = .54 - .18 * r; g.box("wood", 0, 0, z, 12, max(.02, y), 1.55, "#8a5030") if y > 0 else None
    for x in np.arange(-4.8, 4.9, 1.2): g.box("wood", x, y + .42, z + .1, .72, .07, .6, "#c03a44"); g.box("wood", x, y + .49, z - .2, .72, .66, .08, "#c03a44"); [g.box("wood", x + a, y, z + b, .07, .42, .07, "#5a3020") for a in (-.3, .3) for b in (-.15, .35)]
g.box("plain", 0, 0, 1.6, 2.2, .012, 13, "#a82a3c")
A = g.arrays(); bake(A, 40, 2.4, .85, skip=("bulb",)); save(A, "hall.bin")
