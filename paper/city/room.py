"""Walls for rooms: from room import *. fl floor, cl ceiling, wz faces -z, wzb faces +z, wx faces s (+1 / -1 along x); each takes a colour and cells nv for the baked shadow. hole(...) = wall along z with door openings."""
import random, math; from geo import *; from kitp import wb, lite, crate, barrel, lampost, bench, armchair, safe; from smooth import ell, tube, sl, grid
PI = math.pi; RED, ORO, K, CREAM = "#d8382e", "#f4c83c", "#2a2636", "#fbf2dc"
def fl(g, m, x0, x1, z0, z1, y, c, nv=(6, 6), tile=2): g.poly(m, [(x0, y, z1), (x1, y, z1), (x1, y, z0), (x0, y, z0)], c, nv=nv, tile=tile)
def cl(g, m, x0, x1, z0, z1, y, c, nv=(6, 6), tile=2): g.poly(m, [(x0, y, z0), (x1, y, z0), (x1, y, z1), (x0, y, z1)], c, nv=nv, tile=tile)
def wz(g, m, x0, x1, y0, y1, z, c, nv=(6, 6), tile=2): g.poly(m, [(x1, y0, z), (x0, y0, z), (x0, y1, z), (x1, y1, z)], c, nv=nv, tile=tile)
def wzb(g, m, x0, x1, y0, y1, z, c, nv=(6, 6), tile=2): g.poly(m, [(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)], c, nv=nv, tile=tile)
def wx(g, m, x, y0, y1, z0, z1, c, nv=(6, 6), s=1, tile=2): g.poly(m, [(x, y0, z1), (x, y0, z0), (x, y1, z0), (x, y1, z1)] if s > 0 else [(x, y0, z0), (x, y0, z1), (x, y1, z1), (x, y1, z0)], c, nv=nv, tile=tile)
def lathe(g, c, prof, col, n=22, m="plain"): grid(g, m, [[(c[0] + r * math.cos(a), c[1] + y, c[2] + r * math.sin(a)) for a in np.linspace(0, 2 * PI, n + 1)] for r, y in prof], col, ctr=[(c[0], c[1] + y, c[2]) for _, y in prof], wrap=True)
def build(M, pre, big=(), argv=()):
    for n in argv or M: A = M[n]().arrays(); bake(A, 16 if n in big else 24, 2.0 if n in big else .6, .72, skip=("bulb", "glow")); save(A, pre + n + ".bin")
