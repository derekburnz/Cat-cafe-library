# Storyboard: the Rift Run cutscene for Mythic and Secret trait pulls, plus a short Legendary one. Drawn with Pillow.
import math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H = 3100, 1760
B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
f = lambda p, s: ImageFont.truetype(p, s)
TIERS = [("COMMON", (190, 190, 200)), ("UNCOMMON", (110, 220, 130)), ("RARE", (90, 160, 255)),
         ("EPIC", (180, 110, 255)), ("LEGENDARY", (255, 200, 70)), ("MYTHIC", (255, 110, 190))]
SECRET = (235, 230, 255)
img = Image.new("RGB", (W, H), (34, 28, 44))
d = ImageDraw.Draw(img)
d.text((60, 30), "Trait pulls, Mythic and up: the Rift Run (about 12 s, Secret about 15 s)  +  a short Legendary moment (about 4 s)", font=f(B, 46), fill=(255, 244, 230))
d.text((60, 96), "Your own cat is the star. Everything else on screen is hidden while it plays, and pop-ups (food bowl, toasts, banners) wait until it ends. It can't be skipped.", font=f(R, 30), fill=(220, 205, 230))
PW, PH = 720, 470; GX, GY = 60, 170; GAP = 36
rng = random.Random(11)

def panel(i, top, bot):
    col, row = i % 4, i // 4
    x, y = GX + col * (PW + GAP), GY + row * (PH + 330)
    p = Image.new("RGB", (PW, PH)); pd = ImageDraw.Draw(p)
    for k in range(PH):
        t = k / PH
        pd.line([(0, k), (PW, k)], fill=tuple(int(top[j] * (1 - t) + bot[j] * t) for j in range(3)))
    return x, y, p, pd

def stars(pd, n, c=(255, 255, 255), area=(0, 0, PW, 300)):
    for _ in range(n):
        sx, sy, r = rng.randint(area[0], area[2]), rng.randint(area[1], area[3]), rng.randint(1, 4)
        pd.ellipse([sx - r, sy - r, sx + r, sy + r], fill=c)

def cat(pd, cx, cy, s=1.0, c=(250, 190, 120), run=False):
    pd.ellipse([cx - 44*s, cy - 26*s, cx + 44*s, cy + 22*s], fill=c)
    hx = cx + (34*s if run else 0); hy = cy - (40*s if run else 60*s)
    pd.ellipse([hx - 26*s, hy - 24*s, hx + 26*s, hy + 24*s], fill=c)
    pd.polygon([(hx - 22*s, hy - 12*s), (hx - 16*s, hy - 44*s), (hx - 2*s, hy - 18*s)], fill=c)
    pd.polygon([(hx + 22*s, hy - 12*s), (hx + 16*s, hy - 44*s), (hx + 2*s, hy - 18*s)], fill=c)
    pd.ellipse([hx - 12*s, hy - 6*s, hx - 4*s, hy + 2*s], fill=(40, 30, 40))
    pd.ellipse([hx + 4*s, hy - 6*s, hx + 12*s, hy + 2*s], fill=(40, 30, 40))
    pd.line([(cx - 44*s, cy - 6*s), (cx - 80*s, cy - 46*s)], fill=c, width=int(12*s))
    if run:
        for lx, ang in ((-28, -25), (-10, 30), (14, -30), (32, 25)):
            pd.line([(cx + lx*s, cy + 14*s), (cx + lx*s + math.sin(math.radians(ang))*30*s, cy + 44*s)], fill=c, width=int(9*s))
    else:
        for lx in (-28, -10, 14, 32):
            pd.line([(cx + lx*s, cy + 14*s), (cx + lx*s, cy + 40*s)], fill=c, width=int(9*s))

def rift(pd, cx, cy, h, w, c=(255, 110, 190)):
    for k in range(6, 0, -1):
        g = tuple(min(255, int(c[j] * (0.35 + k * 0.1))) for j in range(3))
        pd.ellipse([cx - w * k / 6, cy - h * k / 6, cx + w * k / 6, cy + h * k / 6], outline=g, width=4)
    pd.ellipse([cx - w * 0.35, cy - h * 0.6, cx + w * 0.35, cy + h * 0.6], fill=(20, 8, 30))

def meteor(pd, x, y, s=1.0):
    pd.line([(x, y), (x - 90*s, y - 70*s)], fill=(255, 170, 90), width=int(10*s))
    pd.line([(x, y), (x - 60*s, y - 46*s)], fill=(255, 230, 160), width=int(5*s))
    pd.ellipse([x - 16*s, y - 16*s, x + 16*s, y + 16*s], fill=(255, 140, 70))

def path(pd, c=(80, 70, 110)):
    pd.polygon([(PW * 0.5 - 30, 250), (PW * 0.5 + 30, 250), (PW + 60, PH), (-60, PH)], fill=c)
    for k in range(5):
        yy = 270 + k * 45
        pd.line([(PW * 0.5 - 40 - k * 70, yy), (PW * 0.5 + 40 + k * 70, yy)], fill=(100, 90, 140), width=2)

def gate(pd, cx, cy, s, colour, word=None, burst=0):
    pd.arc([cx - 90*s, cy - 130*s, cx + 90*s, cy + 50*s], 180, 360, fill=colour, width=int(10*s))
    pd.line([(cx - 90*s, cy - 40*s), (cx - 90*s, cy + 70*s)], fill=colour, width=int(10*s))
    pd.line([(cx + 90*s, cy - 40*s), (cx + 90*s, cy + 70*s)], fill=colour, width=int(10*s))
    for k in range(burst):
        a = 2 * math.pi * k / max(1, burst)
        pd.line([(cx + math.cos(a) * 110*s, cy - 40*s + math.sin(a) * 110*s), (cx + math.cos(a) * 150*s, cy - 40*s + math.sin(a) * 150*s)], fill=colour, width=int(4*s))
    if word:
        pd.text((cx, cy - 175*s), word, font=f(B, int(30*s)), fill=colour, anchor="mm")

def hud_hidden(pd):
    pd.rectangle([0, 0, PW, 40], fill=(0, 0, 0)); pd.rectangle([0, PH - 40, PW, PH], fill=(0, 0, 0))

def finish(x, y, p, num, title, lines, tag=None):
    p = p.filter(ImageFilter.GaussianBlur(0.5))
    img.paste(p, (x, y))
    d.rectangle([x, y, x + PW, y + PH], outline=(255, 244, 230), width=4)
    d.ellipse([x + 14, y + 14, x + 68, y + 68], fill=(255, 244, 230))
    d.text((x + 41, y + 41), str(num), font=f(B, 32), fill=(34, 28, 44), anchor="mm")
    if tag:
        tw = d.textlength(tag, font=f(B, 24)) + 30
        d.rounded_rectangle([x + PW - tw - 14, y + 18, x + PW - 14, y + 58], radius=18, fill=(255, 214, 120))
        d.text((x + PW - 14 - tw / 2, y + 38), tag, font=f(B, 24), fill=(34, 28, 44), anchor="mm")
    d.text((x, y + PH + 16), title, font=f(B, 32), fill=(255, 244, 230))
    for k, line in enumerate(lines):
        d.text((x, y + PH + 62 + k * 34), line, font=f(R, 25), fill=(220, 205, 230))

# 1 the pull
x, y, p, pd = panel(0, (80, 140, 120), (60, 90, 70))
pd.rectangle([0, 320, PW, PH], fill=(70, 110, 80))
pd.ellipse([210, 330, 510, 420], fill=(120, 110, 140)); pd.ellipse([235, 340, 485, 410], fill=(255, 150, 210))
for k in range(14):
    a = 2 * math.pi * k / 14
    pd.line([(360 + math.cos(a) * 60, 300 + math.sin(a) * 60), (360 + math.cos(a) * 200, 300 + math.sin(a) * 200)], fill=(255, 230, 245), width=5)
pd.ellipse([300, 240, 420, 360], fill=(255, 245, 250))
hud_hidden(pd)
finish(x, y, p, 1, "0 s  The pool flares white", ["The HUD, banners and the food bowl hide.", "Pop-ups wait in line until the end.", "Black bars slide in."], "Mythic+")

# 2 the rift realm
x, y, p, pd = panel(1, (40, 16, 70), (110, 50, 120))
stars(pd, 70)
rift(pd, 360, 200, 70, 40)
path(pd)
for ix, iy in ((90, 200), (610, 170), (560, 330)):
    pd.polygon([(ix - 50, iy), (ix + 50, iy), (ix + 30, iy + 40), (ix - 30, iy + 40)], fill=(70, 60, 100))
cat(pd, 360, 400, 0.9)
hud_hidden(pd)
finish(x, y, p, 2, "1 s  Cut to the Rift Realm", ["Your own cat, coat and all, on a floating path.", "A far rift glows at the end of it.", "Floating islands, slow drifting stars."])

# 3 the run
x, y, p, pd = panel(2, (40, 16, 70), (110, 50, 120))
stars(pd, 50); rift(pd, 360, 190, 60, 34)
path(pd)
meteor(pd, 230, 300, 1.0); meteor(pd, 560, 230, 0.8); meteor(pd, 430, 120, 0.6)
pd.ellipse([200, 380, 270, 400], fill=(255, 150, 80))
cat(pd, 420, 400, 0.8, run=True)
hud_hidden(pd)
finish(x, y, p, 3, "2 s  The cat runs for the rift", ["Meteors fall; it hops left and right to dodge.", "Each near miss throws sparks, no damage.", "Camera low behind it, a gentle sway."])

# 4 the tier gates
x, y, p, pd = panel(3, (30, 12, 60), (90, 40, 110))
stars(pd, 40)
path(pd)
for k, (word, colour) in enumerate(TIERS):
    s = 0.42 + k * 0.1
    gx = 60 + k * 120
    gate(pd, gx, 300 - k * 14, s, colour, word if k in (0, 2, 4, 5) else None, burst=k * 3)
cat(pd, 640, 420, 0.6, run=True)
hud_hidden(pd)
finish(x, y, p, 4, "3 to 9 s  A gate for every tier", ["COMMON, UNCOMMON, RARE, EPIC, LEGENDARY, MYTHIC.", "Each gate flashes its word, about 1 s apart,", "with a bigger burst, sound and speed each time."])

# 5 mythic rift opens
x, y, p, pd = panel(4, (60, 10, 50), (180, 60, 130))
stars(pd, 60, (255, 200, 230))
rift(pd, 360, 220, 190, 120)
for k in range(24):
    a = 2 * math.pi * k / 24
    pd.line([(360 + math.cos(a) * 150, 220 + math.sin(a) * 210), (360 + math.cos(a) * 230, 220 + math.sin(a) * 290)], fill=(255, 150, 210), width=4)
cat(pd, 360, 250, 0.9, run=True)
pd.text((360, 420), "MYTHIC", font=f(B, 54), fill=(255, 140, 200), anchor="mm")
hud_hidden(pd)
finish(x, y, p, 5, "9 s  The rift tears open", ["The cat leaps through as the MYTHIC gate", "bursts: the biggest burst, slow motion.", "Everything flashes pink, then white."])

# 6 back at the pool
x, y, p, pd = panel(5, (60, 40, 90), (60, 90, 70))
pd.rectangle([0, 340, PW, PH], fill=(70, 110, 80))
pd.ellipse([210, 350, 510, 430], fill=(120, 110, 140)); pd.ellipse([235, 360, 485, 420], fill=(255, 150, 210))
pd.rectangle([330, 40, 390, 390], fill=(255, 190, 230))
cat(pd, 360, 200, 0.8)
pd.rounded_rectangle([470, 90, 700, 250], radius=16, fill=(255, 246, 232))
pd.text((585, 125), "MYTHIC", font=f(B, 28), fill=(200, 60, 140), anchor="mm")
pd.text((585, 170), "Trait name", font=f(B, 26), fill=(44, 22, 66), anchor="mm")
pd.text((585, 210), "what it does", font=f(R, 22), fill=(106, 78, 126), anchor="mm")
hud_hidden(pd)
finish(x, y, p, 6, "10 to 12 s  Back at the pool", ["The cat drops out of the sky onto the pillar", "(today's scene), the camera circles once,", "then the trait card. Pop-ups come back after."])

# 7 secret
x, y, p, pd = panel(6, (5, 5, 12), (25, 20, 45))
stars(pd, 120, SECRET, (0, 0, PW, PH))
gate(pd, 360, 300, 1.2, SECRET, "SECRET", burst=24)
pts = [(300, 160), (340, 120), (380, 130), (420, 110), (440, 160), (400, 200), (330, 200)]
for a, b in zip(pts, pts[1:] + pts[:1]):
    pd.line([a, b], fill=SECRET, width=3)
for q in pts:
    pd.ellipse([q[0] - 6, q[1] - 6, q[0] + 6, q[1] + 6], fill=SECRET)
pd.ellipse([340, 360, 380, 400], fill=(10, 10, 20))
hud_hidden(pd)
finish(x, y, p, 7, "Secret only: one more gate, in the dark", ["After MYTHIC the realm goes black. A white", "SECRET gate, the star cat in the sky, the cat", "a dark shape. About 3 s more."], "Secret")

# 8 legendary short
x, y, p, pd = panel(7, (90, 130, 110), (60, 90, 70))
pd.rectangle([0, 320, PW, PH], fill=(70, 110, 80))
pd.ellipse([210, 330, 510, 420], fill=(120, 110, 140)); pd.ellipse([235, 340, 485, 410], fill=(255, 220, 120))
for k in range(18):
    a = 2 * math.pi * k / 18
    pd.line([(360 + math.cos(a) * 90, 250 + math.sin(a) * 90), (360 + math.cos(a) * 170, 250 + math.sin(a) * 170)], fill=(255, 210, 90), width=5)
cat(pd, 360, 260, 0.75)
for k, (word, colour) in enumerate(TIERS[2:5]):
    pd.text((110 + k * 250, 70), word, font=f(B, 30 + k * 6), fill=colour, anchor="mm")
for _ in range(40):
    cx_, cy_ = rng.randint(30, PW - 30), rng.randint(90, 330)
    pd.rectangle([cx_, cy_, cx_ + 8, cy_ + 14], fill=rng.choice([(255, 214, 90), (255, 244, 200), (255, 180, 60)]))
hud_hidden(pd)
finish(x, y, p, 8, "Legendary: short gold moment, 4 s", ["At the pool: a gold ring bursts, your cat hops", "out spinning, RARE, EPIC, LEGENDARY flash in,", "gold confetti, then the card. No realm."], "Legendary")

d.text((60, H - 64), "Rules: no flashing faster than 3 a second; Reduce Motion keeps it calm (no shake, softer fades); phones and tablets get fewer meteors and particles; behind a switch until Studio passes.", font=f(R, 27), fill=(220, 205, 230))
img.save("/mnt/project-files/Motion-FX-Agent/for-derek-2026-11-13/rift-run/rift-run-storyboard.png")
