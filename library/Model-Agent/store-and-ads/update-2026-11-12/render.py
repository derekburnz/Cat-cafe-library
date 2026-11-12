"""Update event picture (#3416): Sage Sorrel at the Mystic Pool at dusk, a Mythical leaping out of the glowing pool.
Run: /home/user/.venv-bpy/bin/python render.py <out.png> [res_x] [samples]   (EV_* environment values tune it)"""
import math
import os
import sys

HERE = "/home/user/Cat-Cafe/assets/cat-cafe/blender"
RBX = "/home/user/Cat-Cafe/assets/cat-cafe/rbx"
sys.path.insert(0, HERE)
import bpy  # noqa
import bmesh  # noqa
from mathutils import Euler, Matrix, Vector  # noqa
import common  # noqa
import rbx_preview  # noqa

args = sys.argv[1:]
OUT = os.path.abspath(args[0])
RESX = int(args[1]) if len(args) > 1 else 960
SAMPLES = int(args[2]) if len(args) > 2 else 16


def env(name, default):
    return [float(v) for v in os.environ.get(name, default).split(",")]


CT4 = common.TO_ROBLOX.transposed().to_4x4()
common.reset_scene()


def model(name, at=(0, 0, 0), yaw=0.0, scale=1.0, pitch=0.0, roll=0.0, skip=()):
    """A model from rbx/, placed in Blender: at (x, y, z), turned yaw about up, pitched nose up about its side."""
    objs = rbx_preview.build(os.path.join(RBX, name + ".model.json"), name)
    M = (Matrix.Translation(Vector(at)) @ Matrix.Rotation(math.radians(yaw), 4, "Z")
         @ Matrix.Rotation(math.radians(pitch), 4, "X") @ Matrix.Rotation(math.radians(roll), 4, "Y")
         @ Matrix.Scale(scale, 4))
    for ob in objs:
        ob.matrix_world = M @ ob.matrix_world
    return objs


def bounds(objs):
    lo = Vector((1e9, 1e9, 1e9))
    hi = -lo
    for ob in objs:
        for v in ob.data.vertices:
            w = ob.matrix_world @ v.co
            lo = Vector(map(min, lo, w))
            hi = Vector(map(max, hi, w))
    return lo, hi


def plane(name, size, z, rgb, rough=0.9):
    me = bpy.data.meshes.new(name)
    bm = bmesh.new()
    bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=size)
    bm.to_mesh(me)
    bm.free()
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*rgb, 1)
    b.inputs["Roughness"].default_value = rough
    me.materials.append(m)
    ob = bpy.data.objects.new(name, me)
    ob.location.z = z
    bpy.context.scene.collection.objects.link(ob)
    return ob


pool = model("CatCafe_Camp_Park_MysticPool")
plo, phi = bounds(pool)
print("POOL", plo, phi)
liquid = max((ob for ob in pool if ob.data.materials[0].node_tree.nodes["Principled BSDF"]
              .inputs["Emission Strength"].default_value > 0), key=lambda ob: bounds([ob])[1].x - bounds([ob])[0].x)
llo, lhi = bounds([liquid])
pc = Vector(((llo.x + lhi.x) / 2, (llo.y + lhi.y) / 2, lhi.z))
print("POOL C", pc)
CAT = os.environ.get("EV_CAT", "CatCafe_Cat_Balloon")
ck = env("EV_CATK", "1.9")[0]
cat = model(CAT, at=(pc.x + env("EV_CATX", "0")[0], pc.y + env("EV_CATY", "-0.2")[0], pc.z + env("EV_CATZ", "0.5")[0]),
            yaw=env("EV_CATYAW", "8")[0], pitch=env("EV_CATPITCH", "-14")[0], scale=ck)

for ob in cat:                                  # a glass helmet or visor renders opaque here
    bs = ob.data.materials[0].node_tree.nodes["Principled BSDF"]
    if bs.inputs["Alpha"].default_value < 0.99:
        ob.hide_render = True


def pine(x, y, h, rgb):
    me = bpy.data.meshes.new("Pine")
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=8, radius1=h * 0.05, radius2=h * 0.05, depth=h * 0.3,
                          matrix=Matrix.Translation((0, 0, h * 0.15)))
    for k, (z, r, d) in enumerate(((0.2, 0.3, 0.38), (0.42, 0.24, 0.34), (0.62, 0.17, 0.38))):
        bmesh.ops.create_cone(bm, cap_ends=True, segments=8, radius1=h * r, radius2=0.0, depth=h * d,
                              matrix=Matrix.Translation((0, 0, h * (z + d / 2))))
    bm.to_mesh(me)
    bm.free()
    m = bpy.data.materials.new("Pine")
    m.use_nodes = True
    m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (*rgb, 1)
    m.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = 0.9
    me.materials.append(m)
    ob = bpy.data.objects.new("Pine", me)
    ob.location = (x, y, 0)
    bpy.context.scene.collection.objects.link(ob)


import random
random.seed(int(env("EV_SEED", "7")[0]))
for i in range(34):
    x = random.uniform(-60, 60)
    y = random.uniform(16, 70)
    g = random.uniform(0.8, 1.2)
    pine(x, y, random.uniform(11, 19), (0.03 * g, 0.13 * g, 0.12 * g))
for (x, y, yaw, k) in ((10.5, 12.5, -30, 2.5), (22.0, 20.0, 50, 2.8), (-24.0, 22.0, 20, 2.8)):
    model("CatCafe_Decor_BlossomTree", at=(x, y, -1.45 * k), yaw=yaw, scale=k)

plane("Ground", 400, -0.02, (0.045, 0.16, 0.10))

for m in bpy.data.materials:
    if m.use_nodes and "Principled BSDF" in m.node_tree.nodes:
        e = m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
        if e.default_value > 0:
            e.default_value = env("EV_NEON", "1.3")[0]
sc = bpy.context.scene
for ob in list(bpy.data.objects):
    if ob.type == "LIGHT":
        bpy.data.objects.remove(ob, do_unlink=True)


def light(kind, loc, energy, rgb, size=1.0, rot=None):
    d = bpy.data.lights.new("_L", kind)
    d.energy = energy
    d.color = rgb
    if kind == "AREA":
        d.size = size
    elif kind == "POINT":
        d.shadow_soft_size = size
    ob = bpy.data.objects.new("_L", d)
    ob.location = loc
    if rot:
        ob.rotation_euler = Euler([math.radians(v) for v in rot], "XYZ")
    sc.collection.objects.link(ob)
    return ob


cam_at = Vector(env("EV_CAM", "2.0,-13.5,5.2"))
look = Vector(env("EV_LOOK", "-0.3,0.5,3.0"))
light("SUN", (0, 0, 10), env("EV_SUN", "1.6")[0], (0.75, 0.72, 1.0), rot=(52, 0, -35))
key = light("AREA", cam_at + Vector((3.0, 1.0, 5.0)), env("EV_KEY", "800")[0], (1.0, 0.9, 0.8), size=6.0)
key.rotation_euler = (look - key.location).to_track_quat("-Z", "Y").to_euler()
light("POINT", (pc.x, pc.y, 1.6), env("EV_GLOW", "60")[0], (0.72, 0.5, 1.0), size=1.2)
light("POINT", (pc.x, pc.y + 5.5, 7.5), 1400, (1.0, 0.62, 0.95), size=2.0)        # rim from behind

world = sc.world or bpy.data.worlds.new("Sky")
sc.world = world
world.use_nodes = True
nt = world.node_tree
nt.nodes.clear()
o = nt.nodes.new("ShaderNodeOutputWorld")
bg = nt.nodes.new("ShaderNodeBackground")
geo = nt.nodes.new("ShaderNodeTexCoord")
sep = nt.nodes.new("ShaderNodeSeparateXYZ")
ramp = nt.nodes.new("ShaderNodeValToRGB")
nt.links.new(geo.outputs["Generated"], sep.inputs[0])
nt.links.new(sep.outputs["Z"], ramp.inputs["Fac"])
ramp.color_ramp.elements[0].position = 0.0
ramp.color_ramp.elements[0].color = (0.95, 0.42, 0.62, 1)
ramp.color_ramp.elements[1].position = 0.32
ramp.color_ramp.elements[1].color = (0.10, 0.06, 0.36, 1)
e = ramp.color_ramp.elements.new(0.1)
e.color = (0.45, 0.2, 0.7, 1)
nt.links.new(ramp.outputs["Color"], bg.inputs["Color"])
bg.inputs["Strength"].default_value = env("EV_SKY", "0.9")[0]
nt.links.new(bg.outputs[0], o.inputs[0])

cam = bpy.data.objects.new("_Cam", bpy.data.cameras.new("_Cam"))
sc.collection.objects.link(cam)
sc.camera = cam
cam.data.lens = env("EV_LENS", "34")[0]
cam.data.clip_end = 2000
cam.data.shift_x = env("EV_SHIFT", "-0.17")[0]
cam.location = cam_at
cam.rotation_euler = (look - cam_at).to_track_quat("-Z", "Y").to_euler()

sc.render.engine = "CYCLES"
sc.cycles.device = "CPU"
sc.cycles.samples = SAMPLES
sc.cycles.use_denoising = True
sc.render.resolution_x, sc.render.resolution_y = RESX, (RESX if os.environ.get("EV_SQUARE") else RESX * 9 // 16)
sc.render.resolution_percentage = 100
sc.view_settings.view_transform = "Standard"
sc.view_settings.look = "None"
sc.render.filepath = OUT
bpy.ops.render.render(write_still=True)
print("wrote", OUT)

# the hero's mask (the cat alone on a clear film), for the glow and rim in compose.py
keep = set(cat)
for ob in bpy.data.objects:
    if ob.type == "MESH" and ob not in keep:
        ob.hide_render = True
sc.render.film_transparent = True
sc.cycles.samples = 4
sc.render.filepath = OUT.replace(".png", "_mask.png")
bpy.ops.render.render(write_still=True)
