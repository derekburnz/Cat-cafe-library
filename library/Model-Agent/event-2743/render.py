"""#2743 Event card: the R6 avatar in the Desert wearing the Backpack, a cat's head out of the top, seen from behind.
Run: /home/user/.venv-bpy/bin/python render.py <out.png> [res_x] [samples]   (env knobs below)"""
import json
import math
import os
import sys
import tempfile

HERE = "/home/user/Cat-Cafe/assets/cat-cafe/blender"
RBX = "/home/user/Cat-Cafe/assets/cat-cafe/rbx"
AV = "/tmp/claude-0/-home-user/222b7bc1-d218-5ad1-8308-8622d7b16e8e/scratchpad/av"
sys.path.insert(0, HERE)
sys.path.insert(0, AV)
import bpy  # noqa
from mathutils import Euler, Matrix, Vector  # noqa
import common  # noqa
import rbx_preview  # noqa
import r6  # noqa

args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
OUT = os.path.abspath(args[0])
RESX = int(args[1]) if len(args) > 1 else 960
SAMPLES = int(args[2]) if len(args) > 2 else 24


def env(name, default):
    return [float(v) for v in os.environ.get(name, default).split(",")]


CAT = os.environ.get("CAT", "CatCafe_Cat_Pharaoh_Sit")
SPOT = env("SPOT", "6,170")              # Roblox x, z of the player's feet
YAW = env("YAW", "200")[0]               # player's facing, degrees about Z in Blender (180 faces +Y, the pyramid)
CAM = env("CAM", "-2.5,-7.5,4.6")        # camera, relative to the player's feet, in Blender (before yaw)
LOOK = env("LOOK", "0.2,0.6,3.6")
LENS = env("LENS", "40")[0]
FSTOP = env("FSTOP", "2.2")[0]
FLAP = env("FLAP", "-125")[0]
CATK = env("CATK", "0.95")[0]            # cat scale in the pack
CATUP = env("CATUP", "0.0")[0]
HEADTURN = env("HEADTURN", "-35")[0]
BODYYAW = env("BODYYAW", "0")[0]
ARML = env("ARML", "0,0,0")
ARMR = env("ARMR", "0,0,0")
CT4 = common.TO_ROBLOX.transposed().to_4x4()

common.reset_scene()


def build_json(tree, name):
    fd, path = tempfile.mkstemp(suffix=".model.json")
    with os.fdopen(fd, "w") as f:
        json.dump(tree, f)
    objs = rbx_preview.build(path, name)
    os.remove(path)
    return objs


def split(tree, child_name):
    """(tree without the named child Model, that child as its own tree)."""
    kept, cut = [], None
    for c in tree.get("children", []):
        if c.get("name") == child_name:
            cut = c
        else:
            kept.append(c)
    return dict(tree, children=kept), (dict(cut, className="Model") if cut else None)


def rbx_xform(objs, M):
    """Apply a Roblox-space 4x4 to objects already placed in Blender."""
    B = CT4 @ M @ CT4
    for ob in objs:
        ob.matrix_world = B @ ob.matrix_world


def bounds(objs):
    lo = Vector((1e9, 1e9, 1e9))
    hi = -lo
    for ob in objs:
        for c in ob.bound_box:
            w = ob.matrix_world @ Vector(c)
            lo = Vector(map(min, lo, w))
            hi = Vector(map(max, hi, w))
    return lo, hi


# --- the Desert ---
for m in ("CatCafe_Desert_Set", "CatCafe_Camp_Desert", "CatCafe_Desert_Backdrop"):
    p = os.path.join(RBX, m + ".model.json")
    if os.path.exists(p):
        rbx_preview.build(p, "Set")
for ob in list(bpy.data.objects):
    if ob.type == "MESH" and ob.data.materials and ob.data.materials[0]:
        bs = ob.data.materials[0].node_tree.nodes.get("Principled BSDF")
        if bs is not None and bs.inputs["Alpha"].default_value < 0.01:
            ob.hide_render = True
common._ensure_floor("fur_oat", 1400)
fl = bpy.data.objects.get("_PreviewFloor")
if fl:
    fl.location.z = -0.3
bpy.context.view_layer.update()

# ground under the spot
feet_xy = Vector((-SPOT[0], SPOT[1], 0))
dg = bpy.context.evaluated_depsgraph_get()
hit, loc, *_ = bpy.context.scene.ray_cast(dg, feet_xy + Vector((0, 0, 60)), Vector((0, 0, -1)))
ground = loc.z if hit else 0.0
print("ground", ground)
W = Matrix.Translation(Vector((feet_xy.x, feet_xy.y, ground))) @ Matrix.Rotation(math.radians(YAW - 180), 4, "Z")

# --- the avatar (faces -Y in its own frame; rotate 180 so it faces +Y, then YAW-180 more) ---
JOINTS = {"Torso": (0, 0, 2.0), "Head": (0, 0, 4.0), "ArmR": (-1.5, 0, 3.8), "ArmL": (1.5, 0, 3.8),
          "LegR": (-0.5, 0, 2.0), "LegL": (0.5, 0, 2.0)}
POSE = {"Head": (0, 0, HEADTURN), "ArmR": tuple(ARMR), "ArmL": tuple(ARML), "LegR": (8, 0, 0), "LegL": (-8, 0, 0)}
P0 = W @ Matrix.Rotation(math.pi + math.radians(BODYYAW), 4, "Z")
built = r6.parts("_Player_", face="face_winning.png")
player = []
for name, objs in built.items():
    rx, ry, rz = POSE.get(name, (0, 0, 0))
    R = Euler((math.radians(rx), math.radians(ry), math.radians(rz)), "XYZ").to_matrix().to_4x4()
    for ob in objs:
        ob.matrix_world = P0 @ Matrix.Translation(Vector(JOINTS[name])) @ R
        player.append(ob)

# --- the Backpack: Roblox frame, pivot at the middle of its back, front -Z. Worn turned 180 about Y. ---
pack_tree = json.load(open(os.path.join(RBX, "CatCafe_Item_Backpack.model.json")))
body_tree, flap_tree = split(pack_tree, "CatCafe_Item_Backpack_Flap")
pack = build_json(body_tree, "Pack")
flap = build_json(flap_tree, "Flap")
hinge = Vector((0.0, 0.68, -0.06))
rbx_xform(flap, Matrix.Translation(hinge) @ Matrix.Rotation(math.radians(FLAP), 4, "X") @ Matrix.Translation(-hinge))

# --- the cat, facing -Z like the pack's face, its head out of the top ---
cat_tree = json.load(open(os.path.join(RBX, CAT + ".model.json")))
kept = []
for c in cat_tree["children"]:
    n = c.get("name", "")
    if n.endswith("_Tail") or "_Leg" in n or (n.endswith("_Body") and os.environ.get("NOBODY")):
        continue
    kept.append(c)
cat_tree = dict(cat_tree, children=kept)
cat = build_json(cat_tree, "Cat")
head_objs = []
head_tree = [c for c in kept if c.get("name", "").endswith("_Head")][0]
# head bounds: build a throwaway to measure
tmp = build_json(dict(head_tree, className="Model"), "HeadProbe")
hlo, hhi = bounds(tmp)
for ob in tmp:
    bpy.data.objects.remove(ob, do_unlink=True)
# in Blender coords now (CT applied): Roblox Y is Blender Z. Put the head's chin at the pack's top.
clo, chi = bounds(cat)
cx, cy = (clo.x + chi.x) / 2, (clo.y + chi.y) / 2
plo, phi = bounds(pack)
pack_top = phi.z
pack_mid_y = (plo.y + phi.y) / 2
chin = hlo.z
S = Matrix.Translation(Vector((0, pack_mid_y, pack_top - 0.12 + CATUP))) @ Matrix.Scale(CATK, 4) @ \
    Matrix.Translation(Vector((-cx, -cy, -chin)))
for ob in cat:
    ob.matrix_world = S @ ob.matrix_world

# two front paws over the rim, in the coat's colour
PAWX = env("PAWX", "0.26")[0]
if PAWX > 0:
    fur = cat[0].data.materials[0]
    for sx in (-1, 1):
        me = bpy.data.meshes.new("Paw")
        import bmesh
        bm = bmesh.new()
        bmesh.ops.create_cube(bm, size=1.0, matrix=Matrix.Diagonal((0.26 * CATK, 0.34 * CATK, 0.2 * CATK, 1)))
        bm.to_mesh(me)
        bm.free()
        me.materials.append(fur)
        ob = bpy.data.objects.new("Paw", me)
        bpy.context.scene.collection.objects.link(ob)
        ob.matrix_world = Matrix.Translation((sx * PAWX * CATK, plo.y + env("PAWY", "-0.08")[0], pack_top + env("PAWZ", "0.06")[0]))
        cat.append(ob)

# turn pack + cat 180 about Roblox Y (Blender Z), then onto the avatar's back: its back is +Y in the avatar frame
gear = pack + flap + cat
T = Matrix.Rotation(math.pi, 4, "Z")
for ob in gear:
    ob.matrix_world = T @ ob.matrix_world
glo, ghi = bounds(pack)
# pack strap side (now its min y) against the torso back (y 0.5); its middle at torso height 3.15
off = Vector((0, 0.5 - glo.y + 0.02, 3.15 - (glo.z + ghi.z) / 2 + 0.0))
for ob in gear:
    ob.matrix_world = P0 @ Matrix.Translation(off) @ ob.matrix_world

# --- light, sky, camera ---
sc = bpy.context.scene
for ob in list(bpy.data.objects):
    if ob.type == "LIGHT":
        bpy.data.objects.remove(ob, do_unlink=True)
sun = bpy.data.objects.new("_Sun", bpy.data.lights.new("_Sun", "SUN"))
sun.data.energy = 4.2
sun.data.color = (1.0, 0.94, 0.84)
sun.data.angle = math.radians(3)
sun.rotation_euler = Euler((math.radians(50), 0, math.radians(YAW + 150)), "XYZ")
sc.collection.objects.link(sun)
world = bpy.data.worlds.new("Sky") if sc.world is None else sc.world
sc.world = world
world.use_nodes = True
nt = world.node_tree
nt.nodes.clear()
out = nt.nodes.new("ShaderNodeOutputWorld")
bg = nt.nodes.new("ShaderNodeBackground")
grad = nt.nodes.new("ShaderNodeTexGradient")
geo = nt.nodes.new("ShaderNodeTexCoord")
sep = nt.nodes.new("ShaderNodeSeparateXYZ")
ramp = nt.nodes.new("ShaderNodeValToRGB")
nt.links.new(geo.outputs["Generated"], sep.inputs[0])
nt.links.new(sep.outputs["Z"], ramp.inputs["Fac"])
ramp.color_ramp.elements[0].position = env("SKY0", "0.0")[0]
ramp.color_ramp.elements[0].color = (1.0, 0.82, 0.6, 1)
ramp.color_ramp.elements[1].position = env("SKY1", "0.22")[0]
ramp.color_ramp.elements[1].color = (0.16, 0.45, 0.95, 1)
nt.links.new(ramp.outputs["Color"], bg.inputs["Color"])
bg.inputs["Strength"].default_value = 1.0
nt.links.new(bg.outputs[0], out.inputs[0])

cam = bpy.data.objects.new("_Cam", bpy.data.cameras.new("_Cam"))
sc.collection.objects.link(cam)
sc.camera = cam
cam.data.lens = LENS
cam.data.clip_end = 3000
Wc = Matrix.Translation(Vector((feet_xy.x, feet_xy.y, ground))) @ Matrix.Rotation(math.radians(YAW - 180), 4, "Z")
e = Wc @ Vector(CAM)
t = Wc @ Vector(LOOK)
cam.location = e
cam.rotation_euler = (t - e).to_track_quat("-Z", "Y").to_euler()
cam.data.dof.use_dof = FSTOP > 0
cam.data.dof.focus_distance = (t - e).length
cam.data.dof.aperture_fstop = FSTOP

sc.render.engine = "CYCLES"
sc.cycles.device = "CPU"
sc.cycles.samples = SAMPLES
sc.cycles.use_denoising = True
sc.render.resolution_x, sc.render.resolution_y = RESX, RESX * 9 // 16
sc.render.resolution_percentage = 100
sc.view_settings.view_transform = "Standard"
sc.view_settings.look = "None"
sc.render.filepath = OUT
if not os.environ.get("NORENDER"): bpy.ops.render.render(write_still=True)
print("wrote", OUT)
for ob in bpy.data.objects:
    if ob.name.startswith("Paw"):
        print("PAW", ob.name, tuple(round(v, 2) for v in ob.matrix_world.translation), ob.hide_render, len(ob.data.vertices))
print("PACK", bounds(pack))
