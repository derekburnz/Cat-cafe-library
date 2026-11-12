"""Shared kit for the station menu mocks (#3558), in the Cat Arcade mock's style. Frames are 667 x 375 at 2x."""
import math
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import mock as M
from mock import INK, CREAM, font, icon, paste, text, shade, chunky, LUCK, LIL, tick, gift, trophy
W, H = 1334, 750
BODY = (122, 86, 190); DEEP = (60, 40, 110); GREEN = (92, 214, 120); YEL = (255, 214, 80); GREY = (190, 184, 196)
def bg():
    img = Image.new("RGBA", (W, H), (109, 138, 106, 255)); d = ImageDraw.Draw(img)
    for x, y, r in ((200, 570, 120), (1214, 640, 70), (1000, 120, 90)): d.ellipse([x - r, y - r, x + r, y + r], fill=(122, 150, 118, 255))
    img.alpha_composite(Image.new("RGBA", (W, H), (20, 10, 40, 120))); return img
def panel(title, band, pic, sub=None, box=(40, 14, 1294, 736)):
    img = bg(); d = ImageDraw.Draw(img); x0, y0, x1, y1 = box
    d.rounded_rectangle(box, 44, fill=INK); d.rounded_rectangle([x0 + 12, y0 + 12, x1 - 12, y1 - 12], 34, fill=BODY)
    d.rounded_rectangle([x0 + 12, y0 + 12, x1 - 12, y0 + 112], 34, fill=band); d.rectangle([x0 + 12, y0 + 70, x1 - 12, y0 + 112], fill=band); d.rectangle([x0 + 12, y0 + 110, x1 - 12, y0 + 118], fill=INK)
    n = 26
    for i in range(n):
        x = x0 + 60 + (x1 - x0 - 120) * i / (n - 1); d.ellipse([x - 7, y0 + 16, x + 7, y0 + 30], fill=INK); d.ellipse([x - 4, y0 + 19, x + 4, y0 + 27], fill=(255, 240, 150) if i % 2 == 0 else (255, 255, 255))
    d.ellipse([x0 + 22, y0 + 4, x0 + 138, y0 + 120], fill=INK); d.ellipse([x0 + 29, y0 + 11, x0 + 131, y0 + 113], fill=shade(band, 1.15))
    if pic is not None: paste(img, pic if isinstance(pic, Image.Image) else icon(pic, 86), x0 + 80, y0 + 62)
    f = font(58, LUCK); text(d, (x0 + 156, y0 + (62 if sub else 70)), title, f, sw=8, anchor="lm")
    if sub: text(d, (x0 + 158, y0 + 98), sub, font(22), fill=CREAM, sw=4, anchor="lm")
    d.ellipse([x1 - 96, y0 + 22, x1 - 24, y0 + 94], fill=INK); d.ellipse([x1 - 90, y0 + 28, x1 - 30, y0 + 88], fill=(255, 100, 110)); text(d, (x1 - 60, y0 + 60), "X", font(42, LUCK))
    return img
def chip(img, box, label, col=DEEP, pic=None, fill=(255, 255, 255), size=30, sw=4):
    d = ImageDraw.Draw(img); x0, y0, x1, y1 = box; r = (y1 - y0) // 2
    d.rounded_rectangle([x0 - 5, y0 - 5, x1 + 5, y1 + 5], r + 5, fill=INK); d.rounded_rectangle(box, r, fill=col)
    tx = (x0 + x1) / 2
    if pic: paste(img, icon(pic, y1 - y0 - 8), x0 + r + 4, (y0 + y1) / 2); tx += r * 0.7
    text(d, (tx, (y0 + y1) / 2 + 1), label, font(size), fill=fill, sw=sw)
def tab(img, box, label, on, pic=None):
    col = YEL if on else (236, 226, 240); y0 = chunky(img, box, col, r=22, lip=8 if on else 4, out=6); d = ImageDraw.Draw(img); x0, _, x1, y1 = box; h = y1 - box[1]
    tx = (x0 + x1) / 2
    if pic: paste(img, icon(pic, h - 8), x0 + h * 0.6, y0 + h / 2); tx += h * 0.35
    text(d, (tx, y0 + h / 2 + 2), label, font(30, LUCK), fill=(255, 255, 255) if on else (120, 96, 150), sw=5 if on else 0)
def btn(img, box, label, col=GREEN, pic=None, size=34, sub=None, off=False):
    if off: col = GREY
    y0 = chunky(img, box, col, r=22, lip=9, out=6, pressed=off); d = ImageDraw.Draw(img); x0, _, x1, y1 = box; h = y1 - box[1]
    f = font(size, LUCK); tw = d.textlength(sub if sub and d.textlength(sub, font=font(int(size * 0.6))) > d.textlength(label, font=f) else label, font=f if not sub else f)
    tw = max(d.textlength(label, font=f), d.textlength(sub, font=font(int(size * 0.6))) if sub else 0)
    iw = int(min(h - 16, size * 1.7)) if pic else 0; total = iw + (10 if pic else 0) + tw; lx = (x0 + x1) / 2 - total / 2; cx = lx + iw + (10 if pic else 0) + tw / 2
    if pic: paste(img, icon(pic, iw), lx + iw / 2, y0 + h / 2)
    if sub: text(d, (cx, y0 + h * 0.36), label, f, sw=6); text(d, (cx, y0 + h * 0.76), sub, font(int(size * 0.6)), fill=CREAM, sw=4)
    else: text(d, (cx, y0 + h / 2 + 2), label, f, sw=6)
def card(img, box, col=CREAM, edge=INK, r=24):
    d = ImageDraw.Draw(img); x0, y0, x1, y1 = box; d.rounded_rectangle([x0 - 6, y0 - 6, x1 + 6, y1 + 6], r + 6, fill=edge); d.rounded_rectangle(box, r, fill=col)
def tile(img, box, pic, col=(255, 226, 150), pad=14):
    d = ImageDraw.Draw(img); d.rounded_rectangle(box, 18, fill=col); s = min(box[2] - box[0], box[3] - box[1]) - pad
    paste(img, pic if isinstance(pic, Image.Image) else icon(pic, s), (box[0] + box[2]) / 2, (box[1] + box[3]) / 2)
def stars(img, x, y, have, of, s=30):
    d = ImageDraw.Draw(img)
    for i in range(of):
        cx = x + i * (s + 4) + s / 2; pts = []
        for k in range(10):
            a = -math.pi / 2 + k * math.pi / 5; r = s / 2 if k % 2 == 0 else s / 4.4; pts.append((cx + r * math.cos(a), y + r * math.sin(a)))
        d.polygon(pts, fill=(255, 196, 60) if i < have else (226, 214, 230), outline=INK)
def label(img, xy, s, size=36, fill=INK, anchor="lm", p=LIL): text(ImageDraw.Draw(img), xy, s, font(size, p), fill=fill, anchor=anchor)
def tag(img, cx, cy, s, col, size=26, fg=(255, 255, 255)):
    d = ImageDraw.Draw(img); w = d.textlength(s, font=font(size, LUCK)) + 28; chip(img, (int(cx - w / 2), cy - 20, int(cx + w / 2), cy + 20), s, col, size=size, fill=fg, sw=0 if fg != (255, 255, 255) else 4)
def bar(img, box, frac, col=GREEN, label=None):
    d = ImageDraw.Draw(img); x0, y0, x1, y1 = box; r = (y1 - y0) // 2
    d.rounded_rectangle([x0 - 4, y0 - 4, x1 + 4, y1 + 4], r + 4, fill=INK); d.rounded_rectangle(box, r, fill=(226, 214, 230))
    if frac > 0: d.rounded_rectangle([x0, y0, x0 + max(2 * r, int((x1 - x0) * frac)), y1], r, fill=col)
    if label: text(d, ((x0 + x1) / 2, (y0 + y1) / 2), label, font(int((y1 - y0) * 0.8)), sw=3)
def prize(img, x, y, pic, amount, s=64, col=(255, 226, 150)):
    """A small prize picture with its amount beside it; returns the next x."""
    tile(img, (x, y, x + s, y + s), pic, col, 8); d = ImageDraw.Draw(img); f = font(int(s * 0.42)); text(d, (x + s + 8, y + s / 2), amount, f, fill=INK, anchor="lm")
    return x + s + 8 + d.textlength(amount, font=f) + 16
def badge(img, cx, cy, n):
    d = ImageDraw.Draw(img); d.ellipse([cx - 20, cy - 20, cx + 20, cy + 20], fill=INK); d.ellipse([cx - 15, cy - 15, cx + 15, cy + 15], fill=(255, 90, 100)); text(d, (cx, cy), str(n), font(24, LUCK))
def sheet(title, entries, out, today_dir="../ug", foot=None):
    k = 0.6; fw, fh = int(W * k), int(H * k); gap = 24; pw = fw * 2 + gap; colw = pw + 70; rows = (len(entries) + 1) // 2
    sh = Image.new("RGB", (colw * 2 + 50, 130 + rows * (fh + 120) + 60), (245, 236, 226)); d = ImageDraw.Draw(sh)
    text(d, (50, 54), title, font(46), fill=INK, anchor="lm")
    for i, (scene, fn, name) in enumerate(entries):
        x = 50 + (i % 2) * colw; y = 120 + (i // 2) * (fh + 120)
        old = Image.open("%s/%s.png" % (today_dir, scene)).convert("RGB").resize((fw, fh), Image.LANCZOS); new = fn().convert("RGB"); new.save("new_%s.png" % scene); new = new.resize((fw, fh), Image.LANCZOS)
        for j, im in enumerate((old, new)):
            fx = x + j * (fw + gap); d.rounded_rectangle([fx - 8, y - 8, fx + fw + 8, y + fh + 8], 22, fill=(30, 20, 40)); sh.paste(im, (fx, y))
        text(d, (x + pw / 2, y + fh + 50), "%d  %s" % (i + 1, name), font(44), fill=INK)
        text(d, (x + 60, y + fh + 50), "today", font(28), fill=(130, 100, 120)); text(d, (x + pw - 60, y + fh + 50), "new", font(28), fill=(60, 150, 90))
    text(d, (50, sh.height - 40), foot or "Names, prices and counts follow today's menus where they show; the rest are examples. Same rules as the arcade mock: title band, picture cards, chunky buttons, 56 px touch size.", font(28), fill=INK, anchor="lm")
    sh.save(out); print("ok", sh.size)
