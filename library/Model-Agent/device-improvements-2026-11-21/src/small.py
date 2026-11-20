"""3 New Worlds game icon with a SMALL corner hourglass and the hours (Derek 2026-11-15 15:15 UTC: show the new 3
worlds icon, "can leave a little hourglass with the hours on the screen but don't make it big and shadow background").
Self-contained: the plain icon plus a small chip. python3 small.py <out dir> try | <spot>"""
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D = "/mnt/project-files/Model-Agent/icons-countdown-2026-11/3-new-worlds-2026-11-15"
LG = "/mnt/project-files/Model-Agent/store-and-ads/update-2026-11-12/fonts/LuckiestGuy-Regular.ttf"
INK = (38, 22, 60)
SAND = {"6H": 0.62, "3H": 0.45, "1H": 0.28, "30 MIN": 0.14, "NOW!": 0.0}
KEY = {"6H": "6H", "3H": "3H", "1H": "1H", "30 MIN": "30Min", "NOW!": "Now"}
SS = 3  # supersample


def glass(h, top):
    w = int(h * 0.66); pad = 30
    lay = Image.new("RGBA", (w + pad * 2, h + pad * 2), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    x0, y0, x1, y1 = pad, pad, pad + w, pad + h
    cap = int(h * 0.13); mx = (x0 + x1) / 2; neck = w * 0.09; t = h / 300
    gx0, gx1 = x0 + w * 0.12, x1 - w * 0.12
    gt, gb, gm = y0 + cap, y1 - cap, (y0 + y1) / 2
    i = 16 * t
    d.polygon([(gx0, gt), (gx1, gt), (mx + neck, gm), (gx1, gb), (gx0, gb), (mx - neck, gm)], fill=INK)
    d.polygon([(gx0 + i, gt + i / 2), (gx1 - i, gt + i / 2), (mx + neck - 4 * t, gm), (gx1 - i, gb - i / 2), (gx0 + i, gb - i / 2), (mx - neck + 4 * t, gm)], fill=(225, 248, 255))
    sand = (255, 196, 70)
    if top > 0:
        st = gm - (gm - gt - 14 * t) * (top ** 0.5); k = (st - gt) / (gm - gt)
        d.polygon([(gx0 + i + (mx - neck - gx0 - i) * k, st), (gx1 - i - (gx1 - i - mx - neck) * k, st), (mx + neck - 4 * t, gm), (mx - neck + 4 * t, gm)], fill=sand)
        d.rectangle([mx - 5 * t, gm, mx + 5 * t, gb - 40 * t], fill=sand)
    bot = 1 - top
    hh = (gb - gm) * (0.2 + 0.6 * bot); k = hh / (gb - gm); half = (gx1 - i - mx) * (1 - k) + neck * k
    d.polygon([(gx0 + i, gb - i / 2), (gx1 - i, gb - i / 2), (mx + half * 0.9, gb - hh * 0.8), (mx, gb - hh), (mx - half * 0.9, gb - hh * 0.8)], fill=sand)
    for (a, b) in ((y0, y0 + cap), (y1 - cap, y1)):
        d.rounded_rectangle([x0 - 8 * t, a - 8 * t, x1 + 8 * t, b + 8 * t], 18 * t, fill=INK)
        d.rounded_rectangle([x0, a, x1, b], 12 * t, fill=(196, 120, 255))
        d.rectangle([x0 + 10 * t, a + 6 * t, x1 - 10 * t, a + (b - a) // 3], fill=(225, 190, 255))
    for x in (x0 + 18 * t, x1 - 18 * t):
        d.rounded_rectangle([x - 12 * t, gt - 4 * t, x + 12 * t, gb + 4 * t], 8 * t, fill=INK)
        d.rounded_rectangle([x - 6 * t, gt, x + 6 * t, gb], 5 * t, fill=(196, 120, 255))
    return lay.crop(lay.getbbox())


def rim(lay, r, rgb=(255, 255, 255)):
    """A solid outline r px wide round a cut-out (no glow, no shadow)."""
    big = Image.new("RGBA", (lay.width + 4 * r, lay.height + 4 * r), (0, 0, 0, 0)); big.alpha_composite(lay, (2 * r, 2 * r))
    a = big.getchannel("A").filter(ImageFilter.MaxFilter(2 * r + 1))
    out = Image.new("RGBA", big.size, rgb + (0,)); out.putalpha(a); out.alpha_composite(big)
    return out


def chip(label):
    """Hourglass on the left, the hours in a pill on its right: one compact row."""
    hg = glass(150 * SS, SAND[label]).rotate(8, resample=Image.BICUBIC, expand=True)
    txt = label if label.endswith("!") else label + "!"
    f = ImageFont.truetype(LG, (72 if len(txt) <= 4 else 54) * SS)
    tw = int(f.getlength(txt)); ph = 96 * SS; pw = tw + 56 * SS
    pill = Image.new("RGBA", (pw + 24 * SS, ph + 24 * SS), (0, 0, 0, 0)); d = ImageDraw.Draw(pill)
    fill = (60, 190, 90) if label == "NOW!" else (232, 52, 72)
    d.rounded_rectangle([0, 0, pw + 24 * SS - 1, ph + 24 * SS - 1], (ph + 24 * SS) // 2, fill=INK)
    d.rounded_rectangle([12 * SS, 12 * SS, pw + 12 * SS, ph + 12 * SS], ph // 2, fill=fill)
    d.text((12 * SS + pw // 2, 12 * SS + ph // 2 + 8 * SS), txt, font=f, fill=(255, 255, 255), anchor="mm", stroke_width=5 * SS, stroke_fill=INK)
    pill = pill.rotate(-3, resample=Image.BICUBIC, expand=True)
    W = hg.width + pill.width - 26 * SS; H = max(hg.height, pill.height)
    row = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    row.alpha_composite(pill, (hg.width - 26 * SS, (H - pill.height) // 2 + 10 * SS))
    row.alpha_composite(hg, (0, (H - hg.height) // 2))
    row = rim(row, 6 * SS)
    return row.resize((row.width // SS, row.height // SS), Image.LANCZOS)


def icon(label, spot):
    img = Image.open(os.path.join(D, "CatCafe_GameIcon_3NewWorlds_Plain_1024.png")).convert("RGBA")
    c = chip(label)
    if spot == "TR": at = (1024 - c.width - 6, 186)
    elif spot == "TL": at = (6, 186)
    elif spot == "BR": at = (1024 - c.width - 6, 1024 - c.height - 6)
    else: at = ((1024 - c.width) // 2, 186)
    img.alpha_composite(c, at)
    return img.convert("RGB")


if __name__ == "__main__":
    out, mode = sys.argv[1], sys.argv[2]
    if mode == "try":
        tiles = [icon(l, s) for l, s in (("6H", "TR"), ("6H", "TL"), ("30 MIN", "MID"), ("NOW!", "BR"))]
        sh = Image.new("RGB", (len(tiles) * 410 + 10, 420 + 170), (245, 236, 226))
        for i, t in enumerate(tiles):
            sh.paste(t.resize((400, 400), Image.LANCZOS), (10 + i * 410, 10)); sh.paste(t.resize((150, 150), Image.LANCZOS), (10 + i * 410, 425))
        sh.save(os.path.join(out, "try.png"))
    else:
        os.makedirs(out, exist_ok=True); tiles = []
        for l in SAND:
            im = icon(l, mode); n = "CatCafe_GameIcon_3NewWorlds_" + KEY[l] + "_Small"
            im.save(os.path.join(out, n + "_1024.png")); im.resize((512, 512), Image.LANCZOS).save(os.path.join(out, n + ".png")); tiles.append(im)
        sh = Image.new("RGB", (len(tiles) * 310 + 10, 320 + 170), (245, 236, 226))
        for i, t in enumerate(tiles):
            sh.paste(t.resize((300, 300), Image.LANCZOS), (10 + i * 310, 10)); sh.paste(t.resize((150, 150), Image.LANCZOS), (10 + i * 310 + 75, 325))
        sh.save(os.path.join(out, "sheet_small.png"))
