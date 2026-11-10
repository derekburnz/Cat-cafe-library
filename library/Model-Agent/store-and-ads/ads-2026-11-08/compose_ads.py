"""Ad set 2026-11-08 (#2422), slot 7: set 3 K's layout over render_ads.py's rainbow Wisp.
"1 IN 5,000+": every area's wild odds give Mythical 1.2% and RainbowChanceNet is 1.5%, so a net stray is a rainbow
Mythical about 1 time in 5,556."""

import os

os.environ.setdefault("STORE_OUT", os.path.join(os.path.dirname(os.path.abspath(__file__)), "out"))
_src4 = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "compose4.py")).read()
exec(_src4.split("def thumb_catchp")[0])


def thumb_myth():
    img = radial((W, H), hexc("B07CFF"), hexc("3A148C"), center=(0.66, 0.55), reach=0.8)
    p = pts("myth_16x9")
    rays(img, (0.66, 0.6), n=24, color=(255, 255, 255, 30))
    mask = raw("myth_mask_16x9").split()[3]
    glow = Image.new("RGBA", (W, H), (255, 255, 255, 0))
    glow.putalpha(mask.filter(ImageFilter.MaxFilter(31)).filter(ImageFilter.GaussianBlur(40)).point(lambda v: int(v * 0.9)))
    img.alpha_composite(glow)
    rim = rainbow_fill((W, H), mask.getbbox())
    rim.putalpha(mask.filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(1.5)))
    img.alpha_composite(rim)
    img.alpha_composite(raw("myth_16x9"))
    rainbow_sparkles(img, [(0.5, 0.3, 0.56, 0.9), (0.84, 0.3, 0.9, 0.9), (0.56, 0.2, 0.84, 0.3)], 18, 11, 10, 30)
    hx, hy = p["head_top"]
    bangs(img, hx + 230, hy + 20, tilt=-10)
    rainbow_title(img, "1 IN 5,000+", 176, (0.28, 0.2), tilt=4)
    title(img, "RAINBOW", LOGO, 118, (0.28, 0.4), top=(255, 255, 255), bottom=(236, 222, 255),
          outline=(58, 16, 104), tilt=4)
    title(img, "MYTHICAL!", LOGO, 118, (0.28, 0.54), top=(255, 246, 110), bottom=(255, 64, 140),
          outline=(64, 14, 70), stroke=18, tilt=4)
    name_logo(img, (0.125, 0.82), 104)
    return save(img, "Ad_07_RainbowMythical")




FRED_BOLD = os.path.join(HERE, "..", "fonts", "Fredoka-Bold.ttf")


def _pill(im, s, xy, cap=42, fill=(255, 255, 255), bg=(255, 94, 126), outline=(60, 30, 20)):
    """Monetization-Agent's ad label (ads-2026-11-08/compose_new_ads.py pill), Fredoka Bold."""
    f = None
    for sz in range(8, 300):
        f = ImageFont.truetype(FRED_BOLD, sz)
        b = f.getbbox("H")
        if b[3] - b[1] >= cap:
            break
    bb = f.getbbox(s)
    w, h = bb[2] - bb[0], cap
    x, y = xy
    pad = int(cap * 0.6)
    box = (x, y, x + w + 2 * pad, y + h + 2 * pad)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((box[0] + 4, box[1] + 8, box[2] + 4, box[3] + 8), radius=(h + 2 * pad) // 2, fill=(40, 20, 10, 90))
    d.rounded_rectangle(box, radius=(h + 2 * pad) // 2, fill=bg, outline=outline, width=7)
    d.text((x + pad - bb[0], y + pad - f.getbbox("H")[1]), s, font=f, fill=fill)
    return box


def _arrow(im, p0, p1, color=(255, 255, 255), outline=(60, 30, 20), w=16):
    import math as _m
    d = ImageDraw.Draw(im)
    ang = _m.atan2(p1[1] - p0[1], p1[0] - p0[0])
    L = 46
    head = [p1, (p1[0] - L * _m.cos(ang - 0.5), p1[1] - L * _m.sin(ang - 0.5)),
            (p1[0] - L * _m.cos(ang + 0.5), p1[1] - L * _m.sin(ang + 0.5))]
    q = (p1[0] - L * 0.7 * _m.cos(ang), p1[1] - L * 0.7 * _m.sin(ang))
    d.line([p0, q], fill=outline, width=w + 12)
    d.polygon(head, fill=outline, outline=outline, width=12)
    d.line([p0, q], fill=color, width=w)
    d.polygon(head, fill=color)


def thumb_orders2():
    """Slot 1: set 2 G's layout (CAT CAFE and the tagline on the right), the waiter now holding the tray in its paw,
    and Monetization-Agent's two labels."""
    img = raw("orders2_16x9")
    img.alpha_composite(radial((W, H), (255, 200, 140, 0), (120, 60, 30, 64), center=(0.5, 0.55), reach=0.8))
    p = pts("orders2_16x9")
    x0, y0, x1, y1 = title(img, "CAT CAFE", LOGO, 140, (0.8, 0.5))
    title(img, "CATCH A", LOGO, 90, ((x0 + x1) // 2, y0 + 45), anchor="mb", top=(255, 246, 110), bottom=(255, 196, 60))
    title(img, "Your cats take the orders!", SUB, 56, (0.8, 0.64), stroke=8)
    b = _pill(img, "Barista cat makes it", (560, 70), bg=(80, 180, 150))
    _arrow(img, (b[2] + 10, (b[1] + b[3]) // 2), (1350, 150))
    tx, ty = p["tray"]
    b = _pill(img, "Waiter cat brings the cake!", (1060, 890), bg=(255, 140, 60))
    _arrow(img, (b[0] + 40, b[1] - 6), (int(tx) + 70, int(ty) + 30))
    return save(img, "Ad_01_CatsAtWork")


def thumb_decor():
    """Slot 5: one decorated cafe room (render_ads.py decor) with the title on the plain wall above it."""
    img = raw("decor_16x9")
    img.alpha_composite(radial((W, H), (255, 200, 140, 0), (120, 60, 30, 60), center=(0.5, 0.6), reach=0.85))
    title(img, "DECORATE YOUR CAFE!", LOGO, 128, (0.5, 0.1), top=(255, 236, 120), bottom=(255, 120, 170),
          outline=(90, 30, 60), stroke=18)
    title(img, "Make it cozy. Make it yours.", SUB, 60, (0.5, 0.21), stroke=9)
    name_logo(img, (0.9, 0.22), 74)
    return save(img, "Ad_05_DecorateCafe")


def thumb_orders3_raw():
    return save(raw("orders3_16x9"), "Ad_01_CatsAtWork_raw")


def thumb_decor_raw():
    return save(raw("decor_16x9"), "Ad_05_DecorateCafe_raw")


if __name__ == "__main__":
    import sys
    for f in (thumb_myth, thumb_orders2, thumb_decor, thumb_orders3_raw, thumb_decor_raw):
        if len(sys.argv) < 2 or f.__name__ in sys.argv[1:]:
            f()
