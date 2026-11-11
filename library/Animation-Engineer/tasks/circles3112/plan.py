import sys, io, contextlib, re, math
sys.argv = ["x"]
with contextlib.redirect_stdout(io.StringIO()):
    import fit70, fit
from PIL import Image, ImageDraw, ImageFont
TSW, TSD = 60, 70
POS = {"spinWheel": (-35, 35), "fishMarket": (42, 44.5), "codesCat": (-45, -25.5), "mysteryCart": (-45, -49.6),
       "dayCart": (-21, -56), "dealerCart": (37, -35), "thanksBoard": (43, -47.8), "pitySign": (19, -53.5),
       "rally": (-26, 54), "bellhopStand": (-48, 0), "leaderboards": (50, 0), "feedbackStand": (34, 18), "arcade": (-34, 18)}
LABEL = {"spinWheel": "Spin Wheel", "fishMarket": "Fish Market", "codesCat": "Codes Cat", "mysteryCart": "Mystery Market",
         "dayCart": "Day Cart", "dealerCart": "Night market", "thanksBoard": "Thank You board", "pitySign": "Pity sign",
         "rally": "Rally board", "bellhopStand": "Bellhop Cat", "leaderboards": "Leaderboards", "feedbackStand": "Feedback stand",
         "arcade": "Cat Arcade (soon)"}
COL = {"spinWheel": (255, 125, 195), "fishMarket": (255, 201, 77), "dayCart": (255, 150, 70), "feedbackStand": (110, 150, 255),
       "mysteryCart": (165, 120, 230), "dealerCart": (120, 110, 200), "codesCat": (250, 205, 90), "arcade": (60, 190, 185)}
r = fit70.RECTS["codesCat"]; fit70.RECTS["codesCat"] = (r[0], r[1], -2.05, r[3])
rows = re.findall(r'asset = "(CatCafe_Square_(?:Lamp|Bench))", x = ([-\d.]+), y = [-\d.]+, z = ([-\d.]+)(?:, rotY = ([-\d.]+))?',
                  open("/home/user/wt-circles/games/cat-cafe/src/server/World/Layout.luau").read())
EDGE = [fit.corners(fit.rect(a), float(x), float(z), float(rr or 0)) for a, x, z, rr in rows]
S, PAD, TOP = 9, 6, 70
PW, PH = int((2 * TSW + 2 * PAD) * S), int((2 * TSD + 2 * PAD) * S) + TOP
F = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
f_big, f_lab, f_small = ImageFont.truetype(F, 34), ImageFont.truetype(F, 17), ImageFont.truetype(F.replace("-Bold", ""), 16)

def panel(R, title):
    im = Image.new("RGBA", (PW, PH), (252, 246, 234, 255))
    d = ImageDraw.Draw(im, "RGBA")
    px = lambda p: ((p[0] + TSW + PAD) * S, TOP + (TSD + PAD - p[1]) * S)
    d.text((PW / 2, 14), title, fill=(70, 50, 40), font=f_big, anchor="ma")
    d.rounded_rectangle([px((-TSW, TSD)), px((TSW, -TSD))], radius=14, fill=(238, 226, 204), outline=(170, 130, 100), width=3)
    for x0, x1, z0, z1 in fit70.LANE:
        d.rectangle([px((x0, z1)), px((x1, z0))], fill=(247, 240, 226))
    for poly in EDGE:
        d.polygon([px(v) for v in poly], fill=(150, 140, 130))
    c = px((0, 0)); rr = 8 * S
    d.ellipse([c[0] - rr, c[1] - rr, c[0] + rr, c[1] + rr], fill=(90, 215, 225, 70), outline=(60, 170, 185), width=3)
    d.polygon([px(v) for v in fit70.CANNON], fill=(215, 175, 80), outline=(120, 90, 30))
    d.text((c[0], c[1]), "Cannon", fill=(60, 40, 10), font=f_lab, anchor="mm")
    for n, (x, z) in POS.items():
        g = fit70.geom(n, x, z)
        a = math.radians(g["rot"]); look = (-math.sin(a), -math.cos(a))
        if n in COL:
            front = -fit70.RECTS[n][2]
            off = (2.0 + R) if n == "codesCat" else front + R
            cc = (x + look[0] * off, z + look[1] * off)
            c = px(cc); rr = R * S; col = COL[n]
            d.ellipse([c[0] - rr, c[1] - rr, c[0] + rr, c[1] + rr], fill=col + (95,), outline=col + (255,), width=4)
            # players standing in it, 2 studs wide each, 0.6 apart
            step = 2.6
            k = int((R - 1.0) / step)
            for i in range(-k, k + 1):
                for j in range(-k, k + 1):
                    ox, oz = i * step, j * step
                    if math.hypot(ox, oz) + 1.0 <= R:
                        p = px((cc[0] + ox, cc[1] + oz)); pr = 1.0 * S
                        d.ellipse([p[0] - pr, p[1] - pr, p[0] + pr, p[1] + pr], fill=(255, 255, 255, 230), outline=(90, 70, 60), width=2)
        d.polygon([px(v) for v in g["poly"]], fill=(95, 135, 180), outline=(30, 50, 90))
    for n, (x, z) in POS.items():
        p = px((x, z))
        d.text((p[0] + 1, p[1] + 1), LABEL[n], fill=(255, 255, 255), font=f_lab, anchor="mm")
        d.text(p, LABEL[n], fill=(25, 25, 40), font=f_lab, anchor="mm")
    sp = px((0, -14))
    d.ellipse([sp[0] - 8, sp[1] - 8, sp[0] + 8, sp[1] + 8], fill=(220, 50, 50))
    d.text((sp[0] + 14, sp[1]), "you land here", fill=(150, 30, 30), font=f_small, anchor="lm")
    return im

a, b = panel(4, "Today: 8 studs across"), panel(6, "New: 12 studs across")
foot = 54
out = Image.new("RGB", (PW * 2 + 30, PH + foot), (252, 246, 234))
out.paste(a.convert("RGB"), (0, 0)); out.paste(b.convert("RGB"), (PW + 30, 0))
d = ImageDraw.Draw(out)
d.text((out.width / 2, PH + 14), "White dots are players standing in a circle (each about 2 studs wide). The Cannon's circle stays as it is.",
       fill=(90, 70, 60), font=f_small, anchor="ma")
out.save("plan.png")
print(out.size)
