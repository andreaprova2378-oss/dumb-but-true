"""The car on the roof. senate = the fancy building (front z 0, ridge along x at z 7, y 14.5); college = the building next door across the gap (x -15.5..-30); town, farm, old car in parts, derrick, stairwell + couch, dorm, study, stone landing with a door, fire engine, crate.
Metres of the film, x right, y up, the street is z < 0. python3 roof.py [name...]"""
import sys, random; from geo import *; from animals import loft
R = random.Random(5); PI = math.pi; CR, CR2, SL = "#f0dcb4", "#d4b88c", "#7484b4"
bx = lambda g, m, x, y, z, w, h, d, c, **k: g.box(m, x, y, z, w, h, d, c, **k)
def win(g, x, y, z, w, h, fr=CR, lit=True, s=-1):
    bx(g, "plain", x, y - .12, z + s * .08, w + .5, .16, .4, fr); bx(g, "plaster", x, y + h, z + s * .08, w + .5, .2, .36, fr); [bx(g, "plaster", x + u * (w / 2 + .1), y, z + s * .05, .2, h, .24, fr) for u in (-1, 1)]
    bx(g, "glasslit" if lit else "glass", x, y, z + s * .02, w, h, .06, "#ffe2a0" if lit else "#7a94b8"); bx(g, "plain", x, y, z + s * .07, .06, h, .05, fr); [bx(g, "plain", x, y + h * k / 3, z + s * .07, w, .06, .05, fr) for k in (1, 2)]
def roof(g, x0, x1, z0, z1, y0, y1, c, wall, n=(14, 6)):
    m = (z0 + z1) / 2; g.poly("slab", [(x1, y0, z0), (x0, y0, z0), (x0, y1, m), (x1, y1, m)], c, nv=n, tile=1.6); g.poly("slab", [(x0, y0, z1), (x1, y0, z1), (x1, y1, m), (x0, y1, m)], c, nv=n, tile=1.6); q = (y0 + y1) / 2
    g.poly("plaster", [(x1, y0, z1), (x1, y0, z0), (x1, y1, m), (x1, q, (m + z1) / 2)], wall); g.poly("plaster", [(x0, y0, z0), (x0, y0, z1), (x0, y1, m), (x0, q, (m + z0) / 2)], wall)
def senate():
    g = Geo(); bx(g, "slab", 0, 0, 7, 27, .9, 15, CR2); bx(g, "plain", 0, .9, 7, 26, 10.1, 14, CR); bx(g, "plain", 0, 5.7, 7, 26.5, .3, 14.5, CR2); bx(g, "plain", 0, 10.5, 7, 27, .35, 15, CR2); bx(g, "plain", 0, 10.85, 7, 27.4, .22, 15.4, CR); roof(g, -13.3, 13.3, -.2, 14.2, 11.05, 14.5, SL, CR)
    for k in range(9): # tiles in rows, so the slope reads
        u = (k + 1) / 10; y, z = 11.05 + 3.45 * u, -.2 + 7.2 * u; [bx(g, "plain", 0, y - .02, zz, 26.6, .05, .10, "#5a6896") for zz in (z, 14 - z)]
    bx(g, "slab", 0, 14.42, 7, 26.8, .16, .34, "#a8b4d4")
    for k in range(9):
        x = -12 + 3 * k; bx(g, "plain", x, .9, -.12, .62, 9.3, .3, "#fbf2dc"); bx(g, "plain", x, 10.0, -.18, .9, .5, .5, "#fbf2dc"); bx(g, "plain", x, .9, -.18, .9, .4, .5, CR2)
        if k < 8 and k not in (3, 4): win(g, x + 1.5, 1.7, 0, 1.3, 2.9, "#fbf2dc", k % 3 == 1); 
        if k < 8: win(g, x + 1.5, 6.6, 0, 1.3, 2.6, "#fbf2dc", False)
    bx(g, "wood", 0, .9, -.1, 2.2, 3.8, .2, "#6a3a34"); bx(g, "plain", 0, 4.7, -.3, 3.6, .4, 1.0, "#fbf2dc"); [g.cyl("plain", (s * 1.45, .9, -.5), (s * 1.45, 4.7, -.5), .22, "#fbf2dc", .18, n=12) for s in (-1, 1)]; [bx(g, "slab", 0, 0, -.9 - .35 * k, 4.4, .75 - .22 * k, .8, CR2) for k in range(3)]
    for x in np.arange(-13.2, 13.3, .55): g.cyl("plain", (x, 11.07, -.45), (x, 11.6, -.45), .1, "#fbf2dc", .07, n=6)
    bx(g, "plain", 0, 11.6, -.45, 27.2, .14, .34, "#fbf2dc"); [bx(g, "plain", x, 11.07, -.45, .5, .95, .5, "#fbf2dc") for x in (-13.3, -6.6, 0, 6.6, 13.3)]; [g.ball("plain", (x, 12.25, -.45), .26, "#fbf2dc", 10, 7) for x in (-13.3, 0, 13.3)]; return g
def college():
    g = Geo(); C, T = "#c8785a", "#f0dcc0"; x0 = -22.8; bx(g, "brick", x0, 0, 6, 14.6, 12.2, 12, C); bx(g, "slab", x0, 12.2, 6, 14.9, .22, 12.3, "#b8a890")
    for s in (-.0, 12.0): [bx(g, "plaster", x, 12.42, s, .9, .7, .35, T) for x in np.arange(-29.6, -15.4, 1.5)]
    [bx(g, "plaster", -30, 12.42, z, .35, .7, .9, T) for z in np.arange(.8, 12, 1.5)]; [bx(g, "plaster", -15.6, 12.42, z, .35, .5, 2.4, T) for z in (1.4, 10.6)]
    for j in range(3):
        for k in range(4): win(g, -28 + 3.4 * k, 1.5 + 3.6 * j, 0, 1.2, 2.0, T, (j + k) % 3 == 0)
    for y in (2.5, 6.1, 9.7): bx(g, "glasslit", -15.47, y, 5, .06, 1.6, 1.0, "#ffe2a0"); bx(g, "plaster", -15.45, y - .15, 5, .2, .15, 1.4, T)
    for x, z in ((-27, 8), (-20.5, 9)): bx(g, "brick", x, 12.4, z, 1.5, 2.6, 1.0, "#a85a44"); bx(g, "plaster", x, 15, z, 1.8, .2, 1.3, T); [g.cyl("plain", (x + u, 15.2, z), (x + u, 15.9, z), .2, "#d8906a", .16, n=9) for u in (-.4, .4)]
    x, z = -28.4, 1.4; g.cyl("plaster", (x, 0, z), (x, 16, z), 1.7, "#e4c8a4", n=10); g.cyl("slab", (x, 16, z), (x, 20, z), 2.0, "#5a7a8a", .05, n=10); [bx(g, "glasslit", x, y, z - 1.66, .6, 1.4, .1, "#ffe2a0") for y in (4, 8.5, 13)]; return g
def town():
    g = Geo(); R.seed(5); g.poly("slab", [(-130, -.02, 130), (130, -.02, 130), (130, -.02, -110), (-130, -.02, -110)], "#c4b8a8", nv=(40, 36), tile=2.4); g.poly("leaf", [(-12.5, .03, -2), (12.5, .03, -2), (12.5, .03, -7.4), (-12.5, .03, -7.4)], "#7ac05a", nv=(10, 4)); bx(g, "slab", 0, .031, -4.7, 3.2, .02, 5.6, "#e0d2ba"); g.poly("gravel", [(-60, .012, -8.6), (60, .012, -8.6), (60, .012, -13.4), (-60, .012, -13.4)], "#8a8494", nv=(24, 3))
    for x in np.arange(-12.4, 12.5, .5): abs(x) > 1.7 and g.cyl("plain", (x, 0, -7.5), (x, 1.05, -7.5), .035, "#2e2a44", n=5)
    [bx(g, "plain", s * 7.1, y, -7.5, 10.7, .05, .06, "#2e2a44") for s in (-1, 1) for y in (.2, .9)]
    for x in (-13.6, -4.5, 4.5, 14): g.cyl("plain", (x, 0, -8.1), (x, 3.5, -8.1), .07, "#2e2a44", .05, n=8); g.cyl("bulb", (x, 3.5, -8.1), (x, 4.0, -8.1), .16, "#ffe2a0", .24, n=8); g.cyl("plain", (x, 4.0, -8.1), (x, 4.3, -8.1), .3, "#2e2a44", .03, n=8)
    P = ["#e8b48a", "#d89a84", "#f0d8a8", "#b8a8c8", "#d8b8a0", "#9ab4b8"]
    for z, s in ((-27, 1), (27, -1), (44, -1)):
        x = -52
        while x < 52:
            w, h = 5 + 2.5 * R.random(), 5 + 4 * R.random() + (2 if z > 40 else 0); c = P[R.randrange(6)]; bx(g, "plaster", x + w / 2, 0, z, w - .1, h, 6, c); roof(g, x, x + w - .1, z - 3.3, z + 3.3, h, h + 2.2, R.choice(["#a8584a", "#6a6a94", "#8a5a5a"]), c, (4, 2))
            for j in range(int(h / 2.6)): [win(g, x + w * u, 1.0 + 2.6 * j, z + s * 3, .9, 1.4, "#f8ecd8", R.random() > .55, s) for u in (.27, .73)]
            x += w
    def far(n, step, ry, x0, z0, lo, hi): # plain house rows that close every view: a front with lit windows, a gable roof, a chimney
        for k in range(n):
            w = step * (.92 + .1 * R.random()); h = lo + (hi - lo) * R.random(); c = P[R.randrange(6)]; g.push(x0 + math.cos(ry) * k * step, 0, z0 - math.sin(ry) * k * step, ry); bx(g, "plaster", 0, 0, 0, w, h, 7, c); roof(g, -w / 2 - .2, w / 2 + .2, -3.9, 3.9, h, h + 2.6, R.choice(["#a8584a", "#6a6a94", "#8a5a5a", "#5a7a86"]), c, (2, 1)); bx(g, "brick", w * .28, h + 1, .8, .8, 2.6, .8, "#a85a44")
            [bx(g, "glasslit" if R.random() > .5 else "glass", w * u, 1.2 + 2.7 * j, -3.53, 1.0, 1.5, .06, "#ffe2a0" if R.random() > .4 else "#7a94b8") for j in range(int((h - .6) / 2.7)) for u in (-.3, 0, .3)]; bx(g, "wood", w * .3, 0, -3.55, 1.1, 2.3, .1, R.choice(["#6a3a34", "#3a5a6a", "#4a6a4a"])); g.pop()
    far(9, 7.2, -PI / 2, -57, -28, 7, 12); far(9, 7.2, PI / 2, 57, 30, 7, 12) # the two ends of the street: fronts look at the middle
    far(16, 8.5, -PI / 2, -84, -62, 10, 17); far(16, 8.5, PI / 2, 84, 66, 10, 17); far(16, 8.2, 0, -62, 66, 9, 15); far(16, 8.2, PI, 62, -48, 9, 15)
    for x, z, r in ((-120, 40, 40), (-118, -40, 34), (120, 30, 44), (118, -46, 36), (-50, 122, 46), (30, 126, 52), (90, 104, 38), (-100, 100, 40), (0, -106, 44), (-70, -96, 36), (74, -98, 38)): g.ball("leaf", (x, -r * .1, z), r, R.choice(["#6a9a6a", "#5a8a76", "#7aa86a"]), 14, 6, .55, .1, int(r))
    for x, z in ((-46, -15), (-40, -7), (-34, -15.5), (46, -15), (40, -7), (30, -15.5), (-26, -15.5)): g.cyl("wood", (x, 0, z), (x, 2.6, z), .28, "#7a5444", .2, n=8); [g.ball("leaf", (x + a, 3.5 + b, z + c), q, k, 9, 6, .9, .25, 4) for a, b, c, q, k in ((0, 0, 0, 1.6, "#5aa04e"), (.8, .8, .3, 1.2, "#6cb45a"), (-.8, .9, -.2, 1.2, "#7cc46a"))]
    for x in (-44, -34, -24, 24, 34, 44): g.cyl("plain", (x, 0, -8.1), (x, 3.5, -8.1), .07, "#2e2a44", .05, n=8); g.cyl("bulb", (x, 3.5, -8.1), (x, 4.0, -8.1), .16, "#ffe2a0", .24, n=8)
    for x, z, h in ((30, 34, 26), (-34, 36, 22), (4, 38, 24)): # spires
        bx(g, "stone", x, 0, z, 5, h * .62, 5, "#ddcfc0"); g.cyl("slab", (x, h * .62, z), (x, h, z), 2.9, "#7a8aa8", .05, n=8); [g.cyl("stone", (x + a * 2.4, h * .6, z + b * 2.4), (x + a * 2.4, h * .78, z + b * 2.4), .45, "#ddcfc0", .03, n=6) for a in (-1, 1) for b in (-1, 1)]; bx(g, "glasslit", x, h * .36, z - 2.52, 1.4, 4, .1, "#ffe2a0")
    for x, z in ((17, -4), (-33, -4), (18, 12), (22, 2)): g.cyl("wood", (x, 0, z), (x, 2.6, z), .3, "#7a5444", .2, n=8); [g.ball("leaf", (x + a, 3.6 + b, z + c), r, k, 9, 6, .9, .25, 3) for a, b, c, r, k in ((0, 0, 0, 1.7, "#5aa04e"), (.9, .8, .3, 1.3, "#6cb45a"), (-.8, 1.0, -.2, 1.3, "#7cc46a"))]
    return g
Y, K, BL = "#f4b42e", "#2c2840", "#bfe0f0"
def aus_body(): # chassis, bonnet, wings; nose +z, wheels at z 1.0 / -.95, x .62
    g = Geo(); bx(g, "plain", 0, .34, .05, .9, .16, 2.7, K); loft(g, [(0, .78, .42, .56, .42), (0, .78, .95, .50, .40), (0, .76, 1.36, .40, .36)], Y, 12); bx(g, "metal", 0, .48, 1.38, .58, .66, .07, "#e4e8f0"); [bx(g, "plain", -.22 + .088 * k, .53, 1.43, .03, .56, .02, K) for k in range(6)]; g.ball("metal", (0, 1.19, 1.38), .06, "#e4e8f0", 8, 6)
    [bx(g, "plain", s * .5, .74, .55 + .1 * k, .06, .24, .04, "#c88a1e") for s in (-1, 1) for k in range(4)]; bx(g, "plain", 0, .5, -.42, 1.2, .5, 1.66, Y); bx(g, "metal", 0, .36, 1.66, 1.45, .10, .06, "#e4e8f0"); bx(g, "metal", 0, .4, -1.42, 1.35, .10, .06, "#e4e8f0")
    for s in (-1, 1):
        for z in (1.0, -.95): # wing: an arch over the wheel
            for k in range(6): a, b = PI * (.02 + .16 * k), PI * (.02 + .16 * (k + 1)); f = lambda t, x, r: (s * x, .36 + r * math.sin(t), z + r * math.cos(t)); P = [f(a, .47, .46), f(b, .47, .46), f(b, .80, .46), f(a, .80, .46)]; g.poly("plain", P if s < 0 else P[::-1], K); g.poly("plain", P[::-1] if s < 0 else P, K)
        bx(g, "plain", s * .66, .32, .03, .28, .05, 1.1, K); g.cyl("metal", (s * .46, 1.0, 1.24), (s * .46, 1.0, 1.42), .10, "#e4e8f0", .16, n=12); g.cyl("metal", (s * .46, 1.0, 1.42), (s * .46, 1.0, 1.455), .175, "#c8ccd8", .165, n=16); g.cyl("plain", (s * .46, 1.0, 1.45), (s * .46, 1.0, 1.47), .14, "#ffe9a0", .11, n=16); bx(g, "plain", s * .46, .985, 1.472, .22, .02, .01, "#e8b84a")
    bx(g, "plain", 0, .52, 1.70, .46, .15, .02, "#fdf8ea"); [bx(g, "plain", u, .555, 1.713, .05, .08, .01, "#24305a") for u in (-.15, -.07, .02, .1, .17)]; bx(g, "plain", .4, .55, -1.45, .34, .13, .02, "#fdf8ea"); [bx(g, "metal", s * .33, .80 + .0 * s, .9, .03, .05, .5, "#e4e8f0") for s in (-1, 1)]; [bx(g, "plain", s * .605, .97, -.42, .02, .035, 1.66, "#c88a1e") for s in (-1, 1)]; g.cyl("plain", (0, .85, -1.28), (0, .85, -1.42), .33, K, n=14); g.cyl("metal", (0, .85, -1.42), (0, .85, -1.45), .16, "#e4e8f0", n=10); return g
def aus_cab(): # doors, windows, top; lifts off when it is taken to pieces
    g = Geo(); bx(g, "plain", 0, 1.0, -.42, 1.2, .16, 1.66, Y); [bx(g, "plain", s * .57, 1.12, z, .07, .5, .08, Y) for s in (-1, 1) for z in (.36, -.36, -1.2)]; bx(g, "plain", 0, 1.6, -.42, 1.3, .1, 1.82, K); bx(g, "plain", 0, 1.69, -.42, 1.1, .05, 1.55, "#3e3858"); [bx(g, "glass", s * .575, 1.16, z, .03, .44, w, BL) for s in (-1, 1) for z, w in ((0, .66), (-.78, .78))]; bx(g, "glass", 0, 1.16, .37, 1.08, .44, .03, BL); bx(g, "glass", 0, 1.2, -1.22, .7, .34, .03, BL); [bx(g, "plain", s * .612, .52, z, .02, .9, .03, "#c88a1e") for s in (-1, 1) for z in (.34, -.36)]; [bx(g, "metal", s * .64, .95, -.26, .05, .04, .14, "#e4e8f0") for s in (-1, 1)]; return g
def aus_wheel(): # axis x
    g = Geo(); n = 16; [g.cyl("plain", (0, .31 * math.sin(a), .31 * math.cos(a)), (0, .31 * math.sin(a + 2 * PI / n), .31 * math.cos(a + 2 * PI / n)), .055, K, n=7, cap=False) for a in np.arange(n) * 2 * PI / n]; g.cyl("metal", (-.05, 0, 0), (.05, 0, 0), .09, "#e4e8f0", n=10); [g.cyl("plain", (0, 0, 0), (0, .29 * math.sin(a), .29 * math.cos(a)), .018, "#e2483d", n=5) for a in np.arange(10) * PI / 5]; return g
def farm():
    g = Geo(); R.seed(2); g.poly("leaf", [(-50, 0, 90), (50, 0, 90), (50, 0, -20), (-50, 0, -20)], "#8acc5a", nv=(20, 20), tile=3); bx(g, "wood", 4.5, 0, 13, 9, 5, 7, "#c84a3a"); roof(g, -.4, 9.4, 9, 17, 5, 8.4, "#6a4a5a", "#c84a3a", (6, 3)); bx(g, "wood", 4.5, 0, 9.42, 3.2, 3.6, .12, "#8a2e2a"); [bx(g, "wood", 4.5 + u, 0, 9.33, .16, 3.6, .1, "#fbf2dc") for u in (-1.6, 0, 1.6)]; bx(g, "wood", 4.5, 3.6, 9.33, 3.4, .16, .1, "#fbf2dc")
    for k in range(14): x = -13 + 2 * k; [bx(g, "wood", x, 0, 8.4, .16, 1.2, .16, "#e8d4b0"), k < 13 and bx(g, "wood", x + 1, .4, 8.4, 2, .12, .06, "#e8d4b0"), k < 13 and bx(g, "wood", x + 1, .85, 8.4, 2, .12, .06, "#e8d4b0")]
    for k in range(5): x, z = -9 + 1.7 * (k % 3), 11 + 2 * (k // 3); g.cyl("plain", (x - .7, .75, z), (x + .7, .75, z), .75, "#f0c85a", n=14)
    for k in range(26): x, z = -40 + 80 * R.random(), 34 + 40 * R.random(); g.ball("leaf", (x, 2.2, z), 3 + 2 * R.random(), R.choice(["#4a9a5a", "#62ac5e", "#3a8a62"]), 8, 5, 1, .2, k)
    for k in range(70): x, z = -7 + 14 * R.random(), -1 + 8 * R.random(); [g.cyl("plain", (x, 0, z), (x + .1 * u, .28 + .3 * R.random(), z), .025, "#5aa84a", .004, n=4, cap=False) for u in (-1, 0, 1)]
    return g
def derrick(): # A-frame, feet at y 0, head (0, 4, -1.6): leans out over the edge
    g = Geo(); P = "#d8b48a"; H = (0, 4, -1.6)
    for s in (-1, 1): g.cyl("wood", (s * 1.25, 0, 0), (s * -.12, 4.25, -1.7), .075, P, n=8); g.cyl("wood", (s * .3, .1, 2.6), (0, 4, -1.6), .06, P, n=8)
    g.cyl("wood", (-1.0, .95, -.35), (1.0, .95, -.35), .06, P, n=8); g.cyl("wood", (-.72, 1.9, -.75), (.72, 1.9, -.75), .05, P, n=8); [g.cyl("plain", (s * .0 - .16, 3.98 + .1 * s, -1.6), (.16, 3.98 + .1 * s, -1.6), .13, "#f0e0c0", n=8) for s in (-1, 1)]; g.cyl("metal", (-.05, 3.7, -1.7), (.05, 3.7, -1.7), .2, "#4a5474", n=14); return g
def stairs(): # climbs to +z, walls 1.9 apart
    g = Geo()
    for k in range(9): bx(g, "wood", 0, 0, .3 + .34 * k, 1.9, .2 + .2 * k, .36, "#a8683c"); bx(g, "plain", 0, .2 + .2 * k, .3 + .34 * k, 1.0, .02, .36, "#c83a4a")
    bx(g, "wood", 0, 0, 4.3, 1.9, 2.0, 2, "#a8683c"); [g.cyl("wood", (s * .88, 1.0, .1), (s * .88, 2.9, 3.4), .04, "#6a3a2a", n=7) for s in (-1, 1)]; return g
def stairw(): # the walls alone, for the shot where the stairs are gone
    g = Geo(); W = "#8ab4a8"; bx(g, "plaster", 0, -8, 5.2, 2.1, 14, .1, W); [bx(g, "plaster", s * 1.0, -8, 2, .1, 14, 7.4, W) for s in (-1, 1)]; bx(g, "wood", 0, -.1, -1.0, 1.9, .1, 2.2, "#8a5a3a"); bx(g, "wood", 0, 3.6, 5.12, .8, .9, .05, "#d8a83c"); bx(g, "plain", 0, 3.68, 5.08, .64, .74, .04, "#7ab0d0"); return g
def couch():
    g = Geo(); C = "#e2584a"; D = "#b83a3e"; bx(g, "plain", 0, .18, 0, 2.3, .34, .85, C); bx(g, "plain", 0, .4, .36, 2.3, .7, .24, C); [bx(g, "plain", s * 1.12, .18, 0, .24, .62, .9, D) for s in (-1, 1)]; [bx(g, "plain", s * .52, .52, -.06, .98, .16, .72, "#f0786a") for s in (-1, 1)]; [g.cyl("wood", (a * 1.05, 0, b * .34), (a * 1.05, .2, b * .34), .05, "#5a3a2a", n=6) for a in (-1, 1) for b in (-1, 1)]; return g
def dorm(): # look to +z: two beds with the head on the wall, window in the middle
    g = Geo(); W = "#5a78a8"; bx(g, "wood", 0, -.1, 1.5, 7, .1, 7, "#9a6240"); [bx(g, "plaster", s * 2.15, 0, 4, 2.7, 4, .15, W) for s in (-1, 1)]; bx(g, "plaster", 0, 0, 4, 1.6, 1.25, .15, W); bx(g, "plaster", 0, 3.2, 4, 1.6, .8, .15, W); [bx(g, "plaster", s * 3.45, 0, 1.5, .1, 4, 5, W) for s in (-1, 1)]
    [bx(g, "wood", x, 1.25, 3.9, .1, 1.95, .12, "#fbf2dc") for x in (-.8, 0, .8)]; [bx(g, "wood", 0, y, 3.9, 1.7, .1, .14, "#fbf2dc") for y in (1.2, 2.2, 3.15)]; [bx(g, "plain", s * 1.02, 1.0, 3.85, .42, 2.4, .08, "#d8543a") for s in (-1, 1)]; bx(g, "plain", 0, .0, 1.4, 1.1, .02, 2.6, "#d8a83c")
    for s in (-1, 1): x = s * 1.32; bx(g, "wood", x, 0, 3.8, 1.35, 1.35, .1, "#7a4a34"); bx(g, "wood", x, 0, 1.3, 1.35, .42, .1, "#7a4a34"); bx(g, "wood", x, .2, 2.55, 1.25, .16, 2.45, "#7a4a34"); bx(g, "plain", x, .36, 2.55, 1.2, .22, 2.4, "#fbf6ff")
    return g
def study():
    g = Geo(); W = "#4a6a5a"; bx(g, "wood", 0, -.1, 0, 8, .1, 8, "#8a5638"); bx(g, "plaster", 0, 0, 3.6, 8, 4.4, .15, W); bx(g, "wood", 0, 0, 3.5, 8, 1.0, .08, "#6a4030"); R.seed(9)
    for x in (-2.3, 2.3):
        bx(g, "wood", x, 0, 3.4, 2.0, 3.8, .12, "#4a2c24"); [bx(g, "wood", x + s * 1.0, 0, 3.2, .1, 3.8, .5, "#7a4a34") for s in (-1, 1)]
        for j in range(5):
            bx(g, "wood", x, .1 + .75 * j, 3.2, 2.0, .07, .5, "#7a4a34"); u = -.92
            while u < .86 and j < 5: w = .07 + .09 * R.random(); h = .42 + .2 * R.random(); j < 4 and R.random() > .08 and bx(g, "plain", x + u + w / 2, .17 + .75 * j, 3.15, w * .92, h, .34, R.choice(["#c8463a", "#e8b03c", "#3a6a9a", "#f0e0c0", "#7a4a8a", "#4a8a6a"])); u += w
    bx(g, "stone", 0, 0, 3.3, 2.0, 1.5, .5, "#d8c8b4"); bx(g, "plain", 0, 0, 3.03, 1.2, 1.05, .04, "#1c1424"); bx(g, "wood", 0, 1.5, 3.25, 2.3, .14, .7, "#6a4030"); [g.cyl("wood", (-.4, .1 + .1 * k, 2.95), (.4, .12 + .1 * k, 2.98), .07, "#7a4a30", n=7) for k in range(2)]; g.cyl("metal", (.8, 1.64, 3.2), (.8, 1.95, 3.2), .1, "#f0c040", .14, n=10); g.cyl("metal", (-.75, 1.64, 3.2), (-.75, 1.9, 3.2), .05, "#f0c040", n=8); g.cyl("plain", (-.75, 1.9, 3.2), (-.75, 2.15, 3.2), .035, "#fbf6ff", n=8); return g
def landing(): # stone staircase landing: number 7 door at x 0, z 2; stairs down on the left (+x)
    g = Geo(); S = "#c8b8a4"; bx(g, "slab", 0, -.1, 0, 8, .1, 6, "#b8a898"); bx(g, "stone", -2.35, 0, 2.1, 3.5, 4.2, .3, S); bx(g, "stone", 2.35, 0, 2.1, 3.5, 4.2, .3, S); bx(g, "stone", 0, 2.35, 2.1, 1.3, 1.9, .3, S); [bx(g, "plaster", s * .66, 0, 1.92, .18, 2.45, .16, "#f0e2c8") for s in (-1, 1)]; bx(g, "plaster", 0, 2.35, 1.92, 1.5, .2, .18, "#f0e2c8")
    bx(g, "stone", -3.6, 0, 0, .3, 4.2, 5, S); bx(g, "stone", 3.6, 0, 0, .3, 4.2, 5, S); [bx(g, "wood", s * 2.0, 0, 1.9, .9, 2.2, .08, "#5a7a9a") for s in (-1, 1)]; [g.ball("metal", (s * 2.0 - .32, 1.05, 1.82), .05, "#f0c040", 8, 6) for s in (-1, 1)]; bx(g, "plain", 0, .0, .9, 1.1, .03, .7, "#a83a3a"); bx(g, "plain", 0, 0, 5, 1.3, 3, .1, "#ffcf8a"); return g
def door(): # hinge at x 0, leaf to -x
    g = Geo(); bx(g, "wood", -.57, 0, 0, 1.12, 2.33, .09, "#c8463a"); [bx(g, "wood", -.57 + u, y, -.06, .4, .8, .04, "#a83430") for u in (-.25, .25) for y in (.2, 1.25)]; g.ball("metal", (-1.0, 1.08, -.1), .055, "#f0c040", 8, 6); return g
def crate():
    g = Geo(); [bx(g, "wood", 0, y, z, .9, .12, .03, "#d8a868") for y in (.02, .17, .32) for z in (-.3, .3)]; [bx(g, "wood", s * .45, y, 0, .03, .12, .6, "#d8a868") for y in (.02, .17, .32) for s in (-1, 1)]; bx(g, "wood", 0, 0, 0, .9, .03, .6, "#b88848")
    for i in range(4):
        for j in range(2): x, z = -.31 + .205 * i, -.14 + .28 * j; g.cyl("glass", (x, .05, z), (x, .42, z), .085, "#3a8a5a", n=10); g.cyl("glass", (x, .42, z), (x, .56, z), .085, "#3a8a5a", .035, n=10); g.cyl("metal", (x, .54, z), (x, .70, z), .045, "#f4c83c", n=8)
    return g
def engine(): # fire engine, nose +z, 6 m
    g = Geo(); C = "#e2382e"; bx(g, "plain", 0, .5, -.7, 2.0, 1.1, 4.3, C); bx(g, "plain", 0, .5, 2.1, 1.9, 1.0, 1.4, C); bx(g, "plain", 0, 1.5, 1.75, 1.8, .75, .9, C); bx(g, "glass", 0, 1.55, 2.22, 1.6, .55, .04, BL); [bx(g, "glass", s * .91, 1.55, 1.75, .03, .5, .6, BL) for s in (-1, 1)]; bx(g, "plain", 0, .8, -.7, 2.04, .12, 4.34, "#fbf2dc"); bx(g, "metal", 0, .55, 2.83, 1.2, .8, .06, "#e4e8f0")
    [g.cyl("bulb", (s * .72, 1.0, 2.8), (s * .72, 1.0, 2.88), .16, "#fff6d0", n=12) for s in (-1, 1)]; [g.cyl("plain", (s * .8, .42, z), (s * 1.02, .42, z), .42, K, n=16) for s in (-1, 1) for z in (1.9, -1.7)]; [g.cyl("metal", (s * 1.0, .42, z), (s * 1.05, .42, z), .2, "#e4e8f0", n=10) for s in (-1, 1) for z in (1.9, -1.7)]
    [bx(g, "wood", s * .3, 2.0, -.6, .08, .1, 5, "#f0d8a0") for s in (-1, 1)]; [bx(g, "wood", 0, 2.02, -3 + .4 * k, .6, .05, .06, "#f0d8a0") for k in range(13)]; [bx(g, "metal", 0, 1.6, z, .8, .42, .08, "#8a94a4") for z in (-2.4, .8)]; g.cyl("bulb", (0, 2.25, 1.75), (0, 2.5, 1.75), .15, "#5ab4ff", n=10); return g
M = {k: v for k, v in list(globals().items()) if k in ("senate", "college", "town", "aus_body", "aus_cab", "aus_wheel", "farm", "derrick", "stairs", "stairw", "couch", "dorm", "study", "landing", "door", "crate", "engine")}
if __name__ == "__main__":
    for n in sys.argv[1:] or M: A = M[n]().arrays(); bake(A, 16, 1.6 if n in ("senate", "college", "town", "farm") else .5, .7, skip=("bulb",)); save(A, "rf_" + n + ".bin")
