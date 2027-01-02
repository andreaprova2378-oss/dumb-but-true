"""This man is nailing his dinner table to the ceiling (2/1/2027). Only the test shot for now: the story waits for Andrea's yes (see ceiling/SCRIPT.md)."""
from recita import *

ARM.update(nail=(.66, 1.2, 1.35, .35, 1.25, -.75), steady=(.66, 1.2, 1.45, .6, 1.75, -.35), paper=(.62, 1.2, 1.3, 1.5, 1.0, 1.0))
UP, ON = (lambda *a: ("upturned",) + a), (lambda *a: ("floored",) + a)
FURN = [UP("table", .48, -.15, 0), UP("rug", .48, .05, 0), UP("chair", 1.66, -.25, 1.3), ON("stepladder", -.72, -.62, 0, 1.08), ON("bed", -1.0, 1.66, pi / 2), ON("nailbox", .0, -1.5), ON("chair", 1.38, -1.1, -2.5, False),
        ("clock", 1.09, 2.36, 3.1, 11, 55), ("shelf", -.35, 1.95)]

shot("01a", 30, "room",
     [(0, (-.25, -6.3, 1.45), (.12, 0, 2.06), 37, 4), (30, (-.05, -5.7, 1.35), (.12, 0, 2.12), 37, 1)],
     [A(.37, lambda f: (1.72, 6.2, 0), lambda f: spec(f, 5, "banker", "smirk", "angry", "smirk", [(0, "hip")], [(0, "chin")]), 150),
      A(.37, lambda f: (-.72, -.78, 1.16), lambda f: spec(f, 2, "hero", "side", "cocky", "smirk", [(0, "hip")], [(0, "nail")], hm="1.25,-.75,%d" % (22 + 30 * abs(sin(f * .35))), tw="0.3"), 300)],
     props=FURN, cap=[(0, "This man is nailing")])
