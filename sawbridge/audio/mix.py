"""Sound of sawbridge: our theme (pizzicato, walking bass), one effect per gesture. It stops once: on the missing beam."""
import json, os, sys, numpy as np
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); sys.path.insert(0, os.path.join(ROOT, "..", "paper"))
from sound2 import *
S, c = [], []
for w in json.load(open(os.path.join(ROOT, "voice", "words.json"))):
    c.append(w)
    if w["word"][-1] in ".!?": S.append(c); c = []
assert len(S) == 26, [s[0]["word"] for s in S]
at = lambda i, j=0: S[i][j]["start"]; end = lambda i: S[i][-1]["end"]; DUR = S[-1][-1]["end"] + 1.5; N = int(DUR * SR); sfx = np.zeros(N); P = lambda x, t, g=1.0: place(sfx, x, max(0, t), g)
music = theme(DUR, 118, stops=[(at(17) - .1, at(18) - .05)], low=[(at(3), at(6)), (at(18), at(20))], up=2)[:N]
def sawing(a, b, g=.7): [P(scrape(.2), a + k * .29, g * (1 if k % 2 else .7)) for k in range(int((b - a) / .29))]
def clink(t, n=5, g=.5): [P(coins(), t + .22 * k, g) for k in range(n)]
sawing(0, at(3), .8); P(whoosh(.5, 300, 2200), at(0, 5) - .2, .8); P(wind(1.6), at(0, 5), .5); P(gull(), at(0, 7), .4)
P(murmur(1.4, 1), at(1) - .1, .5); P(boing(), at(1, 2), .3); P(bubbles(1.0), at(2), .5); P(squeak(), at(2, 4), .3)
P(whoosh(.4, 400, 2400), at(3) - .2, .6); P(wind(2.0), at(3), .4); P(ding(), at(3, 4), .4); P(rumble(end(5) - at(4) + .3), at(4), .7); [P(step(), at(4) + .3 * k, .6) for k in range(5)]
P(oink(), at(5, 4), 1.0); P(thump(), at(5, 4), .9); P(boom(1.0), at(6, 2), .6); P(rumble(2.0), at(6), .5); P(oink(), at(6, 9), .7)
clink(at(7), 5); P(baa(), at(7, 3), .9); P(chomp(), at(7, 3) + .35, 1.0); P(ding(), at(7, 5), .7); P(sparkle(), at(7, 5) + .1, .6); P(chomp(), end(7) - .05, .9)
sawing(at(8), at(8, 4), .6); P(scrape(.3), at(8, 4), 1.0); P(snip(), at(8, 4) + .05, .8)
[P(thump(), at(9) + .31 * k, .6) for k in range(5)]; [P(boing(), at(9) + .62 * k, .35) for k in range(2)]; P(step(), at(10), .8); P(step(), at(10) + .3, .8); P(thump(), at(11, 3), .9); P(scrape(.4), at(11, 3) + .15, .9); P(gasp(.4), at(11, 3) + .2, .6)
P(growl(.5), at(12), .5); P(whoosh(.35, 300, 1800), at(13) - .2, .6); P(rumble(1.2), at(13), .5); [P(step(), at(14) + .28 * k, .6) for k in range(4)]; [P(step(), at(15) + .3 * k, .9) for k in range(9)]
P(flute(84, .25), at(15, 6) - .05, .7); P(flute(91, .45), at(15, 6) + .22, .7); P(whoosh(.3, 400, 2000), at(16) - .15, .6); P(tick(), at(17), .9); [P(thump(), at(17) + .42 * k, .5) for k in range(4)]
P(rumble(end(18) - at(18)), at(18), 1.0); [P(scrape(.18), at(18) + .5 * k, .7) for k in range(5)]; P(snare_roll(1.0), at(19) - 1.0, .4)
P(crash(2.0), at(19) - .03, 1.1); P(boom(1.3), at(19), 1.2); P(splash(), at(20, 3), .5); P(whoosh(.9, 2400, 200), at(20, 1), .8); P(boom(1.2), at(20, 3), .9); P(boing(), at(20, 4), .8); P(crash(1.4), at(20, 7), .6); clink(at(20, 7), 5, .7)
clink(at(21), 6, .6); P(crowd(1.4), at(21) + .1, .5); P(sparkle(), at(22, 6), .7); [P(step(), at(22) + .3 * k, .4) for k in range(9)]; P(baa(), at(22, 9), .5)
[P(scrape(.14), at(23) + .27 * k, .6) for k in range(int((at(25) - at(23)) / .27))]; P(sparkle(), at(24, 2), .5)
P(horn(1.3), at(25) - .1, .5); P(rumble(DUR - at(25)), at(25), .4); P(ding(), at(25, 1), .7)
master(ROOT, music, sfx)
