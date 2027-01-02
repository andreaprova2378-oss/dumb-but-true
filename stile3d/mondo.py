"""The models of the 3D world: ground, grass, flowers, trees, castle, houses, windmill, hedges, far hills, woods, mountains, clouds, signs. scena.py runs this file; a new model = a new function here."""
import bpy, sys, os, math, time
import numpy as np
from mathutils import Vector

SC, PCT, SPP, OUT = sys.argv[sys.argv.index("--") + 1:][:4]
SC, PCT, SPP = int(SC), int(PCT), int(SPP)
HERE = os.path.dirname(os.path.abspath(__file__))
SUNSET = SC == 3
rng = np.random.default_rng(7)
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
col = scene.collection


def rgb(h, a=1.0):
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c) + (a,)


# ---------- materiali
def mat(name, h, rough=0.75, noise=0.0, scale=4.0, wood=False):
    m = bpy.data.materials.get(name)
    if m:
        return m
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    b.inputs["Roughness"].default_value = rough
    b.inputs["Specular IOR Level"].default_value = 0.25
    c = rgb(h)
    if noise:
        tc = nt.nodes.new("ShaderNodeTexCoord")
        mp = nt.nodes.new("ShaderNodeMapping")
        mp.inputs["Scale"].default_value = (scale * 5, scale * 5, scale * 0.5) if wood else (scale,) * 3
        n = nt.nodes.new("ShaderNodeTexNoise")
        n.inputs["Detail"].default_value = 3
        r = nt.nodes.new("ShaderNodeValToRGB")
        r.color_ramp.elements[0].position, r.color_ramp.elements[1].position = 0.35, 0.65
        r.color_ramp.elements[0].color = tuple(x * (1 - noise) for x in c[:3]) + (1,)
        r.color_ramp.elements[1].color = tuple(min(1, x * (1 + noise)) for x in c[:3]) + (1,)
        nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])
        nt.links.new(mp.outputs[0], n.inputs["Vector"])
        nt.links.new(n.outputs[0], r.inputs[0])
        nt.links.new(r.outputs[0], b.inputs["Base Color"])
    else:
        b.inputs["Base Color"].default_value = c
    return m


def vcol_mat(name):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    a = m.node_tree.nodes.new("ShaderNodeVertexColor")
    a.layer_name = "Col"
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Roughness"].default_value = 0.9
    b.inputs["Specular IOR Level"].default_value = 0.1
    m.node_tree.links.new(a.outputs[0], b.inputs["Base Color"])
    return m


def ink_mat():
    m = bpy.data.materials.new("INK")
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    geo, lp = nt.nodes.new("ShaderNodeNewGeometry"), nt.nodes.new("ShaderNodeLightPath")
    inv, mx = nt.nodes.new("ShaderNodeMath"), nt.nodes.new("ShaderNodeMath")
    inv.operation, mx.operation = "SUBTRACT", "MAXIMUM"
    inv.inputs[0].default_value = 1
    nt.links.new(lp.outputs["Is Camera Ray"], inv.inputs[1])
    nt.links.new(geo.outputs["Backfacing"], mx.inputs[0])
    nt.links.new(inv.outputs[0], mx.inputs[1])
    em, tr = nt.nodes.new("ShaderNodeEmission"), nt.nodes.new("ShaderNodeBsdfTransparent")
    em.inputs[0].default_value = rgb("1b1220")
    mix, out = nt.nodes.new("ShaderNodeMixShader"), nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(mx.outputs[0], mix.inputs[0])
    nt.links.new(em.outputs[0], mix.inputs[1])
    nt.links.new(tr.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], out.inputs[0])
    return m


INK = ink_mat()


def ink(o, t=0.025):
    o.data.materials.append(INK)
    s = o.modifiers.new("ink", "SOLIDIFY")
    s.thickness, s.offset, s.use_flip_normals = t, 1, True
    s.material_offset = len(o.data.materials) - 1
    s.use_rim = False
    return o


def mesh(name, v, f, m=None, smooth=False):
    me = bpy.data.meshes.new(name)
    me.from_pydata([tuple(x) for x in v], [], f)
    me.update()
    o = bpy.data.objects.new(name, me)
    col.objects.link(o)
    if m:
        me.materials.append(m)
    if smooth:
        me.polygons.foreach_set("use_smooth", [True] * len(me.polygons))
    return o


def act(m, name=None, bevel=0.0, line=0.025, smooth=False):
    o = bpy.context.object
    if name:
        o.name = name
    o.data.materials.append(m)
    if smooth:
        o.data.polygons.foreach_set("use_smooth", [True] * len(o.data.polygons))
    if bevel:
        b = o.modifiers.new("bev", "BEVEL")
        b.width, b.segments = bevel, 2
    if line:
        ink(o, line)
    return o


def box(x, y, z, sx, sy, sz, m, bevel=0.03, line=0.022, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(x, y, z), rotation=rot)
    o = bpy.context.object
    o.scale = (sx, sy, sz)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    return act(m, bevel=bevel, line=line)


def cyl(x, y, z, r1, r2, h, m, line=0.03, n=20, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cone_add(vertices=n, radius1=r1, radius2=r2, depth=h, location=(x, y, z), rotation=rot)
    return act(m, line=line, smooth=False)


def ball(x, y, z, r, m, line=0.03, sq=(1, 1, 1), sub=3):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub, radius=r, location=(x, y, z))
    o = bpy.context.object
    o.scale = sq
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    return act(m, line=line, smooth=True)


# ---------- terreno
def ss(x, a, b):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def path_x(y):
    if SC == 2:
        return -0.62 + 2.3 * np.sin(np.clip(y, 0, 60) * 0.17) * ss(y, -0.5, 4.5)
    return 0.25 * np.sin(y * 0.35)


def height(x, y):
    x, y = np.asarray(x, float), np.asarray(y, float)
    back = -1 if SC == 3 else 1
    d = y * back
    hill = ss(d, 5, 30) * (4.6 if SC == 2 else 3.4)
    roll = ss(np.hypot(x, d), 7, 24) * (0.9 * np.sin(x * 0.22 + 0.8) + 0.6 * np.sin(y * 0.2 + x * 0.1))
    return hill + roll + 0.03 * np.sin(x * 2.1) * np.sin(y * 1.7)


def ground():
    nx, ny = 330, 230
    xs = np.linspace(-1, 1, nx); xs = 36 * np.sign(xs) * np.abs(xs) ** 1.9
    ys = np.linspace(-1, 1, ny); ys = 46 * np.sign(ys) * np.abs(ys) ** 1.7
    X, Y = np.meshgrid(xs, ys)
    Z = height(X, Y)
    v = np.column_stack([X.ravel(), Y.ravel(), Z.ravel()])
    i = np.arange(nx * ny).reshape(ny, nx)
    f = np.column_stack([i[:-1, :-1].ravel(), i[:-1, 1:].ravel(), i[1:, 1:].ravel(), i[1:, :-1].ravel()])
    o = mesh("ground", v, f.tolist(), vcol_mat("GROUND"), True)
    n = 0.5 + 0.25 * np.sin(X * 0.9 + np.sin(Y * 0.7) * 1.5) + 0.25 * np.sin(Y * 1.1 + X * 0.3)
    g1, g2 = np.array(rgb("5fa52c")[:3]), np.array(rgb("8cc83e")[:3])
    c = g1 + (g2 - g1) * n[..., None]
    w = 0.85 + 0.12 * np.sin(Y * 2.3) + 0.08 * np.sin(Y * 5.1)
    p = 1 - ss(np.abs(X - path_x(Y)), w * 0.90, w * 1.02)
    d1 = np.array(rgb("d9954f")[:3]) * (0.92 + 0.1 * np.sin(X * 7) * np.sin(Y * 5))[..., None]
    c = c + (d1 - c) * p[..., None]
    a = o.data.color_attributes.new("Col", "FLOAT_COLOR", "POINT")
    a.data.foreach_set("color", np.column_stack([c.reshape(-1, 3), np.ones(nx * ny)]).ravel())


def grass(cam, n=42000):
    th = rng.uniform(-0.55, 0.55, n)
    r = 1.6 + 24 * rng.random(n) ** 1.6
    cy = math.copysign(1, -cam.y)
    x, y = cam.x + r * np.sin(th), cam.y + cy * r * np.cos(th)
    k = np.abs(x - path_x(y)) > 0.85 + 0.25 * rng.random(n)
    k &= ~((np.abs(x) < 1.0) & (np.abs(y) < 0.35))
    x, y, r = x[k], y[k], r[k]
    n = len(x)
    z = height(x, y)
    h = rng.uniform(0.10, 0.24, n) * (1 + 0.5 * (rng.random(n) > 0.93))
    w = 0.012 + 0.0016 * r
    a = rng.uniform(-0.6, 0.6, n)
    lx, ly = rng.normal(0, 0.06, n), rng.normal(0, 0.05, n)
    v = np.empty((n, 3, 3))
    v[:, 0] = np.column_stack([x - w * np.cos(a), y - w * np.sin(a), z - 0.02])
    v[:, 1] = np.column_stack([x + w * np.cos(a), y + w * np.sin(a), z - 0.02])
    v[:, 2] = np.column_stack([x + lx, y + ly, z + h])
    o = mesh("grass", v.reshape(-1, 3), np.arange(3 * n).reshape(-1, 3).tolist(), vcol_mat("GRASS"))
    pal = np.array([rgb(q)[:3] for q in ("6db52f", "8fd043", "b4dc4a", "4f9a2a")])
    base = pal[rng.integers(0, 4, n)]
    c = np.ones((n, 3, 4))
    c[:, 0, :3] = c[:, 1, :3] = base * 0.55
    c[:, 2, :3] = base * 1.15
    at = o.data.color_attributes.new("Col", "FLOAT_COLOR", "POINT")
    at.data.foreach_set("color", c.ravel())


def flowers(cam, n=130):
    mats = [mat("fl" + h, h) for h in ("ff5a4a", "ffd23a", "ffffff", "b06be0")]
    protos = []
    for m in mats:
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=0.055, location=(0, 0, -50))
        protos.append(act(m, line=0.012).data)
    cy = math.copysign(1, -cam.y)
    for _ in range(n):
        t, r = rng.uniform(-0.45, 0.45), rng.uniform(3, 15)
        x, y = cam.x + r * math.sin(t), cam.y + cy * r * math.cos(t)
        if abs(x - float(path_x(np.array(y)))) < 1.2 or (abs(x) < 1.0 and abs(y) < 0.5):
            continue
        o = bpy.data.objects.new("fl", protos[int(rng.integers(0, 4))])
        o.location = (x, y, float(height(x, y)) + rng.uniform(0.16, 0.26))
        o.scale = (1, 1, 0.6)
        col.objects.link(o)


def tree(x, y, s=1.0, hue="4f9e34"):
    z = float(height(x, y))
    cyl(x, y, z + 0.9 * s, 0.26 * s, 0.17 * s, 1.9 * s, mat("trunk", "7a4526", noise=0.25, wood=True), 0.035)
    m = mat("leaf" + hue, hue, noise=0.18, scale=1.6)
    for dx, dy, dz, r in ((0, 0, 2.7, 1.15), (-0.85, 0.1, 2.2, 0.8), (0.85, -0.1, 2.3, 0.85), (0.2, -0.3, 3.5, 0.75)):
        ball(x + dx * s, y + dy * s, z + dz * s, r * s, m, 0.045)


HAZE = "f0a070" if SUNSET else "a9d8f2"
B = -1 if SC == 3 else 1          # verso dello sfondo


def hz(h, k):
    a, b = rgb(h), rgb(HAZE)
    return tuple(a[i] * (1 - k) + b[i] * k for i in range(3))


def hexof(c):
    f = lambda x: 12.92 * x if x <= 0.0031308 else 1.055 * x ** (1 / 2.4) - 0.055
    return "".join("%02x" % int(max(0, min(1, f(x))) * 255) for x in c)


def lathe(x, y, z, prof, m, line=0.05, n=28):
    v, f = [], []
    for r, h in prof:
        for i in range(n):
            a = 2 * math.pi * i / n
            v.append((r * math.cos(a), r * math.sin(a), h))
    for j in range(len(prof) - 1):
        for i in range(n):
            k = (i + 1) % n
            f.append((j * n + i, j * n + k, (j + 1) * n + k, (j + 1) * n + i))
    o = mesh("lathe", v, f, m)
    o.location = (x, y, z)
    return ink(o, line) if line else o


def bake(o):
    """mesh con inchiostro gia' applicato, da istanziare"""
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(o.evaluated_get(dg))
    bpy.data.objects.remove(o)
    return me


def put(me, x, y, z, s=1.0, rz=0.0):
    o = bpy.data.objects.new("i", me)
    o.location, o.scale, o.rotation_euler = (x, y, z), (s, s, s), (0, 0, rz)
    col.objects.link(o)
    return o


def castle(x, y, s=1.0):
    z = float(height(x, y)) - 0.2
    st = mat("st1", "e2cfae", noise=0.10, scale=1.0)
    st2 = mat("st2", "c7ac8c", noise=0.12, scale=1.0)
    rf, rf2 = mat("rf", "6a4fb0", noise=0.12, scale=1.5), mat("rf2", "8a6ad0")
    dk, warm, gold = mat("win", "4a3048"), mat("wwin", "ffcf5a"), mat("gold", "ffd24a", 0.3)
    flag, gate = mat("flag", "e23a34"), mat("gate", "7a4526", noise=0.3, wood=True)
    warm.node_tree.nodes["Principled BSDF"].inputs["Emission Color"].default_value = rgb("ffb93a")
    warm.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 1.6 if SUNSET else 0.25
    fr = -B                              # lato verso la camera
    r2 = np.random.default_rng(3)
    P = lambda dx, dy, dz: (x + dx * s, y - fr * -dy * s if False else y + fr * dy * s, z + dz * s)

    def window(dx, dy, dz, w=0.2, h=0.42, m=None):
        px, py, pz = P(dx, dy, dz)
        box(px, py, pz, (w + 0.12) * s, 0.10 * s, (h + 0.12) * s, st2, 0.02, 0.025)
        box(px, py + fr * 0.04 * s, pz, w * s, 0.10 * s, h * s, m or warm, 0.0, 0.0)
        cyl(px, py + fr * 0.04 * s, pz + h / 2 * s, w / 2 * s, w / 2 * s, 0.10 * s, m or warm, 0.0, 14, (math.pi / 2, 0, 0))

    def bricks(dx, dy, w, z0, z1, n, r=None):
        for _ in range(n):
            u = r2.uniform(-w, w)
            d = dy if r is None else dy + math.sqrt(max(0, r * r - u * u)) - 0.03
            px, py, pz = P(dx + u, d, r2.uniform(z0, z1))
            a = 0 if r is None else -fr * math.asin(max(-1, min(1, u / r))) * -1
            box(px, py, pz, r2.uniform(0.24, 0.4) * s, 0.09 * s, 0.15 * s, st2, 0.02, 0.012, (0, 0, a))

    def tower(dx, dy, r, h, roof, win=1, pen=True):
        px, py, pz = P(dx, dy, 0)
        lathe(px, py, pz, [(a * r * s, b * s) for a, b in ((1.3, -0.8), (1.12, 0.35), (1.0, 0.9), (0.94, h - 0.75), (1.24, h - 0.35), (1.24, h))], st, 0.05)
        lathe(px, py, pz + (h - 1.05) * s, [(r * 1.02 * s, 0), (r * 1.06 * s, 0.08 * s), (r * 1.02 * s, 0.16 * s)], st2, 0.02)
        k = 9
        for i in range(k):
            a = 2 * math.pi * i / k + 0.2
            box(px + 1.14 * r * s * math.cos(a), py + 1.14 * r * s * math.sin(a), pz + (h + 0.13) * s, 0.24 * s, 0.24 * s, 0.32 * s, st, 0.02, 0.03, (0, 0, a))
        q = [(1.12, 0.0), (0.93, roof * 0.16), (0.60, roof * 0.42), (0.27, roof * 0.74), (0.03, roof)]
        lathe(px, py, pz + (h + 0.12) * s, [(a * r * s, b * s) for a, b in q], rf, 0.05)
        for a, b in ((0.80, 0.26), (0.45, 0.56)):
            lathe(px, py, pz + (h + 0.12 + roof * b) * s, [(a * r * 1.05 * s, -0.05 * s), (a * r * 1.0 * s, 0.07 * s)], rf2, 0.018)
        top = pz + (h + 0.12 + roof) * s
        ball(px, py, top, 0.09 * s, gold, 0.02, sub=2)
        if pen:
            cyl(px, py, top + 0.42 * s, 0.025 * s, 0.025 * s, 0.8 * s, gate, 0.012, 8)
            o = mesh("pen", [(0, 0, 0.42), (0.95, 0, 0.20), (0.62, 0, 0.12), (0.92, 0, -0.06), (0, 0, 0.0)], [(0, 1, 2), (0, 2, 4), (2, 3, 4)], flag)
            o.location, o.scale = (px, py, top + 0.38 * s), (s, s, s)
            ink(o, 0.03)
        for i in range(win):
            window(dx, dy + r * 0.97, h * (0.62 - 0.32 * i), 0.2, 0.44)
        bricks(dx, dy, r * 0.75, 0.5, h - 1.2, int(3 + h), r)

    def wall(x0, x1, dy, h, th=0.7):
        c, w = (x0 + x1) / 2, x1 - x0
        px, py, pz = P(c, dy, h / 2 - 0.4)
        box(px, py, pz, w * s, th * s, (h + 0.8) * s, st, 0.02, 0.05)
        px, py, pz = P(c, dy + 0.06, h - 0.12)
        box(px, py, pz, (w + 0.1) * s, (th + 0.1) * s, 0.14 * s, st2, 0.02, 0.025)
        k = max(2, int(w / 0.52))
        for i in range(k):
            px, py, pz = P(x0 + (i + 0.5) * w / k, dy + th / 2 - 0.12, h + 0.15)
            box(px, py, pz, 0.28 * s, 0.24 * s, 0.34 * s, st, 0.02, 0.03)
        bricks(c, dy + th / 2, w / 2 - 0.2, 0.3, h - 0.4, int(w * 2.2))

    # roccia sotto le mura
    rk = mat("rock", "a08a78", noise=0.18, scale=0.9)
    for dx, dy, r, q in ((-2.6, 0.2, 1.5, 0.55), (-0.9, 0.7, 1.5, 0.40), (1.3, 0.6, 1.6, 0.42), (3.0, 0.1, 1.5, 0.55)):
        px, py, pz = P(dx, dy, -0.35)
        ball(px, py, pz, r * s, rk, 0.05, (1, 0.8, q), 2)
    # corpo alto, dietro
    wall(-1.5, 1.6, -1.6, 4.6, 1.6)
    px, py, pz = P(0.05, -1.6, 4.6)
    o = mesh("tetto", [(-1.75, -0.95, 0), (1.75, -0.95, 0), (1.75, 0.95, 0), (-1.75, 0.95, 0), (-1.1, 0, 1.5), (1.1, 0, 1.5)],
             [(0, 1, 5, 4), (2, 3, 4, 5), (0, 4, 3), (1, 2, 5)], rf)
    o.location, o.scale = (px, py, pz + 0.25 * s), (s, s, s)
    ink(o, 0.05)
    for dx in (-0.8, 0.05, 0.9):
        window(dx, -0.78, 3.65, 0.24, 0.5)
    tower(0.75, -2.3, 0.72, 7.9, 2.5, 2)
    tower(-1.75, -1.5, 0.55, 6.0, 2.0, 1)
    tower(2.0, -1.1, 0.46, 5.2, 1.7, 1, False)
    # cinta davanti
    wall(-3.0, -0.8, 0.3, 2.3)
    wall(0.8, 3.0, 0.3, 2.3)
    tower(-3.1, 0.35, 0.68, 3.7, 1.9, 1)
    tower(3.15, 0.35, 0.74, 4.3, 2.1, 1)
    # portone
    wall(-0.95, 0.95, 0.55, 3.0, 0.8)
    px, py, pz = P(0, 0.96, 0.75)
    box(px, py, pz, 1.24 * s, 0.12 * s, 1.5 * s, st2, 0.02, 0.03)
    cyl(px, py, pz + 0.75 * s, 0.62 * s, 0.62 * s, 0.12 * s, st2, 0.03, 24, (math.pi / 2, 0, 0))
    box(px, py + fr * 0.05 * s, pz, 0.94 * s, 0.12 * s, 1.5 * s, gate, 0.0, 0.0)
    cyl(px, py + fr * 0.05 * s, pz + 0.75 * s, 0.47 * s, 0.47 * s, 0.12 * s, gate, 0.0, 24, (math.pi / 2, 0, 0))
    for dx in (-0.24, 0, 0.24):
        a, b_, c_ = P(dx, 1.08, 0.95)
        box(a, b_, c_, 0.035 * s, 0.05 * s, 1.9 * s, dk, 0, 0)
    a, b_, c_ = P(0, 1.02, 2.45)
    box(a, b_, c_, 0.62 * s, 0.06 * s, 0.7 * s, flag, 0.0, 0.025)
    ball(a, b_ + fr * 0.05 * s, c_, 0.16 * s, gold, 0.018, (1, 0.4, 1), 2)


def ridge(d, base, amp, freq, seed, c1, c2, k, fields=0.0, half=70):
    """collina lontana: striscia di terreno arrotondata, piu' azzurra con la distanza"""
    r = np.random.default_rng(seed)
    ph = r.uniform(0, 6.28, 4)
    nx, nt = 240, 26
    X, T = np.meshgrid(np.linspace(-half, half, nx), np.linspace(0, 1, nt))
    top = base + amp * (0.6 * np.sin(X * freq + ph[0]) + 0.3 * np.sin(X * freq * 2.1 + ph[1]) + 0.12 * np.sin(X * freq * 5 + ph[2]))
    Z = -6 + (top + 6) * np.sin(T * math.pi / 2)
    Y = B * (d + (d * 0.28) * T)
    v = np.column_stack([X.ravel(), np.broadcast_to(Y, X.shape).ravel(), Z.ravel()])
    i = np.arange(nx * nt).reshape(nt, nx)
    q = [i[:-1, :-1].ravel(), i[:-1, 1:].ravel(), i[1:, 1:].ravel(), i[1:, :-1].ravel()]
    f = np.column_stack(q if B > 0 else q[::-1])
    o = mesh("ridge", v, f.tolist(), vcol_mat("RIDGE%d" % d), True)
    a, b = np.array(hz(c1, k)), np.array(hz(c2, k))
    n = 0.5 + 0.3 * np.sin(X * 0.21 + T * 5 + ph[3]) + 0.2 * np.sin(X * 0.5 - T * 9)
    c = a + (b - a) * np.clip(n, 0, 1)[..., None]
    if fields:                            # campi coltivati a toppe con i solchi
        cell = (np.floor((X + T * 14) / 7.5) * 7 + np.floor(T * 5 + X * 0.03) * 13).astype(int) % 5
        for j, h in enumerate(("f0cf4e", "a8d04a", "d9a84a")):
            m = (cell == j) & (T > 0.35)
            fur = 0.92 + 0.1 * np.sign(np.sin((X * 0.8 + T * 30) * 2.2))
            c[m] = (np.array(hz(h, k)) * fur[m][:, None]) * fields + c[m] * (1 - fields)
    at = o.data.color_attributes.new("Col", "FLOAT_COLOR", "POINT")
    at.data.foreach_set("color", np.column_stack([c.reshape(-1, 3), np.ones(nx * nt)]).ravel())

    def surf(x, t):
        tp = base + amp * (0.6 * math.sin(x * freq + ph[0]) + 0.3 * math.sin(x * freq * 2.1 + ph[1]) + 0.12 * math.sin(x * freq * 5 + ph[2]))
        return B * (d + d * 0.28 * t), -6 + (tp + 6) * math.sin(t * math.pi / 2)
    return surf


def woods(surf, k, n, half, size, seed):
    r = np.random.default_rng(seed)
    ps = []
    for h in ("4f9e34", "3a8a3c", "7ab53a") if not SUNSET else ("7f8f2e", "a8702a", "5f7f34"):
        m = mat("w%s%d" % (h, int(k * 100)), hexof(hz(h, k)), noise=0.12, scale=1.2)
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=1, location=(0, 0, 0))
        o = bpy.context.object
        o.scale = (0.9, 0.9, 1.15)
        bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
        ps.append(bake(act(m, line=0.055, smooth=True)))
        ps.append(bake((lambda q: (q.data.materials.append(m), ink(q, 0.055), q)[2])(cone_tree())))
    c = r.uniform(-half, half, max(3, n // 9))      # i boschi crescono a gruppi
    for i in range(n):
        x = float(c[i % len(c)] + r.normal(0, half * 0.07))
        t = float(r.uniform(0.45, 0.98))
        y, z = surf(x, t)
        s = size * r.uniform(0.7, 1.25)
        put(ps[int(r.integers(0, len(ps)))], x, y, z + s * 0.7, s, r.uniform(0, 6))


def cone_tree():
    v, f, n = [], [], 9
    for j, (r, h) in enumerate(((0.75, -0.7), (0.38, 0.35), (0.62, 0.3), (0.28, 1.15), (0.46, 1.1), (0.02, 2.1))):
        for i in range(n):
            a = 2 * math.pi * i / n
            v.append((r * math.cos(a), r * math.sin(a), h))
        if j:
            f += [((j - 1) * n + i, (j - 1) * n + (i + 1) % n, j * n + (i + 1) % n, j * n + i) for i in range(n)]
    return mesh("abete", v, f)


def mountains(d, k, seed, scale, xs):
    r = np.random.default_rng(seed)
    a1, a2, sn = np.array(hz("4a5a9c", k)) * 0.72, np.array(hz("6070b4", k)) * 0.72, np.array(hz("ffffff", 0.25)) * 0.80
    m = vcol_mat("MONT%d" % d)
    for x, h, w in xs:
        n, rings = 15, 9
        v, c = [], []
        for j in range(rings + 1):
            t = j / rings
            for i in range(n):
                a = 2 * math.pi * i / n
                rr = w * (1 - t) ** 0.85 * (1 + 0.22 * math.sin(i * 2.4 + x) * (1 - t)) * (1 + r.uniform(-0.09, 0.09)) + 0.05
                zz = h * t * (1 + (r.uniform(-0.05, 0.05) if 0 < t < 1 else 0)) - 6
                v.append((x + rr * math.cos(a), B * d + rr * 0.6 * math.sin(a), zz))
                line = 0.74 + 0.07 * (1 if i % 2 else -1)
                c.append(tuple(sn if t > line else (a1 if (i + j) % 3 else a2)) + (1,))
        f = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(rings) for i in range(n)]
        o = mesh("monte", v, f, m)
        at = o.data.color_attributes.new("Col", "FLOAT_COLOR", "POINT")
        at.data.foreach_set("color", np.array(c).ravel())
        ink(o, 0.16)


def house(x, y, s, wallc, roofc, rz=0.0):
    z = float(height(x, y))
    w, rf_ = mat("hw" + wallc, wallc, noise=0.06), mat("hr" + roofc, roofc, noise=0.15, scale=2)
    fr = -B
    o = box(x, y, z + 0.6 * s, 1.7 * s, 1.3 * s, 1.4 * s, w, 0.02, 0.035)
    q = mesh("tettoia", [(-1.05, -0.85, 0), (1.05, -0.85, 0), (1.05, 0.85, 0), (-1.05, 0.85, 0), (-1.0, 0, 0.95), (1.0, 0, 0.95)],
             [(0, 1, 5, 4), (2, 3, 4, 5), (0, 4, 3), (1, 2, 5), (3, 2, 1, 0)], rf_)
    q.location, q.scale = (x, y, z + 1.25 * s), (s, s, s)
    ink(q, 0.035)
    box(x + 0.55 * s, y, z + 2.1 * s, 0.24 * s, 0.24 * s, 0.7 * s, mat("cam", "b0705a"), 0.01, 0.025)
    box(x - 0.35 * s, y + fr * 0.66 * s, z + 0.42 * s, 0.4 * s, 0.06 * s, 0.85 * s, mat("dh", "6b3f22"), 0, 0.02)
    g = mat("wh", "ffd97a")
    g.node_tree.nodes["Principled BSDF"].inputs["Emission Color"].default_value = rgb("ffc14a")
    g.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 1.5 if SUNSET else 0.1
    box(x + 0.4 * s, y + fr * 0.66 * s, z + 0.7 * s, 0.4 * s, 0.06 * s, 0.4 * s, g, 0, 0.02)
    dw, tr = mat("dh", "6b3f22"), mat("telaio", "fff6e2")       # window frame, shutters, door frame, knob, step
    for dx, dz, a, b in ((0, 0, 0.035, 0.4), (0, 0, 0.4, 0.035), (0, -0.215, 0.5, 0.05), (0, 0.215, 0.46, 0.04)):
        box(x + (0.4 + dx) * s, y + fr * 0.70 * s, z + (0.7 + dz) * s, a * s, 0.04 * s, b * s, tr, 0, 0.012)
    for dx in (-0.30, 0.30):
        box(x + (0.4 + dx) * s, y + fr * 0.68 * s, z + 0.7 * s, 0.15 * s, 0.04 * s, 0.44 * s, rf_, 0.01, 0.016)
    for dx, dz, a, b in ((-0.225, 0.43, 0.05, 0.9), (0.225, 0.43, 0.05, 0.9), (0, 0.875, 0.5, 0.06)):
        box(x + (dx - 0.35) * s, y + fr * 0.68 * s, z + dz * s, a * s, 0.06 * s, b * s, tr, 0, 0.014)
    ball(x - 0.22 * s, y + fr * 0.71 * s, z + 0.42 * s, 0.03 * s, mat("gold", "ffd24a", 0.3), 0.008, sub=2)
    box(x - 0.35 * s, y + fr * 0.80 * s, z + 0.03 * s, 0.56 * s, 0.26 * s, 0.1 * s, mat("step", "b9a99a", noise=0.12), 0.01, 0.02)


def windmill(x, y, s):
    z, fr = float(height(x, y)), -B
    lathe(x, y, z, [(0.95 * s, -0.3 * s), (0.8 * s, 0.8 * s), (0.58 * s, 3.0 * s)], mat("mw", "fbeedd", noise=0.06), 0.04)
    lathe(x, y, z + 3.0 * s, [(0.75 * s, 0), (0.4 * s, 0.6 * s), (0.03, 0.95 * s)], mat("mr", "d8603a", noise=0.12), 0.04)
    for i in range(4):
        a = 0.45 + i * math.pi / 2
        box(x + math.sin(a) * 1.05 * s, y + fr * 0.85 * s, z + 2.9 * s + math.cos(a) * 1.05 * s, 0.42 * s, 0.05 * s, 1.75 * s, mat("pala", "fff3d6"), 0, 0.03, (0, a, 0))
    ball(x, y + fr * 0.85 * s, z + 2.9 * s, 0.15 * s, mat("dh", "6b3f22"), 0.02, sub=2)


def hedges(rows, seed=5):
    r = np.random.default_rng(seed)
    m = mat("siepe", "6f8f2e" if SUNSET else "4a9a36", noise=0.18, scale=2)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=1, location=(0, 0, 0))
    me = bake(act(m, line=0.05, smooth=True))
    for x0, y0, x1, y1, n in rows:
        for i in range(n):
            t = i / max(1, n - 1)
            x, y = x0 + (x1 - x0) * t + r.normal(0, 0.12), y0 + (y1 - y0) * t + r.normal(0, 0.12)
            s = r.uniform(0.34, 0.56)
            put(me, x, y, float(height(x, y)) + s * 0.45, s, r.uniform(0, 6))


def birds(pts):
    m = INK
    for x, d, z, s in pts:
        v = [(-1, 0, 0.35), (-0.45, 0, 0.42), (0, 0, 0), (0.45, 0, 0.42), (1, 0, 0.35), (0.42, 0, 0.24), (0, 0, -0.2), (-0.42, 0, 0.24)]
        bm = mat("uccello", "2a2030")
        o = mesh("uccello", v, [(0, 1, 7), (1, 2, 6, 7), (2, 3, 5, 6), (3, 4, 5)], bm)
        o.location, o.scale = (x, B * d, z), (s, s, s)


def faraway():
    s1 = ridge(52, 9.0, 1.7, 0.13, 11, "6cb53a", "9ccc4a", 0.10, 0.85)
    s2 = ridge(78, 15.5, 2.8, 0.085, 23, "4fa050", "86c060", 0.30, 0.55)
    s3 = ridge(112, 24.0, 3.8, 0.06, 31, "4a9080", "70b0a0", 0.50, 0.0, 95)
    woods(s1, 0.10, 70, 26, 1.05, 1)
    woods(s2, 0.30, 90, 36, 1.35, 2)
    woods(s3, 0.50, 70, 50, 1.7, 3)
    mountains(175, 0.22, 4, 1, ((-46, 47, 30), (-17, 41, 26), (11, 50, 31), (39, 43, 28), (64, 48, 32)))
    mountains(215, 0.45, 9, 1, ((-64, 60, 38), (-31, 63, 36), (27, 66, 38), (56, 58, 36)))


def cloud(x, y, z, s):
    x, y, z, s = x * 4.6, y * 4.6, (z - 2) * 4.6 + 2, s * 4.6
    m = mat("cloud", "ffd9b8" if SUNSET else "ffffff")
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Emission Color"].default_value = rgb("ffb98a" if SUNSET else "dff1ff")
    b.inputs["Emission Strength"].default_value = 0.45
    for dx, dz, r in ((0, 0, 1.3), (-1.5, -0.25, 0.95), (1.55, -0.2, 1.0), (0.7, 0.55, 1.0), (-0.75, 0.4, 0.9)):
        o = ball(x + dx * s, y, z + dz * s, r * s, m, 0.0, (1, 0.6, 0.72))
        o.visible_shadow = False


def text(body, x, y, z, size, h, rot, ext=0.012):
    c = bpy.data.curves.new("txt", "FONT")
    c.body, c.size, c.align_x, c.align_y, c.extrude, c.offset = body, size, "CENTER", "CENTER", ext, 0.008
    for p in (r"C:\Windows\Fonts\comicbd.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"):
        if os.path.exists(p):
            c.font = bpy.data.fonts.load(p)
            break
    c.materials.append(mat("t" + h, h))
    o = bpy.data.objects.new("txt", c)
    o.location, o.rotation_euler = (x, y, z), rot
    col.objects.link(o)


def light(direction, energy, h, angle=2.5):
    s = bpy.data.lights.new("sun", "SUN")
    s.energy, s.color, s.angle = energy, rgb(h)[:3], math.radians(angle)
    o = bpy.data.objects.new("sun", s)
    o.rotation_euler = Vector(direction).to_track_quat("-Z", "Y").to_euler()
    col.objects.link(o)


def sky(bottom, mid, top, strength, amb):
    w = bpy.data.worlds.new("w")
    scene.world = w
    w.use_nodes = True
    nt = w.node_tree
    nt.nodes.clear()
    tc, sep, ramp = nt.nodes.new("ShaderNodeTexCoord"), nt.nodes.new("ShaderNodeSeparateXYZ"), nt.nodes.new("ShaderNodeValToRGB")
    e = ramp.color_ramp.elements
    e[0].position, e[0].color = 0.0, rgb(bottom)
    e[1].position, e[1].color = 0.55, rgb(top)
    n = e.new(0.2)
    n.color = rgb(mid)
    b1, b2 = nt.nodes.new("ShaderNodeBackground"), nt.nodes.new("ShaderNodeBackground")
    b1.inputs[1].default_value = strength
    b2.inputs[0].default_value, b2.inputs[1].default_value = rgb(amb[0]), amb[1]
    lp, mix, out = nt.nodes.new("ShaderNodeLightPath"), nt.nodes.new("ShaderNodeMixShader"), nt.nodes.new("ShaderNodeOutputWorld")
    L = nt.links.new
    L(tc.outputs["Generated"], sep.inputs[0])
    L(sep.outputs[2], ramp.inputs[0])
    L(ramp.outputs[0], b1.inputs[0])
    L(lp.outputs["Is Camera Ray"], mix.inputs[0])
    L(b2.outputs[0], mix.inputs[1])
    L(b1.outputs[0], mix.inputs[2])
    L(mix.outputs[0], out.inputs[0])


# ---------- neve, accampamento, lana (film knit)
def tube(pts, r, m, line=0.0, n=8):
    """a soft pipe through the points: thread, rope, hose"""
    P = [Vector(p) for p in pts]
    v = []
    for i, p in enumerate(P):
        d = (P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]).normalized()
        a = d.cross(Vector((0, 0, 1)) if abs(d.z) < 0.95 else Vector((1, 0, 0))).normalized()
        b = d.cross(a)
        v += [p + r * (math.cos(q) * a + math.sin(q) * b) for q in np.linspace(0, 2 * math.pi, n, False)]
    f = [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(len(P) - 1) for j in range(n)]
    o = mesh("tubo", v, f, m, True)
    return ink(o, line) if line else o


def sag(a, b, drop, n=24):
    """points of a hanging thread from a to b"""
    return [tuple(Vector(a).lerp(Vector(b), t) - Vector((0, 0, drop * 4 * t * (1 - t)))) for t in np.linspace(0, 1, n)]


def knitted(prof, h="ff4a8d", cols=26, row=0.085, line=0.05):
    """real stitches (V shapes) on a turned shape: prof = [(radius, height), ...] along z. Returns [stitches, outline]"""
    R, H = np.array(prof, float).T
    L = np.concatenate([[0], np.cumsum(np.hypot(np.diff(R), np.diff(H)))])
    nu, nv = cols * 10, int(L[-1] / row * 9)
    U, T = np.meshgrid(np.arange(nu) / nu * cols, np.linspace(0, L[-1], nv))
    r, z = np.interp(T, L, R), np.interp(T, L, H)
    s = np.abs(U % 1 - 0.5)
    q = (s - 0.25) / 0.25
    b = (0.5 + 0.5 * np.cos(2 * np.pi * (T / row + s * 1.5))) ** 0.7 * np.sqrt(np.clip(1 - q * q, 0, 1))
    a = U / cols * 2 * np.pi
    rr = r + 0.032 * b * np.clip(r / 0.2, 0.2, 1)
    v = np.column_stack([(rr * np.cos(a)).ravel(), (rr * np.sin(a)).ravel(), z.ravel()])
    i = np.arange(nu * nv).reshape(nv, nu)
    j = np.roll(i, -1, 1)
    o = mesh("maglia", v, np.column_stack([i[:-1].ravel(), j[:-1].ravel(), j[1:].ravel(), i[1:].ravel()]).tolist(), vcol_mat("MAGLIA" + h), True)
    c = np.array(rgb(h)[:3]) * (0.50 + 0.62 * b.ravel())[:, None]
    o.data.color_attributes.new("Col", "FLOAT_COLOR", "POINT").data.foreach_set("color", np.column_stack([np.minimum(c, 1), np.ones(len(c))]).ravel())
    return [o, lathe(0, 0, 0, [(max(0.01, x * 0.97), y) for x, y in prof], mat("lana" + h, h), line)]


def yarn(x, y, z, r, h="ff4a8d"):
    """ball of wool"""
    m, r7 = mat("lana" + h, h), np.random.default_rng(3)
    ball(x, y, z, r, m, 0.035)
    for k in range(26):
        n = Vector(r7.normal(0, 1, 3)).normalized()
        a = n.orthogonal().normalized(); b = n.cross(a)
        o = r7.uniform(-0.35, 0.35) * r
        R = math.sqrt(r * r - o * o) + 0.006
        tube([Vector((x, y, z)) + n * o + R * (math.cos(t) * a + math.sin(t) * b) for t in np.linspace(0, 2 * math.pi, 40)], r * 0.075, mat("lana%d" % (k % 3), ("ff4a8d", "ff6ba3", "e83a7c")[k % 3]), 0.0, 6)


def group(objs, loc, rot=(0, 0, 0), s=1.0):
    """moves and turns together the objects built around the origin"""
    e = bpy.data.objects.new("gruppo", None)
    col.objects.link(e)
    e.location, e.rotation_euler, e.scale = loc, rot, (s, s, s)
    for o in objs:
        if o.parent is None:
            o.parent = e
    return e


def made(fn):
    """runs fn and returns the objects it created"""
    a = set(scene.objects)
    fn()
    return list(set(scene.objects) - a)


def hat(L=0.0):
    """the woollen hat of the cannon, around the muzzle (the barrel runs along z, the muzzle is at z = L)"""
    knitted([(0.43, L - 0.52), (0.50, L - 0.50), (0.52, L - 0.42), (0.52, L - 0.30), (0.49, L - 0.26)], cols=22, row=0.12)       # risvolto
    for o in knitted([(0.47, L - 0.28), (0.51, L - 0.1), (0.52, L + 0.12), (0.47, L + 0.36), (0.36, L + 0.58), (0.20, L + 0.74), (0.02, L + 0.80)]):
        for v in o.data.vertices:         # the tip stands up, so the pompom shows over the barrel
            v.co.y -= 0.62 * max(0, v.co.z - L) ** 1.5
        o.data.update()
    r8, pk = np.random.default_rng(2), [mat("lana%d" % k, h) for k, h in enumerate(("ff4a8d", "ff6ba3", "e83a7c"))]
    c = Vector((0, -0.62, L + 0.74))
    ball(*c, 0.25, pk[2], 0.07)
    for _ in range(150):
        d = Vector(r8.normal(0, 1, 3)).normalized()
        ball(*(c + d * 0.235), 0.062, pk[int(r8.integers(0, 3))], 0, sub=1)


def cannon(x, y, yaw=0.0, up=6.0, capped=True, L=2.7, s=1.0):
    """big iron cannon on two wheels; it shoots towards +y turned by yaw (degrees)"""
    z = float(height(x, y))
    iron, band, wood, wd2 = mat("ferro", "4d5470", 0.5, 0.14, 2), mat("gold", "ffd24a", 0.3), mat("affusto", "9a5a2e", noise=0.24, wood=True), mat("affusto2", "7a4526", noise=0.26, wood=True)
    zb, tilt = 1.34, math.radians(-90 + up)

    def barrel():
        P = [(0.03, -0.42), (0.13, -0.40), (0.16, -0.30), (0.10, -0.20), (0.12, -0.14), (0.36, -0.06), (0.47, 0.0), (0.47, 0.16), (0.43, 0.20), (0.42, 0.85), (0.38, 0.95), (0.33, L - 0.35), (0.33, L - 0.22), (0.42, L - 0.05), (0.42, L), (0.27, L), (0.25, L - 0.4)]
        lathe(0, 0, 0, P, iron, 0.035, 36)
        for r, h, w in ((0.49, 0.05, 0.10), (0.455, 0.55, 0.07), (0.415, 0.93, 0.08), (0.37, 1.6, 0.06)):
            lathe(0, 0, h, [(r - 0.05, 0), (r, 0.0), (r, w), (r - 0.05, w)], band, 0.016, 36)
        tube([(0, -0.44, 0.10), (0, -0.56, 0.08), (0.03, -0.66, 0.0), (0.02, -0.72, -0.10)], 0.022, mat("miccia", "e9dcc0"), 0.014, 6)      # miccia
        if capped:
            hat(L)

    def truck():
        for sx in (-1, 1):
            group(made(lambda: wheel(0.74, wood, band)), (sx * 0.66, 0.95, 0.74 - zb), (0, math.pi / 2, 0))
            box(sx * 0.50, 0.55, -0.16, 0.12, 2.0, 0.42, wood, 0.03, 0.028, (math.radians(-7), 0, 0))
        cyl(0, 0.95, 0.74 - zb, 0.07, 0.07, 1.5, iron, 0.02, 12, (0, math.pi / 2, 0))
        box(0, -0.55, -0.50, 0.92, 0.22, 0.24, wd2, 0.03, 0.028)
        box(0, -1.05, -0.86, 0.34, 1.5, 0.22, wd2, 0.03, 0.028, (math.radians(24), 0, 0))

    group(made(lambda: group(made(barrel), (0, 0, 0), (tilt, 0, 0))) + made(truck), (x, y, z + zb * s), (0, 0, math.radians(yaw)), s)


def cutcannon(x, y, z, s=1.5, L=2.7):
    """the cannon cut in two, pointing to the left (-x), open towards the camera: the wool packed inside, the ball behind it"""
    iron, face, band = mat("ferro", "4d5470", 0.5, 0.14, 2), mat("taglio_ferro", "aab4cc", noise=0.06), mat("gold", "ffd24a", 0.3)

    def go():
        P = [(0.03, -0.42), (0.13, -0.40), (0.16, -0.30), (0.10, -0.20), (0.12, -0.14), (0.36, -0.06), (0.47, 0.0), (0.47, 0.16), (0.43, 0.20), (0.42, 0.85), (0.38, 0.95), (0.33, L - 0.35), (0.33, L - 0.22), (0.42, L - 0.05), (0.42, L)]
        n = 20
        an = np.linspace(-math.pi / 2, math.pi / 2, n)
        for prof, m in ((P, iron), ([(0.01, 0.25), (0.26, 0.25), (0.26, L)], mat("anima", "39405a"))):
            v = [(r * math.cos(a), r * math.sin(a), h) for r, h in prof for a in an]
            f = [(k * n + i, k * n + i + 1, (k + 1) * n + i + 1, (k + 1) * n + i) for k in range(len(prof) - 1) for i in range(n - 1)]
            o = mesh("mezzo", v, f, m, False)
            if m is iron:
                ink(o, 0.04)
        for q in (-1, 1):                 # the two cut faces
            o = [(0, q * r, h) for r, h in P]
            b = [(0, q * 0.26 if h > 0.25 else 0, max(h, -0.42)) for r, h in P]
            k = len(P)
            m = mesh("faccia", o + b + [(0, 0, 0.25), (0, q * 0.26, 0.25)], [(i, i + 1, k + i + 1, k + i) for i in range(k - 1) if (P[i][1] > 0.25) == (P[i + 1][1] > 0.25)], face)
            mesh("faccia2", [(0, 0, 0.2), (0, q * 0.43, 0.2), (0, q * 0.42, 0.85), (0, q * 0.26, 0.85), (0, q * 0.26, 0.25), (0, 0, 0.25)], [(0, 1, 2, 3, 4, 5)], face)
            tube(o, 0.016, INK, 0, 6)
        for r, h, w in ((0.49, 0.05, 0.10), (0.455, 0.55, 0.07), (0.415, 0.93, 0.08), (0.37, 1.6, 0.06)):
            v = [(rr * math.cos(a), rr * math.sin(a), hh) for rr, hh in ((r - 0.05, h), (r, h), (r, h + w), (r - 0.05, h + w)) for a in an]
            ink(mesh("fascia", v, [(k * n + i, k * n + i + 1, (k + 1) * n + i + 1, (k + 1) * n + i) for k in range(3) for i in range(n - 1)], band), 0.016)
        ball(-0.02, 0, 0.50, 0.235, mat("palla", "23273a", 0.4, 0.1), 0.02)
        t = np.linspace(0, 1, 620)        # the scarf folded in zigzag
        knitrope([(-0.06 + 0.02 * math.sin(k * 60), 0.155 * math.sin(k * math.pi * 31), 0.82 + 1.95 * k) for k in t], 0.064, cols=7, row=0.05)
    group(made(lambda: group(made(go), (0, 0, 0), (math.radians(-90), 0, 0))), (x, y, z), (0, 0, math.radians(90)), s)


def knitrope(pts, r, cols=8, row=0.06, h="ff4a8d", line=0.02):
    """a thick knitted cord along a path, with its stitches"""
    P = np.array(pts, float)
    D = np.gradient(P, axis=0); D /= np.linalg.norm(D, axis=1)[:, None]
    A = np.cross(D, (1.0, 0.0, 0.0)); A /= np.linalg.norm(A, axis=1)[:, None]
    B_ = np.cross(D, A)
    T = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))])[:, None]
    nu = cols * 6
    U = (np.arange(nu) / nu * cols)[None]
    s = np.abs(U % 1 - 0.5); q = (s - 0.25) / 0.25
    b = (0.5 + 0.5 * np.cos(2 * np.pi * (T / row + s * 1.5))) ** 0.7 * np.sqrt(np.clip(1 - q * q, 0, 1))
    a = U / cols * 2 * np.pi
    rr = (r + 0.014 * b)[..., None]
    v = P[:, None] + rr * (np.cos(a)[..., None] * A[:, None] + np.sin(a)[..., None] * B_[:, None])
    i = np.arange(len(P) * nu).reshape(len(P), nu); j = np.roll(i, -1, 1)
    o = mesh("corda", v.reshape(-1, 3), np.column_stack([i[:-1].ravel(), j[:-1].ravel(), j[1:].ravel(), i[1:].ravel()]).tolist(), vcol_mat("CORDA"), True)
    c = np.array(rgb(h)[:3]) * (0.50 + 0.62 * b.ravel())[:, None]
    o.data.color_attributes.new("Col", "FLOAT_COLOR", "POINT").data.foreach_set("color", np.column_stack([np.minimum(c, 1), np.ones(len(c))]).ravel())
    return tube(pts[::2], r * 0.98, mat("lana" + h, h), line, 8)


def armyball(r=1.5):
    """the whole army in one ball of wool: helmets, legs with pink socks, hands"""
    yarn(0, 0, 0, r)
    r7, st, pl, bk, pk = np.random.default_rng(12), mat("elmo", "c3d0da", 0.4), mat("piuma", "e8b53a"), mat("nero", "1b1622"), mat("lana1", "ff6ba3")
    for k in range(34):                   # thick threads on top
        n = Vector(r7.normal(0, 1, 3)).normalized(); a = n.orthogonal().normalized(); b = n.cross(a); o = r7.uniform(-0.5, 0.5) * r; R = math.sqrt(r * r - o * o) + 0.02
        tube([n * o + R * (math.cos(t) * a + math.sin(t) * b) for t in np.linspace(0, 2 * math.pi, 44)], 0.055, mat("lana%d" % (k % 3), ("ff4a8d", "ff6ba3", "e83a7c")[k % 3]), 0.0 if k % 3 else 0.012, 6)
    for k in range(18):
        y = 1 - 2 * (k + 0.5) / 18; w = math.sqrt(1 - y * y); q = k * 2.39996
        d = Vector((w * math.cos(q), y, w * math.sin(q)))
        rot = d.to_track_quat("Z", "Y").to_euler()

        def helm():
            lathe(0, 0, 0, [(0.30, -0.10), (0.31, 0.06), (0.24, 0.24), (0.10, 0.33), (0.01, 0.35)], st, 0.03, 18)
            box(0, 0.05, 0.42, 0.07, 0.34, 0.22, pl, 0.03, 0.028)

        def leg():
            tube([(0, 0, -0.1), (0.03, 0, 0.35), (0, 0, 0.55)], 0.05, bk, 0, 8)
            tube([(0.02, 0, 0.28), (0, 0, 0.62)], 0.085, pk, 0.022, 10)
            ball(0.09, 0, 0.66, 0.11, bk, 0, (1.6, 0.9, 0.7), 2)

        def hand():
            tube([(0, 0, -0.1), (0.1, 0, 0.25), (0, 0, 0.5)], 0.045, bk, 0, 8)
            ball(0, 0, 0.53, 0.085, bk, 0, sub=2)
        group(made((helm, leg, hand, leg)[k % 4]), d * r, rot)


def puff(r=0.16):
    """small cloud of smoke"""
    m = mat("sbuffo", "ffffff")
    for x, y, z, q in ((0, 0, 0, 1), (0.9, 0, -0.2, 0.7), (-0.9, 0.1, -0.15, 0.75), (0.2, 0, 0.7, 0.7)):
        ball(x * r, y * r, z * r, q * r, m, 0.03, sub=2)


def flame(s=1.0):
    """fire of a camp, three cones one in the other"""
    for k, (r, h, c) in enumerate(((0.36, 1.05, "ff8a1f"), (0.24, 0.72, "ffd83a"), (0.12, 0.42, "fff6c8"))):
        m = mat("fuoco%d" % k, c)
        m.node_tree.nodes["Principled BSDF"].inputs["Emission Color"].default_value = rgb(c)
        m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 1.0
        lathe(0, -0.19 * k * s, 0, [(0.02, 0), (r * s, 0.10 * s), (r * 0.92 * s, 0.28 * h * s), (r * 0.45 * s, 0.66 * h * s), (0.01, h * s)], m, 0.03 if k == 0 else 0, 14)


def fire(x, y):
    z, w = float(height(x, y)), mat("affusto2", "7a4526", noise=0.26, wood=True)
    for i in range(5):
        a = i * 1.26
        cyl(x + 0.2 * math.cos(a), y + 0.2 * math.sin(a), z + 0.12, 0.07, 0.07, 0.8, w, 0.022, 10, (math.pi / 2 - 0.35, 0, a + math.pi / 2))
    for i in range(9):
        a = i * 0.698
        ball(x + 0.55 * math.cos(a), y + 0.55 * math.sin(a), z + 0.05, 0.13, mat("sasso", "8f98ac", noise=0.16), 0.02, (1.2, 1, 0.7), 2)


def signpost(x, y, lines, rz=0.0, w=0.95, size=0.19):
    """wooden sign on a post; rz in degrees turns it towards the camera"""
    z, a, k = float(height(x, y)), math.radians(rz), len(lines)
    h = size * 1.28 * k + 0.14
    box(x - 0.06 * math.sin(a), y + 0.06 * math.cos(a), z + 0.68, 0.11, 0.09, 1.56, mat("affusto2", "7a4526", noise=0.26, wood=True), 0.02, 0.025, (0, 0, a))
    box(x, y, z + 1.38, w, 0.07, h, mat("sign", "fbe6b8", 0.8, 0.08, 1.5, True), 0.03, 0.026, (0, 0, a))
    for i, t in enumerate(lines):
        text(t, x + 0.045 * math.sin(a), y - 0.045 * math.cos(a), z + 1.38 + ((k - 1) / 2 - i) * size * 1.25, size, "2a1a20" if i else "b3201c", (math.pi / 2, 0, a))


def thread(a, b, d=0.1, r=0.03, h="ff4a8d"):
    tube(sag(a, b, d), r, mat("filo" + h, h), 0.012, 6)


def chunk(r=0.2):
    box(0, 0, 0, r * 1.5, r, r, mat("blocco", "dfeaf8", noise=0.05), 0.04, 0.022)


def crate(x, y, w=0.9, d=0.6, h=0.5):
    z, m, m2 = float(height(x, y)), mat("affusto", "9a5a2e", noise=0.24, wood=True), mat("affusto2", "7a4526", noise=0.26, wood=True)
    box(x, y, z + h / 2, w, d, h, m, 0.02, 0.028)
    for q in (0.09, h - 0.09):
        box(x, y, z + q, w + 0.05, d + 0.05, 0.10, m2, 0.015, 0.022)


def snowwall(y, hx, hz_, r, w=7, h=3.0):
    """wall of snow blocks with a round hole shot through it; r=-1 = whole wall"""
    m, k, rr = mat("blocco", "dfeaf8", noise=0.05), mat("bruciato", "4a4a5c", noise=0.2), np.random.default_rng(5)
    for j in range(int(h / 0.42)):
        for i in range(int(w / 0.78) + 2):
            x, z = -w / 2 + (i + 0.5 * (j % 2)) * 0.78, 0.2 + j * 0.42
            d = math.hypot(x - hx, (z - hz_) * 1.0)
            if d < r:
                continue
            box(x, y + rr.uniform(-0.03, 0.03), z + float(height(x, y)), 0.75, 0.5, 0.39, k if d < r + 0.30 else m, 0.05, 0.024)


def bird(x, y, z, s=1.0, h="4f8fe0"):
    m = mat("uccellino", h)
    ball(x, y, z, 0.13 * s, m, 0.02, (1.15, 1, 1), 2)
    ball(x - 0.09 * s, y - 0.02, z + 0.12 * s, 0.09 * s, m, 0.018, sub=2)
    cyl(x - 0.20 * s, y - 0.02, z + 0.11 * s, 0.03 * s, 0.003, 0.09 * s, mat("gold", "ffd24a", 0.3), 0.01, 8, (0, -math.pi / 2, 0))
    ball(x - 0.12 * s, y - 0.10 * s, z + 0.15 * s, 0.018 * s, mat("nero", "1b1622"), 0, sub=1)
    box(x + 0.18 * s, y, z + 0.03, 0.16 * s, 0.06 * s, 0.03 * s, m, 0.01, 0.014, (0, 0.4, 0))


def wheel(r, wood, hub, n=10):
    lathe(0, 0, 0, [(r, -0.07), (r, 0.07), (r - 0.13, 0.07), (r - 0.13, -0.07), (r, -0.07)], wood, 0.028, 32)
    lathe(0, 0, 0, [(r + 0.02, -0.05), (r + 0.02, 0.05)], mat("ferro", "4d5470"), 0.0, 32)
    for i in range(n):
        a = 2 * math.pi * i / n
        box(math.cos(a) * r * 0.5, math.sin(a) * r * 0.5, 0, r * 0.85, 0.075, 0.08, wood, 0.015, 0.02, (0, 0, a))
    cyl(0, 0, 0, 0.15, 0.15, 0.26, hub, 0.022, 18)


def pine(x, y, s=1.0, h="2f7a5a"):
    """fir tree loaded with snow"""
    z, m, sn = float(height(x, y)), mat("pino" + h, h, noise=0.16, scale=2), mat("neve", "f4f9ff")
    cyl(x, y, z + 0.3 * s, 0.17 * s, 0.13 * s, 0.9 * s, mat("trunk", "7a4526", noise=0.25, wood=True), 0.03)
    for r, h0, k in ((1.15, 0.55, 1.35), (0.90, 1.35, 1.2), (0.62, 2.1, 1.15)):
        lathe(x, y, z + h0 * s, [(0.02, 0.12 * s), (r * 0.9 * s, -0.06 * s), (r * s, 0.0), (r * 0.52 * s, k * 0.5 * s), (0.02, k * s)], m, 0.04, 18)
        lathe(x, y, z + (h0 + 0.05) * s, [(r * 0.80 * s, k * 0.16 * s), (r * 0.56 * s, k * 0.5 * s), (0.02, (k + 0.03) * s)], sn, 0.018, 18)


def tent(x, y, s=1.0, rz=0.0, h="e9dcc0", h2="5f7a4a"):
    """round army tent, striped, with snow on the top; the opening looks towards -y"""
    z, n = float(height(x, y)), 16

    def go():
        for k in range(n):
            a, b = 2 * math.pi * k / n, 2 * math.pi * (k + 1) / n
            if k in (11, 12):
                continue
            v = [(r * math.cos(q), r * math.sin(q), t) for r, t in ((1.25, -0.1), (1.12, 1.15), (0.02, 2.5)) for q in (a, b)]
            ink(mesh("telo", v, [(0, 1, 3, 2), (2, 3, 5, 4)], mat("tela" + (h2 if k % 2 else h), h2 if k % 2 else h, noise=0.07)), 0.03)
        lathe(0, 0, 0, [(0.95, -0.1), (0.9, 1.1), (0.02, 2.2)], mat("buio", "2a2a3c"), 0, 16)
        lathe(0, 0, 1.17, [(1.22, -0.10), (1.24, 0.0), (1.10, 0.06)], mat("tela" + h2, h2), 0.022, 16)
        lathe(0, 0, 1.55, [(0.80, 0.06), (0.70, 0.16), (0.02, 1.02)], mat("neve", "f4f9ff"), 0.02, 16)
        cyl(0, 0, 2.85, 0.03, 0.03, 0.8, mat("gate", "7a4526"), 0.015, 8)
        ink(mesh("pen", [(0, 0, 3.25), (0.75, 0, 3.05), (0, 0, 2.85)], [(0, 1, 2)], mat("drappo", "e8b53a")), 0.025)
    group(made(go), (x, y, z), (0, 0, rz), s)


def snowhouse(x, y, s, wallc, roofc):
    house(x, y, s, wallc, roofc)
    q = mesh("neve_tetto", [(-1.0, -0.72, 0.22), (1.0, -0.72, 0.22), (1.0, 0.72, 0.22), (-1.0, 0.72, 0.22), (-0.98, 0, 1.08), (0.98, 0, 1.08)], [(0, 1, 5, 4), (2, 3, 4, 5), (0, 4, 3), (1, 2, 5)], mat("neve", "f4f9ff"))
    q.location, q.scale = (x, y, float(height(x, y)) + 1.25 * s), (s, s, s)
    ink(q, 0.03)
    for i in range(4):                    # fumo
        ball(x + (0.55 + 0.12 * i) * s, y, float(height(x, y)) + (2.65 + 0.42 * i) * s, (0.16 + 0.07 * i) * s, mat("fumo", "eef4fb"), 0.02, sub=2)


def balls(x, y, r=0.2):
    """pile of cannonballs"""
    z, m = float(height(x, y)), mat("ferro", "4d5470", 0.5, 0.14, 2)
    for j, q in enumerate((3, 2, 1)):
        for a in range(q):
            for b in range(q):
                ball(x + (a - (q - 1) / 2) * 2 * r, y + (b - (q - 1) / 2) * 2 * r, z + r + j * r * 1.45, r, m, 0.022)
    ball(x, y, z + r * 4.55, r * 0.62, mat("neve", "f4f9ff"), 0.014, (1.1, 1.1, 0.5), 2)


# ---------- inside a house (film "ceiling"): everything is built standing on z = 0 around the origin; flip it with group(made(...), (x, y, H), (pi, 0, rz))
def planks(x0, x1, y0, y1, z, hues, w=0.34, t=0.06, seed=2, own=0.0):
    """boards; own = light of their own (a ceiling looks down and would turn grey)"""
    r, x, k = np.random.default_rng(seed), x0, 0
    while x < x1:
        h = hues[k % len(hues)]
        m = mat("asse" + h, h, noise=0.16, wood=True)
        if own:
            b = m.node_tree.nodes["Principled BSDF"]
            b.inputs["Emission Color"].default_value, b.inputs["Emission Strength"].default_value = rgb("c07a3a"), own
        box(x + w / 2, (y0 + y1) / 2, z, w - 0.012, y1 - y0, t, m, 0.012, 0.008)
        x += w; k += int(r.integers(1, 3))


def nails(pts, z=0.0):
    """big bent nails through the feet of the furniture"""
    g = mat("chiodo", "9aa4b4", 0.35)
    for x, y in pts:
        cyl(x, y, z + 0.05, 0.022, 0.022, 0.13, g, 0.008, 8)
        cyl(x, y, z + 0.12, 0.06, 0.06, 0.025, g, 0.01, 12)


def table(sx=1.5, sy=0.85, h=0.95):
    """the red dinner table, laid: cloth, plates, soup, bread, candle"""
    r, wd = mat("tavolo", "e02f2a", 0.5, 0.12, 1.2, True), mat("gamba", "b3241f", 0.5, 0.14, 1.2, True)
    box(0, 0, h - 0.05, sx, sy, 0.10, r, 0.03, 0.024)
    box(0, 0, h - 0.16, sx - 0.2, sy - 0.2, 0.13, wd, 0.02, 0.016)
    legs = [(a * (sx / 2 - 0.13), b * (sy / 2 - 0.13)) for a in (-1, 1) for b in (-1, 1)]
    for x, y in legs:
        box(x, y, (h - 0.1) / 2, 0.11, 0.11, h - 0.1, wd, 0.02, 0.018)
        box(x, y, 0.03, 0.2, 0.2, 0.06, wd, 0.02, 0.014)
    nails([(x * 1.0 + 0.12 * (1 if x > 0 else -1), y) for x, y in legs])
    w, soup = mat("piatto", "fffaf0", 0.35), mat("zuppa", "f6a62c", 0.4)
    for x in (-0.48, 0.48):
        lathe(x, -0.12, h, [(0.01, 0.01), (0.13, 0.01), (0.22, 0.05), (0.215, 0.06), (0.13, 0.03), (0.01, 0.03)], w, 0.012)
        cyl(x, -0.12, h + 0.04, 0.14, 0.14, 0.02, soup, 0, 20)
        box(x + 0.29, -0.12, h + 0.015, 0.035, 0.26, 0.02, mat("posata", "c3ccd8", 0.3), 0.005, 0.008)
    cyl(0, 0.1, h + 0.03, 0.12, 0.10, 0.05, mat("gold", "ffd24a", 0.3), 0.012)
    cyl(0, 0.1, h + 0.19, 0.045, 0.045, 0.28, w, 0.012, 12)
    lathe(0, -0.25, h, [(0.01, 0), (0.07, 0.0), (0.085, 0.16), (0.03, 0.26), (0.03, 0.36), (0.01, 0.36)], mat("bottiglia", "3f9a5a", 0.3), 0.012, 16)


def chair(nailed=True, h="e8a33a"):
    m = mat("sedia" + h, h, 0.5, 0.14, 1.2, True)
    legs = [(a * 0.21, b * 0.21) for a in (-1, 1) for b in (-1, 1)]
    for x, y in legs:
        box(x, y, 0.27, 0.07, 0.07, 0.54, m, 0.012, 0.014)
    box(0, 0, 0.57, 0.56, 0.56, 0.08, m, 0.03, 0.018)
    for x in (-0.22, 0.22):
        box(x, 0.24, 0.92, 0.07, 0.06, 0.68, m, 0.015, 0.014)
    for z in (0.82, 1.02, 1.22):
        box(0, 0.24, z, 0.42, 0.045, 0.11, m, 0.02, 0.014)
    nailed and nails([(x + 0.09 * (1 if x > 0 else -1), y) for x, y in legs])


def chandelier():
    """hangs from z = 0 downwards: six arms with candles. Turned over, it grows from the floor"""
    g, w, fl = mat("gold", "ffd24a", 0.3), mat("piatto", "fffaf0", 0.35), mat("fiammella", "ff9a2a", 0.5)
    cyl(0, 0, -0.02, 0.17, 0.17, 0.05, g, 0.014)
    tube([(0, 0, -0.02), (0, 0, -0.62)], 0.028, g, 0.012)
    ball(0, 0, -0.68, 0.10, g, 0.014)
    for k in range(6):
        a = k * math.pi / 3 + 0.3
        q = lambda r, z: (r * math.cos(a), r * math.sin(a), z)
        tube([q(0.06, -0.68), q(0.2, -0.80), q(0.34, -0.80), q(0.42, -0.68)], 0.022, g, 0.010)
        x, y, _ = q(0.42, 0)
        cyl(x, y, -0.66, 0.06, 0.06, 0.02, g, 0.01, 12)
        cyl(x, y, -0.57, 0.03, 0.03, 0.16, w, 0.01, 10)
        ball(x, y, -0.45, 0.035, fl, 0.008, (1, 1, 1.7), 2)


def stepladder(h=1.3, w=0.62):
    """steps towards -y"""
    m = mat("scala", "d9a05a", 0.6, 0.16, 1.2, True)
    for x in (-w / 2, w / 2):
        box(x, -0.2, h / 2, 0.07, 0.07, h * 1.03, m, 0.012, 0.016, (-0.28, 0, 0))
        box(x, 0.24, h / 2, 0.06, 0.06, h * 1.03, m, 0.012, 0.014, (0.24, 0, 0))
    for k in range(1, 5):
        z = h * k / 4
        box(0, -0.38 + 0.36 * k / 4, z - 0.02, w, 0.2 + 0.2 * (k == 4), 0.05, m, 0.012, 0.014)


def clock(x, y, z, hh, mm, r=0.27):
    """wall clock looking to -y"""
    R = (math.pi / 2, 0, 0)
    cyl(x, y, z, r, r, 0.08, mat("frame", "f0b23a", 0.6, 0.12, 1.2, True), 0.018, 32, R)
    cyl(x, y - 0.045, z, r * 0.82, r * 0.82, 0.02, mat("piatto", "fffaf0", 0.35), 0.008, 32, R)
    k = mat("lancetta", "2a1a20")
    for i in range(12):
        a = i * math.pi / 6
        box(x + r * 0.68 * math.sin(a), y - 0.06, z + r * 0.68 * math.cos(a), 0.02, 0.01, 0.045, k, 0, 0, (0, a, 0))
    for a, l, t in ((math.radians(hh * 30 + mm / 2), 0.42, 0.035), (math.radians(mm * 6), 0.62, 0.022)):
        box(x + r * l / 2 * math.sin(a), y - 0.07, z + r * l / 2 * math.cos(a), t, 0.012, r * l, k, 0, 0, (0, a, 0))


def painting(x, y, z, w=0.62, h=0.5):
    """a mountain in a frame, looking to -y"""
    box(x, y, z, w, 0.06, h, mat("frame", "f0b23a", 0.6, 0.12, 1.2, True), 0.02, 0.016)
    box(x, y - 0.035, z, w - 0.14, 0.02, h - 0.14, mat("telac", "9adcf2"), 0, 0.006)
    cyl(x, y - 0.05, z - 0.03, 0.17, 0.0, 0.26, mat("telam", "7a68b8"), 0.006, 3)


ROOM = (2.15, 2.4, 3.9)                   # half width, back wall, ceiling
DOOR = (0.52, 1.66, 2.55)                 # door hole: from x, to x, height


def room():
    """cottage room seen from the missing front wall; through the open door, the garden"""
    (rw, by, rh), (d0, d1, dh) = ROOM, DOOR
    wl, wd, beam = mat("intonaco", "4fa9a6", noise=0.07, scale=2), mat("zoccolo", "2f7f86", 0.6, 0.12, 1.2, True), mat("trave", "7a4a2c", 0.7, 0.22, 1.2, True)
    planks(-rw - 0.2, rw + 0.2, -8, by + 0.2, -0.02, ("c98648", "b9763c", "d6975a"))
    planks(-rw - 0.2, rw + 0.2, -8, by + 0.2, rh + 0.04, ("f0d6a4", "e6c68e", "f6e0b4"), 0.42, seed=5, own=0.10 if S["set"] == "roomdark" else 0.75)
    for y in (-3.0, 1.0):
        box(0, y, rh - 0.03, rw * 2, 0.16, 0.12, beam, 0.02, 0.016)
    for x0, x1, z0, z1 in ((-rw, d0, 0, rh), (d1, rw, 0, rh), (d0, d1, dh, rh)):
        box((x0 + x1) / 2, by + 0.1, (z0 + z1) / 2, x1 - x0, 0.2, z1 - z0, wl, 0, 0)
    for x0, x1 in ((-rw, d0), (d1, rw)):
        n = max(1, round((x1 - x0) / 0.3)); q = (x1 - x0) / n
        for i in range(n):
            box(x0 + q * (i + 0.5), by - 0.02, 0.5, q - 0.015, 0.06, 1.0, wd, 0.012, 0.010)
        box((x0 + x1) / 2, by - 0.05, 1.03, x1 - x0, 0.1, 0.07, beam, 0.015, 0.014)
    for s in (-1, 1):
        box(s * (rw + 0.1), -2.8, rh / 2, 0.2, 10.4, rh, wl, 0, 0)
        box(s * (rw - 0.02), -2.8, 0.5, 0.06, 10.4, 1.0, wd, 0.01, 0.012)
        box(s * (rw - 0.05), -2.8, 1.03, 0.1, 10.4, 0.07, beam, 0.015, 0.014)
        box(s * (rw - 0.06), by - 0.08, rh / 2, 0.16, 0.16, rh, beam, 0.02, 0.018)
    box(0, by - 0.06, rh - 0.10, rw * 2, 0.18, 0.2, beam, 0.02, 0.018)
    fr = mat("frame", "f0b23a", 0.6, 0.12, 1.2, True)
    for x in (d0, d1):
        box(x, by - 0.02, dh / 2, 0.13, 0.3, dh, fr, 0.025, 0.018)
    box((d0 + d1) / 2, by - 0.02, dh + 0.04, d1 - d0 + 0.2, 0.32, 0.15, fr, 0.025, 0.018)
    if S.get("leaf") == "shut":
        group(made(doorleaf), (d1 - 0.01, by + 0.04, 0))
    if S.get("leaf", "open") == "open":
        group(made(doorleaf), (d1 + 0.02, by + 0.16, 0), (0, 0, -math.pi / 2))


def doorleaf():
    """the blue door, hinge at the origin, closed it goes towards -x"""
    w, h = DOOR[1] - DOOR[0], DOOR[2]
    lf, lf2, g = mat("anta", "3f7fc0", 0.5, 0.14, 1.2, True), mat("anta2", "2f66a4", 0.5, 0.14, 1.2, True), mat("gold", "ffd24a", 0.3)
    box(-w / 2, 0, h / 2, w - 0.06, 0.08, h - 0.08, lf, 0.02, 0.018)
    for z, q in ((0.66, 0.9), (1.78, 1.05)):
        for x in (-0.28, 0.28):
            for s_ in (-1, 1):
                box(-w / 2 + x, s_ * 0.045, z, 0.38, 0.04, q, lf2, 0.02, 0.012)
    for s_ in (-1, 1):
        ball(-w + 0.17, s_ * 0.11, 1.2, 0.065, g, 0.014)


def upturned(fn, x, y, rz=0.0, *a):
    """a model nailed to the ceiling"""
    group(made(lambda: globals()[fn](*a)), (x, y, ROOM[2] + 0.01), (math.pi, 0, rz))


def floored(fn, x, y, rz=0.0, *a):
    """the same model standing on the floor"""
    group(made(lambda: globals()[fn](*a)), (x, y, 0.01), (0, 0, rz))


def bed(h="3f6fd0"):
    """head towards +y, patchwork blanket"""
    wd, w = mat("letto", "8a5230", 0.6, 0.2, 1.2, True), mat("piatto", "fffaf0", 0.35)
    for y, z in ((1.0, 1.15), (-1.0, 0.75)):
        box(0, y, z / 2, 1.16, 0.09, z, wd, 0.03, 0.02)
        for x in (-0.58, 0.58):
            cyl(x, y, z / 2 + 0.05, 0.06, 0.06, z + 0.1, wd, 0.016, 12)
            ball(x, y, z + 0.14, 0.085, mat("gold", "ffd24a", 0.3), 0.014)
    box(0, 0, 0.36, 1.06, 1.96, 0.16, wd, 0.02, 0.016)
    box(0, 0, 0.53, 1.02, 1.90, 0.22, w, 0.08, 0.016)
    box(0, 0.68, 0.72, 0.74, 0.40, 0.17, w, 0.075, 0.016)
    c = ("3f6fd0", "ffd24a", "f4f0e4", "e8663a")
    for i in range(4):
        for j in range(5):
            k = c[(i + 2 * j) % 4]
            box(-0.405 + i * 0.27, -0.82 + j * 0.27, 0.665, 0.262, 0.262, 0.07, mat("toppa" + k, k, noise=0.1), 0.03, 0.008)
    for s in (-1, 1):
        for j in range(5):
            k = c[(j * 2 + s) % 4]
            box(s * 0.545, -0.82 + j * 0.27, 0.53, 0.05, 0.262, 0.28, mat("toppa" + k, k, noise=0.1), 0.02, 0.008)


def nailbox():
    """bucket full of big nails, a few on the floor"""
    g, r8 = mat("chiodo", "9aa4b4", 0.35), np.random.default_rng(5)
    lathe(0, 0, 0, [(0.01, 0), (0.15, 0), (0.20, 0.30), (0.215, 0.30), (0.215, 0.33), (0.18, 0.33), (0.17, 0.22), (0.01, 0.22)], mat("secchio", "e8b53a", 0.4), 0.018, 20)
    def nail(x, y, z, rot):
        group(made(lambda: (cyl(0, 0, 0, 0.0, 0.016, 0.24, g, 0.008, 8), cyl(0, 0, 0.12, 0.042, 0.042, 0.02, g, 0.008, 10))), (x, y, z), rot)
    for _ in range(12):
        nail(r8.uniform(-0.12, 0.12), r8.uniform(-0.12, 0.12), 0.34, (r8.uniform(-0.5, 0.5), r8.uniform(-0.5, 0.5), 0))
    for _ in range(7):
        a, q = r8.uniform(0, 6.28), r8.uniform(0.32, 0.6)
        nail(q * math.cos(a), q * math.sin(a), 0.04, (math.pi / 2, 0, r8.uniform(0, 6.28)))


def shelf(x, z):
    """on the back wall: pots and books"""
    y = ROOM[1] - 0.17
    box(x, y, z, 0.95, 0.30, 0.06, mat("trave", "7a4a2c", 0.7, 0.22, 1.2, True), 0.015, 0.014)
    for i, (h, c) in enumerate(((0.30, "d8473a"), (0.26, "f2c65a"), (0.32, "3f6fd0"), (0.27, "f4f0e4"))):
        box(x - 0.38 + i * 0.085, y, z + 0.03 + h / 2, 0.075, 0.2, h, mat("libro" + c, c), 0.01, 0.010)
    lathe(x + 0.10, y, z + 0.03, [(0.01, 0), (0.09, 0), (0.12, 0.10), (0.07, 0.19), (0.085, 0.22), (0.01, 0.22)], mat("vaso", "e8663a", 0.4), 0.012, 18)
    lathe(x + 0.34, y, z + 0.03, [(0.01, 0), (0.08, 0), (0.10, 0.14), (0.01, 0.14)], mat("vaso2", "f4f0e4", 0.4), 0.012, 18)
    for k in range(5):
        ball(x + 0.34 + 0.07 * math.cos(k * 1.3), y + 0.05 * math.sin(k * 1.3), z + 0.24 + 0.05 * (k % 2), 0.07, mat("foglia", "5fa52c", noise=0.14), 0.010, sub=2)


def rug(w=1.9, d=1.3):
    box(0, 0, 0.02, w, d, 0.03, mat("tappeto", "7a4fb0", noise=0.1), 0.01, 0.012)
    box(0, 0, 0.035, w - 0.25, d - 0.25, 0.02, mat("tappeto2", "f2c65a", noise=0.1), 0.01, 0.006)
    box(0, 0, 0.045, w - 0.38, d - 0.38, 0.02, mat("tappeto", "7a4fb0", noise=0.1), 0.01, 0.006)


def turned(fn, x, y, z, rz=0.0, *a):
    """a model upside down with its base at height z (the chandelier that grows from the floor)"""
    group(made(lambda: globals()[fn](*a)), (x, y, z), (math.pi, 0, rz))


def flipwall(fn, x, z, *a):
    """something on the back wall, head down, in the same place"""
    group(made(lambda: globals()[fn](*a)), (2 * x, 0, 2 * z), (0, math.pi, 0))


def cottage():
    """his house from outside, door open"""
    house(-1.6, 4.5, 2.6, "58b0ac", "d8503a")
    x, y = -1.6 - 0.35 * 2.6, 4.5 - 0.70 * 2.6
    box(x, y - 0.03, 1.14, 1.02, 0.06, 2.2, mat("buio", "3a2430", 1.0), 0, 0)
    box(x, y - 0.05, 0.2, 1.0, 0.05, 0.3, mat("assedentro", "b9763c", wood=True), 0, 0)
    group(made(doorleaf), (x + 0.56, y - 0.08, 0.05), (0, 0, math.radians(100)), 0.88)


def tuft(x, y, s=1.0):
    """big blades of grass to hold on to"""
    m = [mat("filo%d" % k, h, noise=0.1) for k, h in enumerate(("6db52f", "8fd043", "4f9a2a"))]
    z, r9 = float(height(x, y)), np.random.default_rng(int(abs(x * 97 + y * 31)))
    for k in range(9):
        a, q = r9.uniform(0, 6.28), r9.uniform(0.3, 0.52) * s
        cyl(x + 0.07 * math.cos(a), y + 0.05 * math.sin(a), z + q / 2, 0.03 * s, 0.0, q, m[k % 3], 0.008, 5, (r9.uniform(-0.3, 0.3), r9.uniform(-0.35, 0.35), 0))


def pillow():
    box(0, 0, 0, 0.92, 0.26, 0.56, mat("piatto", "fffaf0", 0.35), 0.12, 0.022)
    box(0, 0, 0, 0.95, 0.05, 0.59, mat("orlo", "ffd24a"), 0.02, 0.0)
