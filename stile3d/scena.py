"""Builds the 3D world of ONE shot in Blender and writes it for motore.js (nothing is rendered here, no graphics card needed).
python3 scena.py -- <film> <shot> <out folder>     (or: blender -b --factory-startup -P scena.py -- ...)
SETS (S["set"]): day sunset village path back castle night camp campnight campdawn snowtown spring. A new place = a new branch below, made with the functions of mondo.py."""
import sys, os, json, importlib
ARG = sys.argv[sys.argv.index("--") + 1:]
FILM, SHOT, DIR = ARG[:3]
HERE_ = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE_, os.path.join(HERE_, "film")]
import recita as acting
importlib.import_module(FILM)
S = acting.SH[SHOT]
DAWN = S["set"] in ("campdawn", "snowdawn")           # sunrise light on the snow
SET = {"snowdawn": "snowtown", "roomeve": "room", "roomdark": "room", "yardset": "yard"}.get(S["set"], S["set"])
DARK = S["set"] == "roomdark"              # the candle is out: blue light
SCN = {"day": 1, "sunset": 1, "village": 1, "path": 2, "back": 3, "castle": 4, "night": 4}.get(SET, 4)

# the functions of mondo.py, with the colours of this set
src = open(os.path.join(HERE_, "mondo.py"), encoding="utf-8").read()
NIGHT = SET in ("night", "campnight")
sys.argv = ["x", "--", str(SCN), "100", "8", "x.png"]
src = src.replace("cy = math.copysign(1, -cam.y)", "cy = B")
src = src.replace("SUNSET = SC == 3", "SUNSET = %r" % (DAWN or S["set"] in ("yardset", "roomeve") or SET in ("back", "sunset", "village", "night", "campnight")))
if NIGHT:
    for p, q in (("5fa52c", "a9bde6"), ("8cc83e", "dde8fb"), ("d9954f", "7f95c8"), ("6cb53a", "b4c4e8"), ("9ccc4a", "dbe5f9"), ("4fa050", "93a6d6"), ("86c060", "b4c3e8"), ("4a9080", "7082ba"), ("70b0a0", "8c9dce"),
                 ("f0cf4e", "c8d5f2"), ("a8d04a", "b7c6ea"), ("d9a84a", "d3def6"), ("7f8f2e", "6f86b8"), ("a8702a", "8fa4d0"), ("5f7f34", "5c74a8"), ("f0a070", "36508f"), ("6f8f2e", "b4c6ea"), ("ffd9b8", "6f82bc"), ("ffb98a", "4a5f9c")):
        src = src.replace(p, q)
HILL = SET in ("camp", "campnight", "campdawn", "spring")
SNOWY = SET in ("camp", "campnight", "campdawn", "snowtown")                       # snow by day: white ground, straw poking out instead of grass
if SNOWY and not NIGHT:
    for p, q in (("5fa52c", "a9c2e4"), ("8cc83e", "dce8f8"), ("d9954f", "b9c6da"), ("6db52f", "c9a860"), ("8fd043", "dcc078"), ("b4dc4a", "e9d596"), ("4f9a2a", "a8873f"), ("6cb53a", "dfeaf8"), ("9ccc4a", "f6faff"), ("4fa050", "b9d0ea"), ("86c060", "dbe8f7"), ("4a9080", "8fb0d8"),
                 ("70b0a0", "b3cbe8"), ("f0cf4e", "ffffff"), ("a8d04a", "e3edf9"), ("d9a84a", "d3e0f2"), ("4a9a36", "eef5ff"), ("7ab53a", "dfeaf6"), ("3a8a3c", "3f7f6a"), ('("4f9e34", ', '("2f6f5c", ')):
        src = src.replace(p, q)
exec(compile(src, "mondo.py", "exec"))

NIGHT = SET in ("night", "campnight")
if SET in ("castle", "night"):
    def height(x, y):
        x, y = np.asarray(x, float), np.asarray(y, float)
        return ss(y, 24, 44) * 4 + ss(np.abs(x), 9, 26) * 1.6 + 0.03 * np.sin(x * 2.1) * np.sin(y * 1.7)

    def path_x(y):
        return 0.0 * np.asarray(y, float)

if HILL or SNOWY:
    def height(x, y):                     # a hilltop, a small valley, the village on the hill in front
        x, y = np.asarray(x, float), np.asarray(y, float)
        if SET == "snowtown":
            return 7.0 * ss(y, 16, 29) + 0.5 * ss(np.abs(x), 5, 14) + 0.04 * np.sin(x * 1.3) * np.sin(y * 1.1)
        return -3.2 * ss(y, 3.2, 12) + 7.4 * ss(y, 13, 24) + 0.9 * ss(np.abs(x), 4, 16) * (1 - ss(y, 2, 9)) + 0.06 * np.sin(x * 1.3) * np.sin(y * 1.1) + 0.02 * np.sin(x * 4.1 + y * 2.7)

    def path_x(y):
        return 0.6 * np.sin(np.asarray(y, float) * 0.3)

if SET == "room":                         # the cottage stands on flat ground, the path starts at its door
    def height(x, y):
        x, y = np.asarray(x, float), np.asarray(y, float)
        return -0.08 * (1 - ss(y, 2.4, 3.2)) + ss(y, 9, 32) * 3.6 + ss(np.hypot(x, y), 9, 26) * 0.8 * np.sin(x * 0.22 + 0.8)

    def path_x(y):
        y = np.asarray(y, float)
        return 1.1 + 0.16 * (y - 2.4) - 2.6 * ss(y, 9, 24)

if SET == "yard":                         # in front of the cottage: the path goes from its door to the camera
    def path_x(y):
        return -2.5 + 2.7 * (1 - ss(np.asarray(y, float), -3.5, 2.6))

SHADE = "16204a" if NIGHT else "3a2030" if SUNSET else "4a6aa8" if SNOWY else "1f3a28"
BACK = SET == "back"
SUN = Vector((-0.62, -0.7, -0.55) if BACK else (0.62, 0.7, -0.62) if SUNSET else (0.6, 0.7, -0.95))
SX, SY = SUN.x / -SUN.z, SUN.y / -SUN.z

# ------------------------------------------------------------------ camera
cd = bpy.data.cameras.new("cam")
cd.sensor_fit, cd.sensor_height, cd.clip_end = "VERTICAL", 36, 2000
cam = bpy.data.objects.new("cam", cd)
col.objects.link(cam)
scene.camera = cam


def aim(f):
    ks = S["cam"]
    p = acting.track(f, [(k[0], k[1]) for k in ks])
    q = acting.track(f, [(k[0], k[2]) for k in ks])
    cd.lens = acting.track(f, [(k[0], (k[3],)) for k in ks])[0]
    cam.location = p
    cam.rotation_euler = (Vector(q) - Vector(p)).to_track_quat("-Z", "Y").to_euler()
    roll = acting.track(f, [(k[0], (k[4] if len(k) > 4 else 0,)) for k in ks])[0]
    if S.get("shake") and S["shake"][0] <= f < S["shake"][1]:
        w = S["shake"][2] * (1 - 0.6 * (f - S["shake"][0]) / (S["shake"][1] - S["shake"][0]))
        cam.location.x += w * math.sin(f * 2.7); cam.location.z += w * math.sin(f * 3.9 + 1)
    if roll:
        cam.rotation_euler.rotate_axis("Z", math.radians(roll))
    return roll


aim(0)
bpy.context.view_layer.update()

# ------------------------------------------------------------------ ombre a terra
def shade_mat(name, a, img=False):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    em, tr, mx, out = (nt.nodes.new("ShaderNode" + k) for k in ("Emission", "BsdfTransparent", "MixShader", "OutputMaterial"))
    em.inputs[0].default_value = rgb(SHADE)
    mx.inputs[0].default_value = a
    nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(em.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], out.inputs[0])
    tx = None
    if img:
        tx = nt.nodes.new("ShaderNodeTexImage")
        mu = nt.nodes.new("ShaderNodeMath")
        mu.operation = "MULTIPLY"
        mu.inputs[1].default_value = a
        nt.links.new(tx.outputs[1], mu.inputs[0]); nt.links.new(mu.outputs[0], mx.inputs[0])
    m.surface_render_method = "BLENDED"
    return m, tx


STAT, _ = shade_mat("OMBRA", 0.42)


def drape(v):
    """appoggia i vertici (x, y) al terreno"""
    v = np.asarray(v, float)
    return np.column_stack([v[:, 0], v[:, 1], height(v[:, 0], v[:, 1]) + (0.10 if SET == "room" else 0.035) + (0 if NIGHT or SNOWY or SET == "room" else 0.13) * ss(np.abs(v[:, 0] - path_x(v[:, 1])), 0.8, 1.1)])


def quad_shadow(x0, x1, z0, z1, y=0.0, nx=6, nz=8, name="om"):
    v = [(x0 + (x1 - x0) * i / nx + SX * h, y + SY * h) for j in range(nz + 1) for h in [z0 + (z1 - z0) * j / nz] for i in range(nx + 1)]
    f = [(j * (nx + 1) + i, j * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i) for j in range(nz) for i in range(nx)]
    return mesh(name, drape(v), f, STAT)


def blob(x, y, rx, ry):
    v = [(x, y)] + [(x + rx * r * math.cos(a), y + ry * r * math.sin(a)) for r in (0.5, 1) for a in np.linspace(0, 2 * math.pi, 24, False)]
    f = [(0, 1 + i, 1 + (i + 1) % 24) for i in range(24)] + [(1 + i, 25 + i, 25 + (i + 1) % 24, 1 + (i + 1) % 24) for i in range(24)]
    mesh("blob", drape(v), f, STAT)


# ------------------------------------------------------------------ luci e fondale
if DARK:
    sky("4a68b4", "22397c", "0c1436", 1.0, ("7f98e0", 0.62))
    light(SUN, 1.5, "a8c0ff")
elif NIGHT:
    sky("4a68b4", "22397c", "0c1436", 1.0, ("7f98e0", 0.85))
    light(SUN, 2.6, "c4d6ff")
elif DAWN:
    sky("ffe6b0", "ffab8c", "7d86d8", 1.0, ("c2b4dc", 0.85))
    light(SUN, 4.2, "ffd0a0", 2.0)
elif SUNSET:
    sky("ffd27a", "ff9a5a", "7a4a9a", 1.0, ("c8a0c8", 0.75))
    light(SUN, 4.4, "ffbe78", 2.0)
else:
    sky("d8f3ff", "8fd6f5", "3f9fe0", 1.0, ("a8cdf0", 0.75))
    light(SUN, 4.0, "fff0d0")
for o in scene.objects:
    if o.type == "LIGHT":
        o.data.use_shadow = False


def trees(rows):
    for x, y, s, h in rows:
        tree(x, y, s, h)
        blob(x + SX * s, y + SY * s, 1.5 * s, 1.1 * s)


def homes(rows):
    for h in rows:
        house(*h)
        blob(h[0] + 0.5 * h[2] * SX, h[1] + 0.5 * h[2] * SY, 1.3 * h[2], 1.0 * h[2])


W = [('fbeedd', 'd8603a'), ('f6d9a8', '5a86c0'), ('f2c9a0', 'c04a3a')]
GATE = []
if SET in ("day", "sunset", "village"):
    castle(-5.6, 38, 0.95)
    windmill(6.0, 35, 1.15)
    if SET == "village":
        homes(((-3.6, 8.5, 1.9) + W[0], (3.5, 9.0, 2.0) + W[1], (-6.8, 13, 2.0) + W[2], (7.2, 14, 2.0) + W[0], (2.2, 17, 1.8) + W[2], (-2.0, 19, 1.8) + W[1]))
    else:
        homes(((4.6, 26, 1.0) + W[0], (6.9, 29, 1.1) + W[1], (8.6, 25, 0.95) + W[2], (3.2, 31, 0.9) + W[0]))
        hedges(((-9, 17, -2.2, 20, 16), (2.2, 20, 9, 18, 15), (-8, 27, -2.0, 28, 12)))
        trees(((-6.5, 13, 1.1, "4f9e34"), (5.6, 12, 1.25, "3f8f3a"), (8.5, 19, 1.5, "6fb03a"), (-9.5, 22, 1.5, "3f8f3a")) if not SUNSET else
              ((-6.5, 13, 1.1, "8a9a2e"), (5.6, 12, 1.25, "7a8a2a"), (8.5, 19, 1.5, "a07a2a")))
    birds(((2.5, 60, 26, 0.9), (5.5, 62, 24, 0.7), (-3, 64, 29, 0.8)))
    cloud(-5, 48, 15, 1.7), cloud(6.5, 52, 21, 2.1), cloud(-7, 55, 27, 1.8)
elif SET == "path":
    castle(4.7, 37, 1.0)
    homes(((-5.6, 25, 0.95) + W[0], (-7.6, 29, 1.1) + W[1], (-9.3, 25, 1.0) + W[2]))
    windmill(-5.2, 36, 1.1)
    hedges(((3.0, 18, 9.5, 20, 15), (-9, 17, -4.5, 18, 11), (3.2, 26, 8.5, 27, 12)))
    birds(((-6, 60, 27, 0.9), (-3, 62, 30, 0.7), (1, 64, 28, 0.8)))
    trees(((-6.8, 12, 1.2, "3f8f3a"), (5.6, 11, 1.05, "4f9e34"), (-9.5, 21, 1.6, "6fb03a"), (9.5, 20, 1.5, "3f8f3a")))
    cloud(-6, 52, 18, 2.0), cloud(7, 55, 24, 2.0)
elif SET == "back":
    castle(-5.6, -37, 1.0)
    homes(((3.6, -25, 1.0) + W[0], (6.0, -28, 1.1) + W[1], (8.2, -24, 0.95) + W[2]))
    windmill(4.4, -35, 1.15)
    hedges(((2.0, -17, 9, -19, 16), (-9, -19, -2.2, -18, 16), (-8, -27, -2, -28, 12)))
    birds(((3, 60, 25, 0.9), (6, 62, 28, 0.7), (0, 64, 29, 0.8)))
    trees(((7.2, -13, 1.3, "8a9a2e"), (-7.4, -15, 1.4, "7a8a2a"), (-10, -23, 1.6, "a07a2a")))
    cloud(-6, -52, 17, 1.9), cloud(6, -55, 23, 1.9)
elif HILL:
    cold = SNOWY
    home = snowhouse if cold else house
    if S.get("town", True):
        rows = ((-0.55, 24.5, 1.75) + W[2], (-5.2, 29, 1.5) + W[0], (4.0, 29, 1.5) + W[1], (-2.9, 34, 1.5) + W[1], (2.2, 35, 1.5) + W[0], (7.4, 33, 1.5) + W[2], (-8.0, 34, 1.5) + W[2])
        for h in rows:
            home(*h)
            blob(h[0] + 0.5 * h[2] * SX, h[1] + 0.5 * h[2] * SY, 1.3 * h[2], 1.0 * h[2])
        windmill(-6.0, 41, 1.5)
        hx, hy, hs, wl = -0.55, 24.5, 1.75, mat("lana0", "ff4a8d")      # grandma's house: the chimney wears a scarf
        hz_ = float(height(hx, hy))
        box(hx + 0.55 * hs, hy, hz_ + 2.30 * hs, 0.46 * hs, 0.46 * hs, 0.24 * hs, wl, 0.05, 0.035)
        box(hx - 0.35 * hs, hy - 0.68 * hs, hz_ + 1.05 * hs, 0.90 * hs, 0.05 * hs, 0.21 * hs, mat("sign", "fbe6b8", 0.8, 0.08, 1.5, True), 0.02, 0.022)
        text("GRANDMA", hx - 0.35 * hs, hy - 0.72 * hs, hz_ + 1.05 * hs, 0.27, "2a1a20", (math.pi / 2, 0, 0))
        box(hx + 0.66 * hs, hy - 0.72 * hs, hz_ + 2.04 * hs, 0.17 * hs, 0.08 * hs, 0.50 * hs, wl, 0.03, 0.03)
    for k, (x, y, q) in enumerate(((-4.4, 6.5, 1.2), (-6.2, 9, 1.5), (5.2, 8, 1.4), (7.5, 11, 1.6), (-8, 15, 1.7), (-5, 20, 1.5), (5.5, 21, 1.6), (9, 26, 1.8), (-10, 28, 1.9), (-3.3, 21, 1.1), (1.9, 20.5, 1.0), (11, 17, 1.8))):
        pine(x, y, q) if cold else tree(x, y, q * 0.8, ("4f9e34", "3f8f3a", "6fb03a")[k % 3])
        blob(x + SX * q, y + SY * q, 1.3 * q, 1.0 * q)
    for x, y, q, a in S.get("tents", ((2.9, 3.6, 1.0, 0.1), (4.6, 1.6, 1.15, 0.3), (-5.4, 3.4, 1.05, -0.25), (-5.6, -0.4, 1.1, -0.4))):
        tent(x, y, q, a)
        blob(x + 0.8 * SX, y + 0.8 * SY, 1.5 * q, 1.2 * q)
elif SET == "snowtown":                    # the street of the village; on the hill at the end, the enemy
    for h in ((-3.7, 3.2, 1.7) + W[0], (3.9, 4.4, 1.75) + W[1], (-4.3, 8.5, 1.8) + W[2], (4.5, 10, 1.8) + W[0], (-5.4, 14, 1.8) + W[1], (6.0, 15.5, 1.8) + W[2]):
        snowhouse(*h)
        blob(h[0] + 0.5 * h[2] * SX, h[1] + 0.5 * h[2] * SY, 1.3 * h[2], 1.0 * h[2])
    for x, y, q in ((-2.6, 15, 1.2), (3.2, 17, 1.3), (-8, 20, 1.8), (9, 21, 1.8), (-6.5, 26, 1.5), (7, 27, 1.5), (-2.4, 0.4, 0.55), (2.7, 1.0, 0.6)):
        pine(x, y, q)
        blob(x + SX * q, y + SY * q, 1.3 * q, 1.0 * q)
    if S.get("enemy", True):
        cannon(0.3, 29, 176, -6, True, 2.7, 2.0)
        for x, y, q in ((-4.6, 31, 2.0), (4.9, 31, 2.1), (-8.4, 33, 2.0), (8.6, 33, 2.0)):
            tent(x, y, q)
elif SET == "yard":
    cottage()
    castle(6.2, 40, 0.85)
    homes(((5.0, 20, 1.2) + W[0], (7.4, 24, 1.3) + W[1], (2.9, 25, 1.1) + W[2], (4.6, 29, 1.1) + W[0]))
    hedges(((1.4, 9.5, 9, 10.5, 14),))
    trees(((3.6, 6.5, 1.1, "4f9e34"), (-6.0, 7.5, 1.4, "3f8f3a"), (6.6, 11, 1.4, "6fb03a")) if not SUNSET else ((3.6, 6.5, 1.1, "8a9a2e"), (-6.0, 7.5, 1.4, "7a8a2a"), (6.6, 11, 1.4, "a07a2a")))
    birds(((4.5, 60, 24, 0.9), (7, 62, 22, 0.7)))
    cloud(-5, 48, 19, 1.7), cloud(6.5, 52, 21, 2.1), cloud(1, 55, 28, 1.8)
    for m_ in S.get("props", ()):
        globals()[m_[0]](*m_[1:])
elif SET == "room":                        # inside a cottage (film "ceiling"): S["props"] = models of mondo.py, ("upturned", "table", x, y, turn) nails one to the ceiling
    room()
    castle(-1.8, 40, 0.8)
    homes(((3.6, 17, 1.2) + W[0], (5.6, 22, 1.3) + W[1], (-0.6, 21, 1.1) + W[2]))
    trees(((3.9, 9.5, 0.8, "4f9e34"), (0.2, 12, 0.75, "3f8f3a"), (6.5, 14, 1.2, "6fb03a")))
    cloud(2, 50, 17, 1.9), cloud(9, 55, 22, 2.0)
    for m_ in S.get("props", ()):
        globals()[m_[0]](*m_[1:])
else:
    K = 1.7
    castle(0, 16, K)
    blob(0, 14.2, 7.0, 1.0)
    trees([(x, y, s, h if not NIGHT else "c9d8f6") for x, y, s, h in ((-8.5, 14, 1.3, "3f8f3a"), (8.8, 13, 1.4, "4f9e34"), (-11, 21, 1.7, "6fb03a"), (11.5, 22, 1.7, "3f8f3a"))])
    hedges(((-9, 11.5, -4.8, 12.3, 8), (4.8, 12.3, 9, 11.5, 8)))
    cloud(-6, 52, 18, 2.0), cloud(7, 55, 24, 2.0)
    crust, cut = mat("pane", "e0963c", noise=0.12, scale=3), mat("taglio", "ffe0a0")
    r3 = np.random.default_rng(4)
    for sx in (-1, 1):                    # il pane accumulato spunta dietro le mura
        for j in range(5):
            for i in range(6 - j):
                x, z = sx * 3.3 + (i - (5 - j) / 2) * 0.62, 3.75 + j * 0.36
                ball(x, 15.9 + 0.1 * r3.uniform(-1, 1), z, 0.36, crust, 0.035, (1, 0.7, 0.62), 2)
                for q in (-0.12, 0.10):
                    box(x + q, 15.66, z + 0.05, 0.05, 0.04, 0.2, cut, 0, 0, (0, 0.4, 0))
    if S.get("gate_open"):
        yf = 16 - 1.10 * K
        dark = mat("buio", "2a1a2c", 1.0)
        box(0, yf, 0.75 * K - 0.2, 0.96 * K, 0.10, 1.52 * K, dark, 0, 0)
        cyl(0, yf, 1.5 * K - 0.2, 0.48 * K, 0.48 * K, 0.10, dark, 0, 24, (math.pi / 2, 0, 0))
        for sx in (-1, 1):
            box(sx * 0.62 * K, yf - 0.5, 0.95 * K - 0.2, 0.08, 0.95, 1.9 * K, mat("gate", "7a4526", noise=0.3, wood=True), 0.02, 0.03)
    if S.get("lock"):
        yf, g, ch = 16 - 1.16 * K - 0.08, mat("gold", "ffd24a", 0.3), mat("catena", "8f98a8", 0.4)
        for a in (0.62, -0.62):
            for i in range(-6, 7):
                t = i * 0.19
                ball(t * math.cos(a), yf, 1.75 + t * math.sin(a), 0.095, ch, 0.02, (1.2, 0.5, 0.8), 2)
        bpy.ops.mesh.primitive_torus_add(major_radius=0.26, minor_radius=0.065, location=(0, yf - 0.12, 2.0), rotation=(math.pi / 2, 0, 0))
        act(ch, line=0.022, smooth=True)
        box(0, yf - 0.15, 1.66, 0.78, 0.24, 0.62, g, 0.06, 0.03)
        ball(0, yf - 0.29, 1.72, 0.09, mat("win", "4a3048"), 0, (1, 0.4, 1), 2)
        box(0, yf - 0.29, 1.57, 0.07, 0.06, 0.2, mat("win", "4a3048"), 0, 0)

if HILL or SET == "snowtown":
    if not NIGHT:
        cloud(-5, 48, 15, 1.7), cloud(6.5, 52, 21, 2.1), cloud(-7, 55, 27, 1.8)
        birds(((2.5, 60, 26, 0.9), (5.5, 62, 24, 0.7)))
    rk, sn, r6 = mat("sasso", "8f98ac", noise=0.16), mat("neve", "f4f9ff"), np.random.default_rng(6)
    for _ in range(46):                   # stones and snow heaps near the camera
        x, y, q = r6.uniform(-4.5, 4.5), r6.uniform(-3.5, 6), r6.uniform(0.06, 0.20)
        if abs(x) < S.get("free", 1.7) and -3.6 < y < 1.9:
            continue
        z = float(height(x, y))
        ball(x, y, z + q * 0.2, q, rk, 0.016, (1.2, 1, 0.7), 2)
        SNOWY and ball(x - 0.02, y, z + q * 0.62, q * 0.86, sn, 0.012, (1.2, 1, 0.45), 2)
    if S.get("cannon"):
        cannon(*S["cannon"], capped=S.get("hat", True))
        cx_, cy_ = S["cannon"][:2]
        blob(cx_ + 0.8 * SX, cy_ + 0.8 * SY, 1.25, 1.7)
        balls(*S.get("balls", (2.1, 1.0)))
    if S.get("yarn"):                     # the ball of wool
        yx, yy, yr = S["yarn"]
        yarn(yx, yy, float(height(yx, yy)) + yr * 0.9, yr)
        blob(yx + yr * SX, yy + yr * SY, yr * 1.2, yr)
    for a, b, d, *q in S.get("threads", ()):       # from, to, belly, radius, colour
        r_, h_ = (q + [0.016, "ff4a8d"][len(q):])
        tube(sag(a, b, d), r_, mat("filo" + h_, h_), 0.012, 6)
    for m_ in S.get("props", ()):         # any other model of mondo.py: (name, arguments...)
        globals()[m_[0]](*m_[1:])
    if S.get("fire"):
        fx_, fy_ = S["fire"]
        fire(fx_, fy_)
        for r_ in np.linspace(0.8, 3.8, 9):        # warm light on the snow
            glowmat, _ = shade_mat("LUCE%.2f" % r_, 0.07)
            glowmat.node_tree.nodes["Emission"].inputs[0].default_value = rgb("ffa040")
            v = [(fx_, fy_)] + [(fx_ + r_ * math.cos(a), fy_ + r_ * 0.9 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 40, False)]
            mesh("luce", drape(v), [(0, 1 + i, 1 + (i + 1) % 40) for i in range(40)], glowmat)

faraway()
ground()
seen = []
for k in ([] if NIGHT else [(0, (1.1, 1.6, 1.0))] if SET == "room" else S["cam"]):                        # erba e fiori davanti a ogni posizione della camera
    if all(math.hypot(k[1][0] - p[0], k[1][1] - p[1]) > 1.4 for p in seen):
        seen.append(k[1])
for p in seen:
    grass(Vector(p), int((2600 if SNOWY else 56000) / (1 + 0.45 * len(seen))))
    SNOWY or flowers(Vector(p), int(130 / len(seen)))

# ------------------------------------------------------------------ porta con cardine
SNOW = []


def glow(name, h, e):
    m = mat(name, h)
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Emission Color"].default_value, b.inputs["Emission Strength"].default_value = rgb(h), e
    return m


if NIGHT or SNOWY:
    r5 = np.random.default_rng(8)
    NIGHT and ball(-46, 260, 118, 13, glow("luna", "fff3c8", 1.0), 0, sub=4)
    st = glow("stella", "ffffff", 1.0)
    for _ in range(80 * NIGHT):
        ball(r5.uniform(-130, 130), 300, r5.uniform(70, 220), r5.uniform(0.35, 0.9), st, 0, sub=1)
    for k in range(2):                    # neve che cade in ciclo
        v, fc = [], []
        for i in range(700):
            c, q = (r5.uniform(-11, 11), r5.uniform(-14, 15), r5.uniform(0, 12)), r5.uniform(0.012, 0.026)
            n = len(v)
            v += [(c[0] + dx * q, c[1] + dy * q, c[2] + dz * q) for dx, dy, dz in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))]
            fc += [(n + a_, n + b_, n + c_) for a_, b_, c_ in ((0, 2, 4), (2, 1, 4), (1, 3, 4), (3, 0, 4), (2, 0, 5), (1, 2, 5), (3, 1, 5), (0, 3, 5))]
        SNOW.append(mesh("neve%d" % k, v, fc, st))
if DAWN:                     # the rising sun behind the village
    ball(-30, 215, 46, 15, glow("sole", "fff0a8", 1.0), 0, sub=4)
YAW = S.get("yaw", 0)
HINGE = LEAF = None
if S.get("door"):
    prima = set(scene.objects)
    if YAW:
        blob(0.3 * SX + 0.3, 0.5 * SY, 0.9, 1.1)
    red, fr = mat("door", "d8382c", 0.5, 0.14, 1.2, True), mat("frame", "f0b23a", 0.6, 0.12, 1.2, True)
    gold, stone = mat("gold", "ffd24a", 0.3), mat("step", "b9a99a", noise=0.12)
    box(0, 0, 0.07, 1.75, 0.95, 0.16, stone, 0.05, 0.028)
    for sx in (-1, 1):
        box(sx * 0.68, 0, 1.36, 0.2, 0.3, 2.44, fr, 0.035, 0.026)
        YAW or quad_shadow(sx * 0.68 - 0.12, sx * 0.68 + 0.12, 0, 2.6, nx=2)
    box(0, 0, 2.66, 1.72, 0.36, 0.24, fr, 0.04, 0.026)
    YAW or quad_shadow(-0.86, 0.86, 2.6, 2.85, nz=2)
    ball(0, 0, 2.93, 0.15, gold, 0.022)
    before = set(scene.objects)
    box(0, 0, 1.34, 1.14, 0.1, 2.38, red, 0.03, 0.022)
    for z, h in ((0.75, 0.85), (1.85, 0.95)):
        for sx in (-1, 1):
            for s in (-1, 1):
                box(sx * 0.27, s * 0.055, z, 0.38, 0.05, h, mat("panel", "b32a24", 0.5, 0.14, 1.2, True), 0.02, 0.014)
    for s in (-1, 1):
        ball(0.45, s * 0.13, 1.3, 0.075, gold, 0.016)
    if BACK and S.get("sign", True):
        box(0, 0.16, 1.98, 1.02, 0.06, 0.66, mat("sign", "fbe6b8", 0.8, 0.08, 1.5, True), 0.03, 0.022)
        text("EXIT", 0, 0.20, 2.12, 0.34, "b3201c", (math.pi / 2, 0, math.pi))
        text("1 COIN", 0, 0.20, 1.83, 0.22, "2a1a20", (math.pi / 2, 0, math.pi))
    parts = set(scene.objects) - before
    HINGE = bpy.data.objects.new("cardine", None)
    HINGE.location = (-0.57, 0, 0)
    col.objects.link(HINGE)
    bpy.context.view_layer.update()
    for o in parts:
        o.parent = HINGE
        o.matrix_parent_inverse = HINGE.matrix_world.inverted()
    if YAW:
        root = bpy.data.objects.new("perno", None)
        col.objects.link(root)
        for o in set(scene.objects) - prima:
            if o.parent is None and o is not root and not o.name.startswith("blob"):
                o.parent = root
        root.rotation_euler = (0, 0, math.radians(YAW))
    else:
        LEAF = quad_shadow(-0.57, 0.57, 0.05, 2.55, name="ombra_anta")
COIN = None
if S.get("coin"):
    bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.13, depth=0.04)
    COIN = act(mat("gold", "ffd24a", 0.3), line=0.02)

# ------------------------------------------------------------------ writing: static world, moving parts, people
bpy.context.view_layer.update()
dg = bpy.context.evaluated_depsgraph_get()
os.makedirs(DIR, exist_ok=True)
BIN = open(os.path.join(DIR, SHOT + ".bin"), "wb")
AT = 0


def dump(a):
    global AT
    b = a.tobytes()
    b += b"\0" * (-len(b) % 4)
    BIN.write(b)
    AT += len(b)
    return AT - len(b)


MATS = {}


def matinfo(m):
    """what motore.js needs of a material: kind, colour, noise, own light"""
    if m.name in MATS:
        return MATS[m.name]
    nd = {n.type: n for n in m.node_tree.nodes}
    d = dict(kind="solid", col=(1, 1, 1), amp=0.0, sc=(1, 1, 1), emi=(0, 0, 0), v=False)
    if m is INK:
        d.update(kind="ink", col=(0, 0, 0), emi=tuple(rgb("1b1220")[:3]))
    elif "MIX_SHADER" in nd:
        d.update(kind="shadow", col=tuple(nd["EMISSION"].inputs[0].default_value[:3]), amp=nd["MIX_SHADER"].inputs[0].default_value)
    else:
        b = nd["BSDF_PRINCIPLED"]
        d["v"] = "VERTEX_COLOR" in nd
        d["col"] = tuple(b.inputs["Base Color"].default_value[:3])
        if "VALTORGB" in nd:
            e = [tuple(x.color[:3]) for x in nd["VALTORGB"].color_ramp.elements]
            d["col"] = tuple((p + q) / 2 for p, q in zip(*e))
            d["amp"] = max((q - p) / max(1e-6, p + q) for p, q in zip(*e))
            d["sc"] = tuple(5 * s for s in nd["MAPPING"].inputs["Scale"].default_value)
        k = b.inputs["Emission Strength"].default_value
        d["emi"] = tuple(k * x for x in b.inputs["Emission Color"].default_value[:3])
    MATS[m.name] = d
    return d


VT = np.dtype([("p", "<f4", 3), ("n", "i1", 4), ("c", "<f2", 4), ("e", "<f2", 4), ("o", "<f4", 3)])
PARTS = {}
CACHE = {}


def geo(o):
    """local vertices, triangles and material of an object with its modifiers"""
    key = o.data.name if not o.modifiers and o.type == "MESH" else None
    if key in CACHE:
        return CACHE[key]
    ev = o.evaluated_get(dg)
    me = ev.to_mesh()
    me.calc_loop_triangles()
    nt, nv = len(me.loop_triangles), len(me.vertices)
    co, tl, tv, tm = np.empty(nv * 3, "f4"), np.empty(nt * 3, "i4"), np.empty(nt * 3, "i4"), np.empty(nt, "i4")
    me.vertices.foreach_get("co", co); me.loop_triangles.foreach_get("loops", tl); me.loop_triangles.foreach_get("vertices", tv); me.loop_triangles.foreach_get("material_index", tm)
    sm = np.empty(len(me.polygons), bool); me.polygons.foreach_get("use_smooth", sm)
    vc = None
    if "Col" in me.color_attributes:
        vc = np.empty(nv * 4, "f4"); me.color_attributes["Col"].data.foreach_get("color", vc); vc = vc.reshape(-1, 4)[:, :3]
    co = co.reshape(-1, 3)
    if len(sm) and sm.all() and not o.modifiers:         # smooth surface: shared vertices, much smaller
        n = np.empty(nv * 3, "f4"); me.vertices.foreach_get("normal", n)
        r = (co, n.reshape(-1, 3), tv.reshape(-1, 3), tm, vc, co)
    else:
        n = np.empty(len(me.loops) * 3, "f4"); me.corner_normals.foreach_get("vector", n)
        r = (co[tv], n.reshape(-1, 3)[tl], np.arange(nt * 3).reshape(-1, 3), tm, vc[tv] if vc is not None else None, co[tv])
    solid = len(me.loops) == 2 * len(me.edges) or o.name.startswith(("ground", "ridge"))      # its back is never seen
    r += ([s.material for s in o.material_slots], solid)
    ev.to_mesh_clear()
    if key:
        CACHE[key] = r
    return r


def add(part, o, M):
    co, n, tri, tm, vc, lo, ms, solid = geo(o)
    R = np.array(M)
    W = co @ R[:3, :3].T + R[:3, 3]
    N = n @ np.linalg.inv(R[:3, :3])
    N /= np.maximum(1e-9, np.linalg.norm(N, axis=1))[:, None]
    if np.linalg.det(R[:3, :3]) < 0:
        tri = tri[:, ::-1]
    for k in np.unique(tm):
        d = matinfo(ms[min(k, len(ms) - 1)])
        t = tri[tm == k]
        used, inv = np.unique(t, return_inverse=True)
        v = np.zeros(len(used), VT)
        v["p"] = W[used]
        v["n"][:, :3] = np.round(N[used] * 127)
        v["c"][:, :3] = vc[used] if d["v"] and vc is not None else d["col"]
        v["c"][:, 3] = d["amp"]
        v["e"][:, :3] = d["emi"]
        v["o"] = lo[used] * d["sc"]
        q = PARTS.setdefault((part, d["kind"]), [[], [], 0, []])
        q[0].append(v); q[1].append(inv.reshape(-1).astype("<u4") + q[2]); q[2] += len(used); q[3].append(np.full(len(t), solid or d["kind"] == "ink"))


DRV = {}
MOVE = S.get("mv", {})                    # moving models: name -> (function of mondo.py, its arguments, f -> None or (place, rotation, size))
for k, (fn, args, _) in MOVE.items():
    args = [mat("ferro", "4d5470", 0.5, 0.14, 2) if q == "FERRO" else q for q in args]
    DRV[k] = group(made(lambda: globals()[fn](*args)), (0, 0, 0))
bpy.context.view_layer.update()
dg = bpy.context.evaluated_depsgraph_get()


def ancestors(o):
    while o:
        yield o
        o = o.parent


if HINGE:
    DRV["leaf"] = HINGE
if LEAF:
    DRV["leafshadow"] = LEAF
if COIN:
    DRV["coin"] = COIN
for k, o in enumerate(SNOW):
    DRV["snow%d" % k] = o
for o in scene.objects:
    if o.type not in ("MESH", "FONT") or o.location.z < -40:
        continue
    up_ = list(ancestors(o)); who = next((k for k, d in DRV.items() if d in up_), None)
    add(who or "world", o, DRV[who].matrix_world.inverted() @ o.matrix_world if who else o.matrix_world)
# the camera path is known: throw away what no frame ever sees, and put near things first (the browser then skips what they hide)
EYES = []
for f in sorted(set(range(0, S["n"], 3)) | {S["n"] - 1}):
    aim(f)
    bpy.context.view_layer.update()
    m = np.array(cam.matrix_world)
    EYES.append((m[:3, 3].copy(), m[:3, :3].copy(), 18 / cd.lens * 1.06))


def seen_only(v, i, one):
    t = v["p"][i.reshape(-1, 3)]
    keep, dist = np.zeros(len(t), bool), np.full(len(t), 1e9)
    for c, R, k in EYES:
        q = (t - c) @ R
        z = -q[..., 2]
        lx, ly = k * 720 / 1280 * np.maximum(z, 0) + 0.15, k * np.maximum(z, 0) + 0.15
        out = (z < 0.05).all(1) | (q[..., 0] > lx).all(1) | (q[..., 0] < -lx).all(1) | (q[..., 1] > ly).all(1) | (q[..., 1] < -ly).all(1)
        out |= one & (np.einsum("ij,ij->i", np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]), c - t[:, 0]) <= 0)
        keep |= ~out
        dist = np.minimum(dist, np.linalg.norm(t.mean(1) - c, axis=1))
    i = i.reshape(-1, 3)[keep][np.argsort(np.digitize(dist[keep], (4, 12, 30, 60)), kind="stable")].reshape(-1)
    used, i = np.unique(i, return_inverse=True)
    return v[used], i.reshape(-1).astype("<u4")


OUTP = []
for (part, kind), (v, i, _, one) in PARTS.items():
    v, i = np.concatenate(v), np.concatenate(i)
    if part == "world":
        v, i = seen_only(v, i, np.concatenate(one))
    OUTP.append(dict(part=part, kind=kind, v=dump(v), i=dump(i), n=len(i)))

NX, NZ = 4, 10
GU = np.array([(k / NX, j / NZ) for j in range(NZ + 1) for k in range(NX + 1)])
POSES, FRAMES, SHV, NS = {}, [], [], 0
mtx = lambda m: [round(m[r][c], 5) for c in range(4) for r in range(4)]
for f in range(S["n"]):
    roll_ = aim(f)
    if HINGE:
        ang = math.radians(S["door"](f))
        HINGE.rotation_euler = (0, 0, ang)
        if LEAF:
            LEAF.scale.x = max(0.02, abs(math.cos(ang)))
            LEAF.location.x = -0.57 * (1 - LEAF.scale.x)
    for k, o in enumerate(SNOW):
        o.location = (0.25 * math.sin(f * 0.07 + k), 0, 12 * k - (f * 0.09) % 12)
    hid = {"coin"}
    for k, (_, _, fn) in MOVE.items():
        t = fn(f)
        if t is None:
            hid.add(k)
        else:
            hid.discard(k)
            DRV[k].location, DRV[k].rotation_euler, DRV[k].scale = t[0], t[1], (t[2],) * 3 if isinstance(t[2], (int, float)) else t[2]
    cp = S["coin"](f) if COIN else None
    if cp:
        COIN.location, COIN.rotation_euler = cp, (math.pi / 2, 0, f * 0.7)
    bpy.context.view_layer.update()
    row = []
    for a in S["actors"]:
        if not a["vis"](f):
            continue
        u = a["u"]
        w, up, dn = 4 * u, 9.24 * u, -0.76 * u
        x, y, lift = (*a["pos"](f), 0)[:3]
        fl = -1 if a["flip"](f) else 1
        z = float(height(x, y)) + 0.02 + lift
        if S.get("door"):                 # one step up while crossing the door
            p, q = (abs(y), abs(x)) if YAW else (abs(x), abs(y))
            z += 0.15 * (1 - float(ss(p, 0.6, 1.0))) * (1 - float(ss(q, 0.4, 0.75)))
        sx, sz = a["sq"](f) if a["sq"] else (1, 1)
        s = a["spec"](f // 2 * 2)
        n = acting.fname(a["R"], s)
        POSES[n] = [a["R"], s]
        px = (GU[:, 0] * 2 - 1) * w * fl * (-1 if BACK else 1)
        h = dn + GU[:, 1] * (up - dn)
        SHV.append(drape(np.column_stack([x + px + SX * (h + lift), y + SY * (h + lift)])).astype("<f4"))
        row.append([n, round(x, 4), round(y, 4), round(z, 4), round(fl * sx, 4), round(sz, 4), u, 0 if not a["shadow"] else 0.50 if a["big"] else 0.34, NS, round(math.radians((a["rot"](f) if a.get("rot") else 0) - (roll_ if S.get("spin") else 0)), 4)])
        NS += 1
    FRAMES.append(dict(cam=mtx(cam.matrix_world), lens=round(cd.lens, 3), act=row, mv={k: None if k in MOVE and k in hid or k == "coin" and not cp else mtx(d.matrix_world) for k, d in DRV.items()}))
wn = scene.world.node_tree.nodes
sky_ = [[e.position] + list(e.color[:3]) for e in next(n for n in wn if n.type == "VALTORGB").color_ramp.elements]
amb = max((n for n in wn if n.type == "BACKGROUND"), key=lambda n: not n.inputs[0].is_linked)
sun = next(o for o in scene.objects if o.type == "LIGHT")
sd = sun.matrix_world.to_3x3() @ Vector((0, 0, 1))
json.dump(dict(shot=SHOT, n=S["n"], parts=OUTP, poses=POSES, frames=FRAMES, shv=dump(np.concatenate(SHV)) if SHV else 0, nx=NX, nz=NZ, flip=BACK, sky=sky_, amb=[amb.inputs[1].default_value * c for c in amb.inputs[0].default_value[:3]],
               sun=[sun.data.energy * c / math.pi for c in sun.data.color], dir=list(sd), shc=list(rgb(SHADE)[:3]), cap=acting.groups(S), flash=bool(S.get("flash"))), open(os.path.join(DIR, SHOT + ".json"), "w"))
BIN.close()
print("WORLD", SHOT, S["n"], "frames", sum(p["n"] for p in OUTP) // 3, "triangles", AT >> 20, "MB", len(POSES), "poses", flush=True)
