"""Drafts for after launch: Secret cats (#3470) and the Lucky Charm (#3298). Claims: Secret is 100 times rarer than
Mythical (Catalog.secretPerMythical 0.01); Lucky Charm adds Luck on bait and crates for good (new-activities.md 5).
python3 secret_ads.py"""
from PIL import Image
import ads as A
from ads import *  # noqa

STAR = ((255, 255, 255), (214, 196, 255), (30, 16, 70))


def sil(im, rgb=(18, 14, 34)):
    s = Image.new("RGBA", im.size, rgb + (0,)); s.putalpha(im.split()[3].point(lambda v: 255 if v > 40 else 0)); return s


def night(centre):
    img = bg((96, 70, 190), (20, 12, 56), rays=(226, 214, 255), centre=centre, ray_alpha=34)
    stars(img, 7, 90)
    return img


def trio(img, base, hs):
    """The three Secret cats as dark shapes with a starlight rim and a question mark each (Derek 2026-11-12:
    never the real looks in ads)."""
    for (n, x, f), h in zip((("sec_Glitch", 400, False), ("sec_CafeGhost", 1530, True), ("sec_Nebula", 960, False)), hs):
        hero(img, sil(cut(n, h, flip=f)), x, base, rim=12, rim_rgb=(226, 214, 255), glow=(226, 214, 255))
        words(img, "?", int(h * 0.5), x, base - int(h * 0.42), STAR, 0)


def thumb():
    img = night((0.5, 0.62))
    ground(img, 960, 1030, 1050, 130, (58, 40, 120))
    trio(img, 1040, (600, 660, 700))
    words(img, "SECRET CATS!", 230, 960, 170, GOLD, 0)
    sparkles(img, [(170, 330, 60, WHT), (1750, 340, 66, YEL), (680, 420, 44, YEL), (1260, 430, 44, WHT)])
    logo(img, 1680, 1030, 44)
    save(img, "CatCafe_Thumb_Draft_SecretCats")


def mystery():
    img = night((0.3, 0.55))
    im = cut("sec_Nebula", 900)
    hero(img, sil(im), 560, 1040, rim=14, rim_rgb=(226, 214, 255), glow=(226, 214, 255))
    words(img, "?", 520, 560, 560, STAR, 0)
    words(img, "SECRET", 250, 1350, 220, GOLD, -4)
    words(img, "CAT!", 330, 1380, 510, STAR, -4)
    pill(img, "100X RARER THAN MYTHICAL", 1370, 800, 70, tilt=-4)
    sparkles(img, [(150, 180, 70, YEL), (990, 190, 56, WHT), (140, 820, 50, WHT)])
    logo(img)
    save(img, "Ad_Draft_S1_SecretCat")


def three():
    img = night((0.5, 0.7))
    ground(img, 960, 1030, 1050, 130, (58, 40, 120))
    trio(img, 1040, (560, 620, 620))
    words(img, "CAN YOU FIND", 170, 960, 130, WHITE, 0)
    words(img, "A SECRET CAT?", 200, 960, 320, GOLD, 0)
    logo(img, 1680, 60, 44)
    save(img, "Ad_Draft_S2_FindASecretCat")


def charm():
    img = bg((214, 255, 214), (70, 190, 120), rays=(255, 255, 220), centre=(0.7, 0.5), ray_alpha=80)
    hero(img, cut("charm", 860), 1340, 990, glow=(255, 255, 200), tilt=-6)
    words(img, "LUCKY", 260, 470, 230, GOLD, 4)
    words(img, "CHARM!", 260, 480, 490, WHITE, 4)
    pill(img, "MORE LUCK, FOREVER", 490, 760, 78, tilt=4)
    sparkles(img, [(900, 170, 66, WHT), (1790, 200, 76, WHT), (1800, 800, 56, YEL), (900, 880, 50, WHT)])
    logo(img, 400, 1010, 48)
    save(img, "Ad_Draft_L1_LuckyCharm")


if __name__ == "__main__":
    for f in (thumb, mystery, three, charm):
        f()
