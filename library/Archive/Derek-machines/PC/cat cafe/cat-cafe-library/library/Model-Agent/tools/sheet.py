"""Before/after sheet: rows of (title, before.png, after.png, crop box or None). usage: sheet.py out.png title rows.json"""
import json, sys
from PIL import Image, ImageDraw, ImageFont
B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
out, title, rows = sys.argv[1], sys.argv[2], json.load(open(sys.argv[3]))
W, H, PAD, CAP = 760, 517, 16, 64
ft, fc, fl = ImageFont.truetype(B, 34), ImageFont.truetype(R, 22), ImageFont.truetype(B, 22)
sheet = Image.new("RGB", (PAD * 3 + W * 2, 90 + len(rows) * (H + CAP + PAD)), (250, 246, 238))
d = ImageDraw.Draw(sheet)
d.text((PAD, 24), title, font=ft, fill=(60, 45, 35))
y = 90
for r in rows:
    d.text((PAD, y + 8), r["title"], font=fc, fill=(60, 45, 35))
    for j, key in enumerate(("before", "after")):
        im = Image.open(r[key]).convert("RGB")
        if r.get("crop"):
            x0, y0, x1, y1 = r["crop"]
            im = im.crop((x0, y0, x1, y1))
        im = im.resize((W, H), Image.LANCZOS)
        x = PAD + j * (W + PAD)
        sheet.paste(im, (x, y + CAP - 20))
        tag = "BEFORE" if key == "before" else "AFTER"
        d.rectangle((x + 8, y + CAP - 12, x + 8 + (110 if j == 0 else 92), y + CAP + 18), fill=(60, 45, 35))
        d.text((x + 16, y + CAP - 10), tag, font=fl, fill=(255, 255, 255))
    y += H + CAP + PAD
sheet.save(out)
print(out, sheet.size)
