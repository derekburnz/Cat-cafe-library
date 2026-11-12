"""Better game icon for the 2026-11-12 update (Derek 12:22 UTC: the icon "doesn't show much right now about the
trait rolling"). Three options, 1080 square, saved at 512 and 1024. python3 icon2.py"""
import math
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from ads import *  # noqa

N = 1080
RAR = ((154, 160, 166), (76, 175, 80), (63, 143, 224), (244, 196, 48), (176, 79, 224))
MYTH = ((255, 220, 255), (214, 110, 255), (50, 14, 90))


def canvas(inner, outer, cy=0.5, rays=(255, 255, 255), a=70):
    return bg(inner, outer, rays=rays, centre=(0.5, cy), ray_alpha=a).crop((420, 0, 1500, 1080))


def orb(img, x, y, r, rgb, glow=False):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    if glow:
        g = Image.new("RGBA", img.size, (0, 0, 0, 0))
        ImageDraw.Draw(g).ellipse([x - r * 1.9, y - r * 1.9, x + r * 1.9, y + r * 1.9], fill=(255, 255, 255, 210))
        img.alpha_composite(g.filter(ImageFilter.GaussianBlur(r * 0.45)))
    d.ellipse([x - r - 10, y - r - 10, x + r + 10, y + r + 10], fill=(40, 16, 70, 255))
    d.ellipse([x - r, y - r, x + r, y + r], fill=rgb + (255,))
    d.ellipse([x - r * 0.62, y - r * 0.7, x - r * 0.1, y - r * 0.25], fill=(255, 255, 255, 190))
    img.alpha_composite(lay)


def pool(img, cx, cy, rx, ry, rgb=(190, 96, 240)):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.ellipse([cx - rx - 12, cy - ry - 12, cx + rx + 12, cy + ry + 46], fill=(40, 16, 70, 255))
    d.ellipse([cx - rx, cy - ry + 30, cx + rx, cy + ry + 34], fill=(178, 164, 158, 255))
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=(240, 230, 216, 255))
    k = 0.8
    d.ellipse([cx - rx * k - 8, cy - ry * k - 8, cx + rx * k + 8, cy + ry * k + 8], fill=(40, 16, 70, 255))
    d.ellipse([cx - rx * k, cy - ry * k, cx + rx * k, cy + ry * k], fill=rgb + (255,))
    d.ellipse([cx - rx * 0.55, cy - ry * 0.5, cx + rx * 0.55, cy + ry * 0.45], fill=(236, 190, 255, 255))
    for a in range(0, 360, 45):                                         # stone joints
        x, y = cx + rx * 0.9 * math.cos(math.radians(a + 20)), cy + ry * 0.9 * math.sin(math.radians(a + 20))
        d.line([x - 14 * math.cos(math.radians(a + 20)) * 3, y - ry * 0.1 * math.sin(math.radians(a + 20)) * 3,
                x + 14 * math.cos(math.radians(a + 20)) * 3, y + ry * 0.1 * math.sin(math.radians(a + 20)) * 3], fill=(150, 130, 130, 255), width=6)
    img.alpha_composite(lay)


def splash(img, cx, cy, rx, rgb=(214, 150, 255)):
    for i, (dx, dy, r) in enumerate(((-1.0, -0.2, 34), (-0.8, -0.75, 24), (1.0, -0.25, 34), (0.82, -0.8, 22), (-1.2, -0.55, 16), (1.22, -0.6, 16))):
        orb(img, cx + dx * rx, cy + dy * rx * 0.6, r, rgb)


def card(img, cx, cy, top, bottom, k=1.0, tilt=-5, rgb=(176, 79, 224)):
    f1, f2 = ImageFont.truetype(C.LUCKY, int(92 * k)), ImageFont.truetype(C.LILITA, int(84 * k))
    d = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    w = int(max(d.textlength(top, font=f1), d.textlength(bottom, font=f2))) + int(90 * k)
    h1, h = int(130 * k), int(250 * k)
    lay = Image.new("RGBA", (w + 40, h + 50), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
    ld.rounded_rectangle([12, 22, w + 30, h + 40], 44, fill=(20, 8, 40, 150))
    ld.rounded_rectangle([0, 0, w + 24, h + 24], 44, fill=C.INK)
    ld.rounded_rectangle([12, 12, w + 12, h + 12], 34, fill=rgb)
    ld.rounded_rectangle([12, 12 + h1, w + 12, h + 12], 34, fill=(255, 244, 250))
    ld.rectangle([12, 12 + h1, w + 12, 12 + h1 + 34], fill=(255, 244, 250))
    ld.text((w / 2 + 12, 12 + h1 / 2 + 4), top, font=f1, fill=(255, 255, 255), anchor="mm", stroke_width=int(8 * k), stroke_fill=(60, 14, 100))
    ld.text((w / 2 + 12, 12 + h1 + (h - h1) / 2), bottom, font=f2, fill=C.INK, anchor="mm")
    C.put(img, lay, cx, cy, tilt)


def steps(img, pts, r0=40, r1=78):
    """The pool's colour steps as a row of orbs that grow to the Mythic one."""
    for i, ((x, y), rgb) in enumerate(zip(pts, RAR)):
        orb(img, x, y, int(r0 + (r1 - r0) * i / 4), rgb, glow=(i == 4))


def A(tag=True):
    """A Mythical cat pops out of the glowing pool under the five colour steps, with a Mythic trait card."""
    img = canvas((255, 226, 255), (120, 60, 200), 0.56, a=90)
    pool(img, 540, 800, 470, 150)
    hero(img, cut("s_king", 640), 500, 850, rim=16, glow=(255, 235, 255), tilt=-4)
    splash(img, 520, 830, 330)
    steps(img, [(110, 330), (270, 200), (460, 120), (670, 110), (900, 200)])
    card(img, 760, 520, "MYTHIC!", "Trait", 0.95, tilt=6)
    if tag:
        words(img, "NEW TRAITS!", 170, 540, 975, GOLD, 3)
    sparkles(img, [(90, 560, 60, WHT), (1000, 420, 50, YEL), (990, 720, 44, WHT)])
    return img


def B():
    """Sage Sorrel and a cat at the pool under the colour steps, with a ROLL A TRAIT call."""
    img = canvas((250, 226, 255), (96, 60, 190), 0.56, a=80)
    pool(img, 430, 790, 420, 140)
    hero(img, cut("s_balloon", 560), 410, 830, rim=14, glow=(255, 235, 255), tilt=-3)
    splash(img, 420, 810, 290)
    hero(img, cut("sage", 600), 870, 900, rim=14, glow=(255, 240, 200))
    steps(img, [(90, 300), (230, 170), (410, 100), (610, 90), (830, 150)], 40, 74)
    words(img, "ROLL A TRAIT!", 150, 540, 985, GOLD, 3)
    sparkles(img, [(70, 560, 56, WHT), (1020, 330, 46, YEL)])
    return img


def Cc():
    """One big cat face with three trait cards fanned around it: reads at the smallest tile."""
    img = canvas((255, 240, 200), (255, 130, 190), 0.5, a=90)
    hero(img, cut("s_comet", 700), 540, 900, rim=18, glow=(255, 255, 220))
    card(img, 250, 250, "RARE", "Lucky Bowl", 0.62, tilt=-10, rgb=RAR[2])
    card(img, 800, 190, "LEGENDARY", "Prodigy", 0.62, tilt=8, rgb=(232, 170, 20))
    card(img, 760, 640, "MYTHIC!", "Star Sage", 0.8, tilt=-6)
    words(img, "CAT TRAITS!", 170, 540, 975, GOLD, 3)
    sparkles(img, [(90, 520, 60, WHT), (1000, 420, 50, YEL)])
    return img


def out(img, name):
    for n in (512, 1024):
        img.convert("RGB").resize((n, n), Image.LANCZOS).save(os.path.join(OUT, "%s%s.png" % (name, "" if n == 512 else "_1024")))
    return img.convert("RGB").resize((512, 512), Image.LANCZOS)


if __name__ == "__main__":
    ims = [out(A(), "CatCafe_Icon_J_TraitRoll"), out(B(), "CatCafe_Icon_K_RollATrait"), out(Cc(), "CatCafe_Icon_L_TraitCards")]
    out(A(False), "CatCafe_Icon_J_TraitRoll_base")
    sh = Image.new("RGB", (512 * 3 + 40, 512 + 20), (245, 236, 226))
    for i, im in enumerate(ims):
        sh.paste(im, (10 + i * 522, 10))
    sh.save(os.path.join(OUT, "icon2_try.png"))
