"""Compose one area's draft sheet: title, hub vignette, labelled kit lineup.
usage: python3 area_sheet.py indir area "Title" out.png label1 label2 ...
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

ind, area, title, out = sys.argv[1:5]
labels = sys.argv[5:]
W, COLS, PAD = 2000, 5, 10
BG = (250, 244, 236)


def font(sz, bold=False):
    p = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(p, sz) if os.path.exists(p) else ImageFont.load_default()


vig = Image.open(os.path.join(ind, f"{area}_vignette.png")).convert("RGB")
vig = vig.resize((W - 2 * PAD, round(vig.size[1] * (W - 2 * PAD) / vig.size[0])), Image.LANCZOS)
tiles = []
for i, lab in enumerate(labels):
    p = os.path.join(ind, f"{area}_{i:02d}.png")
    if os.path.exists(p):
        tiles.append((lab, Image.open(p).convert("RGB")))
tw = (W - PAD * (COLS + 1)) // COLS
th = round(tiles[0][1].size[1] * tw / tiles[0][1].size[0]) if tiles else 0
LBL, HEAD = 40, 64
rows = (len(tiles) + COLS - 1) // COLS
H = HEAD + vig.size[1] + PAD * 2 + rows * (th + LBL + PAD) + PAD
sheet = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(sheet)
d.text((PAD + 6, 14), title, fill=(60, 40, 35), font=font(34, True))
sheet.paste(vig, (PAD, HEAD))
y0 = HEAD + vig.size[1] + PAD * 2
for i, (lab, im) in enumerate(tiles):
    r, c = divmod(i, COLS)
    x, y = PAD + c * (tw + PAD), y0 + r * (th + LBL + PAD)
    d.text((x + 6, y + 6), lab, fill=(60, 40, 35), font=font(26, True))
    sheet.paste(im.resize((tw, th), Image.LANCZOS), (x, y + LBL))
sheet.save(out)
print(out, sheet.size)
