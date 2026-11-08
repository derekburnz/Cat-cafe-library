"""Stray cat body drafts for Derek (2026-10-27: "simpler cuter standing sitting on all 4s or more straightened up").

Every draft keeps the conventions the game relies on: three objects (Body, Head, Tail), facing -Y, pivot at the
base centre on the floor, Head pivot at its neck, Tail pivot at its root, colours only from the cat's coat
(cats.coat fields), so outfits, props and colour schemes carry over to whichever Derek picks.
usage: python drafts.py -- outdir
"""
import math
import os
import sys

S = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, "/home/claude/purr-pot/assets/cat-cafe/blender")
import bpy  # noqa: E402
import bmesh  # noqa: E402
from mathutils import Matrix  # noqa: E402

import cats  # noqa: E402
import common  # noqa: E402
import palette  # noqa: E402
from common import Builder, scale_mesh  # noqa: E402


def _y(deg):
    return (math.radians(deg), "Y")


def _x(deg):
    return (math.radians(deg), "X")


def _z(deg):
    return (math.radians(deg), "Z")


def coat_of(spec):
    c = cats.coat(spec)
    c.setdefault("second", c["fur"])
    c.setdefault("third", c["second"])
    pat = spec["pattern"]
    tux = spec.get("tuxedo")
    c["pattern"], c["tux"], c["glow"] = pat, tux, spec.get("glow_eyes")
    c["leg"] = c["second"] if pat == "points" else c["fur"]
    c["paw"] = c["second"] if pat == "points" or tux else c["leg"]
    c["ear"] = c["second"] if pat == "points" else c["fur"]
    c["tip"] = c["second"] if pat in ("points", "stripes") or tux else c["fur"]
    c["belly"] = c.get("muzzle") or (c["second"] if tux else None)
    return c


def ellipsoid_front(center, radii):
    """y of the front (-Y) surface of an ellipsoid at (x, z); for placing face features on round heads."""
    cx, cy, cz = center
    rx, ry, rz = radii

    def f(x, z):
        t = 1 - ((x - cx) / rx) ** 2 - ((z - cz) / rz) ** 2
        return cy - ry * math.sqrt(max(t, 0.0))
    return f


def surf(center, radii, p, out=0.0):
    """Project p onto the ellipsoid's surface along the ray from its centre, pushed `out` further."""
    v = [(p[i] - center[i]) / radii[i] for i in range(3)]
    n = math.sqrt(sum(a * a for a in v)) or 1.0
    return tuple(center[i] + v[i] / n * (radii[i] + out) for i in range(3))


def face(b, c, front, fz, k=1.0, eye_dx=0.22, blush=True, eye_h=0.26):
    """Eyes, highlights, nose, muzzle and blush. front(x, z) gives the face surface y."""
    if c.get("muzzle") and c["muzzle"] != c["fur"]:
        b.box((0, front(0, fz - 0.15 * k) + 0.01, fz - 0.15 * k), (0.36 * k, 0.08, 0.2 * k), c["muzzle"], bevel=False)
    for sx in (-1, 1):
        x = sx * eye_dx * k
        y = front(x, fz)
        eye = c["eyes2"] if sx < 0 else c["eyes"]
        b.box((x, y - 0.01, fz), (0.2 * k, 0.07, eye_h * k), eye, bevel=False)
        if not c["glow"]:
            b.box((x + sx * 0.01, y - 0.035, fz - 0.02 * k), (0.12 * k, 0.04, eye_h * 0.72 * k), "fur_black", bevel=False)
        b.box((x - 0.045 * k, y - 0.06, fz + eye_h * 0.28 * k), (0.06 * k, 0.03, 0.07 * k), "milk", bevel=False)
        if blush:
            bx = sx * (eye_dx + 0.15) * k
            b.box((bx, front(bx, fz - 0.14 * k) - 0.0, fz - 0.14 * k), (0.12 * k, 0.05, 0.05 * k), "blush", bevel=False)
    nz = fz - 0.11 * k
    b.box((0, front(0, nz) - 0.03, nz), (0.1 * k, 0.06, 0.07 * k), c["nose"], bevel=False)


def forehead(b, c, front, fz, k=1.0):
    """Tabby forehead stripes (the M) on a round face, just above the eyes."""
    for x in (-0.12, 0.0, 0.12):
        z = fz + (0.27 if x == 0 else 0.24) * k
        b.box((x * k, front(x * k, z) + 0.005, z), (0.05 * k, 0.06, 0.15 * k), c["second"], bevel=False)


def ears(b, c, xs, y, z, size, h, tilt=12, inner=True):
    for x in xs:
        sx = 1 if x > 0 else -1
        b.pyramid((x, y, z), size, h, c["ear"], rot=_y(sx * tilt))
        if inner:
            ix = x + sx * math.sin(math.radians(tilt)) * h * 0.3
            b.box((ix, y - size * 0.36, z + h * 0.3), (size * 0.36, 0.03, h * 0.38), "nose_pink", bevel=False, rot=_y(sx * tilt))


def head_marks(b, c, top_z, y0, depth, front_y, fz, width):
    """Coat markings on a head: stripes and patches on top, a mask for points."""
    pat = c["pattern"]
    if pat == "stripes":
        for x in (-0.2, 0.0, 0.2):
            b.box((x * width, y0, top_z), (0.08, depth, 0.06), c["second"], bevel=False)
    elif pat == "patches" and not c["tux"]:
        b.box((-0.22 * width, y0, top_z), (0.34 * width, depth * 0.8, 0.06), c["second"], bevel=False)
        b.box((0.3 * width, front_y + 0.01, fz + 0.12), (0.2, 0.06, 0.26), c["third"], bevel=False)
    elif pat == "points":
        b.box((0, front_y + 0.02, fz - 0.06), (0.5 * width, 0.06, 0.44), c["second"], bevel=False)


def tail_chain(b, root_dir_angles, seg, thick, c, plane="X", taper=0.02, round_tip=False):
    """Boxes chained from the tail pivot. plane X: angles are pitch from +Y toward +Z; plane Z: heading in XY
    measured from +X (lying on the floor)."""
    pos = [0.0, 0.0, 0.0]
    n = len(root_dir_angles)
    for i, deg in enumerate(root_dir_angles):
        a = math.radians(deg)
        if plane == "X":
            d = (0.0, math.cos(a), math.sin(a))
            rot = (a, "X")
        else:
            d = (math.cos(a), math.sin(a), 0.0)
            rot = (a - math.pi / 2, "Z")
        cc = (pos[0] + d[0] * seg / 2, pos[1] + d[1] * seg / 2, pos[2] + d[2] * seg / 2)
        t = thick - i * taper
        b.box(cc, (t, seg + 0.06, t), c["tip"] if i == n - 1 else c["fur"], rot=rot)
        pos = [pos[0] + d[0] * seg, pos[1] + d[1] * seg, pos[2] + d[2] * seg]
    if round_tip:
        b.sphere(tuple(pos), thick * 0.6, c["tip"], segments=8, rings=5)
    return pos


# ------------------------------------------------------------------ drafts --
def draft_a(c):
    """A Chibi: on all fours, big square head, short body and legs (blocky like now, half the detail)."""
    body, head, tail = Builder(), Builder(), Builder()
    bc, bs = (0.0, 0.12, 0.62), (0.78, 0.95, 0.58)
    body.box(bc, bs, c["fur"])
    for x, y in ((-0.22, -0.2), (0.22, -0.2), (-0.22, 0.42), (0.22, 0.42)):
        body.box_base((x, y, 0), (0.24, 0.24, 0.36), c["leg"])
        body.box_base((x, y - 0.01, 0), (0.27, 0.27, 0.11), c["paw"])
    _body_marks_box(body, c, bc, bs)
    neck = (0.0, -0.3, 0.85)
    hc, hs = (0.0, -0.22, 0.32), (1.0, 0.8, 0.84)
    head.box(hc, hs, c["fur"])
    fy = hc[1] - hs[1] / 2
    top = hc[2] + hs[2] / 2
    ears(head, c, (-0.3, 0.3), hc[1] + 0.06, top - 0.03, 0.32, 0.3)
    head_marks(head, c, top + 0.01, hc[1] + 0.05, 0.55, fy, 0.26, 1.1)
    face(head, c, lambda x, z: fy, 0.26, k=1.15, eye_dx=0.22)
    root = (0.0, 0.58, 0.8)
    tail_chain(tail, (35, 80), 0.3, 0.24, c)
    return body, head, tail, neck, root


def _body_marks_box(b, c, bc, bs):
    hx, hy = bs[0] / 2, bs[1] / 2
    top = bc[2] + bs[2] / 2
    pat = c["pattern"]
    if c["tux"]:
        b.box((0, bc[1] - hy - 0.01, bc[2]), (0.46, 0.08, bs[2] * 0.75), c["second"], bevel=False)
        b.box((0, bc[1], bc[2] - bs[2] / 2 - 0.01), (0.5, bs[1] * 0.7, 0.04), c["second"], bevel=False)
    elif pat == "stripes":
        for f in (-0.28, 0.05, 0.36):
            b.box((0, bc[1] + f * bs[1], bc[2] + 0.04), (bs[0] + 0.04, 0.13, bs[2] - 0.02), c["second"], bevel=False)
    elif pat == "patches":
        b.box((-hx - 0.01, bc[1] + 0.12, bc[2] + 0.05), (0.04, 0.45, 0.32), c["second"], bevel=False)
        b.box((hx + 0.01, bc[1] - 0.15, bc[2] - 0.02), (0.04, 0.34, 0.26), c["third"], bevel=False)
        b.box((0.12, bc[1] + 0.2, top + 0.01), (0.36, 0.42, 0.04), c["third"], bevel=False)
        b.box((-0.16, bc[1] - 0.18, top + 0.01), (0.28, 0.32, 0.04), c["second"], bevel=False)
    elif pat == "spots":
        for (x, y) in ((0.15, 0.2), (-0.18, -0.15), (0.2, -0.3), (-0.1, 0.35)):
            b.box((x, bc[1] + y, top + 0.01), (0.16, 0.16, 0.04), c["second"], bevel=False)


def draft_b(c):
    """B Sitter: sitting up, front legs straight, tail wrapped round the feet."""
    body, head, tail = Builder(), Builder(), Builder()
    hc_, hs_ = (0.0, 0.18, 0.28), (0.9, 0.75, 0.56)
    body.box(hc_, hs_, c["fur"])                                                        # haunches
    cc, cs = (0.0, -0.06, 0.74), (0.7, 0.55, 0.72)
    body.box(cc, cs, c["fur"])                                                          # chest
    for sx in (-1, 1):
        body.box_base((sx * 0.17, -0.3, 0), (0.2, 0.2, 0.62), c["leg"])
        body.box_base((sx * 0.17, -0.34, 0), (0.24, 0.28, 0.11), c["paw"])
        body.box_base((sx * 0.37, -0.1, 0), (0.24, 0.4, 0.11), c["paw"])
    if c["tux"]:
        body.box((0, cc[1] - cs[1] / 2 - 0.01, cc[2]), (0.42, 0.06, 0.6), c["second"], bevel=False)
    elif c.get("belly"):
        body.box((0, cc[1] - cs[1] / 2 - 0.01, cc[2] + 0.02), (0.34, 0.06, 0.5), c["belly"], bevel=False)
    pat = c["pattern"]
    if pat == "stripes":
        for z in (0.5, 0.75, 1.0):
            body.box((0, cc[1] + 0.05, z), (cs[0] + 0.04, cs[1] - 0.06, 0.1), c["second"], bevel=False)
        for y in (0.05, 0.35):
            body.box((0, y, 0.3), (hs_[0] + 0.04, 0.12, hs_[2] - 0.08), c["second"], bevel=False)
    elif pat == "patches" and not c["tux"]:
        body.box((-0.46, 0.2, 0.32), (0.04, 0.4, 0.3), c["second"], bevel=False)
        body.box((0.36, cc[1] + 0.05, 0.85), (0.04, 0.3, 0.3), c["third"], bevel=False)
        body.box((0.1, 0.3, 0.57), (0.4, 0.3, 0.04), c["third"], bevel=False)
    elif pat == "spots":
        for (x, z) in ((-0.36, 0.3), (0.36, 0.4), (0.36, 0.85), (-0.36, 0.75)):
            body.box((x * 1.02 if abs(x) > 0.36 else x, 0.1 if z < 0.5 else -0.05, z), (0.04, 0.16, 0.16), c["second"], bevel=False)
    neck = (0.0, -0.1, 1.02)
    hc, hs = (0.0, -0.14, 0.28), (0.92, 0.74, 0.76)
    head.box(hc, hs, c["fur"])
    fy = hc[1] - hs[1] / 2
    top = hc[2] + hs[2] / 2
    ears(head, c, (-0.28, 0.28), hc[1] + 0.05, top - 0.03, 0.3, 0.3)
    head_marks(head, c, top + 0.01, hc[1] + 0.05, 0.5, fy, 0.24, 1.0)
    face(head, c, lambda x, z: fy, 0.24, k=1.05, eye_dx=0.21)
    root = (0.2, 0.54, 0.09)
    tail_chain(tail, (-30, -90, -150), 0.38, 0.18, c, plane="Z", taper=0.0)
    return body, head, tail, neck, root


def draft_f(c):
    """Stand-up: blocky like now, but built standing on two legs, with arms."""
    body, head, tail = Builder(), Builder(), Builder()
    bc, bs = (0.0, 0.0, 0.68), (0.74, 0.56, 0.8)
    body.box(bc, bs, c["fur"])
    for sx in (-1, 1):
        body.box_base((sx * 0.17, 0.0, 0), (0.24, 0.3, 0.32), c["leg"])
        body.box_base((sx * 0.17, -0.05, 0), (0.28, 0.4, 0.1), c["paw"])
        body.box((sx * 0.44, -0.06, 0.78), (0.17, 0.2, 0.44), c["leg"], rot=_y(sx * 12))
        body.box((sx * 0.47, -0.08, 0.55), (0.2, 0.23, 0.12), c["paw"])
    front_y = bc[1] - bs[1] / 2
    if c["tux"] or c.get("belly"):
        body.box((0, front_y - 0.01, 0.62), (0.42, 0.04, 0.54), c["belly"], bevel=False)
    pat = c["pattern"]
    if pat == "stripes":
        for z in (0.5, 0.74, 0.98):
            body.box((0, 0.08, z), (bs[0] + 0.04, bs[1] - 0.12, 0.1), c["second"], bevel=False)
    elif pat == "patches" and not c["tux"]:
        body.box((-0.38, 0.05, 0.85), (0.04, 0.34, 0.3), c["second"], bevel=False)
        body.box((0.38, 0.1, 0.5), (0.04, 0.3, 0.26), c["third"], bevel=False)
        body.box((0.12, 0.29, 0.8), (0.34, 0.04, 0.4), c["third"], bevel=False)
    elif pat == "spots":
        for (x, y, z) in ((-0.38, 0.05, 0.85), (0.38, 0.12, 0.6), (0.1, 0.29, 0.9), (-0.15, 0.29, 0.55)):
            sz = (0.04, 0.16, 0.16) if abs(x) > 0.3 else (0.16, 0.04, 0.16)
            body.box((x, y, z), sz, c["second"], bevel=False)
    neck = (0.0, 0.0, 1.08)
    hc, hs = (0.0, -0.04, 0.36), (0.96, 0.78, 0.8)
    head.box(hc, hs, c["fur"])
    fy = hc[1] - hs[1] / 2
    top = hc[2] + hs[2] / 2
    ears(head, c, (-0.29, 0.29), hc[1] + 0.05, top - 0.03, 0.31, 0.3)
    head_marks(head, c, top + 0.01, hc[1] + 0.05, 0.52, fy, 0.3, 1.05)
    face(head, c, lambda x, z: fy, 0.3, k=1.1, eye_dx=0.22)
    root = (0.0, 0.26, 0.42)
    tail_chain(tail, (10, 50, 95), 0.3, 0.2, c)
    return body, head, tail, neck, root


def draft_c(c):
    """C Buddy: stands up on two feet like a plush mascot, round belly, little arms, round head."""
    body, head, tail = Builder(), Builder(), Builder()
    body.sphere((0, 0, 0.64), 0.5, c["fur"], segments=12, rings=8, scale=(0.88, 0.76, 1.08))
    if c.get("belly"):
        body.sphere((0, -0.3, 0.58), 0.3, c["belly"], segments=10, rings=6, scale=(1.0, 0.32, 1.25))
    for sx in (-1, 1):
        body.sphere((sx * 0.18, -0.12, 0.1), 0.16, c["paw"], segments=8, rings=5, scale=(1, 1.45, 0.62))
        body.sphere((sx * 0.42, -0.16, 0.72), 0.15, c["leg"], segments=8, rings=6, scale=(0.9, 0.9, 1.6), rot=_y(sx * 22))
        body.sphere((sx * 0.5, -0.2, 0.52), 0.12, c["paw"], segments=8, rings=5)
    pat = c["pattern"]
    if pat == "stripes":
        for z in (0.9, 0.66, 0.42):
            body.sphere(surf((0, 0, 0.64), (0.44, 0.38, 0.54), (0, 1, z), -0.03), 0.3, c["second"], segments=8, rings=4,
                        scale=(1.25, 0.3, 0.22))
    elif pat == "patches" and not c["tux"]:
        body.sphere((0.25, 0.22, 0.8), 0.2, c["third"], segments=8, rings=5, scale=(1.0, 0.6, 1.0))
        body.sphere((-0.32, 0.12, 0.45), 0.2, c["second"], segments=8, rings=5, scale=(0.6, 1.0, 1.0))
    elif pat == "spots":
        for (x, y, z) in ((0.3, 0.2, 0.85), (-0.32, 0.15, 0.55), (0.0, 0.33, 0.5), (0.36, 0.0, 0.4)):
            body.sphere(surf((0, 0, 0.64), (0.44, 0.38, 0.54), (x, y, z), -0.02), 0.08, c["second"], segments=8, rings=5)
    neck = (0.0, -0.02, 1.08)
    hc, hr = (0.0, -0.04, 0.36), (0.55, 0.44, 0.46)
    head.sphere(hc, 1.0, c["fur"], segments=14, rings=8, scale=hr)
    front = ellipsoid_front(hc, hr)
    ears(head, c, (-0.27, 0.27), hc[1] + 0.02, 0.7, 0.3, 0.32, tilt=16)
    if pat == "stripes":
        for x in (-0.15, 0.0, 0.15):
            pass
    elif pat == "points":
        head.sphere((0, -0.42, 0.28), 0.26, c["second"], segments=8, rings=5, scale=(1.1, 0.35, 0.95))
    elif pat == "patches" and not c["tux"]:
        head.sphere((-0.2, -0.05, 0.78), 0.2, c["second"], segments=8, rings=5, scale=(1.1, 1.3, 0.4))
    if pat == "stripes":
        forehead(head, c, front, 0.3, k=1.1)
    face(head, c, front, 0.3, k=1.1, eye_dx=0.21)
    root = (0.0, 0.34, 0.32)
    tail_chain(tail, (10, 55, 100), 0.3, 0.18, c)
    return body, head, tail, neck, root


def draft_d(c):
    """D Loaf: one soft rounded body with the legs tucked under, two paws peeking out, round head. The simplest."""
    body, head, tail = Builder(), Builder(), Builder()
    bc, br = (0.0, 0.12, 0.42), (0.47, 0.68, 0.42)
    body.sphere(bc, 1.0, c["fur"], segments=14, rings=8, scale=br)
    body.cyl_base((bc[0], bc[1], 0), 1.0, 0.22, c["fur"], segments=16, bevel=False, scale=(0.4, 0.58, 1))   # flat base
    for sx in (-1, 1):
        body.sphere((sx * 0.17, -0.52, 0.07), 0.12, c["paw"], segments=8, rings=5, scale=(1, 1.3, 0.6))
    if c["tux"] or c.get("belly"):
        body.sphere((0, -0.45, 0.3), 0.22, c["belly"], segments=8, rings=5, scale=(1.1, 0.4, 1.0))
    pat = c["pattern"]
    if pat == "stripes":
        for y in (-0.08, 0.2, 0.48):
            z = bc[2] + br[2] * math.sqrt(max(1 - ((y - bc[1]) / br[1]) ** 2, 0)) - 0.07
            body.sphere((0, y, z), 0.3, c["second"], segments=8, rings=4, scale=(1.35, 0.3, 0.35))
    elif pat == "patches" and not c["tux"]:
        body.sphere((0.15, 0.35, 0.74), 0.22, c["third"], segments=8, rings=5, scale=(1.2, 1.2, 0.4))
        body.sphere((-0.42, 0.05, 0.45), 0.2, c["second"], segments=8, rings=5, scale=(0.4, 1.2, 1.0))
    elif pat == "spots":
        for (x, y) in ((0.15, 0.2), (-0.2, 0.0), (0.05, 0.5), (-0.15, 0.38)):
            body.sphere((x, y, 0.8), 0.08, c["second"], segments=8, rings=5, scale=(1, 1, 0.6))
    neck = (0.0, -0.38, 0.6)
    hc, hr = (0.0, -0.14, 0.26), (0.54, 0.44, 0.42)
    head.sphere(hc, 1.0, c["fur"], segments=14, rings=8, scale=hr)
    front = ellipsoid_front(hc, hr)
    ears(head, c, (-0.27, 0.27), hc[1] + 0.02, 0.58, 0.27, 0.26, tilt=16)
    if pat == "stripes":
        for x in (-0.15, 0.0, 0.15):
            pass
    elif pat == "points":
        head.sphere((0, -0.52, 0.2), 0.26, c["second"], segments=8, rings=5, scale=(1.1, 0.35, 0.95))
    elif pat == "patches" and not c["tux"]:
        head.sphere((-0.2, -0.12, 0.64), 0.2, c["second"], segments=8, rings=5, scale=(1.1, 1.3, 0.35))
    if pat == "stripes":
        forehead(head, c, front, 0.22)
    face(head, c, front, 0.22, k=1.0, eye_dx=0.23)
    root = (0.1, 0.7, 0.09)
    tail_chain(tail, (-35, -88), 0.4, 0.18, c, plane="Z", taper=0.0)
    return body, head, tail, neck, root


def draft_e(c):
    """E Kitten: on all fours with round shapes, thin legs, round head with cheek fluff, thin tail with a round tip."""
    body, head, tail = Builder(), Builder(), Builder()
    bc, br = (0.0, 0.1, 0.72), (0.4, 0.6, 0.37)
    body.sphere(bc, 1.0, c["fur"], segments=12, rings=8, scale=br)
    for x, y in ((-0.19, -0.22), (0.19, -0.22), (-0.19, 0.42), (0.19, 0.42)):
        body.cyl_base((x, y, 0.06), 0.1, 0.55, c["leg"], segments=8, bevel=False)
        body.sphere((x, y - 0.03, 0.08), 0.13, c["paw"], segments=8, rings=5, scale=(1, 1.2, 0.62))
    if c["tux"] or c.get("belly"):
        body.sphere((0, -0.38, 0.64), 0.2, c["belly"], segments=8, rings=5, scale=(1.0, 0.4, 1.2))
    pat = c["pattern"]
    if pat == "stripes":
        for y in (-0.2, 0.1, 0.4):
            z = bc[2] + br[2] * math.sqrt(max(1 - ((y - bc[1]) / br[1]) ** 2, 0)) - 0.06
            body.sphere((0, y, z), 0.28, c["second"], segments=8, rings=4, scale=(1.3, 0.3, 0.3))
    elif pat == "patches" and not c["tux"]:
        body.sphere((0.15, 0.3, 1.02), 0.2, c["third"], segments=8, rings=5, scale=(1.2, 1.3, 0.35))
        body.sphere((-0.36, 0.0, 0.75), 0.2, c["second"], segments=8, rings=5, scale=(0.4, 1.2, 1.0))
    elif pat == "spots":
        for (x, y) in ((0.15, 0.2), (-0.15, -0.1), (0.05, 0.45), (-0.12, 0.3)):
            body.sphere((x, y, 1.06), 0.08, c["second"], segments=8, rings=5, scale=(1, 1, 0.5))
    neck = (0.0, -0.42, 1.0)
    hc, hr = (0.0, -0.14, 0.24), (0.5, 0.42, 0.43)
    head.sphere(hc, 1.0, c["fur"], segments=14, rings=8, scale=hr)
    for sx in (-1, 1):
        head.sphere((sx * 0.38, -0.24, 0.06), 0.16, c["fur"], segments=8, rings=5, scale=(1, 0.8, 0.8))
    front = ellipsoid_front(hc, hr)
    ears(head, c, (-0.26, 0.26), hc[1] + 0.02, 0.56, 0.28, 0.3, tilt=14)
    if pat == "stripes":
        for x in (-0.14, 0.0, 0.14):
            pass
    elif pat == "points":
        head.sphere((0, -0.5, 0.2), 0.25, c["second"], segments=8, rings=5, scale=(1.1, 0.35, 0.95))
    elif pat == "patches" and not c["tux"]:
        head.sphere((-0.2, -0.12, 0.6), 0.19, c["second"], segments=8, rings=5, scale=(1.1, 1.3, 0.35))
    if pat == "stripes":
        forehead(head, c, front, 0.2, k=0.95)
    face(head, c, front, 0.2, k=0.95, eye_dx=0.21)
    root = (0.0, 0.66, 0.86)
    tail_chain(tail, (25, 65, 100), 0.3, 0.13, c, taper=0.0, round_tip=True)
    return body, head, tail, neck, root


def current(c, name):
    return None


DRAFTS = [("A", "Chibi", draft_a), ("B", "Sitter", draft_b), ("C", "Stand-up", draft_f), ("D", "Kitten", draft_e),
          ("E", "Loaf", draft_d), ("F", "Buddy", draft_c)]
SCALE = {"A": 1.0, "B": 0.95, "C": 0.88, "D": 1.0, "E": 1.05, "F": 0.9}


def build(letter, fn, cat, mat):
    spec = cats.ROSTER[cat]
    c = coat_of(spec)
    body, head, tail, neck, root = fn(c)
    s = SCALE[letter]
    base = f"Draft{letter}_{cat}"
    objs = [body.finalize(base + "_Body", mat), head.finalize(base + "_Head", mat, location=tuple(v * s for v in neck)),
            tail.finalize(base + "_Tail", mat, location=tuple(v * s for v in root))]
    if s != 1.0:
        for ob in objs:
            scale_mesh(ob, s)
    return objs


def frame_object():
    """Hidden box so every render frames the same volume: sizes compare across drafts."""
    me = bpy.data.meshes.new("_frame")
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0, matrix=Matrix.Translation((0, -0.1, 1.05)) @ Matrix.Diagonal((1.5, 2.6, 2.1, 1)))
    bm.to_mesh(me)
    ob = bpy.data.objects.new("_frame", me)
    bpy.context.scene.collection.objects.link(ob)
    ob.hide_render = True
    return ob


def shoot(objs, path, az, el, res=(560, 480), samples=20, center=(0.0, -0.1, 0.9), dist=6.2):
    from mathutils import Vector
    sc = bpy.context.scene
    sc.render.engine = "CYCLES"
    sc.cycles.device = "CPU"
    sc.cycles.samples = samples
    sc.cycles.use_denoising = True
    sc.render.resolution_x, sc.render.resolution_y = res
    sc.render.resolution_percentage = 100
    sc.render.film_transparent = False
    sc.render.image_settings.file_format = "PNG"
    sc.view_settings.view_transform = "Standard"
    common._ensure_floor()
    common._ensure_lights(True)
    cam = bpy.data.objects.get("_Cam")
    if cam is None:
        cd = bpy.data.cameras.new("_Cam")
        cd.lens = 50
        cam = bpy.data.objects.new("_Cam", cd)
        sc.collection.objects.link(cam)
    sc.camera = cam
    a, e = math.radians(az), math.radians(el)
    d = Vector((math.sin(a) * math.cos(e), -math.cos(a) * math.cos(e), math.sin(e)))
    cam.location = Vector(center) + d * dist
    cam.rotation_euler = (Vector(center) - cam.location).to_track_quat("-Z", "Y").to_euler()
    common.hide_all_meshes()
    common.show(objs)
    sc.render.filepath = path
    bpy.ops.render.render(write_still=True)


VIEWS = [("tabby_3q", "Tabby", 35, 18), ("tabby_side", "Tabby", 90, 22), ("tabby_front", "Tabby", 0, 22),
         ("siamese_3q", "Siamese", 35, 18), ("calico_3q", "Calico", -35, 18)]

if __name__ == "__main__":
    args = sys.argv[sys.argv.index("--") + 1:]
    out = args[0]
    only = args[1].split(",") if len(args) > 1 else None
    os.makedirs(out, exist_ok=True)
    common.reset_scene()
    png = os.path.join(out, "pal.png")
    palette.write_palette_png(png)
    palette.write_metal_png(png.replace(".png", "_Metal.png"))
    mat = common.palette_material(png)
    rows = [("Now", "Current", None)] + DRAFTS
    for letter, label, fn in rows:
        if only and letter not in only:
            continue
        for vname, cat, az, el in VIEWS:
            if os.environ.get("ONLY_VIEWS") and vname not in os.environ["ONLY_VIEWS"].split(","):
                continue
            objs = cats.build_cat(cat, mat) if fn is None else build(letter, fn, cat, mat)
            tris = common.tri_count(objs)
            lo, hi = common.bounds(objs)
            print(f"{letter} {cat} tris {tris} size {[round(v, 2) for v in hi - lo]} min_z {lo.z:.3f}")
            shoot(objs, os.path.join(out, f"{letter}_{vname}.png"), az, el)
            for ob in objs:
                bpy.data.objects.remove(ob, do_unlink=True)
