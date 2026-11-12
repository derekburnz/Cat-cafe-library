"""Rummage Bin and Yard Sale world pictures (#3613, #3615)."""
import sys, math
sys.path.insert(0, "../arc")
from PIL import Image, ImageDraw, ImageFilter
from mock import icon, paste, text, font, INK, CREAM, LIL, LUCK, IC, shade
CUT = "../fa/cut/"
OUTI = "/home/user/Cat-Cafe/assets/cat-cafe/exports/icons/"
DEEP = (60, 40, 110); ROW = (84, 60, 140); BLUE = (110, 180, 255); GOLD = (255, 214, 80)

def combo(main, out):
    """A row picture with two things: the food big, a small golden fish at the bottom right."""
    im = Image.new("RGBA", (512, 512), (0, 0, 0, 0))
    a = icon(main, 400); im.alpha_composite(a, (20 + (400 - a.width) // 2, 16 + (400 - a.height) // 2))
    f = icon("GoldenFish", 250); im.alpha_composite(f, (512 - f.width - 8, 512 - f.height - 14))
    im.save(OUTI + "CatCafe_Icon_Bin_" + out + ".png"); return im

def board(title, sub, rows, landed=None, w=560, rh=74, plain=None):
    """rows: (pic name or Image, name, chance, tier 1..3). Returns the hovering board as an image."""
    h = 118 + len(rows) * (rh + 8) + 20
    im = Image.new("RGBA", (w + 16, h + 16), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w + 15, h + 15], 34, fill=INK); d.rounded_rectangle([8, 8, w + 7, h + 7], 28, fill=DEEP)
    text(d, (w / 2 + 8, 46), title, font(44, LUCK), sw=5); text(d, (w / 2 + 8, 90), sub, font(24), fill=(226, 212, 255))
    y = 118
    for i, (pic, name, ch, tier) in enumerate(rows):
        edge = {1: plain or shade(ROW, 1.25), 2: BLUE, 3: GOLD}[tier]
        if landed == i:
            d.rounded_rectangle([14, y - 6, w + 1, y + rh + 6], 22, fill=(255, 255, 255))
        d.rounded_rectangle([20, y, w - 5, y + rh], 18, fill=edge); d.rounded_rectangle([24, y + 4, w - 9, y + rh - 4], 15, fill=ROW)
        d.rounded_rectangle([32, y + 8, 32 + rh - 16, y + rh - 8], 12, fill=(255, 226, 150), outline=INK, width=3)
        p = icon(pic, rh - 22) if isinstance(pic, str) else pic
        paste(im, p, 32 + (rh - 16) / 2, y + rh / 2)
        text(d, (32 + rh, y + rh / 2), name, font(27 if len(name) < 24 else 23), anchor="lm", sw=3)
        text(d, (w - 22, y + rh / 2), ch, font(30, LUCK), fill=GOLD if tier == 3 else (255, 255, 255), anchor="rm", sw=4)
        y += rh + 8
    return im

def pad(img, cx, cy, rx, col, pic=None):
    """The station circle look on the ground: see-through disc, bright rim, softer band, icon card in the middle."""
    ry = rx * 0.34; L = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=col + (46,))
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], outline=col + (255,), width=9)
    k = 0.9; d.ellipse([cx - rx * k, cy - ry * k, cx + rx * k, cy + ry * k], outline=col + (115,), width=9)
    img.alpha_composite(L)

def scene(ground, sky, cut, cut_h, cut_xy, pad_xy, pad_rx, pad_col, brd, brd_xy, title, notes, out, extra=None):
    W, H = 1600, 1000
    img = Image.new("RGBA", (W, H), sky + (255,)); d = ImageDraw.Draw(img)
    d.rectangle([0, 520, W, H], fill=ground); d.rectangle([0, 512, W, 524], fill=shade(ground, 0.85))
    pad(img, pad_xy[0], pad_xy[1], pad_rx, pad_col)
    c = Image.open(CUT + cut).convert("RGBA"); c = c.crop(c.getbbox()); k = cut_h / c.height
    c = c.resize((int(c.width * k), int(c.height * k)), Image.LANCZOS)
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).ellipse([cut_xy[0] - c.width * .45, cut_xy[1] - 30, cut_xy[0] + c.width * .45, cut_xy[1] + 30], fill=(0, 0, 0, 70))
    if 'Rummage' in cut: img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12)))
    img.alpha_composite(c, (int(cut_xy[0] - c.width / 2), int(cut_xy[1] - c.height)))
    if extra: extra(img)
    img.alpha_composite(brd, brd_xy)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, W, 86], 0, fill=INK); text(d, (30, 44), title, font(40, LUCK), anchor="lm")
    y = H - 34 * len(notes) - 22
    d.rectangle([0, y - 14, W, H], fill=(255, 246, 232)); d.line([0, y - 14, W, y - 14], fill=INK, width=4)
    for n in notes:
        text(d, (30, y + 14), n, font(26), fill=INK, anchor="lm"); y += 34
    img.convert("RGB").save(out); print(out)

if __name__ == "__main__":
    FD = "/mnt/project-files/Model-Agent/for-derek-2026-11-12/"
    tf, sf = combo("Tuna", "TunaFish"), combo("Salmon", "SalmonFish")
    small = lambda im, s=52: im.resize((s, s), Image.LANCZOS)
    rows = [(small(tf), "2 Tuna + 3 golden fish", "28%", 1), ("GoldenFish", "10 golden fish", "22%", 1),
            (small(sf), "2 Salmon + 8 golden fish", "15%", 1), ("Crate_Alley", "Alley Crate", "15%", 2),
            ("PotionFlask_Lucky", "Lucky Potion", "12%", 2), ("Crate_Alley_Gold", "Golden Alley Crate", "5%", 3),
            ("PotionFlask_BigTip", "Big Money Potion", "3%", 3)]
    b = board("RUMMAGE BIN", "What is inside? One prize each dig.", rows, landed=3)
    def strip(img):
        d = ImageDraw.Draw(img); x = 60; y = 600
        text(d, (x, y - 34), "The seven row pictures", font(28), anchor="lm", sw=4)
        for pic, *_ in rows:
            d.rounded_rectangle([x, y, x + 110, y + 110], 20, fill=(255, 226, 150), outline=INK, width=5)
            p = icon(pic, 90) if isinstance(pic, str) else pic.resize((92, 92), Image.LANCZOS) if pic.width < 92 else pic
            paste(img, p, x + 55, y + 55); x += 124
    rows_big = rows
    def strip2(img):
        d = ImageDraw.Draw(img); x = 700; y = 150
        text(d, (x, y - 28), "The seven row pictures (two are new: food with a small golden fish)", font(26), anchor="lm", sw=4)
        pics = [tf, "GoldenFish", sf, "Crate_Alley", "PotionFlask_Lucky", "Crate_Alley_Gold", "PotionFlask_BigTip"]
        for pic in pics:
            d.rounded_rectangle([x, y, x + 110, y + 110], 20, fill=(255, 226, 150), outline=INK, width=5)
            p = icon(pic, 90) if isinstance(pic, str) else pic.resize((94, 94), Image.LANCZOS)
            paste(img, p, x + 55, y + 55); x += 124
    scene((70, 66, 84), (36, 30, 60), "st_RummageBin2.png", 330, (1130, 650), (1130, 760), 290, (120, 230, 255), b, (960 - 580 - 300, 110),
          "Rummage Bin: hovering prize list and pad (#3613)",
          ["The list hovers beside the bin and shows every prize with its chance before you dig. Blue edge: better prize. Gold edge: best prizes.",
           "White outline: where the roll landed. The round pad in front of the bin is the same look as every station circle, radius 4.",
           "Sample picture drawn by Model-Agent. The built board may differ a little in spacing."],
          FD + "rummage-bin-board-3613.png", extra=strip2)
    yrows = [("Crate_Classic", "Classic Crate", "38%", 1), ("Crate_Alley", "Alley Crate", "16.7%", 1), ("Crate_Park", "Park Crate", "16.7%", 1),
             ("Crate_Neighbourhood", "Neighbourhood Crate", "16.6%", 1), ("Crate_Classic_Gold", "Golden Classic Crate", "8%", 3),
             ("Crate_Alley_Gold", "Golden Alley Crate", "1.4%", 3), ("Crate_Park_Gold", "Golden Park Crate", "1.3%", 3),
             ("Crate_Neighbourhood_Gold", "Golden Neighbourhood Crate", "1.3%", 3)]
    yb = board("YARD SALE", "Lucky pick. Free every 2 hours.", yrows, rh=66, plain=(255, 255, 255))
    scene((150, 204, 130), (170, 220, 250), "st_YardSale2.png", 520, (1110, 770), (1130, 800), 300, (255, 214, 80), yb, (70, 104),
          "Yard Sale: crates on the stall and the lucky pick list (#3615)",
          ["The stall table now shows the crates you can win: a Classic crate, a golden crate and the Neighbourhood parcel.",
           "The list uses the real crate pictures. Example: a player with Alley, Park and Neighbourhood open. White edge: crates. Gold edge: golden crates."],
          FD + "yard-sale-stall-3615.png")
