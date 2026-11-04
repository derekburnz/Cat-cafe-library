"""Compose the worker drafts into one labelled sheet. usage: python3 workers_sheet.py indir out.png"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

ind, out = sys.argv[1], sys.argv[2]
COLS = [("barista", "Tuxedo", "Barista"), ("waiter", "Tabby", "Waiter"), ("greeter", "Calico", "Greeter"),
        ("entertainer", "Siamese", "Entertainer")]
ROWS = [
    ("A", "A  Walking, in the role outfit (strays and staff on the move)", [f"A_{r}" for r, _, _ in COLS], None),
    ("B", "B  Sitting, in the role outfit (relaxing, or working at a station)", [f"B_{r}" for r, _, _ in COLS], None),
    ("C", "C  Your Stand-up, in the role outfit", [f"C_{r}" for r, _, _ in COLS], None),
    ("S", "S  New standing worker: chibi like A and B, holding the role's prop", [f"S_{r}" for r, _, _ in COLS], None),
    ("L", "L  Loaf in B's blocky style, eyes closed, for idling in the cafe", [f"L_{c.lower()}" for _, c, _ in COLS],
     [c for _, c, _ in COLS]),
    ("X", "Siamese coat: before and after (smaller dark muzzle, cream legs with dark paws)",
     ["A_siamese_old", "A_siamese_new", "B_siamese_old", "B_siamese_new"],
     ["A before", "A after", "B before", "B after"]),
]
W, H = Image.open(os.path.join(ind, ROWS[0][2][0] + ".png")).size
LBL, PAD, HEAD = 46, 6, 40
BG = (250, 244, 236)


def font(sz, bold=False):
    p = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(p, sz) if os.path.exists(p) else ImageFont.load_default()


sheet = Image.new("RGB", (len(COLS) * (W + PAD) + PAD, HEAD + len(ROWS) * (H + LBL + PAD) + PAD), BG)
d = ImageDraw.Draw(sheet)
for j, (_, cat, title) in enumerate(COLS):
    d.text((PAD + j * (W + PAD) + 8, 8), f"{title} ({cat})", fill=(90, 70, 60), font=font(24, True))
for i, (_, label, keys, caps) in enumerate(ROWS):
    y = HEAD + i * (H + LBL + PAD)
    d.text((PAD + 6, y + 10), label, fill=(60, 40, 35), font=font(26, True))
    for j, k in enumerate(keys):
        p = os.path.join(ind, k + ".png")
        if os.path.exists(p):
            im = Image.open(p).convert("RGB")
            iw, ih = im.size
            cw, ch = iw * 0.72, ih * 0.72                       # zoom in on the cat
            box = (round((iw - cw) / 2), round(ih * 0.2), round((iw + cw) / 2), round(ih * 0.2 + ch))
            sheet.paste(im.crop(box).resize((W, H), Image.LANCZOS), (PAD + j * (W + PAD), y + LBL))
        if caps:
            d.text((PAD + j * (W + PAD) + 10, y + LBL + 8), caps[j], fill=(90, 70, 60), font=font(22))
if sheet.size[0] > 2000:
    f = 2000 / sheet.size[0]
    sheet = sheet.resize((2000, round(sheet.size[1] * f)), Image.LANCZOS)
sheet.save(out)
print(out, sheet.size)
