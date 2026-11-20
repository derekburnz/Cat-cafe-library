import os, sys, random
from PIL import Image, ImageDraw, ImageFilter, ImageFont
S = os.path.dirname(os.path.abspath(__file__)); OUT = sys.argv[1]
FD = "/home/user/Cat-cafe-library/library/Model-Agent/store-and-ads/update-2026-11-12/fonts/"
lg = lambda s: ImageFont.truetype(FD + "LuckiestGuy-Regular.ttf", int(s))
CATS = [("PeppermintSwirl", 6), ("Nutcracker", 12), ("NorthernLights", 18), ("SilentNight", 24)]
SECRET = (126, 230, 255)    # the Secret starlight rim
os.makedirs(OUT, exist_ok=True)

def cut(n):
    c = Image.open(os.path.join(S, f"c_{n}.png")).convert("RGBA")
    return c.crop(c.getbbox())

def square(c, size, pad=0.06):
    k = size * (1 - 2 * pad) / max(c.size)
    c = c.resize((max(1, int(c.width * k)), max(1, int(c.height * k))), Image.LANCZOS)
    out = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    out.alpha_composite(c, ((size - c.width) // 2, (size - c.height) // 2))
    return out

def outline(im, px, col):
    a = im.getchannel("A").point(lambda v: 255 if v > 60 else 0).filter(ImageFilter.MaxFilter(px * 2 + 1))
    o = Image.new("RGBA", im.size, (0, 0, 0, 0)); o.paste(Image.new("RGBA", im.size, col), (0, 0), a)
    o.alpha_composite(im); return o

def dark(im, px):
    a = im.getchannel("A").point(lambda v: 255 if v > 90 else 0)
    W, H = im.size
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    glow = a.filter(ImageFilter.MaxFilter(px * 2 + 1)).filter(ImageFilter.GaussianBlur(px))
    out.paste(Image.new("RGBA", (W, H), SECRET + (255,)), (0, 0), glow)
    out.paste(Image.new("RGBA", (W, H), SECRET + (255,)), (0, 0), a.filter(ImageFilter.MaxFilter(px + 1 | 1)))
    out.paste(Image.new("RGBA", (W, H), (16, 18, 34, 255)), (0, 0), a)
    d = ImageDraw.Draw(out); f = lg(H * 0.3)
    bb = d.textbbox((0, 0), "?", font=f)
    d.text(((W - bb[2] - bb[0]) / 2, H * 0.36 - (bb[3] + bb[1]) / 2), "?", font=f, fill=SECRET, stroke_width=max(2, H // 120), stroke_fill=(16, 18, 34))
    return out

for n, door in CATS:
    ic = outline(square(cut(n), 512), 6, (40, 32, 48, 255))
    ic.save(os.path.join(OUT, f"CatCafe_Icon_Cat_{n}.png"))
    dark(square(cut(n), 512, 0.1), 7).save(os.path.join(OUT, f"CatCafe_Icon_Cat_{n}_Dark.png"))

def bg(W, H):
    im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im)
    for y in range(H):
        t = y / H; d.line((0, y, W, y), fill=(int(16 + 22 * t), int(22 + 36 * t), int(58 + 50 * t)))
    g = Image.new("L", (W, H), 0); ImageDraw.Draw(g).ellipse((W * 0.05, H * 0.3, W * 0.95, H * 1.1), fill=130)
    im.paste(Image.new("RGB", (W, H), (110, 160, 255)), (0, 0), g.filter(ImageFilter.GaussianBlur(H * 0.12)))
    rnd = random.Random(11)
    for n, rmin, rmax, blur, a in ((260, 2, 5, 2, 150), (90, 4, 9, 0, 230)):
        sl = Image.new("L", (W, H), 0); sd = ImageDraw.Draw(sl)
        for _ in range(int(n * W * H / (1920 * 1080))):
            x, y, r = rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(rmin, rmax) * W / 1920
            sd.ellipse((x - r, y - r, x + r, y + r), fill=a)
        if blur: sl = sl.filter(ImageFilter.GaussianBlur(blur))
        im.paste(Image.new("RGB", (W, H), (255, 255, 255)), (0, 0), sl)
    return im.convert("RGBA")

def door_badge(d, cx, cy, n, s):
    w, h = s * 1.8, s * 0.62
    d.rounded_rectangle((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), radius=h * 0.3, fill=(255, 201, 77), outline=(140, 40, 40), width=max(3, int(s * 0.05)))
    f = lg(h * 0.62); t = f"DOOR {n}"
    bb = d.textbbox((0, 0), t, font=f)
    d.text((cx - (bb[2] + bb[0]) / 2, cy - (bb[3] + bb[1]) / 2), t, font=f, fill=(94, 70, 52))

def teaser(W, H, name):
    im = bg(W, H); d = ImageDraw.Draw(im)
    f = lg(H * 0.105); t = "ADVENT CALENDAR"
    bb = d.textbbox((0, 0), t, font=f)
    d.text(((W - bb[2] - bb[0]) / 2, H * 0.06), t, font=f, fill=(255, 248, 232), stroke_width=int(H * 0.009), stroke_fill=(150, 30, 40))
    f2 = lg(H * 0.05); t2 = "4 SECRET CHRISTMAS CATS"
    bb = d.textbbox((0, 0), t2, font=f2)
    d.text(((W - bb[2] - bb[0]) / 2, H * 0.2), t2, font=f2, fill=SECRET, stroke_width=int(H * 0.005), stroke_fill=(16, 18, 34))
    cols = 4 if W > H else 2
    rows = 1 if W > H else 2
    cw = W / cols; ch = (H * 0.68) / rows
    sz = int(min(cw, ch) * 0.82)
    for i, (n, door) in enumerate(CATS):
        cx = cw * (i % cols + 0.5); cy = H * 0.3 + ch * (i // cols) + ch * 0.45
        sh = dark(square(cut(n), sz, 0.1), max(5, sz // 70))
        im.alpha_composite(sh, (int(cx - sz / 2), int(cy - sz / 2)))
        door_badge(d, cx, cy + sz * 0.46, door, sz * 0.32)
    im.convert("RGB").save(os.path.join(OUT, name))

teaser(1920, 1080, "Teaser_AdventCats_1920x1080.png")
teaser(1200, 1200, "Teaser_AdventCats_1200x1200.png")
