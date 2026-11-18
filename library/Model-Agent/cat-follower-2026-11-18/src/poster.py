"""Cat Follower update picture. python3 poster.py"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math, os, random
S = os.path.dirname(os.path.abspath(__file__)) + "/"
FD = "/home/user/Cat-cafe-library/library/Model-Agent/store-and-ads/update-2026-11-12/fonts/"
lg = lambda s: ImageFont.truetype(FD + "LuckiestGuy-Regular.ttf", int(s))
lo = lambda s: ImageFont.truetype(FD + "LilitaOne-Regular.ttf", int(s))
CREAM, ORANGE, BROWN, GREEN = (255, 248, 232), (255, 140, 50), (92, 52, 28), (60, 140, 70)

def paw(d, x, y, r, ang, fill):
    ca, sa = math.cos(ang), math.sin(ang)
    def p(dx, dy): return x + dx * ca - dy * sa, y + dx * sa + dy * ca
    cx, cy = p(0, r * 0.35); d.ellipse((cx - r * 0.55, cy - r * 0.45, cx + r * 0.55, cy + r * 0.45), fill=fill)
    for dx, dy in ((-0.62, -0.35), (-0.22, -0.72), (0.22, -0.72), (0.62, -0.35)):
        tx, ty = p(dx * r, dy * r); t = r * 0.22
        d.ellipse((tx - t, ty - t * 1.1, tx + t, ty + t * 1.1), fill=fill)

def make(W, H, name):
    wide = W > H
    im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im)
    hz = H * 0.55
    for y in range(H):
        if y < hz:
            t = y / hz; c = (int(110 + 120 * t), int(190 + 50 * t), int(255 - 10 * t))
        else:
            t = (y - hz) / (H - hz); c = (int(130 - 50 * t), int(205 - 60 * t), int(95 - 40 * t))
        d.line((0, y, W, y), fill=c)
    # soft hills on the horizon
    hl = Image.new("L", (W, H), 0); hd = ImageDraw.Draw(hl)
    for cx, rw, rh in ((0.15, 0.4, 0.12), (0.55, 0.5, 0.09), (0.95, 0.4, 0.13)):
        hd.ellipse((W * (cx - rw), hz - H * rh, W * (cx + rw), hz + H * rh), fill=255)
    im.paste(Image.new("RGB", (W, H), (150, 210, 110)), (0, 0), hl.filter(ImageFilter.GaussianBlur(H * 0.004)))
    d = ImageDraw.Draw(im)
    for y in range(int(hz), H):
        t = (y - hz) / (H - hz); d.line((0, y, W, y), fill=(int(130 - 50 * t), int(205 - 60 * t), int(95 - 40 * t)))
    # clouds
    rnd = random.Random(7); cl = Image.new("L", (W, H), 0); cd = ImageDraw.Draw(cl)
    for cx, cy, s in ((0.1, 0.12, 1.0), (0.88, 0.1, 1.2), (0.7, 0.35, 0.7), (0.25, 0.38, 0.6)):
        for _ in range(6):
            rx, ry = W * 0.05 * s * rnd.uniform(0.7, 1.2), H * 0.05 * s * rnd.uniform(0.7, 1.2)
            x, y = W * cx + rnd.uniform(-1, 1) * W * 0.05 * s, H * cy + rnd.uniform(-0.4, 0.4) * H * 0.04 * s
            cd.ellipse((x - rx, y - ry, x + rx, y + ry), fill=235)
    im.paste(Image.new("RGB", (W, H), (255, 255, 255)), (0, 0), cl.filter(ImageFilter.GaussianBlur(H * 0.006)))
    # warm glow behind scene
    g = Image.new("L", (W, H), 0); cy = H * 0.66
    ImageDraw.Draw(g).ellipse((W * 0.5 - H * 0.6, cy - H * 0.35, W * 0.5 + H * 0.6, cy + H * 0.35), fill=120)
    im.paste(Image.new("RGB", (W, H), (255, 236, 170)), (0, 0), g.filter(ImageFilter.GaussianBlur(H * 0.12)))
    # bacon in front on the left, the cat trotting behind on the right, both facing left
    bc = Image.open(S + "real_walk.png").convert("RGBA"); bc = bc.crop(bc.getbbox())
    ct = Image.open(S + "cat_exc.png").convert("RGBA"); ct = ct.crop(ct.getbbox())
    bh = H * (0.7 if wide else 0.66); bc = bc.resize((int(bc.width * bh / bc.height), int(bh)), Image.LANCZOS)
    ch = bh * (0.88 if wide else 0.78); ct = ct.resize((int(ct.width * ch / ct.height), int(ch)), Image.LANCZOS)
    gap = W * (0.0 if wide else 0.01)
    tot = bc.width + gap + ct.width; bx = int((W - tot) / 2 - W * 0.02); by = int(H * 0.95 - bc.height)
    cx = int(bx + bc.width + gap); cy = int(H * 0.96 - ct.height)
    pl = Image.new("L", (W, H), 0); pd = ImageDraw.Draw(pl)
    for i in range(4):
        x = cx + ct.width * 0.95 + W * 0.045 * i; y = cy + ct.height * 0.97 - H * 0.02 * i + (H * 0.016 if i % 2 else -H * 0.016)
        if x < W * 0.96: paw(pd, x, y, W * (0.013 - 0.0012 * i), math.radians(-80), int(150 - 25 * i))
    im.paste(Image.new("RGB", (W, H), (60, 100, 45)), (0, 0), pl)
    for img, x, y in ((ct, cx, cy), (bc, bx, by)):
        sh = Image.new("L", (W, H), 0); sh.paste(img.getchannel("A"), (x, y + int(H * 0.012)))
        im.paste(Image.new("RGB", (W, H), (30, 60, 30)), (0, 0), sh.filter(ImageFilter.GaussianBlur(H * 0.018)).point(lambda v: int(v * 0.45)))
    im.paste(ct, (cx, cy), ct); im.paste(bc, (bx, by), bc)
    d = ImageDraw.Draw(im)
    ts = W * (0.105 if wide else 0.13); T = lg(ts); title = "CAT FOLLOWER!"; tw = d.textlength(title, font=T)
    if tw > W * 0.84: ts *= W * 0.84 / tw; T = lg(ts); tw = d.textlength(title, font=T)
    ty = H * 0.07
    d.text(((W - tw) / 2 + ts * 0.05, ty + ts * 0.07), title, font=T, fill=BROWN, stroke_width=int(ts * 0.09), stroke_fill=BROWN)
    d.text(((W - tw) / 2, ty), title, font=T, fill=CREAM, stroke_width=int(ts * 0.085), stroke_fill=ORANGE)
    im.save(name); print(name)

make(1920, 1080, S + "CatCafe_Event_CatFollower_1920x1080.png")
make(1200, 1200, S + "CatCafe_Event_CatFollower_1200x1200.png")
make(1024, 576, S + "UpdatePoster_CatFollower_1024x576.png")
