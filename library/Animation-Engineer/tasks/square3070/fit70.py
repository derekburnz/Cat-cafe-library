"""#3070 re-fit: the square at 120 x 140 (TSD 70). Every station, the feedback stand and the arcade cabinet."""
import json, math, random, sys
sys.argv = ["fit.py", "new", "/dev/null", "/home/user/wt-sq3070/assets/cat-cafe/exports/manifest.json"]
import fit
from fit import rect, corners, front_ring, poly_dist, circle_poly, span, facing, RING

TSW, TSD = 60.0, 70.0
fit.TSW, fit.TSD = TSW, TSD
LANE = [(-8, 8, -TSD, TSD), (-TSW, -8, -6, 6), (8, TSW, -6, 6)]
SPAWN, CANNON_FRONT = (0.0, -14.0), (0.0, -7.5)
CANNON = corners(rect("CatCafe_Square_Cannon"), 0, 0, 0)
CANNON_SIGHT = [(-3.5, -3.5), (3.5, -3.5), (3.5, 3.5), (-3.5, 3.5)]   # the turret over the plinth, for sight lines
M = fit.M
P = {e["name"]: e.get("placements_roblox", []) for e in json.load(open(sys.argv[3]))["assets"]}
EDGE = []
for asset in ("CatCafe_Square_Lamp", "CatCafe_Square_Bench"):
    for x, _, z, rot in P[asset]:
        EDGE.append((asset.split("_")[-1], corners(rect(asset), x, z, rot)))
for sz in (-1, 1):
    for sx in (-1, 1):
        EDGE.append(("arch", corners((18.0, 20.8, -1.55, 1.55) if sx > 0 else (-20.8, -18.0, -1.55, 1.55), 0, sz * TSD, 0)))

RECTS = {k: rect(a) for k, (a, _) in fit.KIND.items()}
RECTS["feedbackStand"] = rect("CatCafe_Town_FeedbackStand") if "CatCafe_Town_FeedbackStand" in M else (-3.3, 3.3, -1.9, 1.9)
RECTS["arcade"] = (-1.85, 1.85, -1.85, 1.3)
RING_ON = {k: r for k, (_, r) in fit.KIND.items()}
RING_ON.update(feedbackStand=True, arcade=True)
FACES_SPAWN = {"pitySign", "rally"}
FIXED = {"bellhopStand": (-48, 0), "leaderboards": (50, 0)}
LANE_OK = {"bellhopStand", "leaderboards"}


def rot_of(n, x, z):
    return facing(x, z, *SPAWN) if n in FACES_SPAWN else facing(x, z)


def geom(n, x, z):
    rot = rot_of(n, x, z)
    r = RECTS[n]
    poly = corners(r, x, z, rot)
    ringc = front_ring(r, x, z, rot) if RING_ON[n] else None
    a = math.radians(rot)
    look = (-math.sin(a), -math.cos(a))
    if ringc:
        pr = ringc
    elif n == "codesCat":
        pr = (x + look[0] * 6, z + look[1] * 6)
    else:
        d = -r[2] + 1.0
        pr = (x + look[0] * d, z + look[1] * d)
    return dict(rot=rot, poly=poly, ring=ringc, prompt=pr, c=(x, z))


def single(n, g):
    """Problems of one piece against the fixed world (lanes, edge, cannon, the square's bounds)."""
    out = []
    if n not in LANE_OK:
        for x0, x1, z0, z1 in LANE:
            lp = [(x0, z0), (x1, z0), (x1, z1), (x0, z1)]
            if poly_dist(g["poly"], lp) < 1.0:
                out.append(f"{n} on the cross")
            if g["ring"] and circle_poly(g["ring"], RING, lp) < 0.5:
                out.append(f"{n} ring on the cross")
    for k, ep in EDGE:
        if poly_dist(g["poly"], ep) < 1.5:
            out.append(f"{n}-{k}")
        if g["ring"] and circle_poly(g["ring"], RING, ep) < 0.5:
            out.append(f"{n} ring-{k}")
    if poly_dist(g["poly"], CANNON) < 6:
        out.append(f"{n} near the cannon")
    if any(abs(v[0]) > TSW - 1 or abs(v[1]) > TSD - 2 for v in g["poly"]):
        out.append(f"{n} off the square")
    if math.dist(g["prompt"], CANNON_FRONT) < 12 or math.dist(g["prompt"], SPAWN) < 12:
        out.append(f"{n} prompt near the spawn or cannon")
    return out


def pair(a, ga, b, gb):
    out = []
    if poly_dist(ga["poly"], gb["poly"]) < 3:
        out.append(f"{a}-{b} bodies")
    if ga["ring"] and circle_poly(ga["ring"], RING, gb["poly"]) < 1:
        out.append(f"{a} ring-{b} body")
    if gb["ring"] and circle_poly(gb["ring"], RING, ga["poly"]) < 1:
        out.append(f"{b} ring-{a} body")
    if ga["ring"] and gb["ring"] and math.dist(ga["ring"], gb["ring"]) - 2 * RING < 2:
        out.append(f"{a}-{b} rings")
    if math.dist(ga["prompt"], gb["prompt"]) < 12:
        out.append(f"{a}-{b} prompts {math.dist(ga['prompt'], gb['prompt']):.1f}")
    for frm, lab in ((SPAWN, "spawn"), (CANNON_FRONT, "cannon")):
        for (x, gx), (y, gy) in (((a, ga), (b, gb)), ((b, gb), (a, ga))):
            dx, dy = math.dist(frm, gx["c"]), math.dist(frm, gy["c"])
            if dy < dx:                                   # y nearer: does it cover x?
                ix, iy = span(frm, gx["poly"]), span(frm, gy["poly"])
                ov = max(0.0, min(ix[1], iy[1]) - max(ix[0], iy[0])) / (ix[1] - ix[0])
                if ov > 0.25:
                    out.append(f"{lab}: {y} covers {x} {ov:.0%}")
    return out


def cannon_cover(n, g):
    out = []
    ix, iy = span(SPAWN, g["poly"]), span(SPAWN, CANNON_SIGHT)
    if math.dist(SPAWN, g["c"]) > 8:
        ov = max(0.0, min(ix[1], iy[1]) - max(ix[0], iy[0])) / (ix[1] - ix[0])
        if ov > 0.25:
            out.append(f"spawn: the cannon covers {n} {ov:.0%}")
    return out


def check(pos):
    G = {n: geom(n, *p) for n, p in pos.items()}
    out = []
    names = list(G)
    for i, a in enumerate(names):
        out += single(a, G[a]) + cannon_cover(a, G[a])
        for b in names[i + 1:]:
            out += pair(a, G[a], b, G[b])
    return out, G


S = 70 / 55
OLD = {"spinWheel": (-35, 27.5), "fishMarket": (42, 35), "codesCat": (-45, -20), "dealerCart": (37, -27.5),
       "bellhopStand": (-48, 0), "mysteryCart": (-45, -39), "leaderboards": (50, 0), "dayCart": (-21, -44),
       "thanksBoard": (46, -36), "pitySign": (19, -42), "rally": (-19, 44)}
START = {n: (x, z if n in FIXED else round(z * S, 1)) for n, (x, z) in OLD.items()}


def improve(pos, names, home, radius=30, step=1.0):
    """Move each named piece to the grid spot with the fewest problems, then nearest its home."""
    for n in names:
        best = None
        hx, hz = home[n]
        for i in range(-int(radius / step), int(radius / step) + 1):
            for j in range(-int(radius / step), int(radius / step) + 1):
                x, z = hx + i * step, hz + j * step
                if abs(x) > TSW or abs(z) > TSD:
                    continue
                trial = dict(pos); trial[n] = (x, z)
                bad, _ = check(trial)
                key = (len(bad), math.dist((x, z), (hx, hz)))
                if best is None or key < best[0]:
                    best = (key, (x, z))
        pos[n] = best[1]
    return pos
