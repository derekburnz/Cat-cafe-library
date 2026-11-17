"""#4667: Town Square before and after, top-down. Shapes are each model's real footprint (parts above 0.45 studs).
usage: plan.py <rbx dir> <out.png>"""
import sys, math, json, numpy as np
from PIL import Image, ImageDraw, ImageFont
RBX, OUT = sys.argv[1:3]
def face(x, z, tx=0, tz=0): return math.degrees(math.atan2(-(tx - x), -(tz - z)))
PLAY, MARKET, VISIT, NOTICE, MID = (86, 120, 220), (226, 140, 40), (160, 100, 210), (60, 160, 120), (110, 110, 120)
E1, Z = 50, (28.625, 48.75, 68.875)
# label, model, before (x, z, rot), after (x, z, rot), colour, ring?
def c(x, z): return (x, z, face(x, z))
def sp(x, z): return (x, z, face(x, z, 0, -14))
ST = [
 ("Arcade", "CatCafe_Town_ArcadeCabinet", c(-45, 30), (-E1, Z[0], -90), PLAY, 1),
 ("Spin Wheel", "CatCafe_Street_SpinWheel", c(-26, 56), (-E1, Z[1], -90), PLAY, 1),
 ("Rally board", "CatCafe_Square_RallyBoard", (-46, 78, -26.57), (-E1, Z[2], -90), PLAY, 0),
 ("Mystic Pool", "CatCafe_Camp_Park_MysticPool", c(45, 30), (E1, Z[0], 90), MARKET, 1),
 ("Coin Cart", "CatCafe_Town_DayCart", c(25, 57), (E1, Z[1], 90), MARKET, 1),
 ("Golden Fish Market", "CatCafe_Street_FishMarket", c(47, 79), (E1, Z[2], 90), MARKET, 1),
 ("Decor stand", "CatCafe_Square_DecorStand", (39, 83.1, 21.9), (E1, 79, 90), MARKET, 0),
 ("Lucky cat sign", "CatCafe_Square_PitySign", (-20, -62, -157.38), (-E1, -Z[0], -90), VISIT, 0),
 ("Codes Cat", "CatCafe_Street_CodesCat", c(-45, -30), (-E1, -Z[1], -90), VISIT, 1),
 ("Mystery Market", "CatCafe_Square_MysteryCart", c(-46, -78), (-E1, -Z[2], -90), VISIT, 1),
 ("New items sign", "CatCafe_Square_MysterySign", (-37.3, -82, -151.2), (-E1, -79, -90), VISIT, 0),
 ("Update poster", "CatCafe_Square_UpdatePoster", (13.5, -66, 165.44), (E1, -Z[0], 90), NOTICE, 0),
 ("Night Market", "CatCafe_Street_DealerCart", c(45, -30), (E1, -Z[1], 90), NOTICE, 1),
 ("Feedback", "CatCafe_Town_FeedbackStand", c(26, -56), (E1, -Z[2], 90), NOTICE, 1),
 ("Thank You board", "CatCafe_Street_ThanksBoard", c(47, -79), (33.125, -82, 180), NOTICE, 0),
 ("Bellhop Cat", "CatCafe_Street_BellhopStand", c(-48, 0), c(-48, 0), MID, 0),
 ("Leaderboards", "CatCafe_Town_LeaderboardRow", c(50, 0), c(50, 0), MID, 0),
]
def bb(name):
    t = json.load(open(RBX + "/" + name + ".model.json")); lo = np.array([1e9] * 3); hi = -lo
    def walk(x):
        nonlocal lo, hi
        for ch in x.get("children", []):
            p = ch.get("properties", {})
            if "Size" in p and "CFrame" in p:
                cf = p["CFrame"].get("CFrame", p["CFrame"]); cc = np.array(cf["position"])
                h = np.abs(np.array(cf["orientation"]).reshape(3, 3)) @ (np.array(p["Size"]) / 2)
                if cc[1] + h[1] > 0.45: lo = np.minimum(lo, cc - h); hi = np.maximum(hi, cc + h)
            walk(ch)
    walk(t); return lo, hi
S = 6; W, H = 150, 200; PADX = 30
def font(n):
    for f in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",):
        try: return ImageFont.truetype(f, n)
        except Exception: pass
    return ImageFont.load_default()
img = Image.new("RGB", (2 * W * S + 3 * PADX, H * S + 110), (250, 246, 238)); d = ImageDraw.Draw(img)
def panel(ox, which, title):
    def P(x, z): return (ox + (x + W / 2) * S, 80 + (H / 2 - z) * S)   # north (+z) up
    d.text((ox + 8, 22), title, fill=(60, 40, 30), font=font(34))
    d.rectangle([P(-60, 90), P(60, -90)], fill=(232, 222, 204), outline=(150, 120, 90), width=3)
    d.rectangle([P(-8, 90), P(8, -90)], fill=(244, 238, 226)); d.rectangle([P(-60, 6), P(60, -6)], fill=(244, 238, 226))
    x0, y0 = P(0, 0); d.ellipse([x0 - 8 * S, y0 - 8 * S, x0 + 8 * S, y0 + 8 * S], fill=(205, 196, 182)); d.text((x0 - 34, y0 - 10), "Cannon", fill=(70, 60, 50), font=font(16))
    xs, ys = P(0, -14); d.ellipse([xs - 8, ys - 8, xs + 8, ys + 8], fill=(220, 60, 60)); d.text((xs + 12, ys - 9), "spawn", fill=(160, 40, 40), font=font(15))
    for sx in (-1, 1):
        for z in (38.688, 58.812, 78.938, -38.688, -58.812, -78.938):
            d.rectangle([P(sx * 57.4 - 0.7, z + 2), P(sx * 57.4 + 0.7, z - 2)], fill=(150, 110, 70))
        for z in (8.5, 28.625, 48.75, 68.875, -8.5, -28.625, -48.75, -68.875):
            x1, y1 = P(sx * 59, z); d.ellipse([x1 - 4, y1 - 4, x1 + 4, y1 + 4], fill=(90, 90, 90))
    for label, m, before, after, col, ring in ST:
        x, z, r = before if which == 0 else after
        lo, hi = bb(m); a = math.radians(r); co, si = math.cos(a), math.sin(a)
        def wp(lx, lz): return P(x + lx * co + lz * si, z - lx * si + lz * co)
        if ring:
            out = -lo[2] + 8   # ring touches the front
            cx, cy = wp(0, -out); d.ellipse([cx - 8 * S, cy - 8 * S, cx + 8 * S, cy + 8 * S], outline=col, width=3)
        d.polygon([wp(lo[0], lo[2]), wp(hi[0], lo[2]), wp(hi[0], hi[2]), wp(lo[0], hi[2])], fill=col, outline=(40, 40, 40))
        fx, fy = wp(0, lo[2] - 3); mx, my = wp(0, lo[2]); d.line([mx, my, fx, fy], fill=(30, 30, 30), width=4)  # facing tick
        tx, ty = P(x, z); f = font(15); w = d.textlength(label, font=f)
        lx = tx - w / 2; lx = max(ox + 2, min(lx, ox + W * S - w - 2))
        d.rectangle([lx - 3, ty + 20, lx + w + 3, ty + 40], fill=(255, 255, 255)); d.text((lx, ty + 21), label, fill=(30, 30, 30), font=f)
panel(PADX, 0, "Before (live now)"); panel(2 * PADX + W * S, 1, "After: on the edges, facing straight in")
img.save(OUT); print(OUT)
