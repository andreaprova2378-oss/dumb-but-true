"""Film "test20": te_bank bank front (faces +z, centre 0, door z 0, steps to z 2.2), te_walk walking frame (front +z), te_hat pink hat, te_roof student sign for the car roof, te_bar police light bar body, te_sign speed sign post, te_hyd hydrant, te_bars cell bars. python3 test20.py [name...]"""
import sys; from room import *
S = "#f0e2cc"
def bank():
    g = Geo(); wb(g, "stone", 0, 0, -.6, 11, 9.6, 1.2, "#d8c4a8", .05); [wb(g, "stone", 0, .20 * k, 1.1 - .28 * k, 7.4 - .3 * k, .20, 2.4 - .56 * k + .4, lite(S, .1 * (k % 2)), .03, .4) for k in range(4)]
    for x in (-3.1, -1.75, 1.75, 3.1): wb(g, "stone", x, .8, .75, .95, .28, .95, S, .04, .4); lathe(g, (x, 1.08, .75), [(.36, 0), (.34, .3), (.34, 2.4), (.29, 4.6)], S, 18, "marble"); wb(g, "stone", x, 5.66, .75, .95, .30, .95, S, .04, .4); [g.cyl("stone", (x + s * .36, 5.72, .30), (x + s * .36, 5.72, 1.20), .17, lite(S, .2), n=12) for s in (-1, 1)]
    wb(g, "stone", 0, 5.96, .55, 8.0, .95, 1.5, S, .05, .4); [g.poly("stone", q, c) for q, c in (([(-4.2, 6.91, 1.3), (4.2, 6.91, 1.3), (0, 8.9, 1.3), (0, 8.9, 1.3)], S), ([(-4.4, 6.91, 1.45), (0, 9.05, 1.45), (0, 9.05, -.2), (-4.4, 6.91, -.2)], "#c0a888"), ([(0, 9.05, 1.45), (4.4, 6.91, 1.45), (4.4, 6.91, -.2), (0, 9.05, -.2)], "#c0a888"))]; g.cyl("gloss", (0, 7.75, 1.28), (0, 7.75, 1.40), .55, ORO, n=26); wb(g, "plain", 0, 7.42, 1.40, .10, .66, .03, "#a87a20", .01)
    wb(g, "wood", 0, .8, .08, 2.5, 3.9, .14, "#5a3424", .03, .3); [wb(g, "wood", s * .58, 1.0 + 1.7 * k, .17, .86, 1.45, .06, "#7a4a30", .03, .35) for s in (-1, 1) for k in (0, 1)]; [g.ball("gloss", (s * .12, 2.6, .24), .07, ORO, 9, 7) for s in (-1, 1)]; wb(g, "stone", 0, 4.7, .16, 3.2, .3, .3, S, .03, .4); wb(g, "plain", 1.75, 4.6, .30, .34, .34, .22, RED, .05, .3); g.cyl("gloss", (1.75, 4.77, .42), (1.75, 4.77, .50), .24, "#ff5a48", n=18)
    for x in (-4.4, 4.4): wb(g, "stone", x, 1.2, .02, 1.5, 2.9, .14, lite(S, .2), .04, .4); g.box("glasslit", x, 1.4, .10, 1.1, 2.5, .04, "#ffe0a0"); [g.cyl("plain", (x + u, 1.4, .18), (x + u, 3.9, .18), .03, K, n=6) for u in (-.36, 0, .36)]
    for x in (-4.4, 4.4): lampost(g, x, 2.2, 3.2)
    return g
def walk():
    g = Geo(); C = "#c8d4e4"
    for s in (-1, 1): tube(g, [(s * .27, .04, .20), (s * .25, .80, .10), (s * .24, .86, 0), (s * .25, .80, -.16), (s * .28, .04, -.26)], .020, C, 8, 6, "gloss"); g.cyl("plain", (s * .24, .86, -.12), (s * .24, .86, .10), .034, K, n=8); [g.ball("plain", (s * a, .05, z), .062, "#c8e83c", 10, 7) for a, z in ((.27, .20), (.28, -.26))]; g.cyl("gloss", (s * .265, .36, .16), (s * .265, .36, -.21), .014, C, n=6)
    [g.cyl("gloss", (-.26, y, .14), (.26, y, .14), .016, C, n=6) for y in (.42, .66)]; wb(g, "wood", 0, .44, .24, .38, .22, .18, "#a86a3c", .03, .3); g.cyl("gloss", (.16, .80, .14), (.16, .80, .18), .05, ORO, n=12); return g
def hat():
    g = Geo(); lathe(g, (0, 0, 0), [(.30, .02), (.31, .03), (.17, .05), (.165, .12), (.12, .19), (.0, .20)], "#ff7ab0", 24); g.cyl("plain", (0, .05, 0), (0, .09, 0), .175, "#c0307a", n=24)
    for k in range(6): a = k * PI / 3; ell(g, (.17 + .05 * math.cos(a), .10 + .05 * math.sin(a), .06), (.035, .035, .02), "#fff6e0", 8, 6)
    g.ball("plain", (.17, .10, .075), .028, ORO, 8, 6); return g
def roof(): g = Geo(); wb(g, "plain", 0, 0, 0, 1.30, .44, .16, "#fbf2dc", .03, .4); [wb(g, "plain", s * .5, -.08, 0, .10, .10, .5, K, .02) for s in (-1, 1)]; return g
def bar(): g = Geo(); wb(g, "plain", 0, 0, 0, 1.2, .06, .34, "#2a3040", .02, .4); wb(g, "gloss", 0, .05, 0, .18, .13, .30, "#e8eef6", .03, .4); return g
def sign(): g = Geo(); g.cyl("plain", (0, 0, 0), (0, 3.3, 0), .05, "#9aa4b4", n=9); g.cyl("plain", (0, 2.75, .04), (0, 2.75, .08), .62, "#fbf6ea", n=36); g.cyl("plain", (0, 2.75, .03), (0, 2.75, .07), .68, RED, n=36); wb(g, "stone", 0, 0, 0, .3, .12, .3, "#a8a0a0", .02); return g
def hyd():
    g = Geo(); R_ = "#d8382e"; lathe(g, (0, 0, 0), [(.20, 0), (.20, .08), (.15, .10), (.15, .56), (.19, .58), (.19, .64), (.14, .74), (.04, .82), (0, .84)], R_, 18); [g.cyl("plain", (s * .14, .42, 0), (s * .26, .42, 0), .08, ORO, n=10) for s in (-1, 1)]; g.cyl("plain", (0, .42, .14), (0, .42, .27), .10, ORO, n=10); return g
def bars(): g = Geo(); [g.cyl("gloss", (x, 0, 0), (x, 3.2, 0), .045, "#8a96ac", n=10) for x in np.arange(-1.5, 1.6, .33)]; [wb(g, "plain", 0, y, 0, 3.4, .12, .14, "#6a7690", .02, .4) for y in (.1, 1.0, 3.0)]; return g
def cell():
    g = Geo(); wz(g, "brick", -3, 3, 0, 3.6, 2.6, "#8a90b0", (12, 8)); [wx(g, "brick", s * 2.4, 0, 3.6, -2, 2.6, "#8a90b0", (8, 8), -s) for s in (-1, 1)]; fl(g, "slab", -3, 3, -2.5, 2.6, 0, "#9a9cb4", (10, 8)); cl(g, "plaster", -3, 3, -2.5, 2.6, 3.5, "#7a80a0"); wb(g, "wood", 0, .42, 2.1, 3.6, .10, .8, "#a87a50", .02, .3); [wb(g, "wood", s * 1.5, 0, 2.1, .12, .42, .7, "#8a5a38", .02) for s in (-1, 1)]
    g.box("bulb", 1.1, 2.2, 2.56, .8, .7, .04, "#fff0c0"); [g.cyl("plain", (1.1 + u, 2.2, 2.50), (1.1 + u, 2.9, 2.50), .03, K, n=6) for u in (-.2, 0, .2)]; [wb(g, "plain", -1.6 + .09 * k + .16 * (k // 5), 1.9, 2.57, .025, .26, .02, "#e8ecf8", .004) for k in range(10)]; return g
M = {k: globals()[k] for k in "bank walk hat roof bar sign hyd bars cell".split()}
build(M, "te_", ("bank", "cell"), sys.argv[1:])
