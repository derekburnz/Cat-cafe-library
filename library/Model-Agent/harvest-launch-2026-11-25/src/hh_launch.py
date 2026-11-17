"""Harvest Hollow launch art in the Rescue Me style (#5084, 2026-11-17): thumbnail 1920x1080, icon 512x512, group post
1200x1200. One big cat (Maple Leaf, Legendary) peeking over the giant pumpkin, HARVEST HOLLOW huge, a small pill.
Run: EV_FONTS=<update-2026-11-12>/fonts FA_EV=<update-2026-11-12> python3 hh_launch.py"""
import os

from PIL import Image, ImageDraw

import ads as A
from ads import GOLD, WHT, YEL

HERE = os.path.dirname(os.path.abspath(__file__))
A.OUT = os.path.join(HERE, "..", "out")
SKY = ((150, 205, 255), (28, 70, 190))        # blue, as the Rescue Me winner: the orange cat and pumpkin pop on it
GROUND = (16, 46, 140)
PILL = "CATCH HARVEST CATS"


def hero():
    im = Image.open(os.path.join(HERE, "cut", "hero2.png")).convert("RGBA")
    return im.crop(im.getbbox())


def fit(im, h):
    return im.resize((max(1, int(im.width * h / im.height)), h), Image.LANCZOS)


def leaves(img, pts):
    """Small falling maple leaves: autumn only."""
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    for (x, y, s, rgb) in pts:
        d.regular_polygon((x, y, s), 5, rotation=x % 70, fill=rgb + (230,))
        d.line([(x, y), (x + s * 0.4, y + s * 1.3)], fill=(110, 50, 20, 230), width=max(3, s // 8))
    img.alpha_composite(lay)


ORANGE, RED, YELLOW = (255, 140, 40), (226, 70, 40), (255, 200, 60)


def thumb():
    A.W, A.H = 1920, 1080
    img = A.bg(*SKY, rays=(255, 255, 255), centre=(0.3, 0.6), ray_alpha=56)
    A.ground(img, 600, 1040, 540, 70, GROUND, 150)
    leaves(img, [(130, 160, 30, ORANGE), (1080, 980, 26, RED), (1140, 140, 22, YELLOW), (90, 720, 24, RED)])
    A.hero(img, fit(hero(), 960), 600, 1050, glow=(255, 240, 200))
    A.words(img, "HARVEST", 215, 1400, 250, GOLD, -4)
    A.words(img, "HOLLOW!", 225, 1410, 505, GOLD, -4)
    A.pill(img, PILL, 1440, 790, 70, tilt=-4)
    A.sparkles(img, [(1130, 380, 56, YEL), (1150, 900, 40, WHT)])
    A.logo(img, 1560, 1020, 50)
    A.save(img, "CatCafe_Thumb_HarvestHollow_1920x1080")


def post():
    A.W, A.H = 1200, 1200
    img = A.bg(*SKY, rays=(255, 255, 255), centre=(0.5, 0.62), ray_alpha=56)
    A.ground(img, 600, 1140, 440, 60, GROUND, 150)
    leaves(img, [(110, 560, 28, ORANGE), (1100, 620, 24, RED), (1080, 980, 22, YELLOW), (120, 980, 22, RED)])
    A.hero(img, fit(hero(), 840), 600, 1150, glow=(255, 240, 200))
    A.words(img, "HARVEST HOLLOW!", 140, 600, 120, GOLD, -3)
    A.pill(img, PILL, 600, 255, 54, tilt=-3)
    A.sparkles(img, [(1070, 420, 50, YEL), (140, 420, 40, WHT)])
    A.logo(img, 600, 1165, 34)
    A.save(img, "CatCafe_Post_HarvestHollow_1200x1200")


def icon():
    A.W, A.H = 1024, 1024                      # drawn at 1024, saved 512
    img = A.bg(*SKY, rays=(255, 255, 255), centre=(0.5, 0.58), ray_alpha=60)
    h = hero()
    h = h.crop((0, 0, h.width, int(h.height * 0.86)))   # the cat and the pumpkin top, the rest runs off the foot
    A.hero(img, fit(h, 900), 512, 1080, glow=(255, 240, 200), shadow=False)
    A.words(img, "HARVEST!", 150, 512, 120, GOLD, -3)
    small = img.convert("RGB").resize((512, 512), Image.LANCZOS)
    A.save(small.convert("RGBA"), "CatCafe_Icon_HarvestHollow_512")


if __name__ == "__main__":
    thumb()
    post()
    icon()
