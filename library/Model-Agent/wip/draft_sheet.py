"""Compose the draft renders into one labelled sheet. usage: python3 draft_sheet.py indir out.png [rows]"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

ind, out = sys.argv[1], sys.argv[2]
rows = sys.argv[3].split(",") if len(sys.argv) > 3 else ["Now", "A", "B", "C", "D", "E", "F"]
NAMES = {"Now": "Now: the current cat, for comparison",
         "A": "A  Chibi: blocky, on all fours, big head", "B": "B  Sitter: blocky, sitting, tail round the feet",
         "C": "C  Stand-up: blocky, standing on two legs", "D": "D  Kitten: round, on all fours",
         "E": "E  Loaf: round, legs tucked under, simplest", "F": "F  Buddy: round, standing like a plush"}
COLS = [("tabby_3q", "Tabby"), ("tabby_side", "side"), ("tabby_front", "front"), ("siamese_3q", "Siamese coat"),
        ("calico_3q", "Calico coat")]
W, H = Image.open(os.path.join(ind, f"{rows[0]}_{COLS[0][0]}.png")).size
LBL, PAD = 46, 6
BG = (250, 244, 236)


def font(sz, bold=False):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else
              "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",):
        if os.path.exists(p):
            return ImageFont.truetype(p, sz)
    return ImageFont.load_default()


head = 34
sheet = Image.new("RGB", (len(COLS) * (W + PAD) + PAD, head + len(rows) * (H + LBL + PAD) + PAD), BG)
d = ImageDraw.Draw(sheet)
for j, (_, title) in enumerate(COLS):
    d.text((PAD + j * (W + PAD) + 8, 8), title, fill=(90, 70, 60), font=font(20))
for i, r in enumerate(rows):
    y = head + i * (H + LBL + PAD)
    d.text((PAD + 6, y + 10), NAMES.get(r, r), fill=(60, 40, 35), font=font(26, True))
    for j, (v, _) in enumerate(COLS):
        p = os.path.join(ind, f"{r}_{v}.png")
        if os.path.exists(p):
            sheet.paste(Image.open(p).convert("RGB"), (PAD + j * (W + PAD), y + LBL))
if sheet.size[0] > 2200:
    f = 2200 / sheet.size[0]
    sheet = sheet.resize((2200, round(sheet.size[1] * f)), Image.LANCZOS)
sheet.save(out)
print(out, sheet.size)
