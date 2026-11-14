"""Event poster for the three new worlds update (Sunday 2026-11-15). Run: python3 compose.py  (cut-outs from cuts.sh beside it)"""
import math, os, random, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.environ.get("EV_FONTS", "/mnt/project-files/Model-Agent/store-and-ads/update-2026-11-12/fonts")
LG = os.path.join(FONTS, "LuckiestGuy-Regular.ttf")
INK = (38, 22, 60)

def cut(name):
    im = Image.open(os.path.join(HERE, name + ".png")).convert("RGBA")
    return im.crop(im.getbbox())

def fit(im, h=None, w=None, flip=False):
    k = (h / im.height) if h else (w / im.width)
    im = im.resize((max(1, round(im.width * k)), max(1, round(im.height * k))), Image.LANCZOS)
    return im.transpose(Image.FLIP_LEFT_RIGHT) if flip else im

def rim(im, r, rgb):
    a = im.split()[3]
    pad = r * 2
    big = Image.new("L", (im.width + pad * 2, im.height + pad * 2), 0)
    big.paste(a, (pad, pad))
    grown = big.filter(ImageFilter.MaxFilter(r * 2 + 1)).filter(ImageFilter.GaussianBlur(1.2))
    out = Image.new("RGBA", big.size, rgb + (0,))
    out.putalpha(grown)
    out.alpha_composite(im, (pad, pad))
    return out, pad

def place(img, im, cx, bottom, r=0, rgb=(255, 255, 255), shadow=True, glow=None):
    if glow:
        g = Image.new("RGBA", img.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(g)
        rad = int(max(im.size) * 0.62)
        d.ellipse([cx - rad, bottom - im.height // 2 - rad, cx + rad, bottom - im.height // 2 + rad], fill=glow + (150,))
        img.alpha_composite(g.filter(ImageFilter.GaussianBlur(rad // 3)))
    if shadow:
        s = Image.new("RGBA", img.size, (0, 0, 0, 0))
        ImageDraw.Draw(s).ellipse([cx - im.width * 0.42, bottom - im.height * 0.07, cx + im.width * 0.42, bottom + im.height * 0.05], fill=(20, 10, 40, 110))
        img.alpha_composite(s.filter(ImageFilter.GaussianBlur(10)))
    pad = 0
    if r:
        im, pad = rim(im, r, rgb)
    img.alpha_composite(im, (int(cx - im.width / 2), int(bottom - im.height + pad)))

def gradient(size, top, bot):
    w, h = size
    g = Image.new("RGB", (1, h))
    for y in range(h):
        t = y / (h - 1)
        g.putpixel((0, y), tuple(round(top[i] + (bot[i] - top[i]) * t) for i in range(3)))
    return g.resize((w, h)).convert("RGBA")

def rays(img, centre, rgb, n=16, alpha=46):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    R = 2600
    for i in range(n):
        a0 = 2 * math.pi * i / n
        a1 = a0 + math.pi / n
        d.polygon([centre, (centre[0] + R * math.cos(a0), centre[1] + R * math.sin(a0)), (centre[0] + R * math.cos(a1), centre[1] + R * math.sin(a1))], fill=rgb + (alpha,))
    img.alpha_composite(lay)

def text(img, s, size, cx, cy, fill, stroke=INK, sw=None, tilt=0, shadow=True, grad=None):
    f = ImageFont.truetype(LG, size)
    sw = sw if sw is not None else max(4, size // 9)
    d0 = ImageDraw.Draw(img)
    x0, y0, x1, y1 = d0.textbbox((0, 0), s, font=f, stroke_width=sw)
    w, h = x1 - x0 + 40, y1 - y0 + 60
    lay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    o = (20 - x0, 20 - y0)
    if shadow:
        d.text((o[0], o[1] + max(5, size // 11)), s, font=f, fill=stroke, stroke_width=sw, stroke_fill=stroke)
    d.text(o, s, font=f, fill=fill, stroke_width=sw, stroke_fill=stroke)
    if grad:
        m = Image.new("L", (w, h), 0)
        ImageDraw.Draw(m).text(o, s, font=f, fill=255)
        g = gradient((w, h), grad[0], grad[1])
        lay.paste(g, (0, 0), m)
    if tilt:
        lay = lay.rotate(tilt, expand=True, resample=Image.BICUBIC)
    img.alpha_composite(lay, (int(cx - lay.width / 2), int(cy - lay.height / 2)))

def pill(img, s, size, cx, cy, fill, ink=INK, tilt=0):
    f = ImageFont.truetype(LG, size)
    x0, y0, x1, y1 = ImageDraw.Draw(img).textbbox((0, 0), s, font=f)
    w, h = x1 - x0 + size * 1.3, size * 1.7
    lay = Image.new("RGBA", (int(w) + 24, int(h) + 30), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.rounded_rectangle([6, 14, w + 6, h + 14], radius=h / 2, fill=ink)
    d.rounded_rectangle([6, 4, w + 6, h + 4], radius=h / 2, fill=fill, outline=ink, width=max(4, size // 10))
    d.text((6 + w / 2, 4 + h / 2 + size * 0.06), s, font=f, fill=ink, anchor="mm")
    if tilt:
        lay = lay.rotate(tilt, expand=True, resample=Image.BICUBIC)
    img.alpha_composite(lay, (int(cx - lay.width / 2), int(cy - lay.height / 2)))

def flakes(img, box, rgb, seed, n=60, rmax=9):
    rnd = random.Random(seed)
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    for _ in range(n):
        x, y, r = rnd.uniform(box[0], box[2]), rnd.uniform(box[1], box[3]), rnd.uniform(2, rmax)
        d.ellipse([x - r, y - r, x + r, y + r], fill=rgb + (rnd.randint(120, 230),))
    img.alpha_composite(lay)

WORLDS = [
    dict(name="SNOWY MOUNTAIN", top=(70, 150, 235), bot=(205, 238, 255), ray=(255, 255, 255), ground=(214, 232, 252),
         gate="lm_Snowy_Gate", lm="lm_Camp_Snowy_FusionObservatory", hero="cat_WhiteTiger", pal="cat_Blizzard",
         label=(150, 225, 255), dots=(255, 255, 255), rim=(40, 96, 200), glow=(120, 190, 255)),
    dict(name="WATER PARK", top=(255, 120, 150), bot=(255, 226, 150), ray=(255, 255, 255), ground=(110, 215, 235),
         gate="lm_WaterPark_Gate", lm="lm_Camp_WaterPark_TicketBooth", hero="cat_Coaster", pal="cat_Water",
         label=(255, 225, 90), dots=(255, 255, 255)),
    dict(name="MEDIEVAL CASTLE", top=(88, 52, 160), bot=(240, 160, 110), ray=(255, 220, 140), ground=(200, 170, 120),
         gate="lm_Castle_Gate", lm="lm_Camp_Castle_DragonKeep", hero="cat_DragonKnight", pal="cat_Queen",
         label=(255, 190, 90), dots=(255, 230, 150)),
]

def panel(w, h, W_, seed, big=False):
    """One world's picture, w x h, drawn upright (the poster shears the panel edges, not the art)."""
    img = gradient((w, h), W_["top"], W_["bot"])
    rays(img, (w // 2, int(h * 0.60)), W_["ray"], alpha=38)
    flakes(img, (0, 0, w, int(h * 0.7)), W_["dots"], seed, n=46)
    gy = int(h * 0.80)
    g = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(g).ellipse([-w * 0.3, gy - h * 0.06, w * 1.3, h * 1.5], fill=W_["ground"] + (255,))
    img.alpha_composite(g)
    place(img, fit(cut(W_["gate"]), w=int(min(w * 0.92, h * 1.25))), w // 2, int(h * (0.74 if big else 0.70)), shadow=False)
    lm = cut(W_["lm"])
    place(img, fit(lm, h=int(h * (0.44 if big else 0.34))) if lm.height > lm.width else fit(lm, w=int(min(w * 0.50, h * 0.62))), int(w * (0.20 if big else 0.25)), int(h * 0.80))
    hero = fit(cut(W_["hero"]), h=int(h * (0.62 if big else 0.47)))
    gl = Image.new("RGBA", img.size, (0, 0, 0, 0))
    rad = int(hero.height * 0.62)
    cy = int(h * 0.955) - hero.height // 2
    ImageDraw.Draw(gl).ellipse([w // 2 - rad, cy - rad, w // 2 + rad, cy + rad], fill=W_.get("glow", (255, 255, 255)) + (130,))
    img.alpha_composite(gl.filter(ImageFilter.GaussianBlur(rad // 3)))
    place(img, fit(cut(W_["pal"]), h=int(h * (0.42 if big else 0.31)), flip=True), int(w * (0.80 if big else 0.79)), int(h * (0.86 if big else 0.80)), r=5, rgb=W_.get("rim", (255, 255, 255)))
    place(img, hero, int(w * 0.50), int(h * 0.955), r=9, rgb=W_.get("rim", (255, 255, 255)))
    return img

def poster(W, H, square=False):
    img = Image.new("RGBA", (W, H), INK + (255,))
    head = int(H * (0.20 if not square else 0.17))
    if square:
        # one world over two: the first across the top, the others side by side
        ph = (H - head) // 2
        cells = [(0, head, W, ph), (0, head + ph, W // 2, H - head - ph), (W // 2, head + ph, W - W // 2, H - head - ph)]
        for i, (x, y, w, h) in enumerate(cells):
            p = panel(w, h, WORLDS[i], 11 + i, big=True)
            img.alpha_composite(p, (x, y))
            text(img, WORLDS[i]["name"], int(h * (0.115 if i else 0.13)) if w < W else int(h * 0.14), x + w // 2, y + int(h * 0.10), WORLDS[i]["label"], sw=None)
        d = ImageDraw.Draw(img)
        d.line([(0, head + ph), (W, head + ph)], fill=INK, width=12)
        d.line([(W // 2, head + ph), (W // 2, H)], fill=INK, width=12)
    else:
        slant = int(W * 0.045)
        pw = W / 3
        for i, W_ in enumerate(WORLDS):
            x0 = int(i * pw - slant) if i else 0
            x1 = int((i + 1) * pw + slant) if i < 2 else W
            p = panel(x1 - x0, H - head, W_, 11 + i)
            m = Image.new("L", (W, H), 0)
            l0 = (i * pw + slant / 2, i * pw - slant / 2) if i else (-10, -10)
            r0 = ((i + 1) * pw + slant / 2, (i + 1) * pw - slant / 2) if i < 2 else (W + 10, W + 10)
            ImageDraw.Draw(m).polygon([(l0[0], head), (r0[0], head), (r0[1], H), (l0[1], H)], fill=255)
            lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            lay.alpha_composite(p, (x0, head))
            img.paste(lay, (0, 0), m)
        d = ImageDraw.Draw(img)
        for i in (1, 2):
            d.line([(i * pw + slant / 2, head), (i * pw - slant / 2, H)], fill=INK, width=14)
        for i, W_ in enumerate(WORLDS):
            text(img, W_["name"], int(H * 0.062), int((i + 0.5) * pw + slant * 0.25), head + int(H * 0.075), W_["label"])
    # header band
    band = gradient((W, head), (60, 30, 110), (120, 60, 170))
    rays(band, (W // 2, head * 2), (255, 255, 255), n=22, alpha=22)
    img.alpha_composite(band, (0, 0))
    ImageDraw.Draw(img).line([(0, head), (W, head)], fill=INK, width=14)
    hs = int(head * 0.74) if not square else int(W * 0.125)
    text(img, "3 NEW WORLDS!", hs, int(W * (0.40 if not square else 0.5)), int(head * (0.52 if not square else 0.40)), (255, 221, 70), sw=max(8, hs // 8), grad=((255, 244, 150), (255, 170, 40)), tilt=0 if square else 1.5)
    if square:
        pill(img, "SUN 3 PM ET", int(W * 0.040), W // 2, int(head * 0.83), (255, 255, 255))
    else:
        pill(img, "SUN 3 PM ET", int(H * 0.058), int(W * 0.865), int(head * 0.52), (255, 255, 255), tilt=-4)
    return img.convert("RGB")

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "out")
    os.makedirs(out, exist_ok=True)
    a = poster(1920, 1080)
    a.save(os.path.join(out, "CatCafe_Event_3NewWorlds_1920x1080.png"), optimize=True)
    a.resize((768, 432), Image.LANCZOS).save(os.path.join(out, "check_768x432.png"))
    a.resize((300, 169), Image.LANCZOS).save(os.path.join(out, "check_300w.png"))
    poster(1200, 1200, square=True).save(os.path.join(out, "CatCafe_Event_3NewWorlds_1200x1200.png"), optimize=True)
