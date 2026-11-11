"""Before/after of the Backpack's peeking cat, following HeldCat.wearPack / attachBack's numbers (Roblox space).
python packshot.py <cat> <out.png> <PACKED_SCALE> [HEAD_OUT] [cam=back|close]"""
import math, os, sys, json
sys.path.insert(0, "/home/user/Cat-Cafe/assets/cat-cafe/blender")
import bpy  # noqa
import bmesh  # noqa
from mathutils import Matrix, Vector  # noqa
import common, rbx_preview  # noqa

cat, out, PS = sys.argv[1], sys.argv[2], float(sys.argv[3])
HEAD_OUT = float(sys.argv[4]) if len(sys.argv) > 4 else 0.75
CAM = sys.argv[5] if len(sys.argv) > 5 else "back"
RBX = "/home/user/Cat-Cafe/assets/cat-cafe/rbx/"
CT4 = rbx_preview.CT.to_4x4()
CTi = CT4.inverted()

def T(x, y, z): return Matrix.Translation((x, y, z))
def S(s): return Matrix.Diagonal((s, s, s, 1))
def apply(objs, M):
    W = CT4 @ M @ CTi
    for o in objs:
        o.matrix_world = W @ o.matrix_world

def load(name, filt=None):
    tree = json.load(open(RBX + name + ".model.json"))
    if filt:
        tree = filt(tree)
    tmp = "/tmp/_pk.json"
    json.dump(tree, open(tmp, "w"))
    return rbx_preview.build(tmp, name)

common.reset_scene()
# R6-ish avatar, facing -Z: torso (2,2,1) centred y 3
def block(c, s, rgb, ball=False):
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0, matrix=Matrix.Diagonal((s[0], s[1], s[2], 1)))
    me = bpy.data.meshes.new("av"); bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new("av", me); bpy.context.scene.collection.objects.link(ob)
    me.materials.append(rbx_preview._material(rgb, 1, False))
    ob.matrix_world = CT4 @ T(*c)
    return ob
skin, shirt, pants = (0.96, 0.8, 0.41), (0.24, 0.49, 0.85), (0.16, 0.35, 0.2)
av = [block((0, 3, 0), (2, 2, 1), shirt), block((0, 4.6, 0), (1.25, 1.2, 1.2), skin),
      block((-1.5, 3, 0), (1, 2, 1), skin), block((1.5, 3, 0), (1, 2, 1), skin),
      block((-0.5, 1, 0), (1, 2, 1), pants), block((0.5, 1, 0), (1, 2, 1), pants)]
# the pack (flap left off), HeldCat.wearPack
def noflap(t):
    t["children"] = [c for c in t["children"] if not c["name"].endswith("_Flap")]
    return t
scale = 1.0 * 1.4
packCF = T(0, 3, 0) @ T(0, -0.15 * scale, 0.5) @ Matrix.Rotation(math.pi, 4, "Y")
pack = load("CatCafe_Item_Backpack", noflap)
apply(pack, packCF @ S(scale))
# the cat: head only shows, HeldCat.attachBack
tree = json.load(open(RBX + "CatCafe_Cat_" + cat + ".model.json"))
headm = [c for c in tree["children"] if c["className"] == "Model" and c["name"].endswith("_Head")][0]
pts = []
def walk(n):
    p = n.get("properties", {})
    if "Size" in p and "CFrame" in p:
        R = Matrix(p["CFrame"]["CFrame"]["orientation"]); P = Vector(p["CFrame"]["CFrame"]["position"])
        sx, sy, sz = p["Size"]
        for a in (-0.5, 0.5):
            for b in (-0.5, 0.5):
                for c in (-0.5, 0.5):
                    pts.append(P + R @ Vector((a * sx, b * sy, c * sz)))
    for c in n.get("children", []): walk(c)
walk(headm)
lo = Vector([min(p[i] for p in pts) for i in range(3)]); hi = Vector([max(p[i] for p in pts) for i in range(3)])
c = PS * scale
headAt, size = (lo + hi) / 2 * c, (hi - lo) * c
print("HEAD size studs", [round(v, 2) for v in size], "cat scale", round(c, 3))
mouth = T(0, 0.66 * scale + size.y * (HEAD_OUT - 0.5), -0.33 * scale)
tree["children"] = [headm]
json.dump(tree, open("/tmp/_cat.json", "w"))
catobjs = rbx_preview.build("/tmp/_cat.json", cat)
apply(catobjs, packCF @ mouth @ T(*(-headAt)) @ S(c))
# floor, light, camera
block((0, -0.5, 0), (60, 1, 60), (0.55, 0.75, 0.45))
sc = bpy.context.scene
sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = 24; sc.cycles.use_denoising = True
sc.render.resolution_x, sc.render.resolution_y = 1280, 720
sc.view_settings.view_transform = "Standard"
common._ensure_lights(True)
bpy.data.objects["_Key"].rotation_euler = (math.radians(40), 0, math.radians(160))
cd = bpy.data.cameras.new("_Cam"); cam = bpy.data.objects.new("_Cam", cd); sc.collection.objects.link(cam); sc.camera = cam
cd.lens = 24 if CAM == "back" else 50  # Roblox's default field of view is 70 degrees vertical; 24mm on 16:9 is close
focus = Vector((0, 4.5, 0))
if CAM == "back":
    pitch, dist = math.radians(20), 12.5
    eye = focus + Vector((0, dist * math.sin(pitch), dist * math.cos(pitch)))
    cd.sensor_fit = "VERTICAL"; cd.angle_y = math.radians(70)
else:
    eye = Vector((1.2, 5.6, 6.0)); focus = Vector((0, 3.9, 0.5))
E, F = CT4 @ eye.to_4d(), CT4 @ focus.to_4d()
E, F = E.to_3d(), F.to_3d()
cam.location = E; cam.rotation_euler = (F - E).to_track_quat("-Z", "Y").to_euler()
sc.render.filepath = out
bpy.ops.render.render(write_still=True)
