"""Six Harvest Hollow ads (Growth-Agent brief 2026-11-15, Growth-Agent/harvest-2026-11-25/ads-and-notify-plan.md):
the built area and the harvest cats, 1920x1080 and 1200x1200 each. Never the word "free".
python3 ads_hv.py [A1 ...]   (beside the ad toolkit ads.py and its cut/ folder; cut-outs are cut/hv_*.png)"""
import os, sys
from PIL import Image, ImageDraw, ImageFilter
import ads as A
from ads import GOLD

WHITE = ((255, 255, 255), (255, 232, 180), (90, 35, 20))        # a warm cream for the second line, autumn ink

A.OUT = os.environ.get("HV_OUT", "/mnt/project-files/Model-Agent/harvest-week-2026-11-25/ads-2026-11-15")
WARM_IN, WARM_OUT, RAY = (255, 236, 170), (214, 110, 50), (255, 250, 210)
INK = (90, 35, 20)


def size(sq):
    A.W, A.H = (1200, 1200) if sq else (1920, 1080)
    return A.W, A.H


def cut(n, h=None, w=None, flip=False):
    return A.cut("hv_" + n, int(h) if h else None, int(w) if w else None, flip)


def warm(centre=(0.5, 0.6)):
    img = A.bg(WARM_IN, WARM_OUT, rays=RAY, centre=centre, ray_alpha=50)
    A.dots(img, (255, 255, 255), 5, 16, 90, 10, 40)
    return img


def place(img, im, cx, bottom):
    img.alpha_composite(im, (int(cx - im.width / 2), int(bottom - im.height)))


def card(im, w, h, box, rim=14, radius=40):
    """A rounded picture card cut from im's box (fractions), with a white rim and a dark edge."""
    W0, H0 = im.size
    c = im.crop((int(box[0] * W0), int(box[1] * H0), int(box[2] * W0), int(box[3] * H0))).convert("RGBA")
    k = max(w / c.width, h / c.height)
    c = c.resize((int(c.width * k) + 1, int(c.height * k) + 1), Image.LANCZOS)
    c = c.crop(((c.width - w) // 2, (c.height - h) // 2, (c.width - w) // 2 + w, (c.height - h) // 2 + h))
    base = Image.new("RGBA", (w, h), (190, 140, 80, 255)); base.alpha_composite(c)
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w, h], radius, fill=255)
    out = Image.new("RGBA", (w + 2 * rim + 12, h + 2 * rim + 12), (0, 0, 0, 0)); d = ImageDraw.Draw(out)
    d.rounded_rectangle([0, 0, out.width - 1, out.height - 1], radius + rim + 6, fill=INK + (255,))
    d.rounded_rectangle([6, 6, out.width - 7, out.height - 7], radius + rim, fill=(255, 255, 255, 255))
    out.paste(base, (rim + 6, rim + 6), m)
    return out


def A1(sq):
    W, H = size(sq)
    img = warm((0.5, 0.55))
    a = cut("area", w=W * (1.25 if sq else 0.98))
    place(img, a, W // 2, H * (0.93 if sq else 1.04))
    A.hero(img, cut("c_HarvestMoon", H * (0.34 if sq else 0.42)), int(W * (0.80 if sq else 0.86)), int(H * 0.99), rim=14, glow=(255, 240, 170))
    A.hero(img, cut("c_PumpkinSpice", H * (0.26 if sq else 0.32), flip=True), int(W * (0.16 if sq else 0.11)), int(H * 0.99), rim=12)
    if sq:
        A.words(img, "HARVEST", 190, W // 2, 120, GOLD, -2); A.words(img, "HOLLOW!", 190, W // 2, 300, GOLD, -2)
    else:
        A.words(img, "HARVEST HOLLOW!", 190, W // 2, 130, GOLD, -2)
    A.pill(img, "NEW AREA!", int(W * (0.80 if sq else 0.87)), int(H * (0.40 if sq else 0.27)), 62 if sq else 70, fill=(255, 94, 126), tilt=7, text_rgb=(255, 255, 255))
    A.pill(img, "FROM TIER 2", int(W * (0.50 if sq else 0.50)), int(H * 0.955), 40 if sq else 46, fill=(255, 255, 255), tilt=0)
    return img


def A2(sq):
    W, H = size(sq)
    img = warm((0.5, 0.62))
    A.ground(img, W // 2, int(H * 1.04), int(W * 0.8), int(H * 0.26), (150, 96, 60), 255)
    spots = ((0.10, 0.90, 0.20), (0.27, 0.99, 0.26), (0.92, 0.93, 0.24), (0.76, 1.0, 0.18), (0.60, 0.86, 0.13), (0.42, 0.84, 0.11))
    for (x, y, s) in spots[4:]:
        place(img, cut("Harvest_Pumpkin", H * s), W * x, H * y)
    A.hero(img, cut("c_PumpkinSpice", H * (0.50 if sq else 0.58)), int(W * 0.52), int(H * 0.99), rim=16, glow=(255, 240, 170))
    for (x, y, s) in spots[:4]:
        A.hero(img, cut("Harvest_Pumpkin", H * s), int(W * x), int(H * y), rim=10)
    if sq:
        A.words(img, "PICK", 200, W // 2, 120, WHITE, -2); A.words(img, "PUMPKINS!", 180, W // 2, 300, GOLD, -2)
    else:
        A.words(img, "PICK PUMPKINS!", 200, W // 2, 135, GOLD, -2)
    A.sparkles(img, [(int(W * 0.88), int(H * 0.46), 50, (255, 255, 255)), (int(W * 0.1), int(H * 0.5), 40, (255, 240, 150))])
    return img


def A3(sq):
    W, H = size(sq)
    img = warm((0.5, 0.65))
    A.ground(img, W // 2, int(H * 1.03), int(W * 0.8), int(H * 0.2), (240, 190, 110), 255)
    by = int(H * 0.99)
    A.hero(img, cut("c_ApplePie", H * (0.36 if sq else 0.46)), int(W * (0.18 if sq else 0.20)), by, rim=12)
    A.hero(img, cut("c_PumpkinSpice", H * (0.36 if sq else 0.46), flip=True), int(W * (0.83 if sq else 0.80)), by, rim=12)
    A.hero(img, cut("c_MapleLeaf", H * (0.52 if sq else 0.62)), W // 2, by, rim=16, glow=(255, 240, 170))
    if sq:
        A.words(img, "CATCH", 170, W // 2, 105, WHITE, -2); A.words(img, "HARVEST CATS!", 135, W // 2, 265, GOLD, -2)
    else:
        A.words(img, "CATCH HARVEST CATS!", 160, W // 2, 125, GOLD, -2)
    A.pill(img, "KEEP THEM!", int(W * (0.80 if sq else 0.86)), int(H * (0.40 if sq else 0.30)), 56 if sq else 64, fill=(255, 221, 70), tilt=7)
    return img


def A4(sq):
    W, H = size(sq)
    img = warm((0.5, 0.6))
    top = Image.open(os.path.join(A.HERE, "cut", "hv_top.png")).convert("RGBA")
    top = top.crop(top.getbbox())
    cw, ch = (int(W * 0.80), int(H * 0.56)) if sq else (int(W * 0.56), int(H * 0.66))
    c = card(top, cw, ch, (0.625, 0.085, 0.965, 0.44))
    A.C.put(img, c, int(W * (0.5 if sq else 0.36)), int(H * (0.66 if sq else 0.62)), -4)
    A.hero(img, cut("c_Cornstalk", H * (0.30 if sq else 0.44), flip=True), int(W * (0.84 if sq else 0.83)), int(H * 0.99), rim=14, glow=(255, 240, 170))
    if sq:
        A.words(img, "GET LOST IN", 130, W // 2, 100, WHITE, -2); A.words(img, "THE MAZE!", 180, W // 2, 250, GOLD, -2)
    else:
        A.words(img, "GET LOST IN", 130, int(W * 0.80), int(H * 0.16), WHITE, -3); A.words(img, "THE MAZE!", 170, int(W * 0.79), int(H * 0.36), GOLD, -3)
    A.words(img, "?", 150 if sq else 170, int(W * (0.5 if sq else 0.36)), int(H * (0.64 if sq else 0.60)), WHITE, 6)
    return img


def meter(img, cx, cy, w, h, frac):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle([cx - w / 2 - 8, cy - h / 2 - 8, cx + w / 2 + 8, cy + h / 2 + 8], h // 2 + 8, fill=INK + (255,))
    d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], h // 2, fill=(255, 250, 230, 255))
    d.rounded_rectangle([cx - w / 2 + 6, cy - h / 2 + 6, cx - w / 2 + 6 + (w - 12) * frac, cy + h / 2 - 6], h // 2 - 6, fill=(255, 150, 50, 255))
    img.alpha_composite(lay)


def A5(sq):
    W, H = size(sq)
    img = warm((0.5, 0.6))
    A.ground(img, W // 2, int(H * 1.03), int(W * 0.8), int(H * 0.22), (240, 190, 110), 255)
    A.hero(img, cut("Decor_FeastPie", H * (0.44 if sq else 0.52)), W // 2, int(H * (0.80 if sq else 0.84)), rim=14, glow=(255, 240, 170))
    place(img, cut("table", w=W * (0.86 if sq else 0.62)), W // 2, H * 1.0)
    by = int(H * 0.99)
    A.hero(img, cut("c_ApplePie", H * (0.28 if sq else 0.40)), int(W * (0.13 if sq else 0.12)), by, rim=12)
    A.hero(img, cut("c_Cranberry", H * (0.28 if sq else 0.40), flip=True), int(W * (0.87 if sq else 0.88)), by, rim=12)
    meter(img, W // 2, int(H * (0.385 if sq else 0.30)), int(W * (0.56 if sq else 0.34)), int(H * 0.05), 0.55)
    if sq:
        A.words(img, "BAKE THE", 150, W // 2, 105, WHITE, -2); A.words(img, "FEAST PIE!", 170, W // 2, 265, GOLD, -2)
    else:
        A.words(img, "BAKE THE FEAST PIE!", 165, W // 2, 125, GOLD, -2)
    return img


def A6(sq):
    W, H = size(sq)
    img = warm((0.5, 0.55))
    a = cut("area", w=W * (1.2 if sq else 0.9))
    place(img, a, W // 2, H * (0.95 if sq else 1.06))
    A.hero(img, cut("c_MapleLeaf", H * (0.30 if sq else 0.38)), int(W * (0.16 if sq else 0.12)), int(H * 0.99), rim=12, glow=(255, 240, 170))
    if sq:
        A.words(img, "12 DAYS", 210, W // 2, 125, GOLD, -2); A.words(img, "ONLY!", 210, W // 2, 315, WHITE, -2)
    else:
        A.words(img, "12 DAYS ONLY!", 210, W // 2, 135, GOLD, -2)
    A.pill(img, "NOV 25 TO DEC 6", W // 2 if sq else int(W * 0.5), int(H * (0.43 if sq else 0.30)), 64 if sq else 72, fill=(255, 255, 255), tilt=-2)
    A.pill(img, "FROM TIER 2", int(W * (0.62 if sq else 0.56)), int(H * 0.955), 40 if sq else 46, fill=(255, 255, 255), tilt=0)
    return img


ADS = {"A1": (A1, "HarvestHollow"), "A2": (A2, "PickPumpkins"), "A3": (A3, "CatchHarvestCats"), "A4": (A4, "Maze"),
       "A5": (A5, "FeastPie"), "A6": (A6, "12DaysOnly")}
if __name__ == "__main__":
    which = sys.argv[1:] or list(ADS)
    tiles = []
    for k in which:
        fn, nm = ADS[k]
        for sq in (False, True):
            img = fn(sq)
            A.save(img, "Ad_Harvest_%s_%s_%s" % (k, nm, "1200x1200" if sq else "1920x1080"))
            tiles.append((k, sq, img.convert("RGB")))
    cols = 3
    rows = (len(which) + cols - 1) // cols
    sh = Image.new("RGB", (cols * 490 + 10, rows * 580 + 10), (60, 36, 24))
    for i, k in enumerate(which):
        x, y = 10 + (i % cols) * 490, 10 + (i // cols) * 580
        a = [t for t in tiles if t[0] == k and not t[1]][0][2]; b = [t for t in tiles if t[0] == k and t[1]][0][2]
        sh.paste(a.resize((480, 270), Image.LANCZOS), (x, y)); sh.paste(b.resize((280, 280), Image.LANCZOS), (x, y + 280)); sh.paste(a.resize((200, 112), Image.LANCZOS), (x + 285, y + 280))
    sh.save(os.path.join(A.OUT, "contact-sheet.png"))
