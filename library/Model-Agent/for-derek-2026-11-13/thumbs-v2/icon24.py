"""Catch Me icon with a 24H hourglass (Derek 2026-11-13 23:23 UTC: "a icon with 24h hourglass to try and pull people in").
python3 icon24.py"""
from PIL import Image, ImageDraw
import ads
from ads import *  # noqa
import icon2, thumbs3

INK = (60, 30, 20)


def hourglass(img, cx, cy, h, tilt=12):
    w = int(h * 0.66); pad = 40
    lay = Image.new("RGBA", (w + pad * 2, h + pad * 2), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    x0, y0, x1, y1 = pad, pad, pad + w, pad + h
    cap = int(h * 0.13); mx = (x0 + x1) / 2; neck = w * 0.09
    gx0, gx1 = x0 + w * 0.12, x1 - w * 0.12
    gt, gb, gm = y0 + cap, y1 - cap, (y0 + y1) / 2
    glass = [(gx0, gt), (gx1, gt), (mx + neck, gm), (gx1, gb), (gx0, gb), (mx - neck, gm)]
    d.polygon(glass, fill=INK)  # outline base
    inner = [(gx0 + 16, gt + 8), (gx1 - 16, gt + 8), (mx + neck - 4, gm), (gx1 - 16, gb - 8), (gx0 + 16, gb - 8), (mx - neck + 4, gm)]
    d.polygon(inner, fill=(225, 248, 255))
    # sand: a little left on top, a heap at the bottom, a thin stream
    sand = (255, 196, 70)
    st = gt + (gm - gt) * 0.55
    k = (st - gt) / (gm - gt)
    d.polygon([(gx0 + 16 + (mx - neck - gx0 - 16) * k, st), (gx1 - 16 - (gx1 - 16 - mx - neck) * k, st), (mx + neck - 4, gm), (mx - neck + 4, gm)], fill=sand)
    d.rectangle([mx - 5, gm, mx + 5, gb - 40], fill=sand)
    d.polygon([(gx0 + 16, gb - 8), (gx1 - 16, gb - 8), (mx + w * 0.16, gb - (gb - gm) * 0.42), (mx - w * 0.16, gb - (gb - gm) * 0.42)], fill=sand)
    d.ellipse([gx0 + 40, gt + 30, gx0 + 70, gt + 90], fill=(255, 255, 255))  # glint
    for (a, b) in ((y0, y0 + cap), (y1 - cap, y1)):  # caps
        d.rounded_rectangle([x0 - 8, a - 8, x1 + 8, b + 8], 18, fill=INK)
        d.rounded_rectangle([x0, a, x1, b], 12, fill=(196, 120, 255))
        d.rectangle([x0 + 10, a + 6, x1 - 10, a + (b - a) // 3], fill=(225, 190, 255))
    for x in (x0 + 18, x1 - 18):  # posts
        d.rounded_rectangle([x - 12, gt - 4, x + 12, gb + 4], 8, fill=INK)
        d.rounded_rectangle([x - 6, gt, x + 6, gb], 5, fill=(196, 120, 255))
    lay = lay.rotate(tilt, resample=Image.BICUBIC, expand=True)
    hero(img, lay, cx, cy + lay.height // 2, rim=14, glow=(255, 250, 220), shadow=False)


def icon():
    full = bg((226, 252, 252), (96, 198, 222), rays=(255, 255, 255), centre=(0.5, 0.42), ray_alpha=60)
    img = full.crop((420, 0, 1500, 1080))
    dots(img, (255, 255, 255), 7, 14, 120, 18, 70)
    hero(img, cut("c_blossom", 1080), 455, 1250, rim=18, glow=(255, 235, 245))
    heart(img, 110, 560, 80, (255, 150, 190))
    hourglass(img, 905, 230, 360, 12)
    pill(img, "24H!", 915, 470, 100, fill=(232, 52, 72), tilt=-6, text_rgb=(255, 255, 255))
    words(img, "CATCH ME!", 190, 540, 930, GOLD, -3)
    sparkles(img, [(120, 200, 70, (255, 255, 255)), (1010, 740, 50, (255, 240, 150))])
    return img


if __name__ == "__main__":
    ads.OUT = icon2.OUT = thumbs3.OUT3
    icon2.out(icon(), "CatCafe_Icon3_CatchMe_24H")
