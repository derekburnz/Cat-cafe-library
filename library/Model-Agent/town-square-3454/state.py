"""Build a town square parts list for one layout. usage: state.py <state> ; writes st_<state>.tsv and st_<state>.json"""
import sys, json, math
SRC = "../ws5/world-parts.tsv"
RBX = "/home/user/Cat-Cafe/assets/cat-cafe/rbx/"
def face(x, z, tx=0, tz=0): return math.degrees(math.atan2(-(tx - x), -(tz - z)))
# key: (label, folder or model, today x, z, rot, ring?)
TODAY = {
 "arcade":   ("Arcade", "ArcadeCabinet", -43, 18, None, True),
 "spin":     ("Spin Wheel", "SpinWheel", -35, 35, None, True),
 "rally":    ("Rally board", "+CatCafe_Square_RallyBoard", -26, 54, -20.92, False),
 "fish":     ("Golden Fish Market", "FishMarket", 42, 44.5, None, True),
 "daycart":  ("Day Cart shop", "CornerShop", -21, -56, None, True),
 "codes":    ("Codes Cat", "CodesCat", -45, -25.5, None, True),
 "mystery":  ("Mystery Market", "MysteryMarket", -45, -49.6, None, True),
 "pity":     ("Lucky cat sign", "TownSquare.CatCafe_Square_PitySign", 19, -53.5, 154.31, False),
 "night":    ("Night Market cart", "+CatCafe_Street_DealerCart", 33, -31, None, True),
 "feedback": ("Feedback stand", "FeedbackStand", 50, -25, None, True),
 "thanks":   ("Thank You board", "ThanksBoard", 43, -47.8, None, False),
 "bellhop":  ("Bellhop Cat", "BellhopStand", -48, 0, None, False),
 "leaders":  ("Leaderboards", "Leaderboards", 50, 0, None, False),
}
FULL = {"arcade": (-44, 22), "spin": (-24, 50), "rally": (-47, 56), "fish": (45, 52), "daycart": (22, 52),
        "codes": (-44, -22), "mystery": (-45, -53), "pity": (-22, -56, face(-22, -56, 0, -14)), "night": (44, -22),
        "feedback": (26, -50), "thanks": (46, -56)}
SMALL = {"spin": (-24, 50), "feedback": (26, -50)}
def layout(state, over=None):
    to = {"before": {}, "after": dict(FULL), "small": dict(SMALL), "after2": dict(FULL)}[state]
    if over: to.update(over)
    out = {}
    for k, (label, folder, x, z, rot, ring) in TODAY.items():
        r0 = face(x, z) if rot is None else rot
        if k in to:
            t = to[k]; nx, nz = t[0], t[1]
            nr = t[2] if len(t) > 2 else face(nx, nz)
        else:
            nx, nz, nr = x, z, r0
        out[k] = dict(label=label, folder=folder, frm=[x, z, r0], to=[nx, nz, nr], ring=ring, moved=(nx, nz) != (x, z))
    return out
def roty(d):
    a = math.radians(d); c, s = math.cos(a), math.sin(a)
    return ((c, 0, s), (0, 1, 0), (-s, 0, c))
def mm(A, B): return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(3)) for j in range(3)) for i in range(3))
def model_rows(asset, key):
    d = json.load(open(RBX + asset + ".model.json")); rows = []
    def walk(n):
        if n.get("className") in ("Part", "WedgePart"):
            p = n["properties"]; cf = p["CFrame"]["CFrame"]
            shape = p.get("Shape", "Block")
            f = [f"Workspace.World.{key}.{asset}", n["className"], shape] + [str(v) for v in cf["position"]] + \
                [str(v) for r in cf["orientation"] for v in r] + [str(v) for v in p["Size"]] + \
                [str(p.get("Transparency", 0)), "1", "", f"Workspace.World.{key}", p.get("Material", "SmoothPlastic"), asset,
                 ",".join("%.3f" % v for v in p.get("Color", [0.7, 0.7, 0.7]))]
            rows.append(f)
        for c in n.get("children", []): walk(c)
    walk(d); return rows
def build(state, over=None):
    L = layout(state, over)
    by = {v["folder"]: v for v in L.values() if not v["folder"].startswith("+")}
    rows = []
    for line in open(SRC):
        f = line.rstrip("\n").split("\t")
        try: m = [float(v) for v in f[3:15]]
        except (ValueError, IndexError): continue
        if not (-80 <= m[0] <= 80 and -90 <= m[2] <= 90): continue
        p = f[0].split(".")
        if len(p) < 3: continue
        if p[2] == "WalkUpCircle" or (p[2] == "Cannons" and "WalkUpCircle" in f[0]): continue
        key = p[2] if p[2] in by else (p[2] + "." + p[3] if len(p) > 3 and p[2] + "." + p[3] in by else None)
        if key and ("CodesCircle" in f[0] or "CodesCat_Glow" in f[0]) and state != "before": continue   # the old radius 6 disc
        rows.append((key, f))
    for v in L.values():
        if v["folder"].startswith("+"):
            for f in model_rows(v["folder"][1:], v["folder"]):
                rows.append((v["folder"], f))
            by[v["folder"]] = dict(v, frm=[0, 0, 0])
    # the Codes Cat's floor mark is part of its model, 8 studs out: find the stand's own front, to lay the mark on the new ring
    cx, cz, cr = by["CodesCat"]["frm"]; cd = math.hypot(cx, cz); ux, uz = -cx / cd, -cz / cd
    cfront = 0
    for key, f in rows:
        if key == "CodesCat" and not any(w in f[0] for w in ("Glow", "Ticket", "CodesCircle")):
            m = [float(x) for x in f[3:15]]; sz = [float(x) for x in f[15:18]]
            for sx in (-.5, .5):
                for sy in (-.5, .5):
                    for s2 in (-.5, .5):
                        v = (sx*sz[0], sy*sz[1], s2*sz[2])
                        px = m[0]+m[3]*v[0]+m[4]*v[1]+m[5]*v[2]; pz = m[2]+m[9]*v[0]+m[10]*v[1]+m[11]*v[2]
                        cfront = max(cfront, (px-cx)*ux + (pz-cz)*uz)
    slide = 0 if state == "before" else cfront + 8 - 8
    out = open(f"st_{state}.tsv", "w")
    for key, f in rows:
        mark = key == "CodesCat" and any(w in f[0] for w in ("Glow", "Ticket", "CodesCircle"))
        if mark and slide:
            f = list(f); f[3] = "%.4f" % (float(f[3]) + ux*slide); f[5] = "%.4f" % (float(f[5]) + uz*slide)
        if key:
            v = by[key]; fr, to = v["frm"], v["to"]
            if fr != to:
                m = [float(x) for x in f[3:15]]
                R = roty(to[2] - fr[2]); dx, dz = m[0] - fr[0], m[2] - fr[1]
                nx = to[0] + R[0][0]*dx + R[0][2]*dz; nz = to[1] + R[2][0]*dx + R[2][2]*dz
                rot = mm(R, ((m[3], m[4], m[5]), (m[6], m[7], m[8]), (m[9], m[10], m[11])))
                f = list(f); f[3:15] = ["%.4f" % x for x in [nx, m[1], nz] + [x for r in rot for x in r]]
            f = list(f); f[19] = ("X:" if mark else "S:") + key
        out.write("\t".join(f) + "\n")
    out.close()
    print("codes front", round(cfront, 2))
    json.dump(L, open(f"st_{state}.json", "w"), indent=1)
    return L
if __name__ == "__main__":
    build(sys.argv[1], json.loads(sys.argv[2]) if len(sys.argv) > 2 else None)
    print("ok")
