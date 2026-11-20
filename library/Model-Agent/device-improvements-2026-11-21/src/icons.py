"""1H and NOW small bright corner chips (no dim) on the live J1 icon and on K2, for the Device Improvements push
(Sat Nov 21 20:00 UTC). python3 icons.py <spot TR|TL|...> [try]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image
from small import chip
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "icons")
BASES = {"J1": "/mnt/project-files/Growth-Agent/upload-pack-2026-11-16/1-icon-J1-main-blue/CatCafe_GameIcon_J1_HoldExcalipurr_Blue_1024.png",
         "K2": "/mnt/project-files/Model-Agent/icon-options-2026-11-17/CatCafe_GameIcon_K2_FaceExcalipurr_Bacon_Orange_1024.png"}
LABELS = {"1H": "1H", "NOW!": "Now"}
def icon(base, label, spot, y):
    img = Image.open(base).convert("RGBA").resize((1024, 1024), Image.LANCZOS); c = chip(label)
    x = 1024 - c.width - 6 if spot == "TR" else 6
    img.alpha_composite(c, (x, y)); return img.convert("RGB")
spot = sys.argv[1]; y = int(sys.argv[2]) if len(sys.argv) > 2 else 20
os.makedirs(OUT, exist_ok=True); tiles = []
for k, b in BASES.items():
    for l, n in LABELS.items():
        im = icon(b, l, spot, y); name = f"CatCafe_GameIcon_{k}_{n}"
        im.save(os.path.join(OUT, name + "_1024.png")); im.resize((512, 512), Image.LANCZOS).save(os.path.join(OUT, name + "_512.png")); tiles.append(im)
sh = Image.new("RGB", (len(tiles) * 310 + 10, 320 + 170), (245, 236, 226))
for i, t in enumerate(tiles):
    sh.paste(t.resize((300, 300), Image.LANCZOS), (10 + i * 310, 10)); sh.paste(t.resize((150, 150), Image.LANCZOS), (10 + i * 310 + 75, 325))
sh.save(os.path.join(OUT, "sheet.png"))
