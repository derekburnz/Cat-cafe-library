"""Game icon options for the update (512 px): A the wizard cat, B a Mythical rising from the pool with Sorrel,
C the same with an UPDATE! tag. python3 compose_icon.py"""
import os

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

import compose as C
import compose2 as C2

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")


def finish(sq, name, tag=None):
    sq = sq.convert("RGBA")
    n = sq.width
    v = Image.new("L", (n, n), 0)
    ImageDraw.Draw(v).ellipse([-n * 0.25, -n * 0.25, n * 1.25, n * 1.25], fill=255)
    v = v.filter(ImageFilter.GaussianBlur(n * 0.12)).point(lambda x: 255 - x)
    sq.paste(Image.new("RGBA", (n, n), (30, 10, 60, 255)), (0, 0), v.point(lambda x: int(x * 0.6)))
    if tag:
        f = ImageFont.truetype(C.LUCKY, int(n * 0.19))
        C.put(sq, C.grad_text(tag, f, (255, 248, 130), (255, 168, 40), int(n * 0.022), (74, 30, 10)), n * 0.5, n * 0.87, 4)
    big = sq.resize((1024, 1024), Image.LANCZOS).convert("RGB")
    small = sq.resize((512, 512), Image.LANCZOS).convert("RGB")
    os.makedirs(OUT, exist_ok=True)
    small.save(os.path.join(OUT, name + ".png"))
    big.save(os.path.join(OUT, name + "_1024.png"))
    print("wrote", name)
    return small


def sage():
    img = Image.open(os.path.join(HERE, "i_sage.png")).convert("RGBA")
    img = ImageEnhance.Color(ImageEnhance.Brightness(img).enhance(1.12)).enhance(1.12)
    n = img.width
    for (x, y, s, rgb) in ((0.2, 0.2, 46, (255, 240, 150)), (0.83, 0.62, 40, (255, 255, 255)), (0.14, 0.62, 34, (190, 150, 255)),
                           (0.7, 0.16, 30, (255, 255, 255)), (0.88, 0.86, 28, (255, 240, 150))):
        C.sparkle(img, x * n, y * n, s, rgb)
    return img


def pool_pair():
    img, bx = C2.pool("t_traits.png", "left", dark=0)
    side = 1040
    x0 = 640
    return img.crop((x0, 20, x0 + side, 20 + side))


if __name__ == "__main__":
    a = finish(sage(), "CatCafe_Icon_G_WizardCat")
    b = finish(pool_pair(), "CatCafe_Icon_H_MysticPool")
    c = finish(pool_pair(), "CatCafe_Icon_I_MysticPoolUpdate", tag="UPDATE!")
    cur = Image.open("/home/user/Cat-Cafe/docs/growth/store-art/2026-11-03-icons/CatCafe_Icon_D_RainbowPounce.png").convert("RGB")
    sh = Image.new("RGB", (512 * 4 + 50, 512 + 20 + 150 + 70), (245, 236, 226))
    d = ImageDraw.Draw(sh)
    f = ImageFont.truetype(C.LILITA, 44)
    for i, (im, label) in enumerate(((cur, "Now"), (a, "A  Wizard cat"), (b, "B  Mystic Pool"), (c, "C  Pool + UPDATE!"))):
        x = 10 + i * 522
        sh.paste(im, (x, 10))
        d.text((x + 256, 560), label, font=f, fill=(74, 30, 10), anchor="mm")
        sh.paste(im.resize((150, 150), Image.LANCZOS), (x + 181, 600))
    sh.save(os.path.join(HERE, "sheet_icons.png"))
