"""Before and after sheets for Derek: the old picture on the left, the rework on the right.
python3 before_after.py OL | NKP"""
import sys
import os
from PIL import Image, ImageDraw, ImageFont

D = "/mnt/project-files/Tools-Agent/store-pictures-2026-11-02-set3"
FONT = ImageFont.truetype(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "fonts", "LilitaOne.ttf"), 34)
SETS = {
    "OL": [("O  Cat Cannon", "CatCafe_Thumb_O_PlayerCannon.png", "CatCafe_Thumb_O_PlayerCannon_v2.png"),
           ("L  Mythical earner", "CatCafe_Thumb_L_TopEarner.png", "CatCafe_Thumb_L_TopEarner_v2.png")],
    "NKP": [("N  Mythical catch", "CatCafe_Thumb_N_PlayerCatch.png", "CatCafe_Thumb_N_PlayerCatch_v2.png"),
            ("K  Rainbow coat", "CatCafe_Thumb_K_RainbowOdds.png", "CatCafe_Thumb_K_RainbowOdds_v2.png"),
            ("P  Name picture", "CatCafe_Thumb_P_CafeNamed.png", "CatCafe_Thumb_P_CafeNamed_v2.png")],
}
which = sys.argv[1] if len(sys.argv) > 1 else "OL"
rows = SETS[which]
w, h, pad, top = 960, 540, 24, 60
sheet = Image.new("RGB", (pad * 3 + w * 2, pad + len(rows) * (h + top + pad)), (34, 36, 44))
d = ImageDraw.Draw(sheet)
for i, (label, old, new) in enumerate(rows):
    y = pad + i * (h + top + pad)
    for j, (name, tag) in enumerate(((old, "before"), (new, "after"))):
        x = pad + j * (w + pad)
        d.text((x, y + 8), f"{label}: {tag}", font=FONT, fill=(255, 255, 255))
        im = Image.open(os.path.join(D, name)).convert("RGB").resize((w, h), Image.LANCZOS)
        sheet.paste(im, (x, y + top))
out = os.path.join(D, f"rework-{'-'.join(which)}-before-after-2026-11-03.jpg")
sheet.save(out, quality=90)
print("wrote", out, os.path.getsize(out) // 1024, "KB")
