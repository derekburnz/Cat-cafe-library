"""Draft update picture for Saturday 2026-11-14 (Design-Agent's guess at the contents; Derek has not set them):
Day Cart top shelf (#3462), Lucky Charm (#3298), a Secret cat as a dark shape only (#3470). python3 saturday.py"""
from ads import *  # noqa
from secret_ads import sil, STAR  # noqa  (runs the four drafts again, harmless)

img = bg((255, 236, 200), (255, 160, 190), rays=(255, 255, 255), centre=(0.42, 0.6), ray_alpha=70)
ground(img, 960, 1040, 1200, 150, (255, 214, 170))
hero(img, cut("daycart", 760), 660, 1060, rim=14, glow=(255, 255, 255))
for n, x, y, h, t in (("ic_HoneyCream", 150, 1040, 230, 8), ("ic_CometTreat", 370, 1060, 230, -6),
                      ("ic_PotionFlask_BigLucky", 950, 1060, 250, 6), ("ic_PotionFlask_BigGoldRush", 1150, 1050, 250, -5),
                      ("ic_PotionFlask_MegaTip", 1350, 1060, 250, 7)):
    hero(img, cut(n, h), x, y, rim=10, tilt=t)
hero(img, cut("charm", 300), 1700, 640, rim=12, glow=(255, 255, 200), tilt=-8)
s = sil(cut("sec_Nebula", 330))
hero(img, s, 1700, 1040, rim=10, rim_rgb=(226, 214, 255), glow=(226, 214, 255))
words(img, "?", 190, 1700, 880, STAR, 0)
words(img, "NEW UPDATE!", 190, 960, 120, GOLD, 0)
pill(img, "DAY CART: 5 NEW ITEMS", 520, 290, 64, tilt=-3)
pill(img, "LUCKY CHARM", 1640, 300, 60, tilt=4)
pill(img, "SECRET CATS", 1420, 700, 54, tilt=-4)
logo(img, 1690, 60, 40)
save(img, "CatCafe_Event_Draft_Saturday")
