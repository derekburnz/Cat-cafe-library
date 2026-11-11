import math
from now import F, NOW
res = []
for cx in [37, 35, 33, 31, 29]:
  for cz in [-35, -33, -31, -37]:
    for fx in range(44, 58):
      for fz in range(-44, -14):
        pos = dict(NOW); pos["dealerCart"] = (cx, cz); pos["feedbackStand"] = (fx, fz)
        bad, G = F.check(pos)
        if not bad:
            # right of the board, seen from in front of it (from the cannon side)
            bx, bz = NOW["thanksBoard"]; d = (-bx, -bz); n = math.hypot(*d); look = (bx/n, bz/n)
            right = (-look[1], look[0])
            r = (fx-bx)*right[0] + (fz-bz)*right[1]
            fwd = (fx-bx)*look[0] + (fz-bz)*look[1]
            res.append((math.dist((cx,cz),(37,-35)), abs(fwd), -r, cx, cz, fx, fz, round(r,1), round(fwd,1)))
res.sort()
for r in res[:15]: print(r)
print(len(res))
