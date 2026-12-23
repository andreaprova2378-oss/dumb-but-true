"""Body shop: a room with a rack for nine wrecks (3 x 3), bench, tyres, tools, roller door -> garage.bin. Floor y 0, back wall z -5, open towards +z."""
from geo import *
import random; R = random.Random(5); g = Geo(); W, H, D = 8.6, 10.4, 5.2
g.poly("slab", [(-W, 0, 9), (W, 0, 9), (W, 0, -D), (-W, 0, -D)], "#c4bfc4", tile=4, nv=(24, 20)); g.poly("brick", [(-W, 0, -D), (W, 0, -D), (W, H, -D), (-W, H, -D)], "#d08a68", nv=(24, 16)); g.poly("brick", [(-W, 0, 9), (-W, 0, -D), (-W, H, -D), (-W, H, 9)], "#d08a68", nv=(18, 16)); g.poly("brick", [(W, 0, -D), (W, 0, 9), (W, H, 9), (W, H, -D)], "#d08a68", nv=(18, 16)); g.poly("wood", [(-W, H, -D), (W, H, -D), (W, H, 9), (-W, H, 9)], "#7a5a48")
S = "#e8892a"
for x in (-4.95, -1.65, 1.65, 4.95):
    for z in (-4.6, -.6): g.box("metal", x, 0, z, .26, 9.6, .26, "#3a5f8a")
for y in (2.95, 6.05): [g.box("metal", 0, y, z, 10.2, .24, .22, S) for z in (-4.4, -.55)]; [g.box("metal", x, y + .05, -2.5, .16, .12, 4, "#7a8494") for x in np.arange(-4.7, 4.8, .74)]
for x in np.arange(-7, 8, 3.5): g.box("wood", x, H - .5, 2, .3, .4, 14, "#5a4034")
for sx, n in ((-5.9, 5), (-5.0, 3), (5.9, 6)):
    for k in range(n): g.cyl("plain", (sx, .26 * k, 2.6), (sx, .26 * k + .24, 2.6), .42, "#2a2832", n=20); g.cyl("plain", (sx, .26 * k + .24, 2.6), (sx, .26 * k + .245, 2.6), .2, "#8a8a98", n=14)
g.box("metal", 4.4, 0, 2.3, 1.3, 1.25, .7, "#d8323c"); [g.box("plain", 4.4, .14 + .27 * k, 2.66, 1.16, .22, .04, "#b8242e") for k in range(4)]; [g.box("metal", 4.4, .26 + .27 * k, 2.7, .5, .035, .04, "#e8eef4") for k in range(4)]
g.box("wood", -4.6, .85, 2.2, 2.4, .12, .9, "#b0703f"); [g.box("wood", -4.6 + a * 1.05, 0, 2.2 + b * .35, .13, .85, .13, "#8a5434") for a in (-1, 1) for b in (-1, 1)]
for k in range(6): h = R.uniform(.16, .4); g.cyl("metal", (-5.6 + .38 * k, .97, 2.1), (-5.6 + .38 * k, .97 + h, 2.1), .11, R.choice(["#e2483d", "#4f82e0", "#ffd23c", "#4fa84a"]), n=12)
for x in (-5, 0, 5): g.cyl("plain", (x, H, 2.6), (x, 8.8, 2.6), .03, "#2a2832", n=6); g.cyl("metal", (x, 8.4, 2.6), (x, 8.85, 2.6), .62, "#2f6a5a", .1, n=18); g.ball("bulb", (x, 8.38, 2.6), .2, "#fff2cc", n=12, m=8)
for k in range(0): x, z = R.uniform(-5, 5), R.uniform(1.5, 7); g.cyl("plain", (x, 0, z), (x, .006, z), R.uniform(.3, .8), "#6a6472", n=16)
A = g.arrays(); bake(A, 32, 2.6, .85, skip=("bulb",)); save(A, "garage.bin")
