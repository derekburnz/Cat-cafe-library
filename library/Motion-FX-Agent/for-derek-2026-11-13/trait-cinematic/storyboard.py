# Storyboard for #3908: Mythic and Secret trait rolls as a whole scene cinematic. Drawn with Pillow.
import math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H = 2400, 1720
B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
f = lambda p, s: ImageFont.truetype(p, s)
MYTH = (255, 120, 200); SECRET = (226, 214, 255); GOLD = (255, 214, 120)
img = Image.new("RGB", (W, H), (34, 28, 44))
d = ImageDraw.Draw(img)
d.text((60, 36), "Mythic and Secret trait rolls: a whole scene moment", font=f(B, 58), fill=(255, 244, 230))
d.text((60, 110), "About 6 s for Mythic, 8 s for Secret. The roller gets the camera; everyone nearby sees the pool erupt; the whole server gets the banner.", font=f(R, 30), fill=(220, 205, 230))
PW, PH = 740, 520; GX, GY = 60, 180; GAP = 40
rng = random.Random(7)

def panel(i, title, sub, sky_top, sky_bot):
    col, row = i % 3, i // 3
    x, y = GX + col * (PW + GAP), GY + row * (PH + 240)
    p = Image.new("RGB", (PW, PH))
    pd = ImageDraw.Draw(p)
    for k in range(PH):
        t = k / PH
        pd.line([(0, k), (PW, k)], fill=tuple(int(sky_top[j] * (1 - t) + sky_bot[j] * t) for j in range(3)))
    return x, y, p, pd

def ground(pd, colour=(70, 110, 80)):
    pd.rectangle([0, 360, PW, PH], fill=colour)
    pd.ellipse([-80, 330, PW + 80, 420], fill=colour)

def pool(pd, cx=370, cy=400, glow=None):
    pd.ellipse([cx - 150, cy - 40, cx + 150, cy + 40], fill=(120, 110, 140))
    pd.ellipse([cx - 125, cy - 30, cx + 125, cy + 30], fill=glow or (90, 170, 220))

def cat(pd, cx, cy, s=1.0, c=(250, 200, 140)):
    pd.ellipse([cx - 40*s, cy - 30*s, cx + 40*s, cy + 30*s], fill=c)
    pd.ellipse([cx - 28*s, cy - 80*s, cx + 28*s, cy - 30*s], fill=c)
    pd.polygon([(cx - 26*s, cy - 70*s), (cx - 18*s, cy - 98*s), (cx - 6*s, cy - 76*s)], fill=c)
    pd.polygon([(cx + 26*s, cy - 70*s), (cx + 18*s, cy - 98*s), (cx + 6*s, cy - 76*s)], fill=c)
    pd.ellipse([cx - 14*s, cy - 62*s, cx - 6*s, cy - 54*s], fill=(40, 30, 40))
    pd.ellipse([cx + 6*s, cy - 62*s, cx + 14*s, cy - 54*s], fill=(40, 30, 40))

def player(pd, cx, cy):
    pd.rectangle([cx - 14, cy - 60, cx + 14, cy], fill=(90, 140, 230))
    pd.ellipse([cx - 16, cy - 92, cx + 16, cy - 60], fill=(250, 220, 180))

def stars(pd, n, colour, area=(0, 0, PW, 330), size=(2, 5)):
    for _ in range(n):
        sx, sy = rng.randint(area[0], area[2]), rng.randint(area[1], area[3])
        r = rng.randint(*size)
        pd.ellipse([sx - r, sy - r, sx + r, sy + r], fill=colour)

def bars(pd):
    pd.rectangle([0, 0, PW, 46], fill=(0, 0, 0)); pd.rectangle([0, PH - 46, PW, PH], fill=(0, 0, 0))

def finish(x, y, p, num, title, sub, secret):
    p = p.filter(ImageFilter.GaussianBlur(0.6))
    img.paste(p, (x, y))
    d.rectangle([x, y, x + PW, y + PH], outline=(255, 244, 230), width=4)
    d.ellipse([x + 14, y + 14, x + 70, y + 70], fill=(255, 244, 230))
    d.text((x + 42, y + 42), str(num), font=f(B, 34), fill=(34, 28, 44), anchor="mm")
    ty = y + PH + 12
    for text, font, colour in ((title, f(B, 29), (255, 244, 230)), (sub, f(R, 24), (215, 200, 225)), ("Secret: " + secret if secret else "", f(R, 24), SECRET)):
        line = ""
        for word in text.split():
            trial = (line + " " + word).strip()
            if d.textlength(trial, font=font) > PW:
                d.text((x, ty), line, font=font, fill=colour); ty += font.size + 8; line = word
            else:
                line = trial
        if line:
            d.text((x, ty), line, font=font, fill=colour); ty += font.size + 10

# 1 The world holds its breath
x, y, p, pd = panel(0, "", "", (90, 150, 210), (170, 200, 230))
ground(pd); pool(pd, glow=(150, 120, 220)); player(pd, 560, 380)
pd.rectangle([0, 0, PW, PH], outline=None)
ov = Image.new("RGBA", (PW, PH), (20, 10, 40, 120)); p.paste(Image.alpha_composite(p.convert("RGBA"), ov).convert("RGB"))
pd = ImageDraw.Draw(p)
for k in range(5):
    pd.arc([370 - 60 - k*14, 400 - 18 - k*5, 370 + 60 + k*14, 400 + 18 + k*5], 0, 300, fill=MYTH, width=3)
bars(pd)
finish(x, y, p, 1, "The world holds its breath (0 to 1 s)", "Music ducks, the square dims, letterbox bars, the pool starts to swirl.", "the sky fades to night with stars.")

# 2 Camera sweeps to the pool
x, y, p, pd = panel(1, "", "", (40, 30, 80), (110, 80, 140))
ground(pd, (50, 80, 70)); pool(pd, glow=MYTH)
pd.arc([90, 120, 650, 480], 200, 340, fill=(255, 244, 230), width=6)
pd.polygon([(640, 250), (612, 228), (606, 262)], fill=(255, 244, 230))
d2 = pd; d2.text((470, 150), "camera orbit", font=f(R, 26), fill=(255, 244, 230))
for k in range(16):
    a = k / 16 * math.tau; r1, r2 = 150, 175
    pd.line([(370 + math.cos(a)*r1, 400 + math.sin(a)*r1*0.27), (370 + math.cos(a)*r2, 400 + math.sin(a)*r2*0.27)], fill=MYTH, width=4)
bars(pd)
finish(x, y, p, 2, "Camera sweeps off you to the pool (1 to 2 s)", "A slow half orbit, only on your screen. Mythic and Secret cannot be skipped.", "a ring of starlight runs out across the square.")

# 3 Eruption
x, y, p, pd = panel(2, "", "", (30, 20, 60), (80, 50, 110))
stars(pd, 40, (255, 240, 255)); ground(pd, (45, 70, 65)); pool(pd, glow=(255, 200, 240))
pd.polygon([(320, 400), (420, 400), (470, 0), (270, 0)], fill=(255, 170, 225))
pd.polygon([(345, 400), (395, 400), (420, 0), (320, 0)], fill=(255, 235, 250))
for k in range(3):
    pd.ellipse([370 - 190 - k*90, 400 - 40 - k*18, 370 + 190 + k*90, 400 + 40 + k*18], outline=MYTH, width=5)
stars(pd, 60, GOLD, (0, 0, PW, 360), (3, 7))
bars(pd)
finish(x, y, p, 3, "The pool erupts (2 to 3.5 s)", "A pillar of light, rings across the whole square, confetti and stars.", "five pillars, starlight colours, an aurora over the sky.")

# 4 Cat rises
x, y, p, pd = panel(3, "", "", (25, 15, 55), (70, 40, 100))
stars(pd, 50, (255, 240, 255)); ground(pd, (40, 60, 60)); pool(pd, glow=(255, 200, 240))
pd.polygon([(330, 400), (410, 400), (430, 0), (310, 0)], fill=(255, 190, 230))
cat(pd, 370, 260, 1.4)
for k in range(10):
    a = k / 10 * math.tau
    pd.ellipse([370 + math.cos(a)*120 - 8, 200 + math.sin(a)*40 - 8, 370 + math.cos(a)*120 + 8, 200 + math.sin(a)*40 + 8], fill=GOLD)
bars(pd)
finish(x, y, p, 4, "Your cat rises and spins (3.5 to 5 s)", "The cat floats up the pillar, sparkles circle it, the trait icon forms.", "a cat constellation draws itself in the sky.")

# 5 Reveal
x, y, p, pd = panel(4, "", "", (60, 30, 90), (150, 80, 150))
stars(pd, 50, (255, 240, 255)); ground(pd, (60, 80, 70))
for k in range(14):
    a = k / 14 * math.tau
    pd.polygon([(370, 220), (370 + math.cos(a)*500, 220 + math.sin(a)*500), (370 + math.cos(a + 0.12)*500, 220 + math.sin(a + 0.12)*500)], fill=(120, 60, 130))
cat(pd, 370, 330, 1.1)
pd.rounded_rectangle([130, 70, 610, 180], 26, fill=(255, 244, 230), outline=MYTH, width=8)
pd.text((370, 105), "MYTHIC TRAIT!", font=f(B, 48), fill=(170, 40, 120), anchor="mm")
pd.text((370, 152), "Lucky Paws 3x", font=f(R, 30), fill=(60, 40, 60), anchor="mm")
bars(pd)
finish(x, y, p, 5, "The big reveal (5 to 6 s)", "One soft glow (no flashing), the title card, the Mythic sting.", "SECRET TRAIT! in starlight, a longer chime, 8 s in all.")

# 6 Back to play
x, y, p, pd = panel(5, "", "", (90, 150, 210), (170, 200, 230))
ground(pd); pool(pd, glow=(150, 120, 220)); player(pd, 470, 380); cat(pd, 560, 390, 0.6)
pd.polygon([(345, 400), (395, 400), (405, 0), (335, 0)], fill=(255, 200, 235))
pd.rounded_rectangle([40, 30, 700, 100], 20, fill=(60, 30, 70), outline=MYTH, width=5)
pd.text((370, 65), "A player rolled a MYTHIC trait at the Mystic Pool!", font=f(B, 21), fill=(255, 230, 245), anchor="mm")
finish(x, y, p, 6, "Back to play, everyone knows (6 s on)", "Camera eases back, the pillar fades over 10 s, a server-wide banner.", "the banner is starlight and the pillar shows from every area.")

d.text((60, H - 60), "Safe for young players: no flashing over 3 a second, Reduce Motion gives a short card instead, the camera is never taken from anyone but the roller.", font=f(R, 25), fill=(200, 190, 215))
img.save("/mnt/project-files/Motion-FX-Agent/for-derek-2026-11-13/trait-cinematic/trait-cinematic-storyboard.png")
