"""A camera inside the real cafe (CatCafe_Plot_Cafe_<colour> + CatCafe_Plot_Interior) for store pictures.
Run: python inroom.py <out.png> <height> "Model@x,y,z,yaw,scale;..."   env: IN_CAM=x,y,z IN_TGT=x,y,z IN_LENS IN_S IN_W
Blender axes: x right, y into the room (the front door is at -y, the back wall at +y 17), z up. Model front is -y."""
import math, os, sys
HERE = "/home/claude/Cat-Cafe/assets/cat-cafe/blender"
RBX = "/home/claude/Cat-Cafe/assets/cat-cafe/rbx"
sys.path.insert(0, HERE)
import bpy  # noqa
from mathutils import Euler, Matrix, Vector  # noqa
import common  # noqa
import rbx_preview  # noqa
OUT, SIZE, SPEC = os.path.abspath(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
V = lambda n, d: Vector([float(x) for x in os.environ.get(n, d).split(",")])
common.reset_scene()
objs = []
for part in ("CatCafe_Plot_Cafe_Lilac;CatCafe_Plot_Interior;" + SPEC).split(";"):
    name, _, rest = part.partition("@")
    v = [float(x) for x in rest.split(",")] if rest else []
    v += [0, 0, 0, 0, 1][len(v):]
    got = rbx_preview.build(os.path.join(RBX, name + ".model.json"), name + str(len(objs)))
    M = Matrix.Translation(Vector(v[0:3])) @ Matrix.Rotation(math.radians(v[3]), 4, "Z") @ Matrix.Scale(v[4], 4)
    for ob in got:
        ob.matrix_world = M @ ob.matrix_world
        if name.startswith("CatCafe_Plot_Cafe") and any(h in ob.name for h in ("Roof", "Chimney")):
            ob.hide_render = True
        bs = ob.data.materials[0].node_tree.nodes.get("Principled BSDF") if ob.data.materials else None
        if bs and not name.startswith("CatCafe_Plot"):
            bs.inputs["Roughness"].default_value = min(bs.inputs["Roughness"].default_value, 0.35)
    objs += got
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 0, 0.02)); fl = bpy.context.object; fl.scale = (46, 36, 1)
m = bpy.data.materials.new("floor"); m.use_nodes = True
m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.80, 0.42, 0.20, 1)
m.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = 0.45
fl.data.materials.append(m)
def gold(name, rgb, rough=0.22):
    g = bpy.data.materials.new(name); g.use_nodes = True
    bs = g.node_tree.nodes["Principled BSDF"]
    bs.inputs["Base Color"].default_value = rgb + (1,); bs.inputs["Metallic"].default_value = 0.85
    bs.inputs["Roughness"].default_value = rough
    bs.inputs["Emission Color"].default_value = rgb + (1,); bs.inputs["Emission Strength"].default_value = 0.25
    return g


def coin(x, y, z, rx, rz, k):
    """A gold cat coin: a thick disc with a raised rim and a cat face on both sides (IN_COINS=x,y,z,tiltX,turnZ,scale;...)."""
    G0, G1, G2 = gold("g0", (1.0, 0.72, 0.10)), gold("g1", (1.0, 0.86, 0.30), 0.15), gold("g2", (0.85, 0.50, 0.05))
    root = bpy.data.objects.new("coin", None); bpy.context.scene.collection.objects.link(root)

    def add(ob, mat):
        ob.data.materials.append(mat); ob.parent = root
        for p in ob.data.polygons:
            p.use_smooth = True

    bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=0.62, depth=0.16, rotation=(math.pi / 2, 0, 0)); add(bpy.context.object, G0)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.6, minor_radius=0.075, major_segments=48, minor_segments=12, rotation=(math.pi / 2, 0, 0)); add(bpy.context.object, G1)
    for s in (-1, 1):
        bpy.ops.mesh.primitive_cylinder_add(vertices=40, radius=0.5, depth=0.02, location=(0, s * 0.085, 0), rotation=(math.pi / 2, 0, 0)); add(bpy.context.object, G1)
        bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=0.27, depth=0.03, location=(0, s * 0.1, -0.06), rotation=(math.pi / 2, 0, 0)); add(bpy.context.object, G2)
        for e in (-1, 1):                                                 # the ears
            bpy.ops.mesh.primitive_cone_add(vertices=3, radius1=0.15, radius2=0, depth=0.03, location=(e * 0.17, s * 0.1, 0.2), rotation=(math.pi / 2, 0, 0))
            ob = bpy.context.object; ob.scale = (1, 1, 1); add(ob, G2)
            ob.rotation_euler = (math.pi / 2, math.pi / 6, 0)
    root.location = (x, y, z); root.rotation_euler = Euler((math.radians(rx), 0, math.radians(rz)), "ZXY"); root.scale = (k, k, k)


for c in [c for c in os.environ.get("IN_COINS", "").split(";") if c]:
    coin(*[float(v) for v in c.split(",")])
sc = bpy.context.scene
cam = bpy.data.objects.new("_Cam", bpy.data.cameras.new("_Cam")); sc.collection.objects.link(cam); sc.camera = cam
cam.data.lens = float(os.environ.get("IN_LENS", "26")); cam.location = V("IN_CAM", "0,-14,3.5")
cam.rotation_euler = (V("IN_TGT", "0,4,3") - cam.location).to_track_quat("-Z", "Y").to_euler()


def light(kind, loc, energy, rgb, size=1.0, rot=None):
    L = bpy.data.lights.new("_L", kind); L.energy = energy; L.color = rgb
    if kind == "AREA":
        L.size = size
    ob = bpy.data.objects.new("_L", L); ob.location = loc
    ob.rotation_euler = Euler([math.radians(x) for x in (rot or (0, 0, 0))], "XYZ")
    sc.collection.objects.link(ob)


light("SUN", (0, 0, 30), 2.2, (1.0, 0.95, 0.88), rot=(35, 0, 20))
light("AREA", (0, 0, 13), float(os.environ.get("IN_TOP", "4200")), (1.0, 0.93, 0.85), size=30)                         # the open roof: a soft warm ceiling
light("AREA", tuple(cam.location + Vector((0, -1, 3))), 1500, (1.0, 0.96, 0.95), size=8, rot=(70, 0, 0))
w = bpy.data.worlds.new("W"); sc.world = w; w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (1.0, 0.93, 0.85, 1)
w.node_tree.nodes["Background"].inputs[1].default_value = 0.5
sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = int(os.environ.get("IN_S", "48")); sc.cycles.use_denoising = True
sc.render.resolution_x = int(SIZE * float(os.environ.get("IN_W", "1.7778"))); sc.render.resolution_y = SIZE
sc.view_settings.view_transform = "Standard"; sc.view_settings.look = "None"
sc.render.filepath = OUT
bpy.ops.render.render(write_still=True)
print("wrote", OUT)
