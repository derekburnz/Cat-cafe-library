"""Pose sheet for Derek (2026-10-27 14:39): "send a pic of the grey, orange and black cats in outfits and all
possible animations similar to above". Blue (grey) greeter, Tabby (orange) waiter, Tuxedo (black) barista, in every
pose the new bodies give: A walk, eat and stretch (legs are their own pieces, hinged at the hip), B sit and sit with
a paw up, the B-style loaf and sleep, C and S standing.
usage: python anims.py -- outdir [cells]
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import workers  # noqa: E402  (imports drafts, which puts the blender folder on sys.path)
import drafts  # noqa: E402
import bpy  # noqa: E402
from mathutils import Matrix, Vector  # noqa: E402

import accessories  # noqa: E402
import common  # noqa: E402
import palette  # noqa: E402
from common import Builder  # noqa: E402

CATS = [("Blue", "greeter"), ("Tabby", "waiter"), ("Tuxedo", "barista")]


def rx(deg):
    return Matrix.Rotation(math.radians(deg), 4, "X")


def T(v):
    return Matrix.Translation(Vector(v))


def leg(b, hip, foot, c, w=0.24, paw=0.27, flat=True):
    """A leg as a box from hip to foot with a paw at the foot (flat on the floor when the foot is down)."""
    hip, foot = Vector(hip), Vector(foot)
    d = foot - hip
    R = Vector((0, 0, -1)).rotation_difference(d.normalized()).to_matrix()
    b.box(tuple((hip + foot) / 2), (w, w, d.length + 0.04), c["leg"], rot=R)
    if flat and foot.z < 0.08:
        b.box_base((foot.x, foot.y - 0.01, 0), (paw, paw, 0.11), c["paw"])
    else:
        b.box(tuple(foot), (paw, paw, 0.11), c["paw"], rot=R)


def to_local(M, p):
    return tuple(M.inverted() @ Vector(p))


# ------------------------------------------------------------------ A body (walk, eat, stretch) --
A_HIPS = {"FL": (-0.22, -0.2, 0.36), "FR": (0.22, -0.2, 0.36), "BL": (-0.22, 0.42, 0.36), "BR": (0.22, 0.42, 0.36)}


def a_parts(c, Mb, feet, head_pitch=0.0, tail=(35, 80)):
    """Body (with legs reaching world feet), Head and Tail builders for draft A under body matrix Mb."""
    body, head, tl = Builder(), Builder(), Builder()
    bc, bs = (0.0, 0.12, 0.62), (0.78, 0.95, 0.58)
    body.box(bc, bs, c["fur"])
    drafts._body_marks_box(body, c, bc, bs)
    for k, hip in A_HIPS.items():
        leg(body, hip, to_local(Mb, feet[k]), c)
    hc, hs = (0.0, -0.22, 0.32), (1.0, 0.8, 0.84)
    head.box(hc, hs, c["fur"])
    fy = hc[1] - hs[1] / 2
    top = hc[2] + hs[2] / 2
    drafts.ears(head, c, (-0.3, 0.3), hc[1] + 0.06, top - 0.03, 0.32, 0.3)
    drafts.head_marks(head, c, top + 0.01, hc[1] + 0.05, 0.55, fy, 0.26, 1.1)
    drafts.face(head, c, lambda x, z: fy, 0.26, k=1.15, eye_dx=0.22)
    drafts.tail_chain(tl, tail, 0.3, 0.24, c)
    Mh = Mb @ T((0.0, -0.3, 0.85)) @ rx(head_pitch)
    Mt = Mb @ T((0.0, 0.58, 0.8))
    return [(body, Mb), (head, Mh), (tl, Mt)], Mh, (0, -0.32, 0.73)


def a_feet(Mb, swing=None):
    """World foot points under each hip: straight down, or swung by `swing` degrees per leg (walk)."""
    out = {}
    for k, hip in A_HIPS.items():
        h = Mb @ Vector(hip)
        a = math.radians((swing or {}).get(k, 0.0))
        L = h.z - 0.0
        out[k] = (h.x, h.y - L * math.tan(a), 0.0)
    return out


def quad_outfit(role, mat, X, Y, Z, bow, skirt=True):
    """workers.outfit_a for any horizontal body box (body-local)."""
    b = Builder()
    extra = []
    if role == "barista":
        b.box((0, Y[0] - 0.02, (Z[0] + Z[1]) / 2 - 0.08), (0.5, 0.04, (Z[1] - Z[0]) * 0.7), "mint")
        workers.band(b, X, (Y[0] + 0.17, Y[0] + 0.35), Z, "mint")
        for sx in (-1, 1):
            b.box((sx * (X[1] + 0.04), Y[0] + 0.26, (Z[0] + Z[1]) / 2 - 0.05), (0.03, 0.16, 0.14), "cream", bevel=False)
        b.box((0, Y[0] + 0.27, Z[1] + 0.06), (0.24, 0.1, 0.06), "mint", bevel=False)
        if skirt:
            b.box((0, (Y[0] + Y[1]) / 2 + 0.1, Z[0] + 0.03), (X[1] - X[0] - 0.2, 0.5, 0.04), "mint", bevel=False)
    elif role == "waiter":
        workers.band(b, X, (Y[0], Y[0] + 0.55), Z, "dark_wood", pad=0.025)
        b.box((0, Y[0] - 0.04, (Z[0] + Z[1]) / 2), (0.28, 0.03, (Z[1] - Z[0]) * 0.5), "offwhite", bevel=False)
        for sx in (-1, 1):
            b.box((sx * 0.13, Y[0] + 0.68, Z[1] + 0.02), (0.18, 0.28, 0.03), "dark_wood", bevel=False, rot=(math.radians(-10), "X"))
        extra += workers.place(accessories.build_bow_tie(mat), bow, 0.9)
    elif role == "greeter":
        mid = (Y[0] + Y[1]) / 2
        b.box((0, mid - 0.1, Z[1] + 0.02), (0.18, 1.0, 0.04), "shirt_red", bevel=False, rot=(math.radians(-38), "Z"))
        b.box((X[0] - 0.02, mid - 0.4, (Z[0] + Z[1]) / 2), (0.04, 0.18, Z[1] - Z[0]), "shirt_red", bevel=False)
        b.box((X[1] + 0.02, mid + 0.2, (Z[0] + Z[1]) / 2), (0.04, 0.18, Z[1] - Z[0]), "shirt_red", bevel=False)
        for sx in (-1, 1):                                                   # a rosette on each flank
            b.cyl((sx * (X[1] + 0.06), mid + (0.2 if sx > 0 else -0.4), (Z[0] + Z[1]) / 2 + 0.04), 0.13, 0.05,
                  "rarity_legend", segments=10, rot=(math.radians(90), "Y"))
            b.cyl((sx * (X[1] + 0.09), mid + (0.2 if sx > 0 else -0.4), (Z[0] + Z[1]) / 2 + 0.04), 0.065, 0.04,
                  "shirt_red", segments=8, rot=(math.radians(90), "Y"))
    objs = [b.finalize(f"OutQ_{role}", mat)] + extra
    return objs


# ------------------------------------------------------------------ B body (sit, paw up) --
def b_parts(c, paw_up=False, head_tilt=0.0):
    body, head, tl = Builder(), Builder(), Builder()
    hc_, hs_ = (0.0, 0.18, 0.28), (0.9, 0.75, 0.56)
    body.box(hc_, hs_, c["fur"])
    cc, cs = (0.0, -0.06, 0.74), (0.7, 0.55, 0.72)
    body.box(cc, cs, c["fur"])
    for sx in (-1, 1):
        hip = (sx * 0.17, -0.3, 0.62)
        if paw_up and sx > 0:
            leg(body, hip, (0.27, -0.66, 0.98), c, w=0.2, paw=0.24, flat=False)
        else:
            leg(body, hip, (sx * 0.17, -0.32, 0.0), c, w=0.2, paw=0.24)
        body.box_base((sx * 0.37, -0.1, 0), (0.24, 0.4, 0.11), c["paw"])
    if c["tux"]:
        body.box((0, cc[1] - cs[1] / 2 - 0.01, cc[2]), (0.42, 0.06, 0.6), c["second"], bevel=False)
    elif c.get("belly"):
        body.box((0, cc[1] - cs[1] / 2 - 0.01, cc[2] + 0.02), (0.34, 0.06, 0.5), c["belly"], bevel=False)
    if c["pattern"] == "stripes":
        for z in (0.5, 0.75, 1.0):
            body.box((0, cc[1] + 0.05, z), (cs[0] + 0.04, cs[1] - 0.06, 0.1), c["second"], bevel=False)
        for y in (0.05, 0.35):
            body.box((0, y, 0.3), (hs_[0] + 0.04, 0.12, hs_[2] - 0.08), c["second"], bevel=False)
    hc, hs = (0.0, -0.14, 0.28), (0.92, 0.74, 0.76)
    head.box(hc, hs, c["fur"])
    fy = hc[1] - hs[1] / 2
    top = hc[2] + hs[2] / 2
    drafts.ears(head, c, (-0.28, 0.28), hc[1] + 0.05, top - 0.03, 0.3, 0.3)
    drafts.head_marks(head, c, top + 0.01, hc[1] + 0.05, 0.5, fy, 0.24, 1.0)
    drafts.face(head, c, lambda x, z: fy, 0.24, k=1.05, eye_dx=0.21)
    drafts.tail_chain(tl, (-30, -90, -150), 0.38, 0.18, c, plane="Z", taper=0.0)
    I = Matrix.Identity(4)
    Mh = T((0.0, -0.1, 1.02)) @ Matrix.Rotation(math.radians(head_tilt), 4, "Y")
    return [(body, I), (head, Mh), (tl, T((0.2, 0.54, 0.09)))], Mh, (0, -0.2, 0.65)


# ------------------------------------------------------------------ L body (loaf, sleep) --
def l_parts(c, sleep=False):
    body, head, tl, _, _ = workers.draft_loaf(c)
    if sleep:                                                   # tail wrapped round to the front paws
        tl = Builder()
        drafts.tail_chain(tl, (-10, -85, -100, -140), 0.34, 0.18, c, plane="Z", taper=0.0)
    Mh = T((0.0, -0.25, 0.5)) @ (T((0, 0.04, -0.12)) @ rx(18) if sleep else Matrix.Identity(4))
    return [(body, Matrix.Identity(4)), (head, Mh), (tl, T((0.33, 0.58, 0.09)))], Mh, (0, -0.24, 0.67)


# ------------------------------------------------------------------ assembly --
def finish(parts, mat, name, scale, outfit=(), Mo=Matrix.Identity(4), hats=(), Mh=Matrix.Identity(4)):
    S = Matrix.Scale(scale, 4)
    objs = []
    for i, (b, M) in enumerate(parts):
        ob = b.finalize(f"{name}_{i}", mat)
        ob.matrix_world = S @ M
        objs.append(ob)
    for ob in outfit:
        ob.matrix_world = S @ Mo
        objs.append(ob)
    for ob in hats:
        ob.matrix_world = S @ Mh
        objs.append(ob)
    return objs


def bowl(mat):
    b = Builder()
    b.cyl_base((0, -1.25, 0), 0.42, 0.24, "sign_teal", segments=14, radius2=0.48)
    b.cyl_base((0, -1.25, 0.2), 0.38, 0.05, "kibble", segments=14, bevel=False)
    return b.finalize("_Bowl", mat)


def zzz(mat):
    b = Builder()
    for i, (x, z, s) in enumerate(((0.5, 1.2, 0.22), (0.78, 1.52, 0.28), (1.1, 1.9, 0.34))):
        t = 0.08
        b.box((x, -0.2, z + s / 2), (s, 0.05, t), "offwhite", bevel=False)
        b.box((x, -0.2, z - s / 2), (s, 0.05, t), "offwhite", bevel=False)
        b.box((x, -0.2, z), (s * 1.35, 0.05, t), "offwhite", bevel=False, rot=(math.radians(-45), "Y"))
    return b.finalize("_Zzz", mat)


def build_pose(pose, cat, role, mat):
    c = workers.coat(cat)
    hat = lambda Mh_pos, k: workers.hat(role, mat, Mh_pos, k)          # noqa: E731
    AX, AY, AZ = (-0.39, 0.39), (-0.355, 0.595), (0.33, 0.91)
    if pose in ("walk", "eat", "stretch"):
        if pose == "walk":
            Mb = T((0, 0, 0.03))
            feet = a_feet(Mb, {"FL": 22, "BR": 22, "FR": -18, "BL": -18})
            parts, Mh, hp = a_parts(c, Mb, feet, head_pitch=-4, tail=(55, 95))
        elif pose == "eat":
            Mb = Matrix.Identity(4)
            parts, Mh, hp = a_parts(c, Mb, a_feet(Mb), head_pitch=48, tail=(30, 70))
            parts[1] = (parts[1][0], parts[1][1] @ T((0, 0, -0.08)))
            Mh = parts[1][1]
        else:
            Mb = T((0, -0.2, 0.2)) @ rx(22) @ T((0, 0.2, -0.36))          # chest down, rear up (play bow)
            feet = a_feet(Mb)
            for k in ("FL", "FR"):
                h = Mb @ Vector(A_HIPS[k])
                feet[k] = (h.x, h.y - 0.55, 0.0)
            parts, Mh, hp = a_parts(c, Mb, feet, head_pitch=-26, tail=(75, 105))
        outfit = quad_outfit(role, mat, AX, AY, AZ, (0, AY[0] - 0.08, 0.66), skirt=pose != "stretch")
        hats = hat(hp, 1.3)
        objs = finish(parts, mat, f"P_{pose}_{cat}", 1.0, outfit, Mb, hats, Mh)
        if pose == "eat":
            objs.append(bowl(mat))
        return objs
    if pose in ("sit", "paw"):
        parts, Mh, hp = b_parts(c, paw_up=pose == "paw", head_tilt=-10 if pose == "paw" else 0)
        b = Builder()
        extra = workers.front_outfit(b, role, mat, ((-0.35, 0.35), (-0.335, 0.215), (0.4, 1.1)), 0.92, -0.37)
        outfit = [b.finalize(f"OutB_{role}", mat)] + extra
        return finish(parts, mat, f"P_{pose}_{cat}", 0.95, outfit, Matrix.Identity(4), hat(hp, 1.25), Mh)
    if pose in ("loaf", "sleep"):
        parts, Mh, hp = l_parts(c, sleep=pose == "sleep")
        outfit = quad_outfit(role, mat, (-0.43, 0.43), (-0.38, 0.62), (0.0, 0.54), (0, -0.48, 0.3), skirt=False)
        objs = finish(parts, mat, f"P_{pose}_{cat}", 0.95, outfit, Matrix.Identity(4), hat(hp, 1.25), Mh)
        if pose == "sleep":
            objs.append(zzz(mat))
        return objs
    if pose == "standc":
        objs = workers.build_draft("C", cat, mat, c)
        return objs + workers.outfit_c(role, mat)
    if pose == "stands":
        return workers.build_s(cat, role, mat, c)
    raise ValueError(pose)


VIEW = {"walk": (62, 14), "eat": (58, 18), "stretch": (72, 12), "sleep": (30, 26)}   # side-on where the legs move
POSES = ["walk", "sit", "paw", "loaf", "sleep", "eat", "stretch", "standc", "stands"]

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
    for pose in POSES:
        for cat, role in CATS:
            key = f"{pose}_{cat.lower()}"
            if only and key not in only:
                continue
            objs = build_pose(pose, cat, role, mat)
            bpy.context.view_layer.update()
            lo, hi = common.bounds(objs)
            print(f"{key} tris {common.tri_count(objs)} size {[round(v, 2) for v in hi - lo]} min_z {lo.z:.3f}", flush=True)
            az, el = VIEW.get(pose, (32, 18))
            drafts.shoot(objs, os.path.join(outdir, f"{key}.png"), az, el, center=(0.0, -0.3, 1.0), dist=6.2)
            for ob in objs:
                bpy.data.objects.remove(ob, do_unlink=True)
