"""Eight more ad drafts with the newer updates (Derek 2026-11-14 17:35 UTC via Growth-Agent): dragon, 3 new worlds,
fusion, water park, Secret cats in colour (Phoenix, Excalipurr), Rift Run, outfits. 1920x1080 and 1200x1200.
python3 ads_h.py [H01 ...]"""
import importlib.util, math, os, sys
from PIL import Image, ImageDraw, ImageFilter
import ads as A
from ads import GOLD, WHITE, PINK, HOT, MINT, SKY, VIO
_sp = importlib.util.spec_from_file_location("nwcompose", "/mnt/project-files/Model-Agent/areas-update-poster-2026-11-15/src/compose.py")
NW = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(NW)
HERE = os.path.dirname(os.path.abspath(__file__))
A.OUT = os.environ.get("H_OUT", "/mnt/project-files/Model-Agent/ads-2026-11-14b")


def size(sq):
    A.W, A.H = (1200, 1200) if sq else (1920, 1080)
    return A.W, A.H


def cut(n, h, flip=False):
    return A.cut(n, int(h), flip=flip)


def glowdisc(img, cx, cy, r, rgb, a=150):
    g = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(g).ellipse([cx - r, cy - r, cx + r, cy + r], fill=rgb + (a,))
    img.alpha_composite(g.filter(ImageFilter.GaussianBlur(r // 3)))


def night(centre, inner=(96, 70, 190), outer=(20, 12, 56)):
    img = A.bg(inner, outer, rays=(226, 214, 255), centre=centre, ray_alpha=34)
    import random
    r = random.Random(7); d = ImageDraw.Draw(img)
    for _ in range(100):
        x, y, s = r.uniform(0, A.W), r.uniform(0, A.H), r.uniform(2, 5)
        d.ellipse([x - s, y - s, x + s, y + s], fill=(255, 255, 240, 255))
    return img


def sil(im, rgb=(14, 10, 30)):
    out = Image.new("RGBA", im.size, rgb + (0,)); out.putalpha(im.split()[3]); return out


def H01(sq):
    W, H = size(sq)
    img = A.bg((255, 226, 160), (150, 80, 180), rays=(255, 240, 200), centre=(0.5, 0.6), ray_alpha=50)
    A.ground(img, W // 2, int(H * 1.02), int(W * 0.7), int(H * 0.2), (150, 120, 90), 255)
    g = cut("lm_Castle_Gate", H * (0.5 if sq else 0.62))
    img.alpha_composite(g, (int(W * (0.5 if sq else 0.60) - g.width / 2), int(H * 0.86 - g.height)))
    A.hero(img, cut("lm_Camp_Castle_DragonKeep", H * (0.30 if sq else 0.36)), int(W * (0.19 if sq else 0.15)), int(H * 0.86), rim=8, shadow=True)
    glowdisc(img, int(W * 0.5), int(H * 0.66), int(H * 0.3), (255, 200, 90))
    A.hero(img, cut("dr_Whelp", H * (0.50 if sq else 0.60)), int(W * (0.52 if sq else 0.50)), int(H * 0.99), rim=16, glow=(255, 230, 150))
    A.hero(img, cut("dr_Hatchling", H * 0.24, flip=True), int(W * (0.86 if sq else 0.84)), int(H * 0.98), rim=10)
    if sq:
        A.words(img, "RAISE A", 150, W // 2, 110, WHITE, -2); A.words(img, "DRAGON!", 190, W // 2, 270, GOLD, -2)
    else:
        A.words(img, "RAISE A DRAGON!", 180, W // 2, 125, GOLD, -2)
    A.sparkles(img, [(int(W * 0.9), int(H * 0.4), 50, (255, 255, 255)), (int(W * 0.08), int(H * 0.36), 40, (255, 240, 150))])
    return img


def H02(sq):
    W, H = size(sq)
    head = int(H * 0.24)
    img = Image.new("RGBA", (W, H), NW.INK + (255,))
    pw = W / 3
    for i, W_ in enumerate(NW.WORLDS):
        w, h = int(pw) + (W - 3 * int(pw) if i == 2 else 0), H - head
        p = NW.gradient((w, h), W_["top"], W_["bot"]); NW.rays(p, (w // 2, int(h * 0.6)), W_["ray"], alpha=40); NW.flakes(p, (0, 0, w, int(h * 0.7)), W_["dots"], 11 + i, n=30)
        g = Image.new("RGBA", (w, h), (0, 0, 0, 0)); ImageDraw.Draw(g).ellipse([-w * 0.5, h * 0.72, w * 1.5, h * 1.6], fill=W_["ground"] + (255,)); p.alpha_composite(g)
        NW.place(p, NW.fit(NW.cut(W_["gate"]), w=int(w * (1.5 if sq else 1.05))), w // 2, int(h * 0.62), shadow=False)
        hero = NW.cut(W_["hero"]); hero = NW.fit(hero, w=int(w * 0.92)) if sq else NW.fit(hero, h=int(h * 0.62))
        NW.place(p, hero, w // 2, int(h * 0.98), r=9, rgb=W_.get("rim", (255, 255, 255)))
        img.alpha_composite(p, (int(i * pw), head))
    d = ImageDraw.Draw(img)
    for i in (1, 2):
        d.line([(i * pw, head), (i * pw, H)], fill=NW.INK, width=14)
    band = NW.gradient((W, head), (60, 30, 110), (120, 60, 170)); NW.rays(band, (W // 2, head * 2), (255, 255, 255), n=22, alpha=22)
    img.alpha_composite(band, (0, 0)); ImageDraw.Draw(img).line([(0, head), (W, head)], fill=NW.INK, width=14)
    A.words(img, "3 NEW WORLDS!", 150 if sq else 200, W // 2, int(head * 0.5), GOLD, -1)
    A.pill(img, "NEW!", int(W * 0.9), int(head * 1.12), 64 if sq else 76, fill=(255, 94, 126), tilt=8, text_rgb=(255, 255, 255))
    return img


def H03(sq):
    W, H = size(sq)
    img = A.bg((235, 250, 255), (70, 140, 230), rays=(255, 255, 255), centre=(0.6, 0.55), ray_alpha=55)
    A.dots(img, (255, 255, 255), 5, 30, 150, 6, 16)
    A.ground(img, W // 2, int(H * 1.02), int(W * 0.75), int(H * 0.2), (225, 240, 255), 255)
    ob = cut("lm_Camp_Snowy_FusionObservatory", H * (0.40 if sq else 0.52))
    A.hero(img, ob, int(W * (0.80 if sq else 0.83)), int(H * (0.62 if sq else 0.80)), rim=8)
    by = int(H * 0.97)
    A.hero(img, cut("c_ginger", H * 0.30), int(W * 0.14), by, rim=12)
    A.words(img, "+", 150, int(W * 0.275), by - int(H * 0.15), WHITE, 0)
    A.hero(img, cut("c_snow", H * 0.30, flip=False), int(W * 0.40), by, rim=12)
    A.words(img, "=", 150, int(W * 0.535), by - int(H * 0.15), WHITE, 0)
    glowdisc(img, int(W * 0.76), by - int(H * 0.24), int(H * 0.30), (255, 240, 150), 190)
    A.hero(img, cut("cat_WhiteTiger", H * (0.44 if sq else 0.50)), int(W * 0.76), by, rim=16, rim_rgb=(255, 221, 70), glow=(255, 240, 150))
    A.sparkles(img, [(int(W * 0.62), by - int(H * 0.42), 60, (255, 255, 255)), (int(W * 0.92), by - int(H * 0.30), 50, (255, 240, 150)), (int(W * 0.66), by - int(H * 0.08), 40, (255, 255, 255))])
    A.words(img, "FUSE CATS!", 190 if sq else 220, int(W * (0.5 if sq else 0.40)), 140, GOLD, -2)
    return img


def slide(img, pts, width, rgb=(70, 190, 255), edge=(255, 255, 255)):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for w, c in ((width + 44, (30, 60, 130, 255)), (width + 24, edge + (255,)), (width, rgb + (255,)), (width * 0.45, (150, 225, 255, 255))):
        d.line(pts, fill=c, width=int(w), joint="curve")
        for p in (pts[0], pts[-1]):
            d.ellipse([p[0] - w / 2, p[1] - w / 2, p[0] + w / 2, p[1] + w / 2], fill=c)
    img.alpha_composite(lay)


def H04(sq):
    W, H = size(sq)
    img = A.bg((255, 240, 190), (255, 120, 160), rays=(255, 255, 255), centre=(0.5, 0.5), ray_alpha=55)
    A.dots(img, (255, 255, 255), 9, 18, 110, 14, 50)
    pool = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(pool).ellipse([-W * 0.2, H * 0.80, W * 1.2, H * 1.5], fill=(90, 205, 240, 255)); img.alpha_composite(pool)
    A.hero(img, cut("lm_Camp_WaterPark_TicketBooth", H * 0.40), int(W * 0.85), int(H * 0.86), rim=8)
    n = 24; pts = []
    for i in range(n + 1):
        t = i / n
        pts.append((W * (-0.05 + 0.75 * t), H * (0.30 + 0.52 * t + 0.07 * math.sin(t * math.pi * 2))))
    slide(img, pts, H * 0.17)
    A.hero(img, cut("cat_Coaster", H * (0.42 if sq else 0.50)), int(W * 0.40), int(H * 0.80), rim=16, tilt=-14, glow=(255, 255, 255))
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)                 # the splash
    sx, sy = W * 0.70, H * 0.86
    for k in range(9):
        a = math.radians(200 + k * 17.5); r = H * (0.16 + 0.05 * (k % 3))
        x, y = sx + r * math.cos(a), sy + r * math.sin(a) * 0.9
        rr = H * (0.035 + 0.012 * (k % 2))
        d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(255, 255, 255, 255), outline=(30, 60, 130, 255), width=6)
    d.ellipse([sx - H * 0.2, sy - H * 0.05, sx + H * 0.2, sy + H * 0.07], fill=(255, 255, 255, 255), outline=(30, 60, 130, 255), width=6)
    img.alpha_composite(lay)
    A.words(img, "SPLASH!", 230 if sq else 250, int(W * (0.56 if sq else 0.62)), 150, GOLD, -3)
    return img


def H05(sq):
    W, H = size(sq)
    img = night((0.5, 0.6), (150, 70, 60), (30, 12, 40))
    glowdisc(img, W // 2, int(H * 0.62), int(H * 0.40), (255, 150, 50), 200)
    A.hero(img, cut("x_Phoenix", H * (0.62 if sq else 0.72)), W // 2 if sq else int(W * 0.36), int(H * 0.99), rim=14, rim_rgb=(255, 240, 200), glow=(255, 170, 60))
    if sq:
        A.words(img, "SECRET CAT!", 165, W // 2, 130, GOLD, -2)
        A.pill(img, "NEW!", int(W * 0.86), int(H * 0.30), 70, fill=(255, 94, 126), tilt=8, text_rgb=(255, 255, 255))
    else:
        A.words(img, "SECRET", 230, int(W * 0.72), int(H * 0.32), WHITE, -3); A.words(img, "CAT!", 290, int(W * 0.72), int(H * 0.60), GOLD, -3)
        A.pill(img, "NEW!", int(W * 0.90), int(H * 0.12), 76, fill=(255, 94, 126), tilt=8, text_rgb=(255, 255, 255))
    A.sparkles(img, [(int(W * 0.12), int(H * 0.3), 50, (255, 240, 150)), (int(W * 0.6), int(H * 0.88), 44, (255, 255, 255))])
    return img


def shade_cat(img, name, h, cx, bottom, flip=False):
    im = cut(name, h, flip)
    A.hero(img, sil(im), cx, bottom, rim=10, rim_rgb=(226, 214, 255), glow=(226, 214, 255), shadow=False)
    A.words(img, "?", int(h * 0.45), cx, bottom - int(h * 0.42), VIO, 0)


def H06(sq):
    W, H = size(sq)
    img = night((0.5, 0.62))
    by = int(H * 0.98)
    shade_cat(img, "sec_CafeGhost", H * 0.36, int(W * (0.15 if sq else 0.16)), by)
    shade_cat(img, "sec_Nebula", H * 0.36, int(W * (0.86 if sq else 0.84)), by, True)
    glowdisc(img, W // 2, int(H * 0.62), int(H * 0.36), (200, 160, 255), 190)
    A.hero(img, cut("x_Excalipurr", H * (0.58 if sq else 0.66)), W // 2, by, rim=14, glow=(230, 200, 255))
    if sq:
        A.words(img, "FIND THE", 140, W // 2, 105, WHITE, -2); A.words(img, "SECRET!", 190, W // 2, 265, GOLD, -2)
    else:
        A.words(img, "FIND THE SECRET!", 175, W // 2, 125, GOLD, -2)
    return img


def H07(sq):
    size(False)
    full = night((0.33, 0.36)); W, H = 1920, 1080
    g = Image.new("RGBA", full.size, (0, 0, 0, 0)); d = ImageDraw.Draw(g)
    for r, a in ((520, 40), (380, 70), (250, 110), (150, 150)):
        d.ellipse([1050 - r, 430 - r, 1050 + r, 430 + r], fill=(255, 120, 200, a))
    full.alpha_composite(g.filter(ImageFilter.GaussianBlur(60)))
    full.alpha_composite(Image.open(os.path.join(HERE, "cut", "rift_scene.png")).convert("RGBA"))
    if sq:
        full = full.crop((440, 0, 1520, 1080)).resize((1200, 1200), Image.LANCZOS); size(True)
        img = full
        A.hero(img, cut("r_ginger_b", 640), 400, 1170, rim=16, glow=(255, 220, 240), tilt=-4)
        A.words(img, "RACE THE", 140, 600, 100, WHITE, -2); A.words(img, "RIFT!", 220, 600, 270, GOLD, -2)
    else:
        img = full
        A.hero(img, cut("r_ginger_b", 600), 700, 1060, rim=16, glow=(255, 220, 240), tilt=-4)
        for i, y in enumerate((760, 820, 880, 940)):
            x0 = 230 + i * 30
            ImageDraw.Draw(img).rounded_rectangle([x0, y, x0 + 200 - i * 30, y + 16], 8, fill=(255, 255, 255, 230))
        A.words(img, "RACE THE", 150, 1430, 150, WHITE, -3); A.words(img, "RIFT!", 260, 1470, 370, GOLD, -3)
    A.sparkles(img, [(int(A.W * 0.93), int(A.H * 0.55), 54, (255, 255, 255)), (int(A.W * 0.08), int(A.H * 0.40), 40, (255, 240, 150))])
    return img


def H08(sq):
    W, H = size(sq)
    img = A.bg((255, 250, 235), (255, 170, 200), rays=(255, 255, 255), centre=(0.5, 0.6), ray_alpha=60)
    A.dots(img, (255, 255, 255), 7, 18, 120, 14, 50)
    by = int(H * 1.0)
    if sq:
        A.hero(img, cut("o_cream_shades", H * 0.36), int(W * 0.17), by, rim=12, tilt=4)
        A.hero(img, cut("o_smoke_bobble", H * 0.36, True), int(W * 0.84), by, rim=12, tilt=-4)
        A.hero(img, cut("o_calico_bobble", H * 0.60), W // 2, by + 20, rim=16, glow=(255, 255, 255))
        A.words(img, "DRESS UP!", 200, W // 2, 140, GOLD, -2)
    else:
        A.hero(img, cut("o_cream_shades", H * 0.46), int(W * 0.14), by, rim=12, tilt=4)
        A.hero(img, cut("o_smoke_bobble", H * 0.46, True), int(W * 0.62), by, rim=12, tilt=-4)
        A.hero(img, cut("o_calico_bobble", H * 0.74), int(W * 0.38), by + 20, rim=16, glow=(255, 255, 255))
        A.words(img, "DRESS", 230, int(W * 0.80), int(H * 0.36), WHITE, -3); A.words(img, "UP!", 300, int(W * 0.80), int(H * 0.62), GOLD, -3)
    A.heart(img, int(W * 0.08), int(H * 0.30), 70, (255, 120, 170))
    A.sparkles(img, [(int(W * 0.92), int(H * 0.86), 50, (255, 255, 255))])
    return img


ADS = {"H01": (H01, "RaiseADragon"), "H02": (H02, "3NewWorlds"), "H03": (H03, "FuseCats"), "H04": (H04, "Splash"),
       "H05": (H05, "SecretCatPhoenix"), "H06": (H06, "FindTheSecret"), "H07": (H07, "RaceTheRift"), "H08": (H08, "DressUp")}
if __name__ == "__main__":
    which = sys.argv[1:] or list(ADS)
    tiles = []
    for k in which:
        fn, nm = ADS[k]
        for sq in (False, True):
            img = fn(sq)
            A.save(img, "Ad_%s_%s_%s" % (k, nm, "1200x1200" if sq else "1920x1080"))
            tiles.append((k, sq, img.convert("RGB")))
    if len(which) == len(ADS):
        sh = Image.new("RGB", (4 * 490 + 10, 2 * (270 + 280 + 30) + 10), (40, 30, 60))
        for i, k in enumerate(ADS):
            x, y = 10 + (i % 4) * 490, 10 + (i // 4) * 580
            a = [t for t in tiles if t[0] == k and not t[1]][0][2]; b = [t for t in tiles if t[0] == k and t[1]][0][2]
            sh.paste(a.resize((480, 270), Image.LANCZOS), (x, y)); sh.paste(b.resize((280, 280), Image.LANCZOS), (x, y + 280)); sh.paste(a.resize((200, 112), Image.LANCZOS), (x + 285, y + 280))
        sh.save(os.path.join(A.OUT, "contact-sheet.png"))
