"""Acting and camera helpers, 24 fps, no Blender needed. A film = film/<name>.py: "from recita import *" and one shot(...) per shot. Guide: LEGGIMI.md"""
import math, hashlib

sin, cos, pi = math.sin, math.cos, math.pi


def ease(t):
    t = max(0.0, min(1.0, t))
    return t * t * t * (t * (6 * t - 15) + 10)


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def track(f, keys):
    """keys [(frame, tupla)] con partenza e arrivo morbidi"""
    if f <= keys[0][0]:
        return keys[0][1]
    for (a, p), (b, q) in zip(keys, keys[1:]):
        if f <= b:
            return lerp(p, q, ease((f - a) / (b - a)))
    return keys[-1][1]


def lin(f, keys):
    if f <= keys[0][0]:
        return keys[0][1]
    for (a, p), (b, q) in zip(keys, keys[1:]):
        if f <= b:
            return lerp(p, q, (f - a) / (b - a))
    return keys[-1][1]


ARM = dict(hip=(.62, 1.2, 1.28, 1.75, .74, 2.35), down=(.68, 1.25, 1.12, 1.95, .98, 2.7), out=(.62, 1.2, 1.3, 1.7, 1.95, 1.35),
           coin=(.62, 1.2, 1.35, 1.55, 1.85, .75), up=(.72, 1.25, 1.55, .85, 1.7, -.2), high=(.72, 1.25, 1.4, .2, 1.2, -1.1), point=(.72, 1.25, 1.5, 1.15, 2.3, .75),
           mouth=(.62, 1.2, 1.35, 1.35, .82, .55), chin=(.62, 1.2, 1.15, 1.9, .30, 1.02), belly=(.75, 1.25, 1.4, 1.9, .5, 2.2), give=(.72, 1.25, 1.35, 1.7, 2.15, 1.55),
           spear=(.7, 1.25, 1.2, 1.75, 1.45, 1.35), push=(.6, 1.3, .95, 2.1, .62, 2.6), hold=(.68, 1.25, 1.2, 1.9, .35, 1.75))


def arm(f, side, keys, T=7):
    """keys [(frame, posa)]: la posa e' raggiunta T fotogrammi dopo, con un piccolo rimbalzo"""
    prev = cur = ARM[keys[0][1]]
    at = -99
    for k, n in keys:
        if f >= k:
            prev, cur, at = cur, ARM[n], k
    t = (f - at) / T
    e = ease(t) if t < 1 else 1 + .10 * sin((t - 1) * 5) * math.exp(-(t - 1) * 2.5)
    p = lerp(prev, cur, e)
    return tuple(side * v if i % 2 == 0 else v for i, v in enumerate(p))


def pick(f, keys):
    v = keys[0][1]
    for k, n in keys:
        if f >= k:
            v = n
    return v


TALK = "a m e a o m a e m a o e".split()


def spec(f, seed, role, ey, br, mo, la, ra, lg="s,0.05", talk=(), amp=1.0, blink=True, head=(0, 0, 0), **kw):
    f = int(f) // 2 * 2
    e = pick(f, ey) if isinstance(ey, list) else ey
    if blink and e not in ("happy", "wide", "huge", "squint") and (f + seed * 23) % 74 < 4:
        e = "blink"
    m = pick(f, mo) if isinstance(mo, list) else mo
    for a, b in talk:
        if a <= f < b:
            m = TALK[(f // 2 + seed) % len(TALK)]
            m = "flat" if m == "m" else m
    by = .035 * amp * sin(f * .16 + seed)
    hx, hy, hr = head
    talking = any(a <= f < b for a, b in talk)
    hr += 1.6 * amp * sin(f * .11 + seed * 1.7) + (3.0 * sin(f * .55) if talking else 0)
    hy += .02 * amp * sin(f * .16 + seed - .8)
    A = lambda s, k: ",".join("%.2f" % v for v in (arm(f, s, k) if isinstance(k, list) else k))
    d = dict(role=role, ey=e, br=pick(f, br) if isinstance(br, list) else br, mo=m, la=A(-1, la), ra=A(1, ra), lg=lg,
             by="%.2f" % (by + kw.pop("by", 0)), hd="%.2f,%.2f,%.1f" % (hx, hy, hr))
    for k, v in kw.items():
        if v is not None:
            d[k] = v if isinstance(v, str) else ",".join("%.2f" % q for q in v)
    return ";".join("%s=%s" % q for q in d.items())


def walk(f, speed=.62, am=.55):
    f = int(f) // 2 * 2
    return "w,%.2f,%.2f" % ((f * speed) % (2 * pi), am), .07 * abs(sin(f * speed))


def swing(f, speed=.62, s=1):
    f = int(f) // 2 * 2
    a = .5 * sin(f * speed)
    return lambda side: (side * .68, 1.25, side * (1.0 + .1 * a * s), 1.95, side * .85 + a * s, 2.6)


def A(u, pos, sp, R=150, flip=None, vis=None, shadow=True, sq=None, rot=None):      # rot: f -> degrees, turns the figure around its feet (falling)
    return dict(rot=rot, u=u, pos=pos, spec=sp, R=max(55, int(R * .65)), big=R >= 130, flip=flip or (lambda f: False), vis=vis or (lambda f: True), shadow=shadow, sq=sq)


VF = [("dot", "flat", "smile"), ("side", "up", "o"), ("smirk", "flat", "flat"), ("happy", "up", "smile"), ("wide", "up", "o"), ("side", "flat", "flat")]


def villager(i, pos, u=.355, R=70, eyes=None, hop=0.0):
    j = (i * 5) % 6
    e, b, m = VF[j]

    def sp(f):
        g = (int(f) + i * 7) % 48                    # ciclo breve: poche pose, riusate
        return spec(g, 0, "v%d" % j, eyes or e, b, m, [(0, "down"), (24, "hip")] if i % 3 == 0 else [(0, "down")], [(0, "down")],
                    amp=1.4, head=(0, 0, 5 * sin(2 * pi * g / 48)), blink=False)
    return A(u, lambda f: pos + (0,) if hop == 0 else pos + (hop * abs(sin(f * .3 + i)),), sp, R)


def guard(i, pos, u=.365, R=80, face=None, sleepy=False):
    fc = face or [("dot", "flat", "flat"), ("side", "up", "o"), ("smirk", "flat", "smile"), ("sideL", "flat", "flat")][i % 4]

    def sp(f):
        g = (int(f) + i * 11) % 48
        return spec(g, 0, "guard", fc[0], fc[1], fc[2], [(0, "down")], ARM["spear"], amp=1.2, head=(0, 0, 4 * sin(2 * pi * g / 48)), blink=False)
    return A(u, pos if callable(pos) else (lambda f: pos + (0,)), sp, R)


def path2(y):
    s = max(0, min(1, (y + .5) / 5.0))
    return -.62 + 2.3 * sin(max(0, y) * .17) * s * s * (3 - 2 * s)


def queue(n0, n1, kind="v", dy=.92, y0=2.0):
    out = []
    for i in range(n0, n1):
        y = y0 + i * dy
        p = (path2(y) + .12 * sin(i * 2.4), y)
        out.append(villager(i, p, .355 + .02 * sin(i * 1.7)) if kind == "v" else guard(i, p))
    return out


SH = {}


def shot(name, n, set_, cam, actors, **kw):
    SH[name] = dict(n=n, set=set_, cam=cam, actors=actors, **kw)




ARM.update(whisper=(.62, 1.2, 1.2, 1.2, .95, .45), cross=(.68, 1.25, 1.2, 1.9, -.25, 1.8), low=(.68, 1.25, 1.25, 2.0, 1.5, 2.5))


def tw(f, keys):
    """testa girata: -1 sinistra, 1 destra, a piccoli passi"""
    return "%.1f" % (round(track(f, [(k, (v,)) for k, v in keys])[0] * 5) / 5)


def sq(*hits):
    """schiaccia e allunga nei fotogrammi indicati"""
    def g(f):
        s = 0
        for h in hits:
            t = f - h
            if 0 <= t < 14:
                s += -.13 * sin(t * .9) * math.exp(-t * .22)
        return 1 - s * .8, 1 + s
    return g


HERO = dict(role="hero")
SM = "s,0.05"


def ph(f, sp=.62):
    return "%.2f" % ((int(f) // 2 * 2 * sp / 6.283) % 1)


def door_at(a, b, top=80):
    return lambda f: top * track(f, [(a, (0,)), (b - 4, (1.06,)), (b, (1,))])[0]

def fname(R, s):
    return hashlib.md5(("%d|%s" % (R, s)).encode()).hexdigest()[:16]


def groups(S):
    """captions of a shot in groups of 1-2 words: [first frame, end frame, text]"""
    rows, cap = [], S.get("cap", [])
    if S.get("cap1"):                     # already one or two words each, with their real times
        return [[f, cap[i + 1][0] if i + 1 < len(cap) else S["n"], t.lower()] for i, (f, t) in enumerate(cap)]
    for i, (f, txt) in enumerate(cap):
        end = cap[i + 1][0] if i + 1 < len(cap) else S["n"]
        w, g = txt.lower().split(), []
        while w:
            two = len(w) > 1 and len(w[0]) + len(w[1]) < 13 and w[0][-1] not in ".,?!\""
            g.append(" ".join(w[:2] if two else w[:1]))
            w = w[2 if two else 1:]
        tot, t = sum(len(x) + 3 for x in g), f
        for j, x in enumerate(g):
            e = end if j == len(g) - 1 else t + (end - f) * (len(x) + 3) / tot
            rows.append([round(t), round(e), x])
            t = e
    return rows
