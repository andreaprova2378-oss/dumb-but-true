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
    wl, bn, i, dk = W("boards", "#8a5638", "#b07a50", planks=0.32, axis="x", noise=9, scale=(1, 1, 0.15)), W("bench", "#a06a3c", "#cf9558", scale=(0.12, 1, 1), noise=20), W("iron", "#4c5568", "#7d8aa0", noise=9), W("dark", "#3a2a34")
    box((0, 1.7, 1.6), (6, 0.16, 3.6), wl); [box((s * 3, 0, 1.6), (0.16, 3.5, 3.6), W("side", "#5c3c2e", "#85583e", planks=0.32, axis="y", noise=9)) for s in (-1, 1)]; box((0, 0, -0.08), (6.2, 3.8, 0.16), W("floor", "#5a5a90", "#7474aa", planks=0.4, axis="y", noise=12))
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
def _glove(m, cuff, right=False, at=(0, 0, 0), rot=(0, 0, 0), s=1.0, n=10):
    """0.24 m glove lying on its back, fingers towards +y; returns joined object"""
    k = -1 if right else 1; a = []
    a.append(box((0, 0, 0.03), (0.13, 0.14, 0.06), m, bevel=0.024)); fing = [(-0.048, 0.1, -0.1), (-0.017, 0.125, -0.03), (0.016, 0.12, 0.04), (0.047, 0.095, 0.12)]
    for x, l, t in fing: a.append(rod((k * x, 0.05, 0.03), (k * (x + l * t), 0.06 + l, 0.034), 0.021, m, 0.018, n)); bpy.ops.mesh.primitive_uv_sphere_add(segments=n, ring_count=6, radius=0.0185, location=(k * (x + l * t), 0.06 + l, 0.034)); a.append(bpy.context.object); a[-1].data.materials.append(m)
    a.append(rod((k * 0.05, -0.04, 0.03), (k * 0.125, 0.045, 0.036), 0.025, m, 0.02, n)); bpy.ops.mesh.primitive_uv_sphere_add(segments=n, ring_count=6, radius=0.0205, location=(k * 0.125, 0.045, 0.036)); a.append(bpy.context.object); a[-1].data.materials.append(m)
    a.append(box((0, -0.11, 0.03), (0.15, 0.09, 0.075), cuff, bevel=0.02))
    bpy.ops.object.select_all(action="DESELECT"); [o.select_set(True) for o in a]; bpy.context.view_layer.objects.active = a[0]; bpy.ops.object.convert(target="MESH"); bpy.ops.object.join(); o = bpy.context.object; bpy.ops.object.transform_apply(location=True, rotation=True, scale=True); 
    if n < 8: k = o.modifiers.new('d', 'DECIMATE'); k.ratio = 0.33
    o.location = at; o.rotation_euler = rot; o.scale = (s, s, s); return o
GL = [("#c9413a", "#e86a52"), ("#d8a83c", "#f4cf62"), ("#2f8a8a", "#4fb8ae"), ("#7a4a9a", "#a070c0")]
def glove_left(): _glove(W("g0", *GL[0], noise=9), W("cuff", "#fff1d6", "#f0dcb4"), s=4, n=16)
def glove_right(): _glove(W("g0", *GL[0], noise=9), W("cuff", "#fff1d6", "#f0dcb4"), True, s=4, n=16)
def glove_heap(): # a hill of left gloves, 3 m wide
    R = random.Random(2); c = W("cuff", "#fff1d6", "#f0dcb4")
    grid("hill", lambda u, v: (1.45 * v * math.cos(6.2832 * u), 1.45 * v * math.sin(6.2832 * u), 1.25 * (1 - v * v) ** 1.1), 30, 10, W("in", "#6a2a34", "#8a3a3a"))
    for k in range(230):
        q = R.random() ** 0.62; a = R.uniform(0, 6.283); r = 1.5 * q; z = 1.28 * max(0, 1 - q * q) ** 1.1; i = R.randrange(4); _glove(W("g%d" % i, *GL[i], noise=9), c, at=(r * math.cos(a), r * math.sin(a), z), rot=(R.uniform(-0.5, 0.5) - 0.7 * q * math.sin(a), R.uniform(-0.4, 0.4) + 0.7 * q * math.cos(a), R.uniform(0, 6.28)), s=1.45, n=6)
def crate():
    b, d, i = W("cr", "#a8743f", "#d2a368", planks=0.2, noise=8, gap="#3a2218"), W("frame", "#8a5a34", "#b57c48", noise=12), W("iron", "#4c5568", "#7d8aa0", noise=9)
    box((0, 0, 0.5), (0.94, 0.94, 0.94), b)
    for x in (-0.46, 0.46):
        for y in (-0.46, 0.46): box((x, y, 0.5), (0.12, 0.12, 1.0), d)
    for z in (0.06, 0.94):
        for s in (-0.46, 0.46): box((0, s, z), (1.0, 0.12, 0.12), d); box((s, 0, z), (0.12, 1.0, 0.12), d)
    for s in (-0.485, 0.485): box((0, s, 0.5), (0.1, 0.05, 1.12), d, rot=(0, 0.78, 0))
    for x in (-0.46, 0.46):
        for z in (0.06, 0.94): rod((x, -0.53, z), (x, -0.5, z), 0.03, i)
def warehouse():
    """long hall seen from -y: trusses, brick, big door at the back, windows with light, shelves; floor empty"""
    br, ti, fl, st, gl = W("brick", "#c2583c", "#dc7450", planks=0.16, noise=10, gap="#5a2c2c"), W("timber", "#7a5236", "#a87850", noise=14, scale=(1, 0.2, 1)), W("floor", "#6f78b0", "#8a94c6", planks=1.2, axis="y", noise=3, gap="#5a4a4c"), W("stone", "#7f7a86", "#a8a4ac", noise=4), W("glow", "#ffe2a0", "#fff4cf", noise=1)
    box((0, 0, -0.1), (10, 16, 0.2), fl); box((0, 8, 3), (10, 0.3, 6), br); [box((s * 5, 0, 3), (0.3, 16, 6), br) for s in (-1, 1)]
    for y in range(-6, 8, 3):
        for s in (-1, 1): box((s * 4.7, y, 2.6), (0.35, 0.4, 5.2), ti); rod((s * 4.6, y, 3.6), (s * 2.6, y, 5.2), 0.12, ti, n=6); box((s * 4.75, y + 1.5, 3.6), (0.2, 1.5, 1.7), ti); box((s * 4.66, y + 1.5, 3.6), (0.1, 1.25, 1.45), gl); box((s * 4.6, y + 1.5, 3.6), (0.06, 0.07, 1.45), ti, bevel=0); box((s * 4.6, y + 1.5, 3.6), (0.06, 1.25, 0.07), ti, bevel=0)
        box((0, y, 5.25), (9.6, 0.35, 0.4), ti); rod((0, y, 5.3), (0, y, 7.2), 0.14, ti, n=6); [rod((s * 4.8, y, 5.4), (0, y, 7.3), 0.15, ti, n=6) for s in (-1, 1)]
    mesh("rf", [(-5.2, -8, 5.5), (0, -8, 7.5), (5.2, -8, 5.5), (-5.2, 8.2, 5.5), (0, 8.2, 7.5), (5.2, 8.2, 5.5)], [(0, 1, 4, 3), (1, 2, 5, 4)], W("rf", "#5a4a86", "#7464a0", planks=0.5, axis="y", noise=6), smooth=False)
    box((0, 7.8, 2.0), (3.6, 0.2, 4.0), ti); [box((s * 0.85, 7.68, 1.9), (1.6, 0.12, 3.7), W("door", "#2f6a68", "#439088", planks=0.4, axis="x", noise=8)) for s in (-1, 1)]; [rod((s * 0.85 - 0.7, 7.58, 0.4), (s * 0.85 + 0.7, 7.58, 3.4), 0.08, ti, n=6) for s in (-1, 1)]
    for s, y in ((-1, 1.5), (1, -1.5), (-1, 4.5)):
        for z in (0.1, 1.2, 2.3): box((s * 4.1, y, z), (0.9, 2.2, 0.1), ti)
        for k in range(7): c = GL[k % 4]; box((s * 4.1, y - 0.8 + 0.27 * (k % 7), 0.15 + 1.1 * (k % 3) + 0.2), (0.5, 0.24, 0.4), W("bx%d" % (k % 4), *c))
    for y in (-3, 3): rope([(0, y, 5.1), (0, y, 4.3)], 0.02, st); rod((0, y, 4.0), (0, y, 4.3), 0.42, W("lamp", "#2f6a58"), 0.1, 18)
def quay():
    """harbour front: stone quay, sheds, crane, bollards, ropes; water towards -y"""
    st, ti, i, rf = W("st", "#8c90c0", "#a8acd6", planks=0.5, noise=4, gap="#5a5468"), W("timber", "#7a5236", "#a87850", noise=14), W("iron", "#3f4a60", "#66748c", noise=9), W("roof", "#a83c36", "#d05a48", planks=0.24, noise=6, gap="#6a2428")
    box((0, 5, -0.8), (30, 10, 1.6), st); box((0, 0.1, 0.06), (30, 0.6, 0.14), W("lip", "#c2bcc4", "#d8d2d4", noise=5), bevel=0.04)
    R = random.Random(4); H = [("#d8a050", "#eebf74"), ("#4f8f9a", "#78b4b4"), ("#d87a68", "#f0a088"), ("#e8d8b0", "#fff0cf"), ("#7a9a5a", "#a0be78")]
    x = -14.5
    for k in range(8):
        w = R.uniform(3.0, 4.2); h = R.uniform(3.6, 6.2); cx = x + w / 2; wm = W("h%d" % (k % 5), *H[k % 5], planks=0.35, noise=5, gap="#5a4048"); box((cx, 8, h / 2), (w - 0.1, 3.4, h), wm); mesh("g", [(x - 0.15, 6.0, h), (x + w + 0.15, 6.0, h), (cx, 6.0, h + 1.7), (x - 0.15, 9.8, h), (x + w + 0.15, 9.8, h), (cx, 9.8, h + 1.7)], [(0, 1, 2), (3, 5, 4), (0, 2, 5, 3), (1, 4, 5, 2)], rf if k % 2 else W("roof2", "#4a5a78", "#6a7c9a", planks=0.24, noise=6), smooth=False, solid=0.1)
        box((cx, 6.25, 1.05), (1.5, 0.12, 2.1), ti); box((cx, 6.18, 1.0), (1.25, 0.1, 1.95), W("dr%d" % (k % 3), *[("#2f6a68", "#439088"), ("#7a2f3a", "#a04a50"), ("#3a4a7a", "#5a6ca0")][k % 3], planks=0.3, axis="x"))
        for wx in (-0.8, 0.8):
            for wz in ([2.9] if h < 4.6 else [2.9, 4.4]): box((cx + wx, 6.25, wz), (0.8, 0.12, 0.95), W("fr", "#fff6e2")); box((cx + wx, 6.19, wz), (0.62, 0.08, 0.78), W("gl", "#2f5a7a", "#ffd884", noise=0.7)); box((cx + wx, 6.13, wz), (0.05, 0.05, 0.78), W("fr", "#fff6e2"), bevel=0)
        x += w
    box((5.4, 2.4, 0.4), (1.6, 1.6, 0.8), i); rod((5.4, 2.4, 0.8), (5.4, 2.4, 3.6), 0.24, i, 0.18); rod((5.4, 2.4, 2.4), (1.6, 0.2, 6.2), 0.16, ti, 0.1); rod((5.4, 2.4, 3.6), (6.8, 3.2, 1.0), 0.07, i); rope([(5.4, 2.4, 3.6), (1.6, 0.2, 6.2)], 0.03, i); rope([(1.6, 0.2, 6.2), (1.6, 0.2, 3.9)], 0.03, i); rod((1.6, 0.2, 3.7), (1.6, 0.2, 3.95), 0.09, i)
    for bx in (-9, -5, -1, 3.4, 9): rod((bx, 0.55, 0.1), (bx, 0.55, 0.62), 0.17, i, 0.14, 14); rod((bx, 0.55, 0.62), (bx, 0.55, 0.74), 0.25, i, 0.22, 14)
    for a, b in ((-9, -5), (-5, -1)): rope([(a + (b - a) * u / 12, 0.55, 0.55 - 0.42 * math.sin(math.pi * u / 12)) for u in range(13)], 0.045, W("rope", "#c9a368", "#e2c48c"))
    for bx, by in ((-7.2, 1.6), (-6.5, 1.9), (8, 1.5), (8.7, 2.0), (-11, 1.5)): rod((bx, by, 0), (bx, by, 0.9), 0.32, W("barrel", "#8a5a34", "#b57c48", planks=0.3, noise=9), n=18); [rod((bx, by, z), (bx, by, z + 0.07), 0.345, i, n=18) for z in (0.15, 0.68)]
    for lx in (-3, 11): rod((lx, 1.2, 0), (lx, 1.2, 3.3), 0.07, i, 0.05); box((lx, 1.2, 3.5), (0.34, 0.34, 0.5), W("lampg", "#ffe6a0")); box((lx, 1.2, 3.8), (0.46, 0.46, 0.08), i)
def auction():
    """sale room seen from the back: panelled wall, tall windows, curtains, podium"""
    pn, pl, ti, cu, go, wn = W("panel", "#8a5038", "#a86848", noise=12, scale=(1, 1, 0.25)), W("plaster", "#3fa39a", "#4db3a8", noise=3), W("trim", "#8a5438", "#b8784c", noise=14), W("curtain", "#8a2436", "#bb3c4a", noise=5), W("gold", "#c98a2a", "#f0c050", noise=8), W("win", "#ffe6b0", "#bfe4f0", noise=0.8)
    box((0, 0, 6.5), (11, 12, 0.2), W("ceil", "#f0dcb8", "#fff0d4", noise=4)); box((0, 0, -0.1), (11, 12, 0.2), W("carpet", "#a8344a", "#bd4458", noise=6)); box((0, 5, 3.2), (11, 0.3, 6.4), pl); [box((s * 5.4, 0, 3.2), (0.3, 12, 6.4), pl) for s in (-1, 1)]; box((0, 4.8, 0.75), (10.6, 0.16, 1.5), pn); [box((s * 5.2, 0, 0.75), (0.16, 10, 1.5), pn) for s in (-1, 1)]; box((0, 4.7, 1.54), (10.6, 0.24, 0.12), ti)
    for k in range(9): box((-4.4 + 1.1 * k, 4.7, 0.78), (0.85, 0.08, 1.05), ti); box((-4.4 + 1.1 * k, 4.66, 0.78), (0.68, 0.06, 0.88), pn)
    for x in (-3.3, 3.3):
        box((x, 4.8, 3.7), (2.1, 0.16, 3.4), ti); box((x, 4.72, 3.7), (1.8, 0.1, 3.1), wn); [box((x + d, 4.66, 3.7), (0.07, 0.06, 3.1), ti, bevel=0) for d in (-0.45, 0, 0.45)]; [box((x, 4.66, z), (1.8, 0.06, 0.07), ti, bevel=0) for z in (3.0, 4.2)]
        for s in (-1, 1): grid("cur", lambda u, v, x=x, s=s: (x + s * (0.75 + 0.55 * u * (0.45 + 0.55 * abs(2 * v - 0.75))), 4.55 - 0.07 * math.sin(u * 22), 1.75 + 3.75 * v), 24, 14, cu, solid=0.03)
        rod((x - 1.5, 4.5, 5.5), (x + 1.5, 4.5, 5.5), 0.06, go)
    box((0, 4.78, 3.9), (2.4, 0.14, 2.7), go, bevel=0.07); box((0, 4.7, 3.9), (2.0, 0.1, 2.3), W("canvas", "#4a7a9a", "#c8b088", noise=1.6))
    box((0, -6, 3.2), (11, 0.3, 6.4), pl); box((0, -5.8, 0.75), (10.6, 0.16, 1.5), pn); box((0, -5.75, 1.6), (2.7, 0.2, 3.3), ti); [box((s * 0.6, -5.66, 1.5), (1.12, 0.12, 2.9), pn) for s in (-1, 1)]; [rod((s * 0.18, -5.6, 1.5), (s * 0.18, -5.5, 1.5), 0.07, go) for s in (-1, 1)]
    for x in (-3.4, 3.4): box((x, -5.8, 3.3), (1.7, 0.12, 2.1), go, bevel=0.06); box((x, -5.73, 3.3), (1.4, 0.1, 1.8), W("canvas2", "#7a9a6a", "#d8b070", noise=1.4))
    box((0, 2.7, 0.2), (5.4, 2.4, 0.4), ti, bevel=0.04); box((0, 2.2, 1.0), (1.7, 0.8, 1.2), pn); box((0, 1.78, 1.0), (1.35, 0.06, 0.85), ti); box((0, 2.2, 1.66), (1.95, 1.0, 0.13), ti, bevel=0.04)
    for y in (-4.5, -1, 2.5): box((0, y, 6.2), (10.8, 0.35, 0.4), ti)
    rope([(0, 0.5, 6.1), (0, 0.5, 5.2)], 0.03, go)
    for k in range(8): a = k * 0.785; rod((0, 0.5, 5.05), (1.0 * math.cos(a), 0.5 + 1.0 * math.sin(a), 5.0), 0.035, go); rod((math.cos(a), 0.5 + math.sin(a), 5.0), (math.cos(a), 0.5 + math.sin(a), 5.28), 0.05, W("candle", "#fffaf0")); 
def truck():
    """1930s flatbed, 4.6 m, front towards +x"""
    b, k, t, i, c = W("body", "#2f7a8a", "#48a0aa", noise=5), W("black", "#2c2838", "#3f3a4e", noise=5), W("bed", "#a06a3c", "#cf9558", planks=0.2, axis="y", noise=14), W("chrome", "#aab6c4", "#e2e8ee", noise=6), W("cream", "#fff1d0")
    box((-0.3, 0, 0.72), (4.4, 1.0, 0.16), k); box((-1.2, 0, 0.95), (2.7, 1.9, 0.12), t); [box((-1.2, s * 0.93, 1.25), (2.7, 0.07, 0.42), t) for s in (-1, 1)]; box((-2.5, 0, 1.25), (0.07, 1.9, 0.42), t)
    box((0.75, 0, 1.25), (1.15, 1.6, 1.0), b, bevel=0.14); box((0.68, 0, 2.02), (1.0, 1.5, 0.75), b, bevel=0.16); box((1.17, 0, 2.02), (0.06, 1.2, 0.5), W("glass", "#2f5a7a", "#8fd0e0", noise=1)); [box((0.7, s * 0.745, 2.02), (0.6, 0.05, 0.5), W("glass", "#2f5a7a", "#8fd0e0", noise=1)) for s in (-1, 1)]; box((0.68, 0, 2.42), (1.15, 1.6, 0.1), c, bevel=0.05)
    box((1.85, 0, 1.2), (1.15, 0.95, 0.75), b, bevel=0.16); box((2.42, 0, 1.15), (0.08, 0.72, 0.72), i); [box((2.47, -0.27 + 0.09 * q, 1.15), (0.04, 0.03, 0.62), k, bevel=0) for q in range(7)]; box((2.62, 0, 0.68), (0.12, 1.75, 0.14), i, bevel=0.04)
    for s in (-1, 1):
        rod((2.2, s * 0.62, 1.3), (2.42, s * 0.62, 1.3), 0.13, i, 0.19, 18); rod((2.42, s * 0.62, 1.3), (2.45, s * 0.62, 1.3), 0.165, W("lampg", "#ffe6a0"), n=18)
        for x in (1.75, -1.7):
            rod((x, s * 0.68, 0.48), (x, s * 0.96, 0.48), 0.48, k, n=26); rod((x, s * 0.95, 0.48), (x, s * 0.99, 0.48), 0.28, c, n=20); rod((x, s * 0.98, 0.48), (x, s * 1.03, 0.48), 0.09, i, n=12)
        grid("fender", lambda u, v, s=s: (1.75 + 0.64 * math.cos(math.pi * (0.02 + 0.96 * u)), s * (0.6 + 0.45 * v), 0.5 + 0.62 * math.sin(math.pi * (0.02 + 0.96 * u))), 16, 2, k, solid=0.05); box((0.75, s * 0.85, 0.62), (1.4, 0.35, 0.07), k)
import glob, os
KK = os.environ.get("KAYKIT", "/tmp/kk") # git clone github.com/KayKit-Game-Assets/KayKit-{City-Builder,Furniture,Restaurant}-Bits-1.0 (CC0) into /tmp/kk/{City-Builder,Furniture,Restaurant}
def kk(name, at=(0, 0, 0), rz=0, s=1.0, h=None):
    """a CC0 object of the library, standing on `at`; h = wanted height in metres (else scale s)"""
    f = glob.glob(f"{KK}/*/**/{name}.gltf", recursive=True)[0]; old = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f); new = [o for o in bpy.data.objects if o not in old]; M = [o for o in new if o.type == "MESH"]
    bpy.ops.object.select_all(action="DESELECT"); [o.select_set(True) for o in M]; bpy.context.view_layer.objects.active = M[0]; bpy.ops.object.parent_clear(type="CLEAR_KEEP_TRANSFORM"); len(M) > 1 and bpy.ops.object.join(); o = bpy.context.object; bpy.ops.object.transform_apply(location=True, rotation=True, scale=True); [bpy.data.objects.remove(x) for x in new if x not in M]
    z = [v.co.z for v in o.data.vertices]; s = h / (max(z) - min(z)) if h else s; o.scale = (s, s, s); o.rotation_euler = (0, 0, rz); o.location = (at[0], at[1], at[2] - min(z) * s); return o
def _tickets(n, r, hh, seed=3, half=False):
    """hill of lottery tickets"""
    R = random.Random(seed); C = [W("t%d" % k, c, d, noise=12) for k, (c, d) in enumerate([("#fff3d6", "#ffe2a8"), ("#f7b9a8", "#ef8f80"), ("#a8dcc8", "#7cc4ae"), ("#ffd866", "#f5b93c")])]
    H = lambda q: hh * max(0, 1 - q * q) ** 0.9; grid("hill", lambda u, v: (r * v * math.cos(6.2832 * u), r * v * math.sin(6.2832 * u), H(v) - 0.03), 40, 14, W("in", "#e8cf98", "#f7e6bc", noise=20))
    for k in range(n):
        q = R.random() ** 0.55; a = R.uniform(0, 6.283); w, l = 0.13, 0.25; c = Ve((r * q * math.cos(a), r * q * math.sin(a), H(q) + R.uniform(0, 0.05))); t = Ve((R.uniform(-0.5, 0.5) + 0.8 * q * math.cos(a) * hh / r, R.uniform(-0.5, 0.5) + 0.8 * q * math.sin(a) * hh / r, 1)).normalized(); e = t.cross(Ve((math.cos(k), math.sin(k), 0.1))).normalized(); f = t.cross(e)
        mesh("t", [tuple(c + e * x * w + f * y * l + t * z) for x, y, z in ((-1, -1, 0), (1, -1, 0), (1, 0, 0.04), (1, 1, 0), (-1, 1, 0), (-1, 0, 0.04))], [(0, 1, 2, 5), (5, 2, 3, 4)], C[R.randrange(4)], smooth=False, solid=0.012)
def tickets(): _tickets(900, 1.6, 1.5)
def printer():
    """lottery terminal: 0.9 m wide, slot in front (-y)"""
    b, d, g, y = W("shell", "#c9413a", "#e2614c", noise=4), W("dark", "#2c2838", "#3f3a4e"), W("screen", "#5fc8a0", "#a8f0cc", noise=2), W("yel", "#ffd23c", "#ffe07a", noise=4)
    box((0, 0, 0.3), (0.95, 0.75, 0.6), b, bevel=0.09); box((0, 0.08, 0.78), (0.75, 0.42, 0.5), b, bevel=0.08); box((0, -0.14, 0.8), (0.58, 0.06, 0.34), d, bevel=0.03); box((0, -0.17, 0.8), (0.5, 0.03, 0.26), g, bevel=0.01); box((0, -0.38, 0.36), (0.6, 0.05, 0.12), d, bevel=0.02); box((0, -0.4, 0.2), (0.8, 0.06, 0.07), y, bevel=0.02)
    for k in range(8): rod((-0.32 + 0.09 * k, -0.2, 0.6), (-0.32 + 0.09 * k, -0.2, 0.63), 0.032, y, n=10)
    rod((0.42, 0.1, 0.95), (0.42, 0.1, 1.25), 0.025, d); rod((0.42, 0.1, 1.2), (0.42, 0.1, 1.36), 0.09, W("bulb", "#ff8a5a", "#ffc08a"), 0.07, 14)
def store():
    """corner shop, 7 x 8 m, open to -y: counter, full shelves, fridge, door"""
    wl, fl, ti = W("wall", "#e8b45c", "#f0c474", noise=3), W("tile", "#3f6cb0", "#5583c4", planks=0.7, axis="y", noise=4), W("trim", "#7a4a34", "#a06a48", noise=12)
    box((0, 0, -0.1), (7.4, 8.4, 0.2), fl); box((0, 4.1, 1.9), (7.4, 0.2, 3.8), wl); [box((s * 3.7, 0, 1.9), (0.2, 8.4, 3.8), wl) for s in (-1, 1)]; box((0, 3.98, 0.12), (7.3, 0.1, 0.24), ti); box((0, 3.95, 3.4), (7.3, 0.14, 0.16), ti)
    box((0, 0, 3.9), (7.4, 8.4, 0.2), W("ceil", "#f6e6c4", "#fff3da", planks=0.6, axis="y", noise=4)); [box((0, y, 3.72), (7.3, 0.22, 0.2), ti) for y in (-2.5, 0, 2.5)]
    R = random.Random(8); C = [("#c9413a", "#e86a52"), ("#2f8a8a", "#4fb8ae"), ("#4a6ac0", "#7a94e0"), ("#3f8a4a", "#6ab86a"), ("#fff1d6", "#f0dcb4"), ("#a85a9a", "#cc80bc")]
    def shelf(x, y, w, ax, rows=4):
        def P(a, b, z): return (x + a, y + b, z) if ax == "x" else (x + b, y + a, z)
        def B(a, b, z, l, d, h, m): return box(P(a, b, z), (l, d, h) if ax == "x" else (d, l, h), m, bevel=0.015)
        for q in (-w / 2, w / 2): B(q, 0, 1.2, 0.07, 0.42, 2.4, ti)
        for r in range(rows + 1): B(0, 0, 0.12 + 0.56 * r, w, 0.42, 0.06, ti)
        for r in range(rows):
            a = -w / 2 + 0.1
            while a < w / 2 - 0.22:
                l = R.uniform(0.12, 0.26); h = R.uniform(0.2, 0.42); c = R.randrange(6); m = W("p%d" % c, *C[c], noise=6)
                if R.random() < 0.4: rod(P(a + l / 2, -0.05, 0.15 + 0.56 * r), P(a + l / 2, -0.05, 0.15 + 0.56 * r + h), l / 2, m, n=12); rod(P(a + l / 2, -0.05, 0.15 + 0.56 * r + h), P(a + l / 2, -0.05, 0.19 + 0.56 * r + h), l / 3, W("lid", "#fffaf0"), n=10)
                else: B(a + l / 2, -0.05, 0.15 + 0.56 * r + h / 2, l * 0.95, 0.28, h, m); B(a + l / 2, -0.2, 0.15 + 0.56 * r + h * 0.55, l * 0.6, 0.02, h * 0.35, W("label", "#fffaf0"))
                a += l + 0.03
    shelf(-1.9, 3.7, 3.0, "x"); shelf(1.3, 3.7, 2.8, "x"); shelf(-3.4, 1.0, 3.6, "y"); shelf(3.4, 1.0, 3.6, "y")
    box((0.2, 1.7, 0.5), (3.6, 0.75, 1.0), W("counter", "#2f7a70", "#439a8a", planks=0.3, axis="x", noise=8)); box((0.2, 1.68, 1.04), (3.9, 0.95, 0.1), ti, bevel=0.04)
    kk("fridge_B", (3.0, -2.2, 0), -1.571, h=2.1); kk("crate_tomatoes", (-2.9, -1.8, 0), 0.3, h=0.55); kk("crate_carrots", (-2.8, -2.9, 0), -0.2, h=0.55); kk("cactus_medium_A", (-1.35, 1.6, 1.09), h=0.5); kk("stool" if False else "chair_stool", (2.7, 0.2, 0), h=0.7)
    for x in (-1.8, 1.8): rope([(x, 0.4, 3.8), (x, 0.4, 3.1)], 0.02, ti); rod((x, 0.4, 2.85), (x, 0.4, 3.12), 0.36, W("lamp", "#2f6a68", "#3f8a80"), 0.08, 18); rod((x, 0.4, 2.82), (x, 0.4, 2.86), 0.2, W("glow", "#fff4cf"), n=14)
def kitchen():
    """his kitchen, open to -y, built from the CC0 library"""
    box((0, 0, -0.1), (6.4, 6.4, 0.2), W("kf", "#d8c8a8", "#e8dcc0", planks=0.8, axis="x", noise=4)); wl, ti = W("wall", "#7fb8b0", "#92c8be", noise=3), W("trim", "#8a5438", "#b8784c", noise=14); box((0, 3.1, 1.7), (6.4, 0.2, 3.4), wl); [box((s * 3.2, 0, 1.7), (0.2, 6.4, 3.4), wl) for s in (-1, 1)]; box((0, 3, 0.1), (6.2, 0.1, 0.2), ti)
    box((0, 0, 3.5), (6.4, 6.4, 0.2), W("ceil", "#f6e6c4", "#fff3da", planks=0.6, axis="y", noise=4)); [box((0, y, 3.32), (6.3, 0.2, 0.2), ti) for y in (-2, 0, 2)]
    for k, n in enumerate(["fridge_A", "kitchencounter_straight_A_decorated", "kitchencounter_sink", "stove_multi_decorated", "kitchencounter_straight_B"]): o = kk(n, (-2.5 + 1.2 * k, 2.45, 0), 0); w = o.dimensions.x; q = 1.18 / w; o.scale = (o.scale.x * q,) * 3; o.location.z *= q
    box((-0.1, 2.98, 2.35), (1.5, 0.08, 1.2), ti); box((-0.1, 2.93, 2.35), (1.3, 0.06, 1.0), W("sky", "#8fd0f0", "#d8f0f8", noise=1)); box((-0.1, 2.89, 2.35), (0.05, 0.04, 1.0), ti, bevel=0); box((-0.1, 2.89, 2.35), (1.3, 0.04, 0.05), ti, bevel=0)
    kk("shelf_B_large_decorated", (2.0, 2.8, 2.0), 0, h=0.7); kk("pictureframe_large_A", (-3.05, 0.6, 1.8), 1.571, h=0.9); kk("lamp_standing", (2.6, 0.8, 0), h=1.9); kk("cactus_medium_B", (-2.6, 0.9, 0), h=0.8)
    rope([(1.6, 0.4, 3.4), (1.6, 0.4, 2.9)], 0.02, ti); rod((1.6, 0.4, 2.62), (1.6, 0.4, 2.92), 0.42, W("lamp", "#c9513f", "#e07058"), 0.08, 20)
def _gores(cols, n, r, rings, hole=0.0, solid=0.02):
    """striped cloth of revolution: rings(v) -> (radius, height), n gores bulging between the seams"""
    for k in range(n):
        m = W("cl%d" % (k % len(cols)), *cols[k % len(cols)], noise=5)
        def f(u, v, k=k): q, z = rings(hole + (1 - hole) * v); a = 6.2832 * (k + u) / n; b = 1 + 0.06 * math.sin(math.pi * u); return (r * q * b * math.cos(a), r * q * b * math.sin(a), z)
        grid("gore", f, 6, 22, m, solid=solid)
def _basket(z, m, r):
    grid("bk", lambda u, v: ((0.42 + 0.1 * v) * math.cos(6.2832 * u), (0.42 + 0.1 * v) * math.sin(6.2832 * u), z + 0.62 * v), 20, 5, m, solid=0.05); rod((0, 0, z), (0, 0, z + 0.05), 0.42, m, n=20); rope([(0.53 * math.cos(k * 0.314), 0.53 * math.sin(k * 0.314), z + 0.64) for k in range(21)], 0.045, r)
def _balloon(cols):
    """hot-air balloon 6.4 m tall, basket floor at z 0"""
    _gores(cols, 14, 2.05, lambda v: (math.sin(math.pi * (0.02 + 0.83 * v)) ** 0.85 * (1 - 0.18 * v), 6.4 - 4.2 * v ** 1.12)); w, r = W("wick", "#a06a3c", "#cf9558", planks=0.09, noise=18, gap="#6a4026"), W("rim", "#7a4a34"); _basket(0, w, r)
    for k in range(8): a = k * 0.785; rope([(0.5 * math.cos(a), 0.5 * math.sin(a), 0.62), (0.72 * math.cos(a), 0.72 * math.sin(a), 2.25)], 0.014, r)
def balloon_red(): _balloon([("#d8432f", "#ec6548"), ("#fff1d0", "#ffe2ac")])
def balloon_blue(): _balloon([("#2f5ec0", "#4f82e0"), ("#ffc83c", "#ffdc70")])
def _chute(cols, hole):
    """open canopy, apex at z 3.4, man hangs with his feet near z 0"""
    _gores(cols, 12, 1.75, lambda v: (math.sin(1.5 * v), 3.4 - 1.25 * (1 - math.cos(1.5 * v))), hole, 0.03); r = W("rim", "#7a4a34"); q, z = 1.75 * math.sin(1.5), 3.4 - 1.25 * (1 - math.cos(1.5))
    for k in range(12): a = 6.2832 * k / 12; rope([(q * math.cos(a), q * math.sin(a), z), (0.16 * math.cos(a), 0.16 * math.sin(a), 1.35)], 0.011, r)
    if hole: h = 1.75 * math.sin(1.5 * hole); hz = 3.4 - 1.25 * (1 - math.cos(1.5 * hole)); rope([(h * (1 + 0.07 * (k % 2)) * math.cos(k * 0.2618), h * (1 + 0.07 * (k % 2)) * math.sin(k * 0.2618), hz) for k in range(25)], 0.03, W("hem", "#fffaf0"))
def chute_hole(): _chute([("#d8432f", "#ec6548"), ("#fff1d0", "#ffe2ac")], 0.2)
def chute_red(): _chute([("#d8432f", "#ec6548"), ("#fff1d0", "#ffe2ac")], 0.0)
def chute_full(): _chute([("#2f5ec0", "#4f82e0"), ("#ffc83c", "#ffdc70")], 0.0)
def square():
    """town square: cobbles, a ring of houses open to -y, town hall with clock, bandstand rail, bunting"""
    R = random.Random(12); ti, go = W("timber", "#8a5638", "#b07a50", noise=14), W("gold", "#c98a2a", "#f0c050", noise=8); box((0, 0, -0.1), (30, 26, 0.2), W("cob", "#8f93c4", "#adb1da", planks=0.6, axis="y", noise=5, gap="#666a9a"))
    H = [("#e88a5a", "#f4a878"), ("#ffd98a", "#ffe8b4"), ("#5aa8a0", "#7cc4b8"), ("#e2707a", "#f08e94"), ("#9ab86a", "#b4cc88")]; rf = [W("roof", "#c24a3c", "#dc6450", planks=0.24, noise=6, gap="#7a2c38"), W("roof2", "#5a5ea0", "#767cc0", planks=0.24, noise=6)]
    def house(cx, cy, w, h, c, k, ry): # built at the origin facing -y, then turned into place
        n0 = len(bpy.data.objects); old = set(bpy.data.objects); m = W("h%d" % c, *H[c], noise=4); box((0, 1.6, h / 2), (w, 3.2, h), m); mesh("g", [(-w / 2 - 0.2, -0.2, h), (w / 2 + 0.2, -0.2, h), (0, -0.2, h + 1.8), (-w / 2 - 0.2, 3.4, h), (w / 2 + 0.2, 3.4, h), (0, 3.4, h + 1.8)], [(0, 1, 2), (3, 5, 4), (0, 2, 5, 3), (1, 4, 5, 2)], rf[k % 2], smooth=False, solid=0.1)
        box((0, -0.04, 1.05), (1.2, 0.12, 2.1), W("dr%d" % (k % 3), *[("#2f6a88", "#4388a8"), ("#8a2f4a", "#a84a62"), ("#3f7a4a", "#5a9862")][k % 3]))
        for wz in [2.9] if h < 5 else [2.9, 4.6]:
            for wx in (-w / 4, w / 4): box((wx, -0.04, wz), (0.85, 0.12, 1.05), W("fr", "#fff6e2")); box((wx, -0.1, wz), (0.65, 0.08, 0.85), W("gl", "#6fb8d8", "#c8ecf4", noise=0.8)); box((wx, -0.15, wz), (0.05, 0.05, 0.85), W("fr", "#fff6e2"), bevel=0); box((wx, -0.2, wz - 0.62), (0.95, 0.25, 0.18), W("fl%d" % (k % 2), ["#e2483d", "#ffd23c"][k % 2], ["#f07868", "#5aa84a"][k % 2], noise=18))
        T = [o for o in bpy.data.objects if o not in old]; M = __import__("mathutils").Matrix.Translation((cx, cy, 0)) @ __import__("mathutils").Matrix.Rotation(ry, 4, "Z"); bpy.context.view_layer.update()
        for o in T: o.matrix_world = M @ o.matrix_world
    for k, x in enumerate((-11, -7.1, 7.1, 11)): house(x, 7.5, 3.7, R.uniform(4.2, 6.4), k, k, 0)
    for k, y in enumerate((-6, -2, 2, 6)): house(-13, y - 0.2, 3.7, R.uniform(4, 6.2), (k + 2) % 5, k + 1, -1.5708 + 3.1416); house(13, y - 0.2, 3.7, R.uniform(4, 6.2), (k + 4) % 5, k, -1.5708)
    w = W("hall", "#ffeccc", "#fff7e4", noise=3); box((0, 9.4, 3), (9, 4, 6), w); box((0, 8.6, 5), (3, 3, 10), w); mesh("sp", [(-1.7, 6.9, 10), (1.7, 6.9, 10), (1.7, 10.3, 10), (-1.7, 10.3, 10), (0, 8.6, 13.4)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], rf[1], smooth=False); rod((0, 7.1, 8.4), (0, 6.95, 8.4), 1.05, go, n=28); rod((0, 7.0, 8.4), (0, 6.9, 8.4), 0.9, W("fr", "#fff6e2"), n=28); box((0, 6.87, 8.7), (0.08, 0.04, 0.62), ti, bevel=0); box((0.2, 6.87, 8.4), (0.42, 0.04, 0.08), ti, bevel=0)
    box((0, 7.0, 1.4), (1.8, 0.3, 2.8), ti); [rod((x, 6.4, 0), (x, 6.4, 3.4), 0.16, W("fr", "#fff6e2"), 0.13, 12) for x in (-1.4, 1.4)]; box((0, 6.5, 3.5), (3.6, 1.0, 0.25), W("fr", "#fff6e2"))
    for x in (-3.3, 3.3):
        for z in (1.9, 4.3): box((x, 7.36, z), (1.1, 0.12, 1.5), go); box((x, 7.28, z), (0.85, 0.08, 1.25), W("gl", "#6fb8d8", "#c8ecf4", noise=0.8))
    C = [W("bn%d" % k, c) for k, c in enumerate(["#e2483d", "#ffd23c", "#4f82e0", "#fffaf0"])]
    for (ax, ay, bx, by, z) in ((-11, 4, 11, 4, 4.6), (-11, -3, 11, -3, 5.0)):
        P = lambda u: (ax + (bx - ax) * u, ay + (by - ay) * u, z - 1.1 * math.sin(math.pi * u)); rope([P(u / 20) for u in range(21)], 0.02, ti)
        for k in range(26): x, y, zz = P((k + 0.5) / 26); mesh("fg", [(x - 0.22, y, zz), (x + 0.22, y, zz), (x, y, zz - 0.5)], [(0, 1, 2)], C[k % 4], smooth=False, solid=0.015)
def _bricks(path, rows, thick=1, seed=1, x0=0, x1=1):
    """single-skin brick wall along path(s) -> (x, y), s in metres; bricks 0.42 x 0.2 x 0.17"""
    R = random.Random(seed); C = [W("b%d" % k, c, d, noise=9) for k, (c, d) in enumerate([("#c2583c", "#d87050"), ("#b34a3a", "#cc6448"), ("#d87a4c", "#e89464")])]; mo = W("mortar", "#a8705c", "#b88470", noise=8)
    n = int((x1 - x0) / 0.44)
    for r in range(rows):
        for k in range(n):
            s = x0 + 0.44 * (k + 0.5 * (r % 2) + 0.5); (ax, ay), (bx, by) = path(s - 0.02), path(s + 0.02); a = math.atan2(by - ay, bx - ax); x, y = path(s)
            for t in range(thick): o = (t - (thick - 1) / 2) * 0.22; box((x - math.sin(a) * o, y + math.cos(a) * o, 0.1 + 0.19 * r), (0.415, 0.2, 0.165), C[R.randrange(3)], rot=(0, 0, a + R.uniform(-0.03, 0.03)), bevel=0.018)
        pts = [path(x0 + (x1 - x0) * u / 60) for u in range(61)]; rope([(px, py, 0.1 + 0.19 * r) for px, py in pts], 0.088 * thick, mo)
def wall_wavy(): _bricks(lambda s: (s, 0.62 * math.sin(s * 1.75)), 9, 1, 2, -4.6, 4.6)
def wall_straight(): _bricks(lambda s: (s, 0), 9, 1, 3, -3.3, 3.3)
def bricks_pile():
    R = random.Random(6); C = [W("b%d" % k, c, d, noise=9) for k, (c, d) in enumerate([("#c2583c", "#d87050"), ("#b34a3a", "#cc6448"), ("#d87a4c", "#e89464")])]
    for z in range(5):
        for x in range(6 - z):
            for y in range(4 - z // 2): box(((x - (5 - z) / 2) * 0.44 + R.uniform(-0.03, 0.03), (y - 1.5) * 0.23, 0.1 + 0.19 * z), (0.42, 0.21, 0.18), C[R.randrange(3)], rot=(0, 0, R.uniform(-0.12, 0.12)), bevel=0.018)
def hut():
    """small crooked brick house, front to -y"""
    _bricks(lambda s: (s, -1.2), 11, 1, 5, 0.5, 1.6); _bricks(lambda s: (s, -1.2), 11, 1, 6, -1.6, -0.5); _bricks(lambda s: (s, 1.2), 11, 1, 7, -1.6, 1.6); _bricks(lambda s: (-1.5, s), 11, 1, 8, -1.2, 1.2); _bricks(lambda s: (1.5, s), 11, 1, 9, -1.2, 1.2); ti = W("timber", "#8a5638", "#b07a50", noise=14)
    box((0, -1.2, 0.95), (1.0, 0.14, 1.9), W("door", "#3f8a98", "#58a8b0", planks=0.25, axis="x")); box((0, -1.2, 2.0), (1.4, 0.24, 0.2), ti); rod((0.32, -1.3, 0.95), (0.32, -1.26, 0.95), 0.05, W("gold", "#e8b040")); mesh("r", [(-1.9, -1.6, 2.05), (1.9, -1.6, 2.15), (0.1, -1.6, 3.35), (-1.9, 1.6, 2.05), (1.9, 1.6, 2.15), (0.1, 1.6, 3.35)], [(0, 1, 2), (3, 5, 4), (0, 2, 5, 3), (1, 4, 5, 2)], W("thatch", "#e0b04c", "#f4cc70", planks=0.2, noise=16, gap="#a87a30"), smooth=False, solid=0.16)
    c = W("b0", "#c2583c", "#d87050"); [box((0.95 + 0.09 * (k % 3) - 0.05 * k, 0.3, 2.75 + 0.2 * k), (0.42, 0.42, 0.19), c, rot=(0, 0.05 * k - 0.1, 0.1 * k)) for k in range(7)]
def cards(): # one playing card flat-standing and one bent, 1.4 m tall
    m, r = W("card", "#fffdf6"), W("red", "#d8432f"); box((-0.8, 0, 0.7), (0.95, 0.03, 1.4), m, bevel=0.01); grid("bent", lambda u, v: (0.85 + 0.55 * math.sin(1.7 * (u - 0.5)), -0.5 * math.cos(1.7 * (u - 0.5)) + 0.4, 1.4 * v), 16, 4, m, solid=0.03)
    for cx, cy in ((-0.8, -0.03), (0.85, -0.125)): mesh("d", [(cx, cy, 0.42), (cx + 0.2, cy, 0.7), (cx, cy, 0.98), (cx - 0.2, cy, 0.7)], [(0, 1, 2, 3)], r, smooth=False, solid=0.03)
if __name__ == "__main__":
    n = sys.argv[1]; start(); globals()[n](); bake(f"../models/{n}", int(sys.argv[2]) if len(sys.argv) > 2 else 1024)
