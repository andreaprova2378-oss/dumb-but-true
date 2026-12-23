"""Painted, tileable textures for the city (our own, numpy + PIL): light greys that the vertex colours tint. python3 tex.py"""
import numpy as np, cairosvg, io
from PIL import Image, ImageFilter
R = np.random.default_rng(7); N = 512
def noise(n=N, f=4, o=5, sx=1, sy=1):
    """tileable fractal noise 0..1; sx/sy stretch it"""
    z = np.zeros((n, n)); fx = np.fft.fftfreq(n) * n
    kx, ky = np.meshgrid(fx * sx, fx * sy); k = np.hypot(kx, ky); k[0, 0] = 1e9; a = 1 / np.maximum(k, f) ** 1.7
    z = np.fft.ifft2(np.fft.fft2(R.normal(size=(n, n))) * a).real; z -= z.min(); return z / z.max()
def save(name, a, blur=0.6): Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(blur)).save(f"tex/{name}.jpg", quality=90)
def col(v, c): return v[..., None] * np.array(c)
yy, xx = np.mgrid[0:N, 0:N]
def brick(rows=16, cols=6): # 2 m tile
    h, w = N / rows, N / cols; r = (yy // h).astype(int); off = (r % 2) * w / 2; c = ((xx + off) // w).astype(int) % cols; fx, fy = ((xx + off) % w), yy % h
    e = np.minimum(np.minimum(fx, w - fx), np.minimum(fy, h - fy)) + 1.6 * (noise(f=30) - .5); t = R.uniform(.74, 1.04, (rows, cols))[r, c]; v = t * (.86 + .24 * noise(f=6)) ; v = np.where(fy < 5, v * 1.1, np.where(fy > h - 6, v * .84, v))
    m = np.clip((e - 1.2) / 1.8, 0, 1); a = col(v, (1, .97, .95)); return a * m[..., None] + (1 - m[..., None]) * np.array([.70, .62, .62]) * .86
save("brick", brick())
v = .84 + .2 * noise(f=3) - .1 * noise(f=20); st = noise(f=5, sx=1, sy=.12); save("plaster", col(v - .1 * np.clip(st - .6, 0, 1), (1, 1, 1)))
h, w = N / 4, N / 2; r = (yy // h).astype(int); fx, fy = (xx + (r % 2) * w / 2) % w, yy % h; e = np.minimum(np.minimum(fx, w - fx), np.minimum(fy, h - fy)); v = (.84 + .18 * noise(f=5)) * R.uniform(.9, 1.04, (4, 2))[r, ((xx + (r % 2) * w / 2) // w).astype(int) % 2]; save("stone", col(np.where(e < 3, v * .62, np.where(e < 7, v * 1.07, v)), (1, 1, .99)))
v = .80 + .13 * noise(f=3) + .16 * (noise(f=70) - .5) * 2; sp = R.random((N, N)); v = np.where(sp > .985, v + .2, np.where(sp < .02, v - .2, v)); cr = np.abs(noise(f=4) - .5); v = np.where(cr < .0035, v * .62, v); save("asphalt", col(v, (1, .99, 1.0)), .8)
e = np.minimum(np.minimum(xx % 256, 256 - xx % 256), np.minimum(yy % 256, 256 - yy % 256)); v = (.86 + .16 * noise(f=4) + .05 * (noise(f=60) - .5)) * R.uniform(.93, 1.03, (2, 2))[yy // 256, xx // 256]; v = np.where(e < 3, v * .55, np.where(e < 6, v * 1.06, v)); sp = np.where((noise(f=26) > .82), .86, 1); save("slab", col(v * sp, (1, .99, .97)))
v = .8 + .22 * noise(f=6) + .22 * (noise(f=110) - .5); save("gravel", col(v, (1, 1, 1)), .5)
v = .82 + .2 * noise(f=6, sx=1, sy=.1) ; v = np.where(xx % 64 < 4, v * .5, np.where(xx % 64 < 8, v * 1.1, v)); save("wood", col(v, (1, .98, .95)))
v = .9 + .1 * noise(f=4, sx=.2, sy=1); v = np.where(yy % 32 < 4, v * .55, np.where(yy % 32 < 9, v * 1.08, v)); save("metal", col(v, (1, 1, 1)))
v = .7 + .36 * noise(f=14); save("leaf", col(v, (1, 1, .9)))
save("plain", col(.95 + .06 * noise(f=4), (1, 1, 1)))
# awning stripes, far facades (window grid), glass
s = (xx // 64) % 2; save("stripe", np.where(s[..., None], np.array([1, .98, .94]), np.array([.80, .22, .20])) * (.92 + .1 * noise(f=5))[..., None])
def far(wf, hf, wall, glass, ww=.55, wh=.6):
    fx, fy = (xx % (N / wf)) / (N / wf), (yy % (N / hf)) / (N / hf); ix, iy = (xx // (N / wf)).astype(int), (yy // (N / hf)).astype(int); inn = (abs(fx - .5) < ww / 2) & (abs(fy - .5) < wh / 2); rim = (abs(fx - .5) < ww / 2 + .05) & (abs(fy - .5) < wh / 2 + .05); g = R.uniform(.7, 1.25, (hf, wf))[np.minimum(iy, hf - 1), np.minimum(ix, wf - 1)]
    a = col(.86 + .16 * noise(f=5), wall); a[rim] *= .55; a[inn] = (np.array(glass) * (g * (1.1 - .5 * fy))[..., None])[inn]; sill = (abs(fx - .5) < ww / 2 + .06) & (fy > .5 + wh / 2) & (fy < .57 + wh / 2); a[sill] = 1; return a
save("far1", far(6, 6, (1, 1, 1), (.35, .45, .58))); save("far2", far(8, 8, (.92, .95, 1), (.42, .60, .74), .82, .72)); save("far3", far(5, 7, (1, .98, .95), (.28, .36, .5), .42, .62))
v = np.clip(.75 - .5 * yy / N + .1 * noise(f=3), 0, 1); d = ((xx + yy * .7) % 512) / 512; v = v + .16 * ((d > .3) & (d < .42)) + .1 * ((d > .47) & (d < .5)); save("glass", col(v, (.85, .97, 1.08)))
SG = dict(
 stop=("<polygon points='150,10 362,10 502,150 502,362 362,502 150,502 10,362 10,150' fill='#fff' stroke='#1c1220' stroke-width='10'/><polygon points='160,34 352,34 478,160 478,352 352,478 160,478 34,352 34,160' fill='#d3202e'/>", "STOP", 128, "#fff"),
 yld=("<polygon points='14,40 498,40 256,486' fill='#d3202e' stroke='#1c1220' stroke-width='12' stroke-linejoin='round'/><polygon points='92,86 420,86 256,388' fill='#fff'/>", "YIELD", 60, "#d3202e"),
 look=("<rect x='8' y='90' width='496' height='332' rx='30' fill='#f7c325' stroke='#1c1220' stroke-width='12'/><rect x='28' y='110' width='456' height='292' rx='20' fill='none' stroke='#1c1220' stroke-width='8'/>", "LOOK AT|OTHER SIGN", 62, "#1c1220"),
 slow=("<polygon points='256,8 504,256 256,504 8,256' fill='#f7c325' stroke='#1c1220' stroke-width='12' stroke-linejoin='round'/><polygon points='256,34 478,256 256,478 34,256' fill='none' stroke='#1c1220' stroke-width='8'/>", "SLOW", 92, "#1c1220"),
 noent=("<circle cx='256' cy='256' r='246' fill='#fff' stroke='#1c1220' stroke-width='12'/><circle cx='256' cy='256' r='222' fill='#d3202e'/><rect x='90' y='212' width='332' height='88' fill='#fff'/>", "", 10, "#fff"),
 lim=("<rect x='70' y='8' width='372' height='496' rx='26' fill='#fff' stroke='#1c1220' stroke-width='12'/>", "SPEED|LIMIT|30", 82, "#1c1220"),
 one=("<rect x='8' y='150' width='496' height='212' rx='20' fill='#20242c' stroke='#1c1220' stroke-width='10'/><path d='M40 216H360V178L478 256L360 334V296H40Z' fill='#fff'/>", "ONE WAY", 56, "#20242c"),
 sign=("<rect x='8' y='90' width='496' height='332' rx='30' fill='#1f7a4c' stroke='#1c1220' stroke-width='12'/><rect x='28' y='110' width='456' height='292' rx='20' fill='none' stroke='#fff' stroke-width='8'/>", "SIGN|AHEAD", 100, "#fff"))
for k, (sh, txt, s, c) in SG.items():
    L = txt.split("|"); y0 = 256 - (len(L) - 1) * s * .55 + s * .35 - (90 if k == "yld" else 0); t = "".join(f"<text x='256' y='{y0 + i * s * 1.1}' font-size='{s}' font-family='DejaVu Sans' font-weight='bold' text-anchor='middle' fill='{c}'>{q}</text>" for i, q in enumerate(L))
    cairosvg.svg2png(bytestring=f"<svg xmlns='http://www.w3.org/2000/svg' width='512' height='512'>{sh}{t}</svg>".encode(), write_to=f"tex/s_{k}.png")
