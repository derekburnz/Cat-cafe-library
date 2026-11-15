"""Countdown icon sets with the hourglass badge (Derek's standing process 2026-11-14: countdown icons from 24 h before
every update). python3 cd.py  -> <OUT>/<update>/CatCafe_GameIcon_<Update>_<Step>.png (512) and _1024"""
import math, os, sys
from PIL import Image, ImageDraw
import ads
from ads import *  # noqa
import icon24
import importlib.util
_sp = importlib.util.spec_from_file_location("nwcompose", "/mnt/project-files/Model-Agent/areas-update-poster-2026-11-15/src/compose.py")
NW = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(NW)
ROOT = os.environ.get("CD_OUT", "/mnt/project-files/Model-Agent/icons-countdown-2026-11")
INK = icon24.INK
SAND = {"TOMORROW": 0.95, "24H": 0.95, "12H": 0.8, "6H": 0.62, "3H": 0.45, "1H": 0.28, "30 MIN": 0.14, "NOW!": 0.0}
KEY = {"TOMORROW": "Tomorrow", "24H": "24H", "12H": "12H", "6H": "6H", "3H": "3H", "1H": "1H", "30 MIN": "30Min", "NOW!": "Now"}


def hourglass(img, cx, cy, h, tilt, top):
    """icon24's hourglass with the sand level as a share (1 = all on top, 0 = run out)."""
    w = int(h * 0.66); pad = 40
    lay = Image.new("RGBA", (w + pad * 2, h + pad * 2), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    x0, y0, x1, y1 = pad, pad, pad + w, pad + h
    cap = int(h * 0.13); mx = (x0 + x1) / 2; neck = w * 0.09
    gx0, gx1 = x0 + w * 0.12, x1 - w * 0.12
    gt, gb, gm = y0 + cap, y1 - cap, (y0 + y1) / 2
    d.polygon([(gx0, gt), (gx1, gt), (mx + neck, gm), (gx1, gb), (gx0, gb), (mx - neck, gm)], fill=INK)
    d.polygon([(gx0 + 16, gt + 8), (gx1 - 16, gt + 8), (mx + neck - 4, gm), (gx1 - 16, gb - 8), (gx0 + 16, gb - 8), (mx - neck + 4, gm)], fill=(225, 248, 255))
    sand = (255, 196, 70)
    if top > 0:
        st = gm - (gm - gt - 14) * (top ** 0.5)
        k = (st - gt) / (gm - gt)
        d.polygon([(gx0 + 16 + (mx - neck - gx0 - 16) * k, st), (gx1 - 16 - (gx1 - 16 - mx - neck) * k, st), (mx + neck - 4, gm), (mx - neck + 4, gm)], fill=sand)
        d.rectangle([mx - 5, gm, mx + 5, gb - 40], fill=sand)
    bot = 1 - top
    if bot > 0.02:
        hh = (gb - gm) * (0.2 + 0.6 * bot)
        k = hh / (gb - gm)
        half = (gx1 - 16 - mx) * (1 - k) + neck * k
        d.polygon([(gx0 + 16, gb - 8), (gx1 - 16, gb - 8), (mx + half * 0.9, gb - hh * 0.8), (mx, gb - hh), (mx - half * 0.9, gb - hh * 0.8)], fill=sand)
    d.ellipse([gx0 + 40, gt + 30, gx0 + 70, gt + 90], fill=(255, 255, 255))
    for (a, b) in ((y0, y0 + cap), (y1 - cap, y1)):
        d.rounded_rectangle([x0 - 8, a - 8, x1 + 8, b + 8], 18, fill=INK)
        d.rounded_rectangle([x0, a, x1, b], 12, fill=(196, 120, 255))
        d.rectangle([x0 + 10, a + 6, x1 - 10, a + (b - a) // 3], fill=(225, 190, 255))
    for x in (x0 + 18, x1 - 18):
        d.rounded_rectangle([x - 12, gt - 4, x + 12, gb + 4], 8, fill=INK)
        d.rounded_rectangle([x - 6, gt, x + 6, gb], 5, fill=(196, 120, 255))
    lay = lay.rotate(tilt, resample=Image.BICUBIC, expand=True)
    hero(img, lay, cx, cy + lay.height // 2, rim=14, glow=(255, 250, 220), shadow=False)


def badge(img, label, cx, cy, k=1.0, tilt=10):
    """The hourglass with its red pill under it, centred on (cx, cy) on the 1080 canvas."""
    h = int(300 * k)
    hourglass(img, cx, cy - int(60 * k), h, tilt, SAND[label])
    size = int((104 if len(label) <= 4 else 86 if len(label) <= 6 else 70) * k)
    pill(img, label if label.endswith("!") or label == "TOMORROW" else label + "!", cx, cy + int(175 * k), size,
         fill=(232, 52, 72) if label != "NOW!" else (60, 190, 90), tilt=-5, text_rgb=(255, 255, 255))


def save(img, folder, name):
    out = os.path.join(ROOT, folder); os.makedirs(out, exist_ok=True)
    img = img.convert("RGB")
    img.resize((512, 512), Image.LANCZOS).save(os.path.join(out, name + ".png"))
    img.resize((1024, 1024), Image.LANCZOS).save(os.path.join(out, name + "_1024.png"))
    return img.resize((256, 256), Image.LANCZOS)


def sheet(folder, tiles):
    sh = Image.new("RGB", (len(tiles) * 266 + 10, 276), (245, 236, 226))
    for i, t in enumerate(tiles):
        sh.paste(t, (10 + i * 266, 10))
    sh.save(os.path.join(ROOT, folder, "sheet.png"))
    small = Image.new("RGB", (len(tiles) * 160 + 10, 170), (30, 30, 36))
    for i, t in enumerate(tiles):
        small.paste(t.resize((150, 150), Image.LANCZOS), (10 + i * 160, 10))
    small.save(os.path.join(ROOT, folder, "check_150.png"))


def outfits(label=None):
    import icon24four as F
    full = bg((190, 232, 255), (70, 150, 225), rays=(255, 255, 255), centre=(0.5, 0.55), ray_alpha=50)
    img = full.crop((420, 0, 1500, 1080))
    dots(img, (255, 255, 255), 7, 14, 120, 18, 70)
    for (n, fr, cx, base, t) in (("q_bobble", 0.58, 280, 575, -4), ("q_space", 0.6, 800, 575, 4), ("q_shades", 0.6, 280, 1062, -3), ("q_chef", 0.66, 800, 1062, 3)):
        im = F.head(n, fr)
        k = 395 / im.width if n != "q_space" else 440 / im.width
        im = im.resize((int(im.width * k), int(im.height * k)), Image.LANCZOS)
        hero(img, im, cx, base, rim=14, glow=(255, 255, 255), shadow=False, tilt=t)
    if label:
        hourglass(img, 540, 520, 230, 10, SAND[label])
        pill(img, label if label.endswith("!") else label + "!", 540, 690, 84, fill=(232, 52, 72) if label != "NOW!" else (60, 190, 90), tilt=-5, text_rgb=(255, 255, 255))
    words(img, "NEW OUTFITS!", 140, 540, 95, GOLD, -2)
    return img


def worlds(label=None):
    N = 1080; head = 190
    img = Image.new("RGBA", (N, N), NW.INK + (255,))
    pw = N / 3
    for i, W_ in enumerate(NW.WORLDS):
        W2 = dict(W_); 
        w, h = int(pw) + (N - 3 * int(pw) if i == 2 else 0), N - head
        p = NW.gradient((w, h), W_["top"], W_["bot"]); NW.rays(p, (w // 2, int(h * 0.6)), W_["ray"], alpha=40); NW.flakes(p, (0, 0, w, int(h * 0.7)), W_["dots"], 11 + i, n=26)
        g = Image.new("RGBA", (w, h), (0, 0, 0, 0)); ImageDraw.Draw(g).ellipse([-w * 0.5, h * 0.72, w * 1.5, h * 1.6], fill=W_["ground"] + (255,)); p.alpha_composite(g)
        NW.place(p, NW.fit(NW.cut(W_["gate"]), w=int(w * 1.5)), w // 2, int(h * 0.60), shadow=False)
        NW.place(p, NW.fit(NW.cut(W_["hero"]), w=int(w * 0.94)), w // 2, int(h * (0.97 if label is None else 0.99)), r=8, rgb=W_.get("rim", (255, 255, 255)))
        img.alpha_composite(p, (int(i * pw), head))
    d = ImageDraw.Draw(img)
    for i in (1, 2):
        d.line([(i * pw, head), (i * pw, N)], fill=NW.INK, width=12)
    band = NW.gradient((N, head), (60, 30, 110), (120, 60, 170)); NW.rays(band, (N // 2, head * 2), (255, 255, 255), n=22, alpha=22)
    img.alpha_composite(band, (0, 0)); ImageDraw.Draw(img).line([(0, head), (N, head)], fill=NW.INK, width=12)
    NW.text(img, "3 NEW WORLDS!", 132, N // 2, int(head * 0.5), (255, 221, 70), sw=16, grad=((255, 244, 150), (255, 170, 40)))
    if label:
        badge(img, label, 540, 430, 0.95)
    return img


def over(path, label, cx, cy, k):
    img = Image.open(path).convert("RGBA").resize((1080, 1080), Image.LANCZOS)
    if label:
        badge(img, label, cx, cy, k)
    return img


def rift_event():
    """The Rift Run event picture's art (home_a2.rift: the blue cat running down the rift path), square."""
    import ads as A, home as H, home_a2 as H2
    img = A.bg((255, 150, 225), (40, 24, 120), rays=(255, 255, 255), centre=(0.72, 0.42), ray_alpha=45)
    A.stars(img, 11, 120, 1080)
    H.glow(img, 1380, 430, 520, (255, 150, 230), 150)
    img.alpha_composite(H2.full("sc_rift"))
    img = img.crop((790, 0, 1870, 1080))
    A.words(img, "RACE THE RIFT!", 128, 540, 100, GOLD, -2)
    A.sparkles(img, [(150, 420, 70, (255, 255, 255)), (990, 700, 60, (255, 240, 170))])
    return img


def rift(label=None):
    from PIL import ImageFilter
    from secret_ads import night
    full = night((0.33, 0.36)); stars(full, 11, 160, 1080)
    g = Image.new("RGBA", full.size, (0, 0, 0, 0)); d = ImageDraw.Draw(g)
    for r, a in ((520, 40), (380, 70), (250, 110), (150, 150)):
        d.ellipse([1050 - r, 430 - r, 1050 + r, 430 + r], fill=(255, 120, 200, a))
    full.alpha_composite(g.filter(ImageFilter.GaussianBlur(60)))
    full.alpha_composite(Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "cut", "rift_scene.png")).convert("RGBA"))
    img = full.crop((440, 0, 1520, 1080))
    hero(img, cut("r_ginger_b", 600), 360, 1060, rim=16, glow=(255, 220, 240), tilt=-4)
    words(img, "RIFT RUN!", 200, 540, 120, GOLD, -2)
    sparkles(img, [(980, 560, 50, (255, 255, 255)), (90, 420, 40, (255, 240, 150))])
    if label:
        badge(img, label, 860, 800, 0.8)
    return img


def fish(label=None):
    full = bg((120, 215, 235), (30, 110, 190), rays=(255, 255, 255), centre=(0.5, 0.55), ray_alpha=45)
    img = full.crop((420, 0, 1500, 1080))
    dots(img, (255, 255, 255), 7, 14, 120, 18, 70)
    from PIL import ImageEnhance
    fp = cut("fishpile", 820); a = fp.split()[3]
    fp = ImageEnhance.Color(ImageEnhance.Contrast(fp.convert("RGB")).enhance(1.25)).enhance(1.6).convert("RGBA"); fp.putalpha(a)
    hero(img, fp, 610, 1050, rim=5, glow=(255, 240, 150), tilt=3)
    hero(img, cut("c_ginger", 470), 250, 1060, rim=14, glow=(255, 255, 255), tilt=-4)
    words(img, "FISH STORE!", 150, 540, 104, GOLD, -2)
    sparkles(img, [(960, 330, 55, (255, 255, 255)), (120, 380, 40, (255, 250, 190)), (900, 620, 36, (255, 255, 255))])
    if label:
        badge(img, label, 850, 420, 0.72)
    return img


DARK = {"TOMORROW": 1.0, "24H": 1.0, "12H": 0.85, "6H": 0.7, "3H": 0.55, "1H": 0.36, "30 MIN": 0.18, "NOW!": 0.0}
HOUR = {"1H": 1.0, "30 MIN": 0.5, "NOW!": 0.0}        # an update with only a last-hour countdown
GREEN = ((215, 255, 220), (70, 215, 105), (10, 70, 34))


def dark(img, label, scale=DARK, size=None):
    """Derek 2026-11-14 21:30 UTC: "do the darkening hourglass thing not an hourglass on the icon". A cooldown wipe:
    translucent black from 12 o'clock clockwise over the share of time left, the time in big white letters in the
    middle; NOW! in green with no darkening."""
    N = img.width
    f = scale[label]
    if f > 0:
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        r = N * 1.5
        if f >= 0.999:
            d.rectangle([0, 0, N, N], fill=(0, 0, 0, 140))
        else:
            d.pieslice([N / 2 - r, N / 2 - r, N / 2 + r, N / 2 + r], -90, -90 + 360 * f, fill=(0, 0, 0, 140))
            a = math.radians(-90 + 360 * f)
            for ang in (math.radians(-90), a):                       # a thin bright edge on the wipe's two hands
                d.line([(N / 2, N / 2), (N / 2 + r * math.cos(ang), N / 2 + r * math.sin(ang))], fill=(255, 255, 255, 150), width=8)
        img.alpha_composite(lay)
    text = label if label.endswith("!") else label
    size = size or (250 if len(text) <= 4 else 200)
    words(img, text, size, N // 2, N // 2, GREEN if label == "NOW!" else WHITE, -3)
    return img


def dim(img, label):
    """Derek's reference, 2026-11-14 21:33 UTC: the whole icon dimmed and darkened, one big clean hourglass in the
    middle (white frame, dark outline, yellow sand) and a bold cyan badge at the bottom with the time, NOW at release."""
    from PIL import ImageFont, ImageFilter
    C = ads.C
    N = img.width
    img.alpha_composite(Image.new("RGBA", img.size, (14, 12, 34, 165)))
    K = 2                                                   # drawn at twice the size, then shrunk, for clean edges
    lay = Image.new("RGBA", (N * K, N * K), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    INK2, WH, SAND_C, SAND_D = (22, 16, 34, 255), (255, 255, 255, 255), (255, 205, 50, 255), (240, 160, 30, 255)
    cx, top, bot, hw = N * K / 2, 150 * K, 720 * K, 190 * K
    cap, o = 62 * K, 16 * K
    gt, gb, gm = top + cap, bot - cap, (top + bot) / 2
    gw, neck = hw - 34 * K, 20 * K
    glass = [(cx - gw, gt), (cx + gw, gt), (cx + gw, gt + 60 * K), (cx + neck, gm), (cx + gw, gb - 60 * K), (cx + gw, gb),
             (cx - gw, gb), (cx - gw, gb - 60 * K), (cx - neck, gm), (cx - gw, gt + 60 * K)]

    def grow(pts, by):
        return [(x + (by if x > cx else -by), y) for x, y in pts]
    d.polygon(grow(glass, o), fill=INK2)
    d.polygon(glass, fill=WH)
    t = 30 * K                                              # the glass wall's thickness
    inner = [(cx - gw + t, gt), (cx + gw - t, gt), (cx + gw - t, gt + 52 * K), (cx + neck - 6 * K, gm), (cx + gw - t, gb - 52 * K),
             (cx + gw - t, gb), (cx - gw + t, gb), (cx - gw + t, gb - 52 * K), (cx - neck + 6 * K, gm), (cx - gw + t, gt + 52 * K)]
    d.polygon(inner, fill=(40, 30, 60, 255))
    f = SAND[label]

    def half_w(y):                                          # the inner glass's half width at height y
        y0, y1 = gt + 52 * K, gb - 52 * K
        if y <= y0 or y >= y1:
            return gw - t
        u = abs(y - gm) / (gm - y0)
        return (neck - 6 * K) + (gw - t - neck + 6 * K) * u
    if f > 0.01:                                            # sand left on top
        y = gm - (gm - gt - 40 * K) * max(f, 0.05) ** 0.5
        pts = [(cx - half_w(y), y), (cx + half_w(y), y)]
        if y < gt + 52 * K:
            pts += [(cx + gw - t, gt + 52 * K)]
        pts += [(cx + neck - 6 * K, gm), (cx - neck + 6 * K, gm)]
        if y < gt + 52 * K:
            pts += [(cx - gw + t, gt + 52 * K)]
        d.polygon(pts, fill=SAND_C)
        d.rectangle([cx - 7 * K, gm, cx + 7 * K, gb - 30 * K], fill=SAND_C)
    g = 1 - f                                               # sand fallen below
    if g > 0.01:
        h = (gb - gm - 50 * K) * (0.25 + 0.75 * g)
        y = gb - h
        d.polygon([(cx - gw + t, gb), (cx + gw - t, gb), (cx + min(half_w(y), gw - t) * 0.85, y + h * 0.25), (cx, y),
                   (cx - min(half_w(y), gw - t) * 0.85, y + h * 0.25)], fill=SAND_C)
        d.polygon([(cx - gw + t, gb), (cx + gw - t, gb), (cx + (gw - t) * 0.8, gb - 22 * K), (cx - (gw - t) * 0.8, gb - 22 * K)], fill=SAND_D)
    for a, b in ((top, top + cap), (bot - cap, bot)):       # the two caps
        d.rounded_rectangle([cx - hw - o, a - o, cx + hw + o, b + o], 26 * K, fill=INK2)
        d.rounded_rectangle([cx - hw, a, cx + hw, b], 16 * K, fill=WH)
    lay = lay.resize((N, N), Image.LANCZOS)
    sh = Image.new("RGBA", lay.size, (0, 0, 0, 0)); sh.putalpha(lay.split()[3].filter(ImageFilter.GaussianBlur(14)).point(lambda v: int(v * 0.5)))
    img.alpha_composite(sh, (8, 16)); img.alpha_composite(lay)
    # the cyan badge
    text = label.rstrip("!")
    size = 210 if len(text) <= 4 else 170 if len(text) <= 6 else 130
    font = ImageFont.truetype(C.LILITA, size)
    tw = int(ImageDraw.Draw(img).textlength(text, font=font))
    w, h = tw + int(size * 0.75), int(size * 1.28)
    b = Image.new("RGBA", (w + 80, h + 90), (0, 0, 0, 0)); bd = ImageDraw.Draw(b)
    bd.rounded_rectangle([20, 34, w + 60, h + 74], 46, fill=(8, 10, 30, 150))
    bd.rounded_rectangle([14, 14, w + 66, h + 66], 50, fill=INK2)
    grad = Image.new("RGBA", (w + 28, h + 28)); gd = ImageDraw.Draw(grad)
    for yy in range(h + 28):
        u = yy / (h + 27)
        gd.line([(0, yy), (w + 28, yy)], fill=(int(60 + 10 * (1 - u)), int(215 - 60 * u), int(255 - 20 * u), 255))
    m = Image.new("L", grad.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w + 27, h + 27], 38, fill=255)
    b.paste(grad, (26, 26), m)
    bd.rounded_rectangle([40, 36, w + 40, 36 + h * 0.3], 22, fill=(190, 245, 255, 150))
    bd.text(((w + 80) / 2, (h + 80) / 2 - 2), text, font=font, fill=WH, anchor="mm", stroke_width=max(10, size // 14), stroke_fill=INK2)
    C.put(img, b, N // 2, 880, -3)
    return img


STEPS = ["24H", "12H", "6H", "3H", "1H", "30 MIN", "NOW!"]
if __name__ == "__main__":
    which = sys.argv[1:] or ["outfits", "worlds", "devices", "secrets", "rift", "fish"]
    if "fish" in which:
        t = [save(fish(l), "fish-store", "CatCafe_GameIcon_FishStore_" + KEY[l]) for l in ("1H", "NOW!")]
        t.append(save(fish(), "fish-store", "CatCafe_GameIcon_FishStore_Plain")); sheet("fish-store", t)
    if "rift" in which:
        t = [save(rift(l), "rift-run", "CatCafe_GameIcon_RiftRun_" + KEY[l]) for l in STEPS]
        t.append(save(rift(), "rift-run", "CatCafe_GameIcon_RiftRun_Plain")); sheet("rift-run", t)
    if "outfits" in which:
        sheet("outfit-packs-2026-11-14", [save(outfits(l), "outfit-packs-2026-11-14", "CatCafe_GameIcon_OutfitPacks_" + KEY[l]) for l in ("3H", "1H", "30 MIN", "NOW!")])
    for key, folder, name, fn, steps in (("outfits_dim", "outfit-packs-2026-11-14", "OutfitPacks", lambda: outfits(), ("3H", "1H", "30 MIN", "NOW!")),
                                         ("rift_dim", "rift-run", "RiftRun", lambda: rift_event(), STEPS),
                                         ("worlds_dim", "3-new-worlds-2026-11-15", "3NewWorlds", lambda: worlds(), STEPS),
                                         ("devices_dim", "devices-2026-11-18", "Devices", lambda: over("/mnt/project-files/Model-Agent/devices-event-2026-11-18/CatCafe_Event_BetterOnEveryDevice_1200x1200.png", None, 0, 0, 1), STEPS),
                                         ("secrets_dim", "secrets-2026-11-21", "10SecretCats", lambda: over("/mnt/project-files/Model-Agent/secrets-event-2026-11-21/CatCafe_Icon_10SecretCats_1024.png", None, 0, 0, 1), STEPS),
                                         ("harvest_dim", "harvest-hollow-2026-11-25", "HarvestHollow", lambda: over("/mnt/project-files/Model-Agent/harvest-week-2026-11-25/CatCafe_Event_HarvestHollow_1200x1200.png", None, 0, 0, 1), STEPS)):
        if key in which:
            keep = os.path.join(ROOT, folder, "sheet.png"); old = open(keep, "rb").read() if os.path.exists(keep) else None
            oldc = open(os.path.join(ROOT, folder, "check_150.png"), "rb").read() if old else None
            t = [save(dim(fn(), l), folder, "CatCafe_GameIcon_" + name + "_" + KEY[l] + "_Dim") for l in steps]
            sheet(folder, t)
            os.replace(keep, os.path.join(ROOT, folder, "sheet_dim.png")); os.replace(os.path.join(ROOT, folder, "check_150.png"), os.path.join(ROOT, folder, "check_150_dim.png"))
            if old:
                open(keep, "wb").write(old); open(os.path.join(ROOT, folder, "check_150.png"), "wb").write(oldc)
    if "outfits_dark" in which:
        f = "outfit-packs-2026-11-14"
        t = [save(dark(outfits(), l, HOUR), f, "CatCafe_GameIcon_OutfitPacks_" + KEY[l] + "_Dark") for l in ("1H", "30 MIN", "NOW!")]
        sheet(f, t); os.replace(os.path.join(ROOT, f, "sheet.png"), os.path.join(ROOT, f, "sheet_dark.png"))
    if "rift_dark" in which:
        f = "rift-run"
        t = [save(dark(rift(), l), f, "CatCafe_GameIcon_RiftRun_" + KEY[l] + "_Dark") for l in STEPS]
        sheet(f, t); os.replace(os.path.join(ROOT, f, "sheet.png"), os.path.join(ROOT, f, "sheet_dark.png"))
    if "worlds_dark" in which:
        f = "3-new-worlds-2026-11-15"
        t = [save(dark(worlds(), l), f, "CatCafe_GameIcon_3NewWorlds_" + KEY[l] + "_Dark") for l in ["TOMORROW"] + STEPS[1:]]
        sheet(f, t); os.replace(os.path.join(ROOT, f, "sheet.png"), os.path.join(ROOT, f, "sheet_dark.png"))
    if "worlds" in which:
        t = [save(worlds(l), "3-new-worlds-2026-11-15", "CatCafe_GameIcon_3NewWorlds_" + KEY[l]) for l in ["TOMORROW"] + STEPS[1:]]
        t.append(save(worlds(), "3-new-worlds-2026-11-15", "CatCafe_GameIcon_3NewWorlds_Plain")); sheet("3-new-worlds-2026-11-15", t)
    if "devices" in which:
        src = "/mnt/project-files/Model-Agent/devices-event-2026-11-18/CatCafe_Event_BetterOnEveryDevice_1200x1200.png"
        sheet("devices-2026-11-18", [save(over(src, l, 170, 840, 0.72), "devices-2026-11-18", "CatCafe_GameIcon_Devices_" + KEY[l]) for l in STEPS])
    if "secrets" in which:
        src = "/mnt/project-files/Model-Agent/secrets-event-2026-11-21/CatCafe_Icon_10SecretCats_1024.png"
        sheet("secrets-2026-11-21", [save(over(src, l, 540, 345, 0.6), "secrets-2026-11-21", "CatCafe_GameIcon_10SecretCats_" + KEY[l]) for l in STEPS])
