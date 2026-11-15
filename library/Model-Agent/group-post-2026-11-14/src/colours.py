"""Group post picture (Growth-Agent 2026-11-14): Speed Shoes and Backpack in four colour pairs from
shared/BagColours.luau, PICK YOUR COLOURS!, and a + 4 NEW OUTFIT PACKS corner. python3 colours.py"""
import colorsys, os
import numpy as np
from PIL import Image
import ads as A
from ads import GOLD, WHITE
import icon24four as F
A.W, A.H = 1920, 1080
OUT = "/mnt/project-files/Model-Agent/group-post-2026-11-14"; os.makedirs(OUT, exist_ok=True)
HEX = dict(plum="9479BE", rose="E07A8C", berry="C8434F", pumpkin="E8873A", honey="EBC24A", cream="F1E4C8", sky="7DBFE8",
           navy="3D4F8F", mint="8FD3C1", forest="4F8F5A", cocoa="8A5E44", charcoal="4A4650", teal="1FA58F")
hsv = lambda h: colorsys.rgb_to_hsv(*[int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)])


def recolour(im, kind, main, trim):
    a = np.asarray(im.convert("RGBA")).astype(float) / 255
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    mx, mn = a[..., :3].max(-1), a[..., :3].min(-1); d = mx - mn
    v = mx; s = np.where(mx > 0, d / np.maximum(mx, 1e-6), 0)
    h = np.zeros_like(v); m = d > 1e-6
    hr = ((g - b) / np.maximum(d, 1e-6)) % 6; hg = (b - r) / np.maximum(d, 1e-6) + 2; hb = (r - g) / np.maximum(d, 1e-6) + 4
    h = np.where(mx == r, hr, np.where(mx == g, hg, hb)) / 6 * m
    if kind == "bag":       # purples are main, pinks trim
        is_main = (h > 0.66) & (h < 0.80) & (s > 0.10)
        is_trim = ((h >= 0.80) | (h < 0.03)) & (s > 0.06)
        ref_main, ref_trim = hsv("9479BE"), hsv("F28FAA")
    else:                   # the teal upper is main, the mint trim
        tealish = (h > 0.42) & (h < 0.52) & (s > 0.12)
        is_main = tealish & (s > 0.52); is_trim = tealish & (s <= 0.52)
        ref_main, ref_trim = hsv("1FA58F"), hsv("8FD3C1")
    out = a.copy()
    for mask, ref, tgt in ((is_main, ref_main, hsv(HEX[main])), (is_trim, ref_trim, hsv(HEX[trim]))):
        ns = np.clip(tgt[1] * (s / max(ref[1], 0.05)) ** 0.6, 0, 1); nv = np.clip(v * tgt[2] / ref[2], 0, 1)
        hh = np.full_like(v, tgt[0]) * 6; i = np.floor(hh).astype(int) % 6; f = hh - np.floor(hh)
        p, q, t = nv * (1 - ns), nv * (1 - f * ns), nv * (1 - (1 - f) * ns)
        rgb = np.select([(i == k)[..., None] for k in range(6)], [np.stack(x, -1) for x in ((nv, t, p), (q, nv, p), (p, nv, t), (p, q, nv), (t, p, nv), (nv, p, q))])
        out[..., :3] = np.where(mask[..., None], rgb, out[..., :3])
    return Image.fromarray((out * 255).astype("uint8"), "RGBA")


def trim_im(im):
    return im.crop(im.getbbox())


PAIRS = [("plum", "rose", "teal", "mint"), ("berry", "cream", "sky", "honey"), ("navy", "honey", "pumpkin", "cream"), ("forest", "mint", "rose", "cream")]
if __name__ == "__main__":
    img = A.bg((255, 250, 225), (110, 190, 255), rays=(255, 255, 255), centre=(0.5, 0.55), ray_alpha=60)
    bag0 = trim_im(Image.open("cut/backpack.png").convert("RGBA")); shoe0 = trim_im(Image.open("cut/shoes.png").convert("RGBA"))
    for i, (bm, bt, sm, st) in enumerate(PAIRS):
        cx = 250 + i * 473
        bag = recolour(bag0, "bag", bm, bt); bag = bag.resize((int(bag.width * 430 / bag.height), 430), Image.LANCZOS)
        A.hero(img, bag, cx - 30, 690, rim=14, glow=(255, 255, 255), tilt=(-4, 3, -3, 4)[i])
        sh = recolour(shoe0, "shoes", sm, st); sh = sh.resize((340, int(sh.height * 340 / sh.width)), Image.LANCZOS)
        A.hero(img, sh, cx + 50, 915, rim=12, tilt=(-5, 4, -4, 5)[i])
    A.words(img, "PICK YOUR COLOURS!", 190, 960, 130, GOLD, -2)
    x = 760
    for n in ("q_bobble", "q_space", "q_shades", "q_chef"):
        im = F.head(n, 0.6); im = im.resize((int(im.width * 130 / im.height), 130), Image.LANCZOS)
        A.hero(img, im, x, 1065, rim=8, shadow=False); x += 135
    A.pill(img, "+ 4 NEW OUTFIT PACKS!", 1560, 1000, 62, fill=(232, 52, 72), tilt=-3, text_rgb=(255, 255, 255))
    img = img.convert("RGB"); img.save(os.path.join(OUT, "CatCafe_GroupPost_PickYourColours_1920x1080.png"))
    img.resize((640, 360), Image.LANCZOS).save(os.path.join(OUT, "check_640w.png"))
