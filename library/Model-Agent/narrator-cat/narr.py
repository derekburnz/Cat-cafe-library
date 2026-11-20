"""Narrator cat for the story clips: sitting Tabby in the barista apron and cap, front on, transparent, 1080x800.
Frames: closed (mouth closed), open (mouth open), blink (eyes closed). python narr.py <outdir> [samples]"""
import math, os, sys
HERE = '/home/user/Cat-Cafe/assets/cat-cafe/blender'
sys.path.insert(0, HERE)
import bpy  # noqa
from mathutils import Matrix, Vector  # noqa
import common, palette, cats, accessories, poses  # noqa

OUT = sys.argv[1]; SAMPLES = int(sys.argv[2]) if len(sys.argv) > 2 else 64
os.makedirs(OUT, exist_ok=True)
common.reset_scene()
png = os.path.join(OUT, "_pal.png"); palette.write_palette_png(png); mat = common.palette_material(png)
spec = cats.ROSTER["Tabby"]
cat = cats.build_cat("Tabby", mat, body="sit")
built = {"CatCafe_Accessory_Apron": accessories.build_apron(mat), "CatCafe_Accessory_BaristaCap": accessories.build_barista_cap(mat)}
built = {k: (v if isinstance(v, list) else [v]) for k, v in built.items()}
for v in built.values():
    for ob in v: ob.hide_render = True
acc = poses.accessory_copies(built, cat, spec, "sit", ("Apron", "BaristaCap"))
objs = cat + acc
bpy.context.view_layer.update()

def flat(rgb, name):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*[c ** 2.2 for c in rgb], 1); b.inputs["Roughness"].default_value = 0.7
    return m
INK = flat((0.13, 0.11, 0.12), "ink"); MOUTH = flat((0.42, 0.12, 0.16), "mouthin"); TONGUE = flat((0.98, 0.52, 0.60), "tongue")

def bb(ob):
    pts = [ob.matrix_world @ Vector(c) for c in ob.bound_box]
    lo = Vector([min(p[i] for p in pts) for i in range(3)]); hi = Vector([max(p[i] for p in pts) for i in range(3)])
    return lo, hi

def box(center, size, m, name):
    bpy.ops.mesh.primitive_cube_add(size=1, location=center); ob = bpy.context.object; ob.name = name
    ob.scale = size; bpy.ops.object.transform_apply(scale=True); ob.data.materials.append(m); return ob

part = {poses._piece(o): o for o in cat}
head = part["Head"]; hlo, hhi = bb(head)
eyes = [part["Eye1"], part["Eye2"]]
front_y = hlo.y                                          # the face is the -Y side
# the closed eyes: a thin dark bar across each eye, just in front of the face
blink = []
for e in eyes:
    lo, hi = bb(e); c = (lo + hi) / 2
    blink.append(box((c.x, lo.y - 0.004, c.z - (hi.z - lo.z) * 0.12), ((hi.x - lo.x) * 1.0, 0.02, (hi.z - lo.z) * 0.2), INK, "_blink"))
# the open mouth: a rounded dark opening with a tongue, under the nose on the W mouth
hw = hhi.x - hlo.x; hz = hhi.z - hlo.z
ez = min(bb(e)[0].z for e in eyes)
mz = ez - hz * 0.135
mouth = [box((0, front_y - 0.006, mz), (hw * 0.15, 0.02, hz * 0.11), MOUTH, "_mouth"),
         box((0, front_y - 0.012, mz - hz * 0.03), (hw * 0.09, 0.02, hz * 0.045), TONGUE, "_tongue")]
for o in objs:
    l, h = bb(o)
    if l.x < -0.55: print("SIDE", o.name, l, h)
print("HEAD", hlo, hhi, "eye z", ez, "mouth z", mz)

sc = bpy.context.scene
sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = SAMPLES; sc.cycles.use_denoising = True
sc.render.resolution_x, sc.render.resolution_y = 1080, 800; sc.render.film_transparent = True
sc.render.image_settings.file_format = "PNG"; sc.render.image_settings.color_mode = "RGBA"
sc.view_settings.view_transform = "Standard"
w = sc.world or bpy.data.worlds.new("W"); sc.world = w; w.use_nodes = True
w.node_tree.nodes["Background"].inputs["Color"].default_value = (1, 0.97, 0.92, 1); w.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.45
lo = Vector([min(bb(o)[0][i] for o in objs) for i in range(3)]); hi = Vector([max(bb(o)[1][i] for o in objs) for i in range(3)])
center = (lo + hi) / 2; height = hi.z - lo.z
cam = bpy.data.objects.new("_Cam", bpy.data.cameras.new("_Cam")); sc.collection.objects.link(cam); sc.camera = cam
cam.data.lens = 85; cam.data.sensor_fit = "VERTICAL"
dist = height * 0.5 / 0.80 / math.tan(cam.data.angle_y / 2)   # the cat fills 80% of the height
el = math.radians(4)
cam.location = center + Vector((0, -math.cos(el), math.sin(el))) * dist
cam.rotation_euler = (center - cam.location).to_track_quat("-Z", "Y").to_euler()
def light(loc, energy, rgb, size):
    l = bpy.data.objects.new("_L", bpy.data.lights.new("_L", "AREA")); sc.collection.objects.link(l)
    l.data.energy = energy; l.data.color = rgb; l.data.size = size; l.location = loc
    l.rotation_euler = (center - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
r = height
light(center + Vector((-1.2 * r, -2.0 * r, 1.4 * r)), 90 * r * r, (1, 0.95, 0.88), 2 * r)
light(center + Vector((1.6 * r, -1.4 * r, 0.6 * r)), 35 * r * r, (0.88, 0.92, 1), 2 * r)
light(center + Vector((0, 1.8 * r, 1.6 * r)), 60 * r * r, (1, 1, 1), 1.5 * r)
for o in sc.objects:
    if o.type == "MESH":
        o.hide_render = o not in objs and o not in blink and o not in mouth
def shot(name, show_blink, show_mouth):
    for o in blink: o.hide_render = not show_blink
    for e in eyes: e.hide_render = show_blink
    for o in mouth: o.hide_render = not show_mouth
    sc.render.filepath = os.path.join(OUT, name); bpy.ops.render.render(write_still=True); print("wrote", name)
shot("NarratorCat_MouthClosed_1080x800.png", False, False)
shot("NarratorCat_MouthOpen_1080x800.png", False, True)
shot("NarratorCat_EyesClosed_1080x800.png", True, False)
