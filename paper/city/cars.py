"""Cars with a real cabin (seats, dashboard, wheel): camera can go inside. python3 cars.py -> car_<kind>.bin + wheel.bin. Front = +z, metres."""
import bpy, math, sys, numpy as np
from geo import *
def curve(K): K = sorted(K); X, Y = zip(*K); return lambda s: float(np.interp(s, X, Y)) if len(K) < 3 else float(sum(np.interp(s + d, X, Y) for d in (-.09, -.045, 0, .045, .09)) / 5)
KIND = dict(
 sedan=dict(L=2.3, top=[(2.3, .60), (2.12, .74), (1.2, .87), (.8, .95), (-1.35, .98), (-1.7, .99), (-2.15, .95), (-2.3, .80)], w=[(2.3, .66), (2.02, .86), (1.2, .92), (0, .94), (-1.5, .93), (-2.08, .87), (-2.3, .72)], ws=(.92, .12), rs=(-1.72, -.95), roof=1.62, ax=(1.42, -1.4), hx=.66),
 suv=dict(L=2.3, top=[(2.3, .74), (2.14, .92), (1.25, 1.02), (.85, 1.08), (-1.4, 1.1), (-2.15, 1.1), (-2.3, 1.0)], w=[(2.3, .74), (2.06, .9), (1.2, .95), (0, .96), (-1.5, .95), (-2.12, .92), (-2.3, .84)], ws=(.95, .3), rs=(-2.22, -2.0), roof=1.86, ax=(1.42, -1.42), hx=.72),
 van=dict(L=2.5, top=[(2.5, .8), (2.36, 1.0), (1.75, 1.12), (1.5, 1.18), (-2.3, 1.2), (-2.5, 1.15)], w=[(2.5, .78), (2.25, .92), (1.4, .97), (-2.3, .97), (-2.5, .93)], ws=(1.6, .95), rs=(-2.47, -2.42), roof=2.15, ax=(1.55, -1.55), hx=.8))
def smooth_mesh(name, V, F):
    d = bpy.data.meshes.new(name); d.from_pydata([tuple(v) for v in V], [], F); d.update(); o = bpy.data.objects.new(name, d); bpy.context.collection.objects.link(o); bpy.context.view_layer.objects.active = o; o.select_set(True); return o
def add(g, mat, o, col, angle=38):
    """evaluated blender object -> quads/tris with split normals"""
    for f in o.data.polygons: f.use_smooth = True
    o.data.set_sharp_from_angle(angle=math.radians(angle)); e = o.evaluated_get(bpy.context.evaluated_depsgraph_get()); m = e.to_mesh(); M = g.m.setdefault(mat, dict(p=[], u=[], n=[], c=[], i=[], k=0)); P, N, I, k = [], [], [], M["k"]
    cn = np.empty(len(m.loops) * 3, np.float32); m.corner_normals.foreach_get("vector", cn); cn = cn.reshape(-1, 3)
    m.calc_loop_triangles()
    for t in m.loop_triangles:
        b = k + len(P)
        for l in t.loops: P.append(m.vertices[m.loops[l].vertex_index].co[:]); N.append(cn[l])
        I.append((b, b + 1, b + 2, b + 2))
    P = np.array(P); M["p"].append(P); M["n"].append(np.array(N)); M["u"].append(P[:, [2, 1]] / 2); M["c"].append(np.repeat((srgb(col) if isinstance(col, str) else np.array(col))[None], len(P), 0)); M["i"].append(np.array(I)); M["k"] += len(P); bpy.data.objects.remove(o)
def beam(g, mat, pts, w, t, col, up=(0, 1, 0)):
    """box section swept along points: w across x, t thick"""
    P = [np.array(p, float) for p in pts]
    for a, b in zip(P, P[1:]):
        d = b - a; d /= np.linalg.norm(d); s = np.cross(d, up); s /= max(np.linalg.norm(s), 1e-6); n = np.cross(s, d); q = lambda c: [c - s * w / 2 - n * t / 2, c + s * w / 2 - n * t / 2, c + s * w / 2 + n * t / 2, c - s * w / 2 + n * t / 2]; A, B = q(a), q(b)
        for i in range(4): j = (i + 1) % 4; g.poly(mat, [A[i], A[j], B[j], B[i]], col); g.poly(mat, [B[i], B[j], A[j], A[i]], col) if False else None
def rbox(g, mat, c, s, col, r=.06, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=c, rotation=rot); o = bpy.context.object; o.scale = s; bpy.ops.object.transform_apply(location=True, rotation=True, scale=True); b = o.modifiers.new("b", "BEVEL"); b.width = min(r, min(s) * .45); b.segments = 3; b.limit_method = "NONE"; add(g, mat, o, col, 60)
def patch(g, mat, T, c, r, col, off, face="f", n=3.0, rings=9, seg=36):
    """rounded panel laid on the body: centre c and half sizes r in the plane seen from `face` (f front, b back, t top), lifted by off"""
    from mathutils import Vector; D = dict(f=(0, 0, -1), b=(0, 0, 1), t=(0, -1, 0))[face]; G = []
    for i in range(rings + 1):
        for j in range(seg):
            a = j / seg * 2 * math.pi; u, v = [math.copysign(abs(q) ** (2 / n), q) * i / rings for q in (math.cos(a), math.sin(a))]; u, v = c[0] + r[0] * u, c[1] + r[1] * v; o = (u, v, 4) if face == "f" else (u, v, -4) if face == "b" else (u, 4, v)
            h, N, _, _ = T.ray_cast(Vector(o), Vector(D)); G.append(None if h is None else np.array(h) + np.array(N) * off * (1 if N.dot(Vector(D)) < 0 else -1))
    for i in range(rings):
        for j in range(seg):
            q = [G[i * seg + j], G[(i + 1) * seg + j], G[(i + 1) * seg + (j + 1) % seg], G[i * seg + (j + 1) % seg]]
            if any(x is None for x in q) or np.ptp([x[2 if face != "t" else 1] for x in q]) > .25: continue
            g.poly(mat, q if face == "f" else q[::-1], col, uv=(0, 0, .2, .2))
def seam(g, T, P, r=.011, col="#1c1820"):
    """dark line on the body through the points (x, z) seen from above"""
    from mathutils import Vector; Q = [T.ray_cast(Vector((x, 4, z)), Vector((0, -1, 0)))[0] for x, z in P]; Q = [np.array(q) for q in Q if q is not None]; [g.cyl("dark", a, b, r, col, n=6, cap=False) for a, b in zip(Q, Q[1:])]
def car(kind):
    K = KIND[kind]; g = Geo(); L = K["L"]; top, wid = curve(K["top"]), curve(K["w"]); bot = curve([(L, .36), (L - .4, .26), (-L + .4, .27), (-L, .38)]); ns, nt = 74, 30; V, F = [], []
    for i in range(ns + 1): # closed skin, station by station
        s = L - 2 * L * i / ns; yt, w, yb = top(s), wid(s), bot(s); h = yt - yb
        for j in range(nt):
            t = j / nt * 2 * math.pi - math.pi / 2; c, q = math.cos(t), math.sin(t); n = 5.0; x = math.copysign(abs(c) ** (2 / n), c) * w; y = yb + h / 2 + math.copysign(abs(q) ** (2 / 4.2), q) * h / 2; k = (y - yb) / h; x *= 1 - .10 * max(0, k - .62) / .38 - .07 * max(0, .3 - k) / .3; y += .035 * (1 - (x / w) ** 2) * (q > 0); V.append((x, y, s))
    for i in range(ns):
        for j in range(nt): a, b = i * nt + j, i * nt + (j + 1) % nt; F.append((a, a + nt, b + nt, b))
    F += [tuple(range(nt)), tuple(reversed(range(ns * nt, ns * nt + nt)))]; o = smooth_mesh("body", V, F); bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT"); bpy.ops.mesh.normals_make_consistent(inside=False); bpy.ops.object.mode_set(mode="OBJECT"); cut = []
    for z in K["ax"]:
        for s in (-1, 1): bpy.ops.mesh.primitive_cylinder_add(vertices=36, radius=.41, depth=.5, location=(s * .86, .36, z), rotation=(0, math.pi / 2, 0)); cut.append(bpy.context.object)
    z0, z1 = K["ws"][0] - .12, K["rs"][0] + (.22 if kind == "sedan" else .12); wi = K["w"][3][1] - .11 if kind == "van" else .83; bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 1.2, (z0 + z1) / 2)); c = bpy.context.object; c.scale = (wi * 2, 1.7, z0 - z1); cut.append(c); bpy.context.view_layer.update()
    for c in cut: m = o.modifiers.new("c", "BOOLEAN"); m.object = c; m.operation = "DIFFERENCE"; m.solver = "EXACT"
    bpy.context.view_layer.objects.active = o; o.select_set(True)
    for m in list(o.modifiers): bpy.ops.object.modifier_apply(modifier=m.name)
    for c in cut: bpy.data.objects.remove(c)
    from mathutils.bvhtree import BVHTree; bpy.context.view_layer.update(); T = BVHTree.FromObject(o, bpy.context.evaluated_depsgraph_get()); add(g, "paint", o, "#ffffff")
    for z in K["ax"]: # dark wheel wells
        for s in (-1, 1): g.cyl("dark", (s * .62, .36, z), (s * .66, .36, z), .42, "#16141c", n=18)
    # cabin glass and roof
    by = lambda z: top(z) + .02; H = K["roof"]; hx = K["hx"]; bx = lambda z: wid(z) * .90 - .02; wf, wt = K["ws"]; rb, rt = K["rs"]; A = lambda s: (s * bx(wf), by(wf), wf); B = lambda s: (s * hx, H - .05, wt); C = lambda s: (s * hx, H - .05, rt); D = lambda s: (s * bx(rb), by(rb), rb); PC = "#ffffff"
    pil = [-.42] if kind == "sedan" else [-.35, -1.35] if kind == "suv" else [.55]
    for s in (-1, 1):
        [g.cyl("paint", a, b, .046, PC, n=12, cap=False) for a, b in ((A(s), B(s)), (B(s), C(s)))]; g.cyl("paint", D(s), C(s), .06, PC, .05, n=12, cap=False); [g.ball("paint", q, r, PC, 12, 8) for q, r in ((B(s), .047), (C(s), .05), (A(s), .05), (D(s), .062))]; beam(g, "dark", [(s * (bx(z) - .0), by(z), z) for z in np.linspace(wf, rb, 9)], .05, .05, "#26222e")
        for z in pil: beam(g, "dark", [(s * bx(z), by(z), z), (s * hx, H - .05, z - .04)], .07, .09, "#221e2a", up=(0, 0, 1))
        def side(z, k): a = (s * bx(z), by(z)); return np.array([a[0] + (s * hx - a[0]) * k, a[1] + (H - .07 - a[1]) * k, z])
        def edge(k): zf = wf + (wt - wf) * k; zr = rb + (rt - rb) * k; return zf, zr
        f0, r0 = edge(0); f1, r1 = edge(1)
        if kind == "van": m = .55; P = [side(f0, 0), side(m, 0), side(m, 1), side(f1, 1)]; g.poly("pane", P if s < 0 else P[::-1], "#bcd8ea"); Q = [side(m, 0), side(r0, 0), side(r1, 1), side(m, 1)]; g.poly("paint", Q[::-1] if s < 0 else Q, PC, nv=(6, 2))
        else: P = [side(f0, 0), side(r0, 0), side(r1, 1), side(f1, 1)]; g.poly("pane", P if s < 0 else P[::-1], "#bcd8ea")
    g.poly("pane", [A(-1), A(1), B(1), B(-1)][::1], "#bcd8ea"); g.poly("pane" if kind != "van" else "paint", [D(1), D(-1), C(-1), C(1)], "#bcd8ea" if kind != "van" else PC)
    V, F, n = [], [], 12
    for i in range(n + 1):
        for j in range(n + 1): u, v = i / n * 2 - 1, j / n; z = wt + .05 + (rt - .05 - wt - .05) * v; V.append((u * (hx + .045), H - .03 + .075 * (1 - u ** 4) * (1 - (2 * v - 1) ** 6), z))
    F = [(i * (n + 1) + j, (i + 1) * (n + 1) + j, (i + 1) * (n + 1) + j + 1, i * (n + 1) + j + 1) for i in range(n) for j in range(n)]; m = F[len(F) // 2]; F = [f[::-1] for f in F] if np.cross(np.subtract(V[m[1]], V[m[0]]), np.subtract(V[m[2]], V[m[0]]))[1] < 0 else F; o = smooth_mesh("roof", V, F); add(g, "paint", o, PC, 80); g.poly("cloth", [(-hx, H - .07, rt), (hx, H - .07, rt), (hx, H - .07, wt), (-hx, H - .07, wt)], "#cfc4b4", nv=(4, 6))
    # face: lamps, grille, bumpers, plates, mirrors, seams
    f = top(L - .1); zf = L - .02
    for s in (-1, 1):
        ly = f - .13 if kind == "sedan" else f - .19; hz = kind == "sedan"
        patch(g, "dark", T, (s * .54, ly), (.255, .098) if hz else (.20, .15), "#1c1a24", .012); patch(g, "lamp", T, (s * .54, ly), (.225, .072) if hz else (.17, .122), "#fff8e8", .022); patch(g, "chrome", T, (s * .54, ly), (.085, .052) if hz else (.10, .08), "#aab8cc", .030, n=2); patch(g, "lamp", T, (s * .54, ly), (.055, .034) if hz else (.07, .055), "#fffdf4", .038, n=2)
        by_ = top(-L + .1) - .14; patch(g, "dark", T, (s * .58, by_), (.225, .092) if hz else (.13, .21), "#1c1a24", .006, "b"); patch(g, "tail", T, (s * .58, by_), (.195, .066) if hz else (.10, .18), "#e0202c", .016, "b"); patch(g, "chrome", T, (s * .52, by_), (.05, .045), "#e8e4e0", .024, "b", n=2)
        rbox(g, "paint", (s * (bx(wf) + .16), by(wf) + .10, wf - .12), (.24, .15, .13), PC, .06); g.poly("chrome", [(s * (bx(wf) + .16) + .09, by(wf) + .04, wf - .19), (s * (bx(wf) + .16) - .09, by(wf) + .04, wf - .19), (s * (bx(wf) + .16) - .09, by(wf) + .16, wf - .19), (s * (bx(wf) + .16) + .09, by(wf) + .16, wf - .19)], "#cfd8e2")
        for z in (wf - .12, pil[0], rb + .55 if kind != "van" else .1): x = wid(z) + .003; beam(g, "dark", [(s * (x - .015), .40, z), (s * x, .62, z), (s * (x - .06), top(z) - .08, z)], .02, .02, "#1c1820", up=(1, 0, 0))
        for z in (pil[0] + .22, rb + .85 if kind != "van" else -.4): rbox(g, "chrome", (s * (wid(z) - .005), top(z) - .2, z), (.05, .04, .2), "#dfe6ee", .02)
        beam(g, "dark", [(s * (wid(z) - .012), .36, z) for z in np.linspace(K["ax"][0] - .46, K["ax"][1] + .46, 6)], .03, .09, "#2a2632", up=(0, 1, 0))
    gy = ly - .005; patch(g, "chrome", T, (0, gy), (.265, .078 if hz else .12), "#dfe6ee", .008, n=5); patch(g, "dark", T, (0, gy), (.245, .060 if hz else .10), "#15131b", .016, n=5); [patch(g, "chrome", T, (0, gy + q), (.225, .007), "#cfd6e0", .026, n=8, rings=1) for q in ((-.026, .026) if hz else (-.055, 0, .055))]
    zh = L - .30; W2 = .60 if hz else .64; seam(g, T, [(-W2 - .06 * k, wf + .06 + (zh - wf - .06) * (1 - k)) for k in np.linspace(1, 0, 8)] + [(-W2 + .12 * k, zh + .05 * k) for k in (.5, 1)] + [(x, zh + .05) for x in np.linspace(-W2 + .2, W2 - .2, 7)] + [(W2 - .12 * k, zh + .05 * k) for k in (1, .5)] + [(W2 + .06 * k, wf + .06 + (zh - wf - .06) * (1 - k)) for k in np.linspace(0, 1, 8)])
    [seam(g, T, [(s * .26, zh - .12), (s * .30, wf + .25)], .008, "#5a3a44") for s in (-1, 1)]; [g.cyl("dark", (x, by(wf) + .015, wf + .05), (x + .42, by(wf) + .10, wf - .06), .011, "#16141c", n=6) for x in (-.52, .02)]
    rbox(g, "dark", (0, .42, L - .04), (1.34, .14, .16), "#2c2834", .05); rbox(g, "dark", (0, .45, -L + .04), (1.4, .16, .16), "#2c2834", .05)
    for z, q in ((L + .045, 1), (-L - .045, -1)): g.poly("plate", [(-.2 * q, .37, z), (.2 * q, .37, z), (.2 * q, .49, z), (-.2 * q, .49, z)], "#fff8e8", uv=(0, 0, 1, 1))
    # cabin
    S, D2 = "#7a5a48", "#3a3442"; fl = .34; g.poly("cloth", [(-.8, fl, z0), (.8, fl, z0), (.8, fl, z1), (-.8, fl, z1)], "#4a4250", nv=(4, 6)); dz = wf - .30 if kind != "van" else wf - .35; dy = by(wf) - .04; SY = dy - .42
    for x in (-.4, .4):
        for z in ([dz - .95, dz - 1.85] if kind != "van" else [dz - .95]):
            rbox(g, "cloth", (x, SY, z + .03), (.60, .17, .58), S, .07); front = z > dz - 1.2; rbox(g, "cloth", (x, SY + (.43 if front else .28), z - .27), (.58, .78 if front else .5, .17), S, .08, (-.16, 0, 0)); front and rbox(g, "cloth", (x, SY + .90, z - .36), (.30, .17, .12), S, .05); front and [rbox(g, "cloth", (x + .16 * k, SY + .43, z - .175), (.012, .6, .01), "#5a4034", .004, (-.16, 0, 0)) for k in (-1, 0, 1)]
    rbox(g, "cloth", (0, dy - .12, dz + .12), (1.62, .26, .42), D2, .09); rbox(g, "cloth", (0, dy - .30, dz + .04), (1.56, .22, .26), "#4a4454", .06); rbox(g, "cloth", (.4, dy + .03, dz + .02), (.52, .15, .20), "#2a2632", .06); g.poly("gauge", [(.63, dy - .045, dz - .09), (.17, dy - .045, dz - .09), (.17, dy + .085, dz - .07), (.63, dy + .085, dz - .07)][::1], "#ffffff", uv=(0, 0, 1, 1)); rbox(g, "cloth", (0, dy - .16, dz - .08), (.34, .24, .05), "#1f1c28", .03); g.poly("screen", [(.14, dy - .25, dz - .109), (-.14, dy - .25, dz - .109), (-.14, dy - .07, dz - .109), (.14, dy - .07, dz - .109)], "#ffffff", uv=(0, 0, 1, 1)); rbox(g, "cloth", (0, SY - .06, dz - .7), (.2, .24, 1.0), "#4a4454", .05); g.cyl("chrome", (0, SY + .06, dz - .5), (0, SY + .2, dz - .47), .015, "#cfd8e2"); g.ball("dark", (0, SY + .23, dz - .47), .04, "#26222e")
    for s in (-1, 1): [rbox(g, "chrome", (s * x, dy - .13, dz - .095), (.13, .07, .02), "#8f98a6", .015) for x in (.62,)]; rbox(g, "cloth", (s * .80, dy - .35, dz - .8), (.07, .5, 1.3), "#5a4a50", .03); rbox(g, "cloth", (s * .74, dy - .28, dz - .8), (.12, .06, .5), D2, .025)
    c = np.array([.4, dy - .06, dz - .28]); ax = np.array([0, .42, -.9]); ax /= np.linalg.norm(ax); u = np.array([1., 0, 0]); v = np.cross(ax, u); R, n = .2, 26
    ring = [c + R * (math.cos(t) * u + math.sin(t) * v) for t in np.linspace(0, 2 * math.pi, n + 1)]; [g.cyl("dark", a, b, .02, "#1c1a22", n=7, cap=False) for a, b in zip(ring, ring[1:])]; g.cyl("dark", c - ax * .03, c + ax * .02, .065, "#2c2834", n=14); [g.cyl("dark", c, c + R * (math.cos(t) * u + math.sin(t) * v), .017, "#2c2834", n=6, cap=False) for t in (0, math.pi, -math.pi / 2)]; g.cyl("dark", c, c - ax * .3, .03, "#2c2834", n=8, cap=False)
    g.cyl("dark", (0, H - .09, wt + .12), (0, H - .16, wt + .16), .012, "#26222e"); rbox(g, "dark", (0, H - .2, wt + .17), (.26, .08, .03), "#26222e", .03); g.poly("chrome", [(.11, H - .23, wt + .152), (-.11, H - .23, wt + .152), (-.11, H - .17, wt + .152), (.11, H - .17, wt + .152)], "#cfd8e2")
    return g
def crumple(A, L):
    """front of the car after the crash: shortened, folded hood, bent bumper"""
    R = np.random.default_rng(3); B = {}
    for k, a in A.items():
        b = {q: v.copy() for q, v in a.items()}; p = b["p"]; z = p[:, 2].copy(); u = np.clip((z - .75) / (L - .75), 0, 1); f = lambda s, h: np.sin(p[:, 0] * s + h) * np.cos(p[:, 1] * s * 1.3 + h * 2)
        p[:, 2] = np.where(z > .75, .75 + (z - .75) * (1 - .42 * u) + .10 * u * f(5, 1.3) + .05 * u * f(13, .4), z); p[:, 1] += np.where((z > .75) & (p[:, 1] > .5), .42 * np.sin(np.pi * u) ** 2 * (1 - .35 * np.abs(p[:, 0])) + .06 * u * f(9, 2.1), -.05 * u * (p[:, 1] > .3)); p[:, 0] += u * (.12 * np.sin(z * 6) + .10); b["c"] = b["c"] * (1 - .22 * u * (f(11, 3) > .2))[:, None]
        t = b["i"]; nn = np.zeros_like(p); e = np.cross(p[t[:, 1]] - p[t[:, 0]], p[t[:, 2]] - p[t[:, 0]]); e /= np.maximum(np.linalg.norm(e, axis=1), 1e-9)[:, None]
        for j in range(4): nn[t[:, j]] = e
        w = (u > .02)[:, None]; b["n"] = np.where(w, nn, b["n"]); B[k] = b
    return B
def wheel():
    g = Geo(); R, W = .36, .23; pr = [(-W / 2 + .02, .22), (-W / 2, .27), (-W / 2 + .01, .33), (-W / 2 + .05, R), (W / 2 - .05, R), (W / 2 - .01, .33), (W / 2, .27), (W / 2 - .02, .22)]; n = 30
    pt = lambda p, k: (p[0], p[1] * math.sin(k / n * 2 * math.pi), p[1] * math.cos(k / n * 2 * math.pi)); o = smooth_mesh("t", [pt(p, k) for k in range(n) for p in pr], [(k * 8 + j, k * 8 + j + 1, ((k + 1) % n) * 8 + j + 1, ((k + 1) % n) * 8 + j) for k in range(n) for j in range(7)]); bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT"); bpy.ops.mesh.normals_make_consistent(inside=False); bpy.ops.object.mode_set(mode="OBJECT"); add(g, "dark", o, "#25222c", 50)
    for s in (-1, 1): g.cyl("dark", (s * .05, 0, 0), (s * .06, 0, 0), .225, "#17151c", n=24); g.cyl("chrome", (s * .06, 0, 0), (s * .115, 0, 0), .05, "#dfe6ee", n=12); [g.cyl("chrome", (s * .095, .04 * math.sin(a), .04 * math.cos(a)), (s * .10, .215 * math.sin(a), .215 * math.cos(a)), .022, "#d2dae4", .03, n=6) for a in np.linspace(0, 2 * math.pi, 6)[:-1]]; r = [(s * .108, .222 * math.sin(a), .222 * math.cos(a)) for a in np.linspace(0, 2 * math.pi, 25)]; [g.cyl("chrome", a, b, .016, "#e6ecf2", n=5, cap=False) for a, b in zip(r, r[1:])]
    return g
for k in sys.argv[1:] or [*KIND, "wheel"]:
    bpy.ops.wm.read_factory_settings(use_empty=True); g = wheel() if k == "wheel" else car(k); A = g.arrays(); q = 24
    if k != "wheel":
        P = np.concatenate([A["paint"]["p"]]); 
        for m in ("pane",): hold = {m: A.pop(m)}
        # ground under the car, so the sills go dark
        g2 = Geo(); g2.poly("floor", [(-3, 0, 3), (3, 0, 3), (3, 0, -3), (-3, 0, -3)], "#888888"); A["floor"] = g2.arrays()["floor"]; bake(A, q, .7, .7, (.40, .34, .44), skip=("lamp", "tail", "gauge", "screen")); A.pop("floor"); A.update(hold)
    save(A, f"car_{k}.bin" if k != "wheel" else "wheel.bin")
    if k in ("sedan", "suv"): save(crumple(A, KIND[k]["L"]), f"car_{k}_x.bin")
