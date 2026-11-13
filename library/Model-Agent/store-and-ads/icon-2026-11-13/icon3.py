"""New game icon, 2026-11-13 (Derek 00:35 UTC via Growth-Agent: "draft a new icon for game and swap"). A cosy cafe
scene, clearly different from the crowned cat on purple: the Blush cafe under a blue sky, three cats in front, the
Mythical one glowing with a Mythic trait card. 1080 square, saved at 512 and 1024.  python3 icon3.py"""
from PIL import Image, ImageDraw, ImageFilter
from ads import *  # noqa
import icon2

N = 1080


def scene(tag):
    img = bg((255, 250, 225), (96, 180, 255), rays=(255, 255, 255), centre=(0.5, 0.62), ray_alpha=80).crop((420, 0, 1500, 1080))
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)      # a mint lawn under everything
    d.ellipse([-260, 700, 1340, 1500], fill=(60, 30, 60, 255)); d.ellipse([-250, 712, 1330, 1500], fill=(140, 214, 170, 255))
    d.ellipse([-150, 760, 1230, 1500], fill=(166, 228, 190, 255))
    img.alpha_composite(lay)
    hero(img, cut("cafe_blush", w=900), 540, 760, rim=14, shadow=False)
    hero(img, cut("s_aurora", 400), 205, 985, rim=13, tilt=-5)
    hero(img, cut("s_maple", 400), 885, 990, rim=13, tilt=5)
    hero(img, cut("s_comet", 560), 545, 1030, rim=17, glow=(255, 250, 200), tilt=-2)
    icon2.card(img, 800, 470, "MYTHIC!", "Trait", 0.78, tilt=7, rgb=(255, 94, 126))
    if tag:
        words(img, tag, 150, 540, 130, GOLD, -2)
    sparkles(img, [(120, 420, 62, (255, 255, 255)), (975, 705, 46, (255, 240, 150)), (330, 585, 40, (255, 255, 255))])
    return img


if __name__ == "__main__":
    a = icon2.out(scene("CAT TRAITS!"), "CatCafe_Icon_M_CosyCafe")
    b = icon2.out(scene(None), "CatCafe_Icon_M_CosyCafe_base")
    sh = Image.new("RGB", (512 * 2 + 30 + 170, 532), (245, 236, 226))
    sh.paste(a, (10, 10)); sh.paste(b, (532, 10)); sh.paste(a.resize((150, 150), Image.LANCZOS), (1054, 10)); sh.paste(a.resize((64, 64), Image.LANCZOS), (1054, 180))
    sh.save(os.path.join(OUT, "icon3_try.png"))
