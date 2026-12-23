"""Mesh writer for the city: quads and boxes sorted by material, soft shadow (ambient occlusion) baked per vertex by Blender/Cycles, saved as one small binary.
Axes are the film's: x right, y up, z towards the viewer. Colours tint the texture. Format: JSON header length (u32), header, then per material float32 pos, float32 uv, int8 normal(4), uint8 colour(4), uint32 index."""
import numpy as np, json, struct, math
def srgb(h): return np.array([int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)])
class Geo:
    def __init__(s): s.m = {}; s.T = [np.eye(4)]
    def push(s, x=0, y=0, z=0, ry=0, k=1): c, n = math.cos(ry), math.sin(ry); s.T.append(s.T[-1] @ np.array([[c * k, 0, n * k, x], [0, k, 0, y], [-n * k, 0, c * k, z], [0, 0, 0, 1.]]))
    def pop(s): s.T.pop()
    def poly(s, mat, P, col, uv=None, tile=2.0, nv=(1, 1), ctr=None, axis=None):
        """quad a,b,c,d (counter-clockwise from outside) cut in nv cells, uv in metres / tile"""
        P = np.asarray(P, float); col = srgb(col) if isinstance(col, str) else np.asarray(col); M = s.m.setdefault(mat, dict(p=[], u=[], n=[], c=[], i=[], k=0)); u = P[1] - P[0]; v = P[-1] - P[0]; N = np.cross(u, v); L = np.linalg.norm(N); N = N / L if L else np.array([0, 1, 0.]); W, H = np.linalg.norm(u), np.linalg.norm(v)
        a, b = nv; U, V = np.meshgrid(np.linspace(0, 1, a + 1), np.linspace(0, 1, b + 1)); U, V = U.ravel()[:, None], V.ravel()[:, None]; Q = P[0] * (1 - U) * (1 - V) + P[1] * U * (1 - V) + P[2] * U * V + P[3] * (1 - U) * V; T = s.T[-1]; Q = Q @ T[:3, :3].T + T[:3, 3]; N = T[:3, :3] @ N; N /= np.linalg.norm(N)
        if uv is None:
            ax = np.abs(N); g = Q[:, [0, 2]] if ax[1] > .7 else Q[:, [2, 1]] if ax[0] > ax[2] else Q[:, [0, 1]]; uv = g / tile
        else: uv = np.array([[uv[0] + (uv[2] - uv[0]) * x, uv[1] + (uv[3] - uv[1]) * y] for x, y in zip(U[:, 0], V[:, 0])])
        if axis is not None: a0, d0 = (T[:3, :3] @ axis[0] + T[:3, 3]), T[:3, :3] @ axis[1]; d0 = d0 / np.linalg.norm(d0); w = Q - a0; w = w - (w @ d0)[:, None] * d0; NN = w / np.maximum(np.linalg.norm(w, axis=1), 1e-9)[:, None]
        idx = [(j * (a + 1) + i, j * (a + 1) + i + 1, (j + 1) * (a + 1) + i + 1, (j + 1) * (a + 1) + i) for j in range(b) for i in range(a)]; k = M["k"]; M["p"].append(Q); M["u"].append(uv); M["n"].append(np.repeat(N[None], len(Q), 0) if ctr is None else (lambda d: d / np.linalg.norm(d, axis=1)[:, None])(Q - (T[:3, :3] @ np.array(ctr, float) + T[:3, 3]))); M["c"].append(np.repeat(col[None], len(Q), 0)); M["i"].append(np.array(idx) + k); M["k"] += len(Q)
        if axis is not None: M["n"][-1] = NN
    def box(s, mat, x, y, z, w, h, d, col, tile=2.0, skip="", top=None, uv=None):
        """centre x, z; bottom y. skip faces with letters: b(ottom) t(op) f(ront +z) k(back) l r"""
        a, b, c, e, f, g = x - w / 2, x + w / 2, y, y + h, z - d / 2, z + d / 2; F = dict(f=[(a, c, g), (b, c, g), (b, e, g), (a, e, g)], k=[(b, c, f), (a, c, f), (a, e, f), (b, e, f)], r=[(b, c, g), (b, c, f), (b, e, f), (b, e, g)], l=[(a, c, f), (a, c, g), (a, e, g), (a, e, f)], t=[(a, e, g), (b, e, g), (b, e, f), (a, e, f)], b=[(a, c, f), (b, c, f), (b, c, g), (a, c, g)])
        for q, P in F.items():
            if q not in skip: s.poly(mat, P, top if top and q == "t" else col, tile=tile, uv=uv)
    def cyl(s, mat, a, b, r, col, r2=None, n=10, cap=True, tile=1.0):
        a, b = np.array(a, float), np.array(b, float); r2 = r if r2 is None else r2; d = b - a; L = np.linalg.norm(d); d /= L; e = np.cross(d, [0, 0, 1] if abs(d[2]) < .9 else [1, 0, 0]); e /= np.linalg.norm(e); f = np.cross(d, e); ring = lambda c, q: [c + q * (math.cos(t) * e + math.sin(t) * f) for t in np.linspace(0, 2 * math.pi, n + 1)]; A, B = ring(a, r), ring(b, r2)
        for k in range(n): s.poly(mat, [A[k], A[k + 1], B[k + 1], B[k]], col, uv=(k / n * 2, 0, (k + 1) / n * 2, L / tile), axis=(a, d) if n > 6 else None)
        if cap:
            for k in range(0, n, 2): s.poly(mat, [b, B[k], B[k + 1], B[(k + 2) % (n + 1)]], col, uv=(0, 0, .2, .2))
    def ball(s, mat, c, r, col, n=10, m=6, sq=1.0, wob=0, seed=0):
        R = np.random.default_rng(seed); J = 1 + wob * (R.random((m + 1, n + 1)) - .5); J[:, -1] = J[:, 0]; J[0] = J[0, 0]; J[-1] = J[-1, 0]; f = lambda i, j: np.array([c[0] + r * J[j, i] * math.sin(math.pi * j / m) * math.cos(2 * math.pi * i / n), c[1] - r * sq * J[j, i] * math.cos(math.pi * j / m), c[2] - r * J[j, i] * math.sin(math.pi * j / m) * math.sin(2 * math.pi * i / n)])
        for j in range(m):
            for i in range(n): s.poly(mat, [f(i, j), f(i + 1, j), f(i + 1, j + 1), f(i, j + 1)], col, tile=1.2, ctr=c)
    def arrays(s): return {k: {q: np.concatenate(v[q]) for q in "punci"} for k, v in s.m.items()}
def bake(A, samples=20, dist=3.0, amount=.85, shade=(.34, .29, .52), skip=()):
    """Cycles ambient occlusion on every vertex -> multiplied into the colour, shadows drift to blue-violet"""
    import bpy; bpy.ops.wm.read_factory_settings(use_empty=True); K = list(A); off = 0; P, F, own = [], [], []
    for k in K: P.append(A[k]["p"]); F.append(A[k]["i"] + off); own.append(len(A[k]["p"])); off += own[-1]
    P, F = np.concatenate(P), np.concatenate(F); P = P[:, [0, 2, 1]] * [1, -1, 1]; me = bpy.data.meshes.new("c"); me.vertices.add(len(P)); me.vertices.foreach_set("co", P.astype(np.float32).ravel()); tri = F[:, 2] == F[:, 3]; keep = np.ones(F.shape, bool); keep[tri, 3] = False; L = F[keep]; st = np.concatenate([[0], np.cumsum(keep.sum(1))[:-1]]); me.loops.add(len(L)); me.loops.foreach_set("vertex_index", L.astype(np.int32)); me.polygons.add(len(F)); me.polygons.foreach_set("loop_start", st.astype(np.int32)); me.update(calc_edges=True)
    o = bpy.data.objects.new("c", me); bpy.context.collection.objects.link(o); m = bpy.data.materials.new("m"); m.use_nodes = True; me.materials.append(m); a = me.color_attributes.new("ao", "FLOAT_COLOR", "POINT"); me.color_attributes.active_color = a; s = bpy.context.scene; s.render.engine = "CYCLES"; s.cycles.device = "CPU"; s.cycles.samples = samples; s.world = bpy.data.worlds.new("w"); s.world.light_settings.distance = dist; s.render.bake.target = "VERTEX_COLORS"; bpy.context.view_layer.objects.active = o; o.select_set(True); bpy.ops.object.bake(type="AO")
    c = np.empty(len(P) * 4, np.float32); a.data.foreach_get("color", c); ao = c.reshape(-1, 4)[:, 0]; i = 0
    for k, n in zip(K, own):
        q = ao[i:i + n][:, None] ** .8; i += n
        if k not in skip: w = 1 - amount * (1 - q); A[k]["c"] = A[k]["c"] * (w + (1 - w) * np.array(shade))
    return ao
def save(A, path):
    H, B = {}, b""
    for k, a in A.items():
        n, t = len(a["p"]), np.concatenate([a["i"][:, [0, 1, 2]], a["i"][a["i"][:, 2] != a["i"][:, 3]][:, [0, 2, 3]]]); H[k] = [n, t.size]; B += a["p"].astype("<f4").tobytes() + a["u"].astype("<f4").tobytes() + np.c_[np.round(a["n"] * 127), np.zeros(n)].astype(np.int8).tobytes() + np.c_[np.clip(a["c"] * 255, 0, 255), np.full(n, 255)].astype(np.uint8).tobytes() + t.astype("<u4").tobytes()
    h = json.dumps(H).encode(); h += b" " * (-len(h) % 4); open(path, "wb").write(struct.pack("<I", len(h)) + h + B); print(path, len(B) // 1024, "KB", {k: v[1] // 3 for k, v in H.items()})
