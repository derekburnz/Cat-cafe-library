"""Ads for slots 7 to 10 (2026-11-10), over ads1110.py's renders, in the good 7's style.

  07 CARRY 2 CATS   the bacon with the lilac cat-ear Backpack, Void and Blossom poking out, in the Park
  08 LEGENDARY!     the net swing in the Park, Void (Legendary) bursting out at the camera
  09 +$54,675/S     the busy cafe, the Ruins Mythical (Jade Guardian) big in front, MYTHICAL tag, coins
  10 SECRET CAT?    a Ruins cat's black silhouette with a glowing "?" on a purple sunburst, ruins at its feet

Run: STORE_OUT=<dir> python3 compose_ads1110.py
"""

import math
import os
import random

_src5c = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "compose5.py")).read()
exec(_src5c.rsplit('if __name__ == "__main__":', 1)[0])

MINT = (120, 240, 205)


def sky(img_size, clouds):
    img = vgrad(img_size, hexc("2E9BFF"), hexc("CFF4FF"))
    for x, y, w in clouds:
        cloud(img, x * W, y * H, w, alpha=150)
    return img


def box_of(p):
    x0, y0 = p["cat_lo"] if "cat_lo" in p else p["lo"]
    x1, y1 = p["cat_hi"] if "cat_hi" in p else p["hi"]
    return min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1)


def ad_carry():
    img = sky((W, H), ((0.12, 0.1, 260), (0.42, 0.06, 220), (0.9, 0.12, 240)))
    ren, mask = rawf("carry_16x9"), rawf("carry_mask_16x9")
    img.alpha_composite(ren)
    glow_under(img, mask, hexc("C07CFF")[:3], glow_alpha=0.55)
    img.alpha_composite(cutout(ren, mask))
    # the two heads sit round x 0.66, y 0.08 to 0.38
    sparkles(img, [(0.75, 0.05, 0.86, 0.3), (0.53, 0.02, 0.6, 0.16)], 9, 4, 12, 28, color=(255, 240, 250, 245))
    bangs(img, int(0.9 * W), int(0.2 * H), size=140, tilt=-10)
    title(img, "CARRY\n2 CATS!", LOGO, 186, (0.23, 0.22), top=(255, 246, 110), bottom=(255, 150, 40),
          outline=(70, 30, 10), stroke=24, tilt=4, spacing=-6)
    name_logo(img, (0.1, 0.8), 104)
    return save(img, "07-carry-2-cats")


def ad_legend():
    img = sky((W, H), ((0.58, 0.07, 240), (0.92, 0.3, 280), (0.06, 0.1, 200)))
    ren, mask = rawf("legend_16x9"), rawf("legend_mask_16x9")
    img.alpha_composite(ren)
    p = pts("legend_16x9")
    glow_under(img, mask, hexc("FFC94D")[:3], glow_alpha=0.6)
    img.alpha_composite(cutout(ren, mask))
    x0, y0, x1, y1 = box_of(p)
    sparkles(img, [(x1 / W, y0 / H - 0.05, x1 / W + 0.07, y1 / H - 0.15),
                   (x0 / W - 0.07, y0 / H + 0.05, x0 / W - 0.01, y1 / H - 0.1)],
             11, 9, 12, 30, color=(255, 238, 180, 245))
    hx, hy = p["head"]
    bangs(img, x0 - 90, hy - 30, size=140, tilt=10)
    title(img, "LEGENDARY!", LOGO, 186, (0.64, 0.115), top=(255, 250, 150), bottom=(255, 170, 30),
          outline=(80, 30, 6), stroke=24, tilt=-4)
    name_logo(img, (0.1, 0.8), 104)
    return save(img, "08-legendary-void")


def ad_jade():
    ren, mask = rawf("jade_16x9"), rawf("jade_mask_16x9")
    img = ren.copy()
    img.alpha_composite(radial((W, H), (255, 236, 200, 0), (60, 30, 20, 120), center=(0.5, 0.55), reach=0.75))
    p = pts("jade_16x9")
    coin_burst(img, p["coins"])
    glow_under(img, mask, hexc("FF5E7E")[:3])
    img.alpha_composite(cutout(ren, mask))
    hx, hy = p["head_top"]
    pill(img, "MYTHICAL", (int(hx) + 300, int(hy) - 20), hexc("FF5E7E"), size=54)
    bangs(img, int(hx) - 300, int(hy) + 40, size=140, tilt=10)
    title(img, "+$54,675/s", LOGO, 186, (0.5, 0.12), top=(255, 248, 170), bottom=(255, 176, 20),
          outline=(92, 30, 20), stroke=24, tilt=3)
    return save(img, "09-plus-54675-mythical")


def ruins(img, seed=5):
    """A few broken stone columns and blocks along the bottom, in dark plum with a lit top edge."""
    rnd = random.Random(seed)
    d = ImageDraw.Draw(img)
    stone, lit = (52, 26, 78, 255), (120, 80, 160, 255)
    for cx, w, h in ((0.12, 120, 300), (0.25, 90, 170), (0.76, 100, 220), (0.9, 130, 340)):
        x, top = int(cx * W), H - h
        # a broken top: two steps
        cut = rnd.randint(18, 50)
        d.rectangle([x - w // 2, top + cut, x + w // 2, H], fill=stone)
        d.rectangle([x - w // 2, top, x, top + cut], fill=stone)
        d.rectangle([x - w // 2 - 14, top + cut + 30, x + w // 2 + 14, top + cut + 56], fill=stone)
        d.rectangle([x - w // 2, top, x, top + 6], fill=lit)
        d.rectangle([x, top + cut, x + w // 2, top + cut + 6], fill=lit)
    for x0, w, h in ((0.0, 0.32, 70), (0.36, 0.3, 46), (0.66, 0.34, 80)):
        d.rectangle([int(x0 * W), H - h, int((x0 + w) * W), H], fill=stone)
        d.rectangle([int(x0 * W), H - h, int((x0 + w) * W), H - h + 6], fill=lit)


QX, QY = 0.6, 0.62


def ad_secret():
    img = radial((W, H), (176, 96, 236, 255), (54, 16, 96, 255), center=(0.5, 0.5), reach=0.85)
    rays(img, (W // 2, int(H * 0.55)), n=20, color=(255, 255, 255, 34))
    ren, mask = rawf("secret_16x9"), rawf("secret_mask_16x9")
    m = mask.split()[3]
    bx = m.getbbox()
    # scale the cat so it fills 88% of the height, feet a little below the frame (behind the ruins)
    k = min(0.88 * H / (bx[3] - bx[1]), 0.8 * W / (bx[2] - bx[0]))
    rc = ren.crop(bx).resize((int((bx[2] - bx[0]) * k), int((bx[3] - bx[1]) * k)), Image.LANCZOS)
    mc = m.crop(bx).resize(rc.size, Image.LANCZOS)
    ox, oy = (W - rc.width) // 2, int(0.16 * H)
    full = Image.new("L", (W, H), 0)
    full.paste(mc, (ox, oy))
    # mint glow round the silhouette
    glow = Image.new("RGBA", (W, H), (*MINT, 0))
    glow.putalpha(full.filter(ImageFilter.MaxFilter(31)).filter(ImageFilter.GaussianBlur(34)).point(lambda v: int(v * 0.85)))
    img.alpha_composite(glow)
    rim = Image.new("RGBA", (W, H), (*MINT, 0))
    rim.putalpha(full.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(1.5)))
    img.alpha_composite(rim)
    sil = Image.new("RGBA", (W, H), (26, 14, 40, 0))
    sil.putalpha(full)
    img.alpha_composite(sil)
    # glowing eyes: the render's yellow eye pixels, lit up
    rgb = rc.convert("RGB")
    eyes = Image.new("L", rc.size, 0)
    ep, rp = eyes.load(), rgb.load()
    for y in range(rc.height):
        for x in range(rc.width):
            r, g, b = rp[x, y]
            if r > 170 and g > 140 and b < 110:
                ep[x, y] = 255
    eyes = eyes.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.MaxFilter(3))
    efull = Image.new("L", (W, H), 0)
    efull.paste(eyes, (ox, oy))
    eglow = Image.new("RGBA", (W, H), (255, 220, 80, 0))
    eglow.putalpha(efull.filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(18)))
    img.alpha_composite(eglow)
    eye = Image.new("RGBA", (W, H), (255, 246, 170, 0))
    eye.putalpha(efull)
    img.alpha_composite(eye)
    # a big glowing "?" on the body
    body_c = (int(ox + rc.width * QX), int(oy + rc.height * QY))
    q = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    title(q, "?", LOGO, 330, body_c, top=MINT, bottom=(70, 210, 170), outline=(20, 70, 60), stroke=22, shadow=False)
    qg = Image.new("RGBA", (W, H), (*MINT, 0))
    qg.putalpha(q.split()[3].filter(ImageFilter.MaxFilter(25)).filter(ImageFilter.GaussianBlur(30)).point(lambda v: int(v * 0.8)))
    img.alpha_composite(qg)
    img.alpha_composite(q)
    ruins(img)
    sparkles(img, [(0.08, 0.3, 0.26, 0.6), (0.74, 0.3, 0.92, 0.6)], 10, 3, 12, 28, color=(220, 255, 240, 235))
    bangs(img, int(0.75 * W), int(0.42 * H), size=150, tilt=-10)
    title(img, "SECRET CAT!", LOGO, 186, (0.5, 0.11), top=(170, 255, 225), bottom=(90, 228, 186),
          outline=(28, 10, 46), stroke=24, tilt=-3)
    name_logo(img, (0.1, 0.78), 96)
    return save(img, "10-secret-cat")


if __name__ == "__main__":
    import sys
    want = sys.argv[1:]
    for f in (ad_carry, ad_legend, ad_jade, ad_secret):
        if not want or f.__name__[3:] in want:
            f()
