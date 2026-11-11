"""Set 2 (2026-11-02): titles, glows and effects over render_store2.py's renders."""

import os
import random

os.environ.setdefault("STORE_OUT", "/mnt/project-files/Tools-Agent/store-pictures-2026-11-02")
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "compose.py")).read()
exec(_src.split("# ---- thumbnails")[0])

HUES = [(255, 72, 88), (255, 150, 48), (255, 222, 60), (84, 214, 112), (72, 182, 255), (168, 108, 255)]


def rainbow_fill(size, box, alpha=255):
    """A vertical six-hue gradient over box (x0, y0, x1, y1 in pixels), the coat's bands top to bottom."""
    W, H = size
    img = Image.new("RGBA", size, (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    y0, y1 = box[1], box[3]
    for y in range(H):
        t = min(max((y - y0) / max(1, y1 - y0), 0.0), 1.0) * len(HUES)
        i = int(t) % len(HUES)
        c = lerp(HUES[i], HUES[(i + 1) % len(HUES)], t - int(t))
        d.line([(0, y), (W, y)], fill=(*c, alpha))
    return img


def rainbow_sparkles(img, boxes, count, seed, rmin, rmax):
    rnd = random.Random(seed)
    d = ImageDraw.Draw(img)
    W, H = img.size
    for k in range(count):
        x0, y0, x1, y1 = boxes[k % len(boxes)]
        x, y = rnd.uniform(x0, x1) * W, rnd.uniform(y0, y1) * H
        sparkle(d, x, y, rnd.uniform(rmin, rmax), (*HUES[k % len(HUES)], 240))


def puff(img, cx, cy, r, alpha=235, seed=1, n=7):
    """A cartoon smoke puff: overlapping white circles with a soft shade underneath."""
    rnd = random.Random(seed)
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    shade = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d, ds = ImageDraw.Draw(layer), ImageDraw.Draw(shade)
    for _ in range(n):
        a = rnd.uniform(0, 6.283)
        rr = r * rnd.uniform(0.45, 0.75)
        x, y = cx + r * 0.55 * math.cos(a), cy + r * 0.45 * math.sin(a)
        ds.ellipse([x - rr, y - rr + rr * 0.18, x + rr, y + rr + rr * 0.18], fill=(150, 170, 200, int(alpha * 0.5)))
        d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(255, 255, 255, alpha))
    img.alpha_composite(shade.filter(ImageFilter.GaussianBlur(6)))
    img.alpha_composite(layer.filter(ImageFilter.GaussianBlur(1.2)))


def cloud(img, cx, cy, w, alpha=210):
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    for dx, dy, r in ((-0.32, 0.05, 0.22), (-0.08, -0.08, 0.3), (0.2, 0.0, 0.25), (0.38, 0.08, 0.16), (0.0, 0.1, 0.25)):
        d.ellipse([cx + (dx - r) * w, cy + (dy - r * 0.62) * w, cx + (dx + r) * w, cy + (dy + r * 0.62) * w],
                  fill=(255, 255, 255, alpha))
    img.alpha_composite(layer.filter(ImageFilter.GaussianBlur(3)))


def thumb_rainbow():
    W, H = 1920, 1080
    img = radial((W, H), hexc("C792FF"), hexc("3E1592"), center=(0.5, 0.32), reach=0.72)
    rays(img, (0.5, 0.3), n=24, color=(255, 255, 255, 34))
    mask = raw("rainbow_mask_16x9").split()[3]
    box = mask.getbbox()
    # the in-game look: a white glow round the cat and an outline in the band colours
    glow = Image.new("RGBA", (W, H), (255, 255, 255, 0))
    glow.putalpha(mask.filter(ImageFilter.MaxFilter(31)).filter(ImageFilter.GaussianBlur(38)).point(lambda v: int(v * 0.9)))
    img.alpha_composite(glow)
    rim = rainbow_fill((W, H), box)
    rim.putalpha(mask.filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(1.5)))
    img.alpha_composite(rim)
    img.alpha_composite(raw("rainbow_16x9"))
    rainbow_sparkles(img, [(0.36, 0.04, 0.44, 0.55), (0.56, 0.04, 0.64, 0.55)], 18, 4, 10, 30)
    title(img, "CAT\nCAFE", LOGO, 190, (0.17, 0.3), top=(255, 255, 255), bottom=(255, 228, 170), spacing=-10)
    title(img, "RAINBOW\nCATS!", LOGO, 128, (0.81, 0.28), top=(255, 240, 120), bottom=(255, 92, 160),
          outline=(58, 16, 104), tilt=-6, spacing=-8)
    pill(img, "EARN x3 MONEY", (int(W * 0.81), int(H * 0.52)), hexc("FF5E7E"), size=44)
    return save(img, "CatCafe_Thumb_F_RainbowCats")


def thumb_orders():
    W, H = 1920, 1080
    img = raw("orders_16x9")
    v = radial((W, H), (255, 200, 140, 0), (120, 60, 30, 64), center=(0.5, 0.55), reach=0.8)
    img.alpha_composite(v)
    title(img, "CAT CAFE", LOGO, 140, (0.8, 0.5))
    title(img, "Your cats take the orders!", SUB, 56, (0.8, 0.64), stroke=8)
    return save(img, "CatCafe_Thumb_G_CatsServe")


def thumb_cannon(muzzle):
    W, H = 1920, 1080
    img = vgrad((W, H), hexc("3FAEFF"), hexc("CFF4FF"))
    for cx, cy, w in ((0.12, 0.62, 360), (0.9, 0.7, 300), (0.28, 0.2, 260), (0.62, 0.55, 220)):
        cloud(img, cx * W, cy * H, w)
    img.alpha_composite(raw("cannon_16x9"))
    mx, my = muzzle[0] * W, muzzle[1] * H
    # the flight: a dotted arc from the mouth up and out of the frame, sparkles along it
    pts = bezier((mx, my), (mx + W * 0.06, my - H * 0.32), (mx + W * 0.2, -H * 0.06), steps=26)
    d = ImageDraw.Draw(img)
    for k, (x, y) in enumerate(pts[3:]):
        r = 7 + k * 0.5
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, 230))
    sparkles(img, [(min(1, (mx + W * 0.02) / W), 0.0, min(1, (mx + W * 0.24) / W), max(0.05, (my - H * 0.12) / H))],
             12, 9, 10, 26, color=(255, 246, 200, 245))
    puff(img, mx, my - 18, 70, seed=3)
    puff(img, mx - 40, my + 20, 46, seed=5, alpha=210)
    title(img, "BLAST\nOFF!", LOGO, 190, (0.2, 0.22), top=(255, 246, 170), bottom=(255, 150, 40), outline=(92, 46, 0),
          tilt=6, spacing=-8)
    title(img, "CAT CAFE", LOGO, 110, (0.2, 0.445), top=(255, 255, 255), bottom=(255, 228, 170))
    title(img, "Fly the Cat Cannon!", SUB, 60, (0.2, 0.535), stroke=8)
    return save(img, "CatCafe_Thumb_H_CatCannon")


def thumb_lucky():
    W, H = 1920, 1080
    img = radial((W, H), hexc("FFD27A"), hexc("B5521A"), center=(0.5, 0.35), reach=0.75)
    rays(img, (0.5, 0.32), n=22, color=(255, 255, 255, 40))
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse([W * 0.36, H * 0.0, W * 0.64, H * 0.75], fill=(255, 246, 200, 150))
    img.alpha_composite(glow.filter(ImageFilter.GaussianBlur(80)))
    img.alpha_composite(raw("lucky_16x9"))
    sparkles(img, [(0.33, 0.03, 0.4, 0.6), (0.6, 0.03, 0.67, 0.6)], 16, 6, 10, 30, color=(255, 250, 215, 245))
    title(img, "CAT\nCAFE", LOGO, 190, (0.17, 0.3), top=(255, 255, 255), bottom=(255, 228, 170), spacing=-10)
    title(img, "LUCKY\nCAT!", LOGO, 180, (0.83, 0.3), top=(255, 246, 170), bottom=(255, 168, 0), outline=(92, 46, 0),
          tilt=-6, spacing=-8)
    title(img, "More rare cats", SUB, 60, (0.83, 0.57), stroke=8)
    return save(img, "CatCafe_Thumb_I_LuckyCat")


if __name__ == "__main__":
    import sys
    muzzle = (0.62, 0.08)
    if len(sys.argv) > 2:
        muzzle = (float(sys.argv[1]), float(sys.argv[2]))
    for f in (thumb_rainbow, thumb_orders, lambda: thumb_cannon(muzzle), thumb_lucky):
        f()
