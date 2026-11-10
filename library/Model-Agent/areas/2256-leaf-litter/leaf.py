"""Tileable autumn leaf litter, 512x512: a dark loam base under three layers of leaves (back darker, front brighter),
each leaf a pointed oval with a midrib and side veins, drawn wrapped so the tile repeats with no seam."""
import math, random, sys
from PIL import Image, ImageDraw, ImageFilter
N = 512
SS = 2                       # supersample
W = N * SS
rng = random.Random(2256)
img = Image.new("RGB", (W, W), (92, 62, 38))
d = ImageDraw.Draw(img)
# loam speckle
for _ in range(9000):
    x, y = rng.randrange(W), rng.randrange(W)
    c = rng.choice([(78, 52, 32), (104, 72, 44), (70, 48, 30)])
    r = rng.randint(1, 3) * SS
    d.ellipse([x - r, y - r, x + r, y + r], fill=c)
PAL = [(214, 120, 48), (226, 150, 62), (196, 84, 44), (232, 182, 78), (170, 96, 46), (186, 62, 40), (150, 110, 52),
       (238, 196, 102)]

def shade(c, k):
    return tuple(max(0, min(255, int(v * k))) for v in c)

def leaf(cx, cy, L, wid, ang, col, k):
    pts = []
    for i in range(25):
        t = i / 24
        x = (t - 0.5) * L
        y = math.sin(math.pi * t) ** 0.8 * wid / 2
        pts.append((x, y))
    pts += [(x, -y) for x, y in reversed(pts[1:-1])]
    ca, sa = math.cos(ang), math.sin(ang)
    for ox in (-W, 0, W):
        for oy in (-W, 0, W):
            P = [(cx + ox + x * ca - y * sa, cy + oy + x * sa + y * ca) for x, y in pts]
            if max(p[0] for p in P) < 0 or min(p[0] for p in P) > W or max(p[1] for p in P) < 0 or min(p[1] for p in P) > W:
                continue
            # soft shadow
            d.polygon([(px + 3 * SS, py + 4 * SS) for px, py in P], fill=shade((70, 46, 28), 0.85))
            d.polygon(P, fill=shade(col, k), outline=shade(col, k * 0.7))
            vein = shade(col, k * 0.72)
            def at(x, y):
                return (cx + ox + x * ca - y * sa, cy + oy + x * sa + y * ca)
            d.line([at(-L / 2 - L * 0.12, 0), at(L / 2 * 0.92, 0)], fill=vein, width=max(1, int(1.6 * SS)))
            for j in range(1, 5):
                x0 = -L / 2 + L * j / 5
                for s in (-1, 1):
                    d.line([at(x0, 0), at(x0 + L * 0.12, s * wid * 0.32)], fill=vein, width=max(1, SS))
for layer, (count, k) in enumerate(((140, 0.7), (120, 0.86), (90, 1.0))):
    for _ in range(count):
        L = rng.uniform(46, 78) * SS
        leaf(rng.uniform(0, W), rng.uniform(0, W), L, L * rng.uniform(0.42, 0.6), rng.uniform(0, math.tau),
             rng.choice(PAL), k * rng.uniform(0.9, 1.08))
img = img.resize((N, N), Image.LANCZOS)
img.save(sys.argv[1] if len(sys.argv) > 1 else "leaf_litter.png")
# 2x2 check for seams
t = Image.new("RGB", (2 * N, 2 * N))
for i in (0, N):
    for j in (0, N):
        t.paste(img, (i, j))
t.save("tile_check.png")
