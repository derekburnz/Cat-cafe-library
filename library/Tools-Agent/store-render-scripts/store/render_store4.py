"""Store page renders, set 3 player versions (Derek 2026-11-02 15:12: trending games show a default Roblox-style
avatar doing the game's action). A blocky default-style player, posable at the shoulders, hips and neck, does the
verb: swinging the Master net at a Mythical stray, and blasting out of the Cat Cannon.

Run: ../.venv-bpy/bin/python render_store4.py [shot ...] [--samples N] [--preview]
"""

import os
import sys

_src3 = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "render_store3.py")).read()
exec(_src3.split("SHOTS3 = ")[0])

# Derek 16:30 (his reference picture): the real bacon hair default avatar. Pale grey skin, the plain smile face
# (two upright oval eyes and a thin smile), big swept reddish-brown hair in layered strands that flip out over the
# ears, a black jacket worn open over a blue tee with a dark print, dark trousers and light grey shoes.
# Front-page thumbnails that use it (Break and Steal an Egg, Steal a Brainrot, Fish It!, +1 Spider Arm, Fake an Egg,
# DONT SPLASH in the 11-02 thumbnail study) draw the hair a warm orange brown, the skin near white, white sneakers,
# and always give the face a big reaction (grin with teeth, shout, shock) rather than the plain smile.
SKIN, JACKET, TEE, PRINT, PANTS, SHOES, SOLE, INK = ("milk", "fur_black", "shirt_blue", "night_sky", "night_sky",
                                                     "offwhite", "fur_black", "fur_black")
HAIR, HAIR_LIGHT, HAIR_DARK = "fur_rust_red", "fur_ginger", "fur_russet"


def _hair():
    """The bacon hair over the head (head centre 0,0,0.65, 1.3 a side, front at -y): a big puffy crown, thick sides
    and back past the ears that flip out at the ends, and a heavy fringe swept from a part on the player's left
    across the forehead, in layered strands of three browns."""
    Y = "Y"
    out = [((0, 0.06, 1.45), (1.64, 1.62, 0.44), HAIR),                   # crown
           ((0.04, 0.12, 1.73), (1.42, 1.32, 0.16), HAIR),                # puff on top
           ((-0.22, -0.12, 1.84), (0.74, 0.66, 0.1), HAIR),
           ((0, 0.8, 0.8), (1.64, 0.32, 1.36), HAIR),                     # back, down to the neck
           ((0, 0.92, 0.17), (1.72, 0.24, 0.18), HAIR_DARK),              # flip at the back
           ((0.8, 0.2, 0.9), (0.3, 1.24, 1.16), HAIR), ((-0.8, 0.2, 0.9), (0.3, 1.24, 1.16), HAIR),
           ((0.98, 0.24, 0.36), (0.22, 1.04, 0.2), HAIR, (-0.6, Y)),      # flips over the ears
           ((-0.98, 0.24, 0.36), (0.22, 1.04, 0.2), HAIR, (0.6, Y)),
           # the fringe: thick strands swept down to the player's right, the part on their left
           ((-0.1, -0.77, 1.22), (1.46, 0.26, 0.42), HAIR, (-0.15, Y)),
           ((-0.44, -0.8, 1.02), (0.76, 0.22, 0.3), HAIR, (-0.4, Y)),
           ((-0.74, -0.76, 0.76), (0.3, 0.2, 0.42), HAIR, (-0.25, Y)),
           ((0.52, -0.78, 1.26), (0.42, 0.24, 0.36), HAIR_DARK, (-0.1, Y)),
           # strand lines
           ((0.0, -0.915, 1.16), (1.0, 0.03, 0.06), HAIR_DARK, (-0.18, Y)),
           ((-0.36, -0.915, 1.32), (0.7, 0.03, 0.05), HAIR_LIGHT, (-0.12, Y)),
           ((-0.44, -0.915, 1.02), (0.6, 0.03, 0.05), HAIR_DARK, (-0.4, Y)),
           ((0.34, -0.915, 1.06), (0.36, 0.03, 0.05), HAIR_LIGHT, (-0.2, Y))]
    for i, (y, w) in enumerate(((-0.5, 1.2), (-0.15, 1.4), (0.2, 1.4), (0.55, 1.3))):   # layered strands on top
        out.append(((0.05 * (-1) ** i, y, 1.82 + 0.02 * (i % 2)), (w, 0.1, 0.06),
                    HAIR_DARK if i % 2 else HAIR_LIGHT))
    for x in (-0.96, 0.96):                                                # strand lines down the sides
        out.append(((x, -0.05, 0.98), (0.03, 0.06, 0.86), HAIR_DARK))
        out.append(((x, 0.4, 0.92), (0.03, 0.06, 0.78), HAIR_LIGHT))
    return out

# joints in the player's own frame: feet at z 0, facing -Y, 5 tall
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "robloxav"))
import r6  # noqa: E402

JOINTS = {"Torso": (0, 0, 2.0), "Head": (0, 0, 4.0), "ArmR": (-1.5, 0, 3.8), "ArmL": (1.5, 0, 3.8),
          "LegR": (-0.5, 0, 2.0), "LegL": (0.5, 0, 2.0)}


def _part(name, boxes):
    b = common.Builder()
    for box in boxes:
        c, sz, sw = box[:3]
        b.box(c, sz, sw, rot=box[3] if len(box) > 3 else None)
    return b.finalize(name, MAT)


def _face(mouth):
    """The face on the head's front (head centre at 0,0,0.65; front at y -0.66). "grin": the thumbnail bacon's big
    reaction, upright eyes with a shine and a wide open grin with top teeth and tongue; "smile": the plain smile."""
    y = -0.665
    out = [((-0.22, y, 0.74), (0.13, 0.04, 0.3), INK), ((0.22, y, 0.74), (0.13, 0.04, 0.3), INK),
           ((-0.24, y - 0.01, 0.82), (0.05, 0.03, 0.07), "milk"), ((0.2, y - 0.01, 0.82), (0.05, 0.03, 0.07), "milk")]
    if mouth == "grin":
        out += [((0, y, 0.37), (0.6, 0.04, 0.2), INK), ((0, y, 0.25), (0.4, 0.04, 0.08), INK),
                ((-0.33, y, 0.47), (0.08, 0.04, 0.1), INK), ((0.33, y, 0.47), (0.08, 0.04, 0.1), INK),
                ((0, y - 0.01, 0.43), (0.5, 0.03, 0.07), "milk"),                  # top teeth
                ((0, y - 0.01, 0.28), (0.28, 0.03, 0.08), "nose_pink")]            # tongue
    else:
        out += [((0, y, 0.34), (0.32, 0.04, 0.06), INK), ((-0.2, y, 0.38), (0.1, 0.04, 0.06), INK),
                ((0.2, y, 0.38), (0.1, 0.04, 0.06), INK), ((-0.28, y, 0.44), (0.06, 0.04, 0.08), INK),
                ((0.28, y, 0.44), (0.06, 0.04, 0.08), INK)]
    return out


def avatar(world, pose, face="face_winning.png"):
    """The real Roblox R6 default avatar (robloxav/r6.py: Pal Hair, Blue and Black Motorcycle Shirt, Dark Green
    Jeans, a catalog face) at world (a 4x4), each part turned at its joint by pose[part] = (x, y, z) degrees."""
    built = r6.parts("_s_Player_", face=face)
    out = {}
    for name, objs in built.items():
        rx, ry, rz = pose.get(name, (0, 0, 0))
        R = Euler((math.radians(rx), math.radians(ry), math.radians(rz)), "XYZ").to_matrix().to_4x4()
        J = Matrix.Translation(Vector(JOINTS[name]))
        T = Matrix.Identity(4)
        if name != "Torso" and not name.startswith("Leg") and "Torso" in pose:   # arms and head ride the waist turn
            tx, ty, tz = pose["Torso"]
            T = (Matrix.Translation(Vector(JOINTS["Torso"]))
                 @ Euler((math.radians(tx), math.radians(ty), math.radians(tz)), "XYZ").to_matrix().to_4x4()
                 @ Matrix.Translation(-Vector(JOINTS["Torso"])))
        for ob in objs:
            ob.matrix_world = world @ T @ J @ R
            PLACED.append(ob)
        out[name] = objs[0]
        if name == "Head":
            out["Hair"] = objs[1]
    bpy.context.view_layer.update()
    return out


def hand(parts, name):
    """World position of a hand (the bottom of the arm)."""
    return parts[name].matrix_world @ Vector((0, 0, -1.85))


def basis(loc, head_dir, front_dir, scale=1.0):
    """A world matrix whose +Z (feet to head) runs along head_dir and whose front (-Y) faces front_dir."""
    z = Vector(head_dir).normalized()
    f = Vector(front_dir)
    f = (f - z * f.dot(z)).normalized()
    y = -f
    x = y.cross(z)
    M = Matrix((x, y, z)).transposed().to_4x4()
    return Matrix.Translation(Vector(loc)) @ M @ Matrix.Scale(scale, 4)


def roll_about(objs, origin, axis, deg):
    R = Matrix.Rotation(math.radians(deg), 4, Vector(axis).normalized())
    T = Matrix.Translation(Vector(origin)) @ R @ Matrix.Translation(-Vector(origin))
    for o in objs:
        o.matrix_world = T @ o.matrix_world
    bpy.context.view_layer.update()


def shot_catchp():
    """Player version of image 1: the player swoops the Master net down over a Mythical stray (Balloon) leaping in."""
    # the player on the left, turned toward the cat and the camera; the net in the right hand, held out like a
    # Roblox tool, the left fist up
    pose = {"Torso": (8, 0, 0), "Head": (-12, 0, -8), "ArmR": (-60, 0, 18), "ArmL": (-165, 0, -12),
            "LegR": (-26, 0, 0), "LegL": (22, 0, 0)}
    player = avatar(world_of((-2.6, 0.3, 0.0), rot=40, scale=0.62), pose)
    allp = list(player.values())
    H = hand(player, "ArmR")
    d = Vector((1.0, -0.12, -0.3)).normalized()
    net = aim_place("Item_Net_L4", H - d * 0.3, H + d, scale=0.6)
    roll_about(net, H, d, 180)                            # the bag's mouth faces down, over the stray
    blo, bhi = wbounds([o for o in net if o.name.split(".")[0].endswith("_Hoop")])
    mouth = (blo + bhi) / 2
    # the stray: build once to find its head, then again with the head under the hoop
    probe = leaping("Balloon", (0, 0, 0), rot=-55, pitch=20, roll=-4)
    hc0, _, hhi0 = centre(probe, "_Head")
    for o in probe:
        PLACED.remove(o)
        bpy.data.objects.remove(o, do_unlink=True)
    want = Vector((mouth.x + 0.15, mouth.y - 0.2, blo.z - 0.25 - (hhi0.z - hc0.z)))
    loc = want - hc0
    for step in range(30):
        cat = leaping("Balloon", tuple(loc), rot=-55, pitch=20, roll=-4)
        gap = clearance(cat, [o for o in net if "_Handle" not in o.name])
        if gap >= 0.38:
            break
        for o in cat:
            PLACED.remove(o)
            bpy.data.objects.remove(o, do_unlink=True)
        loc = loc + Vector((0.04, 0, -0.05))
    print("catchp net gap", round(gap, 2))
    c, lo, hi = centre(cat)
    head_c, hlo, hhi = centre(cat, "_Head")
    plo, phi = wbounds(allp)
    lo2 = Vector([min(lo[i], plo[i]) for i in range(3)])
    hi2 = Vector([max(hi[i], phi[i], bhi[i]) for i in range(3)])
    mid = (lo2 + hi2) / 2
    span = hi2 - lo2
    dist = max(span.x / 0.72, span.z / 0.405) * 1.22         # 50 mm lens on a 36 mm sensor, a margin round it
    softboxes(3.0)
    lights_around((mid.x, mid.y, mid.z), key=320, fill=150, rim=520, warm=(1.0, 0.95, 0.9), r=8)
    camera((mid.x - 0.3, mid.y - dist, mid.z + 0.2), (mid.x - 0.3, mid.y, mid.z), lens=50)
    render("catchp_16x9", RES, world=(0.8, 0.9, 1.0), world_strength=0.7)
    mask_render("catchp_mask_16x9", cat + allp)
    ph_c = (player["Head"].matrix_world @ Vector((0, 0, 0.5)))
    points(os.path.join(OUT, "catchp_16x9.json"),
           {"head": head_c, "head_top": (head_c.x, head_c.y, hhi.z), "cat_lo": lo, "cat_hi": hi,
            "player_head": ph_c, "player_lo": plo, "player_hi": phi})


def shot_flyerp():
    """Player version of image 4: the player blasting out of the Cat Cannon, fists first, mouth wide open."""
    F = Vector((0.6, -0.12, 1.0))                         # flying up and to the right, a touch toward us
    W = basis((0, 0, 0), F, (-0.25, -1.0, -0.1))
    pose = {"Head": (-8, 0, 0), "ArmR": (-178, 0, 10), "ArmL": (-125, 0, -14),
            "LegR": (-10, 0, -8), "LegL": (24, 0, 8)}
    player = avatar(W @ Matrix.Scale(0.66, 4) @ Matrix.Translation(Vector((0, 0, -2.5))), pose, face="face_laughing.png")
    allp = list(player.values())
    lo, hi = wbounds(allp)
    c = (lo + hi) / 2
    head_c = player["Head"].matrix_world @ Vector((0, 0, 0.5))
    softboxes(3.0)
    lights_around((c.x, c.y, c.z), key=340, fill=150, rim=520, warm=(1.0, 0.95, 0.9), r=8)
    camera((c.x - 1.7, -13.5, c.z - 0.5), (c.x - 1.7, 0, c.z - 0.25), lens=50)
    render("flyerp_16x9", RES, world=(0.85, 0.92, 1.0), world_strength=0.7)
    mask_render("flyerp_mask_16x9", allp)
    points(os.path.join(OUT, "flyerp_16x9.json"),
           {"head": head_c, "head_top": head_c, "cat_lo": lo, "cat_hi": hi})


SHOTS4 = {"catchp": shot_catchp, "flyerp": shot_flyerp}
for s in (args or list(SHOTS4)):
    if s == "--preview":
        continue
    SHOTS4[s]()
    clear()
    for ob in list(bpy.data.objects):
        if ob.name.startswith("_s_"):
            bpy.data.objects.remove(ob, do_unlink=True)
