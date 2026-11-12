"""Move town square stations in a parts list. usage: move.py in.tsv out.tsv moves.json
moves: {"Folder": {"from":[x,z,rot], "to":[x,z,rot]}}; rot in Roblox rotY degrees. Drops WalkUpCircle parts in the
square (rings are drawn on the picture instead) when "drop_rings" is true."""
import sys, json, math
src, dst, moves = sys.argv[1], sys.argv[2], json.load(open(sys.argv[3]))
drop = moves.pop("drop_rings", False)
def roty(d):
    a = math.radians(d); c, s = math.cos(a), math.sin(a)
    return ((c, 0, s), (0, 1, 0), (-s, 0, c))
def mm(A, B): return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(3)) for j in range(3)) for i in range(3))
out = open(dst, "w"); n = 0
for line in open(src):
    f = line.rstrip("\n").split("\t")
    p = f[0].split(".")
    key = None
    if len(p) > 2:
        if p[2] in moves: key = p[2]
        elif len(p) > 3 and p[2] + "." + p[3] in moves: key = p[2] + "." + p[3]
        if drop and p[2] == "WalkUpCircle":
            continue
    if key:
        try:
            m = [float(v) for v in f[3:15]]
        except ValueError:
            out.write(line); continue
        fr, to = moves[key]["from"], moves[key]["to"]
        R = roty(to[2] - fr[2])
        dx, dz = m[0] - fr[0], m[2] - fr[1]
        nx = to[0] + R[0][0]*dx + R[0][2]*dz
        nz = to[1] + R[2][0]*dx + R[2][2]*dz
        rot = mm(R, ((m[3], m[4], m[5]), (m[6], m[7], m[8]), (m[9], m[10], m[11])))
        vals = [nx, m[1], nz] + [v for r in rot for v in r]
        f[3:15] = ["%.4f" % v for v in vals]
        line = "\t".join(f) + "\n"; n += 1
    out.write(line)
print("moved parts", n)
