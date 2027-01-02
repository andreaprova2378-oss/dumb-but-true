"""This grandma is knitting a hat for the cannon aimed at her house (1/1/2027). Shots follow knit/voice/words.json: a new voice moves everything."""
import json, os
from recita import *

# ---------------- times: word times in frames; PAUSE = silence added after a sentence (to cut into the voice too)
PAUSE = {}   # the 1.25 s of silence after "pff" is now cut into voice.wav and words.json
WORDS, SENT = [], [[]]
for w in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "knit", "voice", "words.json"))):
    i = len(SENT) - 1
    add = sum(v for k, v in PAUSE.items() if k < i)
    SENT[-1].append((w["start"] * 24 + add, w["end"] * 24 + add, w["word"]))
    WORDS.append(SENT[-1][-1])
    if w["word"][-1] in ".!?":
        SENT.append([])
at = lambda i, w=0: round(SENT[i][w][0])
END = round(WORDS[-1][1]) + 32


def caption(a, b):
    """captions of the frames a..b: one or two words, on their real time"""
    ws, out = [w for w in WORDS if a - 2 <= w[0] < b - 2], []
    while ws:
        two = len(ws) > 1 and len(ws[0][2]) + len(ws[1][2]) < 13 and ws[0][2][-1] not in ".,?!:"
        out.append((max(0, round(ws[0][0] - a)), " ".join(w[2] for w in ws[:1 + two])))
        ws = ws[1 + two:]
    return out


PLAN = []


def S(name, start, set_, cam, actors, **kw):
    PLAN.append((name, start, set_, cam, actors, kw))


def build():
    for i, (name, a, set_, cam, actors, kw) in enumerate(PLAN):
        b = PLAN[i + 1][1] if i + 1 < len(PLAN) else END
        n = b - a
        cam = [((n if k[0] == -1 else k[0]),) + tuple(k[1:]) for k in cam]
        shot(name, n, set_, cam, actors, cap=caption(a, b), **kw)
        SH[name]["cap1"] = True


# ---------------- people
ARM.update(wsp=(.62, 1.2, 1.3, 1.5, 1.05, .78), torch2=(.62, 1.25, 1.4, 1.2, 1.36, .5), show=(.72, 1.25, 1.5, 1.25, 1.9, .75), torch=(.62, 1.25, 1.22, 1.15, 1.02, .42), nl=(-.45, 1.25, -.05, 2.0, .48, 1.62), nr=(.62, 1.25, 1.15, 1.85, 1.42, 1.40), kl=(.62, 1.25, 1.02, 1.95, .52, 1.72), kr=(.62, 1.25, 1.02, 1.95, .52, 1.66),
           sword=(.72, 1.25, 1.45, .9, 1.35, -.05), swpoint=(.72, 1.25, 1.5, 1.15, 2.2, .85), salute=(.72, 1.25, 1.5, .55, .85, -.38), ears=(.72, 1.25, 1.55, .6, 1.05, .05), pat=(.72, 1.25, 1.5, 1.5, 2.1, 1.3), beg=(.72, 1.25, 1.2, .6, .7, -.35), rope=(.6, 1.3, 1.3, 1.5, 1.9, 1.45), cheek=(.62, 1.2, 1.25, 1.5, .78, .62), fold=(.68, 1.25, 1.15, 1.95, -.35, 1.72))
CAN = (.98, -1.55, 18, 6)
GR = dict(sh="3f9f95", bd="plaid,8a5fb0,c9a6e8")
MUZ = (CAN[0] - sin(math.radians(18)) * cos(math.radians(6)) * 2.7, CAN[1] + cos(math.radians(18)) * cos(math.radians(6)) * 2.7, 1.34 + sin(math.radians(6)) * 2.7)
THREAD = [((-.95, -1.15, .55), (-.52, -.66, 1.22), .10)]


def gran(pos, ey="dot", br="up", mo="smile", la="kl", ra="kr", u=.37, R=300, pose=None, **k):
    o = {q: k.pop(q) for q in ("vis", "flip", "sq", "rot") if q in k}
    L = lambda a: a if isinstance(a, list) else ARM[a] if a in ("nl",) else [(0, a)]
    return A(u, pos if callable(pos) else (lambda f: pos), lambda f: spec(f, 4, "granny", ey, br, mo, L(la), ARM[ra] if ra == "nr" else L(ra), blink=False, **{**GR, **{q: (v(f) if callable(v) else v) for q, v in k.items()}}), R, **o)


def sold(i, pos, wl="", ey=None, br="up", mo=None, la="down", ra="spear", u=.365, R=100, **k):
    """enemy soldier; wl = h hat, s sweater, k socks of pink wool. His right hand holds the spear unless to= is given"""
    o = {q: k.pop(q) for q in ("vis", "flip", "sq", "rot") if q in k}
    e, m = ey or ("dot", "side", "happy", "sideL")[i % 4], mo or ("smile", "o", "smile", "flat")[i % 4]
    L = lambda a: a if isinstance(a, (list, tuple)) else [(0, a)]

    def sp(f):
        g = f if R > 120 else (int(f) + i * 11) % 48          # small ones reuse few poses
        kk = {q: (v(f) if callable(v) else v) for q, v in k.items()}
        if "walk" in kk:
            kk.pop("walk")
            kk.update(lg=walk(f, .62)[0], by=-walk(f, .62)[1])
        return spec(g, i if R > 120 else 0, "soldier", e, br, m, L(la), ARM["spear"] if ra == "spear" else L(ra), blink=False, wl=wl or None, to=kk.pop("to", None) if ra != "spear" else None, ns=None if ra == "spear" else "1", **kk)
    return A(u, pos if callable(pos) else (lambda f: pos if len(pos) == 3 else pos + (0,)), sp, R, **o)


def gen(pos, ey="squint", br="angry", mo="flat", la="hip", ra="hip", u=.42, R=300, scarf=False, **k):
    o = {q: k.pop(q) for q in ("vis", "flip", "sq", "rot") if q in k}
    L = lambda a: a if isinstance(a, (list, tuple)) else [(0, a)]
    return A(u, pos if callable(pos) else (lambda f: pos if len(pos) == 3 else pos + (0,)), lambda f: spec(f, 3, "general", ey, br, mo, L(la), L(ra), blink=False, wl="c" if scarf else None, **{q: (v(f) if callable(v) else v) for q, v in k.items()}), R, **o)


knit_ = lambda f: (.95, 1.35, .07 * sin(f * .9))
torch2 = lambda f: (1.36, .5, .10 * sin(f * 1.1))
knitc = lambda f: (0, 1.45, .07 * sin(f * .9))
torch = lambda f: (1.02, .42, .10 * sin(f * 1.1))
NIGHTK = dict(cannon=CAN, yarn=(-.98, -1.15, .29))

# ================ 1. HOOK
S("01a", 0, "camp", [(0, (-.30, -4.0, 2.15), (-.20, .6, 1.62), 30, -2), (-1, (-.52, -3.7, 2.05), (-.24, .6, 1.67), 30, 1)],
  [gran((-.88, -.62, 0), [(0, "down"), (14, "happy")], la="nl", ra="nr", kn=knit_, tw="0.3", R=340),
   sold(2, (.95, 1.25, .24), ey=[(0, "sideL"), (16, "blink"), (19, "wide")], mo="o", ra="torch", to=torch, tw="-0.5", R=200)],
  cannon=CAN, yarn=(-.98, -1.15, .29), threads=THREAD)
S("01b", 30, "camp", [(0, (.62, -1.0, 2.75), (-.25, 3.0, 1.9), 32, 5), (14, (.35, .1, 2.6), (-.45, 9, 3.2), 32, 3), (-1, (-.45, 14.2, 5.0), (-.25, 24.5, 5.75), 34, -2)],
  [A(.36, lambda f: (1.15, 22.6, 0), lambda f: spec(f, 1, "v4", [(0, "side"), (34, "huge")], "up", [(0, "smile"), (34, "e")], [(0, "down"), (34, "cheek")], [(0, "down"), (34, "cheek")], sw=ph(f, .3) if f > 34 else None, blink=False), 200, sq=sq(34))],
  cannon=CAN)
S("01c", at(1), "camp", [(0, (3.05, -6.6, 1.0), (1.52, -1.9, 1.50), 36, 3), (-1, (2.85, -6.0, 1.1), (1.40, -1.9, 1.52), 36, 0)],
  [sold(1, (1.98, -1.85, 0), ey=[(0, "smirk"), (14, "sideL")], br="cocky", mo="smirk", la="hip", ra="torch", to=torch, flip=lambda f: False, R=240, sq=sq(4))],
  cannon=CAN, props=[("signpost", 1.16, -2.75, ("FIRE", "AT", "SUNRISE"), 20, 1.0, .19)])

# ================ 2. ADORABLE, COLD
FACE = [("happy", "smile", "cheek"), ("happy", "laugh", "chin"), ("wide", "o", "cheek"), ("happy", "smile", "cheek"), ("happy", "o", "chin")]
S("02a", at(2), "camp", [(0, (-1.75, -2.9, 1.75), (-1.45, 1.2, 1.85), 38, -4), (-1, (1.25, -2.7, 1.7), (1.25, 1.2, 1.88), 38, 4)],
  [sold(i, (-2.05 + i * .98, 1.0 + .35 * (i % 2), 0), ey=e, mo=m, la=a, ra=a if a == "cheek" else "down", tw=lambda f, i=i: "%.1f" % (.4 * sin(f * .12 + i)), head=(0, 0, (-9, 8, -5, 10, -8)[i]), R=210, sq=sq(6 + i * 6)) for i, (e, m, a) in enumerate(FACE)],
  tents=((-2.4, 4.4, 1.1, 0), (.6, 4.8, 1.2, 0), (3.2, 4.2, 1.1, 0), (-5.4, 3.4, 1.05, -.25)), town=False, free=3.2)
COLD = dict(sk="b4d6f4")
S("02b", at(3), "camp", [(0, (.9, -4.3, .95), (.15, 0, 1.75), 38, 6), (-1, (.35, -3.3, 1.5), (.02, 0, 1.92), 40, 2)],
  [sold(1, (0, 0, 0), ey="squint", br="up", mo=[(0, "grit"), (26, "frown")], la="fold", ra="fold", head=lambda f: (.035 * sin(f * 2.1), 0, 2 * sin(f * 1.7)), sk="b4d6f4", R=280)] + [sold(i + 2, (-1.5 + 3.0 * i, 1.7, 0), ey="squint", mo="grit", la="fold", ra="fold", sk="c6e0f6", R=150) for i in range(2)],
  tents=((-2.6, 4.0, 1.1, 0), (2.9, 3.8, 1.1, 0)))
S("02c", at(3, 7), "camp", [(0, (.5, -5.3, 1.55), (-.02, 0, 1.72), 38, 3), (-1, (-.05, -4.7, 1.7), (-.05, 0, 1.78), 38, -2)],
  [gran((-.62, -.2, 0), [(0, "down"), (18, "side"), (34, "happy")], mo=[(0, "smile"), (34, "laugh")], kn=knitc, tw=lambda f: tw(f, [(14, 0), (20, .7)]), R=270),
   sold(1, lambda f: (track(f, [(0, (1.15,)), (12, (.72,))])[0], -.05, 0), ey=[(0, "sideL"), (30, "wide")], mo="flat", la=[(0, "down"), (4, "wsp")], ra="down", head=lambda f: (-.2 * ease((f - 2) / 12), 0, -12 * ease((f - 2) / 12)), talk=[(4, 34)], tw="-0.8", sk="b4d6f4", R=270)],
  cannon=(2.6, 1.6, 30, 6))

# ================ 3. THE ARMY WEARS PINK
S("03a", at(4), "camp", [(0, (-.5, -2.15, .40), (-.15, 0, .13), 38, -3), (-1, (.40, -2.0, .34), (.12, 0, .13), 38, 3)],
  [sold(i, (-.64 + .64 * i, .1 * (i % 2)), wl="k", ra="down", la="hip", lg=lambda f, i=i: "w,%.2f,%.2f" % ((int(f) // 2 * 2 * .55 + i * 2) % 6.28, .34), R=260) for i in range(3)], yarn=(.46, -.70, .14), free=2.5)
S("03b", at(5), "camp", [(0, (.5, -4.5, .9), (0, 0, 1.55), 36, 5), (-1, (.1, -4.0, 1.0), (0, 0, 1.62), 36, -2)],
  [sold(0, (-.58, 0, 0), wl="sk", ey="happy", mo="laugh", la=[(0, "down"), (3, "out")], ra=[(0, "down"), (3, "out")], sq=sq(3, 14), R=260), sold(1, (.80, .25, 0), wl="sk", ey=[(0, "down"), (12, "happy")], mo="smile", la="belly", ra="belly", R=260, sq=sq(12))],
  tents=((-2.6, 4.0, 1.1, 0), (2.9, 3.8, 1.1, 0)), free=2.5)
RING = [(1.9 * cos(a), 1.0 + 1.35 * sin(a)) for a in (math.radians(d) for d in range(-10, 195, 26))]
NFL = {"fl": ("flame", (1.15,), lambda f: ((.25, .85, .12), (0, .06 * sin(f * .5), f * .3), 1 + .12 * sin(f * .8)))}
LINK = [((x0, y0 - .05, .95), (x1, y1 - .05, .95), .28, .02) for (x0, y0), (x1, y1) in zip(RING, RING[1:])]
S("03c", at(6), "campnight", [(0, (-1.9, -3.4, 1.1), (-.9, .2, 1.45), 34, -4), (-1, (.4, -7.6, 4.3), (.1, 1.6, .9), 34, 2)],
  [gran((-1.25, -.75, 0), "down", kn=knitc, R=210)] + [sold(i, p, wl="hsk", ey=("happy", "dot", "smirk")[i % 3], mo="smile", ra="down", la=("hip", "down")[i % 2], R=130) for i, p in enumerate(RING)]
  + [sold(i + 3, (-3.3 + .95 * i, 3.1 + .5 * (i % 2)), wl="hsk", R=80, ra="spear") for i in range(8)],
  fire=(.25, .85), mv=NFL, yarn=(-1.75, -1.35, .29), threads=LINK + [((-1.72, -1.35, .55), (-1.22, -.80, 1.15), .12)], tents=((-2.4, 5.2, 1.2, 0), (2.7, 5.0, 1.2, 0), (-4.9, 3.2, 1.2, -.2), (4.9, 2.6, 1.2, .2)), free=4.5)
S("03d", at(7), "campnight", [(0, (2.6, -6.4, 3.3), (.35, 1.0, 1.9), 32, -3), (-1, (2.55, -4.9, 2.0), (1.35, -1.2, 1.75), 34, 3)],
  [sold(1, (1.98, -1.85, 0), wl="hsk", ey=[(0, "smirk"), (9, "blink"), (12, "sideL")], br="flat", mo=[(0, "o"), (8, "flat")], la="hip", ra="torch2", to=torch2, flip=lambda f: True, R=240)],
  cannon=CAN)

# ================ 4. THE VILLAGE
S("04a", at(8), "snowtown", [(0, (1.3, -6.6, 4.9), (.15, .2, 1.15), 36, 4), (-1, (-.5, -5.6, 4.3), (0, .2, 1.3), 36, -3)],
  [A(.36, lambda f, i=i, x=x, y=y: (x, y, 0), lambda f, i=i, r=r: spec(f, i, r, ("sideL", "wide", "happy")[i % 3] if r != "v6" else "wide", "up", ("frown", "e", "frown")[i % 3], [(0, "beg")], [(0, "beg")], by=.10 * abs(sin(f * .35 + i)), blink=False), 190)
   for i, (x, y, r) in enumerate(((0, -.9, "v6"), (-1.05, -.2, "v3"), (1.05, -.1, "v5"), (-.5, 1.0, "v0"), (.62, 1.1, "v4"), (-1.75, 1.5, "v2"), (1.8, 1.5, "v3")))], enemy=False)
BOOM = 9
S("04b", at(9), "snowtown", [(0, (-.5, -4.8, 1.5), (0, 0, 1.72), 36, -3), (BOOM, (-.35, -4.6, 1.5), (0, 0, 1.72), 36, -2), (-1, (.15, -3.6, 1.7), (0, 0, 1.78), 38, 2)],
  [A(.36, lambda f: (0, .62, 0), lambda f: spec(f, 1, "v6", [(0, "wide"), (BOOM + 5, "blink"), (BOOM + 8, "dot")], [(0, "up"), (BOOM + 6, "flat")], [(0, "o"), (BOOM + 6, "flat")], [(0, "down")], [(0, "down")], blink=False), 280, vis=lambda f: f >= BOOM)],
  enemy=False, shake=(BOOM, BOOM + 10, .07),
  mv={"w0": ("snowwall", (0, 0, 1.84, -1), lambda f: ((0, 0, 0), (0, 0, 0), 1) if f < BOOM else None), "w1": ("snowwall", (0, 0, 1.84, .62), lambda f: ((0, 0, 0), (0, 0, 0), 1) if f >= BOOM else None),
      "ball": ("ball", (0, 0, 0, .27, "FERRO"), lambda f: None if not BOOM <= f < BOOM + 6 else ((.25 * (f - BOOM), -.9 * (f - BOOM), 1.84 + .05 * (f - BOOM)), (f, 0, 0), 1)),
      **{"s%d" % k: ("chunk", (.17 + .05 * (k % 3),), (lambda k: lambda f: None if not BOOM <= f < BOOM + 16 else ((.9 * sin(k * 2.4) * (f - BOOM) * .11, -.14 * (f - BOOM) - .3, 1.84 + .9 * cos(k * 2.4) * (f - BOOM) * .09 - .012 * (f - BOOM) ** 2), (f * .4 + k, f * .3, k), 1))(k)) for k in range(7)}})
ROW = (("v0", -1.12), ("v4", 0), ("v3", 1.12))
S("04c", at(10), "snowtown", [(0, (.9, -5.0, 1.25), (.2, 12, 4.1), 36, 3), (26, (.45, -4.7, 1.5), (.15, 12, 4.0), 36, 0), (36, (.1, -3.7, 1.75), (0, 0, 2.0), 38, 0), (-1, (.05, -3.3, 1.8), (0, 0, 2.02), 38, -3)],
  [A(.37, lambda f, x=x: (x, .0 if x else -.15, 0), lambda f, r=r, x=x: spec(f, 2, r, "huge", "up", "e", [(0, "down"), (29, "out" if not x else "down")], [(0, "down"), (29, "out" if not x else "down")], bk="1" if x or f < 28 else None, sw=ph(f, .3) if not x and f > 28 else None, head=(0, 0, 4 * sin(f * .1 + x)), blink=False), 250, sq=sq(28) if not x else None) for r, x in ROW]
  + [sold(i, (-5.5 + 1.8 * i, 27.5 + (i % 2), 0), wl="hsk", u=.62, R=75, ey="happy", mo="smile") for i in range(7) if i not in (3,)])

# ================ 5. THE GENERAL
STAGE = dict(tents=((0, 3.75, 1.5, 0), (-3.3, 3.9, 1.1, 0), (3.4, 3.7, 1.1, 0)), free=3.2)
S("05a", at(11), "campnight", [(0, (.5, -6.9, .55), (.05, 0, 1.75), 32, 6), (-1, (.05, -6.5, .5), (0, -2.6, 1.8), 32, -3)],
  [gen(lambda f: (0, lin(f, [(0, (.9,)), (30, (-2.9,))])[0]), lg=lambda f: walk(f, .55, .6)[0] if f < 30 else SM, by=lambda f: -walk(f, .55)[1] if f < 30 else 0, la=[(0, "down"), (29, "hip")], ra=[(0, "down"), (29, "hip")], sq=sq(30), R=300)]
  + [sold(i, (s * (1.35 + .1 * j), -1.9 + 1.15 * j), wl="hsk", ey="wide", mo="e", la="down", ra="salute" if s > 0 else "salute", R=140, sq=sq(6 + 3 * j)) for i, (s, j) in enumerate([(s, j) for j in range(3) for s in (-1, 1)])], flash=True, **STAGE)
S("05b", at(12), "campnight", [(0, (.35, -3.9, 1.35), (.05, 0, 2.15), 40, -6), (-1, (.15, -3.3, 1.45), (.03, 0, 2.18), 42, -2)],
  [gen((0, 0), [(0, "squint"), (8, "wide")], la="hip", ra=[(0, "hip"), (4, "point")], talk=[(2, 26)], tw="0.3", sq=sq(4), R=300)] + [sold(i, (-1.12 + 2.3 * i, 1.4, .26), wl="hsk", ey="side" if i == 0 else "sideL", mo="e", R=170, ra="down") for i in range(2)], **STAGE)
S("05c", at(13), "campnight", [(0, (.35, -3.3, 2.95), (0, 0, 1.62), 40, 3), (-1, (.1, -2.9, 2.75), (0, 0, 1.68), 40, -2)],
  [gran((0, 0, 0), [(0, "down"), (9, "blink"), (12, "dot")], br=[(0, "flat"), (12, "up")], mo="flat", kn=lambda f: (0, 1.5, .07 * sin(f * .9) if f < 9 else 0), head=lambda f: (0, -.04 * ease((f - 9) / 6), 0), R=330)], free=3, fire=(1.5, 2.2), mv={"fl": ("flame", (1.0,), lambda f: ((1.5, 2.2, .1), (0, 0, f * .3), 1 + .12 * sin(f * .8)))})
TAPE = [((-.06, -.26, 1.87), (.26, -.38, 1.80), .03, .032, "ffd24a"), ((.26, -.38, 1.80), (.78, -.36, 1.80), .07, .032, "ffd24a"), ((-.06, -.26, 1.87), (-.10, -.28, 1.30), -.02, .032, "ffd24a")]
S("05d", at(14), "campnight", [(0, (.3, -5.5, 1.45), (-.10, 0, 1.80), 38, 2), (-1, (-.3, -4.9, 1.6), (-.04, 0, 1.86), 38, -2)],
  [gran((-.74, -.14, .5), [(0, "side"), (16, "down"), (24, "side")], br="flat", mo="smirk", la="rope", ra="rope", tw="0.8", R=270),
   gen((.52, 0), [(0, "huge"), (20, "sideL")], "up", [(0, "o"), (20, "frown")], la="down", ra="down", sq=sq(2), R=300, sw=lambda f: ph(f, .25))],
  threads=TAPE, props=[("crate", -.74, -.05, .9, .6, .5)], **STAGE)
S("05e", at(15), "campnight", [(0, (-.5, -4.3, 1.55), (0, 0, 1.95), 38, -5), (24, (-.2, -4.0, 1.6), (0, 0, 1.98), 38, -2), (31, (.1, -3.1, 1.75), (0, 0, 2.05), 40, 2), (-1, (.15, -2.9, 1.8), (0, 0, 2.08), 40, 5)],
  [gen((0, 0), [(0, "down"), (14, "huge"), (27, "sideL"), (36, "happy")], [(0, "up")], [(0, "o"), (27, "smirk"), (36, "smile")], la="hip", ra=[(0, "down"), (26, "up"), (34, "belly")], scarf=True, sk=lambda f: "fde3df" if f > 27 else None, sq=sq(1, 27), R=300)]
  + [sold(i, (-1.25 + 2.5 * i, 1.4), wl="hsk", ey="happy", mo="smile", R=170, ra="down", la="cheek") for i in range(2)], **STAGE)

# ================ 6. SUNRISE
GS = dict(scarf=True)
S("07a", at(17), "campdawn", [(0, (-.9, -7.4, .55), (-.1, 0, 2.3), 32, -5), (-1, (-.55, -6.9, .6), (-.48, 0, 2.35), 32, 1)],
  [gen((-.95, -2.9), [(0, "squint"), (36, "wide")], la="hip", ra=[(0, "down"), (30, "sword")], sd=lambda f: (1.35, -.05, 8 + 4 * sin(f * .3)) if f >= 36 else None, sq=sq(30), R=300, **GS),
   sold(1, (2.0, -1.85, 0), wl="hsk", ey="wide", mo="e", ra="torch", to=torch, flip=lambda f: True, R=200)], cannon=CAN)
S("07b", at(18), "campdawn", [(0, (-.85, -6.1, 1.5), (-.95, -2.9, 2.2), 38, 3), (-1, (-.95, -5.7, 1.5), (-1.0, -2.9, 2.2), 38, 4)],
  [gen((-.95, -2.9), "huge", "angry", "scream", la="up", ra="sword", sd=lambda f: (1.35, -.05, 14), R=340, **GS)], cannon=CAN, flash=True, shake=(0, 12, .04))
TILT = math.radians(-84)
PF = at(19, 4) - at(19)               # the "pff"


def hatm(f):
    s = track(f, [(4, (1,)), (15, (1.38,)), (PF - 3, (1.50,)), (PF + 3, (.86,)), (PF + 9, (1.05,)), (PF + 14, (1,))])[0]
    s += .025 * sin(f * 2.2) if 12 < f < PF - 2 else 0
    return MUZ, (TILT, .05 * sin(f * 1.3) if 12 < f < PF else 0, math.radians(18)), (s, s, 1 + (s - 1) * .8)


def smoke(k):
    def g(f):
        t = (f - PF - 2 * k) / 26
        return None if t <= 0 or t >= 1 else ((MUZ[0] - .28 - .10 * k - .35 * t, MUZ[1] + .55, MUZ[2] + .80 + .22 * k * t + .55 * t), (0, t, 0), (.5 + 1.1 * t) * min(1, (1 - t) * 3))
    return g


S("08", at(19), "campdawn", [(0, (-2.6, -3.1, 1.5), (-.62, 1.0, 1.75), 34, 0), (PF - 2, (-2.35, -2.9, 1.55), (-.60, 1.1, 1.8), 34, 0), (-1, (-2.35, -2.95, 1.6), (-.62, 1.1, 1.9), 34, 0)],
  [gran((-1.45, .25, 0), [(0, "side"), (12, "squint"), (PF + 2, "happy")], "up", [(0, "smile"), (12, "flat"), (PF + 2, "smile")], la=[(0, "down"), (10, "ears"), (PF + 5, "belly")], ra=[(0, "down"), (10, "ears"), (PF + 5, "belly")], tw="0.5", R=300)],
  cannon=CAN, hat=False, mv={"hat": ("hat", (0.0,), hatm), **{"p%d" % k: ("puff", (.17,), smoke(k)) for k in range(3)}}, tents=((3.4, 5.0, 1.2, 0), (5.4, 4.2, 1.2, 0)), shake=(4, PF, .012))
S("08b", at(19) + PF + 20, "campdawn", [(0, (-.55, -6.3, 1.75), (-.95, -2.9, 2.15), 36, 0), (-1, (-.60, -6.0, 1.78), (-.95, -2.9, 2.15), 36, 0)],
  [gen((-.95, -2.9), [(0, "dot"), (6, "blink"), (9, "dot")], "flat", "flat", la="hip", ra="sword", sd=lambda f: (1.35, -.05, 14 + 40 * ease((f - 4) / 14)), R=320, sk="fdf6ec", **GS)], cannon=CAN)

# ================ 7. THE TRICK
S("09a", at(20), "campdawn", [(0, (-.1, -4.5, 1.9), (-.45, .2, 1.75), 36, 3), (-1, (-.65, -3.5, 2.0), (-.72, .0, 1.84), 36, -2)],
  [gran((-.88, -.62, 0), [(0, "down"), (14, "smirk"), (34, "blink"), (38, "smirk")], [(0, "up"), (14, "cocky")], [(0, "smile"), (14, "smirk")], la="hip", ra=[(0, "belly"), (10, "pat")], tw="0.2", sq=sq(14), R=340)], cannon=CAN)
S("09b", at(21), "campdawn", [(0, (-2.2, -4.9, 2.1), (-2.2, 0, 1.75), 36, -2), (12, (-1.7, -4.9, 2.1), (-1.6, 0, 1.75), 36, 0), (-1, (1.2, -4.3, 2.1), (1.35, 0, 1.98), 36, 2)],
  [sold(1, (1.75, 1.2, 1.05), wl="hsk", ey=[(0, "down"), (30, "huge")], mo=[(0, "flat"), (30, "o")], ra="torch", to=torch, la="cheek", R=200, sq=sq(30))], props=[("cutcannon", 2.0, 0, 1.72, 1.55)], mv={"hat": ("hat", (0.0,), lambda f: ((2.0 - 2.7 * 1.55, 0, 1.72), (math.radians(-90), 0, math.radians(90)), 1.55))}, town=False, tents=((-2.6, 5.5, 1.2, 0), (1.0, 5.2, 1.3, 0), (4.4, 5.0, 1.2, 0)), free=4.5)
CH = at(23) - at(22)                   # "Charge!"
STEAM = lambda f: "%.2f" % ((int(f) // 2 * 2 * .05) % 1)
S("10a", at(22), "campdawn", [(0, (-.1, -4.4, 1.35), (.05, 0, 2.1), 38, -3), (CH, (-.1, -4.2, 1.35), (.05, 0, 2.12), 38, -3), (-1, (.2, -3.9, 1.5), (.12, 0, 2.12), 38, 2)],
  [gen((0, 0), "huge", "angry", [(0, "grit"), (CH, "scream")], la=[(0, "hip"), (CH, "up")], ra=[(0, "hip"), (CH, "swpoint")], sd=lambda f: (2.2, .85, 72) if f >= CH + 3 else None, sk="f4775c", st=STEAM, head=lambda f: (.05 * sin(f * 1.9), 0, 3 * sin(f * 1.3)), sq=sq(CH), R=300, **GS)] + [sold(i, (-1.35 + 3.9 * i, 1.6), wl="hsk", ey="wide", mo="e", R=150) for i in range(2)],
  town=False, tents=((-2.6, 4.4, 1.2, 0), (2.8, 4.2, 1.2, 0)))
ARMY = [(x * .92 + .3 * (r % 2) - .15, r * 1.05 + .06 * x) for r in range(4) for x in range(-3, 4)]
ROPES = [((x0, y0 - .06, .62), (x1, y1 - .06, .62), .22, .02) for (x0, y0), (x1, y1) in zip(ARMY, ARMY[1:]) if x1 > x0]
S("10b", at(24), "campdawn", [(0, (.7, -3.9, .5), (.1, .4, 1.35), 32, 6), (-1, (.2, -3.6, .45), (0, .4, 1.4), 32, -3)],
  [sold(i, lambda f, x=x, y=y: (x, y - .55 * ease((f - 12) / 12), 0), wl="hsk", ey="squint" if i % 3 else "wide", br="angry", mo="grit" if i % 2 else "scream", lg=lambda f: "w,%.2f,0.75" % (.2 + 1.5 * ease((f - 10) / 12)), R=170 if y < 1 else 110, sq=sq(24)) for i, (x, y) in enumerate(ARMY)],
  threads=ROPES, town=False, tents=((-3.2, 6.4, 1.3, 0), (0, 6.8, 1.4, 0), (3.3, 6.4, 1.3, 0)), free=4.5)


def fall(i, x, y, t0=3):
    a = t0 + (x + 3) * 2.3 + y * 1.6
    sgn = -1
    def r(f):
        t = max(0, (f - a) / 9)
        return sgn * (86 * min(1, t * t) + (5 * sin((t - 1) * 9) * math.exp(-(t - 1) * 3) if t > 1 else 0))
    return dict(rot=r, pos=lambda f: (x, y - .55, .30 * ease((f - a) / 9)), a=a)


def fallen(i, x, y, **k):
    q = fall(i, x, y)
    return sold(i, q["pos"], wl="hsk", ey=[(0, "wide"), (max(1, int(q["a"])), "huge")], mo=[(0, "o"), (max(1, int(q["a"])), "scream")], rot=q["rot"], la=[(0, "down"), (max(1, int(q["a"])), "up")], R=130, **k)


S("10c", at(25), "campdawn", [(0, (-.5, -5.4, 2.1), (0, .8, .95), 32, 3), (-1, (.3, -5.9, 3.6), (.1, .8, .25), 32, -3)],
  [fallen(i, x, y) for i, (x, y) in enumerate(ARMY)], threads=ROPES, town=False, tents=((-3.2, 6.4, 1.3, 0), (0, 6.8, 1.4, 0), (3.3, 6.4, 1.3, 0)), free=4.5, shake=(14, 34, .03))

# ================ 8. ONE THREAD
LIE = dict(town=False, tents=((-3.2, 6.4, 1.3, 0), (0, 6.8, 1.4, 0), (3.3, 6.4, 1.3, 0)), free=4.5)
S("11a", at(26), "campdawn", [(0, (-.9, -1.9, .62), (-.5, 0, .10), 38, -3), (-1, (.1, -1.8, .55), (.1, 0, .10), 38, 0)],
  [sold(i, (-.95 + .95 * i, .1 * (i % 2)), wl="k", ra="down", la="down", R=260, sq=sq(4 + 4 * i)) for i in range(3)], threads=[((-.95 + .95 * i + .12, -.12, .27), (-.95 + .95 * (i + 1) - .12, -.12, .27), .18, .024) for i in range(-1, 3)] + [((-.95 + .95 * i - .12, -.12, .27), (-.95 + .95 * i + .12, -.12, .27), .04, .024) for i in range(3)], flash=True, **LIE)
S("11b", at(26, 3), "campdawn", [(0, (-.5, -2.7, 2.7), (-.2, 0, 1.12), 36, 0), (-1, (.6, -2.6, 2.6), (.5, 0, 1.15), 36, 0)],
  [sold(i, (-.95 + .95 * i, .1 * (i % 2)), wl="hsk", ey="down", mo="o", ra="down", la="down", R=260, sq=sq(2 + 3 * i)) for i in range(3)], threads=[((-1.9, -.14, 1.0), (-.95, -.14, .95), .1, .024), ((-.95, -.14, .95), (0, -.04, .95), .25, .024), ((0, -.04, .95), (.95, -.14, .95), .25, .024), ((.95, -.14, .95), (2.1, -.14, 1.1), .2, .024)], **LIE)
S("11c", at(26, 5), "campdawn", [(0, (.45, -3.1, 1.5), (.30, 0, 1.22), 38, 0), (-1, (.25, -2.8, 1.4), (.24, 0, 1.18), 38, 0)],
  [gen((0, 0), [(0, "down"), (8, "huge")], "up", [(0, "flat"), (8, "e")], la="down", ra="down", sq=sq(8), R=320, **GS)], threads=[((.27, -.10, 1.02), (2.0, -.3, .9), .32, .034)], **LIE)
HEAP = [(-1.3 + .62 * (i % 5) + .25 * (i // 5 % 2), .2 + .85 * (i // 5)) for i in range(15)]
ZIG = [((x0, y0 - .15, .75), (x1, y1 - .15, .75), .18, .024) for (x0, y0), (x1, y1) in zip(HEAP, HEAP[1:])]


def lying(i, x, y):
    s = -1 if i % 2 else 1
    return sold(i, (x - s * .8, y, .30), wl="hsk", ey=("huge", "wide", "squint")[i % 3], mo=("o", "e", "frown")[i % 3], la=("up", "out")[i % 2], ra="out", rot=lambda f: -s * (84 + 3 * sin(f * .3 + i)), R=120)


S("11d", at(26, 7), "campdawn", [(0, (.1, -3.4, 2.4), (-.3, .9, .6), 32, -4), (-1, (.9, -6.9, 6.2), (.2, .5, .6), 32, 3)],
  [lying(i, x, y) for i, (x, y) in enumerate(HEAP)] + [gran((1.75, -1.9, 0), "smirk", "cocky", "smirk", la="rope", ra="hip", flip=lambda f: False, R=190)],
  threads=ZIG + [((HEAP[0][0], HEAP[0][1] - .15, .75), (1.05, -1.18, 1.10), .25, .036)], **LIE)

# ================ 9. SHE PULLS
GP = (1.05, -1.6)
S("12", at(27), "campdawn", [(0, (1.5, -5.4, 1.6), (.75, -1.6, 1.75), 38, 4), (-1, (1.15, -4.9, 1.75), (.85, -1.6, 1.82), 38, -2)],
  [gran((*GP, 0), [(0, "smirk"), (16, "happy")], "cocky", [(0, "smirk"), (16, "smile")], la=[(0, "rope"), (4, "show")], ra="hip", R=320, sq=sq(6, 18))] + [lying(i, x - .3, y + 1.4) for i, (x, y) in enumerate(HEAP[:8])],
  threads=[((-2.6, .2, .6), (GP[0] - .70, GP[1] - .1, 1.62), .45, .034), ((GP[0] - .72, GP[1] - .12, 1.64), (GP[0] - .60, GP[1] - .12, 1.16), .03, .034)], **LIE)
PUL = at(28, 6) - at(28)
JERK = lambda f: ease((f - PUL) / 8)


def gather(f):
    t = (f - PUL - 2) / 12
    return None if t <= 0 else ((-1.35, 1.4, .15 + 1.0 * min(1, t) + .35 * max(0, sin(min(1, t / 1.6) * pi))), (f * .35, f * .22, f * .4), .25 + .75 * ease(t) * (1 + .08 * sin(t * 9) * math.exp(-t)))


S("13", at(28), "campdawn", [(0, (1.2, -7.0, 1.3), (-.1, .3, 1.5), 34, -3), (PUL - 2, (.9, -6.9, 1.3), (-.1, .3, 1.5), 34, -1), (-1, (.80, -8.1, 1.5), (.20, .3, 1.50), 34, 0)],
  [gran((.98, -1.3, 0), [(0, "down"), (12, "smirk"), (PUL, "squint")], [(0, "up"), (12, "cocky"), (PUL, "angry")], [(0, "smile"), (12, "smirk"), (PUL, "grit")], la="rope", ra=[(0, "down"), (8, "rope")], flip=lambda f: False, rot=lambda f: 7 * ease((f - 8) / 8) * (1 - JERK(f)) - 24 * JERK(f), lg=lambda f: "s,%.2f" % (.05 + .45 * JERK(f)), sq=sq(PUL), R=270)]
  + [sold(i, lambda f, x=x, y=y, i=i: (x - .4 - (x + .95) * ease((f - PUL) / 7), y + .8, .30 + .5 * ease((f - PUL) / 7)), wl="hsk", ey="huge", mo="scream" if i % 2 else "o", la="up", ra="out", rot=lambda f, i=i: (84 if i % 2 else -84) + 200 * ease((f - PUL) / 9), vis=lambda f: f < PUL + 8, R=120) for i, (x, y) in enumerate(HEAP[:10])],
  mv={"bl": ("armyball", (1.15,), gather), "t0": ("thread", ((-1.3, .9, .9), (.28, -1.42, 1.36), .12), lambda f: ((0, 0, 0), (0, 0, 0), 1) if f < PUL + 3 else None),
      "t1": ("thread", ((-.45, 1.0, 1.25), (.89, -1.42, 1.53), .02), lambda f: ((0, 0, 0), (0, 0, 0), 1) if f >= PUL + 3 else None)}, shake=(PUL, PUL + 14, .05), **LIE)
slope = lambda y: -3.2 * max(0, min(1, (y - 3.2) / 8.8)) ** 2 * (3 - 2 * max(0, min(1, (y - 3.2) / 8.8)))


def roll(f):
    y = 2.6 + 9.5 * (f / 32) ** 1.7
    return (-.25, y, slope(y) + 1.42), (-(y - 2.6) / 1.45, 0, 0), 1.0


S("14a", at(29), "campdawn", [(0, (.9, -3.6, 3.0), (-.3, 5, .9), 32, -4), (-1, (.5, -3.0, 3.3), (-.3, 9, -.8), 32, 3)],
  [gran((.95, -.3, 0), "happy", la="hip", ra=[(0, "down"), (8, "high")], bk="1", R=260, sq=sq(8))], mv={"bl": ("armyball", (1.45,), roll)})
Q = at(29, 7) - at(29)
hill = lambda y: 7.0 * max(0, min(1, (y - 16) / 13)) ** 2 * (3 - 2 * max(0, min(1, (y - 16) / 13)))


def down(f):
    y = lin(f, [(0, (23.0,)), (42, (3.1,)), (54, (1.7,))])[0]
    return (.1, y, hill(y) + 1.5 + .25 * abs(sin(f * .33)) * (f < 42)), ((23 - y) / 1.5, 0, 0), 1.05


S("14b", at(29) + 36, "snowdawn", [(0, (-.5, -5.6, .9), (.1, 10, 3.2), 32, 4), (38, (-.2, -5.2, .9), (.1, 3, 2.1), 32, 0), (-1, (0, -5.0, 1.1), (.1, 2, 2.0), 32, -3)],
  [A(.36, lambda f, s=s, j=j: (s * track(f, [(16 + 3 * j, (.7,)), (26 + 3 * j, (1.75 + .5 * j,))])[0], 1.0 + 1.6 * j, .35 * sin(pi * max(0, min(1, (f - 16 - 3 * j) / 10)))), lambda f, i=i: spec(f, i, ("v0", "v4", "v3", "v5")[i], [(0, "wide"), (33, "happy")], "up", [(0, "scream"), (33, "laugh")], [(0, "up")], [(0, "up")], bk="1" if f < 6 else None, blink=False), 180) for i, (s, j) in enumerate(((-1, 0), (1, 0), (-1, 1), (1, 1)))]
  + [A(.41, lambda f: (.1, down(f)[0][1] + .25, down(f)[0][2] + .25), lambda f: spec(f, 3, "general", "huge", "up", [(0, "scream"), (45, "flat")], [(0, "up")], [(0, "up")], head=(0, 0, 10 * sin(f * .6) if f < 45 else 0), blink=False), 240)],
  mv={"bl": ("armyball", (1.5,), down)}, shake=(24, 46, .05))

# ================ 10. SPRING
SPR = dict(cannon=CAN, yarn=(-.98, -1.15, .29), props=[("bird", MUZ[0] - .18, MUZ[1] + .74, MUZ[2] + 1.0, 1.5)], tents=())
S("15a", at(30), "spring", [(0, (-1.9, -4.9, .45), (-.1, .8, 1.25), 32, -5), (-1, (-1.55, -3.9, 2.0), (-.05, 1.0, 1.85), 34, 2)], [A(.355, lambda f: (-.95, 3.0, 0), lambda f: spec(f, 1, "v4", "happy", "up", "smile", [(0, "hip")], [(0, "up")], blink=False), 150)], flash=True, **SPR)
KG = dict(la=ARM["nl"], ra=ARM["nr"], u=.375, ks="1", tw="0.3")
S("15b", at(31), "spring", [(0, (-.62, -2.05, 1.15), (-.55, -.6, .95), 38, 0), (3, (-.62, -2.1, 1.18), (-.55, -.6, .98), 38, 0), (16, (-.78, -3.15, 1.65), (-.72, -.6, 1.62), 38, 0), (-1, (-.80, -3.3, 1.68), (-.74, -.6, 1.64), 38, 0)],
  [gen((-.88, -.62), "down", "flat", "flat", kn=lambda f: (.95, 1.35, .09 * sin(f * 1.1)), R=430, **KG)], threads=THREAD, **SPR)
S("15c", at(32), "spring", [(0, (-.46, -4.15, 2.15), (-.36, .6, 1.38), 30, 0), (-1, (-.56, -3.95, 2.10), (-.38, .6, 1.40), 30, 0)],
  [gen((-1.0, -.62), [(0, "down"), (26, "sideL"), (30, "side"), (42, "down")], [(0, "angry"), (26, "up")], [(0, "flat"), (26, "e"), (42, "flat")], kn=lambda f: (.95, 1.35, .07 * sin(f * .9) * (f < 26 or f > 42)), **KG, sw=lambda f: ph(f, .25) if f > 24 else None, R=330),
   gran((.92, 1.25, .58), [(0, "sideL"), (22, "squint"), (40, "smirk")], [(0, "flat"), (22, "angry"), (40, "cocky")], [(0, "flat"), (40, "smirk")], la="fold", ra="fold", tw="-0.4", R=220, sq=sq(22))], threads=[((-.95, -1.15, .55), (-.64, -.66, 1.15), .10)], **SPR)
build()
