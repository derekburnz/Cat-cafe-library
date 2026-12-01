"""Creampuff Games icon and banner options from the renders in r/."""
import math
import random
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

R = "r/"
OUT = sys.argv[1]
FONT = "/home/claude/Cat-cafe-library/library/Model-Agent/social-covers-2026-11-19/src/FredokaOne-Regular.ttf"
BROWN = (74, 36, 14)
CREAM = (255, 246, 228)


def load(n):
    im = Image.open(R + n).convert("RGBA")
    return im.crop(im.getbbox())


def fit_h(im, h):
    return im.resize((max(1, round(im.width * h / im.height)), h), Image.LANCZOS)


def radial(w, h, inner, outer, cx=0.5, cy=0.45, k=1.0):
    im = Image.new("RGB", (w, h))
    px = im.load()
    md = math.hypot(max(cx, 1 - cx) * w, max(cy, 1 - cy) * h)
    for y in range(h):
        for x in range(w):
            t = min(1, (math.hypot(x - cx * w, y - cy * h) / md) ** k)
            px[x, y] = tuple(round(inner[i] + (outer[i] - inner[i]) * t) for i in range(3))
    return im.convert("RGBA")


def vgrad(w, h, top, bot):
    im = Image.new("RGBA", (w, h))
    d = ImageDraw.Draw(im)
    for y in range(h):
        t = y / (h - 1)
        d.line([(0, y), (w, y)], fill=tuple(round(top[i] + (bot[i] - top[i]) * t) for i in range(3)) + (255,))
    return im


def sunburst(im, cx, cy, n, colour, alpha):
    w, h = im.size
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    r = math.hypot(w, h)
    for i in range(n):
        a0 = 2 * math.pi * i / n
        a1 = a0 + math.pi / n
        d.polygon([(cx, cy), (cx + r * math.cos(a0), cy + r * math.sin(a0)), (cx + r * math.cos(a1), cy + r * math.sin(a1))],
                  fill=colour + (alpha,))
    # fade the rays out toward the edges
    mask = radial(w, h, (255, 255, 255), (0, 0, 0), cx / w, cy / h, 0.9).convert("L")
    lay.putalpha(Image.composite(lay.getchannel("A"), Image.new("L", im.size, 0), mask))
    im.alpha_composite(lay)


def glow(im, cx, cy, r, colour, alpha):
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(lay).ellipse([cx - r, cy - r, cx + r, cy + r], fill=colour + (alpha,))
    im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(r * 0.45)))


def sparkle(d, x, y, s, colour=(255, 255, 255, 235)):
    pts = []
    for i in range(8):
        a = math.pi / 4 * i - math.pi / 2
        rr = s if i % 2 == 0 else s * 0.28
        pts.append((x + rr * math.cos(a), y + rr * math.sin(a)))
    d.polygon(pts, fill=colour)


def paste(bg, im, cx, bottom, shadow=True):
    if shadow:
        sw, sh = im.width * 0.82, im.width * 0.13
        lay = Image.new("RGBA", bg.size, (0, 0, 0, 0))
        ImageDraw.Draw(lay).ellipse([cx - sw / 2, bottom - sh * 0.75, cx + sw / 2, bottom + sh * 0.25], fill=(60, 25, 10, 120))
        bg.alpha_composite(lay.filter(ImageFilter.GaussianBlur(sh * 0.35)))
    bg.alpha_composite(im, (round(cx - im.width / 2), round(bottom - im.height)))


def text_outline(bg, xy, txt, size, fill, outline, ow, anchor="mm", shadow=True, spacing=0):
    f = ImageFont.truetype(FONT, size)
    lay = Image.new("RGBA", bg.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    if spacing:
        # letter spaced: draw one char at a time
        widths = [d.textlength(c, font=f) for c in txt]
        total = sum(widths) + spacing * (len(txt) - 1)
        x = xy[0] - total / 2 if anchor[0] == "m" else xy[0]
        for c, wd in zip(txt, widths):
            d.text((x, xy[1]), c, font=f, fill=fill, anchor="l" + anchor[1], stroke_width=ow, stroke_fill=outline)
            x += wd + spacing
    else:
        d.text(xy, txt, font=f, fill=fill, anchor=anchor, stroke_width=ow, stroke_fill=outline)
    if shadow:
        sh = Image.new("RGBA", bg.size, (0, 0, 0, 0))
        sh.putalpha(lay.getchannel("A").point(lambda a: a * 0.45))
        sh = sh.filter(ImageFilter.GaussianBlur(size * 0.05))
        bg.alpha_composite(sh, (0, round(size * 0.07)))
    bg.alpha_composite(lay)


def wordmark(bg, cx, cy, size, games_fill=(255, 196, 92)):
    gs = round(size * 0.42)
    f = ImageFont.truetype(FONT, gs)
    sp = round(gs * 0.35)
    wtxt = sum(ImageDraw.Draw(bg).textlength(c, font=f) for c in "GAMES") + sp * 4
    py = cy + size * 0.8
    pw, ph = wtxt + gs * 1.3, gs * 1.45
    pill = Image.new("RGBA", bg.size, (0, 0, 0, 0))
    ImageDraw.Draw(pill).rounded_rectangle([cx - pw / 2, py - ph / 2, cx + pw / 2, py + ph / 2], radius=ph / 2,
                                           fill=BROWN + (255,))
    bg.alpha_composite(pill)
    text_outline(bg, (cx, py + gs * 0.04), "GAMES", gs, games_fill, BROWN, 0, shadow=False, spacing=sp)
    text_outline(bg, (cx, cy), "Creampuff", size, CREAM, BROWN, max(4, size // 11))


def stars(bg, n, seed, area=None):
    random.seed(seed)
    d = ImageDraw.Draw(bg)
    w, h = bg.size
    for _ in range(n):
        x, y = random.uniform(0, w), random.uniform(0, h * 0.8)
        if area and area(x, y):
            continue
        s = random.choice([1.5, 2, 2.5, 3])
        d.ellipse([x - s, y - s, x + s, y + s], fill=(255, 248, 220, random.randint(120, 230)))


def cream_clouds(bg, y0, seed, colour=(255, 250, 240), shade=(246, 226, 214)):
    random.seed(seed)
    w, h = bg.size
    lay = Image.new("RGBA", bg.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    x = -60
    while x < w + 60:
        r = random.uniform(70, 130)
        cy = y0 + random.uniform(-25, 25)
        d.ellipse([x - r, cy - r, x + r, cy + r], fill=colour + (255,))
        x += r * 1.15
    d.rectangle([0, y0 + 40, w, h], fill=colour + (255,))
    sh = Image.new("RGBA", bg.size, shade + (0,))
    sh.putalpha(lay.getchannel("A").filter(ImageFilter.GaussianBlur(14)).point(lambda a: a * 0.9))
    bg.alpha_composite(sh, (0, -10))
    bg.alpha_composite(lay.filter(ImageFilter.GaussianBlur(1.2)))


ORANGE_IN, ORANGE_OUT = (255, 178, 84), (226, 92, 36)


# ---------------- icons, 512 square, art inside the circle ----------------
def icon_a():
    S = 512
    bg = radial(S, S, ORANGE_IN, ORANGE_OUT, 0.5, 0.42, 1.1)
    sunburst(bg, S / 2, S * 0.42, 18, (255, 236, 190), 46)
    glow(bg, S / 2, S * 0.5, 190, (255, 240, 200), 120)
    p = fit_h(load("hero34.png"), 290)
    paste(bg, p, S / 2 + 4, S * 0.8)
    d = ImageDraw.Draw(bg)
    sparkle(d, S * 0.2, S * 0.27, 20)
    sparkle(d, S * 0.81, S * 0.33, 14)
    sparkle(d, S * 0.76, S * 0.2, 9)
    return bg


def icon_b():
    S = 512
    bg = Image.new("RGBA", (S, S), (255, 250, 244, 255))
    d = ImageDraw.Draw(bg)
    # pink gingham tablecloth
    c = 64
    lay = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    ld = ImageDraw.Draw(lay)
    for i in range(0, S, c):
        ld.rectangle([i, 0, i + c / 2 - 1, S], fill=(240, 92, 128, 95))
        ld.rectangle([0, i, S, i + c / 2 - 1], fill=(240, 92, 128, 95))
    bg.alpha_composite(lay)
    # cream plate
    pl = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    pd = ImageDraw.Draw(pl)
    pd.ellipse([S * 0.16, S * 0.67, S * 0.84, S * 0.9], fill=(214, 196, 186, 255))
    pd.ellipse([S * 0.16, S * 0.655, S * 0.84, S * 0.88], fill=(255, 255, 255, 255))
    pd.ellipse([S * 0.25, S * 0.69, S * 0.75, S * 0.85], fill=(246, 240, 236, 255))
    bg.alpha_composite(pl)
    p = fit_h(load("hero_front.png"), 280)
    paste(bg, p, S / 2, S * 0.79)
    sparkle(d, S * 0.21, S * 0.25, 18, (255, 255, 255, 255))
    sparkle(d, S * 0.8, S * 0.3, 12, (255, 255, 255, 255))
    return bg


def icon_c():
    S = 512
    bg = radial(S, S, (60, 54, 120), (22, 20, 52), 0.5, 0.4, 1.0)
    stars(bg, 70, 7)
    d = ImageDraw.Draw(bg)
    # gold ring badge, mascot breaks out over the top
    ring = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    rd = ImageDraw.Draw(ring)
    r = 196
    rd.ellipse([S / 2 - r, S * 0.54 - r, S / 2 + r, S * 0.54 + r], fill=(255, 190, 80, 255))
    rd.ellipse([S / 2 - r + 16, S * 0.54 - r + 16, S / 2 + r - 16, S * 0.54 + r - 16], fill=(255, 140, 60, 255))
    bg.alpha_composite(ring)
    glow(bg, S / 2, S * 0.5, 150, (255, 220, 150), 110)
    p = fit_h(load("hero34.png"), 260)
    paste(bg, p, S / 2 + 4, S * 0.77)
    sparkle(d, S * 0.18, S * 0.22, 16, (255, 236, 170, 255))
    sparkle(d, S * 0.83, S * 0.27, 11, (255, 236, 170, 255))
    return bg


# ---------------- banners, 1920 x 608 (60:19), key art in the middle 1200 ----------------
W, H = 1920, 608


def banner_a():
    bg = radial(W, H, ORANGE_IN, ORANGE_OUT, 0.5, 0.55, 1.0)
    sunburst(bg, W * 0.5, H * 0.6, 28, (255, 236, 190), 40)
    glow(bg, W * 0.31, H * 0.62, 260, (255, 240, 200), 120)
    paste(bg, fit_h(load("straw.png"), 200), W * 0.13, H * 0.9)
    paste(bg, fit_h(load("matcha.png"), 200), W * 0.87, H * 0.9)
    paste(bg, fit_h(load("hero34.png"), 400), W * 0.31, H * 0.92)
    wordmark(bg, W * 0.625, H * 0.42, 140)
    d = ImageDraw.Draw(bg)
    for x, y, s in [(0.24, 0.2, 22), (0.47, 0.16, 14), (0.79, 0.15, 18), (0.08, 0.35, 12), (0.95, 0.4, 12)]:
        sparkle(d, W * x, H * y, s)
    return bg


def banner_b():
    bg = vgrad(W, H, (160, 214, 255), (255, 208, 228))
    cream_clouds(bg, H * 0.88, 4)
    paste(bg, fit_h(load("choc.png"), 190), W * 0.17, H * 0.93)
    paste(bg, fit_h(load("straw.png"), 170), W * 0.29, H * 0.97)
    paste(bg, fit_h(load("matcha.png"), 170), W * 0.71, H * 0.97)
    paste(bg, fit_h(load("hero_front.png"), 190), W * 0.83, H * 0.93)
    wordmark(bg, W * 0.5, H * 0.38, 168)
    d = ImageDraw.Draw(bg)
    for x, y, s in [(0.3, 0.2, 18), (0.7, 0.18, 22), (0.12, 0.3, 12), (0.9, 0.33, 12), (0.6, 0.08, 10)]:
        sparkle(d, W * x, H * y, s)
    return bg


def banner_c():
    bg = vgrad(W, H, (255, 236, 210), (255, 214, 176))
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    for i in range(-H, W, 90):
        d.polygon([(i, H), (i + 45, H), (i + 45 + H, 0), (i + H, 0)], fill=(255, 255, 255, 70))
    bg.alpha_composite(lay)
    # counter shelf
    d = ImageDraw.Draw(bg)
    d.rectangle([0, H * 0.83, W, H], fill=(178, 98, 52, 255))
    d.rectangle([0, H * 0.83, W, H * 0.86], fill=(214, 134, 80, 255))
    glow(bg, W * 0.3, H * 0.55, 240, (255, 250, 235), 140)
    paste(bg, fit_h(load("hero34.png"), 380), W * 0.3, H * 0.9)
    wordmark(bg, W * 0.3, H * 0.15, 0) if False else None
    # our cats on the shelf, right
    xs = [0.52, 0.6, 0.68, 0.76]
    for x, n in zip(xs, ["cat_Tabby.png", "cat_Mage.png", "cat_Moonstag.png", "cat_Calico.png"]):
        paste(bg, fit_h(load(n), 230 if n != "cat_Moonstag.png" else 268), W * x, H * 0.87)
    wordmark(bg, W * 0.64, H * 0.19, 104)
    return bg


import os  # noqa: E402

os.makedirs(OUT, exist_ok=True)
for name, fn in [("Icon_A_SunnyPuff", icon_a), ("Icon_B_Gingham", icon_b), ("Icon_C_NightBadge", icon_c)]:
    fn().convert("RGB").save(f"{OUT}/CreampuffGames_{name}_512.png")
for name, fn in [("Banner_A_SunnyBakery", banner_a), ("Banner_B_CreamClouds", banner_b), ("Banner_C_CounterAndCats", banner_c)]:
    im = fn().convert("RGB")
    im.save(f"{OUT}/CreampuffGames_{name}_1920x608.png")
print("ok")
