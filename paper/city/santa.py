"""Christmas places (25/12): living room, view outside its window, town with snowy roofs, snow field, three odd chimneys, North Pole at sunrise, beach. python3 santa.py [name...]"""
import sys, random; from smooth import *; from kitp import wb, lampost, armchair, lite; from deer import gift, bear, GOLD, RED
R = random.Random(7); SN, SN2, IC = "#eef4ff", "#cfdcfa", "#d8ecff"; COL = ["#ff4a3c", "#ffd23c", "#4ade6a", "#4ab8ff", "#ff6ad0"]
LOW = False # town: the houses are small in the picture, so plain boxes instead of chamfered ones
_wb = wb
def wb(g, m, x, y, z, w, h, d, col, r=.03, edge=.28, top=None): g.box(m, x, y, z, w, h, d, lite(col, .1), skip="b") if LOW else _wb(g, m, x, y, z, w, h, d, col, r, edge, top)
def snow(g, x, y, z, w, h, d, r=None): wb(g, "plain", x, y, z, w, h, d, SN, r or min(h * .45, .12), .3)
def lights(g, a, b, sag=.15, n=8, k=0, r=.05, wire=True): # string of coloured bulbs from a to b
    a, b = np.array(a, float), np.array(b, float); f = lambda t: a + (b - a) * t - np.array([0, sag * 4 * t * (1 - t), 0])
    if wire: tube(g, [f(t) for t in (0, .25, .5, .75, 1)], .010, "#1f3a34", 4, 2, cap=False)
    for i in range(n): p = f((i + .5) / n); g.ball("glow", (p[0], p[1] - r * .9, p[2]), r, COL[(i + k) % 5], 4 if LOW else 6, 2 if LOW else 5, 1.3)
def icicles(g, x0, x1, y, z, n=9):
    if LOW: return
    for i in range(n): x = x0 + (x1 - x0) * (i + .5) / n; h = .12 + .22 * R.random(); g.cyl("plain", (x, y, z), (x, y - h, z), .035, IC, .003, n=5)
def pine(g, x, z, s=1.0, y=0, n=3, m=9, li=False):
    g.cyl("wood", (x, y, z), (x, y + .5 * s, z), .13 * s, "#5a3a34", n=6)
    for k in range(n):
        q = k / n; r, y0, h = (1.05 - .72 * q) * s, y + (.40 + 1.65 * q) * s * (3 / n) ** 0, 1.15 * s * (1 - .25 * q); a = R.random(); ring = lambda rr, yy, w: [[x + rr * (1 + w * (-1) ** i) * math.cos(a + 2 * PI * i / (2 * m)), yy - (.10 * s if w and i % 2 == 0 else 0), z + rr * (1 + w * (-1) ** i) * math.sin(a + 2 * PI * i / (2 * m))] for i in range(2 * m + 1)]
        grid(g, "leaf", [ring(r, y0, .10), ring(r * .55, y0 + h * .45, .05), ring(.02, y0 + h, 0)], "#2c6a5c", ctr=[(x, y0, z)] * 3, wrap=True); grid(g, "plain", [ring(r * .80, y0 + h * .235, .12), ring(r * .50, y0 + h * .53, .05), ring(.03, y0 + h * 1.03, 0)], SN, ctr=[(x, y0, z)] * 3, wrap=True); grid(g, "plain", [ring(r, y0, .10), ring(.05, y0 + .15 * s, 0)], "#16403c", ctr=[(x, y0 + 5, z)] * 2, wrap=True)
        if li: [g.ball("glow", (x + r * .97 * math.cos(b), y0 + .02 + .05 * math.sin(3 * b), z + r * .97 * math.sin(b)), .055 * s ** .5, COL[(i + k) % 5], 6, 5) for i, b in enumerate(np.arange(0, 2 * PI, 2 * PI / max(5, 11 - 2 * k)))]
def pane(g, x, y, z, w, h, s=-1, fr="#fff6e6", col="#ffe2a0"): # lit window on a wall that looks to s*z
    g.box("glasslit", x, y, z + s * .02, w, h, .05, col); [wb(g, "plain", x + u * (w / 2 + .04), y - .04, z + s * .06, .10, h + .10, .12, fr, .02) for u in (-1, 1)]; wb(g, "plain", x, y + h, z + s * .06, w + .24, .12, .16, fr, .02); wb(g, "plain", x, y - .12, z + s * .10, w + .30, .12, .24, fr, .02); snow(g, x, y - .02, z + s * .12, w + .26, .10, .20, .04); wb(g, "plain", x, y, z + s * .06, .05, h, .05, fr, .01); wb(g, "plain", x, y + h * .5, z + s * .06, w, .05, .05, fr, .01)
def wreath(g, x, y, z, r=.3, s=-1):
    if LOW: g.cyl("plain", (x, y, z), (x, y, z + s * .10), r, "#2f7a4a", n=8); g.box("plain", x, y - r, z + s * .1, .15, .12, .08, RED); return
    tube(g, [(x + r * math.cos(a), y + r * math.sin(a), z + s * .06) for a in np.linspace(0, 2 * PI, 13)], .075, "#2f7a4a", 7, 2, cap=False); [g.ball("plain", (x + r * math.cos(a), y + r * math.sin(a), z + s * .13), .035, RED, 6, 5) for a in np.arange(7) * .9]; [ell(g, (x + u * .10, y - r, z + s * .15), (.10, .07, .04), RED, 8, 6) for u in (-1, 1)]
def chim(g, x, y, z, w=1.0, h=1.5, d=.9, c="#b0563e", top=True): # hollow: rim of four bricks round a black hole
    g.box("brick", x, y, z, w, h, d, c, skip="t"); g.box("plain", x, y + h - .35, z, w - .2, .02, d - .2, "#1a1020")
    for a, b, e, f in ((0, -1, w + .16, .22), (0, 1, w + .16, .22), (-1, 0, .22, d + .16), (1, 0, .22, d + .16)): wb(g, "stone", x + a * (w / 2 - .03), y + h - .22, z + b * (d / 2 - .03), e, .22, f, "#d8b8a0", .03); snow(g, x + a * (w / 2 - .03), y + h - .02, z + b * (d / 2 - .03), e + .06, .15, f + .04, .06); g.box("plain", x + a * (w / 2 - .15), y + h - .35, z + b * (d / 2 - .15), e if b else .01, .34, .01 if b else f, "#2a1822")
def gable(g, w, h, d, rh, c, rc="#6a4a6a"): # roof with a thick coat of snow, ridge along x
    m = 0; ov = .35; [g.poly("plaster", [(s * w / 2, h, -d / 2), (s * w / 2, h, d / 2), (s * w / 2, h + rh, 0), (s * w / 2, h + rh / 2, -d / 4)][::s], c) for s in (-1, 1)]
    for s in (-1, 1):
        n = 9; P = lambda u, v, o: (u * (w / 2 + ov), h - ov * rh / (d / 2) + (rh + ov * rh / (d / 2)) * v + o, s * (d / 2 + ov) * (1 - v)); X = np.linspace(-1, 1, 5 if LOW else 13); T = [(0, 0), (-.01, .16), (.02, .25), (.3, .27), (.6, .25), (1, .26)]
        grid(g, "plain", [[P(u, v, o + (.035 * math.sin(u * 9 + v * 3) if 0 < v < 1 else 0)) for u in X] for v, o in T], SN, ctr=[(0, h - 3, 0)] * 6); [g.poly("plain", [P(u, 0, 0), P(u, 0, .22), P(u, 1, .24), P(u, 1, 0)][::(1 if u * s < 0 else -1)], SN2) for u in (-1, 1)]; g.poly("wood", [P(-1, 0, -.02), P(1, 0, -.02), P(1, 1, -.02), P(-1, 1, -.02)][::(-1 if s > 0 else 1)], rc)
P5 = ["#e8a878", "#d88a84", "#f0cf94", "#a8a0d8", "#8ac0b8", "#e8c0b0", "#c87a6a"]
def house(g, x, z, w=5, h=4.2, d=5, ry=0, c=None, lit=1, ch=True, rh=2.3): # front looks to -z before turning
    c = c or P5[R.randrange(7)]; g.push(x, 0, z, ry); g.box("plaster", 0, 0, 0, w, h, d, c, skip="bt"); gable(g, w, h, d, rh, c); fr = "#fff2dc"
    [wb(g, "plain", s * w / 2, 0, q * d / 2, .22, h, .22, fr, .03) for s in (-1, 1) for q in (-1, 1)]
    for q in (-1, 1):
        for j in range(int(h / 2.1)):
            for u in (-.28, .28):
                if not (j == 0 and u > 0): pane(g, w * u, 1.0 + 2.1 * j, q * d / 2, .85, 1.05, q)
        wb(g, "wood", w * .28, 0, q * (d / 2 + .02), .95, 1.9, .14, ["#8a2a3a", "#2a6a5a", "#3a4a8a"][R.randrange(3)], .03); wreath(g, w * .28, 1.35, q * (d / 2 + .06), .20, q); wb(g, "plain", w * .28, 0, q * (d / 2 + .5), 1.3, .16, .9, SN, .06); lights(g, (-w / 2 - .3, h - .28, q * (d / 2 + .38)), (w / 2 + .3, h - .28, q * (d / 2 + .38)), .08, int(w * 1.8), R.randrange(5), .065, False); icicles(g, -w / 2, w / 2, h - .25, q * (d / 2 + .33), 8)
    [pane(g, 0, 0, 0, .8, 1.0, -1) or g.pop() for s in (-1, 1) if g.push(s * w / 2, 1.2, 0, -s * PI / 2 + PI * 0) is None]
    if ch: chim(g, w * .28, h + rh * .35, d * .16, .8, 1.9, .7)
    g.pop()
def ground(g, x0, x1, z0, z1, n=(30, 30), f=lambda x, z: 0, c=SN):
    X, Z = np.linspace(x0, x1, n[0]), np.linspace(z0, z1, n[1]); grid(g, "plain", [[(x, f(x, z), z) for x in X] for z in Z], c, ctr=[(0, -99, z) for z in Z])
def church(g, x, z):
    g.push(x, 0, z); g.box("stone", 0, 0, 4, 6, 6, 9, "#d8c8d0", skip="b"); g.push(0, 0, 4, PI / 2); gable(g, 9, 6, 6, 3.4, "#d8c8d0"); g.pop(); g.box("stone", 0, 0, -1.4, 3.2, 10, 3.2, "#e4d4d8", skip="b"); g.cyl("plain", (0, 10, -1.4), (0, 15.5, -1.4), 2.5, SN, .05, n=8); wb(g, "plain", 0, 9.8, -1.4, 3.7, .3, 3.7, SN, .1); g.cyl("plain", (0, 15.4, -1.4), (0, 16.8, -1.4), .06, GOLD, n=6); wb(g, "plain", 0, 16.0, -1.4, .7, .12, .12, GOLD, .02)
    for s in (-1, 1): g.cyl("glow", (0, 8.0, -1.4 + s * 1.61), (0, 8.0, -1.4 + s * 1.66), .85, "#fff0c0", n=20); [wb(g, "plain", *(q[0], 7.95 + q[1], -1.4 + s * 1.70), q[2], q[3], .04, "#2a1c30", .01) for q in ((0, 0, .09, .65), (.2, .02, .45, .08))]; pane(g, 0, 3.4, -1.4 + s * 1.6, .9, 2.2, s); pane(g, 0, .6, -1.4 + s * 1.6, 1.3, 1.9, s, "#8a4a3a", "#ff9a5a")
    g.pop()
# ------------------------------------------------ town: the burglar's house in the middle, flat snowy roof (y 6.0, x +-3.4, z -6..13), sleigh lands at z 0 looking +z, chimney at (0, -4.4)
def town():
    global LOW
    R.seed(11); g = Geo(); ground(g, -95, 95, -75, 105, (46, 44), lambda x, z: .25 * math.sin(x * .3) * math.sin(z * .23) + max(0, math.hypot(x, z - 12) - 62) * .28)
    for x in (-10.5, 10.5): grid(g, "plain", [[(x + u * 2.6, .30, z) for u in (-1, 0, 1)] for z in np.linspace(-60, 90, 24)], "#aebfe8", ctr=[(0, -9, 0)] * 24); [grid(g, "plain", [[(x + e + u * .14, .325, z) for u in (-1, 1)] for z in np.linspace(-60, 90, 12)], "#8ea2d8", ctr=[(0, -9, 0)] * 12) for e in (-.8, .8)]
    g.box("brick", 0, 0, 3.5, 6.8, 5.5, 19, "#c8705a", skip="bt"); wb(g, "wood", 0, 5.4, 3.5, 7.5, .22, 19.7, "#6a3a44", .04); wb(g, "plain", 0, 5.6, 3.5, 7.7, .42, 19.9, SN, .16)
    for s in (-1, 1):
        for z in (-4, -.6, 2.8, 6.2, 9.6): g.push(s * 3.4, 0, z, -s * PI / 2); [pane(g, 0, y, 0, 1.1, 1.4, -1) for y in (1.0, 3.5)]; g.pop()
        lights(g, (s * 3.86, 5.62, -6.3), (s * 3.86, 5.62, 13.3), 0, 34, 0, .075, False)
        for k in range(24): q = -6 + 19 * (k + .5) / 24; h = .15 + .3 * R.random(); g.cyl("plain", (s * 3.76, 5.55, q), (s * 3.76, 5.55 - h, q), .05, IC, .003, n=5)
    for z, s in ((-6, -1), (13, 1)): [pane(g, x, y, z, 1.1, 1.4, s) for x in (-1.8, 1.8) for y in (1.0, 3.5)]; wb(g, "wood", 0, 0, z, 1.2, 2.3, .2, "#2a6a5a", .03); wreath(g, 0, 1.6, z + s * .06, .28, s); lights(g, (-3.8, 5.62, z + s * .40), (3.8, 5.62, z + s * .40), 0, 13, 2, .075, False)
    chim(g, 0, 5.9, -4.4, 1.9, 1.35, 1.35); [sl(g, [(x, 5.98, z, a, a * .8), (x + .1, 6.12, z + .1, a * .55, a * .5), (x + .1, 6.2, z + .1, .02, .02)], SN, 9, 3, up=(1, 0, 0)) for x, z, a in ((2.6, -2.5, .7), (-2.7, 3, .6), (2.8, 7, .6), (-2.5, 11, .7))]
    LOW = True
    for x in (-19.5, 19.5):
        for k, z in enumerate((-38, -28, -18.5, -9, 1, 10.5, 20, 30, 40, 51)): house(g, x + R.uniform(-.6, .6), z, 7.2, 4.4 + 1.6 * R.random(), 6.5, (PI / 2 if x < 0 else -PI / 2), rh=2.6 + .6 * R.random())
    for x in (-34, 34, -48, 48):
        for z in (-34, -21, -8, 5, 18, 31, 45): house(g, x + R.uniform(-2, 2), z + R.uniform(-2, 2), 7, 4.4 + 2.2 * R.random(), 6.5, R.choice([0, PI / 2, -PI / 2]))
    for x, z in ((0, 27), (-3, 40), (4.5, 52), (0, -22), (5, -34), (-5, -46)): house(g, x, z, 7, 4.8, 6, 0)
    church(g, -4, 66); church(g, 30, -52)
    for i in range(70): a = 2 * PI * i / 70; r = 60 + 14 * R.random(); pine(g, r * math.cos(a), 12 + r * math.sin(a), 2.2 + 1.8 * R.random(), max(0, r - 62) * .28, 3, 6)
    for x, z in ((-6, -12), (6, -13), (-6.2, 17), (6.4, 18), (-14, 5), (14, -4), (14, 25), (-14, 25), (-27, 0), (27, 12)): pine(g, x, z, 1.9, 0, 3, 8, True)
    LOW = False
    for x in (-7.3, 7.3): [lampost(g, x, z, 3.6) for z in (-26, -9, 8, 25)]
    return g
# ------------------------------------------------ room: camera at z -4 looks to +z; fireplace (opening x -.75...75 + FX, y 0..1.45) in the breast z 2.2..3.4
FX = .25
def room():
    g = Geo(); W, D, H = 7.4, 3.4, 4.2; F = "#a8603c"; [wb(g, "wood", -W / 2 + .2 + .4 * k, -.1, -1.2, .395, .1, 9.2, lite(F, .05 * (k % 3)), .008, .15) for k in range(19)]
    wc, dc = "#2f7a78", "#7a3a34"
    def wall(x0, x1, y0, y1, c=wc): g.poly("plaster", [(x1, y0, D), (x0, y0, D), (x0, y1, D), (x1, y1, D)], c, nv=(max(1, int((x1 - x0) * 3)), max(1, int((y1 - y0) * 3))))
    wx, wy, ww, wh = -2.35, 1.15, 1.7, 1.75 # hole of the window
    wall(-W / 2, wx - ww / 2, 0, H); wall(wx + ww / 2, FX - 1.2, 0, H); wall(FX + 1.2, W / 2, 0, H); wall(wx - ww / 2, wx + ww / 2, 0, wy); wall(wx - ww / 2, wx + ww / 2, wy + wh, H)
    for x in np.arange(-W / 2 + .2, W / 2, .42): # stripes of the wallpaper and small gold stars
        if abs(x - FX) > 1.35 and abs(x - wx) > ww / 2 + .12: g.box("plain", x, 1.05, D - .012, .10, H, .012, "#3f9490", skip="k")
    for x0, x1 in ((-W / 2, FX - 1.2), (FX + 1.2, W / 2)): wb(g, "wood", (x0 + x1) / 2, 0, D - .05, x1 - x0, .98, .08, dc, .02); wb(g, "wood", (x0 + x1) / 2, .96, D - .08, x1 - x0, .09, .16, lite(dc, .2), .02); [wb(g, "wood", x, .2, D - .10, .44, .62, .05, lite(dc, .10), .03) for x in np.arange(x0 + .35, x1 - .1, .6)]
    for s in (-1, 1): g.poly("plaster", [(s * W / 2, 0, D), (s * W / 2, 0, -6), (s * W / 2, H, -6), (s * W / 2, H, D)][::s], "#286a6a", nv=(12, 8)); wb(g, "wood", s * (W / 2 - .04), 0, -1.3, .08, .98, 9.4, dc, .02); wb(g, "wood", s * (W / 2 - .06), .96, -1.3, .14, .09, 9.4, lite(dc, .2), .02)
    [g.box("wood", -W / 2 + .25 + .5 * k, H, -1.3, .49, .1, 9.4, "#b87a5a", skip="t") for k in range(15)]; [wb(g, "wood", x, H - .22, -1.3, .24, .22, 9.4, "#6a3a30", .03) for x in (-2.4, 0, 2.4)]
    # window
    [wb(g, "plain", wx + s * ww / 2, wy - .05, D - .02, .16, wh + .1, .30, "#fff2dc", .03) for s in (-1, 1)]; wb(g, "plain", wx, wy + wh, D - .02, ww + .3, .16, .30, "#fff2dc", .03); wb(g, "plain", wx, wy - .16, D - .12, ww + .45, .14, .5, "#fff2dc", .03); wb(g, "plain", wx, wy, D, .06, wh, .06, "#fff2dc", .01); wb(g, "plain", wx, wy + wh * .55, D, ww, .06, .06, "#fff2dc", .01); snow(g, wx, wy - .02, D + .2, ww, .16, .25)
    for s in (-1, 1): grid(g, "plain", [[(wx + s * (ww / 2 + .30 - .28 * q + (-.10 * math.sin(v * PI))), wy + wh + .22 - (wh + .55) * v, D - .18 - .05 * math.cos(q * 14)) for q in np.linspace(0, 1, 15)] for v in np.linspace(0, 1, 7)], "#c8343a", ctr=[(0, 1, 9)] * 7, two=True)
    tube(g, [(wx - 1.35, wy + wh + .26, D - .20), (wx + 1.35, wy + wh + .26, D - .20)], .035, GOLD, 8, 2); lights(g, (wx - .9, wy + wh - .02, D - .22), (wx + .9, wy + wh - .02, D - .22), .22, 9, 0, .05)
    # breast with a real opening
    B = "#b85a44"; z0, z1 = 2.2, 3.5; g.box("brick", FX - 1.02, 0, (z0 + z1) / 2, .50, 1.55, z1 - z0, B, skip="b"); g.box("brick", FX + 1.02, 0, (z0 + z1) / 2, .50, 1.55, z1 - z0, B, skip="b"); g.box("brick", FX, 1.55, z0 + .14, 2.54, H - 1.55, .28, B, skip="t"); [g.box("brick", FX + s * 1.17, 1.55, 2.95, .2, H - 1.55, 1.1, B, skip="t") for s in (-1, 1)]; g.box("brick", FX, 0, z1 + .05, 1.6, 4.2, .1, "#4a2a30"); wb(g, "stone", FX, -.02, z0 - .28, 2.7, .12, .8, "#8a8098", .04); g.box("plain", FX, 0, 2.95, 1.5, .04, 1.1, "#2a1c26")
    for k in range(7): a = (k - 3) * .30; g.push(FX + .92 * math.sin(a) * .95, 1.48 + .16 * math.cos(a), z0 - .03, 0); wb(g, "stone", 0, -.12, 0, .24, .34, .16, "#e0c0a0" if k % 2 else "#cfa888", .03); g.pop()
    wb(g, "wood", FX, 1.92, z0 - .16, 2.95, .16, .62, "#7a4230", .04); wb(g, "wood", FX, 1.80, z0 - .08, 2.75, .13, .42, "#93523a", .03); [wb(g, "wood", FX + s * 1.15, 1.45, z0 - .06, .2, .38, .26, "#93523a", .05) for s in (-1, 1)]
    q = [(FX - 1.45, 2.02, z0 - .42), (FX - .7, 1.78, z0 - .50), (FX, 2.0, z0 - .46), (FX + .7, 1.78, z0 - .50), (FX + 1.45, 2.02, z0 - .42)]; tube(g, q, .075, "#2f7a4a", 8, 6); [g.ball("glow", tuple(p + np.array([0, -.03, -.08])), .042, COL[i % 5], 7, 5) for i, p in enumerate(cr(q, 4))]; [ell(g, (p[0], p[1] + .02, p[2]), (.10, .10, .08), "#2a6e42", 7, 5) for p in cr(q, 7)]
    for i, (x, c) in enumerate(((FX - 1.02, "#d8262a"), (FX + 1.02, "#2f9a5a"))): y = 1.66; sl(g, [(x, y, z0 - .40, .10, .06), (x, y - .30, z0 - .40, .09, .06), (x + .02, y - .44, z0 - .40, .10, .07), (x + .14, y - .50, z0 - .41, .09, .06), (x + .22, y - .50, z0 - .41, .03, .03)], c, 10, 4, up=(0, 0, 1)); sl(g, [(x, y + .04, z0 - .40, .13, .085), (x, y - .06, z0 - .40, .13, .085)], "#fffdf6", 10, 3, up=(0, 0, 1))
    for x, h in ((FX - .95, .34), (FX - .72, .24), (FX + .95, .30)): g.cyl("plain", (x, 2.08, z0 - .16), (x, 2.08 + h, z0 - .16), .05, "#fff2dc", n=10); g.cyl("glow", (x, 2.1 + h, z0 - .16), (x, 2.24 + h, z0 - .16), .030, "#ffc84a", .002, n=7); g.cyl("plain", (x, 2.08, z0 - .16), (x, 2.11, z0 - .16), .10, GOLD, n=12)
    wb(g, "wood", FX + .1, 2.55, z0 - .04, 1.15, .88, .08, GOLD, .04); g.box("plain", FX + .1, 2.64, z0 - .09, .96, .70, .01, "#ffd8a0"); ell(g, (FX - .06, 2.92, z0 - .09), (.13, .15, .02), "#fffaf0"); ell(g, (FX + .28, 2.90, z0 - .09), (.13, .15, .02), "#fffaf0"); [g.ball("plain", (FX + x, 2.95, z0 - .115), .015, "#241820", 6, 5) for x in (-.11, -.02, .24, .33)]; g.box("plain", FX - .06, 2.64, z0 - .10, .3, .15, .02, "#3a78c8"); g.box("plain", FX + .28, 2.64, z0 - .10, .3, .15, .02, "#e86aa8") # family portrait
    for x0, x1, y0, y1 in ((-W / 2, -1.35, 0, H), (-.15, W / 2, 0, H), (-1.35, -.15, 2.3, H)): g.poly("plaster", [(x0, y0, -6), (x1, y0, -6), (x1, y1, -6), (x0, y1, -6)], wc, nv=(8, 8)); y0 or wb(g, "wood", (x0 + x1) / 2, 0, -5.95, x1 - x0, .98, .08, dc, .02)
    [wb(g, "plain", x, 0, -5.95, .14, 2.4, .2, "#fff2dc", .03) for x in (-1.42, -.08)]; wb(g, "plain", -.75, 2.3, -5.95, 1.5, .14, .2, "#fff2dc", .03); g.push(-1.36, 0, -5.9, -2.35); wb(g, "wood", .58, 0, 0, 1.14, 2.28, .07, "#a83040", .02); wreath(g, .58, 1.5, .02, .24, 1); g.pop()
    ground(g, -9, 8, -30, -6.0, (6, 6), lambda x, z: -.03); [pine(g, x, z, q, 0, 3, 8, True) for x, z, q in ((-2.2, -11, 1.6), (.6, -13, 2.0))]; lampost(g, -1.5, -9.0, 3.2)
    wb(g, "wood", 1.7, 0, -5.7, 2.2, 2.9, .5, "#6a3a30", .03)
    for j in range(4):
        g.box("plain", 1.7, .18 + .68 * j, -5.44, 2.0, .58, .02, "#2a1824"); x = .75
        while x < 2.6: q = R.uniform(.06, .13); wb(g, "plain", x + q / 2, .18 + .68 * j, -5.42, q, R.uniform(.36, .54), .16, R.choice(["#c8343a", "#2f7a5a", "#3a5a9a", "#e8b04a", "#fff0d0", "#7a4a8a"]), .01); x += q + .008
    # rug, armchair, presents, TV table with nothing on it
    for r, c in ((1.55, "#c8343a"), (1.38, "#fff0d0"), (1.25, "#2f7a5a"), (.70, "#fff0d0"), (.60, "#c8343a")): g.cyl("plain", (.1, .0, .2), (.1, .012 + .006 * (1.6 - r), .2), r, c, n=36)
    g.push(-2.55, 0, 1.75, 2.5); armchair(g, 0, 0, "#c88a3c"); g.pop(); wb(g, "wood", -2.75, 0, -.6, .75, .62, 1.6, "#7a4230", .04); [wb(g, "wood", -2.36, .1, -.6 + u, .04, .42, .7, "#93523a", .02) for u in (-.38, .38)]; tube(g, [(-2.8, .64, -.6), (-2.7, .72, -.45), (-2.45, .66, -.3), (-2.3, .3, -.2), (-2.2, .02, 0)], .014, "#241820", 6, 4)
    return g
def tv(): g = Geo(); wb(g, "plain", 0, 0, 0, 1.25, .76, .07, "#3a3a50", .02, .45); g.box("gloss", 0, .045, -.038, 1.15, .67, .01, "#33406e"); [g.poly("glow", [(x0 + .10, .06, -.0445), (x0, .06, -.0445), (x0 + .26, .70, -.0445), (x0 + .26 + w, .70, -.0445)], "#5a6cae") for x0, w in ((-.32, .10), (-.08, .10))]; wb(g, "plain", 0, -.02, .02, .4, .05, .14, "#3a3848", .01); g.ball("glow", (.55, .025, -.04), .010, "#ff4a3c", 6, 5); return g # screen looks to -z, bottom at 0
def _tier(g, r, y, h, n=18, seed=0):
    ring = lambda rr, yy, w: [[rr * (1 + w * (-1) ** i) * math.cos(PI * i / n + seed), yy - (.09 if w and i % 2 == 0 else 0), rr * (1 + w * (-1) ** i) * math.sin(PI * i / n + seed)] for i in range(2 * n + 1)]; grid(g, "leaf", [ring(r, y, .07), ring(r * .72, y + h * .30, .05), ring(r * .40, y + h * .66, .03), ring(.04, y + h, 0)], "#2f8a56", ctr=[(0, y, 0)] * 4, wrap=True); grid(g, "plain", [ring(r, y, .07), ring(.05, y + .14, 0)], "#17503a", ctr=[(0, y + 5, 0)] * 2, wrap=True)
    m = int(5 + r * 7); [g.ball("glow", (r * .99 * math.cos(a), y + .02 + .04 * math.sin(4 * a), r * .99 * math.sin(a)), .042, COL[i % 5], 7, 5) for i, a in enumerate(np.arange(m) * 2 * PI / m)]; m = int(3 + r * 4); [ell(g, (r * .78 * math.cos(a), y + h * .16, r * .78 * math.sin(a)), .075, [RED, GOLD, "#4a8ad8"][i % 3], 9, 7) for i, a in enumerate(np.arange(m) * 2 * PI / m + .3 + seed)]
def treelo(): # pot and two lower tiers
    g = Geo(); g.cyl("plain", (0, 0, 0), (0, .34, 0), .27, RED, .36, n=16); g.cyl("plain", (0, .30, 0), (0, .38, 0), .385, GOLD, n=16); g.cyl("wood", (0, .3, 0), (0, .7, 0), .08, "#6a4030", n=8); _tier(g, .98, .46, .75, 18, 0); _tier(g, .78, .82, .60, 16, .2); return g
def treehi(): # upper part, base at 0: goes back on the lower one at y 1.12
    g = Geo(); _tier(g, .62, 0, .62, 14, .1); _tier(g, .46, .34, .55, 12, .3); _tier(g, .30, .68, .52, 10, 0); P = [(0.24 if k % 2 == 0 else .10, k * PI / 5) for k in range(10)]
    for s in (-1, 1): [g.poly("glow", [(0, 1.32, s * .06), (r * math.sin(a), 1.32 + r * math.cos(a), 0), (P[(k + 1) % 10][0] * math.sin(P[(k + 1) % 10][1]), 1.32 + P[(k + 1) % 10][0] * math.cos(P[(k + 1) % 10][1]), 0), (0, 1.32, s * .06)][::(1 if s < 0 else -1)], "#ffd23c") for k, (r, a) in enumerate(P)]
    return g
def gifts(): g = Geo(); gift(g, 0, 0, 0, .55, .42, .5, "#3aa0e0", "#fff6e0", .3); gift(g, .62, 0, .1, .42, .60, .42, "#d8262a", GOLD, -.2); gift(g, -.55, 0, -.1, .40, .32, .4, "#f4c83c", "#2f9a5a", .5); gift(g, .05, .43, 0, .34, .26, .32, "#e86aa8", "#ffffff", .1); bear(g, -.55, .50, -.1, 1.1); return g
def out(): # what you see through the window of the room (the policeman stands at z 5)
    R.seed(4); g = Geo(); ground(g, -30, 24, 3.6, 60, (14, 14)); grid(g, "plain", [[(x, .03, z) for z in (6.2, 9.4)] for x in np.linspace(-30, 24, 10)], "#aebfe8", ctr=[(0, -9, 8)] * 10); [house(g, x, 14 + R.random(), 6, 4.6, 5.5, 0) for x in (-23, -15.5, -8.2, -1, 6)]; pine(g, -4.4, 10.5, 1.5, 0, 3, 9, True); pine(g, -11.6, 11.5, 1.8, 0, 3, 8, True); lampost(g, -5.9, 10.2, 3.5); [pine(g, x, 24 + R.random() * 6, 3.2, 0, 3, 7) for x in range(-28, 20, 5)]; return g
# ------------------------------------------------ snow field: camera looks to +z
def hill(x, z): return .16 * math.sin(x * .7 + .5) * math.cos(z * .55) + .05 * math.sin(x * 2.1) * math.sin(z * 1.7) + max(0, z - 9) * .10 + max(0, abs(x) - 7) * .10
def field():
    R.seed(9); g = Geo(); ground(g, -40, 40, -12, 60, (60, 54), hill)
    for x, z, s in ((-3.6, 6.5, 1.5), (-5.6, 9, 2.0), (3.9, 7.2, 1.7), (6.2, 9.5, 2.1), (-1.6, 12, 1.9), (2.2, 12.5, 2.2), (-8.5, 5, 1.8), (9, 4.5, 1.9)): pine(g, x, z, s, hill(x, z), 3, 10)
    for i in range(46): x = -34 + 68 * i / 45; z = 17 + 10 * R.random(); pine(g, x, z, 2.2 + 1.6 * R.random(), hill(x, z), 3, 7)
    for k in range(12): x = -5.2 + .95 * k; y = hill(x, 4.6); wb(g, "wood", x, y, 4.6, .14, .85, .10, "#8a5a44", .02); snow(g, x, y + .83, 4.6, .20, .11, .16, .04)
    [wb(g, "wood", 0, y, 4.54, 10.6, .10, .06, "#a06a4c", .02) for y in (.32, .66)]; lights(g, (-5, .86, 4.5), (5, .86, 4.5), .02, 24, 0, .055); wb(g, "wood", 1.95, hill(1.95, 1.8), 1.8, .10, 1.25, .10, "#8a5a44", .02); return g
def ball2(g, y, r, s=1): sl(g, [(0, y - r * .86, 0, r * .55, r * .55), (0, y - r * .5, 0, r * .9, r * .9), (0, y, 0, r, r), (0, y + r * .5, 0, r * .9, r * .9), (0, y + r * .86, 0, r * .5, r * .5)], SN, 18, 4, up=(1, 0, 0))
def sbody(): # two balls, scarf, buttons, arms of twigs; the head is missing
    g = Geo(); ball2(g, .52, .62); ball2(g, 1.25, .45); [ell(g, (0, 1.08 + .17 * k, -.455 + .03 * abs(k - 1)), (.045, .045, .03), "#241820", 8, 6) for k in range(3)]
    for s in (-1, 1): tube(g, [(s * .38, 1.32, 0), (s * .75, 1.52, -.05), (s * 1.02, 1.62, -.06)], .032, "#6a4434", 6, 3, r2=.018); tube(g, [(s * .82, 1.55, -.05), (s * .92, 1.74, -.08)], .018, "#6a4434", 5, 2, r2=.01); tube(g, [(s * .9, 1.58, -.05), (s * 1.06, 1.50, -.1)], .016, "#6a4434", 5, 2, r2=.01)
    tube(g, [(.36 * math.cos(a), 1.60 + .03 * math.sin(3 * a), .34 * math.sin(a)) for a in np.linspace(0, 2 * PI, 13)], .085, "#2f9a5a", 8, 3, cap=False); sl(g, [(.22, 1.58, -.36, .09, .05), (.25, 1.35, -.47, .10, .035), (.24, 1.10, -.50, .10, .03)], "#2f9a5a", 9, 3, up=(0, 0, 1)); return g
def carrot(): g = Geo(); sl(g, [(0, 0, .02, .055, .055), (0, 0, -.05, .07, .07), (0, -.01, -.22, .045, .045), (0, -.02, -.40, .008, .008)], "#ff8a2a", 9, 4); [tube(g, [(.05 * math.cos(a), .05 * math.sin(a), z), (.07 * math.cos(a) * (1 + z), .055 * math.sin(a), z - .005)], .006, "#d86a1a", 4, 2) for a, z in ((1, -.10), (2.4, -.16), (.4, -.2))]; return g # tip to -z
def snowman(): # a real one
    g = sbody(); sl(g, [(0, 1.62, 0, .18, .18), (0, 1.74, 0, .32, .32), (0, 1.92, 0, .35, .35), (0, 2.10, 0, .30, .30), (0, 2.22, 0, .14, .14)], SN, 16, 4, up=(1, 0, 0)); [ell(g, (s * .13, 2.0, -.32), (.045, .055, .03), "#241820", 8, 6) for s in (-1, 1)]; [ell(g, (.17 * math.sin(a), 1.90 - .10 * math.cos(a), -.33), (.024, .024, .02), "#241820", 6, 5) for a in np.linspace(-1.1, 1.1, 6)]; g.cyl("plain", (0, 2.18, 0), (0, 2.22, 0), .36, "#2a2440", n=20); g.cyl("plain", (0, 2.2, 0), (0, 2.58, 0), .23, "#2a2440", .25, n=18); g.cyl("plain", (0, 2.22, 0), (0, 2.30, 0), .245, RED, n=18); return g
# ------------------------------------------------ three chimneys, each at x 0 z 0, rim at y 0
def ch1(): g = Geo(); gable_y = -2.6; g.push(0, -5.6, 1.2); house(g, 0, 0, 7, 3, 6, 0, "#e8a878", ch=False, rh=2.6); g.pop(); chim(g, 0, -1.9, 0, 1.25, 1.9, 1.1); [house_far(g, x, z) for x, z in ((-7, 12), (0, 15), (7, 11), (13, 15), (-14, 14))]; ground(g, -40, 40, -10, 50, (12, 12), lambda x, z: -5.7); return g
def house_far(g, x, z): g.push(0, -5.6, 0); house(g, x, z, 6, 4.4, 6, 0); g.pop()
def ch2(): # castle tower
    g = Geo(); C = "#a8a0c0"; g.cyl("stone", (0, -6, .5), (0, -1.0, .5), 2.0, C, n=18); g.cyl("stone", (0, -1.4, .5), (0, -1.0, .5), 2.05, "#c0b8d4", 2.35, n=18); [wb(g, "stone", 2.2 * math.cos(a), -1.0, .5 + 2.2 * math.sin(a), .55, .65, .55, C, .04) for a in np.arange(9) * 2 * PI / 9 + .35]; [snow(g, 2.2 * math.cos(a), -.37, .5 + 2.2 * math.sin(a), .6, .14, .6) for a in np.arange(9) * 2 * PI / 9 + .35]; g.cyl("plain", (0, -1.0, .5), (0, -.96, .5), 2.1, SN, n=18); g.cyl("stone", (0, -1, 0), (0, 0, 0), .58, "#c8a890", .54, n=14, cap=False); g.cyl("stone", (0, -.2, 0), (0, .02, 0), .66, "#e0c8b0", n=14, cap=False); g.cyl("plain", (0, -.12, 0), (0, -.1, 0), .5, "#1a1020", n=14)
    for x, z, h, r in ((-4.6, 6, 1.5, 1.6), (4.8, 7, 3.2, 1.8), (.5, 11, 5.5, 2.2)): g.cyl("stone", (x, -8, z), (x, h, z), r, "#8f88b0", n=14); g.cyl("plain", (x, h, z), (x, h + 3.4, z), r * 1.25, "#3a5a9a", .04, n=14); g.cyl("plain", (x, h + 1.5, z), (x, h + 3.5, z), r * .76, SN, .04, n=14); g.box("glasslit", x, h - 1.4, z - r * .98, .5, 1.0, .1, "#ffe2a0"); wb(g, "plain", x, h + 3.4, z, .04, 1.0, .04, "#5a4a6a", .01); wb(g, "plain", x + .4, h + 4.0, z, .8, .4, .03, RED, .01)
    ground(g, -60, 60, 14, 80, (12, 12), lambda x, z: -7 + 5 * math.sin(x * .12) + (z - 14) * .08); return g
def ch3(): # igloo with a stove pipe
    g = Geo(); ground(g, -60, 60, -10, 70, (40, 30), lambda x, z: -2.15 + .1 * math.sin(x * .8) * math.sin(z * .6) + max(0, z - 14) * .10); r = 2.4; N = 7
    for j in range(N):
        a0, a1 = PI / 2 * j / N, PI / 2 * (j + 1) / N; n = max(5, int(15 * math.cos(a0)))
        for k in range(n): q0, q1 = 2 * PI * (k + .5 * (j % 2)) / n, 2 * PI * (k + 1 + .5 * (j % 2)) / n; f = lambda q, a, rr=r: (rr * math.cos(a) * math.cos(q), -2.2 + rr * .86 * math.sin(a), 1.3 - rr * math.cos(a) * math.sin(q)); e = .03; m = (q0 + q1) / 2; g.poly("plain", [f(q0 + e / max(.2, math.cos(a0)), a0 + .015), f(q1 - e / max(.2, math.cos(a0)), a0 + .015), f(q1 - e / max(.2, math.cos(a1)), a1 - .015), f(q0 + e / max(.2, math.cos(a1)), a1 - .015)], [SN, "#dde9ff", "#f6faff"][R.randrange(3)], nv=(2, 2), ctr=(0, -2.2, 1.3))
    ell(g, (0, -2.2, 1.3), (r * .985, r * .845, r * .985), "#8aa8e0", 24, 12); g.cyl("metal", (0, -.9, 0), (0, 0, 0), .50, "#8a94a8", n=14, cap=False); g.cyl("metal", (0, -.16, 0), (0, .02, 0), .57, "#aab4c8", n=14, cap=False); g.cyl("plain", (0, -.12, 0), (0, -.1, 0), .46, "#1a1020", n=14); [pine(g, x, z, s, -2.1) for x, z, s in ((-5, 7, 1.8), (5.5, 8, 2.2), (9, 12, 2.4), (-9, 11, 2.6), (1, 13, 2))]; lights(g, (-2.2, -1.2, -.4), (2.2, -1.2, -.4), .5, 13, 0, .07); return g
# ------------------------------------------------ North Pole, sunrise; camera looks to +z
def pole():
    R.seed(3); g = Geo(); ground(g, -50, 50, -14, 70, (50, 44), lambda x, z: .12 * math.sin(x * .6) * math.cos(z * .5) + max(0, z - 12) * .13 + max(0, abs(x) - 10) * .08); W = "#8a4a3a"
    g.push(1.6, 0, 6.5); g.box("wood", 0, 0, 0, 8.4, 3.2, 5, W, skip="b"); gable(g, 8.4, 3.2, 5, 2.4, W, "#5a3040"); [wb(g, "wood", x, 0, -2.52, .14, 3.2, .06, "#a8604a", .02) for x in np.arange(-4.1, 4.2, .82)]
    for x in (-2.4, 1.6): g.box("plain", x, 0, -2.56, 1.7, 2.3, .04, "#ffb45a" if 0 else "#4a2434"); g.box("glow", x, .05, -2.575, 1.5, 1.05, .02, "#ff9a4a"); wb(g, "wood", x, 0, -2.66, 1.9, 1.05, .10, "#c87a4c", .03); tube(g, [(x - .75, .12, -2.74), (x + .75, .95, -2.74)], .05, "#fff2dc", 7, 2); tube(g, [(x + .75, .12, -2.74), (x - .75, .95, -2.74)], .05, "#fff2dc", 7, 2); [wb(g, "plain", x + s * .92, 0, -2.66, .14, 2.4, .14, "#fff2dc", .02) for s in (-1, 1)]; wb(g, "plain", x, 2.32, -2.66, 2.0, .16, .16, "#fff2dc", .02); snow(g, x, 2.46, -2.66, 2.1, .14, .24)
    lights(g, (-4.6, 2.9, -2.9), (4.6, 2.9, -2.9), .10, 20, 0, .08); icicles(g, -4.4, 4.4, 2.95, -2.86, 18); g.pop()
    for k in range(12): a = k / 12; g.cyl("plain", (-3.6, 3.2 * a, 3.2), (-3.6, 3.2 * (a + 1 / 12), 3.2), .15, RED if k % 2 else "#fffdf6", n=14)
    ell(g, (-3.6, 3.42, 3.2), .30, GOLD, 14, 10); sl(g, [(-3.6, -.05, 3.2, .7, .7), (-3.6, .22, 3.2, .4, .4), (-3.6, .3, 3.2, .05, .05)], SN, 12, 4, up=(1, 0, 0))
    for x, s in ((-2.3, 1), (5.2, -1)): # sugar canes
        P = [(x, -.1, 2.2), (x, 1.0, 2.2), (x, 1.75, 2.2), (x + s * .14, 2.08, 2.2), (x + s * .42, 2.12, 2.2), (x + s * .58, 1.86, 2.2)]; C = cr(P, 4); [tube(g, [C[i], (C[i] + C[i + 1]) / 2, C[i + 1]], .10, RED if i % 2 else "#fffdf6", 10, 2) for i in range(len(C) - 1)]
    [pine(g, x, z, s, .13 * max(0, z - 12)) for x, z, s in ((-6.5, 8, 2.2), (-9, 11, 2.8), (9.5, 9, 2.4), (-5, 14, 2.6), (12, 13, 3), (-12, 16, 3.2), (2, 17, 3), (6, 19, 3.2), (-2, 19, 3.4), (17, 18, 3.4), (-18, 20, 3.6))]; return g
def beach(): # camera looks to +z: sand, sea from z 5
    R.seed(6); g = Geo(); X, Z = np.linspace(-40, 40, 40), np.linspace(-12, 9, 24); grid(g, "plain", [[(x, .10 * math.sin(x * .8) * math.sin(z * .9) - max(0, z - 3.0) * .10, z) for x in X] for z in Z], "#ffe0a0", ctr=[(0, -99, z) for z in Z]); [g.ball("plain", (R.uniform(-5, 5), .06, R.uniform(-1, 4)), .05, R.choice(["#ffb8a8", "#fff6e6", "#e8b478"]), 6, 4, .5) for _ in range(26)]
    # palm on the left of the picture (+x), leaning in
    P = [(3.0, -.1, 3.4), (2.75, 1.4, 3.3), (2.3, 2.8, 3.2), (1.7, 4.0, 3.1)]; C = cr(P, 4); [sl(g, [(*C[i], .19 - .006 * i, .19 - .006 * i), (*C[i + 1], .15 - .006 * i, .15 - .006 * i)], "#b07a4c" if i % 2 else "#94603c", 10, 2) for i in range(len(C) - 1)]
    for k in range(9): a = k * 2 * PI / 9 + .3; L = 2.0 + .3 * R.random(); T = [np.array([1.7, 4.0, 3.1]) + np.array([math.cos(a) * L * t, .75 * math.sin(t * 2.2) - 1.15 * t * t, math.sin(a) * L * t]) for t in np.linspace(0, 1, 9)]; nrm = np.array([-math.sin(a), 0, math.cos(a)]); grid(g, "plain", [[p + nrm * w * u * (1 + .28 * (i % 2)) + np.array([0, -abs(u) * w * .6, 0]) for u in (-1, 0, 1)] for i, (p, w) in enumerate(zip(T, (.06, .24, .34, .38, .36, .32, .24, .14, .01)))], "#3fa04a" if k % 2 else "#55b84e", ctr=[(1.7, 0, 3.1)] * 9, two=True)
    [ell(g, (1.7 + .2 * math.cos(a), 3.86, 3.1 + .2 * math.sin(a)), .15, "#7a4a30", 9, 7) for a in (0, 2, 4)]
    # striped umbrella
    n = 16; [g.poly("plain", [(-1.75 + 1.65 * math.cos(q0), 2.45, 1.7 + 1.65 * math.sin(q0)), (-1.75 + 1.65 * math.cos(q1), 2.45, 1.7 + 1.65 * math.sin(q1)), (-1.75, 3.1, 1.7), (-1.75, 3.1, 1.7)][::d], RED if k % 2 else "#fffdf6", ctr=None) for k in range(n) for q0, q1 in ((2 * PI * k / n, 2 * PI * (k + 1) / n),) for d in (1, -1)]; g.cyl("plain", (-1.75, -.1, 1.7), (-1.75, 3.2, 1.7), .04, "#fff2dc", n=8)
    # long chair (person lies with the head on -x side), crate for the TV on the other side, small table with a coconut
    for s in (-.36, .36): tube(g, [(-.95, 1.25, .8 + s), (-.35, .42, .8 + s), (1.05, .42, .8 + s)], .035, "#c8804c", 7, 3); [g.cyl("wood", (x, 0, .8 + s), (x, .42, .8 + s), .035, "#a8683c", n=7) for x in (-.4, .95)]
    for k in range(13): t = k / 12; x, y = (-.92 + .57 * t * 3, 1.22 - .78 * t * 3) if t < 1 / 3 else (-.35 + 1.38 * (t - 1 / 3) * 1.5, .44); wb(g, "plain", x, y, .8, .13 if t > 1 / 3 else .10, .05 if t > 1 / 3 else .14, .74, "#3a9ad8" if k % 2 else "#fffdf6", .015)
    wb(g, "wood", 2.15, 0, .9, .8, .62, .7, "#c8904e", .02); wb(g, "wood", -1.25, 0, .15, .5, .5, .5, "#c8904e", .02); ell(g, (-1.25, .63, .15), (.15, .14, .15), "#7a4a30", 12, 8); g.cyl("plain", (-1.25, .72, .15), (-1.25, .745, .15), .115, "#fffdf6", n=14); tube(g, [(-1.25, .74, .15), (-1.20, 1.02, .12)], .012, RED, 5, 2); return g
def sea(): g = Geo(); X, Z = np.linspace(-120, 120, 30), np.concatenate([np.linspace(4.6, 14, 16), np.linspace(18, 260, 14)]); grid(g, "plain", [[(x, -.16 + .05 * math.sin(z * 1.4 + x * .3), z) for x in X] for z in Z], np.array([[srgb("#5fe0d0") * (1 - min(1, (z - 4.6) / 26)) + srgb("#1f8fd0") * min(1, (z - 4.6) / 26) for x in X] for z in Z]), ctr=[(0, -99, z) for z in Z]); return g
M = ["room", "tv", "treelo", "treehi", "gifts", "out", "town", "field", "sbody", "carrot", "snowman", "ch1", "ch2", "ch3", "pole", "beach", "sea"]
if __name__ == "__main__":
    for n in sys.argv[1:] or M: A = globals()[n]().arrays(); bake(A, 16 if n == "town" else 24, 1.2 if n in ("town", "pole", "field", "out", "ch1", "ch2", "ch3") else .8, .7, skip=("glow", "glasslit", "bulb")); save(A, "sa_" + n + ".bin")
