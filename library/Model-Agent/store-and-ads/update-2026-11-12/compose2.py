"""Update thumbnails (#3417) and ad drafts (#3418): words, glow and sparkles over render.py's pool shots, and the
Mouse Dash pictures built from the game's own arcade art (big.py renders it at 1024).
python3 compose2.py [t_traits t_mouse a_traits a_mouse a_power]"""
import os
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

import compose as C

HERE = os.path.dirname(os.path.abspath(__file__))
BIG = os.environ.get("EV_BIG", os.path.join(HERE, "..", "md2", "big"))
OUT = os.path.join(HERE, "out")
W, H = C.W, C.H
GOLD = ((255, 248, 130), (255, 168, 40), (74, 30, 10))
WHITE = ((255, 255, 255), (214, 170, 255), C.INK)
MYTH = ((255, 170, 190), (255, 94, 126), (70, 14, 40))
BROWN = (74, 30, 10)


def words(img, text, size, cx, cy, style=GOLD, tilt=4, font=None, stroke=None):
    f = ImageFont.truetype(font or C.LUCKY, size)
    C.put(img, C.grad_text(text, f, style[0], style[1], stroke or max(8, size // 8), style[2]), cx, cy, tilt)


def pool(raw, side, dark=150):
    """The pool shot with a darker side for the words ('left' or 'right'), the hero's glow and rim, and sparkles."""
    img = Image.open(os.path.join(HERE, raw)).convert("RGBA").resize((W, H), Image.LANCZOS)
    mask = Image.open(os.path.join(HERE, raw.replace(".png", "_mask.png"))).convert("RGBA").resize((W, H), Image.LANCZOS).split()[3]
    hero = img.copy()
    hero.putalpha(mask)
    shade = Image.new("L", (W, H), 0)
    sd = ImageDraw.Draw(shade)
    for x in range(W):
        u = x / W if side == "left" else 1 - x / W
        sd.line([(x, 0), (x, H)], fill=int(dark * max(0.0, 1 - u / 0.55) ** 1.3))
    img.paste(Image.new("RGBA", (W, H), (26, 10, 56, 255)), (0, 0), shade)
    g = Image.new("RGBA", (W, H), (255, 190, 255, 0))
    g.putalpha(mask.filter(ImageFilter.MaxFilter(31)).filter(ImageFilter.GaussianBlur(40)).point(lambda v: int(v * 0.75)))
    img.alpha_composite(g)
    rim = Image.new("RGBA", (W, H), (255, 255, 255, 0))
    rim.putalpha(mask.filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.GaussianBlur(1.5)))
    img.alpha_composite(rim)
    img.alpha_composite(hero)
    bx = mask.getbbox()
    cx, top = (bx[0] + bx[2]) / 2, bx[1]
    hw = (bx[2] - bx[0]) / 2
    for (dx, dy, s, rgb) in ((-1.25, 90, 48, (255, 240, 150)), (1.2, 40, 58, (255, 255, 255)), (-1.1, 420, 36, (190, 150, 255)),
                             (1.3, 380, 42, (255, 240, 150)), (1.0, 640, 32, (190, 150, 255)), (-1.35, 640, 28, (255, 255, 255))):
        C.sparkle(img, cx + dx * hw, top + dy, s, rgb)
    return img, bx


def badge(img, cx, cy, top, bottom, tilt=-4):
    """A trait card: the rarity word on a dark pill over the trait's name."""
    f1, f2 = ImageFont.truetype(C.LUCKY, 54), ImageFont.truetype(C.LILITA, 66)
    d = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    w = int(max(d.textlength(top, font=f1), d.textlength(bottom, font=f2))) + 90
    h = 200
    lay = Image.new("RGBA", (w + 20, h + 30), (0, 0, 0, 0))
    ld = ImageDraw.Draw(lay)
    ld.rounded_rectangle([6, 14, w + 13, h + 23], 34, fill=(20, 8, 40, 150))
    ld.rounded_rectangle([0, 0, w + 7, h + 9], 34, fill=C.INK)
    ld.rounded_rectangle([8, 8, w - 1, h + 1], 28, fill=(255, 94, 126))
    ld.rounded_rectangle([8, 92, w - 1, h + 1], 28, fill=(255, 244, 250))
    ld.rectangle([8, 92, w - 1, 120], fill=(255, 244, 250))
    ld.text(((w + 8) / 2, 54), top, font=f1, fill=(255, 255, 255), anchor="mm", stroke_width=5, stroke_fill=(120, 20, 60))
    ld.text(((w + 8) / 2, 150), bottom, font=f2, fill=C.INK, anchor="mm")
    C.put(img, lay, cx, cy, tilt)


def logo(img, cx, cy, size=64):
    words(img, "CATCH A CAT CAFE", size, cx, cy, ((255, 255, 255), (255, 232, 200), BROWN), tilt=0, font=C.LILITA, stroke=10)


def save(img, name):
    os.makedirs(OUT, exist_ok=True)
    p = os.path.join(OUT, name + ".png")
    img.convert("RGB").save(p, optimize=True)
    print("wrote", p, os.path.getsize(p))


def art(n, size, rot=0):
    im = Image.open(os.path.join(BIG, f"CatCafe_Icon_Arcade_{n}.png")).convert("RGBA").resize((size, size), Image.LANCZOS)
    return im.rotate(rot, resample=Image.BICUBIC, expand=True) if rot else im


def cellar():
    b = Image.open(os.path.join(BIG, "CatCafe_Icon_Arcade_Backdrop.png")).convert("RGBA")
    k = W / b.width
    b = b.resize((W, int(b.height * k)), Image.LANCZOS)
    y = (b.height - H) // 2
    img = b.crop((0, y, W, y + H))
    v = Image.new("L", (W, H), 0)
    vd = ImageDraw.Draw(v)
    for i in range(40):
        vd.rectangle([0, H - 1 - i * 12, W, H - i * 12 + 12], fill=0)
    edge = Image.new("L", (W, H), 0)
    ed = ImageDraw.Draw(edge)
    ed.rectangle([0, 0, W, 330], fill=120)
    edge = edge.filter(ImageFilter.GaussianBlur(120))
    img.paste(Image.new("RGBA", (W, H), (26, 10, 56, 255)), (0, 0), edge)
    return img


def at(img, im, cx, cy):
    img.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))


def hole(img, cx, cy, size, who=None, rise=0.22, who_k=1.0):
    at(img, art("Hole", size), cx, cy)
    if who:
        at(img, art(who, int(size * who_k)), cx, cy - size * rise)
    at(img, art("HoleFront", size), cx, cy)


def t_traits():
    img, bx = pool("t_traits.png", "left")
    words(img, "NEW!", 120, 230, 120, WHITE)
    words(img, "CAT", 210, 270, 295)
    words(img, "TRAITS!", 172, 360, 480)
    badge(img, 360, 740, "MYTHIC TRAIT", "Cosmic Fortune")
    save(img, "CatCafe_Thumb_6_CatTraits")


def a_traits():
    img, bx = pool("a_traits.png", "right", dark=175)
    words(img, "ROLL FOR A", 124, 1440, 130, WHITE, tilt=-4)
    words(img, "MYTHIC", 210, 1440, 300, MYTH, tilt=-4)
    words(img, "TRAIT!", 210, 1450, 500, tilt=-4)
    words(img, "1 IN 100", 150, 1470, 715, WHITE, tilt=-4)          # trait-station.md: Mythic is a 1% roll
    logo(img, 1500, 990)
    save(img, "Ad_08_MythicTrait_v2")


def a_power():
    img, bx = pool("raw.png", "left", dark=165)
    words(img, "POWER UP", 170, 480, 200)
    words(img, "YOUR CATS!", 170, 500, 390, WHITE)
    badge(img, 420, 640, "LEGENDARY TRAIT", "Golden Whiskers")
    logo(img, 1560, 1010, 58)
    save(img, "Ad_10_PowerUpCats")


def hearts(img, x, y, size=120):
    for i in range(3):
        at(img, art("Heart", size), x + i * (size * 0.95), y)


def t_mouse():
    img = cellar()
    hole(img, 330, 860, 470, "Kitten", 0.2)
    hole(img, 1560, 870, 470, "GoldMouse", 0.2)
    hole(img, 950, 800, 700, "Mouse", 0.2)
    at(img, art("Paw", 620, -24), 1330, 330)
    words(img, "MOUSE DASH!", 190, 640, 170)
    words(img, "NEW ARCADE GAME", 92, 540, 335, WHITE, font=C.LILITA, stroke=14)
    hearts(img, 1500, 90)
    save(img, "CatCafe_Thumb_7_MouseDash")


def a_mouse():
    img = cellar()
    hole(img, 1500, 830, 560, "Kitten", 0.2)
    hole(img, 620, 800, 760, "GoldMouse", 0.2)
    at(img, art("PawBop", 600, 20), 300, 330)
    words(img, "BOP THE MICE!", 190, 1180, 150, tilt=-3)
    words(img, "DON'T WAKE THE KITTEN", 84, 1300, 320, WHITE, tilt=-3, font=C.LILITA, stroke=14)
    logo(img, 1500, 1010, 58)
    save(img, "Ad_09_MouseDash")


if __name__ == "__main__":
    for f in (t_traits, t_mouse, a_traits, a_mouse, a_power):
        if len(sys.argv) < 2 or f.__name__ in sys.argv[1:]:
            f()
