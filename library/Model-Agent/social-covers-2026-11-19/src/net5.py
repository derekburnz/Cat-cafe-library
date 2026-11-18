import os, sys
sys.path.insert(0, "/home/user/Cat-Cafe/assets/cat-cafe/blender")
import bpy, common, rbx_preview
out = sys.argv[sys.argv.index("--") + 1]
common.reset_scene()
for n in ("CatCafe_Item_Net_L5", "CatCafe_Item_Net_L1"):
    objs = rbx_preview.build(f"/home/user/Cat-Cafe/assets/cat-cafe/rbx/{n}.model.json", n)
    common.hide_all_meshes(); common.show(objs)
    bpy.context.scene.render.film_transparent = True
    common.render_preview(objs, os.path.join(out, n + ".png"), res=(1200, 1600), samples=24, warm=True, floor=False,
                          azimuth=30, elevation=14)
    bpy.context.scene.render.film_transparent = True
    bpy.context.scene.render.image_settings.color_mode = "RGBA"
    bpy.context.scene.render.filepath = os.path.join(out, n + ".png")
    bpy.ops.render.render(write_still=True)
    for o in objs: bpy.data.objects.remove(o, do_unlink=True)
