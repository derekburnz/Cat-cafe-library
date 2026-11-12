"""Update event picture (#3416): headline, hero glow, sparkles and the Mouse Dash card over render.py's raw picture.
python3 compose.py raw.png out.png   (the mask is raw_mask.png beside it)"""
import math
import os
import random
import sys

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.environ.get("EV_FONTS", os.path.join(HERE, "..", "fonts"))
ICONS = "/home/user/Cat-Cafe/assets/cat-cafe/exports/icons"
LUCKY = os.path.join(FONTS, "LuckiestGuy-Regular.ttf")
LILITA = os.path.join(FONTS, "LilitaOne-Regular.ttf")
W, H = 1920, 1080
INK = (48, 22, 70)


def grad_text(text, font, top, bottom, stroke, ink=INK):
    """Text filled with a top-to-bottom gradient inside a thick outline, with a soft drop shadow, on its own layer."""
    d = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    l, t, r, b = d.textbbox((0, 0), text, font=font, stroke_width=stroke)
    w, h = r - l + 60, b - t + 70
    lay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    o = (30 - l, 30 - t)
    sh = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(sh).text((o[0] + 8, o[1] + 14), text, font=font, fill=(20, 8, 40, 190), stroke_width=stroke,
                            stroke_fill=(20, 8, 40, 190))
    lay.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)))
    ImageDraw.Draw(lay).text(o, text, font=font, fill=ink, stroke_width=stroke, stroke_fill=ink)
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).text(o, text, font=font, fill=255)
    g = Image.new("RGBA", (w, h))
    gd = ImageDraw.Draw(g)
    y0, y1 = 30, h - 40
    for y in range(h):
        k = min(1.0, max(0.0, (y - y0) / max(1, y1 - y0)))
        gd.line([(0, y), (w, y)], fill=tuple(int(top[i] + (bottom[i] - top[i]) * k) for i in range(3)) + (255,))
    lay.paste(g, (0, 0), m)
    hl = Image.new("L", (w, h), 0)                       # a light band across the top third of the letters
    ImageDraw.Draw(hl).rectangle([0, y0, w, y0 + (y1 - y0) * 0.36], fill=70)
    lay.paste(Image.new("RGBA", (w, h), (255, 255, 255, 255)), (0, 0), ImageChops.multiply(hl, m))
    return lay


def put(img, lay, cx, cy, tilt=0.0):
    if tilt:
        lay = lay.rotate(tilt, resample=Image.BICUBIC, expand=True)
    img.alpha_composite(lay, (int(cx - lay.width / 2), int(cy - lay.height / 2)))


def sparkle(img, x, y, s, rgb):
    lay = Image.new("RGBA", (s * 2 + 8, s * 2 + 8), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    c = s + 4
    pts = []
    for k in range(8):
        a = math.radians(90 + 45 * k)
        r = s if k % 2 == 0 else s * 0.2
        pts.append((c + r * math.cos(a), c + r * math.sin(a)))
    d.polygon(pts, fill=rgb + (255,))
    glow = lay.filter(ImageFilter.GaussianBlur(s * 0.35))
    img.alpha_composite(glow, (int(x - c), int(y - c)))
    img.alpha_composite(lay, (int(x - c), int(y - c)))


def main(raw, out):
    img = Image.open(raw).convert("RGBA").resize((W, H), Image.LANCZOS)
    mask = Image.open(raw.replace(".png", "_mask.png")).convert("RGBA").resize((W, H), Image.LANCZOS).split()[3]
    hero = img.copy()
    hero.putalpha(mask)
    # stars in the sky and a darker left side for the words
    shade = Image.new("L", (W, H), 0)
    sd = ImageDraw.Draw(shade)
    for x in range(W):
        k = max(0.0, 1 - x / (W * 0.55))
        sd.line([(x, 0), (x, H)], fill=int(150 * k ** 1.3))
    img.paste(Image.new("RGBA", (W, H), (26, 10, 56, 255)), (0, 0), shade)
    # the hero's glow and rim, then the hero back on top
    g = Image.new("RGBA", (W, H), (255, 190, 255, 0))
    g.putalpha(mask.filter(ImageFilter.MaxFilter(31)).filter(ImageFilter.GaussianBlur(40)).point(lambda v: int(v * 0.75)))
    img.alpha_composite(g)
    rim = Image.new("RGBA", (W, H), (255, 255, 255, 0))
    rim.putalpha(mask.filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.GaussianBlur(1.5)))
    img.alpha_composite(rim)
    img.alpha_composite(hero)
    bx = mask.getbbox()
    cx, top = (bx[0] + bx[2]) / 2, bx[1]
    for (dx, dy, s, rgb) in ((-250, 60, 44, (255, 240, 150)), (240, 10, 54, (255, 255, 255)), (-190, 330, 34, (190, 150, 255)),
                             (270, 300, 40, (255, 240, 150)), (-60, -70, 30, (255, 255, 255)), (150, 480, 30, (190, 150, 255)),
                             (-290, 520, 26, (255, 255, 255))):
        sparkle(img, cx + dx, top + dy, s, rgb)

    # the words, left
    put(img, grad_text("NEW UPDATE!", ImageFont.truetype(LUCKY, 150), (255, 248, 130), (255, 168, 40), 20, (74, 30, 10)),
        500, 185, 4)
    put(img, grad_text("CAT TRAITS", ImageFont.truetype(LUCKY, 176), (255, 255, 255), (214, 170, 255), 22), 490, 365, 4)
    put(img, grad_text("AT THE MYSTIC POOL", ImageFont.truetype(LILITA, 76), (255, 255, 255), (255, 226, 250), 12),
        470, 492, 4)

    # the Mouse Dash card, bottom left: the cellar backdrop with a mouse in a hole and the paw coming down
    cw, ch = 520, 330
    card = Image.new("RGBA", (cw + 40, ch + 110), (0, 0, 0, 0))
    cd = ImageDraw.Draw(card)
    cd.rounded_rectangle([0, 0, cw + 39, ch + 109], 36, fill=(48, 22, 70, 255))
    cd.rounded_rectangle([8, 8, cw + 31, ch + 101], 30, fill=(255, 201, 77, 255))
    cd.rounded_rectangle([20, ch + 28, cw + 19, ch + 92], 18, fill=(48, 22, 70, 255))
    back = Image.open(os.path.join(ICONS, "CatCafe_Icon_Arcade_Backdrop.png")).convert("RGBA")
    bw = cw
    bh = int(back.height * bw / back.width)
    back = back.resize((bw, bh), Image.LANCZOS).crop((0, (bh - ch) // 2, bw, (bh - ch) // 2 + ch))
    scr = Image.new("RGBA", (cw, ch), (60, 40, 90, 255))
    scr.alpha_composite(back)

    def icon(n, size, x, y, rot=0):
        im = Image.open(os.path.join(ICONS, f"CatCafe_Icon_Arcade_{n}.png")).convert("RGBA").resize((size, size), Image.LANCZOS)
        if rot:
            im = im.rotate(rot, resample=Image.BICUBIC, expand=True)
        scr.alpha_composite(im, (int(x - im.width / 2), int(y - im.height / 2)))

    icon("Hole", 150, 100, 235)
    icon("Hole", 150, 420, 235)
    icon("Hole", 190, 260, 235)
    icon("Mouse", 200, 260, 190)
    icon("HoleFront", 190, 260, 235)
    icon("GoldMouse", 150, 420, 200)
    icon("HoleFront", 150, 420, 235)
    icon("Paw", 200, 130, 105, -18)
    rm = Image.new("L", (cw, ch), 0)
    ImageDraw.Draw(rm).rounded_rectangle([0, 0, cw - 1, ch - 1], 22, fill=255)
    card.paste(scr, (20, 20), rm)
    t = grad_text("NEW: MOUSE DASH", ImageFont.truetype(LUCKY, 52), (255, 248, 130), (255, 190, 60), 4)
    card.alpha_composite(t, (int((cw + 40 - t.width) / 2), int(ch + 64 - t.height / 2)))
    put(img, card, 380, 805, -4)

    img.convert("RGB").save(out, optimize=True)
    print("wrote", out, os.path.getsize(out))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
