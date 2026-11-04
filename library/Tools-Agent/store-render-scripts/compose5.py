"""Set 3 reworks (Derek 2026-11-03 00:00): picture O (Cat Cannon) and L (Mythical earner) over render_store5.py.

O: the player along the cannon's real arc, the game's own boom (3D, in the render) and its sparkle trail in sparkle
yellow, mint and white (effects-list), the Town Square and Cafe Street behind, one short line of text."""

import math
import os

_src4c = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "compose4.py")).read()
exec(_src4c.rsplit('if __name__ == "__main__":', 1)[0])
from PIL import ImageChops  # noqa: E402

TRAIL = ((255, 230, 90), (130, 240, 205), (255, 255, 255))


def rawf(name):
    im = raw(name)
    return im if im.size == (W, H) else im.resize((W, H), Image.LANCZOS)


def cutout(render, mask):
    out = render.copy()
    out.putalpha(ImageChops.multiply(render.split()[3], mask.split()[3]))
    return out


def glow_under(img, mask_img, rim_rgb, glow_alpha=0.8):
    """hero_glow from an already loaded mask: a soft white glow and a thin gold rim round the player."""
    m = mask_img.split()[3]
    glow = Image.new("RGBA", img.size, (255, 255, 255, 0))
    glow.putalpha(m.filter(ImageFilter.MaxFilter(21)).filter(ImageFilter.GaussianBlur(26))
                  .point(lambda v: int(v * glow_alpha)))
    img.alpha_composite(glow)
    rim = Image.new("RGBA", img.size, (*rim_rgb, 0))
    rim.putalpha(m.filter(ImageFilter.MaxFilter(11)).filter(ImageFilter.GaussianBlur(1.5)))
    img.alpha_composite(rim)


def trail_path(p, n=25):
    path = [p[f"arc{i:02d}"] for i in range(n)]
    fx, fy = p["feet"]
    k = min(range(len(path)), key=lambda i: (path[i][0] - fx) ** 2 + (path[i][1] - fy) ** 2)
    return path[: k + 1] + [(fx, fy)]


def sparkle_trail(img, path, seed=12):
    rnd = random.Random(seed)
    glow = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(glow)
    m = len(path) - 1
    for i in range(m):
        t = i / m
        w = 8 + 40 * t
        d.line([path[i], path[i + 1]], fill=(255, 250, 220, int(90 + 110 * t)), width=int(w), joint="curve")
    img.alpha_composite(glow.filter(ImageFilter.GaussianBlur(9)))
    core = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(core)
    for i in range(m):
        t = i / m
        d.line([path[i], path[i + 1]], fill=(255, 255, 255, int(120 + 120 * t)), width=int(3 + 12 * t))
    img.alpha_composite(core.filter(ImageFilter.GaussianBlur(2)))
    d = ImageDraw.Draw(img)
    for i in range(m):
        (x0, y0), (x1, y1) = path[i], path[i + 1]
        t = i / m
        for _ in range(3):
            u = rnd.random()
            x, y = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u
            off = (10 + 46 * t) * rnd.uniform(-1, 1)
            nx, ny = -(y1 - y0), (x1 - x0)
            ln = math.hypot(nx, ny) or 1
            r = rnd.uniform(0.5, 1.0) * (9 + 26 * t)
            sparkle(d, x + nx / ln * off, y + ny / ln * off, r, (*TRAIL[rnd.randrange(3)], 250))


def streaks(img, path, seed=4, n=4):
    """Speed lines running back down the flight from the player, either side of the trail."""
    rnd = random.Random(seed)
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    (x0, y0), (x1, y1) = path[-6], path[-1]
    dx, dy = x1 - x0, y1 - y0
    ln = math.hypot(dx, dy)
    ux, uy = dx / ln, dy / ln
    nx, ny = -uy, ux
    for i in range(n):
        off = (-1 if i % 2 else 1) * rnd.uniform(55, 120)
        back = rnd.uniform(10, 70)
        L = rnd.uniform(80, 150)
        sx, sy = x1 - ux * back + nx * off, y1 - uy * back + ny * off
        d.line([(sx, sy), (sx - ux * L, sy - uy * L)], fill=(255, 255, 255, 190), width=9)
    img.alpha_composite(layer.filter(ImageFilter.GaussianBlur(1.6)))


def thumb_cannon5():
    img = vgrad((W, H), hexc("2E9BFF"), hexc("CFF4FF"))
    for x, y, w in ((0.12, 0.1, 300), (0.55, 0.06, 240), (0.92, 0.2, 260)):
        cloud(img, x * W, y * H, w, alpha=170)
    ren, mask = rawf("cannon5_16x9"), rawf("cannon5_mask_16x9")
    img.alpha_composite(ren)
    p = pts("cannon5_16x9")
    path = trail_path(p)
    mx, my = p["muzzle"]
    flash = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(flash).ellipse([mx - 120, my - 120, mx + 120, my + 120], fill=(255, 236, 190, 150))
    img.alpha_composite(flash.filter(ImageFilter.GaussianBlur(45)))
    sparkle_trail(img, path)
    # no speed lines: at this angle they crossed the cafe roof like scratches
    glow_under(img, mask, hexc("FFC94D")[:3])
    img.alpha_composite(cutout(ren, mask))
    title(img, "BLAST OFF!", LOGO, 150, (0.205, 0.13), top=(255, 246, 170), bottom=(255, 150, 40),
          outline=(92, 46, 0), tilt=5)
    return save(img, "CatCafe_Thumb_O_PlayerCannon_v2")


def coin_burst(img, centre, seed=21, n=14):
    """Gold sparkles round the coins popping off the Rich customer's table."""
    rnd = random.Random(seed)
    d = ImageDraw.Draw(img)
    cx, cy = centre
    for _ in range(n):
        a = rnd.uniform(0, 2 * math.pi)
        r = rnd.uniform(40, 190)
        sparkle(d, cx + r * math.cos(a), cy + r * math.sin(a) * 0.8, rnd.uniform(9, 24),
                (255, rnd.randint(214, 246), rnd.randint(90, 170), 245))


def thumb_earn5():
    ren, mask = rawf("earn5_16x9"), rawf("earn5_mask_16x9")
    img = ren.copy()
    # a warm vignette so the eye lands on the hero and the tip
    vig = radial((W, H), (255, 236, 200, 0), (60, 30, 20, 120), center=(0.5, 0.55), reach=0.75)
    img.alpha_composite(vig)
    p = pts("earn5_16x9")
    coin_burst(img, p["coins"])
    glow_under(img, mask, hexc("FF5E7E")[:3])
    img.alpha_composite(cutout(ren, mask))
    hx, hy = p["head_top"]
    pill(img, "MYTHICAL", (int(hx), int(hy) - 46), hexc("FF5E7E"), size=46)
    title(img, "+$6,075/s", LOGO, 170, EARN_TITLE, top=(255, 248, 170), bottom=(255, 176, 20),
          outline=(92, 30, 20), stroke=22, tilt=3)
    return save(img, "CatCafe_Thumb_L_TopEarner_v2")


EARN_TITLE = (0.5, 0.13)


def thumb_catch5():
    """N reworked: the same Master net swoop over Balloon Cat, now in the real Park (camp end, deep view)."""
    img = vgrad((W, H), hexc("2E9BFF"), hexc("CFF4FF"))
    for x, y, w in ((0.6, 0.08, 260), (0.86, 0.3, 300), (0.36, 0.04, 200)):
        cloud(img, x * W, y * H, w, alpha=150)
    ren, mask = rawf("catch5_16x9"), rawf("catch5_mask_16x9")
    img.alpha_composite(ren)
    p = pts("catch5_16x9")
    glow_under(img, mask, hexc("FF5E7E")[:3], glow_alpha=0.6)
    img.alpha_composite(cutout(ren, mask))
    cx0, cy0 = p["cat_lo"]
    cx1, cy1 = p["cat_hi"]
    bx0, bx1 = min(cx0, cx1) / W, max(cx0, cx1) / W
    by0, by1 = min(cy0, cy1) / H, max(cy0, cy1) / H
    sparkles(img, [(bx1 - 0.02, by0, bx1 + 0.08, by1 - 0.1), (bx0 - 0.1, by0 + 0.1, bx0 - 0.01, by1 - 0.05)],
             10, 7, 12, 28, color=(255, 230, 240, 245))
    hx, hy = p["head"]
    bangs(img, min(cx0, cx1) - 110, hy - 40, tilt=10)
    title(img, "MYTHICAL!", LOGO, 176, CATCH_TITLE, top=(255, 246, 110), bottom=(255, 64, 140),
          outline=(64, 14, 70), stroke=24, tilt=-4)
    name_logo(img, CATCH_LOGO, 118)
    return save(img, "CatCafe_Thumb_N_PlayerCatch_v2")


def thumb_rainbow5():
    """K reworked: a rainbow Forest Cat pouncing at the camera by the Woods log bridge, the player behind, shocked."""
    img = vgrad((W, H), hexc("2E9BFF"), hexc("CFF4FF"))
    for x, y, w in ((0.08, 0.1, 260), (0.42, 0.05, 220)):
        cloud(img, x * W, y * H, w, alpha=150)
    ren, mask, cmask = rawf("rainbow5_16x9"), rawf("rainbow5_mask_16x9"), rawf("rainbow5_catmask_16x9")
    img.alpha_composite(ren)
    p = pts("rainbow5_16x9")
    m = cmask.split()[3]
    glow = Image.new("RGBA", (W, H), (255, 255, 255, 0))
    glow.putalpha(m.filter(ImageFilter.MaxFilter(31)).filter(ImageFilter.GaussianBlur(40)).point(lambda v: int(v * 0.9)))
    img.alpha_composite(glow)
    rim = rainbow_fill((W, H), m.getbbox())
    rim.putalpha(m.filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(1.5)))
    img.alpha_composite(rim)
    img.alpha_composite(cutout(ren, mask))
    cx0, cy0 = p["cat_lo"]
    cx1, cy1 = p["cat_hi"]
    bx0, bx1 = min(cx0, cx1) / W, max(cx0, cx1) / W
    by0, by1 = min(cy0, cy1) / H, max(cy0, cy1) / H
    rainbow_sparkles(img, [(bx0 - 0.08, by0 + 0.05, bx0 - 0.01, by1 - 0.1), (bx0, by0 - 0.1, bx1, by0 - 0.02)],
                     14, 11, 10, 28)
    hx, hy = p["player_head"]
    bangs(img, hx + 235, hy - 200, tilt=-10)
    rainbow_title(img, "1 IN 200", 200, RAIN_TITLE, tilt=4)
    title(img, "RAINBOW CAT", LOGO, 104, (RAIN_TITLE[0], RAIN_TITLE[1] + 0.18), top=(255, 255, 255),
          bottom=(236, 222, 255), outline=(58, 16, 104), tilt=4)
    return save(img, "CatCafe_Thumb_K_RainbowOdds_v2")


def thumb_home5():
    """P reworked: home with a catch, the player carrying a loafing Ginger past their Tier 4 cafe on Cafe Street,
    with the game's name big beside it."""
    img = vgrad((W, H), hexc("2E9BFF"), hexc("CFF4FF"))
    for x, y, w in ((0.66, 0.07, 240), (0.93, 0.18, 280)):
        cloud(img, x * W, y * H, w, alpha=150)
    ren, mask = rawf("home5_16x9"), rawf("home5_mask_16x9")
    img.alpha_composite(ren)
    p = pts("home5_16x9")
    glow_under(img, mask, hexc("FFC94D")[:3], glow_alpha=0.5)
    img.alpha_composite(cutout(ren, mask))
    hx, hy = p["head_top"]
    sparkles(img, [(hx / W + 0.03, hy / H - 0.08, hx / W + 0.1, hy / H + 0.02)], 5, 5, 12, 26,
             color=(255, 240, 200, 245))
    name_logo(img, HOME_LOGO, 156)
    title(img, "Catch strays. Run your cafe.", SUB, 60, (HOME_LOGO[0], HOME_LOGO[1] + 0.25),
          top=(255, 255, 255), bottom=(255, 236, 200), outline=(110, 62, 38))
    return save(img, "CatCafe_Thumb_P_CafeNamed_v2")


HOME_LOGO = (0.79, 0.5)
RAIN_TITLE = (0.23, 0.14)
CATCH_TITLE = (0.75, 0.14)
CATCH_LOGO = (0.11, 0.8)


if __name__ == "__main__":
    import sys
    for f in (thumb_cannon5, thumb_earn5, thumb_catch5, thumb_rainbow5, thumb_home5):
        if len(sys.argv) < 2 or f.__name__ in sys.argv[1:]:
            f()
