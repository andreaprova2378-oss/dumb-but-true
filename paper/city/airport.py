"""Airport exercise (study 18): baggage hall with a carousel, long corridor. python3 airport.py -> ap_*.bin; sheet: videos/zz_airport.js"""
import sys; from kitp import *
SC = ["#d8543a", "#3a8a8a", "#f0b83c", "#5a6ab0", "#8a4a2a", "#c87ab0", "#5a8a5a"]
def suitcase(g, x, y, z, w=.5, h=.62, d=.26, c="#d8543a", lie=False):
    if lie: h, d = d, h
    wb(g, "plain", x, y, z, w, h, d, c, .05, .3); L = lite(c, -.35)
    for s in (-1, 1): wb(g, "plain", x + s * w * .28, y - .004, z, .05, h + .012, d + .012, L, .01)
    if not lie: [g.cyl("plain", (x + s * .09, y + h, z), (x + s * .09, y + h + .09, z), .014, "#2a2430", n=6) for s in (-1, 1)]; g.cyl("plain", (x - .1, y + h + .09, z), (x + .1, y + h + .09, z), .018, "#2a2430", n=6)
def hall():
    g = Geo(); W, D, H = 13, 12, 5.2
    for i in range(13):
        for j in range(12): g.box("slab", i - 6, -.1, j - 5.5, .985, .1, .985, "#d8cdbc" if (i + j) % 2 else "#c8bba8")
    g.box("plain", 0, -.12, 0, W, .1, D, "#8a7e78")
    g.box("plain", 0, 0, D / 2, W, H, .2, "#e8d8b8"); wb(g, "plain", 0, 0, D / 2 - .14, W, .9, .12, "#3a7a8a", .03, .3)
    for s in (-1, 1): g.box("plain", s * W / 2, 0, 0, .2, H, D, "#dcc8a4"); wb(g, "plain", s * (W / 2 - .14), 0, 0, .12, .9, D, "#3a7a8a", .03, .3)
    for x in (-4.4, 0, 4.4): # tall windows, evening outside
        wb(g, "plain", x, 1.5, D / 2 - .16, 3.2, 3.0, .16, "#fff3dc", .04, .3); g.box("glasslit", x, 1.62, D / 2 - .26, 2.96, 2.76, .04, "#ffc890"); [wb(g, "plain", x + u, 1.6, D / 2 - .3, .08, 2.8, .08, "#fff3dc", .015) for u in (-.75, 0, .75)]; wb(g, "plain", x, 2.95, D / 2 - .3, 2.96, .08, .08, "#fff3dc", .015)
    for x in (-5.4, -2.2, 2.2, 5.4): wb(g, "plain", x, 0, D / 2 - .5, .5, H, .5, "#c8a878", .06, .3); wb(g, "plain", x, 0, D / 2 - .5, .66, .35, .66, "#7a5a4a", .05, .3)
    for z in (-3, 0, 3): wb(g, "plain", 0, H - .35, z, W, .35, .4, "#c8a878", .05, .25); [(g.cyl("plain", (x, H - .35, z), (x, H - .95, z), .02, "#2a2430", n=6), g.cyl("plain", (x, H - 1.2, z), (x, H - .92, z), .34, "#d8543a", .08, n=16), g.ball("bulb", (x, H - 1.2, z), .13, "#ffe6b0", 10, 7)) for x in (-3.3, 0, 3.3)]
    # carousel: oval with overlapping plates
    n = 44; A, B = 3.4, 1.35; P = lambda t, k: np.array([(A * k + (1 - k) * .1) * math.cos(t), 0, 1.6 + (B * k) * math.sin(t)])
    for i in range(n):
        t, u = 2 * PI * i / n, 2 * PI * (i + 1) / n; Y = lambda y, p: p + np.array([0, y, 0]); a, b, c, d = P(t, 1), P(u, 1), P(u, .62), P(t, .62)
        g.poly("plain", [Y(.42, a), Y(.42, b), Y(0, b), Y(0, a)], "#8a94a4"); g.poly("plain", [Y(.50, a), Y(.50, b), Y(.42, b), Y(.42, a)], "#f4c83c"); e = (d - a) * .06; g.poly("plain", [Y(.54, d), Y(.50, c), Y(.50, b), Y(.505, a)], "#2e3444" if i % 2 else "#3a4256"); g.poly("plain", [Y(.62, c), Y(.62, d), Y(.5, d), Y(.5, c)], "#c8ced8")
        g.poly("plain", [Y(.62, d), Y(.62, c), Y(.62, np.array([0, 0, 1.6])), Y(.62, np.array([0, 0, 1.6]))], "#aeb6c4")
    for i, t in enumerate((.4, 1.2, 2.3, 3.5, 4.4, 5.3)): p = (P(t, 1) + P(t, .62)) / 2; suitcase(g, p[0], .52, p[2], c=SC[i], lie=i % 2 == 0)
    wb(g, "plain", 0, .62, 1.6, 1.0, 1.9, .5, "#5a6c80", .06, .35); wb(g, "plain", 0, .95, 1.32, .8, 1.1, .08, "#1e2436", .02, .2)
    barrel(g, -5.4, 0, 1.4, .8, "#5a8a5a"); g.ball("plain", (-5.4, 1.15, 1.4), .55, "#5a8a4a", 10, 7); bench(g, 4.9, .4, 1.7); lampost(g, 5.7, -3, 3.2); crate(g, -5.2, 0, -2.4, .8)
    x, z = -3.9, -1.6; [wb(g, "plain", x + s * .3, .18, z, .04, .05, .9, "#8a94a4", .01) for s in (-1, 1)]; wb(g, "plain", x, .2, z, .62, .05, .9, "#8a94a4", .01); [wb(g, "plain", x + s * .3, .2, z + .44, .04, .85, .04, "#8a94a4", .01) for s in (-1, 1)]; wb(g, "plain", x, 1.03, z + .44, .66, .06, .06, "#d8543a", .015); [g.cyl("plain", (x + a * .28 - .03, .09, z + b * .36), (x + a * .28 + .03, .09, z + b * .36), .09, "#2a2430", n=10) for a in (-1, 1) for b in (-1, 1)]
    suitcase(g, x, .26, z, .56, .3, .6, SC[3], True); suitcase(g, x, .56, z, .48, .24, .5, SC[2], True); return g
def walk():
    g = Geo(); L = 60; g.box("plain", 0, -.1, L / 2, 5, .1, L, "#8a7e78")
    for k in range(20):
        z = k * 3 + 1.5; wb(g, "slab", 0, -.02, z, 2.0, .04, 2.92, "#b84a3a", .01, .1)
        for s in (-1, 1): g.box("plain", s * 2.5, 0, z, .14, 3.4, 3, "#e8d8b8"); wb(g, "plain", s * 2.40, 0, z, .1, .8, 2.98, "#3a7a8a", .025, .3); wb(g, "plain", s * 2.34, 0, z - 1.5, .26, 3.4, .22, "#c8a878", .04, .3); wb(g, "plain", s * 2.42, 1.15, z, .1, 1.5, 1.9, "#fff3dc", .03, .3); g.box("glasslit", s * 2.365, 1.24, z, .02, 1.32, 1.72, "#ffc890")
        wb(g, "plain", 0, 3.3, z - 1.5, 4.9, .25, .25, "#c8a878", .04, .3); g.box("plain", 0, 3.5, z, 5, .1, 3, "#e0cba6")
        if k % 2: g.cyl("plain", (0, 3.5, z), (0, 3.15, z), .02, "#2a2430", n=6); g.cyl("plain", (0, 2.95, z), (0, 3.18, z), .3, "#d8543a", .07, n=14); g.ball("bulb", (0, 2.95, z), .11, "#ffe6b0", 8, 6)
    return g
def bag(): g = Geo(); suitcase(g, 0, 0, 0); return g
if __name__ == "__main__":
    for n, f in {"hall": hall, "walk": walk, "bag": bag}.items(): A = f().arrays(); bake(A, 24, 1.0, .75, skip=("bulb", "glasslit")); save(A, "ap_" + n + ".bin")
