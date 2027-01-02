"""This man is nailing his dinner table to the ceiling (2/1/2027). Shots follow ceiling/voice/words.json. New: the camera turns upside down (roll 180, spin=True keeps people with the world)."""
import json, os
from recita import *

PAUSE = {5: 8, 11: 12, 20: 14, 21: 50}    # silence after a sentence, to cut into the voice too
WORDS, SENT = [], [[]]
for w in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "ceiling", "voice", "words.json"))):
    i = len(SENT) - 1
    add = sum(v for k, v in PAUSE.items() if k < i)
    SENT[-1].append((w["start"] * 24 + add, w["end"] * 24 + add, w["word"]))
    WORDS.append(SENT[-1][-1])
    if w["word"].rstrip('"')[-1] in ".!?":
        SENT.append([])
at = lambda i, w=0: round(SENT[i][w][0])
END = round(WORDS[-1][1]) + 46


def caption(a, b):
    ws, out = [w for w in WORDS if a - 2 <= w[0] < b - 2], []
    while ws:
        two = len(ws) > 1 and len(ws[0][2]) + len(ws[1][2]) < 13 and ws[0][2][-1] not in ".,?!:\""
        out.append((max(0, round(ws[0][0] - a)), " ".join(w[2] for w in ws[:1 + two])))
        ws = ws[1 + two:]
    return out


PLAN = []


def S(name, start, set_, cam, actors, **kw):
    PLAN.append((name, start, set_, cam, actors, kw))


def build():
    for i, (name, a, set_, cam, actors, kw) in enumerate(PLAN):
        n = (PLAN[i + 1][1] if i + 1 < len(PLAN) else END) - a
        cam = [((n if k[0] == -1 else k[0]),) + tuple(k[1:]) for k in cam]
        shot(name, n, set_, cam, actors, cap=caption(a, a + n), **kw)
        SH[name]["cap1"] = True


ARM.update(nail=(.66, 1.2, 1.35, .35, 1.25, -.75), lift=(.66, 1.15, 1.45, .2, 1.1, -1.35), paper=(.66, 1.2, 1.35, 1.9, 1.02, 1.75), show=(.72, 1.25, 1.5, 1.25, 1.9, .75), ground=(.72, 1.25, 1.55, 2.2, 1.55, 3.45), ground2=(.72, 1.25, 1.3, 2.2, 1.1, 3.2),
           hand=(.68, 1.25, 1.1, 2.0, 1.50, 2.2), frame=(.66, 1.2, 1.25, .9, 1.75, .35), salute=(.72, 1.25, 1.5, .55, .85, -.38), grip=(.72, 1.25, 1.3, 2.3, .60, 3.42), cheek=(.62, 1.2, 1.25, 1.5, .78, .62))


def P(role, pos, ey="dot", br="up", mo="flat", la="down", ra="down", u=.37, R=250, seed=2, **k):
    o = {q: k.pop(q) for q in ("vis", "flip", "sq", "rot", "shadow") if q in k}
    L = lambda a: a if isinstance(a, (list, tuple)) else [(0, a)]
    if k.pop("walk", 0):
        k.update(lg=lambda f: walk(f)[0], by=lambda f: -walk(f)[1])
    return A(u, pos if callable(pos) else (lambda f: pos if len(pos) == 3 else pos + (0,)), lambda f: spec(f, seed, role, ey, br, mo, L(la), L(ra), blink=False, **{q: (v(f) if callable(v) else v) for q, v in k.items()}), R, **o)


# ---------------- the room, before and after
UP, ON = (lambda *a: ("upturned",) + a), (lambda *a: ("floored",) + a)
TAB, BED = (.48, -.15), (-1.08, 1.2)
CEIL = [UP("table", *TAB, 0), UP("rug", .48, .05, 0)]
SHELF, CLOCK = ("shelf", -.35, 1.95), lambda h, m: ("clock", 1.09, 2.36, 3.1, h, m)
BEFORE = CEIL + [UP("chair", 1.66, -.25, 1.3), ON("stepladder", -.72, -.62, 0, 1.08), ON("bed", -1.0, 1.66, pi / 2), ON("nailbox", .0, -1.5), ON("chair", 1.38, -1.1, -2.5, False), CLOCK(11, 55), SHELF]
AFTER = CEIL + [UP("chair", 1.55, -.15, 1.45), UP("chair", -.55, .15, -1.45), UP("bed", *BED, pi / 2), ("flipwall", "shelf", -.35, 1.95, -.35, 1.95), CLOCK(12, 0), ("turned", "chandelier", -1.45, -.7, .01, 0)]
TOP = 3.93                                 # feet on the ceiling
FLAME = {"fl": ("flame", (1.0,), lambda f: ((TAB[0], TAB[1] - .1, 2.62), (pi, .10 * sin(f * .7), f * .3), .17 + .02 * sin(f * 1.1)))}
NAIL = lambda f: "1.25,-.75,%d" % (22 + 30 * abs(sin(f * .35)))
HUNG = dict(rot=lambda f: 180, shadow=False)
READ = dict(la="paper", ra="paper", np="0,1.75", **HUNG)
HOLE = dict(leaf="mv")
LEAF = lambda g: {"door": ("doorleaf", (), lambda f: ((1.68, 2.44, 0), (0, 0, -math.radians(g(f))), 1))}

# ================ 1. HE NAILS
S("01a", 0, "room", [(0, (-.25, -6.3, 1.45), (.12, 0, 2.06), 37, 4), (-1, (-.05, -5.6, 1.35), (.12, 0, 2.12), 37, 1)],
  [P("banker", lambda f: (2.35 - f * .006, 10.6 - f * .04), "squint", "angry", "smirk", "hip", "show", walk=1, pp="1.9,.75", R=150, seed=5), P("hero", (-.72, -.78, 1.16), "side", "cocky", "smirk", "hip", "nail", hm=NAIL, tw="0.3", R=300)], props=BEFORE)
S("01b", at(0, 4), "room", [(0, (.10, -4.3, 2.3), (-.30, -.4, 2.98), 38, -4), (-1, (-.15, -3.9, 2.4), (-.36, -.4, 3.02), 38, 2)],
  [P("hero", (-.72, -.78, 1.16), [(0, "side"), (22, "happy")], "cocky", "grit", "hip", "nail", hm=NAIL, tw="0.4", R=330)], props=BEFORE, shake=(4, 30, .012))
S("02a", at(1), "room", [(0, (.75, -5.0, .9), (.92, -.3, 2.3), 36, 5), (-1, (.95, -4.6, .95), (.96, -.3, 2.36), 36, -2)],
  [P("hero", (.52, -.95, 1.0), "side", "angry", "grit", "nail", "nail", hm=NAIL, tw="0.5", R=300)], props=CEIL + [UP("chair", 1.55, -.15, 1.45), ON("stepladder", .52, -.8, 0, .92), ON("bed", -1.0, 1.66, pi / 2), SHELF, CLOCK(11, 56)])
BEDUP = lambda f: 2.95 + .97 * ease((f - 3) / 15)
S("02b", at(2), "room", [(0, (-.9, -7.2, 1.3), (-.75, -.5, 2.05), 36, -4), (-1, (-.7, -6.7, 1.2), (-.75, -.5, 2.15), 36, 1)],
  [P("hero", lambda f: (-1.02, -1.5, track(f, [(3, (.04,)), (18, (.76,))])[0]), [(0, "squint"), (18, "huge")], "angry", [(0, "grit"), (18, "o")], "lift", "lift", sw=lambda f: ph(f, .4), lg=lambda f: "s,%.2f" % (.25 - .1 * sin(f * 1.2)), R=290)],
  props=[CEIL[0], CEIL[1], SHELF, CLOCK(11, 57), ON("stepladder", -1.02, -1.35, 0, .82)], mv={"bed": ("bed", (), lambda f: ((-1.02, -1.2, BEDUP(f)), (pi, 0, pi / 2), 1))}, shake=(17, 26, .04))
# ================ 2. THE BANK IS COMING
S("03a", at(3), "day", [(0, (.6, -6.3, .55), (.05, 0, 1.75), 34, 6), (-1, (.1, -5.2, .7), (.02, 0, 1.85), 34, -3)],
  [P("banker", lambda f: (0, 1.6 - f * .028), [(0, "smirk"), (44, "squint")], "angry", "smirk", "hip", "show", walk=1, pp="1.9,.75", R=300, seed=5, tw="0.2")] + [P("bguard", lambda f, s=s: ((-1.1, 1.38)[s > 0], 3.0 - f * .028), "squint", "angry", "flat", "down", "down", walk=1, R=170, seed=6 + s) for s in (-1, 1)])
S("03b", at(3, 10), "room", [(0, (.5, -3.6, 3.1), (-.15, -.9, .95), 34, -5), (-1, (.15, -3.3, 2.9), (-.18, -.9, 1.05), 34, 2)],
  [P("hero", (-.55, -.75), [(0, "down"), (30, "smirk")], [(0, "up"), (30, "cocky")], [(0, "flat"), (30, "smirk")], "hip", [(0, "down"), (30, "chin")], R=280, sq=sq(30))], props=AFTER[:-1] + [ON("nailbox", .32, -1.45)])
S("04", at(4), "room", [(0, (.95, .62, 2.95), (1.09, 2.36, 3.02), 40, -8), (-1, (1.0, .82, 2.98), (1.09, 2.36, 3.03), 40, -3)], [], props=AFTER, flash=True, **HOLE, mv=LEAF(lambda f: 0))
KICK = 8
S("05", at(5), "room", [(0, (.35, -4.6, 1.2), (1.0, 2.0, 1.45), 36, -5), (KICK + 3, (.5, -4.1, 1.25), (1.02, 2.0, 1.5), 36, -3), (30, (.72, -2.9, 1.5), (1.06, 1.7, 1.68), 38, 0), (-1, (.85, -2.0, 1.55), (1.06, 1.5, 1.72), 38, 3)],
  [P("banker", lambda f: (1.08, 3.6 - 1.9 * ease((f - KICK) / 16)), [(0, "squint"), (34, "dot"), (40, "upw"), (50, "huge")], [(0, "angry"), (34, "up")], [(0, "grit"), (22, "smirk"), (38, "flat"), (50, "o")], [(0, "hip"), (50, "down")], [(0, "show"), (40, "down")], pp=lambda f: "1.9,.75" if f < 40 else None, R=300, seed=5, sq=sq(KICK + 14, 50))],
  props=AFTER, **HOLE, mv=LEAF(lambda f: 104 * track(f, [(KICK, (0,)), (KICK + 5, (1.08,)), (KICK + 9, (1,))])[0]), shake=(KICK, KICK + 9, .06))
S("06", at(6), "room", [(0, (-.55, -2.7, 1.55), (.08, -.1, 2.72), 38, -6), (-1, (-.35, -2.0, 1.9), (.05, -.1, 2.76), 40, 1)], [], props=AFTER, mv=FLAME)
S("07", at(7), "room", [(0, (.95, -2.0, 2.6), (.86, 1.5, 1.95), 34, 5), (-1, (1.05, -1.75, 2.55), (.88, 1.5, 1.98), 34, -2)],
  [P("banker", (1.08, 1.7), [(0, "upw"), (16, "huge")], "up", [(0, "o"), (16, "e")], "down", [(0, "down"), (14, "cheek")], sw=lambda f: ph(f, .3), R=260, seed=5, sq=sq(16))], props=AFTER, mv=FLAME)
S("08", at(8), "room", [(0, (.5, -5.0, 1.9), (.05, 0, 2.3), 38, 3), (26, (-.2, -5.1, 1.75), (-.28, 0, 2.15), 38, -2), (-1, (-.45, -4.3, 1.85), (-.42, 0, 2.1), 38, -3)],
  [P("hero", (-.72, -.75, TOP), [(0, "down"), (44, "smirk"), (62, "down")], "cocky", [(0, "flat"), (40, "smirk")], R=330, **READ)], props=AFTER, mv=FLAME)
# ================ 3. WHO IS ON THE CEILING?  (camera upside down)
S("09", at(9), "room", [(0, (-.5, -4.6, 1.95), (-.55, 0, 2.15), 37, 0), (-1, (-.55, -4.4, 2.1), (-.62, 0, 2.3), 37, 180)],
  [P("hero", (-.72, -.75, TOP), [(0, "down"), (16, "side")], "up", "flat", R=330, talk=[(4, 20)], **READ)], props=AFTER, mv=FLAME, spin=True)
S("10", at(10), "room", [(0, (.0, -6.5, 2.55), (.02, .5, 2.02), 36, 183), (-1, (.12, -6.0, 2.5), (.08, .5, 2.05), 36, 177)],
  [P("banker", (1.1, 1.5), "huge", "up", [(0, "o"), (20, "e")], [(0, "down"), (24, "cheek")], [(0, "down"), (24, "cheek")], sw=lambda f: ph(f, .3), R=230, seed=5),
   P("hero", (-.78, -.75, TOP), "side", "cocky", "smile", [(0, "paper"), (10, "hip")], [(0, "paper"), (12, "point")], talk=[(0, 40)], tw="0.5", R=280, sq=sq(12), **HUNG)], props=AFTER, mv=FLAME, spin=True)
SCR = at(11, 9) - at(11)               # "screams"
GRB = at(11, 6) - at(11)               # "grabs"
S("11a", at(11), "room", [(0, (.95, -2.0, 1.9), (1.08, 1.5, 1.75), 38, 4), (9, (.97, -2.0, 1.9), (1.08, 1.5, 1.72), 38, 3), (19, (1.0, -1.5, 1.9), (1.08, 1.4, .55), 38, -2), (-1, (1.0, -1.4, 1.9), (1.08, 1.4, .5), 38, -3)],
  [P("banker", (1.1, 1.5), [(0, "huge"), (8, "down")], "up", "o", "down", "down", sw=lambda f: ph(f, .3), head=lambda f: (0, .10 * ease((f - 6) / 8), 0), R=330, seed=5)], props=AFTER)
S("11b", at(11) + GRB, "room", [(0, (.2, -2.8, 1.5), (.95, 1.9, 1.62), 36, 3), (SCR - GRB, (.35, -2.5, 1.5), (.98, 1.9, 1.66), 36, 0), (-1, (.55, -1.9, 1.5), (1.02, 1.9, 1.72), 36, 32)],
  [P("banker", lambda f: (1.02, 1.75, .25 * ease((f - 2) / 6)), "huge", "up", [(0, "e"), (SCR - GRB, "scream")], "frame", "frame", sw=lambda f: ph(f), lg=lambda f: "w,%.2f,.55" % (f * .9 % 6.28), head=lambda f: (.04 * sin(f * 2), 0, 4 * sin(f * 1.5)), R=330, seed=5, sq=sq(2, SCR - GRB))], props=AFTER, shake=(SCR - GRB, SCR - GRB + 20, .05), spin=True)
# ================ 4. GUARDS, POLICE
DOORX = -2.5
S("12", at(12), "yard", [(0, (1.1, -5.6, .8), (-.9, 1.5, 1.7), 32, 5), (-1, (.5, -4.9, 1.0), (-1.05, 1.5, 1.6), 32, -2)],
  [P("bguard", lambda f, s=s: (-.6 + s * .62 - f * .035, -.9 + .5 * (s > 0) + f * .065), "squint", "angry", "flat", "down", "down", walk=1, bk="1", R=220, seed=6 + s) for s in (-1, 1)]
  + [P("banker", lambda f: (.62, 1.9), "huge", "up", "e", "grip", "grip", by=1.50, lg="k", sw=lambda f: ph(f, .3), R=190, seed=5)], props=[("tuft", .42, 1.75, 1.1), ("tuft", .82, 1.75, 1.1)])


def crawl(role, pos, i=0, la="ground", ra="ground", ey="huge", mo="e", **k):
    """on hands and knees, seen from the front"""
    return P(role, pos, ey, k.pop("br", "up"), mo, la, ra, lg="k", by=lambda f: 1.50 + .06 * sin(f * .5 + i), head=lambda f: (0, .05 * sin(f * .5 + i), 4 * sin(f * .25 + i)), seed=3 + i, **k)


S("13", at(13), "yard", [(0, (-.4, -4.2, .55), (-.75, .5, .95), 34, -4), (-1, (-.1, -3.9, .6), (-.35, .5, .95), 34, 3)],
  [crawl("bguard", lambda f, s=s: (-.95 + s * .60 + f * .010, 1.1 - f * .022), i, "hand" if s > 0 else "ground", "hand" if s < 0 else "ground", mo=("e", "frown")[i], sw=lambda f: ph(f, .3), R=280) for i, s in enumerate((-1, 1))]
  + [crawl("banker", (1.5, 2.4), 3, "grip", "grip", R=130)], props=[("tuft", 1.3, 2.2, 1.1), ("tuft", 1.7, 2.2, 1.1)])
CROWD = [(-3.55 + 1.05 * i + .45 * (j % 2) + .12 * sin(i * 5 + j), -2.4 + 1.12 * j + .12 * sin(i * 3 + j * 2)) for j in range(5) for i in range(7)] + [(1.5 + 1.05 * i + .4 * (j % 2), 3.3 + 1.1 * j) for j in range(2) for i in range(3)]


def kneel(i, p):
    """one of the forty: few poses, used again"""
    j = i % 5
    g = lambda f: (int(f) + i * 13) % 48
    return A(.36, lambda f: p + (0,), lambda f: spec(g(f), 0, "cop", ("huge", "wide", "squint", "huge", "upw")[j], "up", ("o", "e", "grit", "frown", "scream")[j], ARM["grip"], ARM["grip"], lg="k", by=1.50, head=(0, 0, 7 * sin(2 * pi * g(f) / 48)), blink=False), 110)


HUG = at(14, 8) - at(14)               # "hugging"
SKY = at(14, 12) - at(14)              # "so they don't fall"
S("14a", at(14), "yard", [(0, (-.6, -6.4, 2.1), (-.6, .2, .95), 32, -4), (-1, (.5, -9.0, 6.6), (.0, .6, .2), 32, 3)], [kneel(i, c) for i, c in enumerate(CROWD)])
S("14b", at(14) + HUG, "yard", [(0, (.35, -3.0, .5), (.02, 0, .82), 36, 4), (-1, (.1, -2.5, .48), (0, 0, .84), 36, -2)],
  [crawl("cop", (0, 0), 0, "grip", "grip", mo=[(0, "grit"), (14, "e")], sw=lambda f: ph(f, .3), R=330), crawl("cop", (-1.5, 1.9), 1, "grip", "grip", "squint", "frown", R=150), crawl("cop", (1.45, 1.7), 2, "grip", "grip", "wide", "o", R=150)],
  props=[("tuft", -.22, -.06, 1.25), ("tuft", .22, -.06, 1.25), ("tuft", -1.3, 1.7), ("tuft", 1.3, 1.5)])
S("14c", at(14) + SKY, "yard", [(0, (.1, -4.6, .9), (0, 0, 1.5), 30, 0), (26, (.1, -5.0, 1.0), (0, 0, 2.3), 30, 180), (-1, (.1, -5.2, 1.0), (0, 0, 2.4), 30, 184)],
  [crawl("cop", (-.15 + 1.25 * (i - 1), (0, .35, .1)[i]), i, "grip", "grip", ("huge", "wide", "huge")[i], ("e", "scream", "o")[i], R=220, hat=None) for i in range(3)], props=[("tuft", x + d, y - .06, 1.25) for x, y in ((-1.4, 0), (-.15, .35), (1.1, .1)) for d in (-.22, .22)], spin=True)
# ================ 5. THE TRICK
S("15", at(15), "room", [(0, (-.1, -5.9, 2.1), (-.1, 0, 1.95), 36, 180), (8, (-.1, -5.9, 2.1), (-.1, 0, 1.95), 36, 180), (-1, (-.1, -5.7, 1.95), (-.1, 0, 1.95), 36, 360)],
  [P("hero", (-.72, -.75, TOP), "smirk", "cocky", "smirk", "hip", [(0, "out"), (30, "chin")], R=290, talk=[(0, 12)], **HUNG),
   P("bguard", (1.1, 1.5), [(0, "dot"), (26, "side"), (44, "upw")], "up", [(0, "flat"), (26, "o")], "down", [(0, "down"), (30, "cheek")], R=200, seed=6)], props=AFTER, mv=FLAME, spin=True)
S("16", at(16), "room", [(0, (.6, -4.4, 2.7), (.08, 0, 2.75), 34, 176), (-1, (.1, -5.1, 2.35), (.0, 0, 2.5), 34, 182)],
  [P("hero", (-.62, -.72, TOP), [(0, "side"), (20, "smirk")], "cocky", "smirk", "hip", [(0, "give"), (24, "chin")], tw=lambda f: tw(f, [(14, .7), (22, 0)]), R=330, sq=sq(4), **HUNG)], props=AFTER, mv=FLAME, spin=True)
# ================ 6. THE OWNER OF THE BANK
COPS = [crawl("cop", p, i, "grip", "grip", ("huge", "squint", "wide")[i % 3], ("e", "frown", "o")[i % 3], R=110) for i, p in enumerate(((-2.15, 2.0), (1.95, 2.0), (3.1, 3.6), (1.45, 4.0), (2.6, 5.4), (1.5, 6.4), (-3.7, .9)))]
S("17", at(17), "yardset", [(0, (1.0, -4.9, 2.3), (.1, .8, .95), 34, 4), (-1, (.45, -4.4, .85), (.1, 0, 1.12), 34, -3)],
  [crawl("boss", lambda f: (.15 + .10 * sin(f * .2), 2.4 - f * .034), 0, [(0, "ground"), (14, "ground2"), (28, "ground"), (42, "ground2")], [(0, "ground2"), (14, "ground"), (28, "ground2"), (42, "ground")], "squint", "grit", br="angry", sw=lambda f: ph(f, .3), u=.40, R=300)] + COPS, flash=True)
S("18", at(18), "yardset", [(0, (.3, -3.0, .75), (.05, 0, 1.0), 38, -5), (-1, (.15, -2.5, .8), (.05, 0, 1.02), 38, 3)],
  [crawl("boss", (.05, 0), 0, "grip", "grip", "huge", "scream", sk="f4a08c", u=.40, R=340, sq=sq(3))] + COPS, props=[("tuft", -.18, -.08, 1.2), ("tuft", .28, -.08, 1.2)], shake=(0, 12, .03))
BOSS = (.62, -.1)
S("19", at(19), "yardset", [(0, (-.5, -5.4, .9), (.02, 0, 1.35), 36, 5), (-1, (-.1, -4.9, 1.0), (.02, 0, 1.38), 36, -2)],
  [crawl("boss", BOSS, 0, "grip", "grip", [(0, "huge"), (20, "sideL")], "e", talk=[(0, 34)], tw="-0.4", u=.40, R=280, sw=lambda f: ph(f, .3)), P("hero", (-.72, 0), [(0, "side"), (18, "down")], "cocky", "smirk", "hip", "down", tw="0.5", R=270)] + COPS, props=[("tuft", .42, -.2, 1.1), ("tuft", .85, -.2, 1.1)])
S("20", at(20), "yardset", [(0, (-.1, -3.9, 1.4), (-.05, 0, 1.72), 40, -4), (-1, (.02, -3.2, 1.55), (-.02, 0, 1.78), 40, 2)],
  [P("hero", (0, 0), [(0, "upw"), (16, "squint"), (30, "side"), (38, "smirk")], [(0, "up"), (30, "cocky")], [(0, "flat"), (30, "smirk")], "hip", "chin", head=lambda f: (0, 0, 5 * sin(f * .12)), R=340)] + COPS[3:6])
JMP = 24
hop = lambda f: max(0, .62 * sin(pi * max(0, min(1, (f - JMP) / 11))))
S("21", at(21), "yardset", [(0, (-.35, -5.9, 1.2), (0, 0, 1.5), 36, 2), (-1, (.1, -5.2, 1.3), (.1, 0, 1.55), 36, -2)],
  [A(.40, lambda f: (*BOSS, hop(f)), lambda f: spec(f, 0, "boss", [(0, "wide"), (18, "squint"), (JMP + 11, "huge"), (JMP + 20, "down"), (JMP + 28, "dot")], "up", [(0, "flat"), (18, "grit"), (JMP, "scream"), (JMP + 12, "o"), (JMP + 28, "flat")], [(0, "grip"), (JMP - 2, "up"), (JMP + 14, "down")], [(0, "grip"), (JMP - 2, "up"), (JMP + 14, "down")], lg="k" if f < JMP - 2 else "s,%.2f" % (.45 - .4 * ease((f - JMP + 2) / 5)), by=1.50 * (1 - ease((f - JMP + 4) / 7)), blink=False), 300, sq=sq(JMP + 11)),
   P("hero", (-.72, 0), [(0, "smirk"), (JMP + 26, "happy")], "cocky", "smirk", "hip", [(0, "chin"), (4, "out"), (20, "hip")], talk=[(0, 9)], tw="0.3", R=270, sq=sq(4))] + COPS)
# ================ 7. THE BED
BLOW, LOOK = at(22, 4) - at(22), at(22, 8) - at(22)
NIGHTP = AFTER[:-1]
S("22a", at(22), "roomeve", [(0, (.5, -4.8, 1.3), (-.02, 0, 1.75), 38, 4), (-1, (.25, -4.4, 1.35), (0, 0, 1.8), 38, -1)],
  [P("hero", (-.1, -.9), [(0, "blink")], "up", [(0, "o"), (6, "scream"), (26, "o")], [(0, "down"), (3, "up")], [(0, "down"), (5, "mouth")], head=lambda f: (0, -.06 * ease(f / 8), -7 * ease(f / 8)), R=300, sq=sq(4))], props=NIGHTP, mv=FLAME, leaf="shut")
OFF = at(22, 5) + 5 - at(22, 4)
S("22b", at(22) + BLOW, "roomeve", [(0, (-.1, -4.3, 2.0), (-.06, -.3, 2.50), 38, -4), (-1, (.0, -3.9, 2.1), (-.06, -.3, 2.50), 38, 2)],
  [P("hero", (-.42, -.6, .72), [(0, "squint"), (OFF + 3, "blink")], "angry", "o", "hip", "down", tw="0.8", sq=sq(OFF - 4), R=330)], props=NIGHTP + [ON("stepladder", -.42, -.45, 0, .64)],
  leaf="shut", mv={"fl": ("flame", (1.0,), lambda f: None if f > OFF else FLAME["fl"][2](f)), **{"p%d" % k: ("puff", (.10,), (lambda k: lambda f: None if not OFF < f < OFF + 22 else ((TAB[0] + .05 * k, TAB[1] - .12, 2.55 - .03 * (f - OFF) * (1 + .3 * k)), (0, 0, f * .2), max(.05, (.35 + .03 * (f - OFF)) * min(1, (OFF + 22 - f) / 8))))(k)) for k in range(1)}})
DROP = END - at(22) - LOOK - 30         # the pillow
def pil(f):
    t = f - DROP
    if t < 0:
        return None
    if t < 7:
        return (-.88, .30 - .19 * t, 2.95 - .80 * (t / 7) ** 2 - .05 * t), (0, .3 * sin(t), 0), 1
    return (-.88, -1.05, 1.80 + .05 * sin((t - 7) * .9) * math.exp(-(t - 7) * .2)), (0, .12, 0), 1


S("22c", at(22) + LOOK, "roomdark", [(0, (-.7, -3.4, 1.3), (-.86, 0, 1.72), 38, 3), (14, (-.7, -3.7, 1.0), (-.86, 0, 1.9), 38, 1), (30, (-.78, -4.9, .55), (-.84, 0, 2.34), 35, -2), (-1, (-.80, -4.7, .55), (-.84, 0, 2.34), 35, -2)],
  [P("hero", (-.88, -.1), [(0, "dot"), (8, "upw"), (36, "blink"), (40, "upw")], [(0, "up"), (26, "flat")], [(0, "smile"), (14, "flat")], [(0, "down"), (DROP + 7, "out")], [(0, "down"), (DROP + 7, "out")], head=lambda f: (0, -.05 * ease((f - 6) / 8), 0), sq=sq(DROP + 7), R=320)], props=[q for q in NIGHTP if q[:3] != ("upturned", "chair", -.55)], leaf="shut", mv={"pil": ("pillow", (), pil)})
build()
