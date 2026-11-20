"""Cover frames and the end card for week 1 of the social clips (Growth-Agent/social-2026-11-18/week-2026-11-19.md,
Motion-FX/social-clips-2026-11-19/shot-list.md). Every cover is 1080x1920. It has one big hero, a hook of three words
or fewer in the menu look (Fredoka One, cream letters, cocoa ink) and the game name in a pill. Nothing that matters
sits in the bottom 22% or the top 8%, where Shorts, TikTok and Reels draw their buttons and captions. Every number is
a true game number.

  python3 covers.py out_dir

Inputs: the home-thumbs cut-outs (CUT, CUT17, BACON), Net 1 and Net 5 renders (net5.py), the game icon and the teaser's cut-outs.
"""
import math
import os
import random
import sys

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.environ.get("THUMB_SRC", "/tmp/claude-0/-home-user/e2d75650-f71a-5211-9166-39fe9043e0ee/scratchpad/pt/src")
CUT, CUT17, BACON = (os.path.join(SRC, d) for d in ("cut", "cut17", "bacon-real"))
MA = "/mnt/project-files/Model-Agent"
FREDOKA = os.environ.get("MENU_FONT", os.path.join(HERE, "FredokaOne-Regular.ttf"))
TEASER = os.path.join(MA, "christmas-teaser-2026-11-23", "src")
W, H = 1080, 1920
CREAM, LATTE, COCOA = (255, 250, 240), (246, 222, 190), (58, 46, 42)
RAR = {"Mythical": (255, 94, 126), "Legendary": (255, 201, 77)}


def f(s):
    return ImageFont.truetype(FREDOKA, int(s))


def cut(folder, name, h):
    im = Image.open(os.path.join(folder, name + ".png")).convert("RGBA")
    im = im.crop(im.getbbox())
    im = im.resize((max(1, int(im.width * h / im.height)), h), Image.LANCZOS)
    a = im.split()[3]
    rgb = ImageEnhance.Contrast(ImageEnhance.Color(im.convert("RGB")).enhance(1.2)).enhance(1.06)
    rgb.putalpha(a)
    return rgb


def bg(top, bottom, rays=None, centre=(0.5, 0.45), seed=1):
    im = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(im)
    for y in range(H):
        t = y / H
        d.line((0, y, W, y), fill=tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3)))
    im = im.convert("RGBA")
    if rays:
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ld = ImageDraw.Draw(lay)
        cx, cy = W * centre[0], H * centre[1]
        n = 16
        for k in range(n):
            a0, a1 = 2 * math.pi * k / n, 2 * math.pi * (k + 0.5) / n
            R = 2400
            ld.polygon([(cx, cy), (cx + R * math.cos(a0), cy + R * math.sin(a0)),
                        (cx + R * math.cos(a1), cy + R * math.sin(a1))], fill=rays + (46,))
        im.alpha_composite(lay)
    rnd = random.Random(seed)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ld = ImageDraw.Draw(lay)
    for _ in range(40):
        x, y, r = rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(6, 26)
        ld.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255, 40))
    im.alpha_composite(lay)
    return im


def photo(path, blur=6, dark=0.85):
    im = Image.open(path).convert("RGB")
    k = max(W / im.width, H / im.height)
    im = im.resize((int(im.width * k) + 1, int(im.height * k) + 1), Image.LANCZOS)
    x, y = (im.width - W) // 2, (im.height - H) // 2
    im = im.crop((x, y, x + W, y + H)).filter(ImageFilter.GaussianBlur(blur))
    return ImageEnhance.Brightness(im).enhance(dark).convert("RGBA")


def glow(img, cx, cy, r, rgb, a=190):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(lay).ellipse((cx - r, cy - r, cx + r, cy + r), fill=rgb + (a,))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(r * 0.45)))


def hero(img, im, cx, bottom, rim=14, glow_rgb=None, tilt=0):
    """A cut-out with a white sticker rim and a soft shadow, standing on `bottom`."""
    if tilt:
        im = im.rotate(tilt, resample=Image.BICUBIC, expand=True)
    pad = 90
    lay = Image.new("RGBA", (im.width + 2 * pad, im.height + 2 * pad), (0, 0, 0, 0))
    lay.alpha_composite(im, (pad, pad))
    a = lay.split()[3]
    x, y = int(cx - lay.width / 2), int(bottom - im.height - pad)
    if glow_rgb:
        g = Image.new("RGBA", lay.size, glow_rgb + (0,))
        g.putalpha(a.filter(ImageFilter.MaxFilter(41)).filter(ImageFilter.GaussianBlur(34)).point(lambda v: int(v * 0.85)))
        img.alpha_composite(g, (x, y))
    s = Image.new("RGBA", lay.size, (40, 20, 30, 0))
    s.putalpha(a.filter(ImageFilter.MaxFilter(rim * 2 + 1)).filter(ImageFilter.GaussianBlur(14)).point(lambda v: int(v * 0.5)))
    img.alpha_composite(s, (x + 10, y + 18))
    if rim:
        r = Image.new("RGBA", lay.size, (255, 255, 255, 0))
        r.putalpha(a.filter(ImageFilter.MaxFilter(rim * 2 + 1)).filter(ImageFilter.GaussianBlur(1.2)))
        img.alpha_composite(r, (x, y))
    img.alpha_composite(lay, (x, y))


def words(img, text, size, cy, fill=CREAM, fill2=LATTE, ink=COCOA, max_w=980, tilt=0):
    """Menu-look lettering: a cream to latte fill, a thick cocoa outline and a drop, centred at cy."""
    while ImageDraw.Draw(img).textlength(text, font=f(size)) > max_w:
        size *= 0.95
    font = f(size)
    st = max(10, int(size * 0.12))
    tw = int(ImageDraw.Draw(img).textlength(text, font=font)) + 4 * st
    th = int(size * 1.5) + 4 * st
    lay = Image.new("RGBA", (tw, th), (0, 0, 0, 0))
    ld = ImageDraw.Draw(lay)
    o = (tw / 2, th / 2)
    ld.text((o[0], o[1] + size * 0.09), text, font=font, fill=ink, anchor="mm", stroke_width=st, stroke_fill=ink)
    ld.text(o, text, font=font, fill=ink, anchor="mm", stroke_width=st, stroke_fill=ink)
    mask = Image.new("L", (tw, th), 0)
    ImageDraw.Draw(mask).text(o, text, font=font, fill=255, anchor="mm")
    grad = Image.new("RGBA", (tw, th))
    gd = ImageDraw.Draw(grad)
    for y in range(th):
        t = min(1, max(0, (y - th * 0.3) / (th * 0.4)))
        gd.line((0, y, tw, y), fill=tuple(int(fill[i] + (fill2[i] - fill[i]) * t) for i in range(3)) + (255,))
    lay.paste(grad, (0, 0), mask)
    if tilt:
        lay = lay.rotate(tilt, resample=Image.BICUBIC, expand=True)
    img.alpha_composite(lay, (int(W / 2 - lay.width / 2), int(cy - lay.height / 2)))


def pill(img, text, cy, size=46, fill=(255, 255, 255), ink=COCOA, text_rgb=None):
    font = f(size)
    tw = ImageDraw.Draw(img).textlength(text, font=font)
    w, h = tw + size * 1.4, size * 1.7
    x0, y0 = W / 2 - w / 2, cy - h / 2
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ld = ImageDraw.Draw(lay)
    ld.rounded_rectangle((x0 - 6, y0 - 6 + 8, x0 + w + 6, y0 + h + 6 + 8), h / 2 + 6, fill=(20, 10, 10, 90))
    ld.rounded_rectangle((x0 - 6, y0 - 6, x0 + w + 6, y0 + h + 6), h / 2 + 6, fill=ink)
    ld.rounded_rectangle((x0, y0, x0 + w, y0 + h), h / 2, fill=fill)
    ld.text((W / 2, cy), text, font=font, fill=text_rgb or ink, anchor="mm")
    img.alpha_composite(lay)


def brand(img, cy=1390):
    pill(img, "CATCH A CAT CAFE", cy, size=44, fill=CREAM)


def sparkle(img, x, y, s, rgb=(255, 255, 255)):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ld = ImageDraw.Draw(lay)
    ld.polygon([(x, y - s), (x + s * 0.22, y - s * 0.22), (x + s, y), (x + s * 0.22, y + s * 0.22), (x, y + s),
                (x - s * 0.22, y + s * 0.22), (x - s, y), (x - s * 0.22, y - s * 0.22)], fill=rgb + (235,))
    img.alpha_composite(lay)


# ------------------------------------------------------------------------------------------------ the covers --
def thu_rare():
    """THU_CAT picks the cut-out (a file in THU_DIR, default the home-thumbs cut/ folder) so the cover shows the cat
    Sync really caught. THU_NUM and THU_WORD set the lines: "0.09%" (the in-game card) and "MYTHICAL CAT!" for a Kibble Mythical, or
    "1.5%" and "RAINBOW CAT!" for the Rainbow coat fallback."""
    folder = os.environ.get("THU_DIR", CUT)
    img = bg((70, 26, 92), (210, 80, 140), rays=(255, 210, 255), centre=(0.5, 0.5), seed=2)
    glow(img, W / 2, 900, 430, (255, 170, 220), 220)
    hero(img, cut(folder, os.environ.get("THU_CAT", "cat_Balloon"), 820), W / 2, 1290, rim=18, glow_rgb=(255, 150, 200))
    words(img, os.environ.get("THU_NUM", "0.09%"), 250, 330)
    words(img, os.environ.get("THU_WORD", "MYTHICAL CAT!"), 120, 520, fill=(255, 235, 245), fill2=(255, 160, 200))
    for (x, y, s) in ((170, 760, 46), (900, 700, 60), (860, 1180, 40), (210, 1150, 34)):
        sparkle(img, x, y, s)
    brand(img)
    return img


def fri_companion():
    img = bg((255, 214, 160), (255, 150, 110), rays=(255, 255, 230), centre=(0.5, 0.55), seed=3)
    glow(img, W / 2, 1000, 420, (255, 245, 220), 200)
    hero(img, cut(BACON, "real_run", 900), W / 2 - 150, 1330, rim=14)
    hero(img, cut(CUT, "cat_Ginger", 420), W / 2 + 260, 1330, rim=14, glow_rgb=(255, 230, 150))
    words(img, "MY CAT", 190, 300)
    words(img, "FOLLOWS ME", 150, 480)
    brand(img)
    return img


def sat_cannon():
    img = bg((120, 200, 255), (220, 240, 255), rays=(255, 255, 255), centre=(0.3, 0.75), seed=4)
    hero(img, cut(CUT, "cannon", 520), 330, 1330, rim=14, tilt=0)
    hero(img, cut(CUT, "jump_Comet", 560), 720, 1020, rim=16, glow_rgb=(255, 240, 160), tilt=-14)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))                                         # its flight streaks
    ld = ImageDraw.Draw(lay)
    for k in range(4):
        ld.line((380 + 30 * k, 980 + 40 * k, 560 + 25 * k, 840 + 30 * k), fill=(255, 255, 255, 170), width=12)
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(2)))
    words(img, "COMMUTE", 190, 300)
    words(img, "BY CANNON", 160, 480)
    brand(img)
    return img


def sun_cafe():
    img = photo(os.path.join(MA, "store-and-ads/ads-2026-11-08/Ad_01_CatsAtWork_raw.png"), blur=7, dark=0.92)
    img.alpha_composite(Image.new("RGBA", (W, H), (255, 200, 140, 46)))
    glow(img, W / 2, 1000, 430, (255, 248, 230), 170)
    hero(img, cut(CUT, "work_Tabby", 520), 250, 1330, rim=14)
    hero(img, cut(CUT, "work_Tuxedo", 520), 830, 1330, rim=14)
    hero(img, cut(CUT, "work_Ginger", 640), W / 2, 1300, rim=16, glow_rgb=(255, 230, 170))
    words(img, "CATS RUN", 190, 300)
    words(img, "MY CAFE", 190, 490)
    brand(img)
    return img


def mon_christmas():
    sys.path.insert(0, TEASER)
    import teaser as T
    img = T.bg(W, H)
    h = 300
    row = [T.CATS[:4], T.CATS[4:]]
    for r, cats in enumerate(row):
        for i, (name, rar) in enumerate(cats):
            s = T.shape(name, rar, h)
            cx = W * (0.14 + 0.24 * i)
            cy = 760 + r * 330
            img.alpha_composite(s, (int(cx - s.width / 2), int(cy - s.height / 2)))
    words(img, "8 NEW", 200, 300, fill=(255, 255, 255), fill2=(210, 230, 255))
    words(img, "CHRISTMAS CATS", 110, 470, fill=(255, 255, 255), fill2=(210, 230, 255))
    pill(img, "OPENS DEC 1", 1390, size=58, fill=(214, 48, 58), ink=(255, 210, 90), text_rgb=(255, 255, 255))
    return img


def _net(name, w):
    im = Image.open(os.path.join(HERE, name + ".png")).convert("RGBA")       # net5.py renders these from the rbx models
    im = im.crop(im.getbbox())
    return im.resize((w, int(im.height * w / im.width)), Image.LANCZOS)


def tue_nets():
    img = bg((40, 150, 120), (150, 230, 190), rays=(255, 255, 220), centre=(0.7, 0.55), seed=6)
    glow(img, 760, 930, 360, (255, 240, 160), 220)
    hero(img, _net("CatCafe_Item_Net_L1", 520), 250, 1380, rim=12, tilt=58)
    hero(img, _net("CatCafe_Item_Net_L5", 780), 730, 1390, rim=16, glow_rgb=(255, 230, 120), tilt=52)
    words(img, "NET 1", 150, 300)
    words(img, "VS NET 5", 190, 480, fill=(255, 245, 190), fill2=(255, 200, 80))
    brand(img)
    return img


def wed_secret():
    img = bg((14, 18, 44), (60, 50, 110), seed=7)
    glow(img, W / 2, 950, 400, (140, 110, 255), 150)
    c = cut(CUT, "cat_Void", 760)
    a = c.split()[3].point(lambda v: 255 if v > 90 else 0)
    pad = 40
    sh = Image.new("RGBA", (c.width + 2 * pad, c.height + 2 * pad), (0, 0, 0, 0))
    m = Image.new("L", sh.size, 0)
    m.paste(a, (pad, pad))
    rim = Image.new("RGBA", sh.size, (190, 124, 255, 255))
    sh.paste(rim, (0, 0), m.filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(10)))
    sh.paste(rim, (0, 0), m.filter(ImageFilter.MaxFilter(9)))
    sh.paste(Image.new("RGBA", sh.size, (16, 18, 34, 255)), (0, 0), m)
    img.alpha_composite(sh, (int(W / 2 - sh.width / 2), int(1310 - sh.height + pad)))
    d = ImageDraw.Draw(img)
    d.text((W / 2, 900), "???", font=f(220), fill=CREAM, anchor="mm", stroke_width=14, stroke_fill=(190, 124, 255))
    words(img, "TURN", 200, 300)
    words(img, "AROUND...", 170, 490)
    brand(img)
    return img


def end_card():
    img = bg((255, 214, 160), (255, 160, 120), rays=(255, 255, 230), centre=(0.5, 0.42), seed=8)
    icon = Image.open(os.path.join(MA, "home-thumbs-2026-11-16/CatCafe_GameIcon_CatAndNet_1024.png")).convert("RGBA")
    icon = icon.resize((560, 560), Image.LANCZOS)
    m = Image.new("L", icon.size, 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, 559, 559), 110, fill=255)
    icon.putalpha(m)
    hero(img, icon, W / 2, 1150, rim=16)
    words(img, "PLAY NOW", 200, 330)
    words(img, "CATCH A CAT CAFE", 96, 1250)
    pill(img, "Search it on Roblox", 1400, size=52, fill=(255, 255, 255))
    return img


ALL = {"Thu19_RareFind": thu_rare, "Fri20_Companion": fri_companion, "Sat21_Cannon": sat_cannon,
       "Sun22_CatsRunCafe": sun_cafe, "Mon23_ChristmasTeaser": mon_christmas, "Tue24_Net1vsNet5": tue_nets,
       "Wed25_SecretCat": wed_secret, "EndCard": end_card}

if __name__ == "__main__":
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    for name, fn in ALL.items():
        p = os.path.join(out, f"Cover_{name}_1080x1920.png" if name != "EndCard" else "EndCard_PlayNow_1080x1920.png")
        fn().convert("RGB").save(p, optimize=True)
        print("wrote", p)
