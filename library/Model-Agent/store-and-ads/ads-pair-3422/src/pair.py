"""The "no text against three words" pair for #3422: the same picture twice, one with no words at all and one with
BUILD YOUR CAFE! across the top, so the test only measures the words.   python3 pair.py"""
import ads
from ads import *  # noqa


def picture():
    img = bg((215, 245, 255), (120, 195, 250), rays=(255, 255, 255), centre=(0.5, 0.62), ray_alpha=55)
    ground(img, 960, 1010, 1100, 150, (150, 225, 170))
    hero(img, cut("cafe_blush", w=1180), 1010, 1060, rim=12)
    hero(img, cut("s_blossom", 400), 330, 1060, rim=10)
    sparkles(img, [(200, 330, 60, WHT), (1740, 420, 70, YEL), (1600, 880, 46, YEL)])
    return img


def T1():
    save(picture(), "Ad_T1_BuildYourCafe_NoText")


def T2():
    img = picture()
    words(img, "BUILD YOUR CAFE!", 190, 960, 150, GOLD, 0)
    save(img, "Ad_T2_BuildYourCafe_ThreeWords")


if __name__ == "__main__":
    T1()
    T2()
    a, b = (Image.open(os.path.join(OUT, n + ".png")) for n in ("Ad_T1_BuildYourCafe_NoText", "Ad_T2_BuildYourCafe_ThreeWords"))
    s = Image.new("RGB", (1920 + 30, 540 + 620 // 2 + 20), (36, 22, 60))
    s.paste(a.resize((960, 540)), (10, 10)); s.paste(b.resize((960, 540)), (980, 10))
    s.paste(a.resize((300, 169)), (340, 570)); s.paste(b.resize((300, 169)), (1310, 570))
    d = ImageDraw.Draw(s); f = ImageFont.truetype(C.LILITA, 34)
    d.text((20, 600), "T1 no text", font=f, fill=(255, 255, 255)); d.text((990, 600), "T2 three words", font=f, fill=(255, 255, 255))
    d.text((20, 650), "phone size:", font=f, fill=(255, 230, 250)); d.text((990, 650), "phone size:", font=f, fill=(255, 230, 250))
    s.save(os.path.join(OUT, "pair-no-text-vs-three-words.png"))
