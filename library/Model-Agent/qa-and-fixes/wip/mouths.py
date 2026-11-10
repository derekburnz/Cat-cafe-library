"""Mouth drafts for Derek (2026-10-27 15:19: "can you draft a couple with mouths to see how it would look").
Rows: mouth styles; columns: grey (Blue), orange (Tabby), black (Tuxedo) on the new bodies, close on the face.
usage: python mouths.py -- outdir [cells]
"""
import math
import os
import sys

sys.path.insert(0, "/home/claude/purr-pot/assets/cat-cafe/blender")
import bpy  # noqa: E402
from mathutils import Vector  # noqa: E402

import cats  # noqa: E402
import common  # noqa: E402
import gold  # noqa: E402
import palette  # noqa: E402

STYLES = ["none", "w", "blep", "smile", "fang"]
STYLE = {"v": "none"}


def ink(c):
    """Line colour: dark on light fur or a white muzzle, light grey on dark fur."""
    under = c.get("muzzle") if c.get("muzzle") and c["muzzle"] != c["fur"] else c["fur"]
    return "fur_grey" if gold.lstar(under) < 35 else "fur_black"


_head = cats._head


def head_with_mouth(spec, c, h):
    b = _head(spec, c, h)
    style = STYLE["v"]
    if style == "none":
        return b
    fy, fz, k = h["fy"], h["fz"], h["k"]
    y = fy - 0.05                                  # in front of the face and muzzle
    nz = fz - 0.11 * k - 0.035 * k                 # bottom of the nose
    col = ink(c)
    t = 0.028                                      # line thickness
    if style in ("w", "blep", "fang"):
        b.box((0, y, nz - 0.03 * k), (t, 0.03, 0.06 * k), col, bevel=False)               # from the nose down
        for sx in (-1, 1):                                                                 # two little u curves
            b.box((sx * 0.025 * k, y, nz - 0.07 * k), (0.05 * k, 0.03, t), col, bevel=False, rot=(math.radians(sx * 30), "Y"))
            b.box((sx * 0.085 * k, y, nz - 0.07 * k), (0.05 * k, 0.03, t), col, bevel=False, rot=(math.radians(-sx * 30), "Y"))
        if style == "blep":
            b.box((0.0, y - 0.005, nz - 0.12 * k), (0.06 * k, 0.03, 0.06 * k), "nose_pink", bevel=False)
        if style == "fang":
            b.box((0.05 * k, y - 0.005, nz - 0.115 * k), (0.03 * k, 0.03, 0.05 * k), "milk", bevel=False)
    elif style == "smile":                                                                 # open, happy
        b.box((0, y, nz - 0.08 * k), (0.17 * k, 0.03, 0.1 * k), "choco", bevel=False)
        b.box((0, y - 0.005, nz - 0.11 * k), (0.11 * k, 0.03, 0.045 * k), "nose_pink", bevel=False)
        b.box((0, y - 0.005, nz - 0.03 * k), (0.19 * k, 0.03, t), col, bevel=False)
    return b


cats._head = head_with_mouth

CATS = [("Blue", "Grey (Blue)"), ("Tabby", "Orange (Tabby)"), ("Tuxedo", "Black (Tuxedo)")]


def shoot(objs, path, head_at, res=(420, 380), samples=20):
    sc = bpy.context.scene
    sc.render.engine = "CYCLES"
    sc.cycles.device = "CPU"
    sc.cycles.samples = samples
    sc.cycles.use_denoising = True
    sc.render.resolution_x, sc.render.resolution_y = res
    sc.render.resolution_percentage = 100
    sc.render.image_settings.file_format = "PNG"
    sc.view_settings.view_transform = "Standard"
    common._ensure_floor()
    common._ensure_lights(True)
    cam = bpy.data.objects.get("_Cam")
    if cam is None:
        cd = bpy.data.cameras.new("_Cam")
        cam = bpy.data.objects.new("_Cam", cd)
        sc.collection.objects.link(cam)
    cam.data.lens = 50
    sc.camera = cam
    a, e = math.radians(22), math.radians(10)
    d = Vector((math.sin(a) * math.cos(e), -math.cos(a) * math.cos(e), math.sin(e)))
    c = Vector(head_at) + Vector((0, 0, -0.15))
    cam.location = c + d * 3.4
    cam.rotation_euler = (c - cam.location).to_track_quat("-Z", "Y").to_euler()
    common.hide_all_meshes()
    common.show(objs)
    sc.render.filepath = path
    bpy.ops.render.render(write_still=True)


if __name__ == "__main__":
    args = sys.argv[sys.argv.index("--") + 1:]
    out = args[0]
    os.makedirs(out, exist_ok=True)
    common.reset_scene()
    png = os.path.join(out, "pal.png")
    palette.write_palette_png(png)
    palette.write_metal_png(png.replace(".png", "_Metal.png"))
    mat = common.palette_material(png)
    for style in STYLES:
        STYLE["v"] = style
        for i, (cat, _) in enumerate(CATS):
            body = "walk" if i == 1 else "sit"
            objs = cats.build_cat(cat, mat, body=body)
            j = cats.joints(cats.ROSTER[cat], body)
            h = cats.dims(cats.ROSTER[cat], body)["head"]
            k = cats.scale_of(cats.ROSTER[cat], body)
            head_at = Vector(j["Head"]) + Vector(h["c"]) * k
            shoot(objs, os.path.join(out, f"{style}_{cat.lower()}.png"), head_at)
            for ob in objs:
                bpy.data.objects.remove(ob, do_unlink=True)
            print(style, cat, flush=True)
