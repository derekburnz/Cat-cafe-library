import sys, io, contextlib
ARGS = sys.argv[1:]
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    import fit70, fit
import re
rows = re.findall(r'asset = "(CatCafe_Square_(?:Lamp|Bench))", x = ([-\d.]+), y = [-\d.]+, z = ([-\d.]+)(?:, rotY = ([-\d.]+))?', open("/home/user/Cat-Cafe/games/cat-cafe/src/server/World/Layout.luau").read())
fit70.EDGE[:] = [e for e in fit70.EDGE if e[0] == "arch"] + [(a.split("_")[-1], fit.corners(fit.rect(a), float(x), float(z), float(r or 0))) for a, x, z, r in rows]
print(len(rows), "lamp and bench rows")
r = fit70.RECTS["codesCat"]; fit70.RECTS["codesCat"] = (r[0], r[1], -2.05, r[3]); fit70.RING_ON["codesCat"] = True
fit70.RING_ON["bellhopStand"] = False
POS = {"spinWheel": (-35, 35), "fishMarket": (42, 44.5), "codesCat": (-45, -25.5), "mysteryCart": (-45, -49.6),
       "dayCart": (-21, -56), "dealerCart": (37, -35), "thanksBoard": (43, -47.8), "pitySign": (19, -53.5),
       "rally": (-26, 54), "bellhopStand": (-48, 0), "leaderboards": (50, 0), "feedbackStand": (34, 18), "arcade": (-34, 18)}
for R in [float(a) for a in ARGS]:
    fit70.RING = fit.RING = R
    bad, G = fit70.check(POS)
    ring = bad
    print(f"R={R}: {len(bad)} problems, ring ones: {ring}")
    if R == float(ARGS[-1]):
        for n, g in G.items():
            if g["ring"]: print(f"   {n:14s} ring at ({g['ring'][0]:.1f}, {g['ring'][1]:.1f})")
