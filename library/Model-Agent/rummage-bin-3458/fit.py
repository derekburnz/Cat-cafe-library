import sys, math, json, collections
sys.path.insert(0, "../ts"); import geom
def camp2w(x, z): return (-1400 - x, -1274.5 - z)
def w2camp(x, z): return (-1400 - x, -1274.5 - z)
def load(tsv):
    bin_pts = []; others = []
    for line in open(tsv):
        f = line.rstrip("\n").split("\t")
        try: m = [float(v) for v in f[3:15]]; size = [float(v) for v in f[15:18]]; tr = float(f[18])
        except (ValueError, IndexError): continue
        cs = []
        for sx in (-.5, .5):
            for sy in (-.5, .5):
                for sz in (-.5, .5):
                    v = (sx*size[0], sy*size[1], sz*size[2])
                    cs.append((m[0]+m[3]*v[0]+m[4]*v[1]+m[5]*v[2], m[1]+m[6]*v[0]+m[7]*v[1]+m[8]*v[2], m[2]+m[9]*v[0]+m[10]*v[1]+m[11]*v[2]))
        ylo, yhi = min(c[1] for c in cs), max(c[1] for c in cs)
        xz = [(c[0], c[2]) for c in cs]
        if "RummageBin" in f[0]:
            if tr < 0.9: bin_pts.extend(xz)
            continue
        if yhi < 0.45 or ylo > 7 or tr >= 0.9 or max(size) > 150: continue
        p = f[0].split(".")
        others.append((".".join(p[2:5])[:60], geom.hull(xz), yhi))
    return geom.hull(bin_pts), others
if __name__ == "__main__":
    H, O = load(sys.argv[1])
    cx = sum(p[0] for p in H)/len(H); cz = sum(p[1] for p in H)/len(H)
    print("bin centre world", round(cx,1), round(cz,1), "camp", [round(v,1) for v in w2camp(cx,cz)], "half", round(max(math.hypot(p[0]-cx,p[1]-cz) for p in H),2))
    best = {}
    for name, h, top in O:
        d = geom.hull_hull(H, h)
        if name not in best or d < best[name][0]: best[name] = (d, top, [round(v,1) for v in w2camp(sum(p[0] for p in h)/len(h), sum(p[1] for p in h)/len(h))])
    for name, (d, top, at) in sorted(best.items(), key=lambda kv: kv[1][0])[:14]:
        print(f"{d:6.2f}  {name:60s} top {top:5.1f} camp {at}")
