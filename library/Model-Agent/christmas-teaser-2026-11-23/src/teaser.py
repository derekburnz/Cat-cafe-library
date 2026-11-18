"""Christmas cats dark-shape teaser (Mon Nov 23 group post): the eight Snowglobe Village cats as dark shapes with a
question mark each and a rim in their rarity colour, on the Christmas banner's snowy night. python3 teaser.py out_dir"""
import math
import os
import random
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FD = "/home/user/Cat-cafe-library/library/Model-Agent/store-and-ads/update-2026-11-12/fonts/"
lg = lambda s: ImageFont.truetype(FD + "LuckiestGuy-Regular.ttf", int(s))
lo = lambda s: ImageFont.truetype(FD + "LilitaOne-Regular.ttf", int(s))
RED, CREAM, GOLD = (214, 48, 58), (255, 248, 232), (255, 210, 90)
RARITY = {"Common": (190, 196, 214), "Rare": (95, 168, 255), "Epic": (192, 124, 255), "Legendary": (255, 201, 77),
          "Mythical": (255, 94, 126)}
CATS = [("Gingerbread", "Common"), ("Snowball", "Common"), ("CandyCane", "Rare"), ("Tinsel", "Rare"),
        ("Jingle", "Rare"), ("Mistletoe", "Epic"), ("SugarPlum", "Legendary"), ("StarTopper", "Mythical")]


def bg(W, H):
    im = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(im)
    for y in range(H):
        t = y / H
        d.line((0, y, W, y), fill=(int(18 + 26 * t), int(30 + 44 * t), int(72 + 56 * t)))
    g = Image.new("L", (W, H), 0)
    ImageDraw.Draw(g).ellipse((W * 0.1, H * 0.35, W * 0.9, H * 1.05), fill=150)
    im.paste(Image.new("RGB", (W, H), (120, 170, 255)), (0, 0), g.filter(ImageFilter.GaussianBlur(H * 0.12)))
    rnd = random.Random(7)
    for n, rmin, rmax, blur, a in ((260, 2, 5, 2, 150), (90, 4, 9, 0, 230)):
        sl = Image.new("L", (W, H), 0)
        sd = ImageDraw.Draw(sl)
        for _ in range(int(n * W * H / (1920 * 1080))):
            x, y, r = rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(rmin, rmax) * W / 1920
            sd.ellipse((x - r, y - r, x + r, y + r), fill=a)
        if blur:
            sl = sl.filter(ImageFilter.GaussianBlur(blur))
        im.paste(Image.new("RGB", (W, H), (255, 255, 255)), (0, 0), sl)
    return im.convert("RGBA")


def shape(name, rarity, h):
    c = Image.open(os.path.join(HERE, f"c_{name}.png")).convert("RGBA")
    c = c.crop(c.getbbox())
    c = c.resize((int(c.width * h / c.height), h), Image.LANCZOS)
    a = c.getchannel("A").point(lambda v: 255 if v > 90 else 0)
    pad = h // 8
    W, H = c.width + 2 * pad, c.height + 2 * pad
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    rim = Image.new("L", (W, H), 0)
    rim.paste(a, (pad, pad))
    glow = rim.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(h // 28))
    out.paste(Image.new("RGBA", (W, H), RARITY[rarity] + (255,)), (0, 0), glow)
    edge = rim.filter(ImageFilter.MaxFilter(7))
    out.paste(Image.new("RGBA", (W, H), RARITY[rarity] + (255,)), (0, 0), edge)
    out.paste(Image.new("RGBA", (W, H), (16, 18, 34, 255)), (0, 0), rim)
    d = ImageDraw.Draw(out)
    f = lg(h * 0.36)
    q = "?"
    bb = d.textbbox((0, 0), q, font=f)
    qx, qy = W / 2 - (bb[2] - bb[0]) / 2 - h * 0.06, H * 0.34 - (bb[3] - bb[1]) / 2
    d.text((qx, qy), q, font=f, fill=CREAM, stroke_width=int(h * 0.02), stroke_fill=RARITY[rarity])
    return out


def centred(d, text, font, y, W, fill, stroke, sfill, shadow=None):
    w = d.textlength(text, font=font)
    if shadow:
        d.text(((W - w) / 2 + font.size * 0.05, y + font.size * 0.07), text, font=font, fill=shadow,
               stroke_width=stroke, stroke_fill=shadow)
    d.text(((W - w) / 2, y), text, font=font, fill=fill, stroke_width=stroke, stroke_fill=sfill)


def make(W, H, path):
    im = bg(W, H)
    wide = W > H
    rows = [CATS[:4], CATS[4:]] if not wide else [CATS[:4], CATS[4:]]
    h = int(H * (0.235 if wide else 0.26))
    top = H * (0.31 if wide else 0.28)
    for r, row in enumerate(rows):
        n = len(row)
        span = W * (0.62 if wide else 0.86)
        for i, (name, rar) in enumerate(row):
            s = shape(name, rar, h)
            cx = W / 2 - span / 2 + span * (i + 0.5) / n + (W * 0.04 if (r == 1 and wide) else 0)
            cy = top + r * h * 1.12
            im.alpha_composite(s, (int(cx - s.width / 2), int(cy - s.height * 0.05)))
    d = ImageDraw.Draw(im)
    ts = W * (0.082 if wide else 0.1)
    T = lg(ts)
    title = "8 NEW CHRISTMAS CATS"
    while d.textlength(title, font=T) > W * 0.86:
        ts *= 0.95
        T = lg(ts)
    centred(d, title, T, H * 0.07, W, CREAM, int(ts * 0.085), RED, shadow=(10, 15, 40))
    sub = lo(ts * 0.42)
    centred(d, "Who is hiding in the snow globe?", sub, H * 0.07 + ts * 1.05, W, (255, 255, 255), int(ts * 0.04),
            (20, 30, 70))
    f = lo(ts * 0.5)
    t = "OPENS DEC 1"
    tw = d.textlength(t, font=f)
    px = f.size * 0.7
    bx, by = (W - tw) / 2, H * (0.885 if wide else 0.9)
    d.rounded_rectangle((bx - px, by - f.size * 0.3, bx + tw + px, by + f.size * 1.25), f.size * 0.75, fill=RED,
                        outline=GOLD, width=max(4, int(W / 380)))
    d.text((bx, by), t, font=f, fill=(255, 255, 255))
    im.convert("RGB").save(path)
    print(path)


if __name__ == "__main__":
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    make(1200, 1200, os.path.join(out, "Teaser_ChristmasCats_1200x1200.png"))
    make(1920, 1080, os.path.join(out, "Teaser_ChristmasCats_1920x1080.png"))
