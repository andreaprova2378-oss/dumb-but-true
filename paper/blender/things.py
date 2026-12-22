"""Library of hero objects. python3 things.py <name> [size]  ->  ../models/<name>.glb   (metres, z up, front towards -y). Add a function = add an object."""
import sys, math, random, bpy
from kit import *
W = lambda n, a, b=None, **k: mat(n, a, b, **k)
def _ball(m, dents, r=0.5, seg=110):
    R = random.Random(9); D = [(Ve((R.gauss(0, 1), R.gauss(0, 1), R.gauss(0, 1))).normalized(), R.uniform(0.14, 0.34), R.uniform(0.05, 0.1)) for _ in range(dents)]
    def f(u, v):
        n = Ve((math.sin(math.pi * v) * math.cos(2 * math.pi * u), math.sin(math.pi * v) * math.sin(2 * math.pi * u), math.cos(math.pi * v))); k = 1
        for c, w, d in D:
            q = n.angle(c) / w
            if q < 1.35: k -= d * ((1 - q * q) if q < 1 else -0.25 * math.sin((q - 1) / 0.35 * math.pi))
        return tuple(n * r * k + Ve((0, 0, r)))
    return grid("ball", f, seg, seg, m)
def ball_ugly():
    _ball(W("old", "#d8c49a", "#f6ecd0", noise=4), 40); s = W("scar", "#5a4030"); R = random.Random(3)
    for k in range(9): # scratches lying on the skin
        a, b = R.uniform(0, 6.28), R.uniform(0.5, 2.5); rope([(0.5 * math.sin(b + 0.03 * i) * math.cos(a + 0.05 * i), 0.5 * math.sin(b + 0.03 * i) * math.sin(a + 0.05 * i), 0.5 + 0.5 * math.cos(b + 0.03 * i)) for i in range(8)], 0.007, s)
def ball_new(): _ball(W("new", "#fffdf6", "#f4f0ff", noise=2), 0, seg=64)
def hammer():
    w, i, d = W("ash", "#a8683a", "#d79a5c", scale=(1, 1, 0.12), noise=26), W("iron", "#4c5568", "#7d8aa0", noise=9), W("edge", "#c4ccd8")
    rod((0, 0, 0), (0, 0, 1.0), 0.045, w, 0.032, 14); box((0, 0, 1.06), (0.2, 0.15, 0.17), i, bevel=0.03); rod((0.1, 0, 1.06), (0.27, 0, 1.06), 0.075, i, n=18); rod((0.27, 0, 1.06), (0.31, 0, 1.06), 0.1, d, n=18); mesh("claw", [(-0.1, -0.07, 1.12), (-0.1, 0.07, 1.12), (-0.34, 0.05, 0.97), (-0.34, -0.05, 0.97), (-0.1, -0.07, 1.02), (-0.1, 0.07, 1.02)], [(0, 1, 2, 3), (4, 3, 2, 5), (0, 3, 4), (1, 5, 2)], i, smooth=False)
def oak():
    R = random.Random(5); b = W("bark", "#5a3a2c", "#8a5f42", scale=(1, 1, 0.2), noise=14); L = [W("leaf%d" % k, *c, noise=7) for k, c in enumerate([("#2f7a3e", "#4fa84a"), ("#3f9444", "#74c254"), ("#256a45", "#3f9a50")])]
    rod((0, 0, 0), (0.1, 0, 2.2), 0.42, b, 0.27, 12)
    for a in range(5): rod((0.42 * math.cos(a * 1.26), 0.42 * math.sin(a * 1.26), -0.05), (0.05, 0, 0.8), 0.16, b, 0.1, 8)
    for k in range(7): a = k * 0.9; rod((0.1, 0, 1.7 + 0.1 * k), (1.5 * math.cos(a), 1.5 * math.sin(a), 3.0 + 0.22 * k), 0.15, b, 0.05, 8)
    for k in range(38): # clumps of leaves on an umbrella shape
        a, q = R.uniform(0, 6.28), R.random() ** 0.5; r = 2.3 * q; s = R.uniform(0.55, 0.95); z = 3.3 + 1.7 * (1 - q * q) + R.uniform(-0.3, 0.3)
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3, radius=s, location=(r * math.cos(a), r * math.sin(a), z)); o = bpy.context.object; o.scale.z = 0.72; o.data.materials.append(L[k % 3]); bpy.ops.object.shade_smooth()
        for v in o.data.vertices: v.co *= 1 + 0.16 * math.sin(v.co.x * 9 + k) * math.sin(v.co.y * 8 + 2 * k) * math.cos(v.co.z * 9)
def clubhouse():
    wall, wd, rf, st, gl, tr = W("wall", "#f0dfba", "#fff3d6", planks=0.24, noise=3, gap="#b59a72"), W("post", "#fff9ea", "#f0e6cf"), W("roof", "#a83c36", "#d05a48", planks=0.2, noise=6, gap="#6a2428"), W("stone", "#7f7a86", "#a8a4ac", noise=4), W("glass", "#2f5a7a", "#6fb0c8", noise=1.5), W("door", "#2f6a58", "#3f8a70", noise=8)
    box((0, 0, 0.2), (9.4, 5.4, 0.4), st, bevel=0.06); box((0, 0.5, 1.9), (8, 3.6, 3.0), wall); box((0, -1.9, 0.44), (9, 1.6, 0.1), W("deck", "#8a5a3a", "#b57c50", planks=0.16, axis="x"))
    def roof(cx, cy, w, d, z, h): # hipped, with thick eaves
        a, b, r = w / 2 + 0.4, d / 2 + 0.4, max(w / 2 - d / 2, 0.02); mesh("r", [(cx - a, cy - b, z), (cx + a, cy - b, z), (cx + a, cy + b, z), (cx - a, cy + b, z), (cx - r, cy, z + h), (cx + r, cy, z + h)], [(0, 1, 5, 4), (2, 3, 4, 5), (1, 2, 5), (3, 0, 4)], rf, smooth=False, solid=0.14)
    roof(0, 0.5, 8, 3.6, 3.4, 1.9); mesh("porch", [(-4.8, -2.9, 2.75), (4.8, -2.9, 2.75), (4.4, -1.2, 3.35), (-4.4, -1.2, 3.35)], [(0, 1, 2, 3)], rf, smooth=False, solid=0.12)
    for x in (-4.3, -2.6, -0.95, 0.95, 2.6, 4.3): rod((x, -2.6, 0.45), (x, -2.6, 2.8), 0.1, wd, 0.085, 12); box((x, -2.6, 0.55), (0.3, 0.3, 0.2), wd); box((x, -2.6, 2.72), (0.28, 0.28, 0.12), wd)
    for x0, x1 in ((-4.3, -0.95), (0.95, 4.3)):
        box(((x0 + x1) / 2, -2.6, 1.3), (x1 - x0, 0.08, 0.08), wd)
        for k in range(12): box((x0 + (x1 - x0) * (k + 0.5) / 12, -2.6, 0.92), (0.05, 0.05, 0.72), wd, bevel=0.01)
    box((0, -1.33, 1.5), (1.3, 0.1, 2.1), wd); box((0, -1.38, 1.45), (1.1, 0.1, 1.95), tr); rod((0.4, -1.47, 1.45), (0.4, -1.42, 1.45), 0.06, W("brass", "#d8a83c"))
    for x in (-3.1, -1.75, 1.75, 3.1):
        box((x, -1.33, 1.95), (1.05, 0.1, 1.35), wd); box((x, -1.38, 1.95), (0.88, 0.06, 1.18), gl); box((x, -1.42, 1.95), (0.05, 0.05, 1.18), wd); box((x, -1.42, 1.95), (0.88, 0.05, 0.05), wd); box((x, -1.45, 1.2), (1.1, 0.24, 0.2), W("pot", "#a8573a", "#c8744a"))
        for k in range(6): bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=0.13, location=(x - 0.45 + 0.18 * k, -1.47, 1.4)); bpy.context.object.data.materials.append(W("fl%d" % (k % 3), ["#e2483d", "#ffd23c", "#4fa84a"][k % 3]))
    box((2.4, 0.9, 5.0), (0.7, 0.7, 1.7), st, bevel=0.05); box((2.4, 0.9, 5.9), (0.9, 0.9, 0.16), st); box((0, -0.55, 4.3), (1.5, 1.0, 0.9), wall); roof(0, -0.55, 1.3, 0.9, 4.75, 0.7); rod((0, -1.06, 4.35), (0, -1.12, 4.35), 0.36, wd, n=24); rod((0, -1.1, 4.35), (0, -1.15, 4.35), 0.3, W("face", "#fffaf0"), n=24); box((0, -1.17, 4.45), (0.03, 0.02, 0.2), tr, bevel=0); box((0.08, -1.17, 4.35), (0.16, 0.02, 0.03), tr, bevel=0)
def shed():
    """a cutaway workshop: back wall with tools, side walls, bench, window; open to -y"""
    wl, bn, i, dk = W("boards", "#6a4632", "#9a6a48", planks=0.32, axis="x", noise=9, scale=(1, 1, 0.15)), W("bench", "#a06a3c", "#cf9558", scale=(0.12, 1, 1), noise=20), W("iron", "#4c5568", "#7d8aa0", noise=9), W("dark", "#3a2a34")
    box((0, 1.7, 1.6), (6, 0.16, 3.6), wl); [box((s * 3, 0, 1.6), (0.16, 3.5, 3.6), W("side", "#5c3c2e", "#85583e", planks=0.32, axis="y", noise=9)) for s in (-1, 1)]; box((0, 0, -0.08), (6.2, 3.8, 0.16), W("floor", "#7a5238", "#a87850", planks=0.4, axis="y", noise=12))
    for x in (-2, 0, 2): box((x, 0, 3.3), (0.2, 3.5, 0.24), bn)
    box((0, 0.9, 0.98), (3.8, 1.2, 0.16), bn, bevel=0.03); box((0, 1.35, 0.3), (3.6, 0.3, 0.08), bn); [box((x, y, 0.45), (0.2, 0.2, 0.9), bn) for x in (-1.7, 1.7) for y in (0.45, 1.35)]
    box((-1.45, 0.45, 1.2), (0.5, 0.34, 0.26), i); box((-1.45, 0.3, 1.38), (0.6, 0.12, 0.2), i); box((-1.45, 0.62, 1.38), (0.6, 0.12, 0.2), i); rod((-1.45, 0.0, 1.22), (-1.45, 0.3, 1.22), 0.035, i); rod((-1.68, 0.02, 1.22), (-1.22, 0.02, 1.22), 0.022, i)
    box((1.9, 1.6, 2.1), (1.2, 0.1, 1.1), bn); box((1.9, 1.56, 2.1), (1.0, 0.08, 0.9), W("night", "#1c3a6a", "#4a7ab0", noise=1)); box((1.9, 1.5, 2.1), (0.06, 0.06, 0.9), bn); box((1.9, 1.5, 2.1), (1.0, 0.06, 0.06), bn)
    box((-0.7, 1.6, 2.2), (2.9, 0.05, 1.2), W("peg", "#b98a58", "#cfa06a"))
    for k, (x, l) in enumerate([(-1.9, 0.7), (-1.55, 0.55), (-1.2, 0.8), (-0.3, 0.6), (0.05, 0.75)]): rod((x, 1.52, 2.65 - l), (x, 1.52, 2.65), 0.035, bn); box((x, 1.5, 2.65), (0.28 - 0.03 * k, 0.1, 0.13), i)
    mesh("saw", [(-0.95, 1.52, 2.65), (-0.6, 1.52, 2.6), (-0.68, 1.52, 1.85), (-0.8, 1.52, 1.85)], [(0, 1, 2, 3)], W("steel", "#aab6c4", "#d5dde6"), smooth=False, solid=0.02); box((-0.77, 1.5, 2.7), (0.36, 0.08, 0.16), W("grip", "#c9513f"))
    for k in range(7): c = ["#c9513f", "#3f8a70", "#d8a83c", "#5a7ab0"][k % 4]; h = 0.22 + 0.05 * (k % 3); rod((0.55 + 0.27 * k * 0.8, 1.42, 1.06), (0.55 + 0.27 * k * 0.8, 1.42, 1.06 + h), 0.1, W("tin%d" % (k % 4), c), n=16)
    for k, (x, y, s) in enumerate([(-2.4, 1.0, 0.7), (-2.35, 0.95, 0.5), (2.45, 0.7, 0.75)]): box((x, y, s / 2 + (0.7 if k == 1 else 0)), (s, s, s), W("crate", "#a8743f", "#cfa066", planks=0.17, noise=8), rot=(0, 0, 0.2 * k))
    rod((2.3, -0.4, 0), (2.3, -0.4, 0.6), 0.26, i, 0.32, 18); [rod((2.3 + 0.1 * math.cos(k), -0.4 + 0.1 * math.sin(k), 0.1), (2.3 + 0.32 * math.cos(k), -0.4 + 0.32 * math.sin(k), 1.5 + 0.1 * (k % 3)), 0.02, W("steel", "#aab6c4", "#d5dde6")) for k in range(6)]
    rope([(0, 0.6, 3.2), (0, 0.6, 2.75)], 0.015, dk); mesh("shade", [(0.3 * math.cos(k * 0.524), 0.6 + 0.3 * math.sin(k * 0.524), 2.5) for k in range(12)] + [(0.07 * math.cos(k * 0.524), 0.6 + 0.07 * math.sin(k * 0.524), 2.76) for k in range(12)], [(k, (k + 1) % 12, 12 + (k + 1) % 12, 12 + k) for k in range(12)], tr2(), solid=0.02)
def tr2(): return W("lampgreen", "#2f7a5a", "#3f9a70")
if __name__ == "__main__":
    n = sys.argv[1]; start(); globals()[n](); bake(f"../models/{n}", int(sys.argv[2]) if len(sys.argv) > 2 else 1024)
