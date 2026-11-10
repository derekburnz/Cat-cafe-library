"""#2917 in-world thumbnails: text, a soft glow and rarity rim round the hero, a light vignette."""

import os
import sys

os.environ["STORE_OUT"] = os.environ.get("THUMB_OUT", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "out"))
_src4 = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "compose4.py")).read()
exec(_src4.split("def thumb_catchp")[0])

MYTH, LEG = hexc("FF5E7E")[:3], hexc("FFC94D")[:3]


def base(name, rim, glow=0.4):
    img = raw(name)
    img.alpha_composite(radial((W, H), (0, 0, 0, 0), (20, 10, 40, 110), center=(0.5, 0.5), reach=0.95))
    mask = raw(name.replace("_16x9", "_mask_16x9")).split()[3]
    g = Image.new("RGBA", img.size, (255, 255, 255, 0))
    g.putalpha(mask.filter(ImageFilter.MaxFilter(21)).filter(ImageFilter.GaussianBlur(26)).point(lambda v: int(v * glow)))
    img.alpha_composite(g)
    r = Image.new("RGBA", img.size, (*rim, 0))
    r.putalpha(mask.filter(ImageFilter.MaxFilter(11)).filter(ImageFilter.GaussianBlur(1.5)))
    img.alpha_composite(r)
    hero = raw(name)
    hero.putalpha(mask)
    img.alpha_composite(hero)
    return img


def gold_title(img, s, at, size=180, tilt=4):
    return title(img, s, LOGO, size, at, top=(255, 246, 110), bottom=(255, 170, 40), outline=(74, 30, 10),
                 stroke=24, tilt=tilt)


def t_alley():
    img = base("alley_16x9", MYTH)
    p = pts("alley_16x9")
    gold_title(img, "CATCH IT!", (0.25, 0.15))
    bangs(img, min(W - 120, p["cat_hi"][0] + 10), p["head_top"][1] + 210, size=170, tilt=-12)
    return save(img, "CatCafe_Thumb_CatchIt")


def t_cool():
    img = base("cool_16x9", MYTH)
    gold_title(img, "20 NEW CATS!", (0.24, 0.12), size=128, tilt=4)
    return save(img, "CatCafe_Thumb_CoolCats")


def t_pack():
    img = base("pack_16x9", MYTH)
    gold_title(img, "BACKPACK!", (0.24, 0.14), size=170)
    return save(img, "CatCafe_Thumb_Backpack")


def t_cafe():
    img = base("cafe_16x9", MYTH, glow=0.3)
    gold_title(img, "YOUR CAFE!", (0.24, 0.12), size=170)
    return save(img, "CatCafe_Thumb_CafeFlex")


if __name__ == "__main__":
    for f in (t_alley, t_cool, t_pack, t_cafe):
        if len(sys.argv) < 2 or f.__name__ in sys.argv[1:]:
            f()
