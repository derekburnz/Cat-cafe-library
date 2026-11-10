"""Cafe Event picture (#2488, launch-ops step 2): the Experience Event thumbnail, 1920x1080, over render_event.py's
party scene. Two versions: with the effect pills (the full first event: stacked days, x2 money, rare cats) and
title only (for an event with a different mix)."""
import os
import random

os.environ.setdefault("STORE_OUT", os.path.join(os.path.dirname(os.path.abspath(__file__)), "out"))
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "compose_ads.py")).read()
exec(_src.split('if __name__ == "__main__":')[0])

CONFETTI = ["FF5E7E", "FFC94D", "6EC1FF", "5FB85A", "C07CFF", "FFFFFF", "FF9A3C"]


def confetti(img, boxes, count, seed):
    rnd = random.Random(seed)
    for _ in range(count):
        x0, y0, x1, y1 = rnd.choice(boxes)
        x, y = rnd.uniform(x0, x1) * W, rnd.uniform(y0, y1) * H
        w, h = rnd.uniform(14, 26), rnd.uniform(7, 12)
        piece = Image.new("RGBA", (int(w) + 4, int(h) + 4), (0, 0, 0, 0))
        ImageDraw.Draw(piece).rounded_rectangle((2, 2, w + 2, h + 2), radius=3, fill=hexc(rnd.choice(CONFETTI), 235))
        piece = piece.rotate(rnd.uniform(0, 180), expand=True, resample=Image.BICUBIC)
        img.alpha_composite(piece, (int(x), int(y)))


def scene():
    img = radial((W, H), hexc("B07CFF"), hexc("3A148C"), center=(0.5, 0.62), reach=0.85)
    rays(img, (0.5, 0.62), n=26, color=(255, 255, 255, 28))
    mask = raw("party_mask_16x9").split()[3]
    glow = Image.new("RGBA", (W, H), (255, 255, 255, 0))
    glow.putalpha(mask.filter(ImageFilter.MaxFilter(31)).filter(ImageFilter.GaussianBlur(40)).point(lambda v: int(v * 0.85)))
    img.alpha_composite(glow)
    rim = rainbow_fill((W, H), mask.getbbox())
    rim.putalpha(mask.filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.GaussianBlur(1.5)))
    img.alpha_composite(rim)
    confetti(img, [(0.0, 0.3, 1.0, 0.95)], 60, 5)
    img.alpha_composite(raw("party_16x9"))
    rainbow_sparkles(img, [(0.55, 0.4, 0.58, 0.75), (0.78, 0.4, 0.82, 0.75)], 12, 21, 10, 28)
    confetti(img, [(0.0, 0.0, 1.0, 0.25), (0.82, 0.25, 1.0, 0.7)], 30, 9)
    return img


def thumb_event():
    img = scene()
    rainbow_title(img, "CAFE PARTY!", 168, (0.53, 0.12), tilt=-2)
    x = 0.5 * W
    labels = [("LUCKY + GOLDEN + RAINBOW", (255, 94, 126)), ("x2 MONEY", (240, 160, 30)), ("RARE CATS", (95, 168, 255))]
    gap, cap = 24, 34
    tmp = Image.new("RGBA", (W, H))
    widths = [(_pill(tmp, s, (0, 0), cap=cap)[2]) for s, _ in labels]
    x = (W - (sum(widths) + gap * (len(widths) - 1))) / 2
    for (s, bg), w in zip(labels, widths):
        _pill(img, s, (int(x), int(0.225 * H)), cap=cap, bg=bg, outline=(58, 16, 104))
        x += w + gap
    name_logo(img, (0.885, 0.8), 92)
    return save(img, "CatCafe_Event_CafeParty")


def thumb_event_plain():
    img = scene()
    rainbow_title(img, "CAFE PARTY!", 200, (0.53, 0.17), tilt=-2)
    name_logo(img, (0.885, 0.8), 92)
    return save(img, "CatCafe_Event_CafeParty_TitleOnly")


if __name__ == "__main__":
    thumb_event()
    thumb_event_plain()
