"""Backgrounds, titles and badges over the store renders. Writes the finished pictures and a contact sheet."""

import json
import math
import os
import random

from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "raw")
FONTS = os.path.join(HERE, "..", "fonts")
OUT = os.environ.get("STORE_OUT", "/mnt/project-files/Tools-Agent/store-pictures-2026-10-28")
os.makedirs(OUT, exist_ok=True)

LOGO = os.path.join(FONTS, "LuckiestGuy.ttf")
SUB = os.path.join(FONTS, "LilitaOne.ttf")
INK = (74, 44, 28)                    # the logo outline, Theme ink-brown
RARITY = {"Common": "8E97B2", "Rare": "5FA8FF", "Epic": "C07CFF", "Legendary": "FFC94D", "Mythical": "FF5E7E"}


def hexc(h, a=255):
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(len(a)))


def vgrad(size, top, bottom):
    w, h = size
    col = Image.new("RGBA", (1, h))
    for y in range(h):
        col.putpixel((0, y), lerp(top, bottom, y / max(1, h - 1)))
    return col.resize((w, h))


def radial(size, inner, outer, center=(0.5, 0.5), reach=0.75):
    w, h = size
    small = Image.new("RGBA", (w // 4, h // 4))
    cx, cy = center[0] * small.width, center[1] * small.height
    r = reach * math.hypot(small.width, small.height)
    px = small.load()
    for y in range(small.height):
        for x in range(small.width):
            t = min(1.0, math.hypot(x - cx, y - cy) / r)
            px[x, y] = lerp(inner, outer, t * t * (3 - 2 * t))
    return small.resize((w, h), Image.BICUBIC)


def rays(img, center, n=18, color=(255, 255, 255, 46), length=None):
    w, h = img.size
    length = length or math.hypot(w, h)
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    cx, cy = center[0] * w, center[1] * h
    for i in range(n):
        a0 = 2 * math.pi * i / n
        a1 = a0 + math.pi / n
        d.polygon([(cx, cy), (cx + length * math.cos(a0), cy + length * math.sin(a0)),
                   (cx + length * math.cos(a1), cy + length * math.sin(a1))], fill=color)
    img.alpha_composite(layer.filter(ImageFilter.GaussianBlur(2)))


def sparkle(d, x, y, r, color=(255, 255, 255, 255)):
    k = r * 0.22
    d.polygon([(x, y - r), (x + k, y - k), (x + r, y), (x + k, y + k), (x, y + r), (x - k, y + k), (x - r, y),
               (x - k, y - k)], fill=color)


def sparkles(img, boxes, count, seed, rmin, rmax, color=(255, 255, 255, 235)):
    rnd = random.Random(seed)
    d = ImageDraw.Draw(img)
    for _ in range(count):
        x0, y0, x1, y1 = rnd.choice(boxes)
        sparkle(d, rnd.uniform(x0, x1) * img.width, rnd.uniform(y0, y1) * img.height, rnd.uniform(rmin, rmax), color)


def shadow_of(layer, blur, offset, alpha=120):
    a = layer.split()[3].point(lambda v: v * alpha // 255)
    sh = Image.new("RGBA", layer.size, (40, 20, 10, 0))
    sh.putalpha(a)
    sh = sh.filter(ImageFilter.GaussianBlur(blur))
    out = Image.new("RGBA", layer.size, (0, 0, 0, 0))
    out.alpha_composite(sh, (offset[0], offset[1]))
    return out


def paste_over(img, layer, xy):
    """alpha_composite that also takes a layer hanging off an edge."""
    full = Image.new("RGBA", img.size, (0, 0, 0, 0))
    full.paste(layer, (int(xy[0]), int(xy[1])), layer)
    img.alpha_composite(full)


def title(img, text, font_path, size, anchor_xy, anchor="mm", top=(255, 255, 255), bottom=(255, 236, 200),
          outline=INK, stroke=None, tilt=0.0, shadow=True, spacing=0):
    """Chunky game-logo text: gradient fill, thick outline, soft drop shadow."""
    font = ImageFont.truetype(font_path, size)
    stroke = stroke if stroke is not None else max(4, size // 9)
    pad = stroke * 3
    probe = ImageDraw.Draw(img)
    l, t, r, b = probe.multiline_textbbox((0, 0), text, font=font, stroke_width=stroke, align="center",
                                          spacing=spacing)
    l, t, r, b = int(l), int(t), int(math.ceil(r)), int(math.ceil(b))
    w, h = r - l + pad * 2, b - t + pad * 2
    mask_fill = Image.new("L", (w, h), 0)
    mask_out = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mask_out).multiline_text((pad - l, pad - t), text, font=font, fill=255, stroke_width=stroke,
                                            align="center", spacing=spacing)
    ImageDraw.Draw(mask_fill).multiline_text((pad - l, pad - t), text, font=font, fill=255, align="center",
                                             spacing=spacing)
    layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    out_col = Image.new("RGBA", (w, h), (*outline, 255))
    layer.paste(out_col, (0, 0), mask_out)
    grad = vgrad((w, h), (*top, 255), (*bottom, 255))
    layer.paste(grad, (0, 0), mask_fill)
    if tilt:
        layer = layer.rotate(tilt, resample=Image.BICUBIC, expand=True)
    x, y = anchor_xy
    x = int(x * img.width) if isinstance(x, float) else x
    y = int(y * img.height) if isinstance(y, float) else y
    if anchor[0] == "m":
        x -= layer.width // 2
    elif anchor[0] == "r":
        x -= layer.width
    if anchor[1] == "m":
        y -= layer.height // 2
    elif anchor[1] == "b":
        y -= layer.height
    if shadow:
        sh = shadow_of(layer, max(3, size // 28), (0, max(4, size // 14)))
        paste_over(img, sh, (x, y))
    paste_over(img, layer, (x, y))
    return (x, y, x + layer.width, y + layer.height)


def pill(img, text, center, fill, text_fill=(255, 255, 255), size=40, outline=INK, gold=False):
    font = ImageFont.truetype(SUB, size)
    d = ImageDraw.Draw(img)
    l, t, r, b = d.textbbox((0, 0), text, font=font)
    tw, th = r - l, b - t
    w, h = tw + size * 1.1, th + size * 0.75
    cx, cy = center
    box = [cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2]
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.rounded_rectangle([box[0], box[1] + 6, box[2], box[3] + 6], radius=h / 2, fill=(40, 20, 10, 90))
    ld.rounded_rectangle(box, radius=h / 2, fill=(*outline, 255))
    inner = [box[0] + 5, box[1] + 5, box[2] - 5, box[3] - 5]
    if gold:
        g = vgrad((int(inner[2] - inner[0]), int(inner[3] - inner[1])), (255, 242, 160, 255), (255, 176, 20, 255))
        m = Image.new("L", g.size, 0)
        ImageDraw.Draw(m).rounded_rectangle([0, 0, g.width - 1, g.height - 1], radius=g.height / 2, fill=255)
        layer.paste(g, (int(inner[0]), int(inner[1])), m)
    else:
        ld.rounded_rectangle(inner, radius=(h - 10) / 2, fill=fill)
    ld.text((cx - tw / 2 - l, cy - th / 2 - t - 1), text, font=font, fill=text_fill)
    img.alpha_composite(layer)


def key_chip(img, key, label, center, size=58):
    """The in-game catch prompt as a chip: a key cap and the action word (CatchPrompt.luau)."""
    font = ImageFont.truetype(SUB, size)
    d = ImageDraw.Draw(img)
    l, t, r, b = d.textbbox((0, 0), label, font=font)
    tw, th = r - l, b - t
    cap = size * 1.45
    w, h = cap + tw + size * 1.25, cap + size * 0.4
    cx, cy = center
    box = [cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2]
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.rounded_rectangle([box[0], box[1] + 8, box[2], box[3] + 8], radius=h * 0.32, fill=(20, 10, 5, 110))
    ld.rounded_rectangle(box, radius=h * 0.32, fill=(*INK, 240))
    kx0, ky0 = box[0] + size * 0.2, box[1] + size * 0.2
    ld.rounded_rectangle([kx0, ky0, kx0 + cap, ky0 + cap], radius=cap * 0.22, fill=(250, 243, 232, 255))
    kl, kt, kr, kb = ld.textbbox((0, 0), key, font=font)
    ld.text((kx0 + cap / 2 - (kr - kl) / 2 - kl, ky0 + cap / 2 - (kb - kt) / 2 - kt), key, font=font, fill=INK)
    ld.text((kx0 + cap + size * 0.45 - l, cy - th / 2 - t), label, font=font, fill=(255, 255, 255))
    img.alpha_composite(layer)


def swoosh(img, pts, width=26, color=(255, 255, 255, 200)):
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    n = len(pts)
    for i in range(n - 1):
        t = i / (n - 1)
        wdt = max(2, int(width * (0.25 + 0.75 * t)))
        a = int(color[3] * (0.15 + 0.85 * t))
        d.line([pts[i], pts[i + 1]], fill=(*color[:3], a), width=wdt, joint="curve")
    img.alpha_composite(layer.filter(ImageFilter.GaussianBlur(1.5)))


def bezier(p0, p1, p2, steps=40):
    return [((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0],
             (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]) for t in [i / steps for i in range(steps + 1)]]


def raw(name):
    return Image.open(os.path.join(RAW, name + ".png")).convert("RGBA")


def save(img, name, size=None):
    img = img.convert("RGB")
    if size:
        img = img.resize(size, Image.LANCZOS)
    path = os.path.join(OUT, name + ".png")
    img.save(path, optimize=True)
    if os.path.getsize(path) > 2_900_000:          # Roblox wants thumbnails under 3 MB
        os.remove(path)
        path = os.path.join(OUT, name + ".jpg")
        img.save(path, quality=93)
    print("wrote", path, os.path.getsize(path) // 1024, "KB")
    return path


# ---- thumbnails (1920 x 1080) --------------------------------------------------------------------------------

def thumb_peek():
    W, H = 1920, 1080
    img = vgrad((W, H), hexc("3FAEFF"), hexc("BDF1FF"))
    sparkles(img, [(0.02, 0.05, 0.3, 0.6), (0.7, 0.05, 0.98, 0.6), (0.35, 0.02, 0.65, 0.2)], 26, 7, 8, 26)
    img.alpha_composite(raw("peek_16x9"))
    title(img, "CAT CAFE", LOGO, 210, (0.5, 0.13), top=(255, 255, 255), bottom=(255, 228, 170))
    return save(img, "CatCafe_Thumb_A_PeekFriends")


def thumb_gold():
    W, H = 1920, 1080
    img = radial((W, H), hexc("D88BFF"), hexc("5B1FB8"), center=(0.5, 0.3), reach=0.7)
    rays(img, (0.5, 0.28), n=20, color=(255, 236, 170, 40))
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse([W * 0.38, H * 0.02, W * 0.62, H * 0.62], fill=(255, 220, 120, 150))
    img.alpha_composite(glow.filter(ImageFilter.GaussianBlur(70)))
    img.alpha_composite(raw("gold_16x9"))
    sparkles(img, [(0.36, 0.03, 0.43, 0.5), (0.57, 0.03, 0.64, 0.5)], 14, 3, 10, 30, color=(255, 246, 200, 245))
    title(img, "CAT\nCAFE", LOGO, 190, (0.17, 0.3), top=(255, 255, 255), bottom=(255, 228, 170), spacing=-10)
    title(img, "GOLD\nCATS!", LOGO, 170, (0.83, 0.3), top=(255, 246, 170), bottom=(255, 168, 0), outline=(92, 46, 0),
          tilt=-6, spacing=-8)
    return save(img, "CatCafe_Thumb_B_GoldCats")


def thumb_catch():
    W, H = 1920, 1080
    img = raw("catch_16x9")
    swoosh(img, bezier((W * 0.02, H * 0.02), (W * 0.18, H * 0.06), (W * 0.36, H * 0.33)), width=34)
    swoosh(img, bezier((W * 0.0, H * 0.14), (W * 0.15, H * 0.15), (W * 0.31, H * 0.4)), width=18)
    key_chip(img, "E", "CATCH", (int(W * 0.66), int(H * 0.47)), size=62)
    title(img, "CAT CAFE", LOGO, 170, (0.97, 0.05), anchor="rt")
    title(img, "Catch strays!", SUB, 92, (0.965, 0.25), anchor="rt", top=(255, 255, 255), bottom=(255, 236, 200),
          stroke=9)
    return save(img, "CatCafe_Thumb_C_CatchStrays")


def thumb_cafe():
    W, H = 1920, 1080
    img = raw("cafe_16x9")
    warm = Image.new("RGBA", (W, H), (255, 190, 120, 0))
    v = radial((W, H), (255, 200, 140, 0), (120, 60, 30, 70), center=(0.5, 0.55), reach=0.8)
    img.alpha_composite(v)
    title(img, "CAT CAFE", LOGO, 170, (0.5, 0.02), anchor="mt")
    title(img, "Run your own cafe!", SUB, 80, (0.5, 0.185), anchor="mt", stroke=9)
    return save(img, "CatCafe_Thumb_D_CafeCrew")


def thumb_collection():
    W, H = 1920, 1080
    img = vgrad((W, H), hexc("FFB3DE"), hexc("A9B8FF"))
    rays(img, (0.5, 1.05), n=26, color=(255, 255, 255, 34))
    sparkles(img, [(0.03, 0.3, 0.97, 0.55)], 22, 11, 7, 20)
    img.alpha_composite(raw("lineup_16x9"))
    pts = json.load(open(os.path.join(RAW, "lineup_16x9.json")))
    for label, p in pts.items():
        x, y = p["foot"][0] * W, p["foot"][1] * H + 46
        if label == "Gold":
            pill(img, "GOLD", (x, y), None, text_fill=(92, 46, 0), size=42, gold=True)
        else:
            tf = (58, 42, 0) if label == "Legendary" else (255, 255, 255)
            pill(img, label.upper(), (x, y), hexc(RARITY[label]), text_fill=tf, size=38)
    title(img, "CAT CAFE", LOGO, 190, (0.5, 0.12))
    title(img, "Collect them all!", SUB, 88, (0.5, 0.3), stroke=9)
    return save(img, "CatCafe_Thumb_E_Collection")


# ---- icons (512 x 512, drawn at 1024) ------------------------------------------------------------------------

def icon_face():
    S = 1024
    img = radial((S, S), hexc("FFC16B"), hexc("FF5E7E"), center=(0.5, 0.42), reach=0.62)
    rays(img, (0.5, 0.42), n=16, color=(255, 255, 255, 36))
    img.alpha_composite(raw("face_1x1"))
    title(img, "CAT CAFE", LOGO, 168, (0.5, 0.86))
    return save(img, "CatCafe_Icon_A_FaceLogo", (512, 512))


def icon_peek():
    S = 1024
    img = vgrad((S, S), hexc("3FAEFF"), hexc("BDF1FF"))
    sparkles(img, [(0.03, 0.03, 0.3, 0.35), (0.7, 0.03, 0.97, 0.35), (0.35, 0.02, 0.65, 0.12)], 14, 5, 12, 34)
    img.alpha_composite(raw("peek_1x1"))
    return save(img, "CatCafe_Icon_B_PeekFriends", (512, 512))


def icon_gold():
    S = 1024
    img = radial((S, S), hexc("D88BFF"), hexc("4A1699"), center=(0.5, 0.4), reach=0.62)
    rays(img, (0.5, 0.4), n=16, color=(255, 236, 170, 46))
    glow = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse([S * 0.16, S * 0.05, S * 0.84, S * 0.8], fill=(255, 220, 120, 120))
    img.alpha_composite(glow.filter(ImageFilter.GaussianBlur(60)))
    img.alpha_composite(raw("goldface_1x1"))
    sparkles(img, [(0.05, 0.05, 0.25, 0.6), (0.75, 0.05, 0.95, 0.6)], 10, 9, 14, 34, color=(255, 246, 200, 245))
    title(img, "CAT CAFE", LOGO, 168, (0.5, 0.86), top=(255, 246, 170), bottom=(255, 168, 0), outline=(92, 46, 0))
    return save(img, "CatCafe_Icon_C_GoldFace", (512, 512))


def contact_sheet(thumbs, icons):
    sheet = Image.new("RGB", (1920, 3 * 540 + 40 + 480), (245, 238, 228))
    for i, p in enumerate(thumbs):
        im = Image.open(p).convert("RGB").resize((960, 540))
        sheet.paste(im, ((i % 2) * 960, (i // 2) * 540))
    for i, p in enumerate(icons):
        im = Image.open(p).convert("RGB").resize((440, 440))
        sheet.paste(im, (1000 + (i % 2) * 460 if i < 2 else 1000, 1080 + 560 + (0 if i < 2 else 0)) if False else
                    (960 + 30 + (i % 2) * 460, 1080 + 20 + (i // 2) * 460) if i < 2 else (960 + 30, 1080 + 20 + 460))
    path = os.path.join(OUT, "CatCafe_StorePictures_Sheet.jpg")
    sheet.save(path, quality=88)
    print("wrote", path)


if __name__ == "__main__":
    t = [thumb_peek(), thumb_gold(), thumb_catch(), thumb_cafe(), thumb_collection()]
    i = [icon_face(), icon_peek(), icon_gold()]
    contact_sheet(t, i)
