"""How EMPTY is the frame, against Rick: share of 12x12 px tiles (at 360x640) with nothing in them, whole frame / top third / bottom third, and how much moves.
usage: python3 agents/misura_vuoto.py film.mp4 ..."""
import cv2, sys, os, numpy as np
def row(p, n=30):
    c = cv2.VideoCapture(p); N = int(c.get(7)); out = []
    for i in np.linspace(N * 0.03, N * 0.96, n).astype(int):
        c.set(1, int(i)); ok, a = c.read(); ok2 = ok; b = None
        for _ in range(6): ok2, b = c.read()
        if not (ok and ok2): continue
        a, b = [cv2.GaussianBlur(cv2.cvtColor(cv2.resize(x, (360, 640), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY), (0, 0), 1).astype(float) for x in (a, b)]
        g = np.hypot(cv2.Sobel(a, 6, 1, 0), cv2.Sobel(a, 6, 0, 1))[:636, :].reshape(53, 12, 30, 12).max((1, 3)); e = g < 22
        out.append([e.mean() * 100, e[:18].mean() * 100, e[35:].mean() * 100, (np.abs(a - b) > 8).mean() * 100])
    return np.mean(out, 0)
if __name__ == "__main__":
    print(f"{'':26} vuoto%  alto%  basso%  movimento%"); R = []
    for p in sys.argv[1:]: r = row(p); R.append(r); print(f"{os.path.basename(p)[-26:]:26}" + "".join(f"{x:7.1f}" for x in r))
    print(f"{'MEDIA':26}" + "".join(f"{x:7.1f}" for x in np.mean(R, 0)))
