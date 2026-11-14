"""Six more ad drafts (Growth-Agent's ask, 2026-11-14): Pet Me, Secret Cat pastel, Tame Me, Rescue Me blue, Wheee, Dash.
Same look as ads14.py. Cut-outs: cut2.py (see README).   FA_EV=<update-2026-11-12> python3 ads14b.py [name ...]"""
import math
import os
import sys

from PIL import Image, ImageDraw, ImageFilter

import ads as A
from ads import GOLD, WHITE, WHT, YEL, PINK, HOT, VIO, SKY, MINT

HERE = os.path.dirname(os.path.abspath(__file__))


def size(sq):
    A.W, A.H = (1200, 1200) if sq else (1920, 1080)


def tag(sq):
    return "1200x1200" if sq else "1920x1080"


def fit(im, h):
    im = im.crop(im.getbbox())
    return im.resize((max(1, int(im.width * h / im.height)), h), Image.LANCZOS)


# ---- Pet Me ----
def pet_cat():
    im = Image.open(os.path.join(HERE, "cut", "pet_noeye.png")).convert("RGBA")
    px = im.load()
    for y in range(600, 760):                       # the preview leaves two dark holes on the tail
        for x in range(580, 740):
            r, g, b, a = px[x, y]
            if a > 0 and (r < 205 or g < 120):
                px[x, y] = (240, 178, 196, a)
    big = Image.new("RGBA", (im.width * 3, im.height * 3), (0, 0, 0, 0))
    d = ImageDraw.Draw(big)
    for (x0, x1) in ((270, 336), (394, 458)):       # closed happy eyes where the open ones were
        box = [x0 * 3, 362 * 3, x1 * 3, 440 * 3]
        d.arc(box, 200, 340, fill=(58, 46, 66, 255), width=36)
    im.alpha_composite(big.resize(im.size, Image.LANCZOS))
    return im.crop(im.getbbox())


def hand(length=520):
    k = 3
    w, h = 190 * k, length * k
    lay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.rounded_rectangle([0, 0, w, h], 34 * k, fill=(255, 214, 96, 255))
    d.rounded_rectangle([int(w * 0.72), 0, w, h], 34 * k, fill=(240, 186, 70, 255))
    d.rectangle([int(w * 0.72), 60 * k, int(w * 0.86), h - 60 * k], fill=(240, 186, 70, 255))
    d.rounded_rectangle([0, 0, w, int(h * 0.42)], 34 * k, fill=(110, 190, 255, 255))      # sleeve
    d.rectangle([0, int(h * 0.30), w, int(h * 0.42)], fill=(110, 190, 255, 255))
    d.rectangle([0, int(h * 0.42), w, int(h * 0.42) + 10 * k], fill=(70, 150, 230, 255))
    d.rectangle([int(w * 0.72), 60 * k, w, int(h * 0.42)], fill=(86, 168, 240, 255))
    return lay.resize((190, length), Image.LANCZOS)


def strokes(img, cx, cy, r, a0, a1, n=3, rgb=(255, 255, 255)):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    for i in range(n):
        rr = r + i * 46
        d.arc([cx - rr, cy - rr, cx + rr, cy + rr], a0 + i * 4, a1 - i * 4, fill=rgb + (235,), width=16)
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(1)))


def pet_me(sq):
    size(sq)
    soft = ((255, 250, 252), (255, 176, 208))
    cat = pet_cat()
    if sq:
        img = A.bg(*soft, rays=(255, 255, 255), centre=(0.5, 0.66), ray_alpha=60)
        A.dots(img, (255, 255, 255), 7, 22, 110, 14, 50)
        A.ground(img, 600, 1100, 470, 70, (240, 130, 175), 150)
        c = fit(cat, 600)
        A.hero(img, c, 620, 1150, glow=(255, 255, 255))
        A.hero(img, hand(340), 370, 690, tilt=38)
        strokes(img, 620, 690, 220, 290, 345)
        A.words(img, "PET ME!", 250, 600, 170, PINK, -3)
        A.pill(img, "CUDDLE CUTE CATS", 600, 365, 62, tilt=-3)
        for (x, y, s) in ((1030, 600, 70), (960, 480, 46), (1050, 900, 60), (140, 860, 40)):
            A.heart(img, x, y, s)
        A.logo(img, 600, 1160, 40)
    else:
        img = A.bg(*soft, rays=(255, 255, 255), centre=(0.33, 0.58), ray_alpha=60)
        A.dots(img, (255, 255, 255), 7, 26, 110, 16, 60)
        A.ground(img, 640, 1010, 560, 80, (240, 130, 175), 150)
        c = fit(cat, 800)
        A.hero(img, c, 620, 1060, glow=(255, 255, 255))
        A.hero(img, hand(520), 330, 470, tilt=38)
        strokes(img, 600, 430, 290, 290, 345)
        A.words(img, "PET ME!", 270, 1380, 330, PINK, -4)
        A.pill(img, "CUDDLE CUTE CATS", 1390, 600, 80, tilt=-4)
        for (x, y, s) in ((1010, 700, 60), (130, 640, 50), (1120, 800, 70), (1030, 930, 44)):
            A.heart(img, x, y, s)
        A.logo(img, 1560, 1020, 50)
    A.save(img, "Ad_G03_PetMe_" + tag(sq))


# ---- Secret Cat, pastel ----
def shape_cat():
    """A plain sitting cat as a dark shape with two glowing eyes: no coat, colours or parts of any real secret cat."""
    im = Image.open(os.path.join(HERE, "cut", "sec_full.png")).convert("RGBA")
    a = im.split()[3].point(lambda v: 255 if v > 40 else 0)
    out = Image.new("RGBA", im.size, (44, 26, 84, 0))
    out.putalpha(a)
    glow = Image.new("RGBA", im.size, (0, 0, 0, 0))
    g = ImageDraw.Draw(glow)
    for (cx, cy) in ((272, 385), (400, 385)):
        g.ellipse([cx - 52, cy - 62, cx + 52, cy + 62], fill=(255, 236, 130, 200))
    glow = glow.filter(ImageFilter.GaussianBlur(18))
    glow.putalpha(Image.composite(glow.split()[3], Image.new("L", im.size, 0), a))
    out.alpha_composite(glow)
    big = Image.new("RGBA", (im.width * 3, im.height * 3), (0, 0, 0, 0))
    d = ImageDraw.Draw(big)
    for (cx, cy) in ((272, 385), (400, 385)):
        d.ellipse([(cx - 30) * 3, (cy - 42) * 3, (cx + 30) * 3, (cy + 42) * 3], fill=(255, 250, 200, 255))
        d.ellipse([(cx - 9) * 3, (cy - 34) * 3, (cx + 9) * 3, (cy + 34) * 3], fill=(44, 26, 84, 255))
    out.alpha_composite(big.resize(im.size, Image.LANCZOS))
    return out.crop(out.getbbox())


def secret(sq):
    size(sq)
    soft = ((255, 244, 252), (214, 170, 255))
    cat = shape_cat()
    if sq:
        img = A.bg(*soft, rays=(255, 255, 255), centre=(0.5, 0.66), ray_alpha=64)
        A.dots(img, (255, 255, 255), 11, 22, 110, 14, 50)
        A.ground(img, 600, 1100, 450, 70, (170, 120, 230), 150)
        A.hero(img, fit(cat, 640), 560, 1150, glow=(255, 255, 255))
        A.words(img, "?", 380, 990, 640, GOLD, 12)
        A.words(img, "SECRET CAT!", 176, 600, 160, PINK, -3)
        A.pill(img, "CAN YOU FIND IT?", 600, 340, 62, tilt=-3)
        A.sparkles(img, [(150, 560, 60, WHT), (1070, 940, 50, YEL), (210, 900, 40, WHT)])
        A.logo(img, 600, 1160, 40)
    else:
        img = A.bg(*soft, rays=(255, 255, 255), centre=(0.33, 0.58), ray_alpha=64)
        A.dots(img, (255, 255, 255), 11, 26, 110, 16, 60)
        A.ground(img, 620, 1010, 540, 80, (170, 120, 230), 150)
        A.hero(img, fit(cat, 820), 600, 1060, glow=(255, 255, 255))
        A.words(img, "?", 300, 900, 190, GOLD, 12)
        A.words(img, "SECRET", 230, 1420, 250, PINK, -4)
        A.words(img, "CAT!", 290, 1440, 500, PINK, -4)
        A.pill(img, "CAN YOU FIND IT?", 1440, 740, 76, tilt=-4)
        A.sparkles(img, [(170, 240, 70, WHT), (1130, 800, 56, YEL), (160, 760, 46, WHT)])
        A.logo(img, 1560, 1020, 50)
    A.save(img, "Ad_G04_SecretCatPastel_" + tag(sq))


import compose2 as C2  # noqa  (on the path through ads)


def raw(name):
    im = Image.open(os.path.join(HERE, "cut", name + ".png")).convert("RGBA")
    return im.crop(im.getbbox())


def speed(img, x0, y0, x1, y1, n=5, spread=70, rgb=(255, 255, 255), width=14):
    """Straight speed lines from (x0, y0) toward (x1, y1), fanned sideways."""
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    L = math.hypot(x1 - x0, y1 - y0)
    nx, ny = -(y1 - y0) / L, (x1 - x0) / L
    for i in range(n):
        o = (i - (n - 1) / 2) * spread / max(1, (n - 1) / 2)
        k = 0.12 * (i % 2)
        a = (x0 + nx * o + (x1 - x0) * k, y0 + ny * o + (y1 - y0) * k)
        b = (x1 + nx * o * 0.8, y1 + ny * o * 0.8)
        d.line([a, b], fill=rgb + (220,), width=width)
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(1.5)))


def clouds(img, pts):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    for (x, y, s) in pts:
        for (dx, dy, r) in ((0, 0, 1.0), (-0.9, 0.25, 0.7), (0.9, 0.2, 0.75), (0.3, -0.45, 0.7)):
            d.ellipse([x + dx * s - r * s, y + dy * s - r * s * 0.7, x + dx * s + r * s, y + dy * s + r * s * 0.7], fill=(255, 255, 255, 215))
        d.rectangle([x - 1.5 * s, y + 0.5 * s, x + 1.6 * s, y + 1.2 * s], fill=(0, 0, 0, 0))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(2)))


# ---- Wheee ----
def wheee(sq):
    size(sq)
    sky = ((236, 250, 255), (86, 170, 255))
    if sq:
        img = A.bg(*sky, rays=(255, 255, 255), centre=(0.3, 0.85), ray_alpha=50)
        clouds(img, [(1020, 520, 80), (160, 470, 70), (1000, 1060, 110)])
        speed(img, 430, 800, 600, 640, 5, 60)
        A.hero(img, fit(raw("w_cannon"), 520), 290, 1170, glow=(255, 255, 255))
        A.hero(img, fit(raw("w_cat"), 400), 800, 880, glow=(255, 255, 255), tilt=22)
        A.words(img, "WHEEE!", 260, 600, 170, GOLD, -3)
        A.pill(img, "RIDE THE CAT CANNON", 600, 365, 60, tilt=-3)
        A.sparkles(img, [(1060, 760, 54, WHT), (520, 520, 44, YEL)])
        A.logo(img, 880, 1160, 38)
    else:
        img = A.bg(*sky, rays=(255, 255, 255), centre=(0.16, 0.9), ray_alpha=50)
        clouds(img, [(1000, 880, 120), (130, 250, 80), (1650, 840, 90), (560, 120, 70)])
        speed(img, 500, 640, 700, 440, 5, 70)
        A.hero(img, fit(raw("w_cannon"), 640), 330, 1090, glow=(255, 255, 255))
        A.hero(img, fit(raw("w_cat"), 440), 840, 500, glow=(255, 255, 255), tilt=22)
        A.words(img, "WHEEE!", 220, 1480, 420, GOLD, -4)
        A.pill(img, "RIDE THE CAT CANNON", 1480, 650, 62, tilt=-4)
        A.sparkles(img, [(1150, 130, 60, WHT), (760, 760, 50, YEL)])
        A.logo(img, 1560, 1020, 50)
    A.save(img, "Ad_G07_Wheee_" + tag(sq))


# ---- Rescue Me, blue ----
def rescue(sq):
    size(sq)
    blue = ((170, 225, 255), (30, 110, 240))
    cat = raw("bin_cat")
    if sq:
        img = A.bg(*blue, rays=(255, 255, 255), centre=(0.5, 0.66), ray_alpha=56)
        A.ground(img, 600, 1100, 430, 70, (20, 70, 180), 150)
        A.hero(img, fit(cat, 700), 600, 1150, glow=(255, 255, 255))
        A.words(img, "RESCUE ME!", 190, 600, 160, GOLD, -3)
        A.pill(img, "SAVE STUCK CATS", 600, 345, 66, tilt=-3)
        A.sparkles(img, [(150, 600, 60, WHT), (1060, 620, 64, YEL), (1040, 960, 40, WHT)])
        A.logo(img, 600, 1160, 40)
    else:
        img = A.bg(*blue, rays=(255, 255, 255), centre=(0.33, 0.58), ray_alpha=56)
        A.ground(img, 640, 1010, 540, 80, (20, 70, 180), 150)
        A.hero(img, fit(cat, 900), 640, 1060, glow=(255, 255, 255))
        A.words(img, "RESCUE", 230, 1420, 250, GOLD, -4)
        A.words(img, "ME!", 300, 1440, 500, GOLD, -4)
        A.pill(img, "SAVE STUCK CATS", 1440, 740, 80, tilt=-4)
        A.sparkles(img, [(170, 240, 70, WHT), (1090, 170, 56, YEL), (1130, 860, 46, WHT)])
        A.logo(img, 1560, 1020, 50)
    A.save(img, "Ad_G06_RescueMeBlue_" + tag(sq))


# ---- Tame Me ----
def bowl(w):
    b, k = raw("t_bowl"), raw("t_kib")
    b = b.resize((w, int(b.height * w / b.width)), Image.LANCZOS)
    k = k.resize((int(w * 0.62), int(k.height * w * 0.62 / k.width)), Image.LANCZOS)
    lay = Image.new("RGBA", (w, b.height + int(k.height * 0.55)), (0, 0, 0, 0))
    top = lay.height - b.height
    lay.alpha_composite(b, (0, top))
    lay.alpha_composite(k, ((w - k.width) // 2, 0))
    front = b.crop((0, int(b.height * 0.42), w, b.height))
    lay.alpha_composite(front, (0, top + int(b.height * 0.42)))
    return lay


def tame(sq):
    size(sq)
    soft = ((255, 252, 240), (255, 196, 170))
    cat = raw("t_shy")
    if sq:
        img = A.bg(*soft, rays=(255, 255, 255), centre=(0.5, 0.68), ray_alpha=60)
        A.dots(img, (255, 255, 255), 5, 20, 110, 14, 50)
        A.ground(img, 600, 1090, 520, 70, (240, 150, 120), 150)
        A.hero(img, fit(cat, 600), 760, 1130, glow=(255, 255, 255))
        A.hero(img, bowl(380), 290, 1150)
        A.words(img, "TAME ME!", 230, 600, 165, PINK, -3)
        A.pill(img, "FEED SHY CATS", 600, 355, 66, tilt=-3)
        for (x, y, s) in ((330, 640, 60), (200, 520, 40), (1090, 600, 46)):
            A.heart(img, x, y, s)
        A.logo(img, 600, 1165, 38)
    else:
        img = A.bg(*soft, rays=(255, 255, 255), centre=(0.33, 0.6), ray_alpha=60)
        A.dots(img, (255, 255, 255), 5, 24, 110, 16, 60)
        A.ground(img, 600, 1010, 580, 80, (240, 150, 120), 150)
        A.hero(img, fit(cat, 740), 760, 1050, glow=(255, 255, 255))
        A.hero(img, bowl(420), 270, 1060)
        A.words(img, "TAME", 250, 1440, 250, PINK, -4)
        A.words(img, "ME!", 300, 1460, 510, PINK, -4)
        A.pill(img, "FEED SHY CATS", 1450, 750, 80, tilt=-4)
        for (x, y, s) in ((330, 420, 70), (190, 300, 46), (1110, 820, 56)):
            A.heart(img, x, y, s)
        A.logo(img, 1560, 1020, 50)
    A.save(img, "Ad_G05_TameMe_" + tag(sq))


# ---- Dash ----
def dash(sq):
    size(sq)
    hot = ((255, 244, 190), (255, 150, 60))
    if sq:
        img = A.bg(*hot, rays=(255, 255, 255), centre=(0.45, 0.72), ray_alpha=60)
        C2.hole(img, 520, 930, 760, "Mouse", 0.2)
        speed(img, 1000, 330, 800, 560, 5, 90)
        C2.at(img, C2.art("PawBop", 470, 24), 800, 600)
        A.words(img, "DASH!", 290, 600, 180, GOLD, -3)
        A.pill(img, "BOP THE MOUSE", 600, 385, 66, tilt=-3)
        A.sparkles(img, [(150, 620, 60, WHT), (1080, 900, 50, WHT)])
        A.logo(img, 600, 1160, 40)
    else:
        img = A.bg(*hot, rays=(255, 255, 255), centre=(0.33, 0.7), ray_alpha=60)
        C2.hole(img, 620, 800, 900, "Mouse", 0.2)
        speed(img, 1180, 60, 980, 300, 5, 100)
        C2.at(img, C2.art("PawBop", 560, 24), 960, 330)
        A.words(img, "DASH!", 280, 1470, 560, GOLD, -5)
        A.pill(img, "BOP THE MOUSE", 1470, 800, 80, tilt=-5)
        A.sparkles(img, [(250, 250, 70, WHT), (1780, 240, 50, WHT)])
        A.logo(img, 1560, 1020, 50)
    A.save(img, "Ad_G08_Dash_" + tag(sq))


ALL = {"pet": pet_me, "secret": secret, "tame": tame, "rescue": rescue, "wheee": wheee, "dash": dash}
if __name__ == "__main__":
    for n in (sys.argv[1:] or list(ALL)):
        for sq in (False, True):
            ALL[n](sq)
