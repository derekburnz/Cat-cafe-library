import sys, math, re
sys.path.insert(0, ".")
import fit70 as F
EDGE = []
for m in re.finditer(r'asset = "CatCafe_Square_(Lamp|Bench)", x = ([-\d.]+), y = [-\d.]+, z = ([-\d.]+)(?:, rotY = ([-\d.]+))?', open("Layout.luau").read()):
    k, x, z, r = m.group(1), float(m.group(2)), float(m.group(3)), float(m.group(4) or 0)
    EDGE.append((k, F.corners(F.rect("CatCafe_Square_" + k), x, z, r)))
for e in F.EDGE:
    if e[0] == "arch": EDGE.append(e)
F.EDGE[:] = EDGE
NOW = {"spinWheel": (-35, 35), "fishMarket": (42, 44.5), "codesCat": (-45, -25.5), "dealerCart": (37, -35),
       "bellhopStand": (-48, 0), "mysteryCart": (-45, -49.6), "leaderboards": (50, 0), "dayCart": (-21, -56),
       "thanksBoard": (43, -47.8), "pitySign": (19, -53.5), "rally": (-26, 54), "feedbackStand": (34, 18), "arcade": (-34, 18)}
if __name__ == "__main__":
    bad, G = F.check(NOW)
    print(len(EDGE), "now:", bad)
