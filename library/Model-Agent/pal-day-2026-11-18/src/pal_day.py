"""Pal Day promo (#4913, Growth-Agent's ask 2026-11-17): Balloon Cat (Mythical) and Water Cat (Mythical) side by side,
PLAY TOGETHER! and the pill PAL DAY GIFT WITH A FRIEND. The build (shared/Pals.luau): once a UTC day, 5 minutes of play
beside a pal (a Roblox friend, an invite, a follow or a private server mate) pays 30 golden fish and a spin; the
picture claims only "a gift with a friend".
Run: EV_FONTS=<update-2026-11-12>/fonts FA_EV=<update-2026-11-12> python3 pal_day.py"""
import os

from PIL import Image

import ads as A
from ads import GOLD, HOT, WHT, YEL

HERE = os.path.dirname(os.path.abspath(__file__))
A.OUT = os.path.join(HERE, "..", "out")
WARM = ((255, 246, 214), (255, 170, 90))
GROUND = (220, 110, 40)
PILL = "PAL DAY GIFT WITH A FRIEND"


def pair():
    im = Image.open(os.path.join(HERE, "cut", "pair.png")).convert("RGBA")
    return im.crop(im.getbbox())


def fit(im, h):
    return im.resize((max(1, int(im.width * h / im.height)), h), Image.LANCZOS)


def ad():
    A.W, A.H = 1920, 1080
    img = A.bg(*WARM, rays=(255, 255, 255), centre=(0.32, 0.58), ray_alpha=70)
    A.ground(img, 620, 1030, 600, 70, GROUND, 140)
    A.hero(img, fit(pair(), 800), 560, 1040, glow=(255, 255, 255))
    for (x, y, s) in ((560, 400, 60), (505, 300, 38), (615, 320, 32)):
        A.heart(img, x, y, s)
    A.words(img, "PLAY", 290, 1430, 240, GOLD, -4)
    A.words(img, "TOGETHER!", 190, 1440, 500, HOT, -4)
    A.pill(img, PILL, 1440, 760, 58, tilt=-4)
    A.sparkles(img, [(120, 200, 60, WHT), (1110, 150, 50, YEL), (1150, 900, 40, WHT)])
    A.logo(img, 1560, 1020, 50)
    A.save(img, "Ad_PalDay_PlayTogether_1920x1080")


def post():
    A.W, A.H = 1200, 1200
    img = A.bg(*WARM, rays=(255, 255, 255), centre=(0.5, 0.62), ray_alpha=70)
    A.ground(img, 600, 1140, 480, 60, GROUND, 140)
    A.hero(img, fit(pair(), 760), 600, 1150, glow=(255, 255, 255))
    for (x, y, s) in ((600, 560, 56), (545, 470, 34), (655, 490, 30)):
        A.heart(img, x, y, s)
    A.words(img, "PLAY TOGETHER!", 150, 600, 120, GOLD, -3)
    A.pill(img, PILL, 600, 265, 50, tilt=-3)
    A.sparkles(img, [(110, 560, 50, WHT), (1090, 600, 54, YEL)])
    A.logo(img, 600, 1165, 34)
    A.save(img, "CatCafe_Post_PalDay_1200x1200")


if __name__ == "__main__":
    ad()
    post()
