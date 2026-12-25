"""The two monsters of `whistle` (25/12), in pieces for paper/monsters.js: the joint of each piece is at 0,0,0, limbs hang along -y, face to +z. Our own drawing of two folk figures (no film or game design). python3 monst.py [name...]
Silbon: thin giant 3.5 m, straw hat, sack of bones, lips that whistle. Krampus: 2.5 m, shaggy, horns, bells, long tongue, one hoof and one bare foot, basket on the back."""
import sys, random; from smooth import *; from kitp import wb, lite
from deer import bell, GOLD, GOLD2, K
R = random.Random(5); rnd = R.uniform
SK, SK2, SH, SH2, TR, TR2, ST, ST2, BONE, JU, JU2 = "#a9c4b4", "#7f9f98", "#f3e6cc", "#d8c4a4", "#6a5a86", "#54466e", "#f2c85a", "#cf9a38", "#fff4d8", "#c08a50", "#9a6838"
FU, FU2, FU3, MK, MK2, HO, HO2, TG = "#7a4450", "#5c3244", "#a06458", "#d8402e", "#a82a28", "#ffe2ac", "#c8946a", "#ff5a78"
def rot(a): return np.array([math.cos(a), 0, math.sin(a)])
def tatter(g, c, r0, r1, y, L, col, n=11, th=.012): # torn hem round a tube
    for k in range(n): a = 2 * PI * k / n; d, w = rot(a), rot(a + PI / 2); l = L * rnd(.45, 1.1); p, q = np.array(c) + d * r0 + [0, y, 0], np.array(c) + d * r1 + [0, y - l, 0]; b = r0 * PI / n * 1.15; g.poly("plain", [p + w * b, p - w * b, q - w * .01, q + w * .01], col); g.poly("plain", [p - w * b, p + w * b, q + w * .01, q - w * .01], col)
def bone(g, a, b, r=.035, c=BONE): a, b = np.array(a, float), np.array(b, float); d = (b - a) / np.linalg.norm(b - a); e = np.cross(d, [0, 0, 1.]); e = np.array([1., 0, 0]) if np.linalg.norm(e) < .1 else e / np.linalg.norm(e); tube(g, [a, a * .7 + b * .3, a * .3 + b * .7, b], r * .8, c, 9, 3); [ell(g, p + e * s * r * .85 - d * k * r * .3, r * 1.12, c, 9, 7) for p, k in ((a, 1), (b, -1)) for s in (-1, 1)]
# ------------------------------------------------------------------ Silbon
def s_torso(): # pelvis at 0, shoulders at (+-.40, 1.02, 0), neck at (0, 1.10, .04)
    g = Geo(); sl(g, [(0, -.14, 0, .21, .16, TR), (0, .0, 0, .24, .18, TR), (0, .10, 0, .22, .17, TR)], TR, 16, 3)
    sl(g, [(0, .02, 0, .27, .20, SH2), (0, .20, .0, .245, .185, SH), (0, .48, .01, .27, .20, SH), (0, .78, .0, .33, .22, SH), (0, .98, -.02, .37, .20, SH), (0, 1.08, -.02, .24, .15, SH)], SH, 20, 4); tatter(g, (0, 0, 0), .27, .31, .06, .26, SH2, 15)
    # open shirt: a long wedge of chest with ribs, lapels, two buttons left
    for y0, y1, w0, w1 in ((.36, .60, .02, .085), (.60, .84, .085, .135), (.84, 1.03, .135, .15)):
        f = lambda x, y: (x, y, .02 + .205 * math.sqrt(max(0, 1 - (x / .40) ** 2)) + .008 - .05 * max(0, y - .85) * 2); g.poly("plain", [f(-w0, y0), f(w0, y0), f(w1, y1), f(-w1, y1)], SK2, nv=(4, 2))
    [tube(g, [(-w, y, .205), (0, y - .035, .238), (w, y, .205)], .017, SK, 7, 4) for y, w in ((.62, .07), (.71, .09), (.80, .11), (.89, .12))]; [tube(g, [(s * .015, .36, .235), (s * .10, .62, .235), (s * .165, .90, .205), (s * .15, 1.07, .13)], .026, SH2, 7, 4) for s in (-1, 1)]; [g.ball("plain", (.03, y, .222), .02, "#c8463a", 7, 5) for y in (.14, .26)]
    wb(g, "plain", -.16, .40, .185, .14, .14, .03, "#6a8ab0", .01); [g.box("plain", -.16 + .075 * s, .43 + .05 * i, .20, .03, .012, .012, K) for s in (-1, 1) for i in range(2)] # patch with stitches
    tube(g, [(.255 * math.cos(a), .10 + .01 * math.sin(5 * a), .20 * math.sin(a)) for a in np.linspace(0, 2 * PI, 15)], .028, JU, 8, 3, cap=False); ell(g, (.10, .10, .19), (.05, .045, .04), JU2); [sl(g, [(.10 + .02 * s, .08, .20, .016, .016), (.10 + .06 * s, -.08, .225, .016, .016), (.10 + .07 * s, -.22, .215, .022, .02)], JU, 7, 3) for s in (-1, 1)]
    # red neckerchief
    tube(g, [(.17 * math.cos(a), 1.10 - .045 * math.sin(a), -.01 + .15 * math.sin(a)) for a in np.linspace(0, 2 * PI, 15)], .045, "#d8322e", 9, 3, cap=False); sl(g, [(0, 1.05, .17, .05, .04), (.04, .95, .215, .07, .025), (.07, .82, .222, .012, .01)], "#d8322e", 9, 4, up=(0, 0, 1)); sl(g, [(0, 1.05, .17, .05, .04), (-.05, .97, .212, .06, .025), (-.09, .88, .215, .012, .01)], "#b82428", 9, 4, up=(0, 0, 1)); return g
def s_head(): # neck joint 0; chin about y .20, crown .75
    g = Geo(); sl(g, [(0, -.08, -.02, .085, .085), (0, .10, .01, .070, .075), (0, .24, .03, .075, .08)], SK2, 12, 4); [tube(g, [(s * .05, -.05, .05), (s * .035, .18, .10)], .014, SK, 6, 3) for s in (-1, 1)]; ell(g, (0, .09, .085), (.022, .03, .025), SK)
    sl(g, [(0, .17, .10, .055, .055), (0, .23, .09, .095, .095), (0, .32, .07, .125, .135, SK), (0, .42, .05, .150, .160), (0, .53, .04, .185, .185), (0, .64, .02, .185, .185), (0, .74, .0, .13, .14)], SK, 20, 5)
    for s in (-1, 1):
        ell(g, (s * .083, .535, .175), (.066, .058, .040), "#3a3a58", 14, 9); tube(g, [(s * .015, .575, .222), (s * .08, .618, .222), (s * .155, .585, .165)], .020, SK2, 8, 4) # socket, brow bone
        ell(g, (s * .115, .43, .135), (.05, .035, .05), lite(SK, .15), 10, 7); ell(g, (s * .19, .50, .0), (.03, .07, .045), SK2, 9, 7); sl(g, [(s * .175, .62, -.06, .03, .05), (s * .205, .44, -.07, .035, .05), (s * .20, .22, -.05, .03, .04), (s * .19, .06, -.02, .004, .004)], "#4a4460", 8, 4, up=(0, 0, 1)); sl(g, [(s * .15, .66, .05, .02, .05), (s * .195, .50, .06, .02, .03), (s * .20, .34, .05, .003, .003)], "#4a4460", 8, 4, up=(0, 0, 1))
    sl(g, [(0, .56, .20, .022, .025), (0, .49, .245, .028, .035), (0, .43, .285, .040, .035), (0, .405, .262, .030, .018)], lite(SK, .10), 11, 4); sl(g, [(-.19, .62, -.12, .06, .04), (0, .45, -.17, .17, .05), (0, .16, -.13, .12, .03), (.02, .0, -.10, .02, .01)], "#4a4460", 12, 4, up=(0, 0, 1)) # nose, hair behind
    # straw hat: wide wavy brim with a frayed rim, rings of plait, red band, a bite missing
    n = 40; A = np.linspace(0, 2 * PI, n + 1); W = lambda a: .055 * math.sin(2 * a + .6) + .03 * math.sin(3 * a); r1 = lambda a: .70 + .02 * math.sin(7 * a) - .16 * math.exp(-((a - 1.1) / .13) ** 2)
    P = lambda a, u, d: (math.cos(a) * (.19 + (r1(a) - .19) * u), .700 + .02 * math.sin(u * 3) - .08 * u * u + W(a) * u + d + .11 * max(0, math.sin(a)) * u, math.sin(a) * (.19 + (r1(a) - .19) * u) + .0)
    for d, c in ((.0, ST2), (.028, ST)): C = np.array([[srgb(lite(c, .16 * (i % 2))) for _ in A] for i in range(11)]); grid(g, "plain", [[P(a, u, d) for a in A] for u in np.linspace(0, 1, 11)], C, ctr=[(0, 2 if d == 0 else -2, 0)] * 11, wrap=True)
    tube(g, [P(a, 1, .014) for a in A[::2]], .022, ST2, 7, 2, cap=False); [g.cyl("plain", P(a, .97, .012), tuple(np.array(P(a, 1.0, .0)) + rot(a) * rnd(.04, .11) - [0, rnd(0, .05), 0]), .009, ST if k % 2 else ST2, .002, n=4, cap=False) for k, a in enumerate(np.linspace(0, 6.2, 34))]
    sl(g, [(0, .69, 0, .205, .205, ST), (0, .76, 0, .20, .20, ST), (0, .88, .0, .185, .175, ST), (0, .95, .0, .14, .12, ST2)], ST, 20, 4); sl(g, [(0, .705, 0, .216, .216), (0, .785, 0, .212, .212)], "#d8322e", 20, 2, cap=False); sl(g, [(-.16, .955, .02, .02, .02), (0, .925, .06, .07, .03), (.16, .955, .02, .02, .02)], ST2, 8, 3); return g
def s_whis(): # lips pushed out to whistle
    g = Geo(); sl(g, [(0, .315, .17, .075, .060), (0, .315, .225, .055, .050), (0, .318, .275, .046, .044, "#8a5a78"), (0, .320, .300, .040, .038, "#a86a88")], SK, 14, 4); ell(g, (0, .320, .322), (.020, .020, .008), K, 10, 6); [tube(g, [(s * .04, .36, .205), (s * .085, .34, .175), (s * .095, .29, .15)], .010, SK2, 6, 3) for s in (-1, 1)]; [ell(g, (s * .10, .335, .125), (.05, .055, .05), lite(SK, .12), 10, 7) for s in (-1, 1)]; return g
def grin(g, w, y, z, h, cur, dep, n=9, c="#fff4d0", gap=None): # curved row of long teeth on a dark mouth
    f = lambda s, v, o: (s * (w + o), y + cur * abs(s) ** 1.6 - v * h * (1 - .75 * abs(s) ** 3), z + o - dep * s * s); U = np.linspace(-1, 1, 19); grid(g, "plain", [[f(s, v, 0) for s in U] for v in (-.15, .5, 1.15)], K, ctr=[(0, y, z - 1)] * 3)
    for k in range(n):
        if k == gap: continue
        a, b = -1 + 2 * k / n + .03, -1 + 2 * (k + 1) / n - .03; [grid(g, "plain", [[f(s, v, .010) for s in np.linspace(a, b, 4)] for v in q], c, ctr=[(0, y, z - 1)] * 2) for q in ((.0, .46), (.56, 1.0))]
def s_grin(): g = Geo(); grin(g, .125, .335, .212, .085, .05, .11, 9, gap=6); [tube(g, [(s * .135, .43, .15), (s * .150, .38, .115), (s * .135, .32, .10)], .010, SK2, 6, 3) for s in (-1, 1)]; return g
def s_shock(): g = Geo(); ell(g, (0, .275, .165), (.075, .105, .05), K, 16, 10); tube(g, [(.078 * math.cos(a), .275 + .108 * math.sin(a), .185 - .02 * abs(math.cos(a))) for a in np.linspace(0, 2 * PI, 13)], .013, SK2, 7, 3, cap=False); [g.poly("plain", [(x - .014, .36, .213), (x + .014, .36, .213), (x + .010, .315, .216), (x - .010, .315, .216)][::-1], "#fff4d0") for x in (-.03, .0, .03)]; return g
def eyem(col, r, pup=True): # an eye that glows, looks along +z from its centre
    g = Geo(); ell(g, (0, 0, 0), r, col, 14, 10, m="glow"); pup and ell(g, (0, 0, r * .80), (r * .36, r * .36, r * .25), K, 10, 7); return g
def s_armu(): g = Geo(); sl(g, [(0, .07, 0, .07, .07, SH), (0, 0, 0, .115, .115, SH), (0, -.22, 0, .088, .09, SH), (0, -.52, 0, .085, .085, SH), (0, -.66, 0, .10, .10, SH2)], SH, 13, 4); tatter(g, (0, 0, 0), .10, .12, -.64, .18, SH2, 10); sl(g, [(0, -.5, 0, .045, .045), (0, -.80, 0, .046, .046), (0, -.86, 0, .052, .052)], SK, 10, 4); return g
def s_arml(): g = Geo(); sl(g, [(0, .03, 0, .05, .05), (0, -.12, 0, .056, .052), (0, -.45, 0, .040, .038), (0, -.80, 0, .034, .030), (0, -.88, 0, .042, .030)], SK, 10, 4); tube(g, [(.030, -.2, .03), (.022, -.55, .028), (.018, -.82, .022)], .008, SK2, 5, 3); return g
def finger(g, P, r, c, nail): tube(g, P, r, c, 7, 3, r2=r * .72); [ell(g, p, r * 1.25, c, 7, 6) for p in P[1:-1]]; p, q = np.array(P[-2], float), np.array(P[-1], float); d = (q - p) / np.linalg.norm(q - p); sl(g, [(*(q - d * r), r * .7, r * .6), (*(q + d * r * 1.6), r * .5, r * .4), (*(q + d * r * 3.4), .002, .002)], nail, 7, 3)
def hand(sk, nail, k, curl): # palm along -y, fingers forward (+z) when curled
    g = Geo(); sl(g, [(0, .02, 0, .032 * k, .028 * k), (0, -.05 * k, .0, .055 * k, .030 * k), (0, -.12 * k, .004, .064 * k, .030 * k), (0, -.16 * k, .008, .052 * k, .024 * k)], sk, 12, 4)
    for i, x in enumerate((-.045, -.015, .015, .045)): L = k * (.17 if i in (1, 2) else .145); c = curl; a0, a1, a2 = -.05 + .75 * c, .25 + 1.6 * c, .45 + 2.7 * c; p = np.array([x * k, -.155 * k, .008]); s = lambda a: np.array([x * (.6 - c), -math.cos(a), math.sin(a)]); P = [p, p + s(a0) * L * .42]; P.append(P[-1] + s(a1) * L * .34); P.append(P[-1] + s(a2) * L * .28); finger(g, P, .0155 * k, sk, nail)
    finger(g, [(.05 * k, -.05 * k, .01), (.095 * k, -.09 * k, .035 * k), (.10 * k - .05 * k * curl, -.14 * k, .07 * k)], .017 * k, sk, nail); return g
def s_open(): return hand(SK, "#4a4460", 1.55, .12)
def s_fist(): return hand(SK, "#4a4460", 1.45, .85)
def s_legu(): g = Geo(); sl(g, [(0, .08, 0, .10, .10), (0, -.05, 0, .125, .125), (0, -.45, .01, .098, .10), (0, -.90, 0, .088, .09)], TR, 14, 4); wb(g, "plain", .0, -.78, .075, .15, .17, .04, "#c8763a", .012); [g.box("plain", .06 * s, -.76 + .05 * i, .098, .03, .012, .01, K) for s in (-1, 1) for i in range(3)]; return g
def s_legl(): g = Geo(); sl(g, [(0, .04, 0, .088, .09), (0, -.20, -.01, .092, .095), (0, -.42, 0, .105, .105, TR2)], TR, 14, 4); tatter(g, (0, 0, 0), .105, .125, -.40, .22, TR2, 11); sl(g, [(0, -.3, -.02, .05, .055), (0, -.60, -.01, .042, .045), (0, -.84, 0, .040, .045), (0, -.90, .0, .046, .055)], SK, 10, 4); return g
def foot(sk, nail, k): g = Geo(); sl(g, [(0, .01, -.06 * k, .04 * k, .035 * k), (0, .015, .0, .052 * k, .055 * k), (0, -.005, .10 * k, .062 * k, .042 * k), (0, -.022, .20 * k, .072 * k, .026 * k)], sk, 12, 4); [(ell(g, (x * k, -.02, (.245 - abs(x) * .55 + (.02 if i == 0 else 0)) * k), (.021 * k * (1.3 if i == 0 else 1), .020 * k, .036 * k), sk, 9, 6), ell(g, (x * k, -.008, (.268 - abs(x) * .55 + (.02 if i == 0 else 0)) * k), (.012 * k, .010 * k, .014 * k), nail, 7, 5)) for i, x in enumerate((-.055, -.022, .008, .036, .06))]; return g
def s_foot(): return foot(SK, "#4a4460", 1.35)
def s_bone(): g = Geo(); bone(g, (0, -.42, 0), (0, .42, 0), .062); return g
def sack(op=False): # neck at 0, belly hangs down 1.1; bones come out, patches, rope
    g = Geo(); prof = [(0, .10, 0, .19, .18, JU2), (0, .0, 0, .11, .11, JU2), (0, -.12, 0, .23, .20, JU), (0, -.40, .0, .40, .33, JU), (0, -.72, .02, .47, .38, JU), (0, -.98, .0, .38, .31, JU2), (0, -1.06, .0, .20, .17, JU2)]
    if op: prof = [(0, .22, 0, .52, .48, JU)] + [(0, .05, 0, .47, .42, JU)] + prof[3:]
    n0 = Geo(); sl(g, prof, JU, 22, 5, cap=not op)
    P = g.m["plain"]["p"][-1]; P += np.c_[.018 * np.sin(P[:, 1] * 17 + P[:, 2] * 9), .0 * P[:, 1], .018 * np.sin(P[:, 1] * 15 + P[:, 0] * 11)]
    [tube(g, [(.125 * math.cos(a), dy, .125 * math.sin(a)) for a in np.linspace(0, 2 * PI, 13)], .024, "#f0dcae", 7, 3, cap=False) for dy in ((-.02, .02) if not op else ())]
    for x, y, z, c, w in ((.18, -.62, .37, "#7a90b8", .24), (-.24, -.85, .30, "#c8463a", .18)): wb(g, "plain", x, y, z, w, w, .035, c, .012); [g.box("plain", x + s * w * .5, y + w * (.15 + .3 * i), z + .018, .045, .014, .012, "#fff4d8") for s in (-1, 1) for i in range(3)]
    if not op: bone(g, (.05, -.05, .02), (.20, .34, .06), .042); bone(g, (-.04, -.02, .0), (-.17, .26, -.05), .036); bone(g, (0, 0, .05), (.0, .20, .14), .030); bone(g, (-.30, -.52, .16), (-.62, -.42, .26), .038)
    return g
def s_sack(): return sack()
def s_sacko(): return sack(True)
# ------------------------------------------------------------------ Krampus
def shag(g, P, rows, n, L, cols, w=.05, a0=0, a1=2 * PI, out=.35, seed=1): # tufts on a body given by P(u, a) -> point, normal
    q = random.Random(seed)
    for i in range(rows):
        for k in range(n):
            u = (i + .5) / rows; a = a0 + (a1 - a0) * (k + (.5 if i % 2 else 0) + q.uniform(-.15, .15)) / n; p, d = P(u, a); l = L * q.uniform(.75, 1.25); s = np.array([q.uniform(-.25, .25), -1, 0]) + d * out; s /= np.linalg.norm(s); c = cols[q.randrange(len(cols))]; p = p - d * .015
            sl(g, [(*(p - s * l * .12), w * .7, w * .5), (*(p + s * l * .35 + d * .02), w, w * .55), (*(p + s * l * .75 + d * .015), w * .55, w * .3), (*(p + s * l), .003, .003)], c, 5, 2, cap=False)
def surf(R0): # rings (y, rx, rz[, z]) -> P(u, a)
    R0 = np.array([(*r, 0) if len(r) == 3 else r for r in R0], float); X = np.linspace(0, 1, len(R0))
    def P(u, a): y, rx, rz, z = (np.interp(u, X, R0[:, j]) for j in range(4)); d = np.array([math.cos(a) / rx, 0, math.sin(a) / rz]); return np.array([rx * math.cos(a), y, z + rz * math.sin(a)]), d / np.linalg.norm(d)
    return P
FC = [FU, FU, FU2, FU3]
def k_torso(): # pelvis 0, shoulders (+-.44, .84, 0), neck (0, .92, .06)
    g = Geo(); S = [(.98, .20, .17, .02), (.86, .44, .29, .0), (.62, .50, .35, .02), (.32, .44, .34, .05), (.05, .38, .30, .03), (-.16, .34, .26, .0)]; sl(g, [(0, y, z, a, b) for y, a, b, z in S[::-1]], FU2, 20, 4); shag(g, surf(S), 8, 20, .24, FC, .052)
    # chest and belly of bare red skin, leather straps, belt with four big bells
    f = lambda x, y: (x, y, .06 + (.345 if y < .75 else .345 - (y - .75) * .35) * math.sqrt(max(0, 1 - (x / .52) ** 2)) + .012); [ell(g, f(s * .10, .70), (.12, .075, .03), MK2, 12, 8) for s in (-1, 1)]; [ell(g, f(s * .075, y), (.075, .055, .04), MK2, 10, 7) for s in (-1, 1) for y in (.55, .45, .35)]
    for s in (-1, 1): tube(g, [(s * .33, .92, .10), (s * .24, .72, .36), (s * .08, .48, .43), (-s * .10, .22, .43), (-s * .22, .10, .38)], .034, "#8a4a2a", 7, 4); [ell(g, p, .022, GOLD, 8, 6) for p in ((s * .275, .80, .30), (s * .16, .60, .425), (-s * .01, .35, .455))]
    ell(g, (0, .47, .465), (.075, .075, .025), GOLD, 14, 8); ell(g, (0, .47, .49), (.03, .03, .015), MK, 10, 6)
    tube(g, [(.44 * math.cos(a), .06, .02 + .37 * math.sin(a)) for a in np.linspace(0, 2 * PI, 19)], .055, "#8a4a2a", 9, 3, cap=False); [bell(g, .43 * math.cos(a), -.08 - .015 * math.sin(a), .05 + .40 * math.sin(a), .115) for a in (.35, .98, 1.57, 2.16, 2.79)]; return g
def k_head(): # neck joint 0, chin .05, crown .52, horns above 1.0
    g = Geo(); P = surf([(.50, .16, .15, -.02), (.36, .27, .24, -.03), (.12, .29, .24, -.05), (-.10, .30, .24, -.04)]); sl(g, [(0, -.12, -.04, .28, .22), (0, .12, -.04, .27, .22), (0, .36, -.02, .25, .22), (0, .52, .0, .13, .12)], FU2, 18, 4); shag(g, P, 6, 20, .22, FC, .046, a0=PI * .85, a1=PI * 2.15, out=.55, seed=3)
    # face: wooden-mask red, heavy brow, hooked nose, chin
    sl(g, [(0, .03, .16, .07, .06), (0, .08, .17, .135, .10), (0, .18, .15, .195, .145), (0, .30, .13, .205, .150), (0, .40, .10, .19, .145), (0, .49, .06, .11, .09)], MK, 20, 5); ell(g, (0, .055, .235), (.055, .045, .04), lite(MK, .12), 12, 8)
    for s in (-1, 1):
        ell(g, (s * .088, .315, .232), (.070, .055, .045), MK2, 13, 9); sl(g, [(s * .022, .345, .285, .024, .024), (s * .09, .385, .285, .040, .034), (s * .17, .425, .21, .034, .028), (s * .215, .46, .15, .008, .008)], MK2, 10, 4); ell(g, (s * .135, .225, .225), (.062, .045, .055), lite(MK, .14), 11, 8)
        sl(g, [(s * .20, .30, .02, .035, .05), (s * .33, .34, .0, .07, .045), (s * .45, .30, -.02, .045, .03), (s * .54, .24, -.02, .004, .004)], MK2, 10, 4, up=(0, 0, 1)); sl(g, [(s * .25, .31, .045, .012, .02), (s * .34, .33, .042, .040, .016), (s * .46, .285, .012, .004, .004)], TG, 8, 3, up=(0, 0, 1)); tube(g, [(s * .47, .27 + .035 * math.cos(a), .0 + .035 * math.sin(a)) for a in np.linspace(0, 2 * PI, 9)], .009, GOLD, 6, 3, cap=False)
        # ram horns: up, back, out and forward, with rings
        H = cr([(s * .13, .46, .06), (s * .20, .64, .0), (s * .34, .80, -.10), (s * .52, .86, -.12), (s * .66, .78, -.02), (s * .68, .64, .10), (s * .60, .58, .18)], 6); m = len(H) - 1; sl(g, [(*p, .078 * (1 - (i / m) ** 1.4) + .006, .078 * (1 - (i / m) ** 1.4) + .006, HO if i % 3 else HO2) for i, p in enumerate(H)], HO, 12, 2)
    sl(g, [(0, .37, .275, .026, .026), (0, .30, .335, .036, .036), (0, .235, .385, .048, .042), (0, .205, .345, .034, .022)], lite(MK, .06), 11, 4); [ell(g, (s * .024, .212, .372), (.010, .008, .012), K, 7, 5) for s in (-1, 1)]; ell(g, (.028, .275, .378), (.016, .014, .014), "#7a1a28", 8, 6)
    # beard and moustache-like whiskers
    for k in range(9): a = (k - 4) / 4; sl(g, [(a * .15, .06 + .07 * a * a, .20 - .08 * a * a, .035, .03), (a * .17, -.07 + .06 * a * a, .235 - .10 * a * a, .042, .03), (a * .15 + .02, -.24 + .10 * abs(a) + .03 * (k % 2), .24 - .10 * a * a, .003, .003)], FU2 if k % 2 else FU, 7, 3, up=(0, 0, 1))
    [sl(g, [(x, .47, .13, .035, .03), (x * 1.3, .53, .19, .035, .025), (x * 1.9, .47, .235, .003, .003)], FU3, 7, 3) for x in (-.07, -.02, .035, .08)]; return g
def k_tongue(g, L=.42): P = cr([(0, .150, .20), (0, .150, .30), (.005, .09, .375), (.02, -.04, .370), (.05, .10 - L, .345), (.085, .05 - L, .39)], 5); n = len(P) - 1; W = lambda i: .058 * (1 - (i / n) ** 4) + .006; grid(g, "gloss", [[(p[0] + math.cos(a) * W(i), p[1] + math.sin(a) * .012, p[2] + .016 * math.sin(a) + .010 * (1 - abs(math.cos(a)))) for a in np.linspace(0, 2 * PI, 13)] for i, p in enumerate(P)], TG, ctr=P, wrap=True); tube(g, [p + [0, .004, .024] for p in P[4:-4]], .006, "#d83a5a", 5, 1)
def fangs(g, y=.165, z=.268, up=True): [sl(g, [(s * .105, y - (0 if up else .02), z - .03, .017, .015), (s * .108, y + (.045 if up else -.05), z - .015, .012, .011), (s * .10, y + (.085 if up else -.09), z - .015, .002, .002)], "#fff4d8", 7, 3) for s in (-1, 1)]
def k_grin(): g = Geo(); grin(g, .155, .185, .292, .075, .075, .135, 10, "#fff0c0"); fangs(g); k_tongue(g); return g
def k_roar(): g = Geo(); ell(g, (0, .135, .235), (.135, .085, .06), K, 18, 10); [g.poly("plain", [(x - .016, .205 - x * x * 1.5, .288 - x * x * 3), (x + .016, .205 - x * x * 1.5, .288 - x * x * 3), (x, .158, .298 - x * x * 3), (x, .158, .298 - x * x * 3)][::-1], "#fff0c0") for x in (-.09, -.055, -.02, .02, .055, .09)]; fangs(g, .10, .275); k_tongue(g, .30); return g
def k_sad(): g = Geo(); tube(g, [(-.10, .115, .262), (-.05, .150, .292), (0, .160, .300), (.05, .150, .292), (.10, .115, .262)], .014, K, 7, 4); fangs(g, .13, .272); return g
def limbs(P, rows, n, L, seed, cut=1.0): S = [(y, r, r) for y, r in P]; g = Geo(); sl(g, [(0, y, 0, r, r) for y, r in P[::-1]], FU2, 12, 3); shag(g, surf(S), rows, n, L, FC, .046, seed=seed); return g
def k_armu(): return limbs([(.08, .13), (-.05, .165), (-.30, .135), (-.58, .11)], 5, 10, .20, 11)
def k_arml(): g = limbs([(.03, .11), (-.12, .125), (-.38, .098), (-.52, .075)], 5, 9, .18, 12); tube(g, [(.092 * math.cos(a), -.52, .092 * math.sin(a)) for a in np.linspace(0, 2 * PI, 11)], .032, "#6a7088", 8, 3, cap=False); g.ball("plain", (.0, -.52, .11), .03, "#a8b0c4", 8, 6); return g
def k_open(): return hand(MK, "#33242c", 1.95, .16)
def k_fist(): return hand(MK, "#33242c", 1.85, .85)
def k_legu(): return limbs([(.08, .17), (-.08, .205), (-.32, .165), (-.54, .115)], 5, 11, .22, 13)
def k_legl(): return limbs([(.03, .115), (-.14, .13), (-.34, .10), (-.42, .095)], 4, 9, .20, 14)
def k_hoof(): g = Geo(); [sl(g, [(s * .055, .05, .0, .06, .08, "#33242c"), (s * .062, -.01, .04, .068, .11, "#33242c"), (s * .066, -.055, .07, .072, .135, "#4a3440")], "#33242c", 12, 3, pw=.85) for s in (-1, 1)]; shag(g, surf([(.13, .10, .10), (.03, .12, .13, .02)]), 2, 11, .13, FC, .04, seed=15); return g
def k_foot(): g = foot(MK, "#33242c", 1.55); shag(g, surf([(.14, .09, .09), (.06, .10, .10)]), 1, 10, .12, FC, .04, seed=16); return g
def k_bask(): # wicker pack: bottom 0, rim at .95, open; back of Krampus is on its +z side
    g = Geo(); n = 18; W = lambda y: .30 + .12 * y / .95
    for r in range(9):
        y = .03 + r * .105; Q = np.linspace(0, 2 * PI, 2 * n + 1); tube(g, [((W(y) + .022 * (1 if (k + r) % 2 else -1)) * math.cos(a), y, (W(y) + .022 * (1 if (k + r) % 2 else -1)) * .86 * math.sin(a)) for k, a in enumerate(Q)], .046, "#d8a25a" if r % 2 else "#c08844", 6, 1, cap=False)
    [tube(g, [(W(y) * math.cos(a), y, W(y) * .86 * math.sin(a)) for y in (0, .5, .98)], .022, "#8a5a30", 6, 3) for a in np.arange(n) * 2 * PI / n]; tube(g, [(W(.98) * math.cos(a), .98, W(.98) * .86 * math.sin(a)) for a in np.linspace(0, 2 * PI, 25)], .042, "#8a5a30", 8, 2, cap=False); grid(g, "plain", [[(r * math.cos(a), .70, r * .86 * math.sin(a)) for a in np.linspace(0, 2 * PI, 19)] for r in (.001, .40)], K, ctr=[(0, 0, 0)] * 2, wrap=True)
    [tube(g, [(s * .20, .85, .30), (s * .26, 1.02, .46), (s * .24, .7, .60)], .03, "#8a4a2a", 7, 3) for s in (-1, 1)]; return g
def k_birch(): # bundle of twigs, held at 0
    g = Geo(); q = random.Random(4)
    for k in range(20): a, r = q.uniform(0, 2 * PI), .045 * math.sqrt(q.random()); d = rot(a); L = q.uniform(.75, 1.1); tube(g, [(d[0] * r, -.30, d[2] * r), (d[0] * r, .10, d[2] * r), (d[0] * (r + .07), .50, d[2] * (r + .07)), (d[0] * (r + .20) + q.uniform(-.05, .05), L, d[2] * (r + .20))], .013, "#a8703c" if k % 3 else "#8a5630", 5, 3, r2=.004)
    [tube(g, [(.062 * math.cos(a), y, .062 * math.sin(a)) for a in np.linspace(0, 2 * PI, 9)], .018, "#d8322e", 6, 3, cap=False) for y in (-.12, -.08, .12, .16)]; return g
def k_link(): g = Geo(); tube(g, [(.036 * math.cos(a), .062 * math.sin(a), 0) for a in np.linspace(0, 2 * PI, 11)], .014, "#8a94ac", 6, 2, cap=False); return g
def k_bell(): g = Geo(); bell(g, 0, 0, 0, .30); tube(g, [(.06 * math.cos(a), .33 + .06 * math.sin(a), 0) for a in np.linspace(0, 2 * PI, 9)], .022, GOLD2, 7, 3, cap=False); return g
M = dict(s_eye=lambda: eyem("#fff27a", .040), k_eye=lambda: eyem("#ffe24a", .046), **{k: v for k, v in list(globals().items()) if k[:2] in ("s_", "k_") and callable(v) and k != "k_tongue"})
if __name__ == "__main__":
    for n in sys.argv[1:] or M: A = M[n]().arrays(); bake(A, 24, .5, .75, skip=("glow",)); save(A, "mo_" + n[0] + n[2:] + ".bin")
