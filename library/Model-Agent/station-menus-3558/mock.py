"""Cat Arcade menu mock (#3553): four phone frames (705 x 338 at 2x) on one sheet. python3 mock.py"""
import os
from PIL import Image, ImageDraw, ImageFilter, ImageFont
IC = "/home/user/Cat-Cafe/assets/cat-cafe/exports/icons/"
F = "/mnt/project-files/Model-Agent/store-and-ads/update-2026-11-12/fonts/"
LIL, LUCK = F + "LilitaOne-Regular.ttf", F + "LuckiestGuy-Regular.ttf"
W, H = 1410, 676
INK = (44, 22, 66)
CREAM = (255, 246, 232)
def font(n, p=LIL): return ImageFont.truetype(p, n)
def icon(name, s):
    im = Image.open(IC + "CatCafe_Icon_" + name + ".png").convert("RGBA"); im = im.crop(im.getbbox())
    k = s / max(im.size); return im.resize((max(1, int(im.width * k)), max(1, int(im.height * k))), Image.LANCZOS)
def paste(img, im, cx, cy): img.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))
def text(d, xy, s, f, fill=(255, 255, 255), stroke=INK, sw=0, anchor="mm"):
    d.text(xy, s, font=f, fill=fill, anchor=anchor, stroke_width=sw, stroke_fill=stroke)
def shade(c, k): return tuple(max(0, min(255, int(v * k))) for v in c)
def chunky(img, box, col, r=28, lip=12, out=7, pressed=False):
    """A chunky stud-style button body: ink outline, a darker lip under it, a top shine."""
    d = ImageDraw.Draw(img); x0, y0, x1, y1 = box
    if pressed: y0 += lip - 3; lip = 3
    d.rounded_rectangle([x0 - out, y0 - out, x1 + out, y1 + lip + out], r + out, fill=INK)
    d.rounded_rectangle([x0, y0 + lip, x1, y1 + lip], r, fill=shade(col, 0.68))
    d.rounded_rectangle([x0, y0, x1, y1], r, fill=col)
    d.rounded_rectangle([x0 + 10, y0 + 8, x1 - 10, y0 + (y1 - y0) * 0.42], r - 8, fill=shade(col, 1.14))
    return y0
def gift(s):
    im = Image.new("RGBA", (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im); o = max(4, s // 22)
    d.rounded_rectangle([s * .12, s * .42, s * .88, s * .94], s * .08, fill=(255, 120, 160), outline=INK, width=o)
    d.rounded_rectangle([s * .06, s * .28, s * .94, s * .48], s * .07, fill=(255, 160, 190), outline=INK, width=o)
    d.rectangle([s * .43, s * .28, s * .57, s * .94], fill=(255, 226, 90)); d.line([s * .43, s * .28, s * .43, s * .94], fill=INK, width=o // 2 + 1); d.line([s * .57, s * .28, s * .57, s * .94], fill=INK, width=o // 2 + 1)
    for sx in (-1, 1):
        d.ellipse([s * .5 + sx * s * .04 - (s * .2 if sx < 0 else 0), s * .06, s * .5 + sx * s * .04 + (s * .2 if sx > 0 else 0), s * .3], fill=(255, 226, 90), outline=INK, width=o)
    d.ellipse([s * .43, s * .18, s * .57, s * .32], fill=(255, 200, 60), outline=INK, width=o)
    return im
def trophy(s):
    im = Image.new("RGBA", (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im); o = max(4, s // 22); G = (255, 206, 70)
    for sx in (0.02, 0.68):
        d.ellipse([s * sx, s * .14, s * (sx + .3), s * .5], outline=INK, width=o * 3); d.ellipse([s * sx + o, s * .14 + o, s * (sx + .3) - o, s * .5 - o], outline=G, width=o)
    d.rectangle([s * .42, s * .56, s * .58, s * .76], fill=shade(G, .85), outline=INK, width=o)
    d.rounded_rectangle([s * .26, s * .74, s * .74, s * .92], s * .05, fill=(150, 100, 70), outline=INK, width=o)
    d.pieslice([s * .2, -s * .34, s * .8, s * .66], 0, 180, fill=G, outline=INK, width=o)
    d.rectangle([s * .2, s * .08, s * .8, s * .17], fill=G); d.line([s * .2, s * .08, s * .8, s * .08], fill=INK, width=o); d.line([s * .2, s * .08, s * .2, s * .17], fill=INK, width=o); d.line([s * .8 - 1, s * .08, s * .8 - 1, s * .17], fill=INK, width=o)
    P = (255, 130, 160); d.ellipse([s * .42, s * .3, s * .58, s * .46], fill=P)
    for dx, dy in ((-.11, -.06), (0, -.13), (.11, -.06)): d.ellipse([s * (.5 + dx) - s * .04, s * (.3 + dy) - s * .04 + s * .04, s * (.5 + dx) + s * .04, s * (.3 + dy) + s * .08], fill=P)
    return im
def tick(s):
    im = Image.new("RGBA", (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse([0, 0, s - 1, s - 1], fill=INK); d.ellipse([5, 5, s - 6, s - 6], fill=(80, 200, 110))
    d.line([s * .26, s * .52, s * .44, s * .7, s * .76, s * .32], fill=(255, 255, 255), width=max(5, s // 7), joint="curve")
    return im
BTN = {"play": ((92, 214, 120), "PLAY", lambda s: icon("Arcade_Mouse", s)), "prizes": ((255, 150, 190), "PRIZES", gift), "board": ((110, 180, 255), "LEADERBOARD", trophy)}
def button(img, kind, box, size=54, sub=None, pressed=False):
    col, label, art = BTN[kind]; y0 = chunky(img, box, col, pressed=pressed); d = ImageDraw.Draw(img)
    x0, _, x1, y1 = box; h = box[3] - box[1]; a = art(int(h * 1.05)); cy = y0 + h / 2
    paste(img, a, x0 + h * 0.62, cy - 4)
    tx = x0 + h * 1.2 + (x1 - x0 - h * 1.2) / 2 - 8
    if sub:
        text(d, (tx, cy - size * 0.28), label, font(size, LUCK), sw=7); text(d, (tx, cy + size * 0.62), sub, font(int(size * 0.5)), fill=CREAM, sw=5)
    else:
        text(d, (tx, cy + 4), label, font(size, LUCK), sw=7)
def stack(img, kind, box, size=26):
    col, label, art = BTN[kind]; y0 = chunky(img, box, col); d = ImageDraw.Draw(img); x0, _, x1, y1 = box; h = y1 - box[1]
    paste(img, art(int(h * 0.62)), (x0 + x1) / 2, y0 + h * 0.36); text(d, ((x0 + x1) / 2, y0 + h * 0.8), label, font(size, LUCK), sw=5)
def backdrop(dim=110):
    b = Image.open(IC + "CatCafe_Icon_Arcade_Backdrop.png").convert("RGBA"); k = max(W / b.width, H / b.height)
    b = b.resize((int(b.width * k) + 1, int(b.height * k) + 1), Image.LANCZOS).crop((0, 0, W, H))
    if dim: b.alpha_composite(Image.new("RGBA", (W, H), (20, 10, 40, dim)))
    return b
def reward_card(img, box, pic, top, bottom):
    d = ImageDraw.Draw(img); x0, y0, x1, y1 = box
    d.rounded_rectangle([x0 - 6, y0 - 6, x1 + 6, y1 + 6], 30, fill=INK); d.rounded_rectangle(box, 24, fill=CREAM)
    d.rounded_rectangle([x0 + 10, y0 + 10, x0 + (y1 - y0) - 10, y1 - 10], 18, fill=(255, 226, 150))
    paste(img, icon(pic, y1 - y0 - 34), x0 + (y1 - y0) / 2, (y0 + y1) / 2)
    tx = x0 + (y1 - y0) + 14
    text(d, (tx, y0 + (y1 - y0) * 0.32), top, font(30), fill=(150, 90, 150), anchor="lm"); text(d, (tx, y0 + (y1 - y0) * 0.68), bottom, font(42), fill=INK, anchor="lm")
def bulbs(d, x0, x1, y, n):
    for i in range(n):
        x = x0 + (x1 - x0) * i / (n - 1); d.ellipse([x - 11, y - 11, x + 11, y + 11], fill=INK); d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=(255, 236, 130) if i % 2 == 0 else (255, 150, 190))
def menu():
    img = backdrop(150); d = ImageDraw.Draw(img)
    # the cabinet: a marquee, a body, side rails
    d.rounded_rectangle([110, 20, 1300, 660], 44, fill=INK); d.rounded_rectangle([122, 32, 1288, 648], 36, fill=(122, 86, 190))
    d.rounded_rectangle([122, 32, 1288, 170], 36, fill=(255, 110, 150)); d.rectangle([122, 130, 1288, 170], fill=(255, 110, 150)); d.rectangle([122, 166, 1288, 176], fill=INK)
    bulbs(d, 170, 1240, 54, 19); bulbs(d, 170, 1240, 152, 19)
    text(d, (705, 106), "MOUSE DASH", font(84, LUCK), fill=(255, 240, 130), sw=10)
    d.rounded_rectangle([150, 200, 560, 620], 30, fill=INK); d.rounded_rectangle([160, 210, 550, 610], 22, fill=(60, 40, 110))    # the screen
    sc = backdrop(0).resize((390, 400)).crop((0, 0, 390, 400)); m = Image.new("L", (390, 400), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, 389, 399], 22, fill=255); img.paste(sc, (160, 210), m)
    paste(img, icon("Arcade_Hole", 250), 355, 500); paste(img, icon("Arcade_GoldMouse", 230), 355, 420); paste(img, icon("Arcade_HoleFront", 250), 355, 500) if os.path.exists(IC + "CatCafe_Icon_Arcade_HoleFront.png") else None
    paste(img, icon("Arcade_Paw", 120), 480, 280)
    d = ImageDraw.Draw(img)
    # the facts
    d.rounded_rectangle([590, 196, 900, 282], 24, fill=INK); d.rounded_rectangle([596, 202, 894, 276], 20, fill=(60, 40, 110))
    text(d, (745, 224), "TODAY'S BEST", font(26), fill=(200, 180, 255)); text(d, (745, 256), "24", font(40, LUCK), fill=(255, 240, 130))
    d.rounded_rectangle([920, 196, 1262, 282], 24, fill=INK); d.rounded_rectangle([926, 202, 1256, 276], 20, fill=(84, 200, 120))
    text(d, (1091, 240), "1 FREE PLAY TODAY", font(36), sw=5)
    reward_card(img, (596, 306, 1256, 416), "Salmon", "NEXT PRIZE", "Salmon at 30 points")
    button(img, "play", (596, 446, 880, 600), 62, sub="FREE")
    stack(img, "prizes", (906, 446, 1072, 600), 30); stack(img, "board", (1098, 446, 1256, 600), 21)
    return img
PRIZES = [(10, "GoldenFish", "5 golden fish"), (20, "GoldenFish", "8 golden fish"), (30, "Salmon", "Salmon"), (40, "PotionFlask_Lucky", "Lucky Potion"), (50, "GoldenFish", "15 golden fish"),
          (60, "Crate_Classic_Gold", "Golden Crate"), (70, "Caviar", "Caviar"), (80, "GoldenFish", "30 golden fish"), (90, "MoonMilk", "Moon Milk"), (100, "StarTreat", "Star Treat")]
def prizes():
    img = backdrop(170); d = ImageDraw.Draw(img)
    d.rounded_rectangle([70, 16, 1340, 664], 44, fill=INK); d.rounded_rectangle([82, 28, 1328, 652], 36, fill=(122, 86, 190))
    d.rounded_rectangle([82, 28, 1328, 112], 36, fill=(255, 150, 190)); d.rectangle([82, 80, 1328, 112], fill=(255, 150, 190)); d.rectangle([82, 110, 1328, 118], fill=INK)
    paste(img, gift(74), 420, 68); text(d, (705, 72), "PRIZES TODAY", font(56, LUCK), sw=8)
    d.ellipse([1250, 38, 1314, 102], fill=INK); d.ellipse([1256, 44, 1308, 96], fill=(255, 100, 110)); text(d, (1282, 70), "X", font(40, LUCK))
    for i, (at, pic, name) in enumerate(PRIZES):
        cx = 104 + (i // 5) * 612; y = 132 + (i % 5) * 103; box = (cx, y, cx + 590, y + 92)
        nxt, done = at == 30, at < 30
        d.rounded_rectangle([box[0] - 5, box[1] - 5, box[2] + 5, box[3] + 5], 24, fill=(255, 226, 90) if nxt else INK)
        d.rounded_rectangle(box, 20, fill=(214, 240, 220) if done else CREAM)
        d.rounded_rectangle([cx + 8, y + 8, cx + 104, y + 84], 14, fill=(255, 226, 150)); paste(img, icon(pic, 78), cx + 56, y + 46)
        text(d, (cx + 122, y + 30), name, font(36), fill=INK, anchor="lm"); text(d, (cx + 122, y + 66), "Score %d" % at, font(26), fill=(130, 90, 150), anchor="lm")
        if done: paste(img, tick(60), cx + 540, y + 46)
        if nxt:
            d.rounded_rectangle([cx + 440, y + 20, cx + 574, y + 72], 22, fill=INK); d.rounded_rectangle([cx + 445, y + 25, cx + 569, y + 67], 18, fill=(255, 226, 90)); text(d, (cx + 507, y + 47), "NEXT", font(32, LUCK), fill=INK)
    return img
def playing():
    img = backdrop(0); d = ImageDraw.Draw(img)
    for i, (x, y, who) in enumerate(((300, 330, None), (705, 330, "Arcade_Mouse"), (1110, 330, None), (300, 540, "Arcade_Kitten"), (705, 540, None), (1110, 540, "Arcade_GoldMouse"))):
        paste(img, icon("Arcade_Hole", 250), x, y)
        if who: paste(img, icon(who, 190), x, y - 62)
    # the slim next reward banner, top centre, clear of the score and hearts
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([420, 14, 990, 96], 41, fill=INK); d.rounded_rectangle([426, 20, 984, 90], 35, fill=CREAM)
    d.ellipse([430, 22, 496, 88], fill=(255, 226, 150)); paste(img, icon("Salmon", 58), 463, 55)
    text(d, (512, 42), "NEXT", font(24), fill=(150, 90, 150), anchor="lm"); text(d, (512, 68), "Salmon at 30", font(34), fill=INK, anchor="lm")
    d.rounded_rectangle([760, 44, 966, 68], 12, fill=INK); d.rounded_rectangle([764, 48, 764 + int(198 * 24 / 30), 64], 8, fill=(84, 200, 120)); text(d, (863, 56), "24 / 30", font(20), sw=3)
    text(d, (150, 56), "24", font(72, LUCK), fill=(255, 240, 130), sw=9); text(d, (150, 108), "SCORE", font(24), sw=4)
    for i in range(3): paste(img, icon("Arcade_Heart", 70), 1150 + i * 78, 56)
    return img
def plain(d, box, s):
    d.rounded_rectangle(box, 14, fill=(236, 226, 214), outline=(190, 176, 160), width=3); text(d, ((box[0] + box[2]) / 2, (box[1] + box[3]) / 2), s, font(30), fill=(90, 70, 60))
def buttons():
    img = Image.new("RGBA", (W, H), (245, 236, 226, 255)); d = ImageDraw.Draw(img)
    text(d, (250, 60), "Today", font(44), fill=INK); text(d, (940, 60), "New", font(44), fill=INK)
    for i, s in enumerate(("Play (free)", "Prizes today", "Leaderboard")): plain(d, (80, 130 + i * 170, 420, 230 + i * 170), s)
    button(img, "play", (540, 110, 940, 250), 76, sub="FREE"); button(img, "play", (990, 110, 1350, 250), 60, sub="1 GOLDEN FISH", pressed=True)
    button(img, "prizes", (540, 300, 940, 412), 60); button(img, "board", (540, 470, 1000, 582), 52)
    d = ImageDraw.Draw(img); text(d, (1170, 300), "pressed", font(28), fill=(130, 100, 120))
    text(d, (1180, 360), "Each has its own picture", font(28), fill=INK); text(d, (1180, 396), "and colour.", font(28), fill=INK); text(d, (1200, 500), "56 px or taller", font(28), fill=INK); text(d, (1200, 536), "on a phone.", font(28), fill=INK)
    return img
def frame(sh, im, x, y, label):
    d = ImageDraw.Draw(sh); d.rounded_rectangle([x - 14, y - 14, x + W + 14, y + H + 14], 40, fill=(30, 20, 40))
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, W - 1, H - 1], 28, fill=255); sh.paste(im.convert("RGB"), (x, y), m)
    text(d, (x + W / 2, y + H + 52), label, font(44), fill=INK)
if __name__ == "__main__":
    sh = Image.new("RGB", (2 * W + 150, 2 * (H + 110) + 150), (245, 236, 226)); d = ImageDraw.Draw(sh)
    text(d, (50, 50), "Cat Arcade menu mock (#3553)   phone size, nothing built yet", font(56), fill=INK, anchor="lm")
    frame(sh, menu(), 50, 120, "1  Base menu before a game"); frame(sh, prizes(), W + 100, 120, "2  Prizes (only when you press Prizes)")
    frame(sh, playing(), 50, 120 + H + 110, "3  While playing: only the next prize, in a slim top banner"); frame(sh, buttons(), W + 100, 120 + H + 110, "4  The three buttons, today and new")
    sh.save("arcade-menu-mock-3553.png"); print("ok")
