"""Smooth shapes for Geo: rings melted by a spline, real vertex normals. sl(g, rings, col) = loft(), but round. ring = (x, y, z, rx, ry[, colour]); tube(g, points, r, col) = pipe along a spline; ell(g, c, (rx, ry, rz), col)."""
from geo import *
PI = math.pi
def cr(P, k): # Catmull-Rom through the rows of P, k steps each
    P = np.asarray(P, float)
    if len(P) == 2: return np.array([P[0] + (P[1] - P[0]) * i / k for i in range(k + 1)])
    Q = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]]); out = []
    for i in range(1, len(Q) - 2):
        a, b, c, d = Q[i - 1], Q[i], Q[i + 1], Q[i + 2]
        for j in range(k): t = j / k; out.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return np.array(out + [Q[-2]])
def grid(g, mat, P, col, ctr=None, wrap=False, tile=1.0, two=False):
    """P[i][j] points -> smooth surface. col: hex, (r,g,b) or array [i][j][3]. ctr = inside points per row, for the facing"""
    P = np.asarray(P, float); a, b, _ = P.shape; C = np.broadcast_to(srgb(col) if isinstance(col, str) else np.asarray(col, float), (a, b, 3)).reshape(-1, 3)
    du = np.gradient(P, axis=0); dv = (np.roll(P[:, :-1], -1, 1) - np.roll(P[:, :-1], 1, 1)) if wrap else np.gradient(P, axis=1)
    if wrap: dv = np.concatenate([dv, dv[:, :1]], 1)
    N = np.cross(du, dv); L = np.linalg.norm(N, axis=2, keepdims=True)
    if a > 2:
        for i in (0, a - 1): # poles
            bad = L[i, :, 0] < 1e-7; q = P[i] - P[i + 1 if i == 0 else i - 1]; q = np.broadcast_to(q.mean(0), q.shape); N[i][bad] = q[bad] * 0
    if ctr is not None:
        o = P - np.asarray(ctr, float)[:, None]; s = np.sum(N * o) < 0
    else: s = False
    if s: N = -N
    for i in range(a):
        bad = np.linalg.norm(N[i], axis=1) < 1e-9
        if bad.any(): j = i + 1 if i < a / 2 else i - 1; q = P[i].mean(0) - P[j].mean(0); N[i][bad] = q
    N /= np.maximum(np.linalg.norm(N, axis=2, keepdims=True), 1e-9); T = g.T[-1]; p = P.reshape(-1, 3) @ T[:3, :3].T + T[:3, 3]; n = N.reshape(-1, 3) @ T[:3, :3].T; n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-9)
    U = np.array([[j / max(1, b - 1) * 2 / tile, i / max(1, a - 1) * 2 / tile] for i in range(a) for j in range(b)]); I = [(i * b + j, (i + 1) * b + j, (i + 1) * b + j + 1, i * b + j + 1) for i in range(a - 1) for j in range(b - 1)]
    if s: I = [q[::-1] for q in I]
    for f in (0, 1) if two else (0,):
        M = g.m.setdefault(mat, dict(p=[], u=[], n=[], c=[], i=[], k=0)); M["p"].append(p - (n * .012 if f else 0)); M["u"].append(U); M["n"].append(-n if f else n); M["c"].append(C.copy()); M["i"].append(np.array([q[::-1] for q in I] if f else I) + M["k"]); M["k"] += len(p)
def _c(x): return srgb(x) if isinstance(x, str) else np.asarray(x, float)
def sl(g, S, col="#ffffff", n=14, k=4, m="plain", belly=None, cap=True, up=(0, 1, 0), pw=1.0):
    """belly = (colour, how much of the lower side 0..1). pw < 1 = squarer section"""
    R = cr([s[:5] for s in S], k); R[:, 3:] = np.maximum(R[:, 3:], .0015); K = cr([_c(s[5] if len(s) > 5 else col) for s in S], k).clip(0, 1); P = R[:, :3]; d = np.gradient(P, axis=0); d /= np.linalg.norm(d, axis=1, keepdims=True); G, C = [], []
    for i in range(len(P)):
        r = np.cross(up, d[i]); r = np.array([1., 0, 0]) if np.linalg.norm(r) < .15 else r / np.linalg.norm(r); u = np.cross(d[i], r); u /= np.linalg.norm(u); a = np.linspace(0, 2 * PI, n + 1) + PI / 2; f = lambda v: np.sign(v) * np.abs(v) ** pw
        G.append(P[i] + np.outer(f(np.cos(a)) * R[i, 3], r) + np.outer(f(np.sin(a)) * R[i, 4], u)); c = np.repeat(K[i][None], n + 1, 0)
        if belly: w = np.clip((-np.sin(a) - (1 - 2 * belly[1])) / .35, 0, 1)[:, None]; c = c * (1 - w) + _c(belly[0]) * w
        C.append(c)
    if cap: # round ends
        for e, i in ((0, 0), (1, len(P) - 1)):
            h = min(R[i, 3], R[i, 4]) * .55; s = d[i] * (1 if e else -1); X = [(P[i] + (G[i if not e else -1] - P[i]) * q + s * h * v) for q, v in ((.92, .38), (.7, .72), (.38, .94), (.0, 1.0))]; Y = [C[-1 if e else 0]] * 4
            if e: G += X; C += Y; P = np.vstack([P, [P[i] + s * h * v for v in (0, .2, .4, .5)]])
            else: G0, C0 = X[::-1], Y; P0 = [P[i] + s * h * v for v in (.5, .4, .2, 0)]
        G = G0 + G; C = C0 + C; P = np.vstack([P0, P])
    grid(g, m, G, np.array(C), ctr=P, wrap=True)
def tube(g, P, r, col, n=8, k=5, m="plain", r2=None, cap=True): r2 = r if r2 is None else r2; L = len(P) - 1; sl(g, [(*p, r + (r2 - r) * i / L, r + (r2 - r) * i / L) for i, p in enumerate(P)], col, n, k, m, cap=cap)
def ell(g, c, r, col, n=14, a=9, m="plain", part=(0, 1)):
    r = (r, r, r) if np.isscalar(r) else r; V = [[(c[0] + r[0] * math.sin(PI * t) * math.cos(q), c[1] + r[1] * math.cos(PI * t), c[2] - r[2] * math.sin(PI * t) * math.sin(q)) for q in np.linspace(0, 2 * PI, n + 1)] for t in np.linspace(part[0], part[1], a)]; grid(g, m, V, col, ctr=[c] * a, wrap=True)
