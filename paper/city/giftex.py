"""Painted textures of the gift film: python3 giftex.py -> tex/paper.jpg (red wrapping paper, 1 tile = 1.6 m), tex/shingle.jpg, tex/marble.jpg, tex/damask.jpg"""
from PIL import Image, ImageDraw, ImageFilter; import math, random
R = random.Random(3); S = 1024
def star(d, x, y, r, c, w):
    for k in range(6):
        a = k * math.pi / 3; ex, ey = x + r * math.cos(a), y + r * math.sin(a); d.line((x, y, ex, ey), c, w)
        for t, l in ((.45, .30), (.72, .22)):
            for s in (-1, 1): b = a + s * .9; px, py = x + r * t * math.cos(a), y + r * t * math.sin(a); d.line((px, py, px + r * l * math.cos(b), py + r * l * math.sin(b)), c, max(2, w - 3))
    d.ellipse((x - w, y - w, x + w, y + w), fill=c)
im = Image.new("RGB", (S, S), "#d4202a"); d = ImageDraw.Draw(im)
for k in range(-16, 32): d.polygon([(k * 64, 0), (k * 64 + 22, 0), (k * 64 + 22 + S, S), (k * 64 + S, S)], fill="#c91a26") # faint diagonal stripes, seamless
for i, (x, y) in enumerate(((256, 256), (768, 768))): star(d, x, y, 150, "#fff4e0", 15)
for x, y in ((768, 256), (256, 768)): # little fir trees
    for t in range(3): w = 62 + 26 * t; yy = y - 110 + 62 * t; d.polygon([(x, yy), (x - w, yy + 84), (x + w, yy + 84)], fill="#1f7a4c")
    d.rectangle((x - 13, y + 96, x + 13, y + 128), fill="#7a4a34"); d.ellipse((x - 15, y - 132, x + 15, y - 102), fill="#ffc93c"); [d.ellipse((x + a - 9, y + b - 9, x + a + 9, y + b + 9), fill="#ffc93c") for a, b in ((-24, -8), (26, 22), (-44, 74), (10, 72), (52, 80))]
for x, y in ((0, 0), (512, 0), (0, 512), (512, 512), (1024, 0), (0, 1024), (1024, 512), (512, 1024), (1024, 1024)): d.ellipse((x - 34, y - 34, x + 34, y + 34), fill="#ffc93c"); d.ellipse((x - 20, y - 20, x + 20, y + 20), fill="#d4202a")
for x, y in ((512, 256), (0, 256), (1024, 256), (512, 768), (0, 768), (1024, 768), (256, 512), (768, 512), (256, 0), (768, 0), (256, 1024), (768, 1024)): d.ellipse((x - 13, y - 13, x + 13, y + 13), fill="#fff4e0")
im.filter(ImageFilter.GaussianBlur(.8)).save("tex/paper.jpg", quality=92)
im = Image.new("RGB", (S, S), "#b8b0c4"); d = ImageDraw.Draw(im) # scalloped shingles, tinted by the mesh colour
for r in range(9):
    y = r * 128
    for c in range(-1, 9): x = c * 128 + (64 if r % 2 else 0); v = 214 + R.randrange(-22, 26); d.rounded_rectangle((x + 4, y - 60, x + 124, y + 124), 54, fill=(v, v - 6, v + 4), outline=(96, 86, 116), width=7); d.line((x + 40, y + 8, x + 38, y + 84), (v - 26, v - 32, v - 20), 5); d.line((x + 84, y + 4, x + 86, y + 70), (v - 22, v - 28, v - 16), 5)
im2 = Image.new("RGB", (S, S)); im2.paste(im, (0, 0)); im2.filter(ImageFilter.GaussianBlur(.9)).save("tex/shingle.jpg", quality=90)
im = Image.new("RGB", (S, S), "#f4eee6"); d = ImageDraw.Draw(im) # marble checker
for a in range(2):
    for b in range(2): (a + b) % 2 and d.rectangle((a * 512, b * 512, a * 512 + 511, b * 512 + 511), fill="#3a3550")
for k in range(26):
    x, y = R.random() * S, R.random() * S; P = [(x, y)]
    for _ in range(9): x += R.uniform(-60, 60); y += R.uniform(10, 60); P.append((x, y))
    d.line(P, "#c8bccc" if R.random() > .4 else "#8a84a0", R.choice((2, 3, 5)))
for k in (0, 512): d.line((k, 0, k, S), "#c8a86a", 8); d.line((0, k, S, k), "#c8a86a", 8)
im.filter(ImageFilter.GaussianBlur(1)).save("tex/marble.jpg", quality=90)
im = Image.new("RGB", (S, S), "#e8e0ec"); d = ImageDraw.Draw(im) # damask wallpaper, tinted
for x, y in ((256, 256), (768, 768), (256, 1280), (768, -256)):
    for s in (-1, 1): d.ellipse((x + s * 80 - 70, y - 120, x + s * 80 + 70, y + 40), fill="#d2c6da"); d.ellipse((x + s * 60 - 46, y + 20, x + s * 60 + 46, y + 150), fill="#d2c6da")
    d.polygon([(x, y - 230), (x - 62, y - 90), (x, y + 210), (x + 62, y - 90)], fill="#c4b6d0"); d.ellipse((x - 26, y - 70, x + 26, y - 18), fill="#f4eef6")
im.filter(ImageFilter.GaussianBlur(1.4)).save("tex/damask.jpg", quality=90)
