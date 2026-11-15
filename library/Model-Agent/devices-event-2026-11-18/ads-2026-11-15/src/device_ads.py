"""Better on Every Device (Wed Nov 18): four 1200x1200 ads (Growth brief, launch pack section 5) and a second event
picture with a TV. Devices are plain drawn shapes: no brand logos, no real controller outline.
Run in this folder: python3 device_ads.py   (writes into the folder above)"""
import math, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(HERE)
R = "/home/user/Cat-Cafe/docs/growth/store-art/"
FD = "/mnt/project-files/Model-Agent/store-and-ads/update-2026-11-12/fonts/"
LG = FD + "LuckiestGuy-Regular.ttf"; LO = FD + "LilitaOne-Regular.ttf"
INK = (58, 36, 28)
park = Image.open(R + "2026-11-02-set3/CatCafe_Thumb_N_PlayerCatch_v2.png").convert("RGB").crop((600, 300, 1900, 1050))
cafe = Image.open(R + "2026-11-02/CatCafe_Thumb_G_CatsServe.png").convert("RGB").crop((0, 60, 1200, 960))
cat = Image.open(os.path.join(HERE, "tabby.png")).convert("RGBA"); cat = cat.crop(cat.getbbox())


def rr(size, rad, fill):
    m = Image.new("RGBA", size, (0, 0, 0, 0))
    ImageDraw.Draw(m).rounded_rectangle((0, 0, size[0] - 1, size[1] - 1), rad, fill=fill)
    return m


def device(screen, w, h, bezel, rad, body=(44, 40, 52)):
    d = rr((w, h), rad, body + (255,))
    s = screen.copy(); sw, sh = w - 2 * bezel, h - 2 * bezel
    k = max(sw / s.width, sh / s.height); s = s.resize((int(s.width * k) + 1, int(s.height * k) + 1), Image.LANCZOS)
    s = s.crop(((s.width - sw) // 2, (s.height - sh) // 2, (s.width - sw) // 2 + sw, (s.height - sh) // 2 + sh))
    m = Image.new("L", (sw, sh), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, sw - 1, sh - 1), max(4, rad - bezel), fill=255)
    d.paste(s, (bezel, bezel), m)
    hl = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(hl).polygon([(bezel, bezel), (int(w * 0.45), bezel), (int(w * 0.2), h - bezel), (bezel, h - bezel)], fill=(255, 255, 255, 26))
    return Image.alpha_composite(d, hl)


def tv(screen, w):
    """A flat TV on a small stand."""
    h = int(w * 0.6); sh = int(w * 0.09)
    out = Image.new("RGBA", (w, h + sh), (0, 0, 0, 0)); d = ImageDraw.Draw(out)
    d.rectangle((w * 0.46, h - 4, w * 0.54, h + sh * 0.6), fill=(60, 54, 70, 255))
    d.rounded_rectangle((w * 0.3, h + sh * 0.5, w * 0.7, h + sh - 1), sh * 0.25, fill=(44, 40, 52, 255))
    out.alpha_composite(device(screen, w, h, max(6, int(w * 0.02)), max(8, int(w * 0.03))))
    return out


def gamepad(w):
    h = int(w * 0.66); S = 4; W, H = w * S, h * S
    g = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(g)
    body = (250, 243, 228); edge = INK + (255,)

    def blob(fill, grow=0):
        d.rounded_rectangle((W * 0.12 - grow, H * 0.12 - grow, W * 0.88 + grow, H * 0.66 + grow), H * 0.22, fill=fill)
        for sx in (0.2, 0.8):
            d.ellipse((W * sx - W * 0.17 - grow, H * 0.3 - grow, W * sx + W * 0.17 + grow, H * 0.98 + grow), fill=fill)
    blob(edge, W * 0.018); blob(body + (255,))
    cx, cy, a, t = W * 0.27, H * 0.38, W * 0.075, W * 0.027
    d.rounded_rectangle((cx - a, cy - t, cx + a, cy + t), t * 0.4, fill=(70, 62, 80, 255))
    d.rounded_rectangle((cx - t, cy - a, cx + t, cy + a), t * 0.4, fill=(70, 62, 80, 255))
    cx, cy, o, r = W * 0.73, H * 0.38, W * 0.062, W * 0.034
    for (dx, dy), col in zip(((0, -1), (1, 0), (0, 1), (-1, 0)), ((143, 211, 193), (255, 107, 129), (242, 193, 78), (95, 168, 255))):
        d.ellipse((cx + dx * o - r, cy + dy * o - r, cx + dx * o + r, cy + dy * o + r), fill=col + (255,), outline=edge, width=int(W * 0.006))
    for sx, sy in ((0.4, 0.58), (0.6, 0.58)):
        r = W * 0.06; d.ellipse((W * sx - r, H * sy - r, W * sx + r, H * sy + r), fill=(70, 62, 80, 255))
        r *= 0.62; d.ellipse((W * sx - r, H * sy - r, W * sx + r, H * sy + r), fill=(110, 100, 124, 255))
    for sx in (0.455, 0.545):
        d.rounded_rectangle((W * sx - W * 0.022, H * 0.3, W * sx + W * 0.022, H * 0.335), H * 0.02, fill=(200, 186, 170, 255))
    return g.resize((w, h), Image.LANCZOS)


def finger(w):
    """A cartoon pointing finger coming up from below, with a tap ring at its tip."""
    h = int(w * 2.4); S = 4; W, H = w * S, h * S
    g = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(g)
    e = int(W * 0.06)
    d.rounded_rectangle((W * 0.18 - e, H * 0.12 - e, W * 0.82 + e, H * 1.2), W * 0.32 + e, fill=INK + (255,))
    d.rounded_rectangle((W * 0.18, H * 0.12, W * 0.82, H * 1.2), W * 0.32, fill=(250, 214, 178, 255))
    d.rounded_rectangle((W * 0.3, H * 0.15, W * 0.7, H * 0.3), W * 0.16, fill=(255, 238, 222, 255))
    return g.resize((w, h), Image.LANCZOS)


def rings(im, cx, cy, r):
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for k, a in ((1.0, 235), (1.55, 170), (2.1, 100)):
        d.ellipse((cx - r * k, cy - r * k, cx + r * k, cy + r * k), outline=(255, 255, 255, a), width=max(4, int(r * 0.16)))
    im.alpha_composite(lay)


def shadowed(base, layer, pos, blur=18, off=(0, 16), alpha=110):
    sh = Image.new("RGBA", base.size, (0, 0, 0, 0)); a = layer.getchannel("A").point(lambda v: int(v * alpha / 255))
    sh.paste((40, 24, 20, 255), (pos[0] + off[0], pos[1] + off[1]), a); sh = sh.filter(ImageFilter.GaussianBlur(blur))
    base.alpha_composite(sh); base.alpha_composite(layer, pos)


def text(img, s, font, size, cx, y, fill, sw, stroke=INK):
    f = ImageFont.truetype(font, size); d = ImageDraw.Draw(img); w = d.textlength(s, font=f)
    d.text((cx - w / 2, y + max(4, size // 12)), s, font=f, fill=stroke, stroke_width=sw, stroke_fill=stroke)
    d.text((cx - w / 2, y), s, font=f, fill=fill, stroke_width=sw, stroke_fill=stroke)


def pill(im, s, cx, cy, size=58, fill=(255, 107, 129), tilt=0):
    f = ImageFont.truetype(LO, size); tw = int(ImageDraw.Draw(im).textlength(s, font=f)); w, h = tw + size * 1.3, size * 1.6
    lay = Image.new("RGBA", (int(w) + 20, int(h) + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle((4, 4, w + 14, h + 14), h / 2, fill=fill + (255,), outline=INK, width=max(4, size // 9))
    d.text(((w + 18) / 2, (h + 18) / 2), s, font=f, fill=(255, 255, 255), anchor="mm")
    lay = lay.rotate(tilt, expand=True, resample=Image.BICUBIC)
    shadowed(im, lay, (int(cx - lay.width / 2), int(cy - lay.height / 2)), blur=10, off=(0, 8), alpha=90)


def back(W, H, col=(143, 211, 193), ray=(160, 222, 205), cy=0.62):
    im = Image.new("RGBA", (W, H), col + (255,)); d = ImageDraw.Draw(im)
    cx, cy = W / 2, H * cy
    for k in range(24):
        if k % 2 == 0:
            a0, a1 = 2 * math.pi * k / 24, 2 * math.pi * (k + 1) / 24; Rr = W * 1.5
            d.polygon([(cx, cy), (cx + Rr * math.cos(a0), cy + Rr * math.sin(a0)), (cx + Rr * math.cos(a1), cy + Rr * math.sin(a1))], fill=ray + (255,))
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse((cx - W * 0.3, cy - W * 0.3, cx + W * 0.3, cy + W * 0.3), fill=(255, 249, 226, 210))
    im.alpha_composite(glow.filter(ImageFilter.GaussianBlur(W * 0.05)))
    return im


def kitty(h, flip=False):
    c = cat.resize((int(cat.width * h / cat.height), h), Image.LANCZOS)
    return c.transpose(Image.FLIP_LEFT_RIGHT) if flip else c


def rot(im, a):
    return im.rotate(a, expand=True, resample=Image.BICUBIC)


def title(im, lines, size=150, y=70, gap=None):
    for k, s in enumerate(lines):
        text(im, s, LG, size, im.width / 2, y + k * (gap or int(size * 0.92)), (255, 244, 176), max(8, size // 12))


def save(im, name):
    p = os.path.join(OUT, name); im.convert("RGB").save(p); print(p)


def D1():
    im = back(1200, 1200, (150, 200, 240), (168, 213, 246))
    title(im, ["PLAY ON", "YOUR TV!"], 170, 60)
    t = tv(cafe, 860); shadowed(im, t, (170, 400))
    g = rot(gamepad(430), 6); shadowed(im, g, (720, 850))
    c = kitty(400); shadowed(im, c, (60, 780), blur=22, off=(0, 20))
    pill(im, "Controller ready", 330, 420, 54, tilt=5)
    save(im, "CatCafe_Ad_D1_PlayOnYourTV_1200.png")


def D2():
    im = back(1200, 1200, (255, 190, 205), (255, 204, 216))
    title(im, ["CATCH ON", "YOUR PHONE!"], 150, 60)
    p = rot(device(park, 940, 450, 22, 56), -5); shadowed(im, p, (130, 420))
    rings(im, 640, 690, 60)
    f = rot(finger(170), -14); shadowed(im, f, (610, 690), blur=14)
    c = kitty(330, True); shadowed(im, c, (70, 850), blur=22, off=(0, 20))
    pill(im, "Tap to catch", 900, 1010, 62, fill=(95, 168, 255), tilt=-4)
    save(im, "CatCafe_Ad_D2_CatchOnYourPhone_1200.png")


def D3():
    im = back(1200, 1200)
    title(im, ["SMOOTH ON", "EVERY TABLET!"], 138, 64)
    t = rot(device(cafe, 880, 640, 30, 54), 4); shadowed(im, t, (60, 400))
    c = kitty(420, True); shadowed(im, c, (800, 760), blur=22, off=(0, 20))
    pill(im, "Smooth mode", 330, 1090, 66, fill=(95, 168, 255), tilt=-3)
    save(im, "CatCafe_Ad_D3_SmoothOnEveryTablet_1200.png")


def D4():
    im = back(1200, 1200, (250, 214, 150), (253, 226, 172))
    title(im, ["YOUR CAFE,", "ANY SCREEN!"], 150, 60)
    t = tv(cafe, 640); shadowed(im, t, (280, 380))
    tb = rot(device(park, 440, 330, 16, 30), 6); shadowed(im, tb, (30, 660))
    ph = rot(device(cafe, 190, 370, 10, 26), -7); shadowed(im, ph, (930, 640))
    c = kitty(400); shadowed(im, c, (500, 780), blur=22, off=(0, 20))
    pill(im, "Phone, tablet and TV", 600, 1120, 50, tilt=0)
    save(im, "CatCafe_Ad_D4_YourCafeAnyScreen_1200.png")


def event():
    W, H = 1920, 1080
    im = back(W, H)
    t = tv(cafe, 620); shadowed(im, t, (60, 440))
    tb = rot(device(park, 470, 350, 18, 34), -6); shadowed(im, tb, (1380, 380))
    ph = rot(device(cafe, 330, 160, 10, 24), 7); shadowed(im, ph, (1130, 800))
    g = rot(gamepad(400), 6); shadowed(im, g, (1470, 760))
    c = kitty(620); shadowed(im, c, (int(W / 2 - c.width / 2), H - c.height - 30), blur=22, off=(0, 20))
    text(im, "BETTER ON EVERY DEVICE", LG, 136, W / 2, 104, (255, 244, 176), 12)
    text(im, "Phone, Tablet, TV and Controller", LO, 80, W / 2, 262, (255, 255, 255), 8)
    save(im, "CatCafe_Event_BetterOnEveryDevice_v2_1920x1080.png")


if __name__ == "__main__":
    for fn in (D1, D2, D3, D4, event):
        fn()
    names = [n for n in sorted(os.listdir(OUT)) if n.endswith(".png") and n != "contact-sheet.png"]
    sheet = Image.new("RGB", (5 * 410 + 10, 420), (40, 36, 48))
    for k, n in enumerate(names):
        t = Image.open(os.path.join(OUT, n)); t.thumbnail((400, 400)); sheet.paste(t, (10 + k * 410, 10 + (400 - t.height) // 2))
    sheet.save(os.path.join(OUT, "contact-sheet.png"))
