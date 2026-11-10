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


