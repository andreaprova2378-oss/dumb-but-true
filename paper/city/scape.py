# Landscapes with real light (30/12, Andrea: "non mi piacciono sti paesaggi"): a whole horizon of 360 degrees rendered once in Cycles, used by the films as sky and far world (paper/scape.js).
# The picture covers 100 degrees left and right of -z, paper/scape.js mirrors it for what is behind. python3 scape.py <name> [width 4000] [samples 8] -> tex/sc_<name>.jpg   Film axes: x right, y up, -z = middle of the picture. Everything nearer than about 20 m is made in the film.
import bpy, sys, os, math, numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); LAT0, LAT1 = -12, 62; LON = 100; TAU = 2 * math.pi
rng = np.random.default_rng(7)
def hx(c): c = c.lstrip("#"); return np.array([int(c[i:i + 2], 16) / 255 for i in (0, 2, 4)])
def lin(c): c = np.asarray(c, float); return np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)
def L(c): return lin(hx(c))
def mix(a, b, k): k = np.clip(k, 0, 1)[..., None]; return np.asarray(a) * (1 - k) + np.asarray(b) * k
def ss(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def _h(i, j, s): v = np.sin(i * 127.1 + j * 311.7 + s * 74.7) * 43758.5453; return v - np.floor(v)
def ns(x, y, s=0):
    i, j = np.floor(x), np.floor(y); f, g = x - i, y - j; u, v = f * f * (3 - 2 * f), g * g * (3 - 2 * g)
    return 2 * ((_h(i, j, s) * (1 - u) + _h(i + 1, j, s) * u) * (1 - v) + (_h(i, j + 1, s) * (1 - u) + _h(i + 1, j + 1, s) * u) * v) - 1
def fbm(x, y, s=0, o=5): return sum(ns(x * 2.03 ** k + 9 * k, y * 2.03 ** k, s + k) * .5 ** k for k in range(o)) / 1.9
def n_(x, z): return fbm(x * .006, z * .006, 77)
def ridge(x, y, s=0, o=6):
    r, a, w = 0, .5, 1
    for k in range(o): n = (1 - np.abs(ns(x, y, s + k))) ** 2 * w; w = np.clip(n * 1.6, 0, 1); r = r + n * a; a *= .5; x, y = x * 2.07 + 3, y * 2.07
    return r

# ---- Blender helpers. Points are given as film coordinates (x, y up, z) and turned here
def mesh(name, P, F, col=None, mat=None, smooth=True, link=True):
    P = np.asarray(P, float); m = bpy.data.meshes.new(name); m.from_pydata(np.stack([P[:, 0], -P[:, 2], P[:, 1]], 1).tolist(), [], F if isinstance(F, list) else F.tolist()); m.update()
    if smooth: m.shade_smooth()
    if col is not None: a = m.color_attributes.new("Col", "FLOAT_COLOR", "POINT"); a.data.foreach_set("color", np.concatenate([col, np.ones((len(col), 1))], 1).astype(np.float32).ravel())
    if mat: m.materials.append(mat)
    if link: o = bpy.data.objects.new(name, m); bpy.context.scene.collection.objects.link(o); return o
    return m
def put(m, x, y, z, s=1, ry=0, sy=None):
    if -z < -.36 * math.hypot(x, z): return # behind the picture
    o = bpy.data.objects.new(m.name, m); o.location = (x, -z, y); o.rotation_euler = (0, 0, ry); o.scale = (s, s, s * (sy or 1)); bpy.context.scene.collection.objects.link(o); return o
def join(parts): # [(P, F, C)]
    P, F, C, n = [], [], [], 0
    for p, f, c in parts: P.append(p); F += [[i + n for i in q] for q in f]; C.append(np.broadcast_to(c, p.shape)); n += len(p)
    return np.concatenate(P), F, np.concatenate(C)
HAZE = {}
def material(name, rough_noise=.25, bump=0., nscale=.5, var=0., emis=0., trans=0., haze=1.):
    m = bpy.data.materials.new(name); m.use_nodes = True; T = m.node_tree; N, K = T.nodes, T.links; N.clear(); out = N.new("ShaderNodeOutputMaterial"); at = N.new("ShaderNodeAttribute"); at.attribute_name = "Col"; c = at.outputs["Color"]; geo = N.new("ShaderNodeNewGeometry")
    def math_(op, a, b=None): q = N.new("ShaderNodeMath"); q.operation = op; [K.new(v, q.inputs[i]) if hasattr(v, "node") else setattr(q.inputs[i], "default_value", v) for i, v in enumerate([a, b]) if v is not None]; return q.outputs[0]
    def scale(col, f): q = N.new("ShaderNodeVectorMath"); q.operation = "SCALE"; K.new(col, q.inputs[0]); K.new(f, q.inputs["Scale"]); return q.outputs[0]
    nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = nscale; nz.inputs["Detail"].default_value = 6; K.new(geo.outputs["Position"], nz.inputs["Vector"])
    if rough_noise: c = scale(c, math_("ADD", math_("MULTIPLY", nz.outputs[0], 2 * rough_noise), 1 - rough_noise))
    if var: oi = N.new("ShaderNodeObjectInfo"); c = scale(c, math_("ADD", math_("MULTIPLY", oi.outputs["Random"], 2 * var), 1 - var)); hs = N.new("ShaderNodeHueSaturation"); K.new(c, hs.inputs["Color"]); K.new(math_("ADD", math_("MULTIPLY", oi.outputs["Random"], .07), .465), hs.inputs["Hue"]); c = hs.outputs[0]
    d = N.new("ShaderNodeBsdfDiffuse"); K.new(c, d.inputs["Color"])
    if bump: b = N.new("ShaderNodeBump"); b.inputs["Strength"].default_value = bump; b.inputs["Distance"].default_value = 1; K.new(nz.outputs[0], b.inputs["Height"]); K.new(b.outputs[0], d.inputs["Normal"])
    s = d.outputs[0]
    if trans: t = N.new("ShaderNodeBsdfTranslucent"); K.new(c, t.inputs["Color"]); q = N.new("ShaderNodeMixShader"); q.inputs[0].default_value = trans; K.new(s, q.inputs[1]); K.new(t.outputs[0], q.inputs[2]); s = q.outputs[0]
    if emis: e = N.new("ShaderNodeEmission"); K.new(c, e.inputs[0]); e.inputs[1].default_value = emis; q = N.new("ShaderNodeAddShader"); K.new(s, q.inputs[0]); K.new(e.outputs[0], q.inputs[1]); s = q.outputs[0]
    K.new(hazed(N, K, math_, geo, s, haze), out.inputs[0]); return m
def hazed(N, K, math_, geo, s, haze):
    cd = N.new("ShaderNodeCameraData"); xyz = N.new("ShaderNodeSeparateXYZ"); K.new(geo.outputs["Position"], xyz.inputs[0]); f = math_("SUBTRACT", 1, math_("EXPONENT", math_("DIVIDE", cd.outputs["View Distance"], -HAZE["d"] / haze))); h = math_("EXPONENT", math_("DIVIDE", math_("MAXIMUM", xyz.outputs[2], 0), -HAZE["h"])); f = math_("MULTIPLY", f, math_("ADD", math_("MULTIPLY", h, 1 - HAZE["min"]), HAZE["min"])); f = math_("MULTIPLY", f, HAZE.get("max", .96))
    e = N.new("ShaderNodeEmission"); e.inputs[0].default_value = (*L(HAZE["c"]), 1); q = N.new("ShaderNodeMixShader"); K.new(f, q.inputs[0]); K.new(s, q.inputs[1]); K.new(e.outputs[0], q.inputs[2]); return q.outputs[0]
def water(c, c2="#ffffff", rough=.08, bump=.12, scale=.6, y=-.35, r=(12, 9000), gl=.55):
    m = bpy.data.materials.new("water"); m.use_nodes = True; T = m.node_tree; N, K = T.nodes, T.links; N.clear(); out = N.new("ShaderNodeOutputMaterial"); geo = N.new("ShaderNodeNewGeometry")
    def math_(op, a, b=None): q = N.new("ShaderNodeMath"); q.operation = op; [K.new(v, q.inputs[i]) if hasattr(v, "node") else setattr(q.inputs[i], "default_value", v) for i, v in enumerate([a, b]) if v is not None]; return q.outputs[0]
    nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = scale; nz.inputs["Detail"].default_value = 4; K.new(geo.outputs["Position"], nz.inputs["Vector"]); b = N.new("ShaderNodeBump"); b.inputs["Strength"].default_value = bump; b.inputs["Distance"].default_value = .4; K.new(nz.outputs[0], b.inputs["Height"])
    n2 = N.new("ShaderNodeTexNoise"); n2.inputs["Scale"].default_value = .012; n2.inputs["Detail"].default_value = 5; K.new(geo.outputs["Position"], n2.inputs["Vector"]); mx = N.new("ShaderNodeMix"); mx.data_type = "RGBA"; mx.inputs[6].default_value = (*L(c), 1); mx.inputs[7].default_value = (*L(c2), 1); K.new(math_("SMOOTHSTEP" if 0 else "MULTIPLY", n2.outputs[0], .8), mx.inputs[0])
    d = N.new("ShaderNodeBsdfDiffuse"); K.new(mx.outputs[2], d.inputs[0]); g = N.new("ShaderNodeBsdfGlossy"); g.inputs["Roughness"].default_value = rough; K.new(b.outputs[0], g.inputs["Normal"]); fr = N.new("ShaderNodeFresnel"); fr.inputs[0].default_value = 1.33; K.new(b.outputs[0], fr.inputs["Normal"]); q = N.new("ShaderNodeMixShader"); K.new(math_("MULTIPLY", fr.outputs[0], gl * 1.8), q.inputs[0]); K.new(d.outputs[0], q.inputs[1]); K.new(g.outputs[0], q.inputs[2])
    K.new(hazed(N, K, math_, geo, q.outputs[0], 1), out.inputs[0]); a = np.linspace(0, TAU, 129)[:-1]; P = np.concatenate([np.stack([R * np.cos(a), np.full(128, y), R * np.sin(a)], 1) for R in r]); return mesh("water", P, [[i, (i + 1) % 128, 128 + (i + 1) % 128, 128 + i] for i in range(128)], mat=m, smooth=False)
def terrain(H, col, r=(9, 5200), nr=430, na=1500, mat=None):
    a = np.linspace(0, TAU, na, endpoint=False); R = r[0] * (r[1] / r[0]) ** np.linspace(0, 1, nr); A, RR = np.meshgrid(a, R); x, z = RR * np.cos(A), RR * np.sin(A); y = H(x, z); e = .6 + .004 * RR; gx, gz = (H(x + e, z) - H(x - e, z)) / (2 * e), (H(x, z + e) - H(x, z - e)) / (2 * e); sl = np.sqrt(gx ** 2 + gz ** 2); C = col(x, z, y, sl)
    i, j = np.meshgrid(np.arange(na), np.arange(nr - 1)); k = j * na + i; k1 = j * na + (i + 1) % na; F = np.stack([k, k + na, k1 + na, k1], -1).reshape(-1, 4)[:, ::-1]
    return mesh("terrain", np.stack([x, y, z], -1).reshape(-1, 3), F, C.reshape(-1, 3), mat or material("ground", .22, .5, .35))
def scatter(protos, H, n, r, ok=None, s=(.8, 1.3), seed=1, sy=(.85, 1.25), arc=None):
    g = np.random.default_rng(seed); a = g.uniform(*(arc or (-3.5, .36)), n); R = r[0] * (r[1] / r[0]) ** g.uniform(0, 1, n) ** .8; x, z = R * np.cos(a), R * np.sin(a); y = H(x, z); e = 1.; sl = np.hypot((H(x + e, z) - H(x - e, z)) / 2, (H(x, z + e) - H(x, z - e)) / 2); m = np.ones(n, bool) if ok is None else ok(x, z, y, sl)
    for i in np.nonzero(m)[0]: put(protos[g.integers(len(protos))], x[i], y[i] - .15, z[i], g.uniform(*s) * (1 + .25 * min(R[i] / 900, 1)), g.uniform(0, 7), g.uniform(*sy))

# ---- things
def pine(c="#1f5a40", c2="#5c9a4c", snow=0., seed=1, h=9.):
    g = np.random.default_rng(seed); parts = [(cyl(.22, .34, 1.8, 7), cylF(7), L("#4a3026"))]; n = 11
    for k in range(n):
        u = k / n; R = 2.1 * (1 - u) ** .85 + .12; y0 = 1.1 + (h - 1.4) * u; hh = 1.9 * (1 - .55 * u); m = 26; a = np.linspace(0, TAU, m, endpoint=False) + g.uniform(0, 1); jag = 1 + .22 * np.where(np.arange(m) % 2, 1, -1) + g.uniform(-.1, .1, m); P, C = [], []
        for v, rr, dy in ((0, 1., -.42), (1, .62, .22), (2, .06, 1.)): q = rr * R * (jag if v == 0 else 1 + .4 * (jag - 1)); P.append(np.stack([q * np.cos(a), y0 + hh * dy * np.ones(m), q * np.sin(a)], 1)); base = L(c) * (1 - .15 * v) + (L(c2) - L(c)) * (.75 if v == 0 else .1); C.append(np.broadcast_to(base * (1 - snow * (v != 0) * .0) + 0, (m, 3)) if not snow else mix(np.broadcast_to(base, (m, 3)), L("#f6f9ff"), np.full(m, snow * (1. if v else .55))))
        F = [[j + v * m, (j + 1) % m + v * m, (j + 1) % m + (v + 1) * m, j + (v + 1) * m] for v in (0, 1) for j in range(m)]; parts.append((np.concatenate(P), F, np.concatenate(C)))
    P, F, C = join(parts); return mesh("pine", P, F, C, TREE, False, False)
def cyl(r1, r0, h, n, y=0.): a = np.linspace(0, TAU, n, endpoint=False); return np.concatenate([np.stack([r * np.cos(a), np.full(n, yy), r * np.sin(a)], 1) for r, yy in ((r0, y), (r1, y + h))])
def cylF(n): return [[(j + 1) % n, j, j + n, (j + 1) % n + n] for j in range(n)] + [list(range(n, 2 * n))[::-1]]
def leafy(blobs, c="#3f8a34", c2="#a4cc4c", n=2600, size=.34, trunk=(.2, .36, 2.6), seed=1, tc="#5a3a2a"):
    """tree of real leaves: quads on the skin of some balls; light on top, dark below and inside"""
    g = np.random.default_rng(seed); W = np.array([b[3] ** 2 for b in blobs]); I = g.choice(len(blobs), n, p=W / W.sum()); d = g.normal(size=(n, 3)); d /= np.linalg.norm(d, axis=1)[:, None]; B = np.array(blobs)[I]; r = B[:, 3] * g.uniform(.72, 1.04, n); ctr = B[:, :3] + d * r[:, None] * [1, .82, 1]
    u = np.cross(d, g.normal(size=(n, 3))); u /= np.linalg.norm(u, axis=1)[:, None]; v = np.cross(d, u) + .35 * d; s = size * g.uniform(.7, 1.3, n)[:, None]; P = np.stack([ctr - u * s, ctr - v * s, ctr + u * s, ctr + v * s], 1).reshape(-1, 3); F = np.arange(4 * n).reshape(-1, 4).tolist(); top = np.array(blobs)[:, 1].max() + .8; bot = np.array(blobs)[:, 1].min() - 1.2; k = (ctr[:, 1] - bot) / (top - bot) * .75 + .3 * d[:, 1] * .5 + g.uniform(-.12, .16, n); C = np.repeat(mix(L(c), L(c2), k), 4, 0)
    P, F, C = join([(P, F, C), (cyl(trunk[0], trunk[1], trunk[2], 8, -.4), cylF(8), L(tc))]); return mesh("leafy", P, F, C, TREE, False, False)
OAK = [(0, 5.0, 0, 1.9), (1.7, 4.2, .4, 1.4), (-1.6, 4.3, -.3, 1.45), (.3, 4.1, -1.6, 1.35), (-.2, 4.0, 1.6, 1.35), (.4, 6.3, .2, 1.2)]
def palm(seed=1):
    g = np.random.default_rng(seed); parts = []; h = 7; bend = 1.6
    for k in range(9): u0, u1 = k / 9, (k + 1) / 9; p = cyl(.17 - .06 * u1, .2 - .06 * u0, h / 9, 7, h * u0); p[:, 0] += bend * np.repeat([u0, u1], 7) ** 2; parts.append((p, cylF(7), L("#8a6242") * (.8 + .3 * (k % 2))))
    for k in range(15):
        a = k * 2.4; up = 1 - k / 17; l = 3.1; n = 9; P, C = [], []
        for i in range(n + 1): u = i / n; x = l * u * (1 - .2 * u * (1 - up)); y = h + (1.5 * up + .2) * math.sin(u * 2) - 2.5 * u * u * (1.15 - up * .5); w = .52 * math.sin(math.pi * min(1, .08 + u * .95)) ** .8; P += [[bend + x * math.cos(a) - q * w * math.sin(a), y - abs(q) * w * .7, x * math.sin(a) + q * w * math.cos(a)] for q in (-1, 0, 1)]; C += [L("#2c7a34") * (1 - u) + L("#a0cc48") * u] * 3
        F = [[3 * i + q, 3 * i + q + 1, 3 * i + q + 4, 3 * i + q + 3] for i in range(n) for q in (0, 1)]; parts.append((np.array(P), F, np.array(C)))
    P, F, C = join(parts); return mesh("palm", P, F, C, TREE, False, False)
def rock(rad, h, seed=1, cols=("#7a7684", "#b8b0a8", "#5d8a42"), top=.0, strata=0., taper=.75, na=150, nh=90, flute=.22, moss=.35, lean=0., ell=1.):
    """standing rock: rad(ius) at the foot, h high. strata = ledges, taper = top width, flute = vertical cracks, moss 0..1 = green on what looks up"""
    a = np.linspace(0, TAU, na, endpoint=False); v = np.linspace(0, 1, nh); A, V = np.meshgrid(a, v); cx, cz = np.cos(A), np.sin(A); prof = 1 + (taper - 1) * V ** 1.3; prof = prof * np.sqrt(np.clip(1 - ((V - .86) / .14) ** 2 * (V > .86), 0, 1)) * .999 + .001
    f = 1 + flute * (ridge(cx * 2.2 + seed, cz * 2.2 + V * .5, seed) - .55) * 1.6 + .10 * fbm(cx * 6 + V * 3, cz * 6 + V * h / rad * 2, seed + 3)
    if strata: q = V * strata + .35 * fbm(cx * 2, cz * 2, seed + 8); fr = q - np.floor(q); f = f * (1 + .12 * ss(.0, .22, fr) - .10 * ss(.7, 1., fr) + .10 * (_h(np.floor(q), 0, seed) - .5))
    R = rad * prof * f; y = h * (V + .03 * fbm(cx * 3, cz * 3, seed + 5) * V); x, z = R * cx * ell + lean * h * V ** 2, R * cz; P = np.stack([x, y, z], -1)
    dv = np.gradient(P, axis=0); da = np.roll(P, -1, 1) - np.roll(P, 1, 1); nrm = np.cross(da, dv); nrm /= np.linalg.norm(nrm, axis=-1)[..., None] + 1e-9; upn = np.abs(nrm[..., 1]) * np.sign(1.0); k = .5 + .9 * fbm(cx * 4 + 7, V * 9 + cz * 4, seed + 11) + .8 * (f - 1)
    C = mix(L(cols[0]), L(cols[1]), k)
    if strata: C = C * (1 + .28 * (_h(np.floor(q), 3, seed) - .5))[..., None]; C = mix(C, L(cols[3]) if len(cols) > 3 else L(cols[0]), .7 * (_h(np.floor(q), 9, seed) > .72))
    if moss: C = mix(C, L(cols[2]) * (.8 + .5 * _h(np.floor(A * 30), np.floor(V * 60), 2))[..., None], ss(.45, .75, upn + .4 * fbm(cx * 5, V * 8, seed + 2)) * min(1, moss * 2.2) + (V > .9) * moss * 1.6)
    i, j = np.meshgrid(np.arange(na), np.arange(nh - 1)); q = j * na + i; q1 = j * na + (i + 1) % na; F = np.stack([q, q + na, q1 + na, q1], -1).reshape(-1, 4); return mesh("rock", P.reshape(-1, 3), F, C.reshape(-1, 3), ROCK, True, False)
def cloud(seed=1, n=26, wide=2.6):
    g = np.random.default_rng(seed); import bmesh; bm = bmesh.new()
    for k in range(n): x = g.normal() * wide * .55; z = g.normal() * .7; r = (.95 - .16 * abs(x)) * g.uniform(.55, 1.15); r = max(r, .3); from mathutils import Matrix; bmesh.ops.create_icosphere(bm, subdivisions=2, radius=r, matrix=Matrix.Translation((x, z, max(.0, g.uniform(.1, 1.25) * (1.2 - .28 * abs(x))))))
    m = bpy.data.meshes.new("cl"); bm.to_mesh(m); bm.free(); o = bpy.data.objects.new("cl", m); bpy.context.scene.collection.objects.link(o); md = o.modifiers.new("r", "REMESH"); md.mode = "VOXEL"; md.voxel_size = .07; m2 = o.modifiers.new("s", "SMOOTH"); m2.factor = .6; m2.iterations = 5; dg = bpy.context.evaluated_depsgraph_get(); e = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); bpy.data.objects.remove(o)
    P = np.empty(len(e.vertices) * 3, np.float32); e.vertices.foreach_get("co", P); P = P.reshape(-1, 3); N = np.empty(len(e.vertices) * 3, np.float32); e.vertex_normals.foreach_get("vector", N); N = N.reshape(-1, 3); q = np.abs(ns(P[:, 0] * 2.6 + P[:, 2], P[:, 1] * 2.6 + P[:, 2] * 1.7, seed)) + .15 * np.abs(ns(P[:, 0] * 5.5, P[:, 2] * 5.5 + P[:, 1] * 3, seed + 4)); P += N * ((q - .4) * .17)[:, None]; P[:, 2] = np.where(P[:, 2] < 0, P[:, 2] * .25, P[:, 2]); e.vertices.foreach_set("co", P.ravel()); e.update(); e.shade_smooth()
    a = e.color_attributes.new("Col", "FLOAT_COLOR", "POINT"); a.data.foreach_set("color", np.tile(np.float32([.74, .78, .86, 1]), len(P))); e.materials.clear(); e.materials.append(CLOUD); return e
def clouds(n=16, d=(1500, 4200), y=(420, 1300), s=(130, 330), seed=3, arc=None):
    g = np.random.default_rng(seed); M = [cloud(k + seed) for k in range(4)]
    for k in range(n): a = (k + g.uniform(-.3, .3)) / n * TAU if arc is None else g.uniform(*arc); R = g.uniform(*d); put(M[k % 4], R * math.cos(a), g.uniform(*y) * R / d[1] * 1.3, R * math.sin(a), g.uniform(*s) * R / d[1] * 1.5, g.uniform(-.5, .5) - a + math.pi / 2 if 0 else -a + math.pi / 2, g.uniform(.8, 1.1))
def box(w, h, d, c, x=0, y=0, z=0): P = np.array([[sx * w / 2 + x, sy * h + y, sz * d / 2 + z] for sy in (0, 1) for sx, sz in ((-1, -1), (1, -1), (1, 1), (-1, 1))], float); return P, [[0, 1, 2, 3], [7, 6, 5, 4], [1, 0, 4, 5], [2, 1, 5, 6], [3, 2, 6, 7], [0, 3, 7, 4]], L(c)
def gable(w, h, d, c, y, o=.3): P = np.array([[-w / 2 - o, y - .2, -d / 2 - o], [w / 2 + o, y - .2, -d / 2 - o], [w / 2 + o, y - .2, d / 2 + o], [-w / 2 - o, y - .2, d / 2 + o], [0, y + h, -d / 2 - o], [0, y + h, d / 2 + o]], float); return P, [[0, 3, 5, 4], [2, 1, 4, 5], [1, 0, 4], [3, 2, 5], [0, 1, 2, 3]], L(c)
def cone(r, h, c, x, y, z, n=12): a = np.linspace(0, TAU, n, endpoint=False); return np.concatenate([np.stack([x + r * np.cos(a), np.full(n, y), z + r * np.sin(a)], 1), [[x, y + h, z]]]), [[(j + 1) % n, j, n] for j in range(n)], L(c)
def tower(r, h, c, x, z, rf, y=0): p = cyl(r, r * 1.05, h, 12, y); p[:, 0] += x; p[:, 2] += z; t = cyl(r * 1.22, r * 1.15, h * .08, 12, y + h * .93); t[:, 0] += x; t[:, 2] += z; return [(p, cylF(12), L(c)), (t, cylF(12), L(c) * .9), cone(r * 1.35, r * 3.2, rf, x, y + h * 1.01, z)]
def cottage(wall="#f2e4c4", rf="#b4543a", w=6, d=8, h=3.6): return mesh("house", *join([box(w, h, d, wall), gable(w, 2.9, d, rf, h), box(.8, 2, .8, "#8a6a5a", w * .25, h + 1.2, d * .2), *[box(1, 1.2, .12, "#5a7a8a" if WIN is None else WIN, sx * w * .27, 1.3, s * (d / 2 + .02)) for s in (-1, 1) for sx in (-1, 1)], *[box(.12, 1.2, 1, "#5a7a8a" if WIN is None else WIN, s * (w / 2 + .02), 1.3, sz * d * .25) for s in (-1, 1) for sz in (-1, 1)]]), HOUSE, False, False)
def castle(wall="#d8ccc4", rf="#3f5c9c"): return mesh("castle", *join([box(34, 13, 5, wall, 0, -4, 14), box(34, 13, 5, wall, 0, -4, -14), box(5, 13, 32, wall, -16, -4, 0), box(5, 13, 32, wall, 16, -4, 0), *[box(1.6, 1.5, 1.2, wall, x, 9, z) for x in np.arange(-15, 16, 3.2) for z in (16, -16)], *[t for x in (-17, 17) for z in (-15, 15) for t in tower(4, 19, wall, x, z, rf, -4)], *tower(5.5, 34, wall, 0, -2, rf, -2), *tower(3.4, 26, wall, 7, 3, rf, -2), *tower(3, 23, wall, -7, 2, rf, -2), box(14, 16, 10, wall, 0, 0, 1), gable(14, 7, 10, rf, 16), *[box(1, 2, .3, "#3a3450" if WIN is None else WIN, x, y, 6.2) for x in (-4, 0, 4) for y in (6, 11)]]), HOUSE, False, False)
def lathe_mesh(P, C, n=48): # P = [(r, y)]
    a = np.linspace(0, TAU, n, endpoint=False); V = np.concatenate([np.stack([r * np.cos(a), np.full(n, y), r * np.sin(a)], 1) for r, y in P]); return V, [[k * n + j, k * n + n + j, k * n + n + (j + 1) % n, k * n + (j + 1) % n] for k in range(len(P) - 1) for j in range(n)], np.concatenate([np.broadcast_to(c, (n, 3)) for c in C])

# ---- light: sky colours at elevations 0, 12, 35, 70 degrees; sun azimuth (0 = -z, 90 = +x) and height in degrees
LIGHT = {
 "day": dict(sky=("#dff2fb", "#a9dcf6", "#4fa4e8", "#2b72cc"), sun=(-118, 40), sc="#fff0d4", se=4.4, amb=1.05, haze="#cbe6f4", glow="#fff4d8"),
 "morn": dict(sky=("#fff0cf", "#c9e8f2", "#62b2ea", "#3a80d0"), sun=(112, 27), sc="#ffe2b0", se=4.8, amb=1.0, haze="#eadfca", glow="#fff0c4"),
 "eve": dict(sky=("#ffd59a", "#ffa78e", "#a886c8", "#5a62b4"), sun=(-32, 11), sc="#ffb877", se=5.6, amb=.95, haze="#f6b79a", glow="#ffe6a8"),
 "night": dict(sky=("#6f86d4", "#4a5cb4", "#2c3a8c", "#1a2464"), sun=(35, 38), sc="#b4c8ff", se=1.5, amb=.8, haze="#5468b4", glow="#dfe8ff", stars=1),
 "storm": dict(sky=("#8a9ab0", "#66768e", "#46546c", "#323e54"), sun=(-110, 34), sc="#d4e0f4", se=1.3, amb=1.0, haze="#76869c", glow="#a4b4c8"),
}
WIN = None

# ---- places: each returns nothing, builds the world
def alps(l): # deep green valley, white peaks, lake on the right, village
    snow = l.get("snow", 0); far = lambda x, z: ss(330, 1500, np.hypot(x, z)); H = lambda x, z: .5 * fbm(x * .03, z * .03, 1) * ss(15, 60, np.hypot(x, z)) + 26 * ss(70, 420, np.hypot(x * .8, z)) * (fbm(x * .006, z * .006, 2) + .35) + far(x, z) * 1230 * ridge(x * .0009 + 5.3, z * .0009 + 1.2, 5) ** 1.25
    def col(x, z, y, sl): n = fbm(x * .02, z * .02, 4); g = mix(L("#3f8a2c"), L("#9ac048"), .5 + .7 * n); g = mix(g, L("#e6c860"), ss(.35, .6, fbm(x * .006, z * .006, 21)) * ss(60, 200, np.hypot(x, z)) * .5); r = mix(L("#5c6076"), L("#a8a2a8"), .5 + .8 * fbm(x * .01, z * .01 + y * .02, 6)); c = mix(g, r, ss(.62, 1.05, sl + .25 * n)); c = mix(c, L("#f8fbff"), ss(250, 400, y + 170 * n - 60 * np.clip(sl - 1.1, 0, 2)) * ss(2.6, 1.9, sl)); return mix(c, L("#eef4ff"), np.full(x.shape, snow * .96) * ss(1.5, .8, sl))
    terrain(H, col); T = [pine(snow=snow * .8, seed=k, c=c) for k, c in enumerate(["#1c5a3e", "#276848", "#174a3a"])]; scatter(T, H, 9500, (48, 1500), lambda x, z, y, s: (s < .95) & (y < 330) & (fbm(x * .007, z * .007, 9) > (-.02 if snow else .06)) & (np.hypot(x, z) > 60), (.8, 1.5))
    snow or scatter([leafy(OAK, seed=2)], H, 700, (45, 420), lambda x, z, y, s: (s < .5) & (fbm(x * .01, z * .01, 19) > .15), (.8, 1.3), 5); V = [cottage("#f6ead0", "#8a4a36" if not snow else "#eef4ff"), cottage("#e8d8b8", "#a85a3c" if not snow else "#f4f8ff", 5, 7)]; scatter(V, H, 60, (110, 300), lambda x, z, y, s: s < .3, (.9, 1.3), 8, (1, 1), arc=(-2.6, -1.7)); ch = mesh("church", *join([box(5, 6, 11, "#f8f0e0"), gable(5, 3.4, 11, "#8a4a36", 6), box(3.4, 14, 3.4, "#f8f0e0", 0, 0, 7), cone(2.7, 8, "#8a4a36", 0, 14, 7, 8)]), HOUSE, False, False); put(ch, -80, H(np.array([-80.]), np.array([-190.]))[0], -190, 1.5, .3); clouds(15)
def canyon(l): # red tables and towers, strata, river
    H = lambda x, z: .8 * fbm(x * .02, z * .02, 1) * ss(15, 70, np.hypot(x, z)) + 9 * ss(90, 600, np.hypot(x, z)) * (fbm(x * .005, z * .005, 2) + .2)
    terrain(H, lambda x, z, y, sl: mix(mix(L("#c8743c"), L("#f0b46c"), .5 + .8 * fbm(x * .03, z * .03, 4)), L("#a8522e"), ss(.1, .4, sl)))
    g = np.random.default_rng(5); C = [("#a8442a", "#e88a4c", "#c89a4a", "#f4c48a"), ("#b8502e", "#f09c5c", "#d0a050", "#8a3426")]
    for k in range(46):
        a = k / 46 * TAU + g.uniform(-.06, .06); R = [150, 330, 640, 1150, 1900][k % 5] * g.uniform(.85, 1.2); tall = g.uniform(.6, 1.2); big = k % 3; w, h = ((30, 85) if big else (95, 100)) if R < 400 else ((60, 190) if big == 1 else (240, 230)); x, z = R * math.cos(a), R * math.sin(a)
        if R < 260 and abs(math.sin(a) + 1) < .12: continue
        put(rock(w, h * tall, k + 1, C[k % 2], strata=g.integers(7, 12), taper=.86 if not big else .62, moss=0, flute=.3, ell=g.uniform(.8, 1.7), na=190, nh=110), x, -3, z, 1, g.uniform(0, 6)); put(rock(w * 1.7, h * .26, k + 60, C[k % 2], taper=.45, moss=0, flute=.2, na=110, nh=40), x, -4, z)
    B = [rock(1.6, 1.7, k, C[0], taper=.7, moss=0, na=40, nh=24) for k in range(3)]; scatter(B, H, 900, (26, 420), None, (.4, 2.2), 4); bush = leafy([(0, .5, 0, .8), (.6, .4, .2, .6), (-.6, .4, 0, .6)], "#6a7a3a", "#b8b45a", 420, .14, (.05, .08, .4), 3); scatter([bush], H, 2600, (24, 600), None, (.6, 1.5), 6); clouds(9, seed=9)
def jungle(l): # green towers in the mist, waterfalls, layers of trees
    H = lambda x, z: .6 * fbm(x * .04, z * .04, 1) * ss(12, 40, np.hypot(x, z)) + 70 * ss(60, 700, np.hypot(x, z)) * (fbm(x * .004, z * .004, 2) + .45)
    terrain(H, lambda x, z, y, sl: mix(L("#2c6a2a"), L("#7fb43c"), .5 + .8 * fbm(x * .03, z * .03, 4))); g = np.random.default_rng(11); C = ("#5a6058", "#a8a48c", "#3f8a34")
    for k in range(34): a = k / 34 * TAU + g.uniform(-.07, .07); R = [210, 380, 700, 1200][k % 4] * g.uniform(.85, 1.2); w = R * g.uniform(.10, .16); put(rock(w, w * g.uniform(2.6, 4.2), k + 1, C, taper=g.uniform(.6, .85), moss=.62, flute=.28, ell=g.uniform(.8, 1.4), na=200, nh=120), R * math.cos(a), -4, R * math.sin(a), 1, g.uniform(0, 6))
    T = [leafy(OAK, a, b, 2200, .42, (.25, .4, 4), k) for k, (a, b) in enumerate([("#1f6a30", "#6ab43c"), ("#2a7a2c", "#a0cc44"), ("#1a5a38", "#4aa04a")])] ; op = lambda x, z: (np.abs(np.arctan2(x + .18 * z, -z) + .1) > .52) | (np.hypot(x, z) > 190); scatter(T, H, 6500, (62, 900), lambda x, z, y, s: (s < 1.4) & op(x, z), (.8, 1.7), 3); scatter([palm(1), palm(2)], H, 420, (48, 240), lambda x, z, y, s: op(x, z), (.9, 1.6), 7); fern = leafy([(0, .5, 0, 1.0), (.9, .4, .3, .7), (-.8, .4, -.2, .7)], "#1f6a2c", "#8cc84a", 500, .3, (.04, .06, .3), 3); scatter([fern], H, 2600, (26, 240), None, (.6, 1.7), 9)
    for a, R, h in ((-1.75, 330, 120), (-1.2, 520, 170), (2.4, 420, 130)): x, z = R * math.cos(a), R * math.sin(a); P = np.array([[x - 7, -2, z], [x + 7, -2, z], [x + 5, h, z - 8], [x - 5, h, z - 8]], float); mesh("fall", P, [[0, 1, 2, 3]], np.tile(L("#f4fcff"), (4, 1)), GLOWM); put(rock(50, h * 1.08, 90, C, moss=.6, taper=.8), x, -4, z - 46)
    clouds(8, y=(300, 700), seed=5)
def tropic(l): # sea, green islands, a volcano behind
    water("#0f8fae", "#3fd0c8", y=-.35, bump=.10, scale=.5); g = np.random.default_rng(3); C = ("#6a6a66", "#c0b498", "#3f9a3a")
    def cone_h(x, z, cx, cz, r, h): d = np.hypot(x - cx, z - cz); a = np.arctan2(z - cz, x - cx); return h * np.clip(1 - d / r, 0, 1) ** 1.45 * (1 + .10 * np.sin(a * 13 + 3 * fbm(x * .004, z * .004, 3))) - h * .30 * ss(r * .17, r * .06, d)
    V = l.get("volcano", (350, -1500)); ISL = [(V[0], V[1], 900, 760)] if V else []
    for k in range(9): a = g.uniform(0, TAU); R = g.uniform(500, 2200); ISL.append((R * math.cos(a), R * math.sin(a), g.uniform(110, 260), g.uniform(30, 100)))
    for i, (cx, cz, r, h) in enumerate(ISL):
        n = 260; u = np.linspace(-1, 1, n); X, Z = np.meshgrid(cx + u * r * 1.08, cz + u * r * 1.08); f = 1 + .22 * fbm(X * 2.6 / r, Z * 2.6 / r, i); d = np.hypot(X - cx, Z - cz) * f; y = (cone_h(cx + (X - cx) * f, cz + (Z - cz) * f, cx, cz, r, h) if i == 0 and V else h * ss(1, .2, d / r) * (.7 + .6 * ridge(X * 3 / r, Z * 3 / r, i))) + 7 * ss(1.0, .93, d / r) - 5 + 3 * fbm(X * .05, Z * .05, i); green = mix(L("#2a7a30"), L("#86bc3c"), .5 + .8 * fbm(X * .02, Z * .02, 5)); c = mix(L("#f4dca4"), green, ss(4, 9, y)); c = mix(c, mix(L("#5a4648"), L("#9a7868"), .5 + fbm(X * .012, y * .03, 7)), ss(.42, .75, y / h + .15 * fbm(X * .008, Z * .008, 8)) if i == 0 and V else np.zeros_like(y)); q = np.arange((n - 1) * n).reshape(n - 1, n)[:, :-1].ravel(); mesh("isl", np.stack([X, y, Z], -1).reshape(-1, 3), np.stack([q, q + n, q + n + 1, q + 1], 1), c.reshape(-1, 3), GROUND)
        T = [leafy(OAK, "#1f6a30", "#7abc3c", 900, .6, (.25, .4, 3), k) for k in range(2)] if i == 0 else T
        m = 420 if i == 0 and V else 90
        for _ in range(m): a = g.uniform(0, TAU); rr = r * math.sqrt(g.uniform(.05, .72)); jx, jz = int((rr * math.cos(a) / r / 1.08 + 1) / 2 * (n - 1)), int((rr * math.sin(a) / r / 1.08 + 1) / 2 * (n - 1)); yy = y[jz, jx]; yy > 5 and yy < h * .55 + 14 and put(T[_ % 2], X[jz, jx], yy - 1, Z[jz, jx], g.uniform(1.4, 2.6), a)
    for k in range(7): a = g.uniform(0, TAU); R = g.uniform(260, 1100); w = R * g.uniform(.03, .06); put(rock(w, w * g.uniform(1.8, 3), k + 1, C, moss=.6, taper=.8, flute=.3), R * math.cos(a), -5, R * math.sin(a), 1, a)
    clouds(16, y=(300, 1000), seed=4)
def dunes(l): # sand sea with sharp crests, rocks, oasis, small pyramids
    def H(x, z): d = np.hypot(x, z); q = z * .9 + x * .35 + 46 * fbm(x * .006, z * .006, 3); w = (q / 135) % 1; s = np.where(w < .72, w / .72, (1 - w) / .28); return ss(40, 210, d) * (30 * s ** 1.2 * (1 + .8 * fbm(x * .004, z * .004, 5)) + 120 * ss(260, 1500, d) * (fbm(x * .0022, z * .0022, 6) + .25)) + .25 * fbm(x * .06, z * .06, 1)
    terrain(H, lambda x, z, y, sl: mix(mix(L("#d9964a"), L("#f8d088"), .45 + .02 * y + .35 * fbm(x * .015, z * .015, 4)), L("#c87a3c"), ss(.3, .6, sl) * .5), nr=520, na=1900)
    p = lambda s: mesh("pyr", *join([(np.array([[-1, 0, -1], [1, 0, -1], [1, 0, 1], [-1, 0, 1], [0, 1.25, 0]], float) * s, [[1, 0, 4], [2, 1, 4], [3, 2, 4], [0, 3, 4]], L("#e8b870"))]), PYR, False, False)
    for x, z, s in l.get("pyr", ((-250, -620, 135), (-20, -820, 105), (190, -760, 60))): put(p(s), x, H(np.array([x * 1.]), np.array([z * 1.]))[0] - 14, z, 1, .5)
    g = np.random.default_rng(5); C = ("#a85a34", "#e89a5c", "#c89a4a", "#f4c48a")
    for k in range(14): a = k / 14 * TAU + g.uniform(-.1, .1); R = g.uniform(1300, 2600); put(rock(R * .09, R * .055 * g.uniform(.7, 1.6), k + 1, C, strata=7, taper=.8, moss=0, flute=.3, ell=1.6), R * math.cos(a), -6, R * math.sin(a), 1, a)
    scatter([palm(1), palm(2)], lambda x, z: H(x, z), 60, (90, 150), None, (.8, 1.5), 3, arc=(-1.2, -.75)); clouds(7, seed=12)
def skylands(l): # islands in the air over a sea of clouds
    g = np.random.default_rng(8); C = ("#7a6a78", "#c4ac9c", "#4f9a3a"); T = [leafy(OAK, "#2f7a34", "#a4d04c", 1200, .5, (.22, .36, 2.6), k) for k in range(2)] + [pine(seed=4)]; V = [cottage(), cottage("#e8d4c0", "#4f6ca8")]
    for k in range(26):
        a = k * 2.399; R = [150, 260, 420, 700, 1100][k % 5] * g.uniform(.85, 1.2); s = R * g.uniform(.09, .17); y = R * g.uniform(-.10, .36); x, z = R * math.cos(a), R * math.sin(a); n = 60; A = np.linspace(0, TAU, n, endpoint=False); w = 1 + .22 * fbm(np.cos(A) * 1.6 + k, np.sin(A) * 1.6, k); top = np.stack([s * w * np.cos(A), np.zeros(n), s * w * np.sin(A)], 1); rings, cols = [np.concatenate([top * [f, 1, f] + [0, s * .10 * (1 - f * f) + .3 * 0, 0]]) for f in (.02, .5, .85, 1)], [mix(L("#4f9a34"), L("#a8cc4c"), np.random.default_rng(j).uniform(0, 1, n)) for j in range(4)]
        for j in range(1, 15): u = j / 14; f = (1 - u) ** .62 * (1 + .30 * (ridge(np.cos(A) * 2.5 + k, np.sin(A) * 2.5 + u, k) - .5)) + .01; rings.append(np.stack([s * w * f * np.cos(A), np.full(n, -s * 1.5 * u ** 1.15), s * w * f * np.sin(A)], 1)); cols.append(mix(L(C[0]), L(C[1]), .5 + .9 * fbm(np.cos(A) * 3, u * 7 + np.sin(A) * 3, k)))
        F = [[q * n + j, q * n + (j + 1) % n, (q + 1) * n + (j + 1) % n, (q + 1) * n + j] for q in range(len(rings) - 1) for j in range(n)]; mesh("sky", np.concatenate(rings) + [x, y, z], F, np.concatenate(cols), ROCK)
        for q in range(16): b, rr = g.uniform(0, TAU), s * math.sqrt(g.uniform(.05, .62)); put(T[q % 3], x + rr * math.cos(b), y + s * .08 * (1 - (rr / s) ** 2), z + rr * math.sin(b), s * g.uniform(.035, .06), b)
        for q in range(2 if s > 22 else 0): b = g.uniform(0, TAU); put(V[q % 2], x + s * .35 * math.cos(b), y + s * .07, z + s * .35 * math.sin(b), s * .035, b)
        if k % 4 == 1: P = np.array([[x + s * .86, y, z + s * .2], [x + s * .94, y, z + s * .1], [x + s * .96, y - s * 1.7, z + s * .1], [x + s * .84, y - s * 1.7, z + s * .2]]); mesh("fall", P, [[0, 1, 2, 3]], np.tile(L("#f0faff"), (4, 1)), GLOWM)
    M = [cloud(k + 40, 30, 3.4) for k in range(4)]
    for k in range(150): a = g.uniform(0, TAU); R = 180 * 16 ** g.uniform(0, 1); put(M[k % 4], R * math.cos(a), -R * .13 - 26 + g.uniform(-10, 10), R * math.sin(a), R * g.uniform(.09, .15), g.uniform(0, 6), .55)
    clouds(14, y=(300, 1300), seed=6)
def coast(l): # white and ochre town on the cliffs over the sea
    water("#0e6fa8", "#2fb0c8", y=-7, bump=.10, scale=.4); H0 = lambda x, z: 165 * ss(-40, 330, -x * .86 - z * .30 - 62 + 40 * fbm(x * .006, z * .006, 2)) * (.75 + .5 * ridge(x * .003, z * .003, 4)); H = lambda x, z: np.where(np.hypot(x, z) < 1e9, H0(x, z) + 460 * ss(700, 2300, -z * .75 - x * .42) * ridge(x * .0011 + 2, z * .0011, 7) - 12 + 11.6 * ss(75, 45, np.hypot(x, z)), 0)
    terrain(H, lambda x, z, y, sl: mix(mix(L("#5a8a3c"), L("#b4b858"), .5 + .8 * fbm(x * .02, z * .02, 4)), mix(L("#8a7468"), L("#dcc0a0"), .5 + fbm(x * .02, y * .05, 6)), ss(.55, .95, sl)))
    g = np.random.default_rng(4); W, R_ = ["#fdf2dc", "#f8c890", "#f0a888", "#fbe0a8", "#e88c78", "#f4d4c0"], "#c8623c"; M = [mesh("casa", *join([box(w, h, d, c), gable(w, 1.6, d, R_, h, .25), *[box(.9, 1.3, .1, "#3f6a78", x, y, d / 2 + .03) for x in np.arange(-w / 2 + 1.3, w / 2 - .8, 2) for y in np.arange(1.2, h - 1.5, 2.8)]]), HOUSE, False, False) for w, h, d, c in [(7, 9, 7, W[0]), (6, 12, 7, W[1]), (8, 8, 7, W[2]), (6, 10, 6, W[3]), (7, 13, 7, W[4]), (9, 7, 7, W[5])]]
    x, z = g.uniform(-460, 200, 5200), g.uniform(-560, 60, 5200); y = H(x, z); used = []
    for i in range(5200):
        if 2 < y[i] < 135 and fbm(x[i] * .008, z[i] * .008, 14) > -.12 and math.hypot(x[i], z[i]) > 85 and all((x[i] - a) ** 2 + (z[i] - b) ** 2 > 62 for a, b in used): used.append((x[i], z[i])); put(M[g.integers(6)], x[i], y[i] - 3.5, z[i], g.uniform(.85, 1.15), g.uniform(-.35, .35))
    d = mesh("duomo", *join([box(16, 13, 26, "#fbeccc"), gable(16, 6, 26, R_, 13), lathe_mesh([(7, 14), (7, 20), (6.6, 23), (5, 27), (2.6, 29.6), (.1, 30.4)], [L("#fbeccc"), L("#fbeccc"), *[L("#4f9a90")] * 4]), box(6, 34, 6, "#f8e4c0", 12, 0, 9), cone(4.6, 7, "#c8623c", 12, 34, 9, 4)]), HOUSE, False, False); put(d, -95, H(np.array([-95.]), np.array([-170.]))[0] - 2, -170, 1.15, .45)
    cy = leafy([(0, 1.6 + .8 * k, 0, 1.05 - .095 * k) for k in range(10)], "#1f4a34", "#4f8a4a", 1500, .3, (.12, .2, 1.4), 3); scatter([cy, leafy(OAK, "#4a7a3c", "#a8b45c", 1200, .4, seed=5)], H, 900, (60, 700), lambda x, z, y, s: (y > 2) & (s < .9), (.9, 1.6), 5)
    for k in range(18): a = g.uniform(-1.75, -.1); R = g.uniform(110, 700); put(mesh("boat", *join([(np.array([[-3, 0, -1], [3, 0, -1], [4.4, 1.3, 0], [3, 0, 1], [-3, 0, 1], [-3.2, 1.4, -1.4], [3.2, 1.4, -1.4], [3.2, 1.4, 1.4], [-3.2, 1.4, 1.4]], float), [[0, 1, 6, 5], [1, 2, 6], [2, 3, 7], [3, 4, 8, 7], [4, 0, 5, 8], [5, 6, 2, 7, 8]], L("#f8f4ec")), (np.array([[-.2, 1.6, 0], [3.2, 1.6, 0], [-.2, 10, 0], [-3, 1.8, 0]], float), [[0, 1, 2], [0, 2, 3]], L("#ffffff"))]), HOUSE, False, False), R * math.cos(a), -7, R * math.sin(a), 1.3, g.uniform(0, 6))
    clouds(12, seed=8)
def cliffs(l): # rocky coast, black stacks, rough sea
    water("#16384e", "#3a6a7c", rough=.2, bump=.55, scale=.18, y=-9, gl=.5); C = ("#3a3c4c", "#7c7c88", "#4a6a4a"); g = np.random.default_rng(6); H = lambda x, z: -16 + 78 * ss(20, 170, z - 40 + 50 * fbm(x * .008, z * .008, 3)) * (.7 + .5 * ridge(x * .004, z * .004, 2)); terrain(H, lambda x, z, y, sl: mix(mix(L("#3c6a44"), L("#7a9a5a"), .5 + fbm(x * .03, z * .03, 4)), mix(L("#3a3c4c"), L("#80808c"), .5 + fbm(x * .03, y * .06, 5)), ss(.5, .9, sl)))
    for k in range(24): a = g.uniform(-3.3, .2); R = 130 * 14 ** g.uniform(0, 1); w = R * g.uniform(.05, .10); put(rock(w, w * g.uniform(1.2, 2.8), k + 1, C, taper=.6, moss=.25, flute=.34, lean=g.uniform(-.1, .1)), R * math.cos(a), -12, R * math.sin(a), 1, a)
    clouds(26, y=(260, 900), s=(200, 420), seed=5)
def hills(l): # soft farm hills, fields in stripes, castle, village
    H = lambda x, z: .5 * fbm(x * .03, z * .03, 1) * ss(15, 60, np.hypot(x, z)) + ss(50, 330, np.hypot(x, z)) * (40 + 74 * fbm(x * .0052, z * .0052, 2)) + 1250 * ss(1000, 3000, np.hypot(x, z)) * ridge(x * .0008 + 1.3, z * .0008, 6, 5) ** 1.2
    def col(x, z, y, sl):
        i, j = np.floor((x + 26 * fbm(x * .006, z * .006, 31)) / 92), np.floor((z + 26 * fbm(x * .006, z * .006, 32)) / 74); q = _h(i, j, 5); P = np.array([L(c) for c in ["#5f9e34", "#8fbe44", "#e6c452", "#4a8a34", "#b8c850", "#c89a5a"]]); c = P[(q * 5.99).astype(int)]; s = np.sin((np.where(_h(i, j, 8) > .5, x, z)) * 1.15); c = c * (1 + .10 * s * (np.hypot(x, z) < 700))[..., None]; ex = np.abs(((x + 26 * fbm(x * .006, z * .006, 31)) / 92) % 1 - .5) > .476; ez = np.abs(((z + 26 * fbm(x * .006, z * .006, 32)) / 74) % 1 - .5) > .472; c = mix(c, L("#2f6a2c"), (ex | ez) * .85); g = mix(L("#4f9a30"), L("#9ac44a"), .5 + .7 * fbm(x * .02, z * .02, 4)); c = mix(g, c, ss(70, 130, np.hypot(x, z))); c = mix(c, mix(L("#5c6480"), L("#a4a0b0"), .5 + .8 * fbm(x * .008, z * .008 + y * .01, 6)), ss(.5, .9, sl) * ss(900, 1500, np.hypot(x, z))); return mix(c, L("#f8fbff"), ss(560, 760, y + 120 * n_(x, z)))
    terrain(H, col, nr=520, na=1900); T = [leafy(OAK, a, b, 1500, .42, seed=k) for k, (a, b) in enumerate([("#2f7a30", "#94c444"), ("#3f8a34", "#b4cc50"), ("#2a6a3a", "#70a848")])]; scatter(T, H, 5200, (55, 1300), lambda x, z, y, s: (fbm(x * .008, z * .008, 9) > .22) | (rng.uniform(0, 1, x.shape) < .06), (.8, 1.5)); cy = leafy([(0, 1.6 + .85 * k, 0, 1.1 - .095 * k) for k in range(11)], "#1f4a34", "#4f8a4a", 1500, .3, (.12, .2, 1.4), 3); scatter([cy], H, 260, (60, 500), None, (.9, 1.5), 12)
    V = [cottage(), cottage("#e8d4b0", "#a84a34", 7, 6), cottage("#fff4dc", "#8a5a48", 5, 9)]; scatter(V, H, 90, (100, 260), lambda x, z, y, s: s < .5, (.9, 1.4), 8, (1, 1), arc=(-1.35, -.65)); x, z = l.get("castle", (-95, -300)); put(rock(46, 62, 4, ("#7a7480", "#b8aea4", "#5a9a3c"), taper=.72, moss=.5), x, H(np.array([x * 1.]), np.array([z * 1.]))[0] - 14, z); put(castle(), x, H(np.array([x * 1.]), np.array([z * 1.]))[0] + 44, z, 1.25, .3); clouds(16, seed=2)
def peaks(l): alps({**l, "snow": 1})

PLACES = {
 "hills": (hills, "day", {}, dict(d=1900, h=700)), "hills_n": (hills, "night", {"win": 1}, dict(d=1500, h=600)), "hills_e": (hills, "eve", {}, dict(d=1300, h=500)),
 "alps": (alps, "day", {}, dict(d=3600, h=900)), "alps_e": (alps, "eve", {}, dict(d=2600, h=900)),
 "canyon": (canyon, "day", {}, dict(d=2300, h=800)), "canyon_e": (canyon, "eve", {}, dict(d=1700, h=700)),
 "jungle": (jungle, "day", {}, dict(d=760, h=170, c="#dcf0d4")), "tropic": (tropic, "day", {}, dict(d=4200, h=900)), "tropic_e": (tropic, "eve", {}, dict(d=3200, h=900)),
 "dunes": (dunes, "morn", {}, dict(d=2300, h=500)), "dunes_e": (dunes, "eve", {}, dict(d=1800, h=500)),
 "skylands": (skylands, "morn", {}, dict(d=1500, h=9000, min=.6)), "coast": (coast, "day", {}, dict(d=3000, h=900)), "coast_e": (coast, "eve", {}, dict(d=2200, h=800)),
 "cliffs": (cliffs, "storm", {}, dict(d=900, h=500)), "cliffs_n": (cliffs, "night", {}, dict(d=1100, h=600)), "peaks": (peaks, "day", {}, dict(d=2600, h=700)), "peaks_n": (peaks, "night", {"win": 1}, dict(d=2000, h=700)),
}
def build(name, W=3200, spp=8):
    global TREE, ROCK, GROUND, CLOUD, HOUSE, GLOWM, PYR, WIN; f, lk, o, hz = PLACES[name]; l = LIGHT[lk]; bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; HAZE.clear(); HAZE.update(dict(c=l["haze"], min=.35)); HAZE.update(hz); WIN = "#ffcf6a" if o.get("win") else None
    TREE = material("tree", .12, 0, .6, var=.22, trans=.28); ROCK = material("rock", .3, .6, .22); GROUND = material("gr", .22, .5, .35); CLOUD = material("cloud", 0, 0, emis={"night": .05, "storm": .06, "eve": .20}.get(lk, .27), trans=.3, haze=.22); HOUSE = material("house", .08, 0, var=.06, emis=.0); GLOWM = material("fall", .3, 0, .3, emis=.5); PYR = material("pyr", .3, .4, .3)
    f({**l, **o}); H = round(W * (LAT1 - LAT0) / 2 / LON)
    az, el = math.radians(l["sun"][0]), math.radians(l["sun"][1]); d = np.array([math.sin(az) * math.cos(el), math.cos(az) * math.cos(el), math.sin(el)]) # Blender axes: x, y = -z of the film, z up
    su = bpy.data.lights.new("sun", "SUN"); su.energy = l["se"]; su.angle = .03; su.color = tuple(L(l["sc"])); so = bpy.data.objects.new("sun", su); from mathutils import Vector; so.rotation_euler = Vector(d).to_track_quat("Z", "Y").to_euler(); sc.collection.objects.link(so)
    w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; N, K = w.node_tree.nodes, w.node_tree.links; tc = N.new("ShaderNodeTexCoord"); sp = N.new("ShaderNodeSeparateXYZ"); K.new(tc.outputs["Generated"], sp.inputs[0]); cr = N.new("ShaderNodeValToRGB"); K.new(sp.outputs[2], cr.inputs[0]); E = cr.color_ramp.elements; [E.new(p) for p in (.2, .57)]; [setattr(e, "color", (*L(c), 1)) for e, c in zip(E, l["sky"])]; bg = N["Background"]; K.new(cr.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = l["amb"]
    cam = bpy.data.cameras.new("c"); cam.type = "PANO"; [setattr(t, k, v) for t in ([cam] if hasattr(cam, "panorama_type") else [cam.cycles]) for k, v in dict(panorama_type="EQUIRECTANGULAR", latitude_min=math.radians(LAT0), latitude_max=math.radians(LAT1), longitude_min=-math.radians(LON), longitude_max=math.radians(LON)).items()]; cam.clip_end = 20000; co = bpy.data.objects.new("c", cam); co.location = (0, 0, 2.2); co.rotation_euler = (math.pi / 2, 0, 0); sc.collection.objects.link(co); sc.camera = co
    r = sc.render; r.engine = "CYCLES"; r.resolution_x, r.resolution_y, r.resolution_percentage = W, H, 100; r.film_transparent = True; sc.view_settings.view_transform = "Standard"; c = sc.cycles; c.samples = spp; c.use_adaptive_sampling = True; c.adaptive_threshold = .06; c.use_denoising = True; c.max_bounces = 3; c.diffuse_bounces = 2; c.glossy_bounces = 2; c.transparent_max_bounces = 4; c.sample_clamp_indirect = 3; r.threads_mode = "AUTO"; r.use_persistent_data = False
    out = f"/tmp/sc_{name}.png"; r.image_settings.file_format = "PNG"; r.image_settings.color_mode = "RGBA"; r.filepath = out; bpy.ops.render.render(write_still=True)
    from scipy.ndimage import median_filter; im = np.array(Image.open(out)).astype(np.float32) / 255; a_ = median_filter(im[..., 3], 3); im[..., 3] = np.where(np.abs(a_ - im[..., 3]) > .25, a_, im[..., 3]); h, W2 = im.shape[:2]; lat = np.radians(np.linspace(LAT1, LAT0, h))[:, None]; lon = np.linspace(-math.radians(LON), math.radians(LON), W2)[None]; k = np.clip(np.sin(lat), 0, 1); S = np.stack([np.interp(k, [0, .2, .57, .94], [hx(c)[i] for c in l["sky"]]) for i in range(3)], -1) * np.ones((1, W2, 1)); dot = np.cos(lat) * np.sin(lon) * d[0] + np.cos(lat) * np.cos(lon) * d[1] + np.sin(lat) * d[2]; g = np.clip(dot, 0, 1); G = hx(l["glow"])
    if not l.get("stars"): q = .55 * g ** 6 + .35 * g ** 60; q = (q * (.35 if lk == "storm" else 1))[..., None]; S = S + (G - S) * np.clip(q, 0, .92); disc = ss(.9990, .9994, g)[..., None] * (lk != "storm"); S = S + (np.array([1, .99, .92]) - S) * disc
    else: rr = np.random.default_rng(3); n = 2600; sy, sx = (rr.uniform(0, 1, n) ** 1.2 * h * .82).astype(int), rr.integers(0, W2, n); br = rr.uniform(.25, 1, n) ** 2; [S.__setitem__((slice(max(0, y - z), y + z + 1), slice(max(0, x - z), x + z + 1)), np.maximum(S[max(0, y - z):y + z + 1, max(0, x - z):x + z + 1], .35 + .65 * b)) for y, x, b, z in zip(sy, sx, br, (br > .7).astype(int) * (W2 // 4096))]; S = S + (G - S) * (.34 * g ** 40 + .16 * g ** 6)[..., None]; disc = ss(.9984, .9988, g)[..., None]; S = S + (np.array([1, .98, .90]) * (1 - .1 * (np.sin(lon * 90) * np.sin(lat * 110))[..., None]) - S) * disc
    im = im[..., :3] * im[..., 3:] + S * (1 - im[..., 3:]) if False else im[..., :3] * im[..., 3:] + S * (1 - im[..., 3:]); Image.fromarray((np.clip(im, 0, 1) * 255 + .5).astype(np.uint8)).save(f"{HERE}/tex/sc_{name}.jpg", quality=86); os.remove(out)
if __name__ == "__main__": build(sys.argv[1], int((sys.argv[2:3] or [3200])[0]), int((sys.argv[3:4] or [8])[0])); print("OK", sys.argv[1])
