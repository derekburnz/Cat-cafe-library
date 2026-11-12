"""Footprints, rings and clearances for one town square state. usage: geom.py <state> [radius]"""
import sys, json, math, collections
def hull(pts):
    pts = sorted(set((round(x, 3), round(y, 3)) for x, y in pts))
    if len(pts) < 3: return pts
    def cr(o, a, b): return (a[0]-o[0])*(b[1]-o[1]) - (a[1]-o[1])*(b[0]-o[0])
    lo = []
    for p in pts:
        while len(lo) >= 2 and cr(lo[-2], lo[-1], p) <= 0: lo.pop()
        lo.append(p)
    up = []
    for p in reversed(pts):
        while len(up) >= 2 and cr(up[-2], up[-1], p) <= 0: up.pop()
        up.append(p)
    return lo[:-1] + up[:-1]
def seg_pt(p, a, b):
    dx, dy = b[0]-a[0], b[1]-a[1]; L = dx*dx + dy*dy
    t = 0 if L == 0 else max(0, min(1, ((p[0]-a[0])*dx + (p[1]-a[1])*dy) / L))
    return math.hypot(p[0]-a[0]-t*dx, p[1]-a[1]-t*dy)
def inside(p, H):
    if len(H) < 3: return False
    s = None
    for i in range(len(H)):
        a, b = H[i], H[(i+1) % len(H)]
        c = (b[0]-a[0])*(p[1]-a[1]) - (b[1]-a[1])*(p[0]-a[0])
        if abs(c) < 1e-9: continue
        if s is None: s = c > 0
        elif (c > 0) != s: return False
    return True
def pt_hull(p, H):
    if inside(p, H): return 0.0
    if len(H) == 1: return math.hypot(p[0]-H[0][0], p[1]-H[0][1])
    return min(seg_pt(p, H[i], H[(i+1) % len(H)]) for i in range(len(H)))
def hull_hull(A, B):
    if any(inside(p, B) for p in A) or any(inside(p, A) for p in B): return 0.0
    d = min(pt_hull(p, B) for p in A); d = min(d, min(pt_hull(p, A) for p in B))
    # crossing edges without contained vertices
    def ix(a, b, c, e):
        def o(p, q, r): return (q[0]-p[0])*(r[1]-p[1]) - (q[1]-p[1])*(r[0]-p[0])
        return o(a, b, c) * o(a, b, e) < 0 and o(c, e, a) * o(c, e, b) < 0
    if len(A) > 1 and len(B) > 1:
        for i in range(len(A)):
            for j in range(len(B)):
                if ix(A[i], A[(i+1) % len(A)], B[j], B[(j+1) % len(B)]): return 0.0
    return d
ALL = collections.defaultdict(list)
def load(state):
    L = json.load(open(f"st_{state}.json"))
    folder2key = {v["folder"]: k for k, v in L.items()}
    pts = collections.defaultdict(list); props = []; ALL.clear()
    for line in open(f"st_{state}.tsv"):
        f = line.rstrip("\n").split("\t")
        m = [float(v) for v in f[3:15]]; size = [float(v) for v in f[15:18]]; tr = float(f[18])
        cs = []
        for sx in (-.5, .5):
            for sy in (-.5, .5):
                for sz in (-.5, .5):
                    v = (sx*size[0], sy*size[1], sz*size[2])
                    cs.append((m[0]+m[3]*v[0]+m[4]*v[1]+m[5]*v[2], m[1]+m[6]*v[0]+m[7]*v[1]+m[8]*v[2], m[2]+m[9]*v[0]+m[10]*v[1]+m[11]*v[2]))
        ylo, yhi = min(c[1] for c in cs), max(c[1] for c in cs)
        if f[19].startswith('S:') and tr < 0.8: ALL[folder2key[f[19][2:]]].extend((c[0], c[2]) for c in cs)
        if yhi < 0.9 or ylo > 6 or tr >= 0.8: continue          # floor marks, things overhead, see-through
        xz = [(c[0], c[2]) for c in cs]
        if f[19].startswith("S:"):
            pts[folder2key[f[19][2:]]].extend(xz)
        else:
            p = f[0].split(".")
            name = p[3] if len(p) > 3 and p[2] in ("TownSquare", "Cannons") else p[2]
            if name in ("CatCafe_Square_Paving", "PawPaths", "Zones", "Ground", "Street", "Sidewalk", "TownEdges", "PlayerSpawn") or "Garden" in name or "Bunting" in name: continue
            if max(size) > 60: continue
            props.append((name, xz))
    # cluster props by name and nearness
    clusters = []
    for name, xz in props:
        cx = sum(p[0] for p in xz) / 8; cz = sum(p[1] for p in xz) / 8
        for c in clusters:
            if c[0] == name and math.hypot(c[1] - cx, c[2] - cz) < (9 if "Cannon" in name else 4.5):
                c[3].extend(xz); break
        else:
            clusters.append([name, cx, cz, list(xz)])
    P = [(c[0], hull(c[3])) for c in clusters]
    H = {k: hull(v) for k, v in pts.items()}
    return L, H, P
def rings(L, H, radius, real=None):
    R = {}
    for k, v in L.items():
        if not v["ring"]: continue
        x, z, _ = v["to"]; d = math.hypot(x, z); ux, uz = -x / d, -z / d
        front = max((p[0]-x)*ux + (p[1]-z)*uz for p in ALL[k])
        R[k] = (x + ux*(front + radius), z + uz*(front + radius), radius, front)
    return R
def report(state, radius, real_rings=None):
    L, H, P = load(state)
    R = real_rings or rings(L, H, radius)
    rows = []
    for k, (cx, cz, r, *_) in R.items():
        worst = []
        for k2, h in H.items():
            if k2 != k: worst.append((pt_hull((cx, cz), h) - r, L[k2]["label"]))
        for name, h in P: worst.append((pt_hull((cx, cz), h) - r, name.replace("CatCafe_Square_", "")))
        for k2, (x2, z2, r2, *_) in R.items():
            if k2 != k: worst.append((math.hypot(cx-x2, cz-z2) - r - r2, L[k2]["label"] + " ring"))
        worst.append((abs(cx) - 8 - r, "street lane")); worst.append((abs(cz) - 6 - r, "cross lane"))
        worst.append((60 - abs(cx) - r, "side edge")); worst.append((70 - abs(cz) - r, "end edge"))
        worst.append((math.hypot(cx, cz) - 8 - r, "cannon ring"))
        worst.append((pt_hull((cx, cz), [(-4,-18),(4,-18),(4,-10),(-4,-10)]) - r, "spawn"))
        worst.sort()
        rows.append(("ring " + L[k]["label"], worst[:3]))
    for k, h in H.items():
        worst = []
        for k2, h2 in H.items():
            if k2 != k: worst.append((hull_hull(h, h2), L[k2]["label"]))
        for name, h2 in P: worst.append((hull_hull(h, h2), name.replace("CatCafe_Square_", "")))
        xs = [p[0] for p in h]; zs = [p[1] for p in h]
        worst.append((min(abs(x) for x in xs) - 8 if min(xs) * max(xs) > 0 else -1, "street lane"))
        worst.append((min(abs(z) for z in zs) - 6 if min(zs) * max(zs) > 0 else -1, "cross lane"))
        worst.sort()
        rows.append((L[k]["label"], worst[:3]))
    return L, H, P, R, rows
if __name__ == "__main__":
    state = sys.argv[1]; radius = float(sys.argv[2]) if len(sys.argv) > 2 else 8
    L, H, P, R, rows = report(state, radius)
    for k, r in R.items(): print(f"  ring {k:9s} centre ({r[0]:6.1f},{r[1]:6.1f}) r {r[2]} front {r[3]:.1f}")
    for name, w in rows:
        print(f"{name:28s}", "; ".join(f"{d:5.1f} {n}" for d, n in w))
    print(collections.Counter(n for n, _ in P))
