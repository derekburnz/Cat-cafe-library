"""Three Rescue Me style ads (Growth-Agent's ask, 2026-11-17): one Legendary or Mythical cat in trouble, 2 to 3 huge
words, the subject about 85 to 90% of the height. Same look as Ad_F24 / Ad_G06. Cut-outs by cut2.py (see README).
Run: FA_EV=<library>/Model-Agent/store-and-ads/update-2026-11-12 python3 ads_rescue.py"""
import os

from PIL import Image

import ads as A
from ads import GOLD, PINK, SKY, WHT, YEL

HERE = os.path.dirname(os.path.abspath(__file__))
A.OUT = os.path.join(HERE, "..", "out")


def size(sq):
    A.W, A.H = (1200, 1200) if sq else (1920, 1080)


def tag(sq):
    return "1200x1200" if sq else "1920x1080"


def raw(name, keep=1.0):
    """The cut-out cropped to what shows; keep < 1 keeps only the top part (the rest runs off the picture's foot)."""
    im = Image.open(os.path.join(HERE, "cut", name + ".png")).convert("RGBA")
    im = im.crop(im.getbbox())
    if keep < 1:
        im = im.crop((0, 0, im.width, int(im.height * keep)))
    return im


def fit(im, h):
    return im.resize((max(1, int(im.width * h / im.height)), h), Image.LANCZOS)


def ad(name, cut, keep, bgc, ground, top, bottom, pill, sq):
    size(sq)
    im = raw(cut, keep)
    bleed = keep < 1
    if sq:
        img = A.bg(*bgc, rays=(255, 255, 255), centre=(0.5, 0.62), ray_alpha=56)
        if not bleed:
            A.ground(img, 600, 1140, 420, 60, ground, 150)
        two = len(top + bottom) >= 9
        h = (900 if bleed else 860) - (80 if two else 0)
        A.hero(img, fit(im, h), 600, 1200 + (40 if bleed else 0) if bleed else 1160, glow=(255, 255, 255), shadow=not bleed)
        if two:
            A.words(img, top, 150, 600, 110, GOLD, -3)
            A.words(img, bottom, 160, 620, 250, GOLD, -3)
        else:
            A.words(img, top + " " + bottom, 175, 600, 150, GOLD, -3)
        A.sparkles(img, [(110, 520, 56, WHT), (1090, 560, 60, YEL), (1080, 900, 40, WHT)])
        A.pill(img, pill, 900, 1110, 46, tilt=-3)
    else:
        img = A.bg(*bgc, rays=(255, 255, 255), centre=(0.32, 0.58), ray_alpha=56)
        if not bleed:
            A.ground(img, 620, 1040, 520, 70, ground, 150)
        h = 980 if bleed else 940
        A.hero(img, fit(im, h), 620, 1120 if bleed else 1050, glow=(255, 255, 255), shadow=not bleed)
        big = 300 if max(len(top), len(bottom)) <= 5 else 230
        A.words(img, top, big, 1430, 250, GOLD, -4)
        A.words(img, bottom, big + 30, 1450, 515, PINK, -4)
        A.pill(img, pill, 1450, 830, 76, tilt=-4)
        A.sparkles(img, [(120, 200, 64, WHT), (1110, 150, 54, YEL), (1140, 880, 44, WHT)])
        A.logo(img, 1560, 1020, 50)
    if sq:
        A.logo(img, 300, 1160, 34)
    A.save(img, name + "_" + tag(sq))


ROSE = ((255, 236, 246), (255, 120, 180))
BLUE = ((170, 225, 255), (30, 110, 240))
TEAL = ((200, 255, 236), (20, 160, 150))
ADS = [
    ("Ad_R01_HelpMe", "box_cat", 1.0, ROSE, (200, 60, 120), "HELP", "ME!", "SAVE STUCK CATS"),
    ("Ad_R02_SaveMe", "tree_cat", 0.72, BLUE, (20, 70, 180), "SAVE", "ME!", "RESCUE CATS IN TREES"),
    ("Ad_R03_TakeMeHome", "bin_astro", 1.0, TEAL, (10, 100, 100), "TAKE ME", "HOME!", "GIVE A CAT A HOME"),
]

if __name__ == "__main__":
    for spec in ADS:
        for sq in (False, True):
            ad(*spec, sq)
