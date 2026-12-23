"""How alive is the picture once the camera move is removed. python3 agents/misura_vita.py film.mp4 ...
vita% = pixels still changing after the camera fit; fermi% = frames where almost nothing moves; scatti% = pose pops: frames whose change is over 3x that of both neighbours (cuts left out)."""
import sys, cv2, numpy as np
def run(p):
    c = cv2.VideoCapture(p); fps = c.get(5); pr = None; R = []
    while True:
        ok, f = c.read()
        if not ok: break
        g = cv2.cvtColor(cv2.resize(f, (270, 480), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY); g[285:345] = 0  # captions
        if pr is not None:
            v = np.nan; a = cv2.goodFeaturesToTrack(pr, 220, .01, 8)
            if a is not None and len(a) > 20:
                b, s, _ = cv2.calcOpticalFlowPyrLK(pr, g, a, None); k = s.ravel() == 1
                M = cv2.estimateAffinePartial2D(a[k], b[k], ransacReprojThreshold=1.5)[0] if k.sum() > 15 else None
                if M is not None: v = (cv2.absdiff(cv2.warpAffine(pr, M, (270, 480)), g)[12:-12, 12:-12] > 28).mean() * 100
            R.append(v)
        pr = g
    v = np.nan_to_num(np.array(R), nan=99); cut = v > 25; ok = ~cut; q = v[ok]
    near = np.maximum(np.r_[0, v[:-1]], np.r_[v[1:], 0]); pops = ok & (v > .5) & (v > 3 * near)
    print(f"{p.split('/')[-1][:26]:27}{q.mean():8.2f}{np.median(q):8.2f}{(q < .15).mean() * 100:8.1f}{pops.sum() / len(v) * fps * 60:9.0f}{cut.sum():7.0f}")
print(f"{'':27}{'vita%':>8}{'mediana':>8}{'fermi%':>8}{'scatti/m':>9}{'tagli':>7}")
for p in sys.argv[1:]: run(p)
