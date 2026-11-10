"""Store page renders for Cat Cafe: posed copies of the generated models, transparent film, PIL adds the rest.

Run: .venv-bpy/bin/python render_store.py [shot ...] [--samples N]
"""

import math
import os
import sys

import bpy
from mathutils import Euler, Matrix, Vector

BL = "/home/user/cat-cafe/assets/cat-cafe/blender"
sys.path.insert(0, BL)
sys.argv = [sys.argv[0]] + [a for a in sys.argv[1:]]

import build_all  # noqa: E402
import common  # noqa: E402
import palette  # noqa: E402

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "raw")
os.makedirs(OUT, exist_ok=True)

SAMPLES = 64
if "--samples" in sys.argv:
    SAMPLES = int(sys.argv[sys.argv.index("--samples") + 1])
args = [a for a in sys.argv[1:] if not a.startswith("--") and a != str(SAMPLES)]

common.reset_scene()
png = os.path.join(OUT, palette.TEXTURE_NAME + ".png")
palette.write_palette_png(png)
MAT = common.palette_material(png)
ASSETS = build_all.all_assets()
BUILT = {}


def get(name):
    full = name if name.startswith("CatCafe_") else "CatCafe_" + name
    if full not in BUILT:
        fn = ASSETS[full][0]
        objs = fn(MAT)
        bpy.context.view_layer.update()      # finalize() sets location; matrix_world follows only after an update
        for ob in objs:
            ob.hide_render = True
            ob.hide_viewport = True
        BUILT[full] = objs
    return BUILT[full]


PLACED = []


def place(name, loc, rot=0.0, scale=1.0, tilt=(0.0, 0.0)):
    """Copy an asset as a unit: base centre at loc, turned rot degrees about Z (0 faces the camera at -Y)."""
    T = (Matrix.Translation(Vector(loc)) @ Euler((math.radians(tilt[0]), math.radians(tilt[1]), math.radians(rot)))
         .to_matrix().to_4x4() @ Matrix.Scale(scale, 4))
    out = []
    for ob in get(name):
        if ob.name.endswith("_Glass"):
            continue
        c = ob.copy()
        c.name = "_s_" + ob.name
        c.matrix_world = T @ ob.matrix_world
        c.hide_render = False
        c.hide_viewport = False
        bpy.context.scene.collection.objects.link(c)
        out.append(c)
    PLACED.extend(out)
    bpy.context.view_layer.update()
    return out


def wbounds(objs, suffix=None):
    pts = [o.matrix_world @ v.co for o in objs if o.type == "MESH" and (suffix is None or o.name.endswith(suffix))
           for v in o.data.vertices]
    lo = Vector([min(p[i] for p in pts) for i in range(3)])
    hi = Vector([max(p[i] for p in pts) for i in range(3)])
    return lo, hi


def clear():
    for ob in PLACED:
        bpy.data.objects.remove(ob, do_unlink=True)
    PLACED.clear()
    for ob in list(bpy.data.objects):
        if ob.name.startswith(("_s_light", "_s_catcher", "_s_slab")):
            bpy.data.objects.remove(ob, do_unlink=True)


def slab(center, size, swatch):
    b = common.Builder()
    b.box(center, size, swatch, bevel=False)
    ob = b.finalize("_s_slab", MAT)
    PLACED.append(ob)
    return ob


def catcher(z=0.0, size=60):
    bpy.ops.mesh.primitive_plane_add(size=size, location=(0, 0, z))
    ob = bpy.context.active_object
    ob.name = "_s_catcher"
    ob.is_shadow_catcher = True
    return ob


def light(kind, loc, energy, color=(1, 1, 1), size=4.0, rot=None, target=None):
    ld = bpy.data.lights.new("_s_light", kind)
    ld.energy = energy
    ld.color = color
    if kind == "AREA":
        ld.size = size
    elif kind == "SUN":
        ld.angle = math.radians(size)
    else:
        ld.shadow_soft_size = size
    lo = bpy.data.objects.new("_s_light", ld)
    lo.location = loc
    if target is not None:
        d = Vector(target) - Vector(loc)
        lo.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    elif rot is not None:
        lo.rotation_euler = Euler([math.radians(r) for r in rot])
    bpy.context.scene.collection.objects.link(lo)
    return lo


def studio(key=900, fill=350, rim=600, warm=(1.0, 0.95, 0.88)):
    light("AREA", (-6, -9, 9), key, warm, size=8, target=(0, 0, 2))
    light("AREA", (8, -7, 4), fill, (0.9, 0.95, 1.0), size=10, target=(0, 0, 2))
    light("AREA", (0, 8, 8), rim, (1.0, 0.92, 0.95), size=6, target=(0, 0, 2.5))


def camera(loc, target, lens=50):
    sc = bpy.context.scene
    cam = bpy.data.objects.get("_StoreCam")
    if cam is None:
        cd = bpy.data.cameras.new("_StoreCam")
        cam = bpy.data.objects.new("_StoreCam", cd)
        sc.collection.objects.link(cam)
    cam.data.lens = lens
    cam.data.clip_end = 500
    cam.location = loc
    d = Vector(target) - Vector(loc)
    cam.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    sc.camera = cam


def render(name, res, transparent=True, world=(0.85, 0.85, 0.9), world_strength=0.6, samples=None):
    sc = bpy.context.scene
    for ob in bpy.data.objects:          # the generator's own preview floor, key light and camera stay out
        if ob.type == "MESH" and not ob.name.startswith("_s_"):
            ob.hide_render = True
        if ob.type == "LIGHT" and not ob.name.startswith("_s_"):
            ob.hide_render = True
    sc.render.engine = "CYCLES"
    sc.cycles.device = "CPU"
    sc.cycles.samples = samples or SAMPLES
    sc.cycles.use_denoising = True
    sc.render.resolution_x, sc.render.resolution_y = res
    sc.render.resolution_percentage = 100
    sc.render.film_transparent = transparent
    sc.render.image_settings.file_format = "PNG"
    sc.render.image_settings.color_mode = "RGBA"
    sc.view_settings.view_transform = "Standard"
    sc.view_settings.look = "None"
    w = sc.world or bpy.data.worlds.new("World")
    sc.world = w
    w.use_nodes = True
    bg = w.node_tree.nodes.get("Background")
    bg.inputs["Color"].default_value = (*world, 1)
    bg.inputs["Strength"].default_value = world_strength
    path = os.path.join(OUT, name + ".png")
    sc.render.filepath = path
    bpy.ops.render.render(write_still=True)
    print("wrote", path)
    return path


# ---- shots ---------------------------------------------------------------------------------------------------

def aim_place(name, grip, target, up=(0, 0, 1), scale=1.0):
    """Place an asset so its local -Y axis runs from grip toward target (the net's handle)."""
    d = (Vector(target) - Vector(grip)).normalized()
    q = d.to_track_quat("-Y", "Z")
    T = Matrix.Translation(Vector(grip)) @ q.to_matrix().to_4x4() @ Matrix.Scale(scale, 4)
    out = []
    for ob in get(name):
        c = ob.copy()
        c.name = "_s_" + ob.name
        c.matrix_world = T @ ob.matrix_world
        c.hide_render = False
        c.hide_viewport = False
        bpy.context.scene.collection.objects.link(c)
        out.append(c)
    PLACED.extend(out)
    bpy.context.view_layer.update()
    return out


def lights_around(center, key=300, fill=120, rim=220, warm=(1.0, 0.95, 0.88), r=6.0):
    cx, cy, cz = center
    light("AREA", (cx - r * 0.7, cy - r, cz + r * 0.8), key, warm, size=r * 0.9, target=center)
    light("AREA", (cx + r, cy - r * 0.8, cz + r * 0.2), fill, (0.9, 0.95, 1.0), size=r, target=center)
    light("AREA", (cx + r * 0.2, cy + r, cz + r * 0.9), rim, (1.0, 0.93, 0.96), size=r * 0.7, target=center)


def softboxes(strength=6.0, color=(1.0, 0.96, 0.9)):
    """Big emissive cards out of the camera's view, so metal (the gold cats) has something to reflect."""
    mat = bpy.data.materials.get("_s_softbox")
    if mat is None:
        mat = bpy.data.materials.new("_s_softbox")
        mat.use_nodes = True
        nt = mat.node_tree
        for n in list(nt.nodes):
            nt.nodes.remove(n)
        em = nt.nodes.new("ShaderNodeEmission")
        out = nt.nodes.new("ShaderNodeOutputMaterial")
        nt.links.new(em.outputs[0], out.inputs[0])
    em = [n for n in mat.node_tree.nodes if n.type == "EMISSION"][0]
    em.inputs["Color"].default_value = (*color, 1)
    em.inputs["Strength"].default_value = strength
    for loc, rot in (((-6, -4, 5), (60, 0, -55)), ((6, -4, 4), (65, 0, 55)), ((0, 5, 7), (-50, 0, 0)), ((0, -2, 9), (0, 0, 0))):
        bpy.ops.mesh.primitive_plane_add(size=6, location=loc, rotation=[math.radians(r) for r in rot])
        ob = bpy.context.active_object
        ob.name = "_s_light_card"
        ob.data.materials.append(mat)
        ob.visible_camera = False
        ob.visible_shadow = False


def screen_points(named, path):
    """Image positions (0..1 from top left) of each named group's foot and top, for the 2D labels."""
    import json
    from bpy_extras.object_utils import world_to_camera_view
    sc = bpy.context.scene
    out = {}
    for key, objs in named.items():
        lo, hi = wbounds(objs)
        foot = Vector(((lo.x + hi.x) / 2, (lo.y + hi.y) / 2, lo.z))
        top = Vector(((lo.x + hi.x) / 2, (lo.y + hi.y) / 2, hi.z))
        f = world_to_camera_view(sc, sc.camera, foot)
        t = world_to_camera_view(sc, sc.camera, top)
        out[key] = {"foot": [f.x, 1 - f.y], "top": [t.x, 1 - t.y]}
    with open(path, "w") as fh:
        json.dump(out, fh, indent=1)


def shot_peek():
    """Pet Simulator 99 icon idea: one huge cat face rising from the bottom, two friends behind."""
    place("Cat_Ginger_Sit", (0, 0, 0), 0)
    place("Cat_Tuxedo_Sit", (-1.75, 2.6, 0.45), 20)
    place("Cat_Siamese_Sit", (1.75, 2.6, 0.45), -20)
    lights_around((0, 0, 1.2), r=5)
    camera((0, -3.9, 1.38), (0, 0, 1.3), lens=50)
    render("peek_16x9", (1920, 1080))
    clear()
    place("Cat_Ginger_Sit", (0, 0, -0.4), 0)
    place("Cat_Tuxedo_Sit", (-0.95, 1.9, 0.22), 18)
    place("Cat_Siamese_Sit", (0.95, 1.9, 0.22), -18)
    lights_around((0, 0, 1.0), r=5)
    camera((0, -3.05, 1.12), (0, 0, 1.12), lens=50)
    render("peek_1x1", (1024, 1024))


def shot_face():
    """Adopt Me icon idea: an extreme close-up of one cat face."""
    place("Cat_Ginger_Sit", (0, 0, 0), 0)
    lights_around((0, -0.5, 1.25), key=220, fill=90, rim=200, r=4)
    camera((0.35, -2.75, 1.32), (0, -0.4, 1.2), lens=50)
    render("face_1x1", (1024, 1024))


def shot_gold_face():
    place("Cat_Tabby_Gold_Sit", (0, 0, 0), 0)
    softboxes(5.0, (1.0, 0.95, 0.85))
    lights_around((0, -0.5, 1.25), key=200, fill=80, rim=260, warm=(1.0, 0.93, 0.8), r=4)
    camera((-0.35, -2.75, 1.32), (0, -0.4, 1.2), lens=50)
    render("goldface_1x1", (1024, 1024), world=(1.0, 0.9, 0.75), world_strength=0.7)


def shot_gold():
    """Steal a Brainrot / Climb for Animal Eggs idea: the rare one up high with a rarity tag."""
    place("Alley_Crate", (0, 0, 0), 6)
    place("Cat_Tabby_Gold_Sit", (0, 0, 1.5), 0, 1.3)
    place("Cat_Calico", (-2.2, -0.9, 0), 48)
    place("Cat_Snow", (2.2, -0.9, 0), -48)
    place("Prop_TipPile", (-0.95, -1.4, 0), 20)
    place("Prop_FishCoin", (0.95, -1.35, 0.0), -20, 0.38)
    catcher()
    softboxes(2.6, (1.0, 0.95, 0.85))
    lights_around((0, 0, 1.8), key=300, fill=110, rim=380, warm=(1.0, 0.92, 0.8), r=7)
    camera((0, -10.6, 1.9), (0, 0, 2.05), lens=50)
    render("gold_16x9", (1920, 1080), world=(1.0, 0.92, 0.8), world_strength=0.45)


def shot_catch():
    """Cat Battles / Steal An Egg idea: the core action, the net mid-swing over a stray."""
    slab((0, 3.0, 4.5), (30, 0.5, 9), "brick")
    slab((0, -2, -0.1), (30, 14, 0.2), "concrete")
    place("Alley_Dumpster", (-4.6, 1.6, 0), 0, 0.75)
    place("Alley_TrashBin", (3.0, 1.9, 0), -15)
    place("Alley_GarbageBags", (4.8, 2.0, 0), -20)
    place("Alley_CardboardBox", (-1.9, 2.2, 0), 12)
    place("Alley_Puddle", (1.2, -1.0, 0), 20)
    place("Item_TunaCan", (-0.7, -0.7, 0), 30)
    place("Cat_Void", (0.45, 0.0, 0), -28)
    bag = Vector((0.3, -0.25, 2.25))
    d = Vector((0.62, 0.3, -0.55)).normalized()
    aim_place("Item_Net_L2", bag - d * 5.1, bag, scale=0.95)
    light("SUN", (0, 0, 20), 3.0, (1.0, 0.94, 0.85), size=3, rot=(50, 8, -30))
    light("AREA", (1, -8, 4), 220, (0.92, 0.95, 1.0), size=8, target=(0.5, 0, 1.2))
    camera((0.2, -7.4, 2.3), (0.1, 0.2, 1.75), lens=32)
    render("catch_16x9", (1920, 1080), transparent=False, world=(0.75, 0.86, 1.0), world_strength=0.9)


def shot_cafe():
    """Sell Fries! / Dreamville idea: the job and the warmth, cats at work in their cafe."""
    slab((0, 3.1, 5.5), (40, 0.4, 11), "cream")
    slab((0, -3, -0.1), (40, 16, 0.2), "floor_tile")
    slab((-6.2, 2.85, 4.6), (4.6, 0.1, 3.6), "offwhite")
    slab((-6.2, 2.78, 4.6), (4.3, 0.06, 3.3), "puddle")
    place("Furniture_Counter", (1.8, 1.3, 0))
    place("Furniture_EspressoMachine_L3", (4.4, 1.5, 3.0))
    place("Decor_MenuBoard", (2.0, 2.9, 6.0))
    place("Decor_NeonSign", (8.0, 2.9, 5.4))
    place("Furniture_WindowSeat", (-6.2, 2.2, 0))
    place("Furniture_CatTree", (-9.6, 1.6, 0))
    place("Decor_PlantPot", (8.4, 1.4, 0))
    place("Furniture_Cushion", (2.2, -2.6, 0))
    place("Furniture_TableRound", (-2.8, -2.0, 0))
    place("Decor_Cup", (-3.3, -2.2, 2.6))
    place("Cat_Postie_Sit", (0.2, 1.2, 3.0), 10)
    place("Prop_TipPile", (2.0, 0.9, 3.0), 10)
    place("Cat_Tuxedo_Sit", (-6.4, 2.0, 2.21), -15)
    place("Cat_Siamese_Sit", (-9.4, 1.5, 4.47), 25)
    place("Cat_Calico_Sit", (2.2, -2.6, 0.48), -20)
    place("Cat_Persian_Sit", (-2.4, -1.9, 2.6), 15)
    place("Cat_Ginger", (0.1, -2.0, 0), -30)
    light("POINT", (-2.8, -2.0, 6.5), 240, (1.0, 0.85, 0.68), size=0.5)
    light("POINT", (2.0, -1.0, 7.0), 260, (1.0, 0.88, 0.72), size=0.5)
    light("AREA", (-3, -12, 7), 800, (1.0, 0.95, 0.9), size=12, target=(0, 0, 2))
    camera((-0.4, -13.6, 4.3), (-0.8, 0.0, 3.25), lens=40)
    render("cafe_16x9", (1920, 1080), transparent=False, world=(1.0, 0.95, 0.9), world_strength=0.5)


def shot_lineup():
    """Pet Simulator 99 / Animal Hospital idea: the collection, Common up to Gold, left to right."""
    row = [("Common", "Cat_Tabby_Sit", 1.0), ("Rare", "Cat_Calico_Sit", 1.0), ("Epic", "Cat_Persian_Sit", 1.05),
           ("Legendary", "Cat_Blossom_Sit", 1.1), ("Mythical", "Cat_Aurora_Sit", 1.15),
           ("Gold", "Cat_Tabby_Gold_Sit", 1.35)]
    xs = [-4.7, -2.95, -1.15, 0.7, 2.6, 4.75]
    named = {}
    for (label, n, sc_), x in zip(row, xs):
        named[label] = place(n, (x, 0.2, 0), -x * 2.5, sc_)
    catcher()
    softboxes(3.5)
    lights_around((0, 0, 1.2), key=480, fill=190, rim=420, r=8)
    camera((0.0, -15.8, 2.2), (0.0, 0, 1.05), lens=50)
    render("lineup_16x9", (1920, 1080), world=(0.95, 0.95, 1.0), world_strength=0.6)
    screen_points(named, os.path.join(OUT, "lineup_16x9.json"))


SHOTS = {"peek": shot_peek, "face": shot_face, "goldface": shot_gold_face, "gold": shot_gold, "catch": shot_catch,
         "cafe": shot_cafe, "lineup": shot_lineup}

for s in (args or list(SHOTS)):
    SHOTS[s]()
    clear()
