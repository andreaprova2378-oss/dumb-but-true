"""He charges people to walk through a door to nowhere (31/12/2026, approved by Andrea). THE MODEL TO COPY."""
from recita import *

# ---- 01a gancio dal basso
def h01a(f):
    toss = None
    if 6 <= f < 32:
        t = (f - 6) / 26
        toss = (1.95, .45 - 4 * 2.5 * t * (1 - t))
    return spec(f, 1, "hero", [(0, "smirk"), (8, "wide"), (32, "smirk")], "cocky", "smirk", [(0, "hip")], [(0, "coin")], coin=toss or (1.95, .45), tw=tw(f, [(0, .2), (30, .2), (38, .6)]))


shot("01a", 42, "day", [(0, (-.15, -4.5, .8), (-.6, -.4, 1.85), 34, -4), (42, (-.35, -4.1, .75), (-.80, -.4, 1.9), 34, 2)],
     [A(.37, lambda f: (-1.05, -.95, 0), h01a, 280, sq=sq(6, 32))], door=lambda f: 0, cap=[(0, "He's charging one gold coin")])

# ---- 01b si vola dentro la porta
shot("01b", 38, "day", [(0, (0, -7.4, 1.9), (0, 4, 1.7), 36), (13, (0, -6.8, 1.9), (0, 4, 1.7), 36), (38, (.14, .9, 1.55), (.1, 9, 1.6), 30)],
     [A(.37, lambda f: (-1.2, -.95, 0), lambda f: spec(f, 1, "hero", "smirk", "cocky", "laugh", [(0, "hip")], [(0, "down"), (3, "point")], tw=tw(f, [(0, 0), (8, .6)])), 220, sq=sq(3))],
     door=door_at(4, 18), cap=[(0, "to walk through a door.")])

# ---- 01c dall'alto, porta minuscola
shot("01c", 46, "day", [(0, (3.4, -12.5, 7.2), (.2, 5, 1.4), 38), (46, (6.0, -17.5, 11.5), (.4, 9, 1.0), 38)],
     [A(.37, lambda f: (-1.2, -.95, 0), lambda f: spec(f, 1, "hero", "smirk", "cocky", "smirk", [(0, "hip")], [(0, "hip")]), 90),
      A(.37, lambda f: (lin(f, [(0, (5.5,)), (46, (2.0,))])[0], -1.2, 0), lambda f: spec(f, 2, "baker", "dot", "up", "o", swing(f)(-1), swing(f)(1), lg=walk(f)[0], by=-walk(f)[1], tw="1.0"), 90, flip=lambda f: True)],
     door=lambda f: 80, cap=[(0, "In the middle of an empty field.")])

# ---- 02a il fornaio ride, dal basso
shot("02a", 30, "day", [(0, (1.15, -5.3, 1.0), (1.55, -2.2, 2.05), 38, 5), (30, (1.45, -5.1, 1.05), (1.66, -2.2, 2.12), 38, -3)],
     [A(.37, lambda f: (1.6, -2.2, 0), lambda f: spec(f, 2, "baker", "happy", "up", "laugh", [(0, "belly")], [(0, "belly")], by=-.10 * abs(sin(f * .55)), head=(0, -.05, -9 * sin(f * .4)), tw="-0.2"), 280, sq=sq(0, 11, 22))],
     door=lambda f: 80, cap=[(0, "The baker laughs.")])


# ---- 02b porta vista di taglio
def b02b(f):
    if f < 28:
        return spec(f, 2, "baker", "happy", "up", "laugh", swing(f, .8)(-1), swing(f, .8)(1), lg=walk(f, .8)[0], by=-walk(f, .8)[1], tw="1.0")
    return spec(f, 2, "baker", "happy", "up", "laugh", [(0, "down"), (28, "up")], [(0, "down"), (28, "up")], tw=tw(f, [(28, 1), (36, -.8)]), by=-.12 * abs(sin(f * .5)))


shot("02b", 48, "day", [(0, (-.5, -7.6, 1.6), (-.1, 0, 1.65), 40), (48, (.35, -7.2, 1.7), (.1, 0, 1.65), 40)],
     [A(.37, lambda f: (-1.4, .75, 0), lambda f: spec(f, 1, "hero", "smirk", "flat", "smirk", [(0, "hip")], [(0, "hip")], tw="0.8"), 180),
      A(.37, lambda f: lin(f, [(0, (-1.35, -1.0)), (28, (1.08, -.95))]) + (0,), b02b, 220, sq=sq(28))],
     door=lambda f: 0, yaw=-90, cap=[(0, "\"You can just walk"), (26, "around it!\"")])

# ---- 03a da dietro le spalle del fornaio, poi primo piano storto
shot("03a", 52, "day", [(0, (1.7, -5.7, 2.35), (-.9, 0, 1.95), 40), (22, (1.6, -5.5, 2.35), (-.9, 0, 1.95), 40), (32, (-.75, -4.3, 1.75), (-.98, -.9, 1.95), 40, 7), (52, (-.85, -3.9, 1.75), (-.98, -.9, 1.97), 40, 9)],
     [A(.37, lambda f: (1.0, -2.6, 0), lambda f: spec(f, 2, "baker", "dot", "up", "o", [(0, "down")], [(0, "down")], bk="1"), 240, vis=lambda f: f < 34),
      A(.37, lambda f: (-1.05, -.95, 0), lambda f: spec(f, 1, "hero", [(0, "smirk"), (10, "blink"), (15, "smirk")], "cocky", "smirk", [(0, "hip"), (30, "out")], [(0, "chin"), (22, "hip")], talk=[(2, 20), (26, 50)], tw=tw(f, [(20, .5), (30, -.7), (40, -.7), (48, .3)])), 260, sq=sq(28))],
     door=lambda f: 0, cap=[(0, "\"Of course,\" he says."), (24, "\"That side's for people")])

# ---- 03c il fornaio realizza
shot("03c", 38, "day", [(0, (1.2, -4.4, 1.9), (1.25, -.6, 2.05), 42), (38, (1.22, -3.2, 1.95), (1.25, -.6, 2.05), 42, -5)],
     [A(.37, lambda f: (1.25, -.6, 0), lambda f: spec(f, 2, "baker", [(0, "dot"), (10, "blink"), (13, "huge")], "up", [(0, "smile"), (13, "o"), (28, "e")], [(0, "down")], [(0, "down")], sw=ph(f, .3) if f > 12 else None, blink=False), 300, sq=sq(13))],
     door=lambda f: 0, cap=[(0, "who can't afford"), (22, "the door.\"")])


# ---- 04 paga due volte, dal basso
def coin04b(f):
    for a in (5, 19):
        if a <= f < a + 10:
            t = (f - a) / 10
            return (.36 - .72 * t, -1.05, 1.5 + 4 * .8 * t * (1 - t))


shot("04", 38, "day", [(0, (.4, -8.2, .75), (.05, 0, 1.7), 40, 3), (38, (.0, -7.6, .7), (.03, 0, 1.75), 40, -3)],
     [A(.37, lambda f: (-1.05, -.95, 0), lambda f: spec(f, 1, "hero", "happy", "up", "laugh", [(0, "hip")], [(0, "give")], tw="0.6", by=-.05 * abs(sin(f * .4))), 200, sq=sq(15, 29)),
      A(.37, lambda f: (1.12, -.85, 0), lambda f: spec(f, 2, "baker", "huge", "up", [(0, "o"), (18, "e")], [(0, "belly"), (2, "give"), (12, "belly"), (16, "give"), (28, "up")], [(0, "belly"), (28, "up")], tw="-0.6", sw=ph(f, .3), blink=False), 200, sq=sq(4, 18, 28))],
     door=lambda f: 0, coin=coin04b, flash=True, cap=[(0, "The baker pays."), (19, "Twice.")])

# ---- 05a dal suolo alla gru
shot("05a", 58, "path", [(0, (.75, -2.6, .5), (-.35, 3, 1.75), 32, 5), (18, (.7, -2.9, .7), (-.3, 3, 1.8), 32, 3), (58, (-1.8, -9.2, 7.4), (.7, 9, 1.6), 36)],
     [villager(i + 40, (path2(.6) - .45 + .85 * i, .6 + .5 * i), .36, 190) for i in range(2)] + queue(0, 38, y0=2.0), cap=[(0, "By noon the line"), (30, "goes over the hill.")])


# ---- 05c attraversano la porta, vista di taglio
def thr(i):
    st = i * 21 - 52
    j = (i * 5 + 2) % 6

    def sp(f):
        g = f - st
        e, m = ("dot", "smile") if g < 36 else ("huge", "o") if g < 52 else ("side", "frown")
        return spec(f, i, "v%d" % j, e, "up", m, swing(f + i * 5, .7)(-1), swing(f + i * 5, .7)(1), lg=walk(f + i * 5, .7)[0], by=-walk(f + i * 5, .7)[1], tw="1.0" if g < 38 or g > 50 else "0.4", blink=False)
    return A(.355, lambda f: (-3.2 + 6.4 * (f - st) / 72, 0, 0), sp, 170, vis=lambda f: st <= f < st + 72, sq=sq(st + 38))


shot("05c", 44, "day", [(0, (-.5, -7.2, 1.35), (-.05, 0, 1.65), 40), (44, (.5, -7.2, 1.35), (.05, 0, 1.65), 40)],
     [thr(i) for i in range(6)] + [A(.37, lambda f: (-1.55, 1.0, 0), lambda f: spec(f, 1, "hero", "happy", "up", "laugh", [(0, "hip")], [(0, "give")], tw="0.6"), 170)],
     door=lambda f: 82, yaw=-90, cap=[(0, "Nobody knows what"), (22, "the door does.")])

# ---- 05e facce in fila, con il capitano
FC = [(0, "side", "o", .8), (3, "huge", "e", -.6), (6, "smirk", "smile", .4), (4, "huge", "o", .8), (1, "sideL", "frown", -.8), (5, "huge", "e", .6), (2, "squint", "flat", -.4)]


def face(i):
    j, e, m, t = FC[i]
    return A(.36, lambda f: (-2.45 + .82 * i, .15 * (i % 2), 0), lambda f: spec(f, i, "v%d" % j, e, "up" if e != "squint" else "angry", m, [(0, "down"), (20 + i * 4, "chin" if i % 3 == 1 else "down")], [(0, "down")], amp=1.6, tw=tw(f, [(8 + i * 5, t), (16 + i * 5, -t)]), sw=ph(f + i * 9, .25) if e == "huge" else None, blink=False), 230, sq=sq(8 + i * 5))


shot("05e", 64, "path", [(0, (-1.9, -3.5, 1.75), (-1.75, 0, 1.95), 38, -3), (64, (1.7, -3.3, 1.7), (1.55, 0, 1.97), 38, 3)],
     [face(i) for i in range(7)] + queue(1, 24, y0=2.2), cap=[(0, "But nobody wants to be"), (34, "the one who missed it.")])


# ---- 06a il re marcia, camera a terra che sale
def k06(f):
    return spec(f, 3, "king", "squint", "angry", "flat", swing(f, .5)(-1), swing(f, .5)(1), lg=walk(f, .5, .5)[0], by=-walk(f, .5, .5)[1])


def g06b(i):
    y0, x = 1.9 + (i // 2) * 1.05, .85 + (-.75 if i % 2 else .75)
    return A(.365, lambda f: (x + .12 * (y0 - 2), y0 + lin(f, [(0, (3.4,)), (62, (.2,))])[0], 0),
             lambda f: spec(f % 50, 0, "guard", "dot", "flat", "flat", swing(f, .5)(-1), ARM["spear"], lg=walk(f % 50, .5027, .5)[0], by=-walk(f % 50, .5027, .5)[1], blink=False), 100)


shot("06a", 62, "path", [(0, (.35, -2.9, .38), (.8, 3, 1.35), 30, -5), (26, (.4, -3.6, .45), (.85, 3, 1.5), 30, -2), (62, (-.6, -8.8, 6.2), (1.0, 5, 1.2), 36)],
     [A(.42, lambda f: (.85, lin(f, [(0, (3.6,)), (62, (.2,))])[0], 0), k06, 230)] + [g06b(i) for i in range(20)] + [villager(i, (-1.35 - .12 * i, .2 + i * .95), .355, 110, eyes="side") for i in range(14)],
     cap=[(0, "Then the king shows up,"), (32, "with every guard he has.")])

# ---- 06c primo piano del re
shot("06c", 30, "path", [(0, (.35, -4.6, 1.2), (.85, 0, 2.2), 44, -6), (30, (.5, -3.9, 1.3), (.85, 0, 2.25), 44, -3)],
     [A(.42, lambda f: (.85, -.1, 0), lambda f: spec(f, 3, "king", "squint", "angry", "flat", [(0, "hip")], [(0, "hip"), (4, "point")], talk=[(3, 26)], tw="-0.4", head=(0, 0, -5)), 290, sq=sq(4))] + [guard(i, (-.2 + 1.05 * i, 2.0 + .3 * (i % 2)), .365, 130) for i in range(4)],
     cap=[(0, "\"What's behind it?\"")])

# ---- 07b si sporge, di profilo
shot("07b", 48, "path", [(0, (.6, -6.4, 1.7), (.05, 0, 1.95), 38), (18, (.15, -5.5, 1.8), (.05, 0, 2.0), 38), (48, (.02, -5.3, 1.85), (-.02, 0, 2.02), 38, 2)],
     [A(.41, lambda f: (-.72, -.2, 0), lambda f: spec(f, 3, "king", "side", "angry", "flat", [(0, "hip")], [(0, "hip")], tw="0.8", head=(.18 * ease((f - 6) / 12), 0, 9 * ease((f - 6) / 12))), 230),
      A(.37, lambda f: (track(f, [(2, (1.3,)), (16, (.74,))])[0], -.5, 0), lambda f: spec(f, 1, "hero", [(0, "smirk"), (22, "sideL"), (32, "smirk")], "cocky", "smirk", [(0, "down"), (6, "whisper")], [(0, "hip")], talk=[(18, 46)], tw="-0.8", head=(-.2 * ease((f - 4) / 12), 0, -12 * ease((f - 4) / 12))), 230)]
     + [guard(i, (-2.3 + 1.15 * i, 2.3 + .3 * (i % 2)), .365, 110, ("side", "up", "o")) for i in range(5)],
     cap=[(0, "He leans in."), (17, "\"If I told you, everyone")])

# ---- 07c il re ci casca
shot("07c", 46, "path", [(0, (-.75, -4.4, 2.0), (-.72, 0, 2.2), 42), (46, (-.72, -3.3, 2.05), (-.72, 0, 2.2), 42, 2)],
     [A(.41, lambda f: (-.72, -.2, 0), lambda f: spec(f, 3, "king", [(0, "squint"), (16, "blink"), (19, "huge")], [(0, "angry"), (19, "up")], [(0, "flat"), (19, "o")], [(0, "hip"), (24, "chin")], [(0, "hip")], tw=tw(f, [(0, .6), (16, .6), (22, 0)]), blink=False), 300, sq=sq(19))]
     + [guard(i, (-1.75 + 2.05 * i, 1.1), .365, 170, ("huge", "up", "o")) for i in range(2)],
     cap=[(0, "would want to"), (22, "cut the line.\"")])


# ---- 08a in fila, dal basso
def k08(f):
    if f < 20:
        return spec(f, 3, "king", "squint", "angry", "flat", swing(f)(-1), swing(f)(1), lg=walk(f)[0], by=-walk(f)[1], tw="1.0")
    return spec(f, 3, "king", [(0, "side"), (30, "sideL")], "angry", "flat", [(0, "down"), (20, "cross")], [(0, "down"), (20, "cross")], tw=tw(f, [(20, -1), (26, 0)]))


shot("08a", 40, "path", [(0, (.9, -5.6, .7), (-.1, 1, 1.75), 36, 4), (40, (.2, -5.0, .65), (-.45, 1, 1.95), 36, -2)],
     [A(.42, lambda f: (lin(f, [(0, (1.7,)), (20, (-.62,))])[0], -.3, 0), k08, 230, flip=lambda f: f < 20, sq=sq(20))] + queue(0, 24, y0=1.5), cap=[(0, "So the king"), (18, "gets in line.")])


# ---- 08b le guardie corrono dentro, dall'alto
def g08b(i):
    y = 1.3 + i * .9
    p = (path2(y) + .12 * sin(i * 2.4), y)
    a = i * 3 - 4

    def sp(f):
        if f < a + 18:
            return spec(f, 0, "guard", "wide", "up", "o", swing(f, .95)(-1), ARM["spear"], lg=walk(f, .95, .65)[0], by=-walk(f, .95)[1], tw="1.0", blink=False)
        return spec((f + i * 11) % 48, 0, "guard", ("dot", "side", "smirk")[i % 3], "flat", "flat", [(0, "down")], ARM["spear"], blink=False)
    return A(.365, lambda f: lin(f, [(a, (p[0] + 5.0, y - .3)), (a + 18, p)]) + (0,), sp, 100, vis=lambda f: f >= a, flip=lambda f: f < a + 18, sq=sq(a + 18))


shot("08b", 50, "path", [(0, (2.8, -6.6, 5.2), (.4, 4, 1.0), 36, -4), (50, (-1.2, -8.8, 7.6), (.5, 7, 1.0), 36, 2)],
     [A(.42, lambda f: (-.62, -.3, 0), lambda f: spec(f, 3, "king", "dot", "angry", "flat", [(0, "cross")], [(0, "cross")]), 130)] + [g08b(i) for i in range(12)] + queue(12, 34, y0=1.3),
     cap=[(0, "And his guards"), (18, "get in line behind him.")])

# ---- 09 flashback: notte d'inverno
NG = [guard(i, (s * (1.9 + .95 * j), 13.0 - .45 * j), .36, 150) for i, (s, j) in enumerate([(s, j) for j in range(5) for s in (-1, 1)])]
shot("09a", 34, "night", [(0, (-4.5, -11.5, 9.5), (0, 16, 6.5), 32, -3), (34, (-2.2, -6.5, 5.5), (0, 16, 6.2), 32)], NG, lock=True, bread=True, flash=True, cap=[(0, "You see, that winter")])
shot("09b", 60, "night", [(0, (-.2, 7.2, 1.0), (.45, 13, 2.2), 34, 5), (26, (-.1, 7.6, 1.1), (.45, 13, 2.25), 34, 3), (42, (1.5, 8.6, 3.0), (3.0, 15.9, 4.4), 36), (60, (1.8, 9.4, 3.4), (3.1, 15.9, 4.5), 36)],
     [A(.42, lambda f: (.85, 11.6, 0), lambda f: spec(f, 3, "king", "squint", "angry", [(0, "smile"), (8, "laugh")], [(0, "hip"), (6, "out")], [(0, "hip"), (26, "up")], by=-.07 * abs(sin(f * .5)), tw="-0.3"), 250, sq=sq(6, 16))] + NG,
     lock=True, bread=True, cap=[(0, "the king had locked up"), (34, "all the town's bread.")])
shot("09d", 50, "night", [(0, (-6.0, 6.2, 1.2), (-4.6, 12, 1.9), 34, 4), (26, (-2.6, 8.0, 1.3), (-2.3, 13, 1.8), 34, 2), (38, (.0, 9.0, 1.6), (0, 16, 1.8), 34), (50, (0, 10.6, 1.7), (0, 16, 1.72), 34)],
     NG, lock=True, bread=True, cap=[(0, "One castle."), (16, "Forty guards."), (35, "One door.")])

# ---- 10 dal suolo all'alto
shot("10", 66, "path", [(0, (2.5, -.9, .8), (.0, 4.2, 1.8), 32, -5), (26, (2.3, -1.6, 1.2), (.1, 4.6, 1.8), 32, -2), (66, (1.6, -11.5, 8.2), (.3, 8, 1.4), 36)],
     [A(.42, lambda f: (-.75, -.3, 0), lambda f: spec(f, 3, "king", [(0, "side"), (40, "blink"), (46, "sideL")], "angry", "flat", [(0, "cross")], [(0, "cross")]), 160)] + queue(0, 40, "g", .86, 1.3), flash=True,
     cap=[(0, "And right now,"), (15, "all forty guards"), (36, "are standing in a field.")])


# ---- 11 la nonna
def gran(t1, t2, load0, load1, T="1.0"):
    def sp(f):
        k = f < t1
        return spec(f, 4, "granny", "dot" if k and load1 == "bread" else "happy", "up", "smile" if k else "laugh", (-.6, 1.3, -.3, 2.1, .55, 2.6), ARM["push"], lg=walk(f, .95, .5)[0], by=-walk(f, .95)[1], bw=load0 if k else load1, head=(.05, 0, 4), tw=T, blink=False)
    return sp


shot("11a", 66, "castle", [(0, (-2.3, 4.6, .9), (-1.7, 13, 1.9), 34, 3), (22, (-.3, 6.0, 1.0), (0, 14, 2.1), 34), (36, (0, 6.4, 1.0), (.2, 14, 2.1), 34), (66, (2.6, 4.2, 1.0), (3.6, 13, 1.8), 34, -4)],
     [A(.40, lambda f: lin(f, [(0, (-3.4, 9.6)), (20, (0, 13.6)), (25, (0, 16.4)), (31, (0, 16.4)), (36, (0, 13.6)), (66, (3.0, 9.0))]) + (0,), gran(28, 0, "none", "bread"), 230, sq=sq(36))],
     gate_open=True, bread=True, cap=[(0, "So his grandma walks"), (20, "into the castle"), (40, "with a wheelbarrow.")])
shot("11c", 48, "castle", [(0, (.9, 6.6, 2.3), (.5, 14, 1.8), 34, -3), (24, (.1, 7.4, 1.6), (.1, 14, 1.9), 34), (48, (.0, 6.6, 1.0), (.75, 12, 1.8), 34, 4)],
     [A(.40, lambda f: lin(f, [(0, (2.5, 11.4)), (13, (0, 13.6)), (17, (0, 16.4)), (22, (0, 16.4)), (27, (0, 13.6)), (48, (.5, 10.2))]) + (0,), gran(20, 0, "none", "cheese"), 260, flip=lambda f: f < 20, sq=sq(27, 38))],
     gate_open=True, bread=True, cap=[(0, "Then she comes back"), (25, "for the cheese.")])


# ---- 12 pane per tutti
def vc(i, x, y, role=None):
    j = (i * 5) % 6

    def sp(f):
        h = abs(sin(f * .34 + i))
        return spec(f, i, role or "v%d" % j, "happy", "up", "laugh", [(0, "high")], [(0, "high")], bread=(0, -2.05 - .9 * h - (0 if not role or role == "v6" else .2)), amp=1.3)
    return A(.36, lambda f: (x, y, .25 * abs(sin(f * .34 + i))), sp, 170)


shot("12", 44, "village", [(0, (.9, -3.9, .6), (.1, 2, 2.2), 32, 5), (44, (-.4, -6.6, 3.0), (0, 2, 2.0), 36, -2)],
     [vc(1, -1.6, 1.0), vc(2, 1.55, .9), vc(3, -.95, 2.5), vc(4, .95, 2.4), vc(5, 2.4, 2.7), vc(6, -2.4, 2.7, "v6"), vc(9, 0, 0, "granny")], cap=[(0, "By sunset,"), (16, "every house has bread.")])

# ---- 13a il re paga, da dietro le spalle
shot("13a", 56, "sunset", [(0, (-1.2, -6.0, 2.35), (.55, 0, 2.05), 40), (24, (-1.1, -5.7, 2.35), (.55, 0, 2.05), 40), (56, (-.15, -5.1, 1.9), (.35, 0, 2.0), 40, 4)],
     [A(.37, lambda f: (-.95, -3.0, 0), lambda f: spec(f, 1, "hero", "dot", "up", "flat", [(0, "hip")], [(0, "hip")], bk="1", head=(0, 0, 5)), 260),
      A(.41, lambda f: (.62, -1.0, 0), lambda f: spec(f, 3, "king", [(0, "squint"), (20, "huge")], [(0, "flat"), (20, "up")], [(0, "frown"), (20, "e")], [(0, "low"), (32, "give")], [(0, "low"), (22, "chin")], coin=(-2.15, 1.35) if f >= 40 else None, tw="-0.4", sw=ph(f, .2) if f < 20 else None, blink=False), 270, sq=sq(20, 36))],
     door=lambda f: 0, cap=[(0, "And the king finally"), (18, "reaches the front,"), (36, "pays his coin,")])

# ---- 13c attraversa, vista di taglio
shot("13c", 34, "sunset", [(0, (-.7, -6.6, .95), (-.1, 0, 1.7), 40, -3), (34, (.6, -6.3, .95), (.15, 0, 1.7), 40, 3)],
     [A(.36, lambda f: (-1.9 + 3.7 * f / 34, 0, 0), lambda f: spec(f, 3, "king", "happy", "up", "laugh", swing(f, .6)(-1), swing(f, .6)(1), lg=walk(f, .6)[0], by=-walk(f, .6)[1], tw="1.0"), 220),
      A(.37, lambda f: (-1.5, 1.0, 0), lambda f: spec(f, 1, "hero", "smirk", "cocky", "smirk", [(0, "hip")], [(0, "give"), (18, "up")], tw="0.8"), 180)],
     door=lambda f: 82, yaw=-90, cap=[(0, "and steps through.")])

# ---- 14a stesso prato
shot("14a", 42, "back", [(0, (.5, 5.6, 1.5), (0, 0, 2.05), 38, 3), (42, (-.5, 6.6, 1.5), (0, 0, 1.95), 38, -3)],
     [A(.41, lambda f: (0, 1.9, 0), lambda f: spec(f, 3, "king", [(0, "happy"), (6, "wide"), (32, "squint")], [(0, "up"), (32, "angry")], [(0, "smile"), (8, "o"), (24, "flat"), (32, "frown")], [(0, "down"), (8, "out"), (34, "hip")], [(0, "down"), (8, "out"), (34, "hip")], tw=tw(f, [(6, 0), (12, .8), (18, .8), (25, -.8), (31, -.8), (36, 0)]), blink=False), 270, sq=sq(6, 33))],
     door=lambda f: 0, sign=False, cap=[(0, "Same field."), (21, "Same grass.")])


# ---- 14b furioso
def rage(f, m="grit", **k):
    return spec(f, 3, "king", "huge", "angry", m, [(0, "up")], [(0, "up")], sk="f4775c", head=(.06 * sin(f * 1.9), 0, 3 * sin(f * 1.3)), st="%.2f" % ((int(f) // 2 * 2 * .05) % 1), by=-.05 * abs(sin(f * .9)), blink=False, **k)


def k14b(f):
    if f < 10:
        return spec(f, 3, "king", "squint", "angry", "flat", [(0, "hip")], [(0, "hip")], sk="fbc9b0" if f > 4 else "fdf6ec", bk="1" if f < 6 else None)
    return rage(f, "grit" if f < 20 else "scream")


shot("14b", 34, "back", [(0, (.1, 5.6, 1.7), (0, 1.9, 2.15), 40, -3), (34, (0, 4.9, 1.75), (0, 1.9, 2.15), 40, 6)],
     [A(.41, lambda f: (0, 1.9, 0), k14b, 300, sq=sq(6, 20))], door=lambda f: 0, sign=False, shake=(10, 34, .035), flash=True, cap=[(0, "He turns around,"), (16, "furious...")])

# ---- 14c il cartello, sopra la sua spalla
shot("14c", 48, "back", [(0, (.75, 8.2, 2.4), (-.35, 0, 1.95), 40), (16, (.65, 7.9, 2.4), (-.3, 0, 1.95), 40), (48, (.05, 3.7, 2.05), (.0, 0, 1.98), 40)],
     [A(.41, lambda f: (-.68, 4.4, 0), lambda f: spec(f, 3, "king", "dot", "angry", "flat", [(0, "up"), (14, "down")], [(0, "up"), (14, "down")], bk="1", st="%.2f" % ((int(f) // 2 * 2 * .05) % 1) if f < 16 else None), 270, sq=sq(14), vis=lambda f: f < 36)],
     door=lambda f: 0, cap=[(0, "and sees the sign"), (24, "on the back.")])

# ---- 15 uscita, una moneta
shot("15", 58, "back", [(0, (0, 3.1, 2.02), (0, 0, 1.98), 40), (17, (0, 2.95, 2.02), (0, 0, 1.98), 40), (27, (-.2, 8.5, .95), (-.2, 0, 1.7), 40, -3), (58, (-.2, 8.0, .9), (-.2, 0, 1.72), 40, 2)],
     [A(.39, lambda f: (-1.28, .95, 0), lambda f: rage(f, "grit" if f < 34 else "scream", tw="-0.6"), 220, vis=lambda f: f >= 17, sq=sq(34)),
      A(.36, lambda f: (track(f, [(24, (.25,)), (33, (1.14,))])[0], -.55, 0), lambda f: spec(f, 1, "hero", "smirk", "cocky", [(0, "smirk"), (34, "laugh")], [(0, "down"), (30, "up")], [(0, "hip")], tw="0.6", head=(0, 0, 6)), 200, vis=lambda f: f >= 22, sq=sq(33))],
     door=lambda f: 0, shake=(34, 46, .03), cap=[(0, "\"Exit."), (22, "One coin.\"")])
