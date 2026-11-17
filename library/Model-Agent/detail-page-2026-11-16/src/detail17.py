"""Five Experience Detail Page pictures (second set, Derek 21:58 UTC: decor, new areas, collecting, catching, cats as waiters), 1920x1080 (Derek 2026-11-16 21:30 UTC: "show what the game is about while
looking fun and good but not clickbaiting"). Each shows one real part of the game with real models: how you catch,
the collection, the cannon, the Cat Arcade and the Secret cats. Not in the 3 NEW WORLDS style, no worlds picture.
Cut-outs: dp/ (cut.py), cut17/, the real bacon (bacon_real.py), arcade art from exports/icons."""
import os
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter
import ads as A
import kit17 as K
OUT = os.environ["HOME_OUT"]
W, H = 1920, 1080
A.W, A.H = W, H
GOLD, WHITE, HOT, VIO, PINK, SKY, MINT = A.GOLD, A.WHITE, A.HOT, A.VIO, A.PINK, A.SKY, A.MINT
HERE = os.path.dirname(os.path.abspath(__file__))
dp = lambda n, h=None, w=None, flip=False: K.pop(K.cutp(n, h, w, flip, folder="dp"), 1.15, 1.06)
big = lambda n, h, flip=False: K.pop(K.cutp(n, h, flip=flip))
ICONS = "/home/claude/Cat-Cafe/assets/cat-cafe/exports/icons"
art = lambda n, size: Image.open(os.path.join(ICONS, f"CatCafe_Icon_Arcade_{n}.png")).convert("RGBA").resize((size, size), Image.LANCZOS)
INK = K.INK


def bacon(name, h):
    im = Image.open(os.path.join(HERE, name + ".png")).convert("RGBA")
    im = K.pop(im.crop(im.getbbox()), 1.15, 1.1)
    return im.resize((int(im.width * h / im.height), h), Image.LANCZOS)


def arrow(img, x0, x1, y, t=46, fill=(255, 255, 255)):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for off, col in ((10, INK + (255,)), (0, fill + (255,))):
        g = 12 if off else 0
        d.polygon([(x0 - g, y - t // 2 - g + off), (x1 - t * 1.4, y - t // 2 - g + off), (x1 - t * 1.4, y - t * 1.25 - g * 1.6 + off),
                   (x1 + g * 1.6, y + off), (x1 - t * 1.4, y + t * 1.25 + g * 1.6 + off), (x1 - t * 1.4, y + t // 2 + g + off),
                   (x0 - g, y + t // 2 + g + off)], fill=col)
    img.alpha_composite(lay)


def num(img, n, cx, cy, r=62, fill=(255, 214, 70)):
    d = ImageDraw.Draw(img)
    d.ellipse([cx - r - 8, cy - r - 2, cx + r + 8, cy + r + 16], fill=INK + (255,))
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fill + (255,))
    A.words(img, str(n), int(r * 1.5), cx, cy + 4, WHITE, 0)


def d1():
    """How you play: fill the bowl, a cat comes, catch it with your net."""
    img = A.bg((225, 250, 255), (70, 170, 240), rays=(255, 255, 255), centre=(0.5, 0.6), ray_alpha=55)
    A.ground(img, 960, 1040, 1500, 190, (120, 205, 120))
    A.words(img, "FILL THE BOWL,", 150, 960, 105, WHITE, 0)
    A.words(img, "CATCH THE CAT!", 190, 960, 265, GOLD, 0)
    bowl = dp("bowl", w=430)
    A.hero(img, bowl, 330, 960, rim=12)
    d = ImageDraw.Draw(img)                                             # kibble in the bowl
    for i, (dx, dy) in enumerate(((-90, 0), (-40, -22), (10, -4), (60, -24), (100, 2), (-10, 22), (48, 20), (-64, 24))):
        x, y = 330 + dx, 960 - int(bowl.height * 0.62) + dy
        d.ellipse([x - 26, y - 20, x + 26, y + 20], fill=(150, 90, 50, 255), outline=INK + (255,), width=5)
    A.hero(img, big("cat_Comet", 520), 960, 985, rim=14, glow=(255, 250, 220))
    A.hero(img, bacon("real_net", 540), 1590, 1040, rim=14, rim_rgb=INK, shadow=True)
    arrow(img, 590, 720, 800); arrow(img, 1210, 1340, 800)
    for n, x, t in ((1, 330, "ADD FOOD"), (2, 960, "A CAT COMES"), (3, 1590, "CATCH IT!")):
        num(img, n, x - 250 if n != 3 else x - 230, 440)
        A.pill(img, t, x + 20, 440, 62)
    return img


def d2():
    """The collection: many different cats, the count true (110+)."""
    img = K.burst((W, H), (0.5, 0.62), (255, 245, 190), (255, 120, 150), n=18, alpha=60)
    A.dots(img, (255, 255, 255), 31, 26, 60)
    A.ground(img, 960, 1060, 1500, 170, (255, 205, 215))
    back = [("cat_Wisp", 300, 250), ("cat_Aurora", 320, 560), ("cat_Sphinx", 320, 1360), ("cat_Midnight", 300, 1670)]
    for n, h, x in back:
        A.hero(img, big(n, h, flip=x > 960), x, 860, rim=10)
    front = [("cat_Neon", 400, 400), ("cat_JadeGuardian", 400, 1520), ("cat_Balloon", 440, 700), ("cat_KingCroissant", 440, 1220)]
    for n, h, x in front:
        A.hero(img, big(n, h, flip=x > 960), x, 1010, rim=12)
    A.hero(img, big("big_Excalipurr", 560), 960, 1040, rim=14, glow=(255, 240, 170))
    A.words(img, "COLLECT", 170, 500, 135, WHITE, 0)
    A.words(img, "110+ CATS!", 190, 1270, 135, GOLD, 0)
    A.pill(img, "FILL YOUR CAT INDEX", 960, 320, 66, tilt=-2)
    A.sparkles(img, [(170, 420, 80, (255, 255, 255)), (1760, 400, 90, (255, 255, 255))])
    return img


ar = lambda n, h=None, w=None, flip=False: K.pop(K.cutp(n, h, w, flip, folder="dp/areas"), 1.12, 1.05)


def room(wall0, wall1, floor0, floor1, horizon=640):
    """A cafe room: a wall, a skirting board and a checker floor."""
    img = A.bg(wall0, wall1, centre=(0.5, 0.35))
    d = ImageDraw.Draw(img)
    d.rectangle([0, horizon, W, H], fill=floor0 + (255,))
    n = 12
    for r in range(6):
        y0 = horizon + (H - horizon) * (r / 6) ** 1.5; y1 = horizon + (H - horizon) * ((r + 1) / 6) ** 1.5
        for c in range(-n, n * 2):
            if (r + c) % 2:
                continue
            f = lambda y, c=c: 960 + (c - n / 2) * (W / n) * (0.55 + 0.9 * (y - horizon) / (H - horizon))
            g = lambda y, c=c: 960 + (c + 1 - n / 2) * (W / n) * (0.55 + 0.9 * (y - horizon) / (H - horizon))
            d.polygon([(f(y0), y0), (g(y0), y0), (g(y1), y1), (f(y1), y1)], fill=floor1 + (255,))
    d.rectangle([0, horizon - 26, W, horizon], fill=(255, 255, 255, 255))
    d.rectangle([0, horizon - 4, W, horizon + 4], fill=INK + (255,))
    return img


def coin(img, cx, cy, r):
    d = ImageDraw.Draw(img)
    d.ellipse([cx - r - 7, cy - r - 3, cx + r + 7, cy + r + 13], fill=INK + (255,))
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 205, 60, 255))
    d.ellipse([cx - r * 0.68, cy - r * 0.68, cx + r * 0.68, cy + r * 0.68], fill=(255, 232, 120, 255))


def shot(name, zoom=1.0, cx=0.5, cy=0.5):
    """A render from inroom.py (a camera inside the real cafe), cropped to 16:9 and filled to the frame."""
    im = Image.open(os.path.join(HERE, "dp", name + ".png")).convert("RGB")
    w, h = im.width / zoom, im.height / zoom
    x0 = min(max(0, im.width * cx - w / 2), im.width - w); y0 = min(max(0, im.height * cy - h / 2), im.height - h)
    im = im.crop((int(x0), int(y0), int(x0 + w), int(y0 + h))).resize((W, H), Image.LANCZOS)
    im = ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.18)).enhance(1.06)
    return im.convert("RGBA")


def d3():
    """Decorating: the real cafe's back wall with real decor along it (cat tree, fireplace, cat bed, jukebox,
    booth, lemon tree, cushions, fish tank) and cats using it. Rendered inside the cafe by inroom.py."""
    img = shot("in_decor")
    A.shade(img, "top", dark=120, span=0.3) if False else None
    A.words(img, "DECORATE", 150, 450, 105, WHITE, 0)
    A.words(img, "YOUR CAFE!", 160, 1340, 107, GOLD, 0)
    return img


def d6():
    """The three new areas in one view: their real gates and one cat from each, the bacon running in."""
    img = A.bg((255, 245, 215), (90, 170, 250), centre=(0.5, 0.7))
    d = ImageDraw.Draw(img)
    for cx, cy, k in ((300, 330, 0.8), (1650, 300, 0.9), (980, 380, 0.6)):
        for dx, dy, r in ((-90, 20, 60), (0, 0, 85), (95, 22, 62), (0, 40, 70)):
            d.ellipse([cx + (dx - r) * k, cy + (dy - r) * k, cx + (dx + r) * k, cy + (dy + r) * k], fill=(255, 255, 255, 230))
    for x, col in ((330, (226, 240, 255)), (960, (120, 215, 235)), (1590, (205, 180, 135))):       # each area's ground
        A.ground(img, x, 1060, 420, 230, col)
    for x, g, cat, flip in ((330, "lm_Snowy_Gate", "cat_WhiteTiger", False), (960, "lm_WaterPark_Gate", "cat_Coaster", False),
                            (1590, "lm_Castle_Gate", "cat_DragonKnight", True)):
        A.hero(img, ar(g, w=560), x, 880, rim=8, shadow=False)
        A.hero(img, ar(cat, 330, flip=flip), x + (60 if not flip else -60), 1030, rim=12)
    A.hero(img, bacon("real_run", 340), 1275, 1060, rim=12, rim_rgb=INK)
    A.words(img, "EXPLORE", 150, 430, 120, WHITE, 0)
    A.words(img, "NEW AREAS!", 160, 1300, 122, GOLD, 0)
    A.pill(img, "NEW CATS IN EVERY AREA", 960, 300, 62, tilt=-2)
    return img


def d7():
    """Cats working in the cafe, no text (Derek 22:14 UTC): a cat on the counter making the food, a cat carrying a
    cake on a tray on its head, and the rich customer at a table tipping coins. Rendered inside the cafe by inroom.py."""
    img = shot("in_serve", zoom=1.12, cx=0.5, cy=0.56)
    # the coins are real 3D gold cat coins in the render (inroom.py IN_COINS); here only their glints
    A.sparkles(img, [(470, 255, 46, (255, 255, 255)), (585, 150, 60, (255, 255, 255)), (700, 250, 40, (255, 250, 200)),
                     (820, 165, 70, (255, 255, 255)), (1290, 330, 56, (255, 255, 255))])
    return img


def d4():
    """The Cat Arcade and its game Mouse Dash, drawn with the game's own arcade art."""
    bd = art("Backdrop", W); y0 = (bd.height - H) // 2
    img = ImageEnhance.Brightness(bd.crop((0, y0, W, y0 + H)).filter(ImageFilter.GaussianBlur(5))).enhance(0.75)
    K.glow(img, 520, 620, 520, (255, 190, 230), 150)
    A.hero(img, dp("cabinet", w=900), 520, 1040, rim=12, glow=(255, 200, 240))
    A.words(img, "CAT ARCADE!", 190, 1330, 130, HOT, -3)
    size = 360
    for i, (n, x, y) in enumerate((("Mouse", 1060, 640), ("GoldMouse", 1380, 560), ("Mouse", 1700, 640))):
        for layer, dy in (("Hole", 0), (n, -int(size * 0.2)), ("HoleFront", 0)):
            img.alpha_composite(art(layer, size), (x - size // 2, y - size // 2 + dy))
    paw = art("PawBop", 330).rotate(-12, expand=True, resample=Image.BICUBIC)
    img.alpha_composite(paw, (1500, 250))
    A.pill(img, "BOP THE MICE!", 1220, 900, 76, tilt=-3)
    A.pill(img, "DAILY PRIZES", 1650, 990, 60, fill=(255, 220, 90), tilt=3)
    return img


def shape(im):
    """A cat not found yet: its dark shape, as the Index shows it."""
    a = im.split()[3]
    out = Image.new("RGBA", im.size, (26, 16, 60, 255)); out.putalpha(a)
    return out


def d5():
    """Secret cats: three shown, two as the dark shapes the Index shows before you find them."""
    img = A.bg((150, 90, 230), (30, 14, 80), rays=(255, 220, 140), centre=(0.5, 0.62), ray_alpha=40)
    A.stars(img, 21, 90, 700)
    A.ground(img, 960, 1070, 1500, 160, (60, 34, 130))
    for n, h, x in (("big_Djinn", 330, 190), ("big_Phoenix", 330, 1730)):
        im = shape(K.cutp(n, h, flip=x > 960))
        A.hero(img, im, x, 930, rim=8, rim_rgb=(190, 150, 255))
        A.words(img, "?", 150, x, 930 - h // 2, WHITE, 0)
    A.hero(img, dp("moonstag", h=470), 520, 1010, rim=12, glow=(170, 210, 255))
    A.hero(img, dp("nebula", h=470, flip=True), 1400, 1010, rim=12, glow=(220, 150, 255))
    A.hero(img, big("big_Excalipurr", 600), 960, 1045, rim=14, glow=(255, 225, 120))
    A.words(img, "SECRET CATS!", 210, 960, 140, GOLD, 0)
    A.pill(img, "CAN YOU FIND THEM ALL?", 960, 330, 66, tilt=-2)
    A.sparkles(img, [(300, 420, 80, (255, 255, 255)), (1640, 440, 90, (255, 240, 170))])
    return img


ALL = {"1_DecorateYourCafe": d3, "2_ExploreNewAreas": d6, "3_Collect110Cats": d2, "4_CatchCats": d1, "5_CatsServeFood": d7}
if __name__ == "__main__":
    ims = []
    for name, f in ALL.items():
        im = f().convert("RGB"); ims.append(im)
        im.save(os.path.join(OUT, f"CatCafe_DetailPage_{name}_1920x1080.png"))
    w, h = 960, 540
    sheet = Image.new("RGB", (w * 2 + 60, h * 3 + 80), (24, 26, 32))
    for i, im in enumerate(ims):
        sheet.paste(im.resize((w, h), Image.LANCZOS), (20 + (i % 2) * (w + 20), 20 + (i // 2) * (h + 20)))
    sheet.save(os.path.join(OUT, "DRAFT_SHEET_detail_page_5.jpg"), quality=90)
