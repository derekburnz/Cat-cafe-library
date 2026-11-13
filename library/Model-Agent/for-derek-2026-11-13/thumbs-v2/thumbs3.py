"""Redo of icon 0 and thumb 4 (Derek 2026-11-13 23:05 UTC via Growth-Agent): cosy pastel, ONE big cute cat, 2 to 3 words,
inspired by the best ads (Cat Spa Day, Shhh). python3 thumbs3.py"""
import os
from PIL import Image, ImageDraw, ImageFont
import ads
from ads import *  # noqa
import icon2
OUT3 = "/tmp/claude-0/-home-user/a4f71671-9dc8-5695-92a1-30a7f3b86c31/scratchpad/th3/out"
ads.OUT = OUT3; icon2.OUT = OUT3
os.makedirs(OUT3, exist_ok=True)


def t4_spa():
    img = bg((220, 252, 252), (104, 202, 222), rays=(255, 255, 255), centre=(0.66, 0.5), ray_alpha=40)
    dots(img, (255, 255, 255), 25, 30, 140, 20, 90)
    hero(img, cut("bath_cat", 1010), 1300, 1060, rim=16, glow=(255, 255, 255))
    words(img, "CAT", 330, 440, 250, WHITE, 4)
    words(img, "SPA", 350, 450, 545, HOT, 4)
    words(img, "DAY!", 330, 470, 840, GOLD, 4)
    sparkles(img, [(860, 180, 60, (255, 255, 255)), (1800, 300, 54, (255, 240, 150)), (900, 900, 46, (255, 255, 255))])
    save(img, "CatCafe_Thumb3_4_CatSpaDay")


def icon():
    full = bg((226, 252, 252), (96, 198, 222), rays=(255, 255, 255), centre=(0.5, 0.42), ray_alpha=60)
    img = full.crop((420, 0, 1500, 1080))
    dots(img, (255, 255, 255), 7, 14, 120, 18, 70)
    hero(img, cut("c_blossom", 1180), 560, 1300, rim=18, glow=(255, 235, 245))
    heart(img, 985, 175, 95); heart(img, 120, 560, 80, (255, 150, 190))
    words(img, "CATCH ME!", 190, 540, 930, GOLD, -3)
    sparkles(img, [(140, 200, 70, (255, 255, 255)), (1000, 700, 56, (255, 240, 150))])
    return img


if __name__ == "__main__":
    t4_spa()
    icon2.out(icon(), "CatCafe_Icon3_CatchMe")
