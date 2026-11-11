"""Ad renders 2026-11-10 (Animation-Engineer for Monetization-Agent's slots 7 to 10).

  carry   CARRY 2 CATS rework: the bacon player running through the Park, the lilac cat-ear Backpack on his back with
          two cats (Void and Blossom) poking their heads out of the top, him looking back over his shoulder
  legend  LEGENDARY!: catch5's Park catch with the Void ninja cat (Legendary) leaping out of the net
  jade    +$54,675/S: earn5's busy cafe with the Ruins Mythical (Jade Guardian) serving in front
  secret  SECRET CAT?: the Ruins Legendary (Golem) mid-leap, film and mask only; compose blacks it out

Run: /home/user/.venv-bpy/bin/python ads1110.py [shot ...] [--preview] [--samples N] [key=value ...]
"""

import os
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
_src5 = open(os.path.join(_HERE, "render_store5.py")).read()
_head5, _tail5 = _src5.split("SHOTS5 = ")
exec(_head5)


def _variant(fn_name, new_name, swaps):
    src = "def " + fn_name + _src5.split("def " + fn_name)[1].split("\ndef ")[0]
    src = src.replace("def " + fn_name, "def " + new_name, 1)
    for a, b in swaps:
        src = src.replace(a, b)
    exec(src, globals())


_variant("shot_catch5", "shot_legend", [('"Balloon"', '"Void"'), ('"catch5', '"legend'),
                                         ('"catch5 ', '"legend ')])
_variant("shot_earn5", "shot_jade", [('"Eclipse"', '"JadeGuardian"'), ('"earn5', '"jade'),
                                     ("rot=EARN_CROT, pitch=-4, roll=3, scale=1.3", "rot=EARN_CROT, pitch=-4, roll=3, scale=JADE_S")])
JADE_S = 1.3

KV = {}
for a in sys.argv[1:]:
    if "=" in a and not a.startswith("--"):
        k, v = a.split("=", 1)
        KV[k] = tuple(float(x) for x in v.split(",")) if "," in v else float(v)


def kv(name, default):
    return KV.get(name, default)


CATCH_CS = kv("ccs", CATCH_CS)
JADE_S = kv("js", JADE_S)
SECRET_CAT = os.environ.get("SECRET_CAT", "Gargoyle")


def _drop(objs, keep):
    out = []
    for o in objs:
        if keep(o):
            out.append(o)
        else:
            if o in PLACED:
                PLACED.remove(o)
            bpy.data.objects.remove(o, do_unlink=True)
    return out


def _shift(objs, d):
    for o in objs:
        o.matrix_world = Matrix.Translation(Vector(d)) @ o.matrix_world
    bpy.context.view_layer.update()


def shot_carry():
    """The bacon player jogging away down the Park path, the Backpack on his back, Void and Blossom poking out."""
    AV = kv("av", 1.0)
    prot = kv("prot", 200.0)                    # the player's facing: 180 runs straight away from the camera
    pose = {"Torso": (6, 0, 0), "Head": (-6, 0, kv("headturn", -38.0)),
            "ArmR": (kv("armr", 38.0), 0, 8), "ArmL": (kv("arml", -42.0), 0, -8),
            "LegR": (-30, 0, 0), "LegL": (26, 0, 0)}
    W = world_of((0, 0, 0), rot=prot, scale=AV)
    player = avatar(W, pose, face="face_winning.png")
    allp = list(player.values())
    # the pack: placed facing -Y, then turned with the player so its front looks backward, flap left off (open)
    PS = kv("ps", 1.55)
    pack = place("Item_Backpack", (0, 0, 0), 0, PS)
    pack = _drop(pack, lambda o: "_Flap" not in o.name)
    lo, hi = wbounds(pack)
    # in the player's own frame (facing -Y): straps against the back of the torso (y 0.5), its middle at chest height
    want = Vector((0, 0.5 + (hi.y - lo.y) / 2 + 0.02, kv("packz", 3.15)))
    mid = (lo + hi) / 2
    R180 = Matrix.Rotation(math.pi, 4, "Z")
    for o in pack:
        o.matrix_world = W @ Matrix.Translation(want) @ R180 @ Matrix.Translation(-mid) @ o.matrix_world
    bpy.context.view_layer.update()
    plo, phi = wbounds(pack)
    rim_z = phi.z
    # two cats sitting up in the pack, heads out of the top, looking back at the camera (the pack's front)
    cats_out = []
    for name, dx, dy, dz, turn, tilt in (("Void", kv("vx", -0.32), kv("vy", 0.0), kv("vz", 0.0), kv("vturn", 168.0), 8),
                                         ("Blossom", kv("bx", 0.36), kv("by", 0.0), kv("bz", 0.0), kv("bturn", 196.0), -8)):
        probe = leaping(name, (0, 0, 0), rot=0, pitch=0, roll=0, scale=kv("cs", 0.95), mouth=False,
                        pose=dict(body="walk", parts={"Head": (kv("hp", -8.0), 0, 0)}))
        hc, hlo, hhi = centre(probe, "_Head")
        print("CATPARTS", name, sorted(o.name for o in probe))
        heads = [o for o in probe if o.name.split(".")[0].endswith(("_Head", "_EarL", "_EarR"))]
        keep = set(heads) | {o for o in probe if "_Head" in o.name or "Ear" in o.name or "Eye" in o.name
                             or "_Prop" in o.name or "_Hat" in o.name}
        probe = _drop(probe, lambda o: o in keep)
        # head centre to (dx, inside the pack, rim + half the head), in the player's frame, then turned to face back
        hc, hlo, hhi = centre(probe)
        local = Vector((dx, want.y + dy, rim_z / AV + (hhi.z - hlo.z) * kv("rise", 0.32) + dz))
        T = (W @ Matrix.Translation(local) @ Matrix.Rotation(math.radians(turn - prot), 4, "Z")
             @ Matrix.Rotation(math.radians(tilt), 4, "Y") @ Matrix.Translation(-hc))
        for o in probe:
            o.matrix_world = T @ o.matrix_world
        bpy.context.view_layer.update()
        cats_out += probe
    hero = allp + pack + cats_out
    lo, hi = wbounds(hero)
    floor = lo.z
    slab((0, 0, floor - 0.5), (400, 400, 1.0), "leaf_green")
    place("Park_SetF85", (kv("parkx", 0.0), kv("parky", -110.0), floor), kv("parkrot", 192.0))
    light("SUN", (0, 0, 60), 3.8, (1.0, 0.96, 0.88), size=3, rot=(42, 6, kv("sunrot", 150.0)))
    softboxes(1.6)
    c = (lo + hi) / 2
    lights_around((c.x, c.y, c.z), key=200, fill=110, rim=320, warm=(1.0, 0.95, 0.9), r=8)
    cam = c + Vector(kv("cam", (2.6, 7.8, 0.4)))
    camera(tuple(cam), tuple(c + Vector(kv("look", (0.4, 0.0, 0.6)))), lens=kv("lens", 30.0))
    render("carry_16x9", RES, world=(0.8, 0.9, 1.0), world_strength=0.8)
    mask_render("carry_mask_16x9", hero)
    points(os.path.join(OUT, "carry_16x9.json"), {"lo": lo, "hi": hi, "rim": (c.x, c.y, rim_z)})


def shot_secret():
    """The Golem (Ruins Legendary) leaping at the camera, on transparent film, for the silhouette."""
    hero = leaping(SECRET_CAT, (0, 0, 0), rot=kv("rot", -20.0), pitch=kv("pitch", 14.0), roll=4, scale=1.0)
    c, lo, hi = centre(hero)
    softboxes(4.0, (1.0, 0.95, 0.9))
    lights_around((c.x, c.y, c.z), key=320, fill=130, rim=480, warm=(1.0, 0.95, 0.9), r=7)
    camera((c.x, c.y - kv("dist", 7.4), c.z + 0.3), (c.x, c.y, c.z), lens=50)
    render("secret_16x9", RES, world=(0.95, 0.92, 1.0), world_strength=0.5)
    mask_render("secret_mask_16x9", hero)
    head_c, hlo, hhi = centre(hero, "_Head")
    points(os.path.join(OUT, "secret_16x9.json"), {"head": head_c, "cat_lo": lo, "cat_hi": hi})


SHOTS = {"carry": shot_carry, "legend": shot_legend, "jade": shot_jade, "secret": shot_secret}
for s in [a for a in args if a in SHOTS] or list(SHOTS):
    SHOTS[s]()
    clear()
    for ob in list(bpy.data.objects):
        if ob.name.startswith("_s_"):
            bpy.data.objects.remove(ob, do_unlink=True)
