"""Set 3 (2026-11-02): Research-Agent's thumbnail study formula over render_store3.py's renders.

One big hero mid-action, one big hook in the top third (a real rarity, odds or income), cool flat backgrounds,
"CAT CAFE" only on image 1. Every image is checked at 200 px wide (sheet3.png) before it goes anywhere.
"""

import json
import os

os.environ.setdefault("STORE_OUT", "/mnt/project-files/Tools-Agent/store-pictures-2026-11-02-set3")
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "compose2.py")).read()
exec(_src.split("def thumb_rainbow")[0])

W, H = 1920, 1080


def pts(name):
    with open(os.path.join(RAW, name + ".json")) as fh:
        return {k: (v[0] * W, v[1] * H) for k, v in json.load(fh).items()}


def hero_glow(img, mask_name, rim_rgb, glow_alpha=0.85):
    """A white glow round the hero and a thin rim in the rarity colour, under the render."""
    mask = raw(mask_name).split()[3]
    glow = Image.new("RGBA", img.size, (255, 255, 255, 0))
    glow.putalpha(mask.filter(ImageFilter.MaxFilter(25)).filter(ImageFilter.GaussianBlur(30))
                  .point(lambda v: int(v * glow_alpha)))
    img.alpha_composite(glow)
    rim = Image.new("RGBA", img.size, (*rim_rgb, 0))
    rim.putalpha(mask.filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.GaussianBlur(1.5)))
    img.alpha_composite(rim)


def bangs(img, x, y, size=120, tilt=-12):
    """Red "!!" next to the action, the trending games' alarm mark."""
    title(img, "!!", LOGO, size, (int(x), int(y)), top=(255, 96, 96), bottom=(214, 24, 48), outline=(70, 10, 20),
          tilt=tilt)


def thumb_catch3():
    img = vgrad((W, H), hexc("2E9BFF"), hexc("BFEBFF"))
    p = pts("catch3_16x9")
    cx = (p["cat_lo"][0] + p["cat_hi"][0]) / 2
    rays(img, (cx / W, 0.55), n=22, color=(255, 255, 255, 36))
    for x, y, w in ((0.08, 0.86, 380), (0.93, 0.9, 340), (0.62, 0.78, 260)):
        cloud(img, x * W, y * H, w, alpha=200)
    hero_glow(img, "catch3_mask_16x9", hexc("FF5E7E")[:3])
    # the swing: two white arcs trailing the net's rim
    bx, by = p["bag"]
    for k, (off, wd, a) in enumerate(((0, 30, 170), (70, 20, 120))):
        arc = bezier((bx + 360 + off, by - 300 - off * 0.4), (bx + 330 + off, by + 40 + off * 0.2),
                     (bx + 40 + off * 0.3, by + 190 + off * 0.6), steps=30)
        swoosh(img, arc, width=wd, color=(255, 255, 255, a))
    img.alpha_composite(raw("catch3_16x9"))
    sparkles(img, [(0.18, 0.3, 0.3, 0.9), (0.46, 0.55, 0.56, 0.95)], 12, 7, 10, 26, color=(255, 230, 240, 245))
    hx, hy = p["head_top"]
    bangs(img, hx - 250, hy + 40, tilt=10)
    title(img, "MYTHICAL!", LOGO, 186, (0.27, 0.16), top=(255, 246, 110), bottom=(255, 64, 140),
          outline=(64, 14, 70), stroke=24, tilt=4)
    title(img, "CAT\nCAFE", LOGO, 150, (0.82, 0.6), top=(255, 255, 255), bottom=(255, 228, 170), spacing=-8)
    return save(img, "CatCafe_Thumb_J_MythicalCatch")


def rainbow_title(img, text, size, anchor_xy, outline=(58, 16, 104), stroke=None, tilt=0.0):
    """Chunky text filled with the six coat hues left to right, thick dark outline, soft shadow."""
    font = ImageFont.truetype(LOGO, size)
    stroke = stroke if stroke is not None else max(4, size // 8)
    pad = stroke * 3
    l, t, r, b = ImageDraw.Draw(img).textbbox((0, 0), text, font=font, stroke_width=stroke)
    w, h = int(r - l) + pad * 2, int(b - t) + pad * 2
    m_out, m_fill = Image.new("L", (w, h), 0), Image.new("L", (w, h), 0)
    ImageDraw.Draw(m_out).text((pad - l, pad - t), text, font=font, fill=255, stroke_width=stroke)
    ImageDraw.Draw(m_fill).text((pad - l, pad - t), text, font=font, fill=255)
    grad = Image.new("RGBA", (w, h))
    gd = ImageDraw.Draw(grad)
    x0, x1 = pad, w - pad
    for x in range(w):
        tt = min(max((x - x0) / max(1, x1 - x0), 0.0), 0.999) * (len(HUES) - 1)
        i = int(tt)
        c = lerp(HUES[i], HUES[i + 1], tt - i)
        gd.line([(x, 0), (x, h)], fill=(*c, 255))
    hl = vgrad((w, h), (255, 255, 255, 110), (255, 255, 255, 0))          # a glossy top half
    hl_mask = m_fill.point(lambda v: v).crop((0, 0, w, h))
    layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    layer.paste(Image.new("RGBA", (w, h), (*outline, 255)), (0, 0), m_out)
    layer.paste(grad, (0, 0), m_fill)
    gloss = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    gloss.paste(hl, (0, 0), hl_mask)
    gloss = gloss.crop((0, 0, w, h // 2)).resize((w, h // 2))
    layer.alpha_composite(gloss, (0, 0))
    if tilt:
        layer = layer.rotate(tilt, resample=Image.BICUBIC, expand=True)
    x, y = anchor_xy
    x = int(x * img.width) - layer.width // 2
    y = int(y * img.height) - layer.height // 2
    paste_over(img, shadow_of(layer, max(3, size // 28), (0, max(4, size // 14))), (x, y))
    paste_over(img, layer, (x, y))


def thumb_rainbow3():
    img = radial((W, H), hexc("B07CFF"), hexc("3A148C"), center=(0.66, 0.55), reach=0.8)
    p = pts("rainbow3_16x9")
    rays(img, (0.66, 0.6), n=24, color=(255, 255, 255, 30))
    mask = raw("rainbow3_mask_16x9").split()[3]
    glow = Image.new("RGBA", (W, H), (255, 255, 255, 0))
    glow.putalpha(mask.filter(ImageFilter.MaxFilter(31)).filter(ImageFilter.GaussianBlur(40)).point(lambda v: int(v * 0.9)))
    img.alpha_composite(glow)
    rim = rainbow_fill((W, H), mask.getbbox())
    rim.putalpha(mask.filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(1.5)))
    img.alpha_composite(rim)
    img.alpha_composite(raw("rainbow3_16x9"))
    rainbow_sparkles(img, [(0.5, 0.3, 0.56, 0.9), (0.84, 0.3, 0.9, 0.9), (0.56, 0.2, 0.84, 0.32)], 18, 11, 10, 30)
    hx, hy = p["head_top"]
    bangs(img, hx + 230, hy + 20, tilt=-10)
    rainbow_title(img, "1 IN 200", 210, (0.27, 0.2), tilt=4)
    title(img, "RAINBOW CAT", LOGO, 120, (0.27, 0.4), top=(255, 255, 255), bottom=(236, 222, 255),
          outline=(58, 16, 104), tilt=4)
    return save(img, "CatCafe_Thumb_K_RainbowOdds")


def speed_lines(img, x0, y0, x1, y1, n=6, seed=3, color=(255, 255, 255, 150)):
    """Short horizontal streaks trailing behind a hurrying hero (left of it)."""
    rnd = random.Random(seed)
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    for i in range(n):
        y = y0 + (y1 - y0) * (i + 0.5) / n + rnd.uniform(-12, 12)
        ln = rnd.uniform(0.5, 1.0) * (x1 - x0)
        d.rounded_rectangle([x1 - ln, y - 7, x1, y + 7], radius=7, fill=color)
    img.alpha_composite(layer.filter(ImageFilter.GaussianBlur(1.2)))


def thumb_earner3():
    img = radial((W, H), hexc("FF8FC0"), hexc("C21F6E"), center=(0.45, 0.6), reach=0.8)
    p = pts("earner3_16x9")
    rays(img, (0.45, 0.62), n=22, color=(255, 255, 255, 34))
    hero_glow(img, "earner3_mask_16x9", hexc("FF5E7E")[:3])
    img.alpha_composite(raw("earner3_16x9"))
    sparkles(img, [(0.6, 0.15, 0.9, 0.75)], 12, 5, 10, 26, color=(255, 246, 190, 245))
    title(img, "+$6,075/s", LOGO, 200, (0.34, 0.16), top=(255, 248, 170), bottom=(255, 176, 20),
          outline=(92, 30, 20), stroke=26, tilt=3)
    title(img, "ONE MYTHICAL CAT", LOGO, 84, (0.34, 0.315), top=(255, 255, 255), bottom=(255, 226, 236),
          outline=(92, 16, 52), tilt=3)
    return save(img, "CatCafe_Thumb_L_TopEarner")


def thumb_flyer3():
    img = vgrad((W, H), hexc("2E9BFF"), hexc("CFF4FF"))
    for x, y, w in ((0.1, 0.72, 360), (0.9, 0.82, 320), (0.32, 0.12, 260), (0.86, 0.14, 240)):
        cloud(img, x * W, y * H, w)
    p = pts("flyer3_16x9")
    lo, hi = p["cat_lo"], p["cat_hi"]
    s_ = 0.5
    can = raw("cannon_16x9").resize((int(W * s_), int(H * s_)), Image.LANCZOS)
    mx, my = 640, 860
    ox, oy = int(mx - 0.62 * W * s_), int(my - 0.08 * H * s_)
    img.alpha_composite(can, (ox, oy))
    # the flight: a dotted arc from the mouth up to the cat's tail, getting bigger toward the camera
    bb = raw("flyer3_mask_16x9").split()[3].getbbox()
    tail = (bb[0] + 70, bb[3] - 90)
    path = bezier((mx, my), (mx + 60, tail[1] - 40), tail, steps=18)
    d = ImageDraw.Draw(img)
    for k, (x, y) in enumerate(path[2:-3]):
        r = 6 + k * 0.9
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, 235))
    puff(img, mx, my - 10, 60, seed=3)
    puff(img, mx - 36, my + 18, 40, seed=5, alpha=210)
    hero_glow(img, "flyer3_mask_16x9", hexc("FFC94D")[:3])
    img.alpha_composite(raw("flyer3_16x9"))
    sparkles(img, [(0.74, 0.1, 0.86, 0.6)], 10, 9, 10, 26, color=(255, 246, 200, 245))
    title(img, "BLAST\nOFF!", LOGO, 190, (0.21, 0.3), top=(255, 246, 170), bottom=(255, 150, 40), outline=(92, 46, 0),
          tilt=6, spacing=-8)
    title(img, "CAT CANNON", LOGO, 92, (0.21, 0.56), top=(255, 255, 255), bottom=(222, 240, 255),
          outline=(20, 50, 100), tilt=6)
    return save(img, "CatCafe_Thumb_M_CannonFlight")


def sheet(names, out):
    """Every set 3 image at 200 px wide (the phone size), the way Research-Agent's sheet 8 checks them."""
    tiles = [Image.open(os.path.join(OUT, n + ".png")).convert("RGB").resize((200, 113), Image.LANCZOS) for n in names]
    s = Image.new("RGB", (220 * len(tiles) + 20, 153), (30, 30, 36))
    for i, t in enumerate(tiles):
        s.paste(t, (20 + 220 * i, 20))
    s.save(out)


if __name__ == "__main__":
    import sys
    done = []
    for f in (thumb_catch3, thumb_rainbow3, thumb_earner3, thumb_flyer3):
        if len(sys.argv) < 2 or f.__name__ in sys.argv[1:]:
            f()
    names = [n[:-4] for n in sorted(os.listdir(OUT)) if n.startswith("CatCafe_Thumb_") and n.endswith(".png")]
    sheet(names, os.path.join(HERE, "test_out", "sheet3.png"))
