"""#4532: before and after plan of the Town Square (120 x 140 today, 120 x 180 planned). Station shapes are the real
parts from the world scan, seen from above. usage: plan.py <world-parts.tsv> <rbx dir> <out.png>"""
import sys, math, json, numpy as np
from PIL import Image, ImageDraw, ImageFont
TSV, RBX, OUT = sys.argv[1:4]
def face(x, z, tx=0, tz=0): return math.degrees(math.atan2(-(tx - x), -(tz - z)))
# key: label, scan folder (or +model for one not in the scan), today (x, z), planned (x, z), quarter colour, fixed rot
PLAY, MARKET, VISIT, NOTICE, MID = (86, 120, 220), (226, 140, 40), (160, 100, 210), (60, 160, 120), (110, 110, 120)
ST = {
 "arcade":  ("Arcade", "ArcadeCabinet", (-44, 22), (-45, 30), PLAY, None),
 "spin":    ("Spin Wheel", "SpinWheel", (-26, 54), (-22, 56), PLAY, None),
 "rally":   ("Rally board", "+CatCafe_Square_RallyBoard", (-44, 53), (-46, 78), PLAY, "spawn"),
 "pool":    ("Mystic Pool", "MysticPool", (44, 22), (45, 30), MARKET, None),
 "fish":    ("Golden Fish Market", "FishMarket", (45, 52), (46, 78), MARKET, None),
 "cart":    ("Coin Cart", "CornerShop", (24, 56), (22, 56), MARKET, None),
 "decor":   ("Decor stand", "+CatCafe_Square_DecorStand", (37.8, 57.4), (38.8, 83.4), MARKET, "spawn"),
 "codes":   ("Codes Cat", "CodesCat", (-44, -23), (-45, -30), VISIT, None),
 "mystery": ("Mystery Market", "MysteryMarket", (-45, -53), (-46, -78), VISIT, None),
 "msign":   ("New items sign", "+CatCafe_Square_MysterySign", (-37.1, -58.4), (-38.1, -83.4), VISIT, "spawn"),
 "pity":    ("Lucky cat sign", "TownSquare.CatCafe_Square_PitySign", (-22, -56), (-22, -58), VISIT, "spawn"),
 "night":   ("Night Market cart", "+CatCafe_Street_DealerCart", (44, -22), (45, -30), NOTICE, None),
 "feedback": ("Feedback stand", "FeedbackStand", (28, -54), (26, -56), NOTICE, None),
 "thanks":  ("Thank You board", "ThanksBoard", (46, -56), (47, -79), NOTICE, None),
 "poster":  ("Update poster", "TownSquare.CatCafe_Square_UpdatePoster", (13.5, -50), (13.5, -66), NOTICE, "spawn"),
 "bellhop": ("Bellhop Cat", "BellhopStand", (-48, 0), (-48, 0), MID, None),
 "leaders": ("Leaderboards", "Leaderboards", (50, 0), (50, 0), MID, None),
}
def roty(d):
    a = math.radians(d); c, s = math.cos(a), math.sin(a)
    return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])
rows = []
for l in open(TSV):
    f = l.rstrip("\n").split("\t")
    try:
        c = np.array(list(map(float, f[3:6]))); R = np.array(list(map(float, f[6:15]))).reshape(3, 3)
        s = np.array(list(map(float, f[15:18]))); tr = float(f[18])
    except Exception:
        continue
    if tr >= 0.95 or abs(c[0]) > 75 or abs(c[2]) > 80: continue
    rows.append((f[0], c, R, s / 2))
def model(name):
    t = json.load(open(RBX + "/" + name + ".model.json")); B = []
    def walk(x):
        for ch in x.get("children", []):
            p = ch.get("properties", {})
            if "Size" in p and "CFrame" in p:
                cf = p["CFrame"].get("CFrame", p["CFrame"])
                B.append((np.array(cf["position"]), np.array(cf["orientation"]).reshape(3, 3), np.array(p["Size"]) / 2))
            walk(ch)
    walk(t); return B
def hull(pts):
    pts = sorted(set(map(tuple, np.round(pts, 3))))
    if len(pts) < 3: return pts
    def half(P):
        h = []
        for p in P:
            while len(h) >= 2 and (h[-1][0]-h[-2][0])*(p[1]-h[-2][1]) - (h[-1][1]-h[-2][1])*(p[0]-h[-2][0]) <= 0: h.pop()
            h.append(p)
        return h
    lo, up = half(pts), half(pts[::-1])
    return lo[:-1] + up[:-1]
def foot(c, R, h):
    out = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            for sz in (-1, 1):
                v = c + R @ (h * np.array([sx, sy, sz])); out.append((v[0], v[2]))
    return hull(out)
# each station: list of (centre, R, half) in its own frame at today's spot, plus its ring discs
G = {}
for k, (label, folder, a, b, col, fix) in ST.items():
    parts, rings = [], []
    r0 = face(*a, 0, -14) if fix else face(*a)
    if folder.startswith("+"):
        Ra = roty(r0)
        for (p, R, h) in model(folder[1:]):
            parts.append((np.array([a[0], 0.1, a[1]]) + Ra @ p, Ra @ R, h))
    else:
        pre = "Workspace.World." + folder
        for (n, c, R, h) in rows:
            if n.startswith(pre + ".") or n == pre:
                if "WalkUpCircle" in n or "Ring" in n.rsplit(".", 1)[-1]: continue
                if c[1] + abs(R[1]) @ h < 0.3: continue
                parts.append((c, R, h))
    G[k] = parts
LBL = {(False, "fish"): (52, 62), (False, "decor"): (37.8, 52.5), (False, "cart"): (22, 62), (False, "msign"): (-37, -65.5), (False, "mystery"): (-50, -59.5),
       (False, "thanks"): (48, -64.5), (False, "rally"): (-46, 58.5), (False, "spin"): (-24, 60),
       (True, "fish"): (50, 85), (True, "decor"): (26, 79.5), (True, "mystery"): (-49, -84.5), (True, "msign"): (-28, -79)}
SCAN = {"poster": (20, -40)}        # the scan is older than #4475, which moved the poster to (13.5, -50)
RINGS = {"arcade", "spin", "pool", "fish", "cart", "codes", "mystery", "night", "feedback"}
def moved(k, parts, after):
    label, folder, a, b, col, fix = ST[k]
    src = SCAN.get(k, a); b = b if after else a; a = src
    if a == b: return parts, a
    r0 = face(*a, 0, -14) if fix else face(*a); r1 = face(*b, 0, -14) if fix else face(*b)
    D = roty(r1 - r0); A = np.array([a[0], 0, a[1]]); Bv = np.array([b[0], 0, b[1]])
    return [(Bv + D @ (c - A), D @ R, h) for (c, R, h) in parts], b
S = 7; GX = 72
F = lambda n: ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf", n)
FB = lambda n: ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Bold.otf", n)
def panel(after):
    TD = 90 if after else 70; ZM = 100
    Wp, Hp = 2 * GX * S, 2 * ZM * S
    im = Image.new("RGB", (Wp, Hp), (140, 190, 120)); d = ImageDraw.Draw(im, "RGBA")
    def px(x, z): return ((GX - x) * S, (ZM - z) * S)
    def rect(x1, z1, x2, z2, fill, outline=None, width=0):
        (ax, ay), (bx, by) = px(x2, z2), px(x1, z1); d.rectangle([ax, ay, bx, by], fill=fill, outline=outline, width=width)
    rect(-16, -ZM, 16, ZM, (150, 150, 158))                                   # the street
    for sx in (-1, 1):                                                        # the cafes' rows
        for z1, z2 in ((TD + 2, ZM), (-ZM, -TD - 2)):
            rect(sx * 18 if sx > 0 else -66, z1, 66 if sx > 0 else -18, z2, (214, 196, 176))
    rect(-69, -TD, 69, TD, (104, 168, 96))                                    # side gardens
    rect(-60, -TD, 60, TD, (244, 232, 208), (176, 120, 96), 5)                # paving in its brick border
    rect(-8, -TD, 8, TD, (252, 244, 226)); rect(-60, -6, 60, 6, (252, 244, 226))
    x, y = px(0, 0); r = 6 * S; d.ellipse([x - r, y - r, x + r, y + r], fill=(120, 120, 132), outline=(255, 255, 255), width=4)
    lab = []
    for k in ST:
        parts, at = moved(k, G[k], after)
        col = ST[k][4]
        if k in RINGS:
            f = np.array([-at[0], -at[1]]); f = f / np.linalg.norm(f); c = np.array(at) + f * 9.5
            x, y = px(*c); r = 8 * S
            d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 222, 100, 150), outline=(255, 255, 255, 220), width=3)
        xs, zs = [], []
        for (c, R, h) in sorted(parts, key=lambda p: p[0][1]):
            poly = [px(*p) for p in foot(c, R, h)]
            if len(poly) >= 3: d.polygon(poly, fill=col + (255,))
            xs += [c[0]]; zs += [c[2]]
        if not xs: xs, zs = [at[0]], [at[1]]
        lab.append((k, (min(xs) + max(xs)) / 2, min(zs), max(zs), at))
    d = ImageDraw.Draw(im)
    def pill(x, y, text, fill, size=26):
        f = F(size); bb = d.textbbox((0, 0), text, font=f); tw, th = bb[2] - bb[0], bb[3] - bb[1]
        w, h = tw + size, th + size * 0.7
        x = min(max(x, w / 2 + 6), Wp - w / 2 - 6)
        d.rounded_rectangle([x - w / 2, y - h / 2, x + w / 2, y + h / 2], radius=h / 2, fill=fill, outline=(255, 255, 255), width=3)
        d.text((x - tw / 2 - bb[0], y - th / 2 - bb[1]), text, font=f, fill=(255, 255, 255))
    NAVY, GREEN = (36, 44, 78), (22, 140, 70)
    for k, cx, z0, z1, at in lab:
        mv = after and ST[k][2] != ST[k][3]
        small = k in ("decor", "msign", "pity", "poster", "rally")
        if (after, k) in LBL: X, Y = px(*LBL[(after, k)])
        elif k in ("bellhop", "leaders"): X, Y = px(cx, (z0 + z1) / 2)
        elif at[1] > 0: X, Y = px(cx, z1 + (2.2 if not small else 2.0))
        else: X, Y = px(cx, z0 - 2.2)
        pill(X, Y, ST[k][0], GREEN if mv else NAVY, 19 if small else 24)
    X, Y = px(0, 0); pill(X, Y, "Cat Cannon", (90, 90, 100), 22)
    X, Y = px(0, -14); pill(X, Y, "You land here", (90, 90, 100), 22)
    for z in (TD + 9, -TD - 9):
        X, Y = px(42, z); pill(X, Y, "cafes", (150, 120, 100), 22); X, Y = px(-42, z); pill(X, Y, "cafes", (150, 120, 100), 22)
    return im
A, B = panel(False), panel(True)
band, gap, foot_h = 170, 40, 150
out = Image.new("RGB", (A.width + B.width + gap * 3, A.height + band + foot_h), (36, 44, 78))
out.paste(A, (gap, band)); out.paste(B, (A.width + 2 * gap, band))
d = ImageDraw.Draw(out)
try: LG = ImageFont.truetype("/mnt/project-files/Model-Agent/store-and-ads/update-2026-11-12/fonts/LuckiestGuy-Regular.ttf", 76)
except Exception: LG = F(70)
d.text((gap, 26), "TODAY", font=LG, fill=(255, 201, 77)); d.text((gap + 300, 52), "120 x 140 studs", font=FB(40), fill=(255, 255, 255))
x = A.width + 2 * gap
d.text((x, 26), "PLAN", font=LG, fill=(255, 201, 77)); d.text((x + 240, 52), "120 x 180 studs, 29% more floor", font=FB(40), fill=(255, 255, 255))
y = band + A.height + 24; x = gap
def chip(col, text):
    global x
    d.rounded_rectangle([x, y, x + 64, y + 46], radius=23, fill=col, outline=(255, 255, 255), width=3); x += 78
    d.text((x, y), text, font=FB(38), fill=(255, 255, 255)); x += d.textlength(text, font=FB(38)) + 44
chip((22, 140, 70), "moves"); chip((36, 44, 78), "stays")
d.ellipse([x, y - 2, x + 50, y + 48], fill=(255, 222, 100), outline=(255, 255, 255), width=4); x += 64
d.text((x, y), "walk-up circle", font=FB(38), fill=(255, 255, 255))
d.text((gap, y + 62), "Nearest two stations today: Coin Cart and Fish Market, 21 studs. In the plan no two stations are closer than 30.", font=FB(34), fill=(220, 226, 245))
out.save(OUT); print("saved", out.size)
