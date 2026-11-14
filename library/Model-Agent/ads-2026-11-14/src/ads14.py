"""Two ad drafts for the next campaign (Growth-Agent's ask, 2026-11-14), in the style of the two best sellers
(Ad_F20 SHHH! and Ad_F25 CAT SPA DAY): one subject, one clear moment, short words. Wide 1920 x 1080 and square
1200 x 1200. Cut-outs: cut.py (see README).   FA_EV=<update-2026-11-12> python3 ads14.py"""
import ads as A
from ads import GOLD, WHITE, WHT, YEL

NIGHT = ((205, 225, 255), (84, 104, 214))
CREAM = ((255, 246, 228), (255, 186, 150))


def size(w, h):
    A.W, A.H = w, h


def gotcha(square):
    size(1200, 1200) if square else size(1920, 1080)
    if square:
        img = A.bg(*NIGHT, rays=(255, 255, 255), centre=(0.5, 0.62), ray_alpha=46)
        A.ground(img, 600, 1090, 520, 80, (60, 76, 170), 150)
        A.hero(img, A.cut("net_cat", 760), 620, 1150, glow=(255, 255, 255))
        A.words(img, "GOTCHA!", 250, 600, 170, GOLD, -3)
        A.pill(img, "CATCH EVERY CAT", 600, 370, 66, tilt=-3)
        A.sparkles(img, [(150, 520, 54, WHT), (1060, 560, 64, YEL), (1010, 900, 40, WHT)])
        A.logo(img, 600, 1150, 44)
    else:
        img = A.bg(*NIGHT, rays=(255, 255, 255), centre=(0.33, 0.55), ray_alpha=46)
        A.ground(img, 640, 1000, 620, 90, (60, 76, 170), 150)
        A.hero(img, A.cut("net_cat", 900), 660, 1060, glow=(255, 255, 255))
        A.words(img, "GOTCHA!", 260, 1360, 330, GOLD, -4)
        A.pill(img, "CATCH EVERY CAT", 1370, 600, 84, tilt=-4)
        A.sparkles(img, [(170, 240, 70, WHT), (1090, 170, 56, YEL), (1130, 760, 46, WHT)])
        A.logo(img, 1560, 1020, 50)
    A.save(img, "Ad_G01_Gotcha_" + ("1200x1200" if square else "1920x1080"))


def order_up(square):
    size(1200, 1200) if square else size(1920, 1080)
    if square:
        img = A.bg(*CREAM, centre=(0.5, 0.65))
        A.dots(img, (255, 255, 255), 14, 26, 120, 16, 60)
        A.ground(img, 600, 1080, 560, 80, (235, 150, 120), 160)
        A.hero(img, A.cut("serve", w=1080), 600, 1140, glow=(255, 255, 255))
        A.words(img, "ORDER UP!", 200, 600, 150, GOLD, -3)
        A.pill(img, "RUN YOUR OWN CAT CAFE", 600, 330, 60, tilt=-3)
        A.logo(img, 600, 1150, 44)
    else:
        img = A.bg(*CREAM, centre=(0.66, 0.55))
        A.dots(img, (255, 255, 255), 14, 30, 120, 18, 70)
        A.ground(img, 1350, 1000, 600, 90, (235, 150, 120), 160)
        A.hero(img, A.cut("serve", w=1060), 1350, 1060, glow=(255, 255, 255))
        A.words(img, "ORDER", 220, 390, 230, WHITE, 4)
        A.words(img, "UP!", 300, 400, 480, GOLD, 4)
        A.pill(img, "RUN YOUR OWN CAT CAFE", 400, 740, 50, tilt=4)
        A.logo(img, 400, 1020, 46)
    A.save(img, "Ad_G02_OrderUp_" + ("1200x1200" if square else "1920x1080"))


if __name__ == "__main__":
    for sq in (False, True):
        gotcha(sq)
        order_up(sq)
