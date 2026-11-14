import math, sys
from PIL import Image, ImageDraw, ImageFont
src = open('/mnt/project-files/Model-Agent/areas/next-three-2026-11-13/stations_fit_tier8.py').read()
ns = {}
exec(src.split('PATH = ')[0], ns)
R, HW, HD = ns['R'], ns['HW'], ns['HD']
F = '/usr/share/fonts/opentype/inter/Inter-%s.otf'
f_t, f_h, f_b, f_s = (ImageFont.truetype(F % w, s) for w, s in (('Bold', 44), ('SemiBold', 30), ('Regular', 24), ('Regular', 19)))
W, Hh = 2400, 1500
im = Image.new('RGB', (W, Hh), (251, 246, 238)); d = ImageDraw.Draw(im)
INK = (60, 42, 30); RED = (226, 68, 68); BLUE = (150, 188, 232); TAN = (190, 160, 128); GREY = (200, 190, 176); LIL = (206, 184, 216)
d.text((60, 40), 'Four new cafe work spots for the Water Park and Castle tiers', font=f_t, fill=INK)
d.text((60, 100), 'The room is full after Snowy. Two ways to fit them. Recommended: 1.', font=f_b, fill=INK)

def room(ox, oy, sc, ext=0.0):
    def P(x, z): return ox + (x + HW) * sc, oy + (z + HD) * sc
    d.rectangle([P(-HW, -HD), P(HW, HD + ext)], fill=(255, 252, 246), outline=INK, width=5)
    for n, x0, x1, z0, z1 in R:
        if n.startswith(('lane', 'aisle', 'queue', 'frontdoor', 'backdoor', 'ovendoor')): continue
        col = TAN if n.startswith(('table', 'counter', 'oven')) else LIL if n.startswith(('bed', 'nap')) else \
            GREY if n.startswith(('decor', 'idx', 'fish', 'collector', 'pickup')) else BLUE
        if ext and n in ('counter', 'oven', 'collector', 'pickup', 'barista_2') : pass
        d.rectangle([P(x0, z0), P(x1, z1)], fill=col, outline=(120, 104, 90), width=1)
    a, b = P(-3.5, -HD); c, e = P(3.5, -HD)
    d.rectangle([a, b - 6, c, e + 6], fill=(255, 252, 246)); d.text(((a + c) / 2 - 62, b - 34), 'front door', font=f_s, fill=INK)
    return P

def spot(P, x, z, label, side, r=1.0):
    cx, cy = P(x, z); s = r * (P(1, 0)[0] - P(0, 0)[0])
    d.ellipse([cx - s, cy - s, cx + s, cy + s], fill=RED, outline=(120, 20, 20), width=3)
    tw = d.textlength(label, font=f_s)
    if side == 'r': x, y = cx + s + 8, cy - 12
    elif side == 'l': x, y = cx - s - 8 - tw, cy - 12
    elif side == 'u': x, y = cx - tw / 2, cy - s - 30
    else: x, y = cx - tw / 2, cy + s + 6
    d.rounded_rectangle([x - 6, y - 3, x + tw + 6, y + 25], 6, fill=(255, 252, 246), outline=(226, 68, 68), width=1)
    d.text((x, y), label, font=f_s, fill=(120, 20, 20))

sc = 23.0
# option 1
d.text((60, 170), '1. Wall perches (recommended): no floor used, the room stays as it is', font=f_h, fill=INK)
P = room(90, 250, sc)
spot(P, 0.0, -HD + 0.9, 'greeter_5: perch over the front door', 'd')
spot(P, -HW + 0.9, -5.6, 'entertainer_5: toy shelf, 7 up', 'r')
spot(P, 0.0, HD - 0.9, 'barista_6: menu shelf over the counter', 'u')
spot(P, HW - 0.9, 7.9, 'entertainer_6: toy shelf, 7 up', 'l')
y = 250 + 34 * sc + 30
for k, t in enumerate(('Each cat sits on a shelf 7 to 8 studs up the wall, over head height,',
                       'with a cushion and its role sign. Greeter over the door, barista by the',
                       'menu, entertainers with a hanging toy. Nothing on the floor moves.')):
    d.text((90, y + k * 32), t, font=f_b, fill=INK)
# option 2
ox2 = 1290
d.text((ox2 - 30, 170), '2. Back room: the cafe grows 8 studs deeper', font=f_h, fill=INK)
sc2 = 23.0 * 34 / 42
P = room(ox2, 250, sc2, ext=8.0)
a = P(-HW, HD); b = P(HW, HD)
for x in range(int(a[0]), int(b[0]), 24): d.line([x, a[1], x + 12, a[1]], fill=RED, width=4)
spot(P, -6.0, HD + 4.0, 'barista_6', 'd'); spot(P, 6.0, HD + 4.0, 'greeter_5', 'd')
spot(P, -17.0, HD + 4.0, 'entertainer_5', 'd', 1.3); spot(P, 17.0, HD + 4.0, 'entertainer_6', 'd', 1.3)
y2 = 250 + 42 * sc2 + 48
for k, t in enumerate(('A new strip behind the counter wall, with two more cat trees. Every plot',
                       'gets bigger, so the back yard, the back door and the street spacing move.',
                       'More work and more risk, and the greeter ends up far from the door.')):
    d.text((ox2, y2 + k * 32), t, font=f_b, fill=INK)
# legend
ly = Hh - 70
for k, (col, t) in enumerate(((RED, 'new spot'), (BLUE, 'spots today'), (LIL, 'beds and nap spots'), (TAN, 'tables, counter, oven'), (GREY, 'decor, index, fish tank'))):
    x = 90 + k * 420
    d.rectangle([x, ly, x + 30, ly + 30], fill=col, outline=INK); d.text((x + 42, ly), t, font=f_b, fill=INK)
im.save(sys.argv[1])
