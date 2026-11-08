"""Store page renders, set 3 (2026-11-02): Research-Agent's thumbnail study formula.

One big hero cat caught mid-action, an open-mouthed reaction, no floor (the background is flat and added in 2D).
Run: ../.venv-bpy/bin/python render_store3.py [shot ...] [--samples N] [--preview]
Each shot writes raw/<shot>_16x9.png, raw/<shot>_mask_16x9.png (the hero only) and raw/<shot>_16x9.json (points).
"""

import json
import math
import os
import sys

PREVIEW = "--preview" in sys.argv
sys.argv = [a for a in sys.argv if a != "--preview"]

_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "render_store.py")).read()
exec(_src.split("def shot_peek")[0])

import cats  # noqa: E402
import poses  # noqa: E402
from cats import scale_mesh  # noqa: E402
from bpy_extras.object_utils import world_to_camera_view  # noqa: E402

RES = (960, 540) if PREVIEW else (1920, 1080)

# the leap: front legs reaching forward, back legs pushing back, tail streaming, head up
LEAP = dict(body="walk", parts={"LegF1": (-108, 0, -12), "LegF2": (-96, 0, 12), "LegB1": (92, 0, -8),
                                "LegB2": (100, 0, 8), "Tail": (-45, 0, 0), "Head": (-14, 0, 32)})


def world_of(loc, rot=0.0, pitch=0.0, roll=0.0, scale=1.0):
    """Place at loc, turned rot degrees about Z (0 faces the camera at -Y), nose up by pitch, rolled by roll."""
    return (Matrix.Translation(Vector(loc)) @ Euler((0, 0, math.radians(rot))).to_matrix().to_4x4()
            @ Euler((math.radians(-pitch), math.radians(roll), 0)).to_matrix().to_4x4() @ Matrix.Scale(scale, 4))


def open_mouth(head_copy, spec, body):
    """An open, excited mouth over the W mouth, riding the posed head copy: dark inside, a pink tongue."""
    h = cats.dims(spec, body)["head"]
    k_head = h["k"]
    fy, fz = h["fy"], h["fz"]
    surf = fy
    c = cats.look(spec)
    if c.get("muzzle") and c["muzzle"] != c["fur"]:
        surf = fy - 0.03
    elif spec["pattern"] == "points":
        surf = fy - 0.02
    nz = fz - 0.145 * k_head
    neck = Vector(cats.dims(spec, body)["neck"])
    b = common.Builder()
    y = surf - 0.03
    b.box((0, y, nz - 0.07 * k_head), (0.3 * k_head, 0.035, 0.13 * k_head), "fur_black", bevel=False)
    b.box((0, y, nz - 0.16 * k_head), (0.22 * k_head, 0.035, 0.08 * k_head), "fur_black", bevel=False)
    b.box((0, y - 0.006, nz - 0.175 * k_head), (0.15 * k_head, 0.035, 0.065 * k_head), "nose_pink", bevel=False)
    ob = b.finalize("_s_mouth", MAT)
    k = cats.scale_of(spec, body)
    if k != 1.0:
        scale_mesh(ob, k)
    bpy.context.view_layer.update()
    ob.matrix_world = head_copy.matrix_world
    PLACED.append(ob)
    return ob


def leaping(name, loc, rot=0.0, pitch=22.0, roll=0.0, scale=1.0, mouth=True, pose=LEAP):
    """A walking cat in the leap pose, nose up, with the open mouth."""
    spec = cats.ROSTER[cats.parse("CatCafe_Cat_" + name)[0]]
    objs = get("Cat_" + name)
    out = poses.cat_pose_copies(objs, pose, spec, "walk", world=world_of(loc, rot, pitch, roll, scale), prefix="_s_")
    PLACED.extend(out)
    bpy.context.view_layer.update()
    if mouth:
        head = next(o for o in out if o.name.split(".")[0].endswith("_Head"))
        out.append(open_mouth(head, spec, "walk"))
    return out


def mask_render(name, keep):
    hidden = []
    for ob in bpy.data.objects:
        if ob.type == "MESH" and not ob.hide_render and ob not in keep:
            ob.hide_render = True
            hidden.append(ob)
    path = render(name, RES, transparent=True, samples=4)
    for ob in hidden:
        ob.hide_render = False
    return path


def points(path, named):
    """Image positions (0..1 from the top left) of named world points."""
    sc = bpy.context.scene
    out = {}
    for key, p in named.items():
        v = world_to_camera_view(sc, sc.camera, Vector(p))
        out[key] = [v.x, 1 - v.y]
    with open(path, "w") as fh:
        json.dump(out, fh, indent=1)


def centre(objs, suffix=None):
    lo, hi = wbounds(objs, suffix)
    return (lo + hi) / 2, lo, hi


NET_GAP = 0.22


def clearance(a_objs, b_objs):
    """Smallest distance between the surfaces of two groups (each side's vertices to the other side's faces)."""
    from mathutils.bvhtree import BVHTree

    def tree(objs):
        verts, polys = [], []
        for o in objs:
            m = o.matrix_world
            base = len(verts)
            verts.extend(m @ v.co for v in o.data.vertices)
            polys.extend([base + i for i in p.vertices] for p in o.data.polygons)
        return verts, BVHTree.FromPolygons(verts, polys)

    va, ta = tree(a_objs)
    vb, tb = tree(b_objs)
    if ta.overlap(tb):
        return 0.0
    best = 1e9
    for v in va:
        hit = tb.find_nearest(v)
        if hit[0] is not None:
            best = min(best, hit[3])
    for v in vb:
        hit = ta.find_nearest(v)
        if hit[0] is not None:
            best = min(best, hit[3])
    return best


def shot_catch3():
    """Image 1, the core loop: a Mythical stray (Balloon) mid-leap, the Master net swooping down on it."""
    hero = leaping("Balloon", (-0.6, 0, 0), rot=-55, pitch=20, roll=-4)
    c, lo, hi = centre(hero)
    head_c, hlo, hhi = centre(hero, "_Head")
    bag = Vector((hi.x + 0.45, c.y + 0.9, hi.z + 0.35))
    d = Vector((-0.55, 0.3, -0.5)).normalized()
    balloons = [o for o in hero if o.name.split(".")[0].endswith("_Prop")]
    away = Vector((0.85, 0.0, 0.45)).normalized()          # up and right, off the balloons
    for step in range(30):                                # Derek 15:10: the balloons ran into the net
        net = aim_place("Item_Net_L4", bag - d * 4.6, bag, scale=0.9)
        gap = clearance(balloons, [o for o in net if "_Handle" not in o.name])
        print(f"catch3 net step {step}: gap {gap:.2f}")
        if gap >= NET_GAP:
            break
        for o in net:
            PLACED.remove(o)
            bpy.data.objects.remove(o, do_unlink=True)
        bag = bag + away * 0.05
    softboxes(2.0)
    lights_around((c.x, c.y, c.z), key=320, fill=150, rim=520, warm=(1.0, 0.95, 0.9), r=7)
    camera((0.75, -10.4, c.z + 0.75), (0.75, 0, c.z + 0.7), lens=50)
    render("catch3_16x9", RES, world=(0.8, 0.9, 1.0), world_strength=0.7)
    mask_render("catch3_mask_16x9", hero)
    points(os.path.join(OUT, "catch3_16x9.json"),
           {"head": head_c, "head_top": (head_c.x, head_c.y, hhi.z), "bag": bag, "cat_lo": lo, "cat_hi": hi})


_src2 = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "render_store2.py")).read()
exec("HUES = " + _src2.split("HUES = ")[1].split("def dress")[0])


def shot_rainbow3():
    """Image 2, the rarest coat: a rainbow Tabby mid-pounce toward the camera, mouth open."""
    pose = dict(LEAP, parts=dict(LEAP["parts"], Head=(-14, 0, -30)))
    hero = leaping("Tabby", (0.6, 0, 0), rot=52, pitch=20, roll=4, pose=pose)
    body = [o for o in hero if not o.name.startswith("_s_mouth")]
    head_c, hlo, hhi = centre(hero, "_Head")
    tail_c, tlo, thi = centre(hero, "_Tail")
    rainbow_coat(body, tuple(head_c + Vector((0, 0, 0.5))), tuple(tail_c), bands=1.0, glow=0.5)
    c, lo, hi = centre(hero)
    softboxes(4.0, (1.0, 0.95, 0.9))
    lights_around((c.x, c.y, c.z), key=320, fill=130, rim=480, warm=(1.0, 0.95, 0.9), r=7)
    camera((-0.75, -8.6, c.z + 0.55), (-0.75, 0, c.z + 0.5), lens=50)
    render("rainbow3_16x9", RES, world=(0.95, 0.92, 1.0), world_strength=0.5)
    mask_render("rainbow3_mask_16x9", hero)
    points(os.path.join(OUT, "rainbow3_16x9.json"),
           {"head": head_c, "head_top": (head_c.x, head_c.y, hhi.z), "cat_lo": lo, "cat_hi": hi})


def working(name, loc, role, rot=0.0, pitch=0.0, roll=0.0, scale=1.0, mouth=True):
    """A cat on body S in its role's work pose (the held thing rides the arm), with the open mouth."""
    spec = cats.ROSTER[name]
    objs = get(f"Cat_{name}_Work")
    out = poses.cat_pose_copies(objs, poses.CAT_POSES["work_" + role], spec, "work",
                                world=world_of(loc, rot, pitch, roll, scale), prefix="_s_")
    keep = []
    for o in out:                                       # only this role's held thing shows
        n = o.name.split(".")[0]
        if "_Held_" in n and not n.endswith("_Held_" + role.capitalize()):
            bpy.data.objects.remove(o, do_unlink=True)
        else:
            keep.append(o)
    PLACED.extend(keep)
    bpy.context.view_layer.update()
    if mouth:
        head = next(o for o in keep if o.name.split(".")[0].endswith("_Head"))
        keep.append(open_mouth(head, spec, "work"))
    return keep


def shot_earner3():
    """Image 3, the income: the Sewer's Mythical (Eclipse) hurrying an order on the waiter's tray, cash flying."""
    hero = working("Eclipse", (0.4, 0, 0), "waiter", rot=-24, pitch=-8, roll=6, scale=1.0)
    c, lo, hi = centre(hero)
    head_c, hlo, hhi = centre(hero, "_Head")
    for (dx, dz, r, s) in ((1.6, 1.1, 30, 0.7), (2.3, 2.4, -20, 0.55), (-1.9, 0.1, 15, 0.55)):
        place("Prop_TipPile", (c.x + dx, c.y - 0.6, c.z + dz - 1.0), r, s, tilt=(25, -15))
    softboxes(3.0)
    lights_around((c.x, c.y, c.z), key=320, fill=140, rim=500, warm=(1.0, 0.95, 0.9), r=7)
    camera((1.0, -9.0, c.z + 0.6), (1.0, 0, c.z + 0.55), lens=50)
    render("earner3_16x9", RES, world=(0.9, 0.95, 1.0), world_strength=0.6)
    mask_render("earner3_mask_16x9", hero)
    points(os.path.join(OUT, "earner3_16x9.json"),
           {"head": head_c, "head_top": (head_c.x, head_c.y, hhi.z), "cat_lo": lo, "cat_hi": hi})


FLY = dict(body="walk", parts={"LegF1": (-150, 0, -14), "LegF2": (-150, 0, 14), "LegB1": (100, 0, -10),
                               "LegB2": (100, 0, 10), "Tail": (-50, 0, 0), "Head": (-4, 0, -32)})


def shot_flyer3():
    """Image 4, the Cat Cannon: a Legendary cat flying out of frame, paws first (the cannon is composed in 2D)."""
    # Derek 15:11: the first flight pose (paws over the head, body folded) looked strange. Now the clean
    # superhero stretch: front paws reaching ahead, back legs streaming, side-on enough to show all four.
    pose = dict(LEAP, parts=dict(LEAP["parts"], LegF1=(-100, 0, -10), LegF2=(-88, 0, 10), Head=(-12, 0, -42)))
    hero = leaping("Blossom", (0, 0, 0), rot=82, pitch=24, roll=4, pose=pose)
    c, lo, hi = centre(hero)
    head_c, hlo, hhi = centre(hero, "_Head")
    softboxes(3.0)
    lights_around((c.x, c.y, c.z), key=340, fill=140, rim=520, warm=(1.0, 0.95, 0.9), r=7)
    camera((-0.9, -8.6, c.z - 0.3), (-0.9, 0, c.z - 0.1), lens=50)
    render("flyer3_16x9", RES, world=(0.85, 0.92, 1.0), world_strength=0.7)
    mask_render("flyer3_mask_16x9", hero)
    points(os.path.join(OUT, "flyer3_16x9.json"),
           {"head": head_c, "head_top": (head_c.x, head_c.y, hhi.z), "cat_lo": lo, "cat_hi": hi})


SHOTS3 = {"catch3": shot_catch3, "rainbow3": shot_rainbow3, "earner3": shot_earner3, "flyer3": shot_flyer3}
for s in (args or list(SHOTS3)):
    if s == "--preview":
        continue
    SHOTS3[s]()
    clear()
    for ob in list(bpy.data.objects):
        if ob.name.startswith("_s_"):
            bpy.data.objects.remove(ob, do_unlink=True)
