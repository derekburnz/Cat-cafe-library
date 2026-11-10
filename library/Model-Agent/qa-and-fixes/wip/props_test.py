"""Render each themed cat twice (sitting quadruped, upright at work) with its signature prop.
usage: python props_test.py -- outdir [Cat1,Cat2]"""
import os, sys
S = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, "/home/claude/purr-pot/assets/cat-cafe/blender")
sys.path.insert(0, S)
import bpy
from mathutils import Matrix
import common, palette, cats, accessories, poses
import props

ROLE = {"Calico": "waiter", "Tortie": "entertainer", "Sphynx": "greeter", "MaineCoon": "barista", "Void": "waiter",
        "Midnight": "barista", "Siamese": "barista", "Bengal": "entertainer", "Ragdoll": "greeter",
        "Persian": "waiter", "Blossom": "barista", "Aurora": "entertainer"}
HATS = {"BaristaCap", "Boater", "PartyHat"}
BACKS = {"Cape"}

args = sys.argv[sys.argv.index("--") + 1:]
out = args[0]
only = args[1].split(",") if len(args) > 1 else list(props.THEMES)
os.makedirs(out, exist_ok=True)

common.reset_scene()
png = os.path.join(out, "pal.png")
palette.write_palette_png(png)
palette.write_metal_png(png.replace(".png", "_Metal.png"))
mat = common.palette_material(png)
built = {n: fn(mat) for n, (fn, _) in accessories.ASSETS.items()}
built.update({n: fn(mat) for n, (fn, _) in props.ASSETS.items()})
for cat, (prop, slot) in props.THEMES.items():
    accessories.ATTACH[prop] = props.SLOTS[slot]

for cat in only:
    prop, slot = props.THEMES[cat]
    spec = cats.ROSTER[cat]
    co = cats.build_cat(cat, mat)
    bpy.context.view_layer.update()        # fresh objects keep a stale matrix_world until this
    objs = []
    w1 = Matrix.Translation((-1.5, 0, 0))
    for ob in co:
        c = ob.copy()
        c.name = "_q_" + ob.name
        c.matrix_world = w1 @ ob.matrix_world
        c.hide_render = False
        bpy.context.scene.collection.objects.link(c)
        objs.append(c)
    objs += poses.accessory_copies(built, co, world=w1, pose=None, names=(prop,), spec=spec)
    pieces = [p for p in accessories.ROLE_OUTFITS[ROLE[cat]]
              if not (slot == "Head" and p in HATS) and not (slot == "Back" and p in BACKS)]
    w2 = Matrix.Translation((1.5, 0, 0))
    up = poses.POSES["upright"]
    objs += poses.posed_copies(co, up, world=w2)
    objs += poses.accessory_copies(built, co, world=w2, pose=up, names=tuple(pieces) + (prop,), spec=spec)
    common.hide_all_meshes()
    common.show(objs)
    common.render_preview(objs, os.path.join(out, f"{cat}.png"), res=(900, 640), samples=24, azimuth=28,
                          elevation=20, margin=0.95)
    poses.cleanup(objs)
    common.hide_all_meshes()
