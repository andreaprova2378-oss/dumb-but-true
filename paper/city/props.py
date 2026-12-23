"""Traffic light (pole at 0,0, arm towards -x, heads facing +z; lamps are separate materials) -> tlight.bin"""
from geo import *
g = Geo(); D, Y = "#2f3a44", "#e9b021"
g.cyl("plain", (0, 0, 0), (0, .45, 0), .2, D, n=10); g.cyl("plain", (0, .45, 0), (0, 6.5, 0), .12, D, .09, n=10); g.cyl("plain", (0, 6.1, 0), (-6.6, 6.5, 0), .075, D, .05, n=8); g.cyl("plain", (0, 4.6, 0), (-1.6, 6.15, 0), .04, D, n=6)
def head(x, y, k=1):
    g.push(x, y, .05, 0, k); g.box("metal", 0, -1.2, .1, .46, 1.24, .32, Y, tile=9); g.box("plain", 0, -1.24, .02, .58, 1.32, .04, "#1c1a22")
    for i, m in enumerate(("red", "yel", "grn")):
        cy = -.2 - i * .39; g.cyl(m, (0, cy, .262), (0, cy, .275), .145, "#ffffff", n=18)
        V = [(.165 * math.cos(a), cy + .165 * math.sin(a)) for a in np.linspace(-.35, math.pi + .35, 13)]
        for p, q in zip(V, V[1:]): g.poly("plain", [(p[0], p[1], .26), (q[0], q[1], .26), (q[0], q[1], .5), (p[0], p[1], .5)], "#1c1a22"); g.poly("plain", [(q[0], q[1], .26), (p[0], p[1], .26), (p[0], p[1], .5), (q[0], q[1], .5)], Y)
    g.pop()
head(-2.6, 6.2); head(-5.7, 6.4); A = g.arrays(); bake(A, 24, .8, .6, skip=("red", "yel", "grn")); save(A, "tlight.bin")
