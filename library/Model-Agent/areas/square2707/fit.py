"""Town Square re-fit for #2707: station spots in a 96 x 88 square (TSD 44), clearances, rings, sight lines, and a
top-down PNG. Usage: python3 fit.py [old|new] out.png"""
import json
import math
import sys

from PIL import Image, ImageDraw

M = {e["name"]: e for e in json.load(open("/home/user/Cat-Cafe/assets/cat-cafe/exports/manifest.json"))["assets"]}
MODE = sys.argv[1] if len(sys.argv) > 1 else "new"
TSW = 48.0
TSD = 44.0 if MODE == "new" else 32.0
EDGE_X, EDGE_Z = TSW - 1, TSD - 1
SPAWN = (0.0, -14.0)
CANNON = (0.0, -7.5)


def facing(x, z, tx=0.0, tz=0.0):
    return math.degrees(math.atan2(-(tx - x), -(tz - z)))


def rect(asset):
    e = M[asset]
    bmin, bmax = e["bounds_min"], e["bounds_max"]
    return (-bmax[0], -bmin[0], bmin[1], bmax[1])        # Roblox local x0, x1, z0, z1 (front -Z)


RING = 4.0
# name -> (asset, ring?)  ring: a front walk-up ring of RING touching the front (the Codes Cat's is in its model)
KIND = {
    "spinWheel": ("CatCafe_Street_SpinWheel", True),
    "fishMarket": ("CatCafe_Street_FishMarket", True),
    "codesCat": ("CatCafe_Street_CodesCat", False),
    "dealerCart": ("CatCafe_Street_DealerCart", True),
    "bellhopStand": ("CatCafe_Street_BellhopStand", True),
    "mysteryCart": ("CatCafe_Square_MysteryCart", True),
    "leaderboards": ("CatCafe_Town_LeaderboardRow", False),
    "dayCart": ("CatCafe_Town_DayCart", True),
    "thanksBoard": ("CatCafe_Street_ThanksBoard", False),
    "pitySign": ("CatCafe_Square_PitySign", False),
    "rally": ("CatCafe_Square_RallyBoard", False),
}
OLD = {
    "spinWheel": (-28, 16), "fishMarket": (33.5, 20), "codesCat": (-41, -25), "dealerCart": (29.5, -16),
    "bellhopStand": (-38, 0), "mysteryCart": (-27, -17), "leaderboards": (40, 0), "dayCart": (-15, -25),
    "thanksBoard": (37, -20), "pitySign": (13.5, -23, 123.69), "rally": (-15, 25, -21.04),
}
NEW = {
    "spinWheel": (-28, 22), "fishMarket": (33.5, 28), "codesCat": (-29, -16), "dealerCart": (29.5, -22),
    "bellhopStand": (-38, 0), "mysteryCart": (-36, -31), "leaderboards": (40, 0), "dayCart": (-17, -35),
    "thanksBoard": (37, -28.5), "pitySign": (15, -33, None), "rally": (-15.5, 35, None),
}
POS = NEW if MODE == "new" else OLD


def rot_of(name, p):
    if len(p) == 3:
        if p[2] is not None:
            return p[2]
        return facing(p[0], p[1], *SPAWN)                 # the signs face the spawn
    return facing(p[0], p[1])


def corners(r, x, z, rot):
    a = math.radians(rot)
    c, s = math.cos(a), math.sin(a)
    out = []
    for lx, lz in ((r[0], r[2]), (r[1], r[2]), (r[1], r[3]), (r[0], r[3])):
        # CFrame.Angles(0, a, 0): world = (c*lx + s*lz, -s*lx + c*lz)
        out.append((x + c * lx + s * lz, z - s * lx + c * lz))
    return out


def front_ring(r, x, z, rot):
    a = math.radians(rot)
    look = (-math.sin(a), -math.cos(a))
    d = -r[2] + RING
    return (x + look[0] * d, z + look[1] * d)


def poly_dist(p, q):
    """Distance between convex polygons (0 if they overlap), by SAT plus edge distances."""
    def axes(poly):
        for i in range(len(poly)):
            (x0, z0), (x1, z1) = poly[i], poly[(i + 1) % len(poly)]
            yield (-(z1 - z0), x1 - x0)
    sep = False
    for ax in list(axes(p)) + list(axes(q)):
        n = math.hypot(*ax)
        ax = (ax[0] / n, ax[1] / n)
        pa = [v[0] * ax[0] + v[1] * ax[1] for v in p]
        qa = [v[0] * ax[0] + v[1] * ax[1] for v in q]
        if max(pa) < min(qa) or max(qa) < min(pa):
            sep = True
            break
    if not sep:
        return 0.0
    return min(min(pt_seg(v, q[i], q[(i + 1) % len(q)]) for v in p for i in range(len(q))),
               min(pt_seg(v, p[i], p[(i + 1) % len(p)]) for v in q for i in range(len(p))))


def pt_seg(p, a, b):
    ax, az = b[0] - a[0], b[1] - a[1]
    t = max(0, min(1, ((p[0] - a[0]) * ax + (p[1] - a[1]) * az) / (ax * ax + az * az or 1)))
    return math.hypot(p[0] - a[0] - t * ax, p[1] - a[1] - t * az)


def circle_poly(c, r, poly):
    inside = all(((poly[(i + 1) % 4][0] - poly[i][0]) * (c[1] - poly[i][1]) -
                  (poly[(i + 1) % 4][1] - poly[i][1]) * (c[0] - poly[i][0])) >= 0 for i in range(4)) or all(
        ((poly[(i + 1) % 4][0] - poly[i][0]) * (c[1] - poly[i][1]) -
         (poly[(i + 1) % 4][1] - poly[i][1]) * (c[0] - poly[i][0])) <= 0 for i in range(4))
    if inside:
        return -r
    return min(pt_seg(c, poly[i], poly[(i + 1) % 4]) for i in range(4)) - r


def span(frm, poly):
    angs = [math.atan2(v[1] - frm[1], v[0] - frm[0]) for v in poly]
    base = angs[0]
    angs = [base + (x - base + math.pi) % (2 * math.pi) - math.pi for x in angs]
    return min(angs), max(angs)


def seg_hits_poly(a, b, poly):
    n = 40
    for k in range(1, n):
        t = k / n
        p = (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
        if circle_poly(p, 0.0, poly) < 0:
            return True
    return False


# the edge pieces, as square.py lays them at this size (lamps 1.9 square, benches 4 x 1.37)
def edge():
    out = []
    lamp = rect("CatCafe_Square_Lamp")
    bench = rect("CatCafe_Square_Bench")
    zs = [EDGE_Z, 8.5] if MODE == "old" else [EDGE_Z, (EDGE_Z + 8.5) / 2, 8.5]
    for sx in (-1, 1):
        for sz in (-1, 1):
            out.append(("lamp", corners(lamp, sx * EDGE_X, sz * EDGE_Z, 45)))
            out.append(("lamp", corners(lamp, sx * 24.5, sz * EDGE_Z, 90)))
            for z in zs[1:]:
                out.append(("lamp", corners(lamp, sx * EDGE_X, sz * z, 0)))
            out.append(("bench", corners(bench, sx * 35.75, sz * (EDGE_Z - 1.6), 0)))
            for k in range(len(zs) - 1):
                mz = (zs[k] + zs[k + 1]) / 2
                if MODE == "new" and k == 1:
                    continue                                   # benches only under the outer spans
                out.append(("bench", corners(bench, sx * (EDGE_X - 1.6), sz * mz, 90)))
    arch = rect("CatCafe_Square_SignArch")
    for sz in (-1, 1):
        for sx in (-1, 1):                                       # the posts only
            out.append(("arch", corners((sx * 18.0, sx * 20.8, -1.55, 1.55) if sx > 0 else (-20.8, -18.0, -1.55, 1.55),
                                        0, sz * TSD, 0)))
    _ = arch
    return out


LANE = [(-8, 8, -TSD, TSD), (-TSW, -8, -6, 6), (8, TSW, -6, 6)]


def main():
    out_png = sys.argv[2] if len(sys.argv) > 2 else "/tmp/fit.png"
    items = {}
    for n, p in POS.items():
        asset, ring = KIND[n]
        r = rect(asset)
        rot = rot_of(n, p)
        poly = corners(r, p[0], p[1], rot)
        ringc = front_ring(r, p[0], p[1], rot) if ring else None
        items[n] = (poly, ringc, rot)
    cannon = corners(rect("CatCafe_Square_Cannon"), 0, -7.5, 180)
    problems = []
    names = list(items)
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            d = poly_dist(items[a][0], items[b][0])
            if d < 3.0:
                problems.append(f"{a}-{b} bodies {d:.2f}")
        for b in names:
            if b != a and items[a][1] and circle_poly(items[a][1], RING, items[b][0]) < 1.0:
                problems.append(f"{a} ring - {b} body {circle_poly(items[a][1], RING, items[b][0]):.2f}")
            if b > a and items[a][1] and items[b][1]:
                d = math.dist(items[a][1], items[b][1]) - 2 * RING
                if d < 2.0:
                    problems.append(f"{a} ring - {b} ring {d:.2f}")
        for x0, x1, z0, z1 in LANE:
            lp = [(x0, z0), (x1, z0), (x1, z1), (x0, z1)]
            if n_ok := (a in ("bellhopStand", "leaderboards")):
                continue
            d = poly_dist(items[a][0], lp)
            if d < 1.0:
                problems.append(f"{a} body in the cross {d:.2f}")
            if items[a][1] and circle_poly(items[a][1], RING, lp) < 0.5:
                problems.append(f"{a} ring in the cross {circle_poly(items[a][1], RING, lp):.2f}")
            _ = n_ok
        for kind, poly in edge():
            d = poly_dist(items[a][0], poly)
            if d < 1.5:
                problems.append(f"{a}-{kind} {d:.2f}")
            if items[a][1] and circle_poly(items[a][1], RING, poly) < 0.5:
                problems.append(f"{a} ring-{kind}")
        if abs(items[a][0][0][0]) > TSW or any(abs(v[1]) > TSD - 2 for v in items[a][0]):
            problems.append(f"{a} off the square")
    # sight lines to each walk-up station's middle, from the spawn and the cannon's front
    for a in names:
        c = POS[a][:2]
        for frm, label in ((SPAWN, "spawn"), (CANNON, "cannon")):
            ia = span(frm, items[a][0])
            da = math.dist(frm, c)
            for b in names:
                if b == a or math.dist(frm, POS[b][:2]) >= da:
                    continue
                ib = span(frm, items[b][0])
                cover = max(0.0, min(ia[1], ib[1]) - max(ia[0], ib[0])) / (ia[1] - ia[0])
                if cover > 0.25:
                    problems.append(f"{label} view of {a}: {b} covers {cover:.0%}")
    print("\n".join(problems) or "all clear")
    # image
    S, PAD = 8, 10
    W, H = int((2 * TSW + 2 * PAD) * S), int((2 * TSD + 2 * PAD) * S)

    def px(p):
        return ((p[0] + TSW + PAD) * S, (TSD + PAD - p[1]) * S)            # north (+Z) up, east (+X) right
    im = Image.new("RGB", (W, H), (235, 225, 205))
    d = ImageDraw.Draw(im)
    d.rectangle([px((-TSW, TSD)), px((TSW, -TSD))], outline=(160, 80, 60), width=3)
    for x0, x1, z0, z1 in LANE:
        d.rectangle([px((x0, z1)), px((x1, z0))], fill=(245, 240, 228))
    for kind, poly in edge():
        d.polygon([px(v) for v in poly], fill=(90, 90, 90))
    d.polygon([px(v) for v in cannon], fill=(200, 160, 60))
    for n, (poly, ringc, _) in items.items():
        d.polygon([px(v) for v in poly], fill=(70, 120, 170), outline=(20, 40, 80))
        if ringc:
            r = RING * S
            c = px(ringc)
            d.ellipse([c[0] - r, c[1] - r, c[0] + r, c[1] + r], outline=(230, 120, 30), width=2)
        if n == "codesCat":
            a = math.radians(items[n][2])
            look = (-math.sin(a), -math.cos(a))
            cc = (POS[n][0] + look[0] * 6, POS[n][1] + look[1] * 6)
            c = px(cc)
            r = 4 * S
            d.ellipse([c[0] - r, c[1] - r, c[0] + r, c[1] + r], outline=(200, 40, 160), width=2)
        d.text(px(POS[n][:2]), n, fill=(0, 0, 0))
    sp = px(SPAWN)
    d.ellipse([sp[0] - 6, sp[1] - 6, sp[0] + 6, sp[1] + 6], fill=(220, 30, 30))
    im.save(out_png)


if __name__ == "__main__":
    main()
