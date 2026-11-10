"""Event card text: stacked UPDATE / TONIGHT! on the left, thick dark outline, a soft shadow.
python3 compose.py raw.png out.png"""
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

F = "/tmp/claude-0/-home-user/222b7bc1-d218-5ad1-8308-8622d7b16e8e/scratchpad/fonts/LuckiestGuy.ttf"
raw, out = sys.argv[1], sys.argv[2]
im = Image.open(raw).convert("RGB").resize((1920, 1080), Image.LANCZOS)
W, H = im.size

lines = [("UPDATE", (255, 255, 255), 178), ("TONIGHT!", (255, 214, 64), 192)]
layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
d = ImageDraw.Draw(layer)
y = 320
boxes = []
for text, fill, size in lines:
    font = ImageFont.truetype(F, size)
    l, t, r, b = d.textbbox((0, 0), text, font=font, stroke_width=16)
    x = 70
    boxes.append((text, fill, font, x, y - t))
    y += (b - t) - 10
shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
sd = ImageDraw.Draw(shadow)
for text, fill, font, x, yy in boxes:
    sd.text((x + 10, yy + 14), text, font=font, fill=(40, 20, 10, 170), stroke_width=16, stroke_fill=(40, 20, 10, 170))
shadow = shadow.filter(ImageFilter.GaussianBlur(10))
for text, fill, font, x, yy in boxes:
    d.text((x, yy), text, font=font, fill=fill, stroke_width=16, stroke_fill=(52, 28, 18))
layer = layer.rotate(4, resample=Image.BICUBIC, center=(500, 520))
shadow = shadow.rotate(4, resample=Image.BICUBIC, center=(500, 520))
im = im.convert("RGBA")
im.alpha_composite(shadow)
im.alpha_composite(layer)
im.convert("RGB").save(out, optimize=True)
print("wrote", out)
