"""Worker drafts for Derek (2026-10-27 14:24): "A for walking around, B while they are sitting, and make a better
standing worker model or maybe just not standing at all while working, they just have their cafe outfit on so you
can tell by clothes/accessories". Also a fix for the Siamese coat ("the middle one kinda looks off").

Rows: A walking, B sitting and C standing (Derek 14:27: "possibly can use mode c for while working") in the role
outfit, S a new chibi standing worker with a role prop, and L a loaf in B's blocky style for idling in the cafe
(Derek 14:28: "mainly use the B model while relaxing but possibly loafing from E").
Columns: barista (Tuxedo), waiter (Tabby), greeter (Calico), entertainer (Siamese, new coat).
usage: python workers.py -- outdir [cells]
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import drafts  # noqa: E402  (also puts the blender folder on sys.path)
import bpy  # noqa: E402
from mathutils import Matrix  # noqa: E402

import accessories  # noqa: E402
import cats  # noqa: E402
import common  # noqa: E402
import palette  # noqa: E402
from common import Builder, scale_mesh  # noqa: E402

ROLES = [("barista", "Tuxedo"), ("waiter", "Tabby"), ("greeter", "Calico"), ("entertainer", "Siamese")]


# ------------------------------------------------------------------ Siamese coat fix --
_old_marks = drafts.head_marks


def head_marks_new(b, c, top_z, y0, depth, front_y, fz, width):
    """Points: a small dark muzzle below the eyes instead of a box round them, so the blue eyes sit on cream."""
    if c["pattern"] == "points" and c.get("new_points"):
        b.box((0, front_y + 0.005, fz - 0.24), (0.3 * width, 0.05, 0.24), c["second"], bevel=False)
        return
    _old_marks(b, c, top_z, y0, depth, front_y, fz, width)


drafts.head_marks = head_marks_new


def coat(cat, new_points=True):
    c = drafts.coat_of(cats.ROSTER[cat])
    if c["pattern"] == "points" and new_points:
        c["new_points"] = True
        c["leg"] = c["fur"]               # cream legs with dark paws (socks), dark ears, muzzle and tail
        c["nose"] = "nose_pink"
    return c


# ------------------------------------------------------------------ helpers --
def _x(deg):
    return (math.radians(deg), "X")


def _y(deg):
    return (math.radians(deg), "Y")


def place(objs, pos, k=1.0, rot_z=0.0):
    """Move freshly built accessory objects (pivot at origin) to pos, scaled by k."""
    for ob in objs:
        ob.data.transform(Matrix.Translation(pos) @ Matrix.Rotation(math.radians(rot_z), 4, "Z") @ Matrix.Scale(k, 4))
    return objs


def hat(role, mat, top, k):
    fn = {"barista": accessories.build_barista_cap, "greeter": accessories.build_boater,
          "entertainer": accessories.build_party_hat}.get(role)
    return place(fn(mat), top, k) if fn else []


def band(b, x, y, z, swatch, pad=0.03):
    """A strap round a box section: x, y, z are (lo, hi) of the section it wraps."""
    b.box(((x[0] + x[1]) / 2, (y[0] + y[1]) / 2, (z[0] + z[1]) / 2),
          (x[1] - x[0] + 2 * pad, y[1] - y[0] + 2 * pad, z[1] - z[0] + 2 * pad), swatch, bevel=False)


def front_outfit(b, role, mat, chest, neck_z, bow_y):
    """Outfit on an upright chest (sitting or standing): chest = ((x0, x1), (y0, y1), (z0, z1)), front -Y."""
    (x0, x1), (y0, y1), (z0, z1) = chest
    fy = y0 - 0.015
    w = x1 - x0
    extra = []
    if role == "barista":
        b.box((0, fy, (z0 + neck_z) / 2), (w * 0.62, 0.04, neck_z - z0 - 0.04), "mint")                # bib
        b.box((0, fy - 0.02, z0 + 0.16), (w * 0.34, 0.03, 0.16), "cream", bevel=False)                 # pocket
        band(b, (x0, x1), (y0, y1), (z0 + 0.3, z0 + 0.34), "mint")                                     # apron tie
        b.box((0, y1 + 0.04, z0 + 0.32), (0.22, 0.04, 0.1), "mint", bevel=False)                       # bow at the back
    elif role == "waiter":
        band(b, (x0, x1), (y0, y1), (z0 + 0.04, neck_z), "dark_wood", pad=0.025)                       # waistcoat
        b.box((0, fy - 0.015, neck_z - 0.13), (w * 0.3, 0.03, 0.26), "offwhite", bevel=False)          # shirt V
        for i in range(3):
            b.box((0, fy - 0.02, neck_z - 0.32 - 0.12 * i), (0.06, 0.03, 0.06), "rarity_legend", bevel=False)
        extra += place(accessories.build_bow_tie(mat), (0, bow_y, neck_z - 0.18), 0.9)     # below the chin, in view
    elif role == "greeter":
        L = (neck_z - z0) * 1.25
        b.box((0, fy - 0.01, (z0 + neck_z) / 2), (0.17, 0.04, L), "shirt_red", bevel=False, rot=_y(-36))
        b.box((0, y1 + 0.025, (z0 + neck_z) / 2), (0.17, 0.04, L), "shirt_red", bevel=False, rot=_y(36))
        rx = w * 0.26
        b.cyl((rx, fy - 0.05, neck_z - 0.12), 0.12, 0.05, "rarity_legend", segments=10, rot=_x(90))  # rosette
        b.cyl((rx, fy - 0.08, neck_z - 0.12), 0.06, 0.04, "shirt_red", segments=8, rot=_x(90))
    elif role == "entertainer":
        cw = w + 0.36
        b.box((0, y1 + 0.06, (z0 + neck_z) / 2 - 0.08), (cw, 0.05, neck_z - z0 + 0.3), "sign_teal", rot=_x(-8))
        b.box((0, y1 + 0.03, (z0 + neck_z) / 2 - 0.08), (cw - 0.06, 0.02, neck_z - z0 + 0.24), "neon_pink",
              bevel=False, rot=_x(-8))
        b.box((0, y1 + 0.02, neck_z + 0.04), (cw, 0.16, 0.12), "neon_pink", bevel=False)                  # collar
        for sx in (-1, 1):
            b.box((sx * w * 0.36, fy - 0.01, neck_z - 0.04), (0.12, 0.04, 0.12), "rarity_legend", bevel=False)  # clasps
        for (x, z) in ((-0.2, 0.15), (0.18, -0.05), (0.0, -0.3)):
            b.box((x, y1 + 0.095, (z0 + neck_z) / 2 + z), (0.09, 0.03, 0.09), "rarity_legend", bevel=False, rot=_y(45))
    return extra


# ------------------------------------------------------------------ A: walking, outfit on a quadruped --
def outfit_a(role, mat):
    b = Builder()
    # Draft A body: x +-0.39, y -0.355..0.595, z 0.33..0.91; head bottom 0.75, front -0.92, top 1.59
    X, Y, Z = (-0.39, 0.39), (-0.355, 0.595), (0.33, 0.91)
    extra = []
    if role == "barista":
        b.box((0, Y[0] - 0.02, 0.54), (0.5, 0.04, 0.4), "mint")                                       # bib on the chest
        b.box((0, Y[0] - 0.045, 0.45), (0.24, 0.03, 0.14), "cream", bevel=False)
        band(b, X, (-0.18, 0.0), Z, "mint")                                                            # tie round the body
        for sx in (-1, 1):
            b.box((sx * (X[1] + 0.04), -0.09, 0.55), (0.03, 0.16, 0.14), "cream", bevel=False)      # pockets
        b.box((0, -0.08, Z[1] + 0.06), (0.24, 0.1, 0.06), "mint", bevel=False)                        # bow on the back
        b.box((0, 0.4, 0.36), (0.6, 0.5, 0.04), "mint", bevel=False)                                   # skirt under the belly
    elif role == "waiter":
        band(b, X, (Y[0], 0.2), Z, "dark_wood", pad=0.025)                                             # jacket, front half
        b.box((0, Y[0] - 0.04, 0.58), (0.28, 0.03, 0.3), "offwhite", bevel=False)                      # shirt front
        for z in (0.4,):
            b.box((0, Y[0] - 0.05, z), (0.06, 0.03, 0.06), "rarity_legend", bevel=False)
        for sx in (-1, 1):                                                                             # tails over the rump
            b.box((sx * 0.13, 0.32, Z[1] + 0.02), (0.18, 0.28, 0.03), "dark_wood", bevel=False, rot=_x(-10))
        extra += place(accessories.build_bow_tie(mat), (0, Y[0] - 0.08, 0.66), 0.9)
    elif role == "greeter":
        b.box((0, 0.1, Z[1] + 0.02), (0.18, 1.0, 0.04), "shirt_red", bevel=False, rot=(math.radians(-38), "Z"))
        b.box((X[0] - 0.02, -0.18, 0.62), (0.04, 0.18, 0.62), "shirt_red", bevel=False)                # down the left flank
        b.box((X[1] + 0.02, 0.38, 0.62), (0.04, 0.18, 0.62), "shirt_red", bevel=False)                 # and the right
        b.cyl((X[0] - 0.06, -0.18, 0.66), 0.13, 0.05, "rarity_legend", segments=10, rot=_y(90))        # rosette
        b.cyl((X[0] - 0.09, -0.18, 0.66), 0.065, 0.04, "shirt_red", segments=8, rot=_y(90))
    elif role == "entertainer":
        b.box((0, 0.2, Z[1] + 0.03), (0.92, 0.82, 0.05), "sign_teal")                                 # cape over the back
        for sx in (-1, 1):
            b.box((sx * 0.45, 0.2, 0.7), (0.05, 0.82, 0.44), "sign_teal", rot=(math.radians(sx * -8), "Y"))
            b.box((sx * 0.43, 0.2, 0.7), (0.02, 0.76, 0.38), "neon_pink", bevel=False, rot=(math.radians(sx * -8), "Y"))
        b.box((0, -0.24, Z[1] + 0.03), (0.92, 0.1, 0.08), "neon_pink", bevel=False)                   # collar edge
        b.box((0, -0.3, Z[1] + 0.03), (0.14, 0.04, 0.14), "rarity_legend", bevel=False)                # clasp
        for (x, y) in ((-0.22, 0.05), (0.2, 0.3), (-0.05, 0.48)):
            b.box((x, y, Z[1] + 0.065), (0.1, 0.1, 0.02), "rarity_legend", bevel=False, rot=(math.radians(45), "Z"))
    objs = [b.finalize(f"OutA_{role}", mat)] + extra
    return objs + hat(role, mat, (0, -0.62, 1.58), 1.3)


# ------------------------------------------------------------------ B: sitting, outfit on the chest --
def outfit_b(role, mat):
    b = Builder()
    extra = front_outfit(b, role, mat, ((-0.35, 0.35), (-0.335, 0.215), (0.4, 1.1)), 0.92, -0.37)
    objs = [b.finalize(f"OutB_{role}", mat)] + extra
    objs += hat(role, mat, (0, -0.3, 1.67), 1.25)
    for ob in objs:
        scale_mesh(ob, drafts.SCALE["B"])
    return objs


# ------------------------------------------------------------------ S: a new chibi standing worker --
SCALE_S = 0.95


def draft_s(c, role):
    """Stands on two stubby legs: short body, big square head like A and B, little arms doing the role's job."""
    body, head, tail = Builder(), Builder(), Builder()
    bc, bs = (0.0, 0.0, 0.6), (0.62, 0.5, 0.6)
    body.box(bc, bs, c["fur"])
    for sx in (-1, 1):
        body.box_base((sx * 0.15, 0.0, 0), (0.24, 0.3, 0.3), c["leg"])
        body.box_base((sx * 0.15, -0.04, 0), (0.28, 0.38, 0.1), c["paw"])
    if c["tux"] or c.get("belly"):
        body.box((0, -0.26, 0.55), (0.36, 0.04, 0.46), c["belly"], bevel=False)
    pat = c["pattern"]
    if pat == "stripes":
        for z in (0.48, 0.66):
            body.box((0, 0.06, z), (bs[0] + 0.04, bs[1] - 0.1, 0.08), c["second"], bevel=False)
    elif pat == "patches" and not c["tux"]:
        body.box((-0.32, 0.05, 0.7), (0.04, 0.3, 0.26), c["second"], bevel=False)
        body.box((0.12, 0.26, 0.6), (0.3, 0.04, 0.3), c["third"], bevel=False)
    arms = {  # (pitch about X: 0 hangs down, -90 points forward, 180 up; roll about Y) per side, right is -X
        "barista": {-1: (-75, 0), 1: (-10, 0)},
        "waiter": {-1: (-10, 0), 1: (-45, -40)},                  # tray carried at the side
        "greeter": {-1: (-10, 0), 1: (-165, 60)},                # waving, out to the side
        "entertainer": {-1: (-80, 0), 1: (-150, 60)},
    }[role]
    held = Builder()
    for sx in (-1, 1):
        pitch, roll = arms[sx]
        sh = (sx * 0.36, -0.02, 0.82)
        R = Matrix.Rotation(math.radians(roll), 4, "Y") @ Matrix.Rotation(math.radians(pitch), 4, "X")
        d = (R @ Matrix.Translation((0, 0, -1))).to_translation()       # unit arm direction
        mid = tuple(sh[i] + d[i] * 0.17 for i in range(3))
        end = tuple(sh[i] + d[i] * 0.36 for i in range(3))
        body.box(mid, (0.15, 0.17, 0.34), c["leg"], rot=R.to_3x3())
        body.box(end, (0.18, 0.19, 0.12), c["paw"], rot=R.to_3x3())
        if role == "barista" and sx < 0:                                   # a coffee cup on the paw
            held.cyl_base((end[0], end[1] - 0.04, end[2] + 0.06), 0.1, 0.18, "offwhite", segments=10, radius2=0.12)
            held.cyl_base((end[0], end[1] - 0.04, end[2] + 0.22), 0.1, 0.02, "choco", segments=10, bevel=False)
        if role == "waiter" and sx > 0:                                    # a tray with a cup and a cake
            t = (end[0] + 0.14, end[1] - 0.04, end[2] + 0.07)
            held.cyl_base(t, 0.3, 0.03, "metal", segments=14, bevel=False)
            held.cyl_base((t[0] - 0.1, t[1], t[2] + 0.03), 0.08, 0.14, "offwhite", segments=10, radius2=0.1)
            held.box_base((t[0] + 0.12, t[1] + 0.04, t[2] + 0.03), (0.16, 0.14, 0.12), "blush")
        if role == "entertainer" and sx < 0:                               # a microphone
            held.cyl((end[0], end[1] - 0.06, end[2] + 0.12), 0.035, 0.3, "fur_black", segments=6, bevel=False)
            held.sphere((end[0], end[1] - 0.06, end[2] + 0.3), 0.08, "metal", segments=8, rings=5)
    neck = (0.0, 0.0, 0.88)
    hc, hs = (0.0, -0.04, 0.4), (1.0, 0.8, 0.84)
    head.box(hc, hs, c["fur"])
    fy = hc[1] - hs[1] / 2
    top = hc[2] + hs[2] / 2
    drafts.ears(head, c, (-0.3, 0.3), hc[1] + 0.06, top - 0.03, 0.32, 0.3)
    drafts.head_marks(head, c, top + 0.01, hc[1] + 0.05, 0.55, fy, 0.34, 1.1)
    drafts.face(head, c, lambda x, z: fy, 0.34, k=1.15, eye_dx=0.22)
    root = (0.0, 0.25, 0.4)
    drafts.tail_chain(tail, (20, 60, 100), 0.28, 0.2, c)
    return body, head, tail, neck, root, held


def build_s(cat, role, mat, c):
    body, head, tail, neck, root, held = draft_s(c, role)
    base = f"DraftS_{cat}"
    objs = [body.finalize(base + "_Body", mat), head.finalize(base + "_Head", mat, location=neck),
            tail.finalize(base + "_Tail", mat, location=root)]
    if role != "greeter":                                                  # the greeter waves, empty-pawed
        objs.append(held.finalize(base + "_Held", mat))
    ob = Builder()
    extra = front_outfit(ob, role, mat, ((-0.31, 0.31), (-0.25, 0.25), (0.3, 0.9)), 0.86, -0.29)
    objs += [ob.finalize(f"OutS_{role}", mat)] + extra
    objs += hat(role, mat, (0, -0.12, 1.7), 1.3)
    for o in objs:
        scale_mesh(o, SCALE_S)
        o.location = o.location * SCALE_S
    return objs


# ------------------------------------------------------------------ C: Derek's pick for work, the Stand-up draft --
def outfit_c(role, mat):
    b = Builder()
    # Draft C body: x +-0.37, y -0.28..0.28, z 0.28..1.08; head bottom 1.04, top 1.84
    extra = front_outfit(b, role, mat, ((-0.37, 0.37), (-0.28, 0.28), (0.32, 1.08)), 1.04, -0.31)
    objs = [b.finalize(f"OutC_{role}", mat)] + extra
    objs += hat(role, mat, (0, -0.12, 1.83), 1.25)
    for ob in objs:
        scale_mesh(ob, drafts.SCALE["C"])
    return objs


# ------------------------------------------------------------------ L: B's blocky style as a loaf, for idling --
def face_closed(b, c, fy, fz, k=1.05, eye_dx=0.21):
    """Content, closed eyes (a curved line each), with B's muzzle, nose and blush."""
    if c.get("muzzle") and c["muzzle"] != c["fur"]:
        b.box((0, fy + 0.01, fz - 0.15 * k), (0.36 * k, 0.08, 0.2 * k), c["muzzle"], bevel=False)
    for sx in (-1, 1):
        x = sx * eye_dx * k
        ink = c["eyes"] if c["fur"] == "fur_black" else "fur_black"      # a dark cat's closed eyes in its eye colour
        b.box((x, fy - 0.02, fz - 0.02), (0.2 * k, 0.05, 0.045), ink, bevel=False)
        for ex in (-1, 1):
            b.box((x + ex * 0.1 * k, fy - 0.02, fz - 0.055), (0.04, 0.05, 0.06), ink, bevel=False)
        bx = sx * (eye_dx + 0.15) * k
        b.box((bx, fy, fz - 0.14 * k), (0.12 * k, 0.05, 0.05 * k), "blush", bevel=False)
    b.box((0, fy - 0.03, fz - 0.11 * k), (0.1 * k, 0.06, 0.07 * k), c["nose"], bevel=False)


def draft_loaf(c):
    body, head, tail = Builder(), Builder(), Builder()
    bc, bs = (0.0, 0.12, 0.27), (0.86, 1.0, 0.54)
    body.box(bc, bs, c["fur"])
    for sx in (-1, 1):
        body.box_base((sx * 0.17, -0.42, 0), (0.24, 0.2, 0.11), c["paw"])                    # front paws peek out
    top = bc[2] + bs[2] / 2
    pat = c["pattern"]
    if c["tux"]:
        body.box((0, bc[1] - bs[1] / 2 - 0.01, 0.24), (0.44, 0.06, 0.4), c["second"], bevel=False)
    elif pat == "stripes":
        for y in (0.1, 0.32, 0.54):
            body.box((0, y, top - 0.04), (bs[0] + 0.04, 0.12, 0.1), c["second"], bevel=False)
            for sx in (-1, 1):
                body.box((sx * (bs[0] / 2 + 0.01), y, 0.32), (0.04, 0.12, 0.34), c["second"], bevel=False)
    elif pat == "patches":
        body.box((0.14, 0.36, top + 0.01), (0.4, 0.4, 0.04), c["third"], bevel=False)
        body.box((-0.44, 0.1, 0.3), (0.04, 0.4, 0.3), c["second"], bevel=False)
    neck = (0.0, -0.25, 0.5)
    hc, hs = (0.0, -0.12, 0.3), (0.92, 0.74, 0.76)
    head.box(hc, hs, c["fur"])
    fy = hc[1] - hs[1] / 2
    htop = hc[2] + hs[2] / 2
    drafts.ears(head, c, (-0.28, 0.28), hc[1] + 0.05, htop - 0.03, 0.3, 0.3)
    drafts.head_marks(head, c, htop + 0.01, hc[1] + 0.05, 0.5, fy, 0.26, 1.0)
    face_closed(head, c, fy, 0.26)
    root = (0.33, 0.58, 0.09)
    drafts.tail_chain(tail, (-20, -90, -112), 0.38, 0.18, c, plane="Z", taper=0.0)
    return body, head, tail, neck, root


def build_draft(letter, cat, mat, c):
    fn = dict([(d[0], d[2]) for d in drafts.DRAFTS] + [("L", draft_loaf)])[letter]
    body, head, tail, neck, root = fn(c)
    s = drafts.SCALE.get(letter, drafts.SCALE["B"])
    base = f"Draft{letter}_{cat}"
    objs = [body.finalize(base + "_Body", mat), head.finalize(base + "_Head", mat, location=tuple(v * s for v in neck)),
            tail.finalize(base + "_Tail", mat, location=tuple(v * s for v in root))]
    if s != 1.0:
        for ob in objs:
            scale_mesh(ob, s)
    return objs


def cells():
    out = []
    for role, cat in ROLES:
        out.append((f"A_{role}", "A", role, cat, True))
        out.append((f"B_{role}", "B", role, cat, True))
        out.append((f"C_{role}", "C", role, cat, True))
        out.append((f"L_{cat.lower()}", "L", None, cat, True))
        out.append((f"S_{role}", "S", role, cat, True))
    for letter in ("A", "B"):
        out.append((f"{letter}_siamese_old", letter, None, "Siamese", False))
        out.append((f"{letter}_siamese_new", letter, None, "Siamese", True))
    return out


if __name__ == "__main__":
    args = sys.argv[sys.argv.index("--") + 1:]
    outdir = args[0]
    only = args[1].split(",") if len(args) > 1 else None
    os.makedirs(outdir, exist_ok=True)
    common.reset_scene()
    png = os.path.join(outdir, "pal.png")
    palette.write_palette_png(png)
    palette.write_metal_png(png.replace(".png", "_Metal.png"))
    mat = common.palette_material(png)
    for key, letter, role, cat, new in cells():
        if only and key not in only:
            continue
        c = coat(cat, new_points=new)
        if letter == "S":
            objs = build_s(cat, role, mat, c)
        else:
            objs = build_draft(letter, cat, mat, c)
            if role:
                objs += {"A": outfit_a, "B": outfit_b, "C": outfit_c}[letter](role, mat)
        bpy.context.view_layer.update()
        tris = common.tri_count(objs)
        lo, hi = common.bounds(objs)
        print(f"{key} tris {tris} size {[round(v, 2) for v in hi - lo]} min_z {lo.z:.3f}", flush=True)
        drafts.shoot(objs, os.path.join(outdir, f"{key}.png"), 32, 18, center=(0.0, -0.15, 1.12), dist=6.2)
        for ob in objs:
            bpy.data.objects.remove(ob, do_unlink=True)
