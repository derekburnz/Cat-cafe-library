"""Event picture for the menus update: 1920 x 1080, three of the new menus and the title."""
from PIL import Image, ImageDraw, ImageFilter
from kit import *
W2, H2 = 1920, 1080
img = Image.new("RGBA", (W2, H2), (122, 86, 190, 255)); d = ImageDraw.Draw(img)
for y in range(H2):
    t = y / H2; d.line([(0, y), (W2, y)], fill=(int(255 - 110 * t), int(170 - 80 * t), int(120 + 80 * t), 255))
import math
ray = Image.new("RGBA", (W2, H2), (0, 0, 0, 0)); rd = ImageDraw.Draw(ray)
for i in range(0, 24, 2):
    a0 = i * math.pi / 12; a1 = (i + 1) * math.pi / 12; rd.polygon([(960, 620), (960 + 2200 * math.cos(a0), 620 + 2200 * math.sin(a0)), (960 + 2200 * math.cos(a1), 620 + 2200 * math.sin(a1))], fill=(255, 255, 255, 26))
img.alpha_composite(ray)
def shot(name, w, ang, cx, cy):
    im = Image.open(name).convert("RGBA").crop((30, 6, 1304, 744)); h = int(im.height * w / im.width); im = im.resize((w, h), Image.LANCZOS)
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], 34, fill=255); im.putalpha(m)
    sh = Image.new("RGBA", (w + 80, h + 80), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle([40, 52, w + 40, h + 52], 34, fill=(30, 10, 60, 150)); sh = sh.filter(ImageFilter.GaussianBlur(14)); sh.alpha_composite(im, (40, 34))
    sh = sh.rotate(ang, expand=True, resample=Image.BICUBIC); img.alpha_composite(sh, (int(cx - sh.width / 2), int(cy - sh.height / 2)))
shot("new_Spin.png", 720, 7, 390, 700); shot("new_Cannon.png", 720, -7, 1530, 700); shot("new_MysticPool.png", 860, 0, 960, 690)
d = ImageDraw.Draw(img)
text(d, (960, 130), "NEW STATION MENUS", font(150, LUCK), sw=16)
text(d, (960, 262), "Every shop got a new look", font(64), fill=(255, 240, 150), sw=10)
img.convert("RGB").save("CatCafe_Event_Draft_StationMenus.png"); print(img.size)
