"""Compose the pose renders into one labelled sheet. usage: python3 anims_sheet.py indir out.png [rows lo:hi]"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

ind, out = sys.argv[1], sys.argv[2]
COLS = [("blue", "Grey (Blue), greeter"), ("tabby", "Orange (Tabby), waiter"), ("tuxedo", "Black (Tuxedo), barista")]
ROWS = [
    ("walk", "Walk (A): legs swing in pairs, body bobs, tail sways"),
    ("sit", "Sit (B): blink, tail curls, head looks around"),
    ("paw", "Sit, paw up (B): wave hello or wash the face"),
    ("loaf", "Loaf (B style): slow blink, ears twitch"),
    ("sleep", "Sleep (B style): head down on the paws, slow breathing, Zzz"),
    ("eat", "Eat (A): head dips into the bowl"),
    ("stretch", "Stretch (A): front paws reach out, rear stays up"),
    ("standc", "Stand (C): working, small bounce"),
    ("stands", "Stand (S): working with the role's prop"),
]
if len(sys.argv) > 3:                                           # a slice of the rows, e.g. 0:5
    lo, hi = (int(v) for v in sys.argv[3].split(":"))
    ROWS = ROWS[lo:hi]
W, H = Image.open(os.path.join(ind, f"{ROWS[0][0]}_{COLS[0][0]}.png")).size
LBL, PAD, HEAD = 46, 6, 40
BG = (250, 244, 236)


def font(sz, bold=False):
    p = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(p, sz) if os.path.exists(p) else ImageFont.load_default()


sheet = Image.new("RGB", (len(COLS) * (W + PAD) + PAD, HEAD + len(ROWS) * (H + LBL + PAD) + PAD), BG)
d = ImageDraw.Draw(sheet)
for j, (_, title) in enumerate(COLS):
    d.text((PAD + j * (W + PAD) + 8, 8), title, fill=(90, 70, 60), font=font(24, True))
for i, (pose, label) in enumerate(ROWS):
    y = HEAD + i * (H + LBL + PAD)
    d.text((PAD + 6, y + 10), label, fill=(60, 40, 35), font=font(26, True))
    for j, (cat, _) in enumerate(COLS):
        p = os.path.join(ind, f"{pose}_{cat}.png")
        if os.path.exists(p):
            im = Image.open(p).convert("RGB")
            iw, ih = im.size
            cw, ch = iw * 0.74, ih * 0.74                       # zoom in on the cat
            box = (round((iw - cw) / 2), round(ih * 0.17), round((iw + cw) / 2), round(ih * 0.17 + ch))
            sheet.paste(im.crop(box).resize((W, H), Image.LANCZOS), (PAD + j * (W + PAD), y + LBL))
sheet.save(out)
print(out, sheet.size)
