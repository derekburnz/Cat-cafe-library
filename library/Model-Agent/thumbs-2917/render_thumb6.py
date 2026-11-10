"""#2917 thumbnail 6, CATCH IT!: a blocky default-style player swings the net at a big Mythical mid-leap.
Built on render_store4.py (Tools-Agent's store chain); the player is drawn from the home-made R6-proportion boxes in
render_store4 (_hair, _face) instead of downloaded catalog files.

Run: /home/user/.venv-bpy/bin/python render_thumb6.py [--preview] [--samples N]
"""

import os
import sys

_src4 = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "render_store4.py")).read()
exec(_src4.split("SHOTS4 = ")[0])

ENV = os.environ.get
CAT = ENV("T6_CAT", "Neon")
CAT_ROT = float(ENV("T6_CAT_ROT", "-52"))
CAT_PITCH = float(ENV("T6_CAT_PITCH", "18"))
CAT_RATIO = float(ENV("T6_RATIO", "1.4"))          # cat height over player height in the picture
PL_X = float(ENV("T6_PL_X", "-5.2"))
PL_ROT = float(ENV("T6_PL_ROT", "35"))
CAT_X = float(ENV("T6_CAT_X", "12"))
CAT_Z = float(ENV("T6_CAT_Z", "1.2"))
NET_SCALE = float(ENV("T6_NET", "1.2"))
CAM_DX = float(ENV("T6_CAM_DX", "0.0"))
CAM_DZ = float(ENV("T6_CAM_DZ", "-0.45"))
PLAYER_FRAC = float(ENV("T6_PLAYER_FRAC", "0.5"))
NET_DIR = tuple(float(v) for v in ENV("T6_NET_DIR", "1,0,0.15").split(","))
GAP = float(ENV("T6_GAP", "0.25"))
AIM_DX = float(ENV("T6_AIM_DX", "0.4"))
AIM_DY = float(ENV("T6_AIM_DY", "-1.0"))
AIM_FZ = float(ENV("T6_AIM_FZ", "0.45"))
NET_ROLL = float(ENV("T6_NET_ROLL", "90"))
ARM_UP = float(ENV("T6_ARM_UP", "100"))
ARM_OUT = float(ENV("T6_ARM_OUT", "20"))


def player_home(world, pose, mouth="grin"):
    """A blocky default-style player in R6 proportions (feet at z 0, 5 tall, facing -Y): near-white skin, a black
    jacket open over a blue tee, dark trousers, white sneakers, swept brown hair and a big grin."""
    shapes = {
        "Torso": [((0, 0, 1.0), (2.0, 1.0, 2.0), JACKET),
                  ((0, -0.505, 1.05), (0.9, 0.02, 1.9), TEE),
                  ((0, -0.52, 1.25), (0.5, 0.02, 0.4), PRINT)],
        "ArmR": [((0, 0, -0.65), (1.0, 1.0, 1.7), JACKET), ((0, 0, -1.65), (0.98, 0.98, 0.3), SKIN)],
        "ArmL": [((0, 0, -0.65), (1.0, 1.0, 1.7), JACKET), ((0, 0, -1.65), (0.98, 0.98, 0.3), SKIN)],
        "LegR": [((0, 0, -0.85), (1.0, 1.0, 1.7), PANTS), ((0, -0.04, -1.85), (1.0, 1.08, 0.3), SHOES)],
        "LegL": [((0, 0, -0.85), (1.0, 1.0, 1.7), PANTS), ((0, -0.04, -1.85), (1.0, 1.08, 0.3), SHOES)],
        "Head": [((0, 0, 0.65), (1.3, 1.3, 1.3), SKIN)] + _hair() + _face(mouth),
    }
    out = {}
    for name, boxes in shapes.items():
        ob = _part("_s_Player_" + name, boxes)
        rx, ry, rz = pose.get(name, (0, 0, 0))
        R = Euler((math.radians(rx), math.radians(ry), math.radians(rz)), "XYZ").to_matrix().to_4x4()
        J = Matrix.Translation(Vector(JOINTS[name]))
        T = Matrix.Identity(4)
        if name != "Torso" and not name.startswith("Leg") and "Torso" in pose:
            tx, ty, tz = pose["Torso"]
            T = (Matrix.Translation(Vector(JOINTS["Torso"]))
                 @ Euler((math.radians(tx), math.radians(ty), math.radians(tz)), "XYZ").to_matrix().to_4x4()
                 @ Matrix.Translation(-Vector(JOINTS["Torso"])))
        ob.matrix_world = world @ T @ J @ R
        PLACED.append(ob)
        out[name] = ob
    bpy.context.view_layer.update()
    return out


def drop(objs):
    for o in objs:
        PLACED.remove(o)
        bpy.data.objects.remove(o, do_unlink=True)


def shot_catchit():
    # the player, left, in a lunge toward the cat, the net arm swung up and out at it, the other fist pumped
    pose = {"Torso": (6, 0, 0), "Head": (-10, 0, 10), "ArmL": (-ARM_UP, 0, -ARM_OUT), "ArmR": (-12, 0, 12),
            "LegR": (-24, 0, 0), "LegL": (26, 0, 0)}
    player = player_home(world_of((PL_X, 0.0, 0.0), rot=PL_ROT, scale=1.0), pose)
    allp = list(player.values())
    plo, phi = wbounds(allp)
    p_h = phi.z - plo.z
    # the cat: measure once at scale 1, then size it so its height is CAT_RATIO of the player's
    probe = leaping(CAT, (0, 0, 0), rot=CAT_ROT, pitch=CAT_PITCH, roll=-4, mouth=False)
    lo0, hi0 = wbounds(probe)
    drop(probe)
    k = CAT_RATIO * p_h / (hi0.z - lo0.z)
    cat = leaping(CAT, (0, 0, 0), rot=CAT_ROT, pitch=CAT_PITCH, roll=-4, scale=k, mouth=False)
    lo1, hi1 = wbounds(cat)
    drop(cat)
    # the net first, swung out level toward the cat, its hoop facing the camera
    H = hand(player, "ArmL")
    d = Vector(NET_DIR).normalized()
    net = aim_place("Item_Net_L4", H - d * 0.3 * NET_SCALE, H + d, scale=NET_SCALE)
    roll_about(net, H, d, NET_ROLL)
    # then the cat, slid in from the right until it is GAP from the net (leaping into it)
    x = CAT_X
    while True:
        loc = Vector((x - (lo1.x + hi1.x) / 2, 0.6, CAT_Z - lo1.z))
        cat = leaping(CAT, tuple(loc), rot=CAT_ROT, pitch=CAT_PITCH, roll=-4, scale=k, mouth=False)
        gap = clearance(cat, net)
        if gap <= GAP or x < -2:
            break
        drop(cat)
        x -= 0.1
    c, lo, hi = centre(cat)
    head_c, hlo, hhi = centre(cat, "_Head")
    print("thumb6 k", round(k, 2), "player h", round(p_h, 2), "cat h", round(hi.z - lo.z, 2), "net gap", round(gap, 2))
    nlo, nhi = wbounds(net)
    lo2 = Vector([min(lo[i], plo[i], nlo[i]) for i in range(3)])
    hi2 = Vector([max(hi[i], phi[i], nhi[i]) for i in range(3)])
    mid = (lo2 + hi2) / 2
    dist = p_h / (PLAYER_FRAC * 0.405)                  # 50 mm lens on a 36 x 20.25 mm sensor
    softboxes(3.0)
    lights_around((mid.x, mid.y, mid.z), key=320, fill=150, rim=520, warm=(1.0, 0.95, 0.9), r=9)
    cz = mid.z + CAM_DZ
    camera((mid.x + CAM_DX, mid.y - dist, cz), (mid.x + CAM_DX, mid.y, cz), lens=50)
    render("thumb6_16x9", RES, world=(0.8, 0.9, 1.0), world_strength=0.7)
    mask_render("thumb6_mask_16x9", cat + allp)
    ph_c = player["Head"].matrix_world @ Vector((0, 0, 0.65))
    points(os.path.join(OUT, "thumb6_16x9.json"),
           {"head": head_c, "head_top": (head_c.x, head_c.y, hhi.z), "cat_lo": lo, "cat_hi": hi,
            "player_head": ph_c, "player_lo": plo, "player_hi": phi,
            "cat_box_lo": lo, "cat_box_hi": hi})


shot_catchit()
