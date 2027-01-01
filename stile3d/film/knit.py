"""This grandma is knitting a hat for the cannon that's about to blow up her house (1/1/2027)."""
from recita import *

ARM.update(torch=(.62, 1.25, 1.22, 1.15, 1.02, .42), nl=(-.45, 1.25, -.05, 2.0, .48, 1.62), nr=(.62, 1.25, 1.15, 1.85, 1.42, 1.40))      # both hands on the edge of the hat
CAN = (.98, -1.55, 18, 6)                      # cannon: x, y, turned to the left, raised


# ---- 01a hook: grandma knits the hat straight on the muzzle; her house is right in front of it
def g01(f):
    k = .07 * sin(f * .9)
    return spec(f, 4, "granny", [(0, "down"), (14, "happy"), (30, "down")], "up", "smile", ARM["nl"], ARM["nr"], kn=(.95, 1.35, k), sh="3f9f95", bd="plaid,8a5fb0,c9a6e8", tw="0.3", blink=False)


shot("01a", 30, "camp", [(0, (-.30, -4.0, 2.15), (-.20, .6, 1.62), 30, -2), (30, (-.55, -3.7, 2.05), (-.25, .6, 1.68), 30, 1)],
     [A(.37, lambda f: (-.88, -.62, 0), g01, 340),
      A(.365, lambda f: (.95, 1.25, .24), lambda f: spec(f, 2, "soldier", [(0, "sideL"), (20, "blink"), (23, "wide")], "up", "o", [(0, "down")], ARM["torch"], to=(1.02, .42, .10 * sin(f * 1.1)), tw="-0.5", blink=False), 200)],
     cannon=CAN, yarn=(-.98, -1.15, .29), threads=[((-.95, -1.15, .55), (-.52, -.66, 1.22), .10)], cap=[(0, "This grandma is knitting a hat")])
