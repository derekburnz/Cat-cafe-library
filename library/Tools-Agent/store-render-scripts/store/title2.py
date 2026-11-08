"""The 10-27 picture with the final name (Derek 2026-11-02 18:42): CATCH A over CAT / CAFE, same style as title.py."""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
src, dst = sys.argv[1], sys.argv[2]
im = Image.open(src).convert('RGBA')
W, H = im.size
bold = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
layer = Image.new('RGBA', im.size, (0, 0, 0, 0))
cx = int(W * 0.74)
LINES = (('CATCH A', 150, 132, (255, 214, 92, 255)), ('CAT', 300, 236, (255, 255, 255, 255)),
         ('CAFE', 530, 236, (255, 255, 255, 255)))
def text(d, xy, s, size, fill, stroke, sw):
    f = ImageFont.truetype(bold, size)
    w = d.textlength(s, font=f)
    d.text((xy[0] - w / 2, xy[1]), s, font=f, fill=fill, stroke_width=sw, stroke_fill=stroke)
sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)
for (s, y, size, _) in LINES:
    text(sd, (cx + 10, y + 14), s, size, (70, 38, 22, 170), (70, 38, 22, 170), 16)
sh = sh.filter(ImageFilter.GaussianBlur(6))
d = ImageDraw.Draw(layer)
for (s, y, size, fill) in LINES:
    text(d, (cx, y), s, size, fill, (110, 62, 38, 255), 16 if size > 200 else 12)
text(d, (cx, 812), 'Catch strays. Run your cafe.', 54, (255, 255, 255, 255), (110, 62, 38, 255), 7)
out = Image.alpha_composite(Image.alpha_composite(im, sh), layer).convert('RGB')
out.save(dst)
print(out.size)
