"""Friday update event picture with the new station menus added (Derek 2026-11-12 22:11 UTC). python3 friday2.py"""
from PIL import Image, ImageDraw, ImageFilter
from ads import *  # noqa
from friday import cats, sale

ARC = "../arc/"


def shot(img, name, w, ang, cx, cy):
    im = Image.open(ARC + name).convert("RGBA").crop((30, 6, 1304, 744)); h = int(im.height * w / im.width)
    im = im.resize((w, h), Image.LANCZOS)
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], 30, fill=255); im.putalpha(m)
    sh = Image.new("RGBA", (w + 80, h + 80), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([40, 52, w + 40, h + 52], 30, fill=(30, 10, 60, 150))
    sh = sh.filter(ImageFilter.GaussianBlur(14))
    ImageDraw.Draw(sh).rounded_rectangle([32, 26, w + 48, h + 42], 36, fill=(255, 255, 255, 255))
    sh.alpha_composite(im, (40, 34))
    sh = sh.rotate(ang, expand=True, resample=Image.BICUBIC)
    img.alpha_composite(sh, (int(cx - sh.width / 2), int(cy - sh.height / 2)))


def picture():
    img = bg((255, 236, 200), (255, 150, 185), rays=(255, 255, 255), centre=(0.5, 0.62), ray_alpha=70)
    ground(img, 960, 1050, 1250, 150, (255, 214, 170))
    shot(img, "new_Spin.png", 560, 6, 1560, 400)
    shot(img, "new_MysticPool.png", 760, -3, 1440, 560)
    hero(img, cut("shoes", w=500), 290, 990, rim=14, glow=(255, 255, 200), tilt=-4)
    for n, x, h, t in (("gc_Classic", 640, 230, -6), ("gc_Park", 800, 270, 0), ("gc_Alley", 960, 230, 6)):
        hero(img, cut(n, h), x, 1040, rim=10, glow=(255, 250, 190), tilt=t)
    cats(img, 1560, 1060, 0.6)
    words(img, "NEW UPDATE!", 150, 620, 110, GOLD, 0)
    pill(img, "2X MONEY PARTY", 1560, 100, 56, fill=(255, 226, 90), tilt=3)
    pill(img, "NEW STATION MENUS", 1350, 240, 58, tilt=-3)
    pill(img, "NEW: SPEED SHOES", 330, 300, 56, tilt=-4)
    sale(img, 560, 440, 76)
    pill(img, "375 GOLDEN FISH, WAS 500", 330, 1035, 40, tilt=0)
    pill(img, "3 FREE GOLDEN CRATES", 730, 745, 46, tilt=0)
    pill(img, "SECRET CATS", 1250, 990, 50, tilt=-3)
    sparkles(img, [(90, 560, 50, WHT), (1860, 640, 50, YEL), (700, 430, 44, WHT)])
    logo(img, 1700, 1052, 30)
    save(img, "CatCafe_Event_Draft_Friday_Menus")


if __name__ == "__main__":
    picture()
