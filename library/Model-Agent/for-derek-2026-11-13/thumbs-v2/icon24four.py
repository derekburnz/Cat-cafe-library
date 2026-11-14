"""24H icon for the Cat Outfit Packs, redo (Derek 2026-11-13 23:56 UTC: "for icon have the 4 cat outfits on screen").
Four cat heads 2x2, one per pack (Stylish shades, Winter bobble, Chef hat, Space helmet), the 24H hourglass in the
middle and NEW OUTFITS!. python3 icon24four.py"""
from PIL import Image
import ads
from ads import *  # noqa
import icon2, thumbs3
from icon24 import hourglass


def head(name, frac):
    im = cut(name, 1000)
    return im.crop((0, 0, im.width, int(im.height * frac)))


def icon():
    full = bg((190, 232, 255), (70, 150, 225), rays=(255, 255, 255), centre=(0.5, 0.55), ray_alpha=50)
    img = full.crop((420, 0, 1500, 1080))
    dots(img, (255, 255, 255), 7, 14, 120, 18, 70)
    cells = (("q_bobble", 0.58, 280, 575, -4), ("q_space", 0.6, 800, 575, 4),
             ("q_shades", 0.6, 280, 1062, -3), ("q_chef", 0.66, 800, 1062, 3))
    for (n, fr, cx, base, t) in cells:
        im = head(n, fr)
        k = 395 / im.width if n != "q_space" else 440 / im.width
        im = im.resize((int(im.width * k), int(im.height * k)), Image.LANCZOS)
        hero(img, im, cx, base, rim=14, glow=(255, 255, 255), shadow=False, tilt=t)
    hourglass(img, 540, 520, 230, 10)
    pill(img, "24H!", 540, 690, 84, fill=(232, 52, 72), tilt=-5, text_rgb=(255, 255, 255))
    words(img, "NEW OUTFITS!", 140, 540, 95, GOLD, -2)
    return img


if __name__ == "__main__":
    ads.OUT = icon2.OUT = thumbs3.OUT3
    icon2.out(icon(), "CatCafe_Icon5_FourOutfits_24H")
