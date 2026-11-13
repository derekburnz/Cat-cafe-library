import math
HW, HD = 22.0, 17.0
WALL = 0.5   # inner face assumed this far in
R = []  # (name, x0, x1, z0, z1)
def rect(n, cx, cz, sx, sz): R.append((n, cx - sx/2, cx + sx/2, cz - sz/2, cz + sz/2))
def rot_rect(n, cx, cz, sx, sz, rot):
    if abs(rot) % 180 == 90: sx, sz = sz, sx
    rect(n, cx, cz, sx, sz)
# tables with chairs
for i,(x,z) in enumerate([(-12.22,-10.32),(12.22,-10.32),(-12.22,-2.73),(12.22,-2.73),(-12.83,4.86),(12.22,4.86)]):
    R.append((f"table{i+1}", x-3.7, x+3.7, z-2.1, z+2.1))
R.append(("aisle", -2, 2, -HD, 10))
for lane in (-6.56, 1.09):
    R.append((f"lane{lane}", -16.6, 16.6, lane-0.75, lane+0.75))
rect("counter", 0, 14, 8.4, 2.63)
R.append(("queue", -3, 3, 10, 12.2))
rect("collector", 4.5, 11, 1.6, 1.6)
rect("pickup", 2.6, 11.85, 1.4, 1.4)
R.append(("oven", 4.5, 7.7, 13.8, HD))      # pivot halfD - 1.75, 2.86 deep
R.append(("ovendoor", 4.8, 7.4, 12.0, 13.8))  # its door open flat
# the four Tier 6/7 spots (Model-Agent 2026-11-09)
rect("tree3_base", -11.8, 10.5, 2.6, 2.4)
for n,(x,z,h) in {"barista_4":(-4.6,11.1,0.8),"greeter_3":(6.6,-12.5,0.8),"tree_e3":(-11.8,10.5,1.3),"waiter_6":(9.2,9.2,0.8)}.items():
    rect(n, x, z, 2*h, 2*h)
cat = (1.6, 1.6)
for n,(x,z) in {"barista_2":(-5.2,14),"barista_3":(6.2,11.5),"waiter_1":(-5.5,-3.04),"waiter_2":(5.5,-3.04),
                "waiter_3":(5.5,4.25),"waiter_4":(-7,4.25),"waiter_5":(4.5,8),"greeter_1":(-5.3,-10),"greeter_2":(5.3,-10)}.items():
    rect(n, x, z, *cat)
for s in (-1,1): rect(f"tree{s}", s*17.11, 9.71, 2.6, 2.4)
for n,(x,z) in {"bed1":(-20.3,-15.4),"bed2":(20.3,-15.4),"bed3":(-17.6,-15.4),"bed4":(20.4,1.57),"bed5":(-20.4,10.32),
                "bed6":(20.4,10.32),"bed7":(-20,-3.5),"bed8":(20,-5.5),"nap1":(-13.5,-15.1),"nap2":(20.4,-11.8),
                "nap3":(20.4,5.95),"nap4":(12.28,12.4),
                # Tier 7 and 8 beds (added since the Tier 6/7 fit)
                "bed9":(10.8,-14.1),"bed10":(-17.5,-12.0),"bed11":(13.7,9.0),"bed12":(-14.7,12.5)}.items():
    rect(n, x, z, 2.65, 2.65)
for i,(x,z,r) in enumerate([(-7.2,-HD+1.6,180),(7.2,-HD+1.6,180),(HW-1.6,-7.89,90),(-HW+1.6,-9.11,-90),(10.62,HD-1.6,0),
                            (-14.6,HD-1.6,0),(-HW+1.6,4.86,-90),(15.61,HD-1.6,0)]):
    rot_rect(f"decor{i+1}", x, z, 4.0, 2.6, r)
rot_rect("idx_park", HW-1.2, -2.43, 4.0, 2.0, 90)
rot_rect("idx_nbh", -HW+1.2, -4.25, 2.5, 2.0, 90)
rect("idx_woods", -HW+1.35, HD-1.35, 2.0, 2.0)
rect("idx_sewer", HW-1.4, HD-1.4, 2.2, 2.2)
rot_rect("fishtank", -HW+2, 0, 3.3, 1.5, 90)
R.append(("frontdoor_swing", -3.5, 3.5, -HD, -HD+3.6))
R.append(("backdoor_in", -11, -5, HD-2.5, HD))
PATH = [((-8, 14), (0, -HD)), ((-8, 14), (-8, HD))]

def seg_dist(p, a, b):
    ax, az = a; bx, bz = b; px, pz = p
    dx, dz = bx-ax, bz-az; t = max(0, min(1, ((px-ax)*dx+(pz-az)*dz)/(dx*dx+dz*dz)))
    return math.hypot(px-ax-t*dx, pz-az-t*dz)

def clear(x, z, h=0.8, skip=()):
    best = (99, None)
    for n,x0,x1,z0,z1 in R:
        if n in skip: continue
        dx = max(x0-(x+h), (x-h)-x1, 0); dz = max(z0-(z+h), (z-h)-z1, 0)
        inside = not (x+h <= x0 or x-h >= x1 or z+h <= z0 or z-h >= z1)
        d = -1 if inside else math.hypot(dx, dz)
        if d < best[0]: best = (d, n)
    for a,b in PATH:
        d = seg_dist((x,z),a,b) - h - 1.0   # a walker 2 wide
        if d < best[0]: best = (d, "backdoor_walk")
    w = min(x-h-(-HW+WALL), (HW-WALL)-(x+h), z-h-(-HD+WALL), (HD-WALL)-(z+h))
    if w < best[0]: best = (w, "wall")
    return best

import sys
if len(sys.argv) > 1:
    for a in sys.argv[1:]:
        x, z = map(float, a.split(","))
        print(a, clear(x, z))
else:
    res = []
    x = -21.0
    while x <= 21.0:
        z = -16.0
        while z <= 16.0:
            d, n = clear(x, z)
            if d >= 0.8: res.append((round(d,2), round(x,1), round(z,1), n))
            z += 0.25
        x += 0.25
    res.sort(reverse=True)
    # cluster
    picked = []
    for r in res:
        if all(math.hypot(r[1]-p[1], r[2]-p[2]) > 3 for p in picked): picked.append(r)
    for p in picked[:30]: print(p)
