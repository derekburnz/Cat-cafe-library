"""#4593 mock-up (drawn, not a game capture): an outfit pack's picture on its Store tile, before and after."""
from PIL import Image, ImageDraw, ImageFont
P = "/mnt/project-files/Model-Agent/for-derek-2026-11-13/packs/"
F = lambda n: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", n)
T, B = 300, 9          # tile and outline
def tile(name, r):
    im = Image.new("RGBA", (T + 60, T + 60), (58, 40, 28, 255)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([30 - B, 30 - B, 30 + T + B, 30 + T + B], int(0.26 * T) + B, fill=(26, 16, 12))
    d.rounded_rectangle([30, 30, 30 + T, 30 + T], int(0.26 * T), fill=(255, 255, 255))
    pic = Image.open(P + name + "-icon.png").convert("RGBA").resize((T, T), Image.LANCZOS)
    m = Image.new("L", (T, T), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, T, T], r, fill=255)
    im.paste(pic, (30, 30), m); return im
names = ["winter", "stylish", "chef", "space"]
out = Image.new("RGB", (4 * (T + 60) + 40, 2 * (T + 60) + 150), (38, 28, 20)); d = ImageDraw.Draw(out)
for row, (label, r) in enumerate((("BEFORE: picture corners over the outline", 12), ("AFTER: picture inside the tile", int(0.26 * T)))):
    y = 20 + row * (T + 130)
    d.text((30, y), label, font=F(30), fill=(255, 201, 77))
    for i, n in enumerate(names):
        out.paste(tile(n, r), (20 + i * (T + 60), y + 50))
out.save("pack-corners-before-after.png"); print(out.size)
