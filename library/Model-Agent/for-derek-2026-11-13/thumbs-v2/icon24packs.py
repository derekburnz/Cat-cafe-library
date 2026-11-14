"""24H icon for the Cat Outfit Packs update (Derek 2026-11-13 23:49 UTC: "the 24h and icon should be related to the
accessory packs event"). A cat in the Winter pack bobble hat, the 24H hourglass, NEW OUTFITS!. python3 icon24packs.py"""
import ads
from ads import *  # noqa
import icon2, thumbs3
from icon24 import hourglass


def icon():
    full = bg((226, 252, 252), (96, 198, 222), rays=(255, 255, 255), centre=(0.5, 0.42), ray_alpha=60)
    img = full.crop((420, 0, 1500, 1080))
    dots(img, (255, 255, 255), 7, 14, 120, 18, 70)
    hero(img, cut("o_calico_bobble", 1040), 440, 1230, rim=18, glow=(255, 240, 240))
    hourglass(img, 905, 250, 360, 12)
    pill(img, "24H!", 915, 490, 100, fill=(232, 52, 72), tilt=-6, text_rgb=(255, 255, 255))
    words(img, "NEW", 170, 845, 690, WHITE, -4)
    words(img, "OUTFITS!", 175, 540, 925, GOLD, -3)
    sparkles(img, [(110, 180, 66, (255, 255, 255)), (1010, 790, 46, (255, 240, 150))])
    return img


if __name__ == "__main__":
    ads.OUT = icon2.OUT = thumbs3.OUT3
    icon2.out(icon(), "CatCafe_Icon4_OutfitPacks_24H")
