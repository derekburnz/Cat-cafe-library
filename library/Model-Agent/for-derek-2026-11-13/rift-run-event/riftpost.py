"""Rift Run event picture for the Sunday 2026-11-15 update (Derek yes 23:49 UTC via Growth-Agent). A regular cat running
on the Rift Run path toward the pink rift, lit tier gates, meteors. python3 riftpost.py"""
from PIL import Image, ImageDraw, ImageFilter
import ads
from ads import *  # noqa
from secret_ads import night

ads.OUT = "/mnt/project-files/Model-Agent/for-derek-2026-11-13/rift-run-event/"


def picture():
    img = night((0.33, 0.36))
    stars(img, 11, 160, 1080)
    g = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(g)
    for r, a in ((520, 40), (380, 70), (250, 110), (150, 150)):
        d.ellipse([1050 - r, 430 - r, 1050 + r, 430 + r], fill=(255, 120, 200, a))
    img.alpha_composite(g.filter(ImageFilter.GaussianBlur(60)))
    img.alpha_composite(Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "cut", "rift_scene.png")).convert("RGBA"))
    hero(img, cut("r_ginger_b", 540), 760, 1050, rim=16, glow=(255, 220, 240), tilt=-4)
    for i, y in enumerate((760, 820, 880, 940)):     # speed lines behind the cat
        d2 = ImageDraw.Draw(img); x0 = 300 + i * 30
        d2.rounded_rectangle([x0, y, x0 + 200 - i * 30, y + 16], 8, fill=(255, 255, 255, 230))
    words(img, "RIFT RUN!", 205, 1400, 150, GOLD, -3)
    pill(img, "ROLL MYTHIC TRAITS", 1450, 320, 60, fill=(255, 94, 126), tilt=-3, text_rgb=(255, 255, 255))
    sparkles(img, [(1820, 520, 56, (255, 255, 255)), (1250, 640, 44, (255, 240, 150)), (1860, 900, 40, (255, 255, 255))])
    logo(img, 1660, 1040, 36)
    save(img, "CatCafe_Event_RiftRun_Sunday")
    return img


if __name__ == "__main__":
    a = picture()
    sh = Image.new("RGB", (960 + 300 + 30, 560), (40, 30, 60))
    sh.paste(a.convert("RGB").resize((960, 540), Image.LANCZOS), (10, 10))
    sh.paste(a.convert("RGB").resize((267, 150), Image.LANCZOS), (990, 10))
    sh.paste(a.convert("RGB").resize((150, 84), Image.LANCZOS), (990, 180))
    sh.save(os.path.join(ads.OUT, "rift-run-event-phone-check.png"))
