"""Friday 2026-11-13 update picture, icon and banner drafts (Derek 12:17 and 12:18 UTC, Design-Agent spec #3523):
Speed Shoes featured with a Sale tag (375 golden fish, was 500), three golden crates as the gift, 2x money for the
1 hour party, the three Secret cats blacked out. python3 friday.py"""
from PIL import Image
from ads import *  # noqa
from secret_ads import sil, STAR  # noqa

RED = (232, 52, 72)
LILAC = (226, 214, 255)


def dark(img, name, h, x, base, flip=False, rim=10):
    hero(img, sil(cut(name, h, flip=flip)), x, base, rim=rim, rim_rgb=LILAC, glow=LILAC)


def sale(img, x, y, size=84, tilt=-10):
    pill(img, "SALE!", x, y, size, fill=RED, tilt=tilt, text_rgb=(255, 255, 255))


def cats(img, x0, base, k=1.0):
    dark(img, "sec_CafeGhost", int(300 * k), x0 + int(330 * k), base - int(40 * k), flip=True)
    dark(img, "sec_Glitch", int(330 * k), x0 - int(170 * k), base - int(20 * k))
    dark(img, "sec_Nebula", int(380 * k), x0 + int(80 * k), base + int(10 * k))
    words(img, "???", int(170 * k), x0 + int(80 * k), base - int(200 * k), STAR, 0)


def picture():
    img = bg((255, 236, 200), (255, 150, 185), rays=(255, 255, 255), centre=(0.5, 0.62), ray_alpha=70)
    ground(img, 960, 1050, 1250, 150, (255, 214, 170))
    hero(img, cut("shoes", w=600), 330, 990, rim=14, glow=(255, 255, 200), tilt=-4)
    for n, x, h, t in (("gc_Classic", 760, 300, -6), ("gc_Park", 960, 350, 0), ("gc_Alley", 1160, 300, 6)):
        hero(img, cut(n, h), x, 1040, rim=10, glow=(255, 250, 190), tilt=t)
    cats(img, 1530, 1040, 0.95)
    words(img, "NEW UPDATE!", 170, 760, 110, GOLD, 0)
    pill(img, "2X MONEY PARTY", 1560, 110, 62, fill=(255, 226, 90), tilt=3)
    pill(img, "NEW: SPEED SHOES", 340, 300, 60, tilt=-4)
    sale(img, 570, 450, 80)
    pill(img, "375 GOLDEN FISH, WAS 500", 350, 1030, 44, tilt=0)
    pill(img, "3 FREE GOLDEN CRATES", 960, 560, 58, tilt=0)
    pill(img, "SECRET CATS", 1590, 500, 60, tilt=4)
    sparkles(img, [(90, 560, 50, WHT), (1850, 330, 56, YEL), (700, 400, 44, WHT), (1270, 400, 44, YEL)])
    logo(img, 1700, 1040, 36)
    save(img, "CatCafe_Event_Draft_Friday")


def icon():
    full = bg((255, 240, 190), (255, 140, 180), rays=(255, 255, 255), centre=(0.5, 0.5), ray_alpha=80)
    img = full.crop((420, 0, 1500, 1080))
    hero(img, cut("gc_Park", 430), 760, 900, rim=12, glow=(255, 250, 190), tilt=6)
    dark(img, "sec_Nebula", 340, 860, 500)
    words(img, "?", 150, 870, 370, STAR, 0)
    hero(img, cut("shoes", w=640), 360, 860, rim=16, glow=(255, 255, 200), tilt=-6)
    sale(img, 300, 150, 120, -8)
    words(img, "UPDATE!", 210, 540, 950, GOLD, 4)
    for n in (512, 1024):
        img.convert("RGB").resize((n, n), Image.LANCZOS).save(os.path.join(OUT, "CatCafe_Icon_Draft_Friday%s.png" % ("" if n == 512 else "_1024")))
    print("wrote icon")


def banner():
    """In-game banner strip, 1920 x 480."""
    img = bg((255, 236, 200), (255, 150, 185), rays=(255, 255, 255), centre=(0.5, 0.5), ray_alpha=60)
    top, bot = 300, 780
    hero(img, cut("shoes", w=330), 190, bot - 40, rim=12, glow=(255, 255, 200), tilt=-4)
    sale(img, 150, top + 60, 50)
    for n, x, h in (("gc_Classic", 1210, 190), ("gc_Park", 1340, 220), ("gc_Alley", 1470, 190)):
        hero(img, cut(n, h), x, bot - 30, rim=8, glow=(255, 250, 190))
    cats(img, 1690, bot - 20, 0.55)
    words(img, "NEW UPDATE!", 120, 760, top + 90, GOLD, 0)
    pill(img, "SPEED SHOES SALE: 375 GOLDEN FISH", 760, top + 225, 46)
    pill(img, "3 FREE GOLDEN CRATES + 2X MONEY", 760, top + 325, 46, fill=(255, 226, 90))
    pill(img, "SECRET CATS", 760, top + 420, 40)
    img.crop((0, top, 1920, bot)).convert("RGB").save(os.path.join(OUT, "CatCafe_Banner_Draft_Friday.png"))
    print("wrote banner")


def sheet():
    a = Image.open(os.path.join(OUT, "CatCafe_Event_Draft_Friday.png")).convert("RGB")
    i = Image.open(os.path.join(OUT, "CatCafe_Icon_Draft_Friday_1024.png")).resize((640, 640))
    b = Image.open(os.path.join(OUT, "CatCafe_Banner_Draft_Friday.png")).resize((1240, 310))
    s = Image.new("RGB", (1960, 1080 + 700 + 60), (40, 30, 60))
    s.paste(a.resize((1920, 1080)), (20, 20)); s.paste(i, (20, 1140)); s.paste(b, (700, 1300))
    d = ImageDraw.Draw(s); f = ImageFont.truetype(C.LILITA, 44)
    d.text((700, 1150), "Friday update drafts: event picture (top), icon (left), in-game banner (below)", font=ImageFont.truetype(C.LILITA, 30), fill=(255, 255, 255))
    d.text((700, 1210), "Secret cats shown only as dark shapes", font=f, fill=(226, 214, 255))
    s.save(os.path.join(OUT, "friday_sheet.png")); print("sheet")


if __name__ == "__main__":
    picture(); icon(); banner(); sheet()
