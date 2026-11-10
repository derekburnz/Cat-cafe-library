"""Creampuff Games group art (Derek 2026-11-03 00:05): emblem 512 x 512 and cover photo 1440 x 456, Set 3 style
(saturated sky, rays, cream clouds, the game's own cats, chunky outlined title) over render_group.py's renders."""

import os

os.environ["STORE_OUT"] = "/mnt/project-files/Tools-Agent/group-creampuff"
_src3c = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "compose3.py")).read()
exec(_src3c.split("def thumb_catch3")[0])

CREAM = ((255, 255, 255), (255, 226, 176))          # title fill, white to cream
PINK_INK = (120, 30, 70)


def cream_floor(img, y, seed=5):
    """A bank of cream-white cloud along the bottom for the cats to sit on: every shade first, then every puff, so
    no puff's shade lands on its neighbour."""
    rnd = random.Random(seed)
    w, h = img.size
    shade = Image.new("RGBA", img.size, (0, 0, 0, 0))
    body = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ds, db = ImageDraw.Draw(shade), ImageDraw.Draw(body)
    x = -w * 0.03
    while x < w * 1.03:
        r = rnd.uniform(0.15, 0.22) * h
        cy = y + rnd.uniform(-0.035, 0.03) * h + r * 0.55
        ds.ellipse([x - r, cy - r - r * 0.12, x + r, cy + r], fill=(120, 170, 230, 120))
        db.ellipse([x - r, cy - r, x + r, cy + r], fill=(255, 251, 242, 255))
        x += r * 1.15
    db.rectangle([0, min(y + 0.08 * h, h - 1), w, h], fill=(255, 251, 242, 255))
    img.alpha_composite(shade.filter(ImageFilter.GaussianBlur(14)))
    img.alpha_composite(body.filter(ImageFilter.GaussianBlur(1.5)))


def emblem():
    S = 1024
    img = radial((S, S), hexc("FFF1D6"), hexc("FF7FA8"), center=(0.5, 0.38), reach=0.6)
    rays(img, (0.5, 0.38), n=16, color=(255, 255, 255, 52))
    sparkles(img, [(0.06, 0.06, 0.26, 0.4), (0.74, 0.06, 0.94, 0.4)], 7, 11, 14, 30, color=(255, 255, 255, 240))
    cat = raw("gemblem_1x1")
    hero = Image.new("RGBA", img.size, (0, 0, 0, 0))
    hero.alpha_composite(cat)
    sh = shadow_of(hero, 14, (0, 10), alpha=90)
    img.alpha_composite(sh)
    img.alpha_composite(hero)
    title(img, "CREAMPUFF", LOGO, 150, (0.5, 0.765), top=CREAM[0], bottom=CREAM[1], outline=PINK_INK, stroke=18)
    title(img, "GAMES", LOGO, 108, (0.5, 0.895), top=(255, 246, 110), bottom=(255, 176, 60), outline=PINK_INK,
          stroke=15)
    p = save(img, "CreampuffGames_Emblem_512", (S // 2, S // 2))
    img.convert("RGB").resize((S // 2, S // 2), Image.LANCZOS).save(p[:-4] + ".jpg", quality=92)
    return p


def cover():
    Wc, Hc = 2880, 912
    img = vgrad((Wc, Hc), hexc("2E9BFF"), hexc("BFEBFF"))
    rays(img, (0.5, 0.45), n=26, color=(255, 255, 255, 40))
    for x, y, w in ((0.36, 0.2, 380), (0.68, 0.16, 300), (0.13, 0.14, 260), (0.9, 0.24, 240)):
        cloud(img, x * Wc, y * Hc, w, alpha=150)
    cats = raw("gcover_wide")
    hero = Image.new("RGBA", img.size, (0, 0, 0, 0))
    hero.alpha_composite(cats)
    img.alpha_composite(shadow_of(hero, 16, (0, 12), alpha=80))
    img.alpha_composite(hero)
    cream_floor(img, 0.9 * Hc)
    sparkles(img, [(0.3, 0.08, 0.7, 0.18), (0.31, 0.52, 0.36, 0.64), (0.64, 0.52, 0.69, 0.64)], 10, 4, 14, 30, color=(255, 255, 255, 235))
    # Roblox's community page hides about the top quarter under its header, fades the bottom third and puts the
    # emblem over the lower middle (Derek's screenshot 2026-11-03 00:27), so the name sits in the band between
    title(img, "CREAMPUFF\nGAMES", LOGO, 150, (0.5, 0.45), top=CREAM[0], bottom=CREAM[1], outline=PINK_INK,
          stroke=20, spacing=-6)
    p = save(img, "CreampuffGames_Cover_1440x456", (1440, 456))
    img.convert("RGB").resize((1440, 456), Image.LANCZOS).save(p[:-4] + ".jpg", quality=92)
    return p


if __name__ == "__main__":
    emblem()
    cover()
