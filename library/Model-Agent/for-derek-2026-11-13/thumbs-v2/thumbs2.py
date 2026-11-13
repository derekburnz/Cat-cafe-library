"""Thumbnails v2 and a new icon (Derek 2026-11-13 22:52 UTC: "update icon to something current and cool looking, also
draft 5 new thumbnails ... get rid of the old ones"). Growth-Agent's brief: 1920x1080, phone-first, one hero at 55 to 75%
of the frame height, three words at most, made of what is in the game today. python3 thumbs2.py"""
import math
import os
from PIL import Image, ImageDraw, ImageFilter
import ads
from ads import *  # noqa
from secret_ads import sil, STAR  # noqa
import icon2

OUT2 = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "th2", "out")
os.makedirs(OUT2, exist_ok=True)
ads.OUT = OUT2
icon2.OUT = OUT2
LILAC = (226, 214, 255)


def speed_lines(img, x0, x1, y0, y1, n=9, rgb=(255, 255, 255), alpha=200, seed=3):
    import random
    r = random.Random(seed)
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for i in range(n):
        y = y0 + (y1 - y0) * (i + 0.5) / n + r.uniform(-12, 12)
        a = r.uniform(x0, x0 + (x1 - x0) * 0.4); b = r.uniform(a + 120, x1)
        d.rounded_rectangle([a, y - 9, b, y + 9], 9, fill=rgb + (alpha,))
    img.alpha_composite(lay)


def t1_speed():
    img = bg((255, 246, 200), (255, 150, 90), rays=(255, 255, 255), centre=(0.56, 0.6), ray_alpha=70)
    ground(img, 1060, 1040, 900, 120, (255, 205, 150))
    speed_lines(img, 40, 760, 380, 900, n=10)
    hero(img, cut("backpack", 520), 1430, 900, rim=14, tilt=6)
    hero(img, cut("s_comet", 360), 1440, 560, rim=12, glow=(255, 250, 200), tilt=4)
    hero(img, cut("shoes", w=900), 860, 1010, rim=18, glow=(255, 255, 210), tilt=-6)
    words(img, "SPEED SHOES!", 190, 900, 150, GOLD, -2)
    sparkles(img, [(1760, 300, 60, WHT), (520, 330, 50, YEL), (1240, 330, 44, WHT)])
    save(img, "CatCafe_Thumb2_1_SpeedShoes")


def t2_secret():
    import secret_ads
    img = secret_ads.night((0.5, 0.58))
    ground(img, 960, 1050, 900, 130, (60, 40, 120))
    for n, h, x, b, fl in (("sec_Glitch", 560, 470, 1010, False), ("sec_CafeGhost", 560, 1450, 1010, True),
                           ("sec_Nebula", 760, 960, 1050, False)):
        hero(img, sil(cut(n, h, flip=fl)), x, b, rim=12, rim_rgb=LILAC, glow=LILAC)
    words(img, "?", 230, 960, 380, STAR, 0)
    words(img, "?", 170, 470, 470, STAR, -8)
    words(img, "?", 170, 1450, 470, STAR, 8)
    words(img, "SECRET CATS?", 180, 960, 130, STAR, 0)
    save(img, "CatCafe_Thumb2_2_SecretCats")


def t3_traits():
    img = bg((250, 235, 255), (150, 90, 230), rays=(255, 255, 255), centre=(0.5, 0.6), ray_alpha=60)
    stars(img, 11, 50, ymax=500)
    hero(img, cut("t2_pool", w=1050), 760, 1060, rim=12, glow=(230, 200, 255), shadow=True)
    hero(img, cut("t2_neon", 640), 1460, 1050, rim=16, glow=(255, 120, 170), tilt=-3)
    icon2.card(img, 1480, 330, "MYTHIC!", "Trait", 0.95, tilt=6, rgb=(255, 94, 126))
    words(img, "MYTHIC TRAITS", 170, 760, 130, GOLD, -2)
    sparkles(img, [(1120, 420, 56, WHT), (1800, 560, 50, YEL), (240, 520, 46, WHT)])
    save(img, "CatCafe_Thumb2_3_MythicTraits")


def t4_cafe():
    img = bg((255, 250, 228), (110, 190, 255), rays=(255, 255, 255), centre=(0.5, 0.55), ray_alpha=70)
    ground(img, 960, 1060, 1100, 200, (150, 220, 175))
    hero(img, cut("cafe_blush", w=1250), 960, 800, rim=14, shadow=False)
    for n, h, x, t in (("s_maple", 380, 470, -6), ("s_duchess", 420, 1450, 6), ("s_king", 480, 960, 0)):
        hero(img, cut(n, h), x, 1060, rim=13, glow=(255, 250, 200) if n == "s_king" else None, tilt=t)
    words(img, "YOUR CAFE!", 190, 960, 120, GOLD, -2)
    sparkles(img, [(200, 300, 60, WHT), (1730, 330, 56, YEL), (1600, 640, 44, WHT)])
    save(img, "CatCafe_Thumb2_4_YourCafe")


def t5_catch():
    img = bg((255, 250, 220), (90, 200, 255), rays=(255, 255, 255), centre=(0.62, 0.55), ray_alpha=75)
    ground(img, 1100, 1060, 900, 120, (150, 220, 175))
    hero(img, cut("t2_king", 760), 1240, 1020, rim=16, glow=(255, 240, 160), tilt=-8)
    hero(img, cut("t2_net", w=1100), 600, 760, rim=12, shadow=True, tilt=-18)
    words(img, "CATCH RARE CATS", 160, 900, 120, GOLD, -2)
    pill(img, "MYTHICAL!", 1580, 300, 70, fill=(255, 94, 126), tilt=6, text_rgb=(255, 255, 255))
    sparkles(img, [(1730, 600, 60, WHT), (980, 420, 50, YEL), (300, 880, 46, WHT)])
    save(img, "CatCafe_Thumb2_5_CatchRare")


def icon():
    full = bg((255, 248, 210), (255, 120, 170), rays=(255, 255, 255), centre=(0.5, 0.55), ray_alpha=80)
    img = full.crop((420, 0, 1500, 1080))
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.ellipse([-260, 820, 1340, 1500], fill=(60, 30, 60, 255)); d.ellipse([-250, 832, 1330, 1500], fill=(150, 220, 175, 255))
    img.alpha_composite(lay)
    hero(img, cut("t2_neon", 760), 600, 1040, rim=18, glow=(255, 130, 190), tilt=-4)
    hero(img, cut("t2_net", w=900), 360, 560, rim=14, tilt=-24)
    icon2.card(img, 860, 330, "MYTHIC!", "Trait", 0.8, tilt=8, rgb=(255, 94, 126))
    sparkles(img, [(120, 700, 62, WHT), (980, 640, 50, YEL), (560, 120, 44, WHT)])
    return img


if __name__ == "__main__":
    t1_speed(); t2_secret(); t3_traits(); t4_cafe(); t5_catch()
    icon2.out(icon(), "CatCafe_Icon2_MythicCatch")
