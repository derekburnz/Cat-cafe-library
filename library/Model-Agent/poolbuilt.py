import json, math, subprocess, os
import state2
X, Y, Z, ROT, RR = 26, 0.1, 28, 31.76, 6.5
R = state2.roty(ROT)
rows = state2.model_rows("CatCafe_Camp_Park_MysticPool", "MysticPool")
front = 0; out = []
for f in rows:
    m = [float(v) for v in f[3:15]]; sz = [float(v) for v in f[15:18]]
    for sx in (-.5, .5):
        for sy in (-.5, .5):
            for s2 in (-.5, .5):
                v = (sx*sz[0], sy*sz[1], s2*sz[2])
                front = max(front, -(m[2] + m[9]*v[0] + m[10]*v[1] + m[11]*v[2]))
    nx = X + R[0][0]*m[0] + R[0][2]*m[2]; nz = Z + R[2][0]*m[0] + R[2][2]*m[2]
    rot = state2.mm(R, ((m[3], m[4], m[5]), (m[6], m[7], m[8]), (m[9], m[10], m[11])))
    f = list(f); f[3:15] = ["%.4f" % x for x in [nx, m[1] + Y, nz] + [x for r in rot for x in r]]; f[19] = "S:MysticPool"
    out.append(f)
look = (-math.sin(math.radians(ROT)), -math.cos(math.radians(ROT)))
rc = (X + look[0]*(front + RR), Z + look[1]*(front + RR))
print("front", round(front, 2), "ring centre", [round(v, 2) for v in rc], "look", look)
with open("st_pool_r.tsv", "w") as o:
    o.write(open("st_after2_r.tsv").read())
    for f in out: o.write("\t".join(f) + "\n")
    def disc(cx, cz, r, y, col):
        o.write("\t".join(["Workspace.World.Ring", "Part", "Cylinder", str(cx), str(y), str(cz), "0", "-1", "0", "1", "0", "0", "0", "0", "1",
                           "0.04", str(2*r), str(2*r), "0", "X:ring", "", "", "SmoothPlastic", "", col]) + "\n")
    disc(rc[0], rc[1], RR, 0.25, "1.000,1.000,1.000"); disc(rc[0], rc[1], RR - 0.4, 0.29, "0.667,0.471,0.922"); disc(rc[0], rc[1], RR - 0.62, 0.33, "0.850,0.760,0.980")
json.dump([{"name": "pool_spawn", "eye": [0, 7, -22], "look": [10, 3, 14], "lens": 22, "res": [2400, 1350]},
           {"name": "pool_tilt", "eye": [-8, 60, -52], "look": [14, 0, 18], "lens": 36, "res": [2400, 1500]},
           {"name": "pool_top", "eye": [0, 300, 0.01], "look": [0, 0, 0], "ortho": 152, "res": [1088, 1216]}], open("cam_pool.json", "w"))
env = dict(os.environ, WS_SUN="22", WS_SAMPLES="24")
subprocess.run(["/home/user/.venv-bpy/bin/python", "ws.py", "--", "st_pool_r.tsv", "out", "-75,75,-85,85", "cam_pool.json"], env=env, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
