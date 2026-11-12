"""Render and label one town square state. usage: plan.py <state> <radius> "<title>" "<subtitle>" """
import sys, json, math, os, subprocess
from PIL import Image, ImageDraw, ImageFont
import geom
state, radius, title, sub = sys.argv[1], float(sys.argv[2]), sys.argv[3], sys.argv[4]
S = 16; W, Hh = 136 * S, 152 * S
raw = f"out/{state}.png"
L, H, P, R, rows = geom.report(state, radius)
if state == "before":
    R["codes"] = (-38.04, -21.556, 6, 0)
if not os.path.exists(raw) or os.environ.get("RERENDER"):
    with open(f"st_{state}_r.tsv", "w") as o:
        o.write(open(f"st_{state}.tsv").read())
        def disc(cx, cz, r, y, col, tr=0):
            o.write("\t".join(["Workspace.World.Ring", "Part", "Cylinder", str(cx), str(y), str(cz), "0", "-1", "0", "1", "0", "0", "0", "0", "1",
                               "0.04", str(2*r), str(2*r), str(tr), "X:ring", "", "", "SmoothPlastic", "", col]) + "\n")
        for k, (cx, cz, r, *_) in R.items():
            disc(cx, cz, r, 0.25, "1.000,1.000,1.000"); disc(cx, cz, r - 0.4, 0.29, "0.930,0.560,0.100"); disc(cx, cz, r - 0.62, 0.33, "1.000,0.900,0.520")
    json.dump([{"name": state, "eye": [0, 300, 0.01], "look": [0, 0, 0], "ortho": 152, "res": [W, Hh]},
               {"name": state + "_tilt", "eye": [0, 118, -128], "look": [0, 0, -6], "lens": 36, "res": [2400, 1500]}], open(f"cam_{state}.json", "w"))
    env = dict(os.environ, WS_SUN="22", WS_SAMPLES="24")
    subprocess.run(["/home/user/.venv-bpy/bin/python", "ws.py", "--", f"st_{state}_r.tsv", "out", "-75,75,-85,85", f"cam_{state}.json"], env=env, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
img = Image.open(raw).convert("RGBA").rotate(180)
def px(x, z): return ((68 - x) * S, (76 - z) * S)
ov = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
# cannon ring and the free spot
if state.startswith("after"):
    x, y = px(44, 22); rr = 5 * S
    for a in range(0, 360, 20):
        d.arc([x-rr, y-rr, x+rr, y+rr], a, a + 11, fill=(255, 255, 255, 255), width=6)
img = Image.alpha_composite(img, ov); d = ImageDraw.Draw(img)
F = lambda n: ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf", n)
FB = lambda n: ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Bold.otf", n)
def pill(x, y, text, fill, fg=(255, 255, 255), size=40, note=None):
    f = F(size); bb = d.textbbox((0, 0), text, font=f); tw, th = bb[2] - bb[0], bb[3] - bb[1]
    fn = FB(int(size * 0.7)); nw = 0
    if note:
        nb = d.textbbox((0, 0), note, font=fn); nw = nb[2] - nb[0]
    w = max(tw, nw) + size * 0.9; h = th + size * 0.62 + (size * 0.85 if note else 0)
    x = min(max(x, w / 2 + 8), W - w / 2 - 8)
    d.rounded_rectangle([x - w/2, y - h/2, x + w/2, y + h/2], radius=h / 2 if not note else size * 0.6, fill=fill, outline=(255, 255, 255), width=4)
    ty = y - h/2 + size * 0.31
    d.text((x - tw/2 - bb[0], ty - bb[1]), text, font=f, fill=fg)
    if note:
        d.text((x - nw/2, ty + th + size * 0.2), note, font=fn, fill=fg)
NAVY, GREEN, GREY = (36, 44, 78), (22, 140, 70), (90, 90, 100)
NOTE = {"rally": "only during a Rally", "night": "only at night"}
OFF = {"leaders": (0, 0), "bellhop": (0, 0)}
for k, v in L.items():
    x, z, _ = v["to"]
    h = H.get(k) or [(x, z)]
    zs = [p[1] for p in h]; xs = [p[0] for p in h]
    cx = (min(xs) + max(xs)) / 2; cz = (min(zs) + max(zs)) / 2
    hh = 2.6 if k in NOTE else 1.9
    if k in ("bellhop", "leaders"): X, Y = px(cx, cz)
    elif z > 0 or (state == "small" and k == "thanks"): X, Y = px(cx + (6 if k == "thanks" else 0), max(zs) + hh)
    else: X, Y = px(cx, min(zs) - hh)
    pill(X, Y, v["label"], GREEN if v["moved"] else NAVY, note=NOTE.get(k))
X, Y = px(0, 0); pill(X, Y, "Cat Cannon", GREY, size=34)
X, Y = px(0, -16); pill(X, Y, "You land here", GREY, size=34)
if state.startswith("after"):
    X, Y = px(44, 22); pill(X, Y, "Free spot", GREY, size=34)
# title band
band = 150
out = Image.new("RGB", (W, Hh + band + 96), (36, 44, 78)); out.paste(img.convert("RGB"), (0, band))
d = ImageDraw.Draw(out)
f = ImageFont.truetype("../cd/f/LuckiestGuy.ttf", 92)
d.text((40, 34), title, font=f, fill=(255, 201, 77))
tw = d.textlength(title, font=f)
d.text((40 + tw + 36, 66), sub, font=FB(44), fill=(255, 255, 255))
y = band + Hh + 22
x = 40
if any(v["moved"] for v in L.values()):
    d.rounded_rectangle([x, y, x + 70, y + 52], radius=26, fill=GREEN, outline=(255, 255, 255), width=3); x += 86
    d.text((x, y), "moved", font=FB(44), fill=(255, 255, 255)); x += d.textlength("moved", font=FB(44)) + 50
d.rounded_rectangle([x, y, x + 70, y + 52], radius=26, fill=NAVY, outline=(255, 255, 255), width=3); x += 86
t = "same place as today" if state != "before" else "station"
d.text((x, y), t, font=FB(44), fill=(255, 255, 255)); x += d.textlength(t, font=FB(44)) + 50
d.ellipse([x, y - 2, x + 56, y + 54], fill=(255, 226, 110), outline=(255, 255, 255), width=5); x += 72
d.text((x, y), f"walk-up circle, {int(radius)} studs", font=FB(44), fill=(255, 255, 255))
out.save(f"out/plan_{state}.png")
print("saved", state)
