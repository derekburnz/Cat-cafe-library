"""The real Roblox R6 default avatar for store renders (Derek 2026-11-02 16:51: front-page thumbnails pose the actual
Roblox avatar, not a home-made one). Body proportions are R6 (torso 2x2x1, limbs 1x2x1, the classic head), dressed
with the catalog's own files, downloaded by fetch.sh into this folder and never committed to the public repo:
  Pal Hair (63690008: mesh 83293901, texture 6858317867), Blue and Black Motorcycle Shirt (144076358),
  Dark Green Jeans (144076760), faces Smile (144075659), The Winning Smile (616380929), Laughing Fun (226217449).
Clothing uses the classic 585 x 559 template on each box face; the face decal is projected on the head's front.

Roblox space (X right of a character facing -Z, Y up) maps to the store renders' player frame (facing -Y, Z up) by
(x, y, z) -> (-x, z, y).
"""

import math
import os

import bpy
from mathutils import Vector

HERE = os.path.dirname(os.path.abspath(__file__))
SKIN = (0.92, 0.92, 0.92, 1.0)   # the bacon's near-white body colour, linear
FACE_SCALE = 1.2

# template panels (x, y, w, h) in pixels of the 585 x 559 classic clothing template
TORSO = {"F": (231, 74, 128, 128), "B": (427, 74, 128, 128), "R": (165, 74, 64, 128), "L": (361, 74, 64, 128),
         "U": (231, 8, 128, 64), "D": (231, 204, 128, 64)}
RIGHT_LIMB = {"L": (19, 355, 64, 128), "B": (85, 355, 64, 128), "R": (151, 355, 64, 128), "F": (217, 355, 64, 128),
              "U": (217, 289, 64, 64), "D": (217, 485, 64, 64)}
LEFT_LIMB = {"F": (308, 355, 64, 128), "L": (374, 355, 64, 128), "B": (440, 355, 64, 128), "R": (506, 355, 64, 128),
             "U": (308, 289, 64, 64), "D": (308, 485, 64, 64)}
TW, TH = 585, 559


def rbx_to_bl(v):
    return Vector((-v[0], v[2], v[1]))


def _face_corners(hx, hy, hz):
    """Each face's corners in Roblox space as seen from outside: bottom left, bottom right, top right, top left."""
    return {
        "F": [(hx, -hy, -hz), (-hx, -hy, -hz), (-hx, hy, -hz), (hx, hy, -hz)],
        "B": [(-hx, -hy, hz), (hx, -hy, hz), (hx, hy, hz), (-hx, hy, hz)],
        "R": [(hx, -hy, hz), (hx, -hy, -hz), (hx, hy, -hz), (hx, hy, hz)],
        "L": [(-hx, -hy, -hz), (-hx, -hy, hz), (-hx, hy, hz), (-hx, hy, -hz)],
        "U": [(hx, hy, -hz), (-hx, hy, -hz), (-hx, hy, hz), (hx, hy, hz)],
        "D": [(hx, -hy, hz), (-hx, -hy, hz), (-hx, -hy, -hz), (hx, -hy, -hz)],
    }


def _image(name):
    path = os.path.join(HERE, name)
    for im in bpy.data.images:
        if im.filepath == path:
            return im
    im = bpy.data.images.load(path)
    im.colorspace_settings.name = "sRGB"
    return im


def _plastic(name, layers, skin=SKIN):
    """A Roblox plastic material: body colour with each texture laid over it by its alpha (first = bottom)."""
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    bsdf = nt.nodes["Principled BSDF"]
    bsdf.inputs["Roughness"].default_value = 0.55
    for key in ("Specular IOR Level", "Specular"):
        if key in bsdf.inputs:
            bsdf.inputs[key].default_value = 0.3
    rgb = nt.nodes.new("ShaderNodeRGB")
    rgb.outputs[0].default_value = skin
    col = rgb.outputs[0]
    for img_name in layers:
        tex = nt.nodes.new("ShaderNodeTexImage")
        tex.image = _image(img_name)
        tex.interpolation = "Cubic"
        tex.extension = "EXTEND"
        mix = nt.nodes.new("ShaderNodeMixRGB")
        nt.links.new(tex.outputs["Alpha"], mix.inputs["Fac"])
        nt.links.new(col, mix.inputs[1])
        nt.links.new(tex.outputs["Color"], mix.inputs[2])
        col = mix.outputs[0]
    nt.links.new(col, bsdf.inputs["Base Color"])
    return mat


def _box(name, size, centre_bl, panels, mat, bevel=0.07):
    """A box (Roblox size) whose faces carry the template panels; centre_bl is its centre in the part's frame."""
    hx, hy, hz = size[0] / 2, size[1] / 2, size[2] / 2
    verts, faces, uvs = [], [], []
    for key, corners in _face_corners(hx, hy, hz).items():
        x, y, w, h = panels[key]
        uv = [(x / TW, 1 - (y + h) / TH), ((x + w) / TW, 1 - (y + h) / TH), ((x + w) / TW, 1 - y / TH),
              (x / TW, 1 - y / TH)]
        base = len(verts)
        for c in corners:
            verts.append(rbx_to_bl(c) + Vector(centre_bl))
        faces.append((base, base + 1, base + 2, base + 3))
        uvs.extend(uv)
    me = bpy.data.meshes.new(name)
    me.from_pydata([tuple(v) for v in verts], [], faces)
    layer = me.uv_layers.new(name="UVMap")
    for i, loop in enumerate(me.loops):
        layer.data[i].uv = uvs[loop.vertex_index]
    me.materials.append(mat)
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    # weld the six faces into one closed box so the bevel rounds its edges (the UVs follow)
    import bmesh
    bm = bmesh.new()
    bm.from_mesh(me)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    bm.to_mesh(me)
    bm.free()
    if bevel:
        mod = ob.modifiers.new("Bevel", "BEVEL")
        mod.width = bevel
        mod.segments = 4
        mod.limit_method = "NONE"
        mod.harden_normals = False
    for p in me.polygons:
        p.use_smooth = True
    return ob


def _head_mesh(name, centre_bl, face_img, radius=0.62, height=1.22, round_r=0.26, seg=64, rings=8):
    """The classic head: an upright cylinder with rounded top and bottom edges; the face decal on its front."""
    verts, faces = [], []
    # profile from the bottom centre up the side to the top centre: (r, z)
    prof = [(0.0, -height / 2)]
    for i in range(rings + 1):
        a = -math.pi / 2 + (math.pi / 2) * i / rings
        prof.append((radius - round_r + round_r * math.cos(a), -height / 2 + round_r + round_r * math.sin(a)))
    for i in range(rings + 1):
        a = (math.pi / 2) * i / rings
        prof.append((radius - round_r + round_r * math.cos(a), height / 2 - round_r + round_r * math.sin(a)))
    prof.append((0.0, height / 2))
    for r, z in prof:
        for s in range(seg):
            t = 2 * math.pi * s / seg
            verts.append(Vector((r * math.sin(t), -r * math.cos(t), z)) + Vector(centre_bl))
    n = len(prof)
    for j in range(n - 1):
        for s in range(seg):
            a, b = j * seg + s, j * seg + (s + 1) % seg
            c, d = (j + 1) * seg + (s + 1) % seg, (j + 1) * seg + s
            faces.append((a, b, c, d))
    me = bpy.data.meshes.new(name)
    me.from_pydata([tuple(v) for v in verts], [], faces)
    me.validate()
    import bmesh
    bm = bmesh.new()
    bm.from_mesh(me)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-6)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(me)
    bm.free()
    for p in me.polygons:
        p.use_smooth = True
    # the face decal: projected straight on from the front over the head's width and height, front half only
    mat = bpy.data.materials.new(name + "_Mat")
    mat.use_nodes = True
    nt = mat.node_tree
    bsdf = nt.nodes["Principled BSDF"]
    bsdf.inputs["Roughness"].default_value = 0.55
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(tc.outputs["Object"], sep.inputs[0])
    # u = 0.5 + x / (2 r) ; v = 0.5 + (z - zc) / height  (object space; the head centre sits at centre_bl)
    def lin(inp, scale, offset):
        m = nt.nodes.new("ShaderNodeMath")
        m.operation = "MULTIPLY_ADD"
        nt.links.new(inp, m.inputs[0])
        m.inputs[1].default_value = scale
        m.inputs[2].default_value = offset
        return m.outputs[0]
    # Roblox lays the face texture 1.2 times the head's size, top edge at the head's top (measured from the catalog
    # thumbnails: the Smile's eyes sit just above the middle and its mouth near the bottom of the head)
    fw = 2 * radius * FACE_SCALE
    fh = height * FACE_SCALE
    zbot = centre_bl[2] + height / 2 - fh
    u = lin(sep.outputs["X"], 1 / fw, 0.5 - centre_bl[0] / fw)
    v = lin(sep.outputs["Z"], 1 / fh, -zbot / fh)
    comb = nt.nodes.new("ShaderNodeCombineXYZ")
    nt.links.new(u, comb.inputs[0])
    nt.links.new(v, comb.inputs[1])
    tex = nt.nodes.new("ShaderNodeTexImage")
    tex.image = _image(face_img)
    tex.interpolation = "Cubic"
    tex.extension = "CLIP"
    nt.links.new(comb.outputs[0], tex.inputs[0])
    # only where the surface faces forward (object normal y < 0)
    geo = nt.nodes.new("ShaderNodeNewGeometry")
    vt = nt.nodes.new("ShaderNodeVectorTransform")
    vt.vector_type = "NORMAL"
    vt.convert_from = "WORLD"
    vt.convert_to = "OBJECT"
    nt.links.new(geo.outputs["Normal"], vt.inputs[0])
    sn = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(vt.outputs[0], sn.inputs[0])
    front = nt.nodes.new("ShaderNodeMath")
    front.operation = "LESS_THAN"
    nt.links.new(sn.outputs["Y"], front.inputs[0])
    front.inputs[1].default_value = -0.05
    fac = nt.nodes.new("ShaderNodeMath")
    fac.operation = "MULTIPLY"
    nt.links.new(tex.outputs["Alpha"], fac.inputs[0])
    nt.links.new(front.outputs[0], fac.inputs[1])
    rgb = nt.nodes.new("ShaderNodeRGB")
    rgb.outputs[0].default_value = SKIN
    mix = nt.nodes.new("ShaderNodeMixRGB")
    nt.links.new(fac.outputs[0], mix.inputs["Fac"])
    nt.links.new(rgb.outputs[0], mix.inputs[1])
    nt.links.new(tex.outputs["Color"], mix.inputs[2])
    nt.links.new(mix.outputs[0], bsdf.inputs["Base Color"])
    me.materials.append(mat)
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    return ob


def _read_mesh_v1(path):
    """Roblox mesh version 1.00/1.01 (text): triangles of [pos][normal][uv]; 1.00 positions are double size."""
    lines = open(path).read().split("\n")
    ver = lines[0].strip()
    nums = lines[2].replace("][", " ").replace("[", "").replace("]", "").replace(",", " ").split()
    vals = [float(x) for x in nums]
    scale = 0.5 if ver == "version 1.00" else 1.0
    tris = []
    for i in range(0, len(vals), 27):
        tri = []
        for k in range(3):
            o = i + k * 9
            tri.append(((vals[o] * scale, vals[o + 1] * scale, vals[o + 2] * scale), (vals[o + 6], vals[o + 7])))
        tris.append(tri)
    return tris


def _hair(name, head_centre_bl, tex="hair_tex.png"):
    """Pal Hair on the head: its HairAttachment (0, 0.35, 0.2497) meets the R6 head's (0, 0.6, 0), so the handle
    sits at (0, 0.25, -0.2497) from the head centre; SpecialMesh scale (1, 1.05, 1)."""
    tris = _read_mesh_v1(os.path.join(HERE, "hair.mesh"))
    handle = rbx_to_bl((0.0, 0.25, -0.2497)) + Vector(head_centre_bl)
    verts, faces, uvs = [], [], []
    for tri in tris:
        base = len(verts)
        for (x, y, z), (u, v) in tri:
            verts.append(rbx_to_bl((x * 1.0, y * 1.05, z * 1.0)) + handle)
            uvs.append((u, v))   # this mesh's UVs already run bottom up (checked against the catalog look)
        faces.append((base, base + 1, base + 2))
    me = bpy.data.meshes.new(name)
    me.from_pydata([tuple(v) for v in verts], [], faces)
    layer = me.uv_layers.new(name="UVMap")
    for i, loop in enumerate(me.loops):
        layer.data[i].uv = uvs[loop.vertex_index]
    import bmesh
    bm = bmesh.new()
    bm.from_mesh(me)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    bm.to_mesh(me)
    bm.free()
    for p in me.polygons:
        p.use_smooth = True
    mat = bpy.data.materials.new(name + "_Mat")
    mat.use_nodes = True
    nt = mat.node_tree
    bsdf = nt.nodes["Principled BSDF"]
    bsdf.inputs["Roughness"].default_value = 0.6
    t = nt.nodes.new("ShaderNodeTexImage")
    t.image = _image(tex)
    t.interpolation = "Cubic"
    nt.links.new(t.outputs["Color"], bsdf.inputs["Base Color"])
    me.materials.append(mat)
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    return ob


def parts(prefix, face="face_smile.png"):
    """The six parts, each built in its joint's frame (store render JOINTS: Torso (0,0,2), Head (0,0,4),
    arms (+-1.5,0,3.8), legs (+-0.5,0,2); feet at z 0, 5 tall). Returns {name: [objects]}."""
    shirt_pants = _plastic(prefix + "TorsoMat", ["pants_tpl.png", "shirt_tpl.png"])
    shirt = _plastic(prefix + "ArmMat", ["shirt_tpl.png"])
    pants = _plastic(prefix + "LegMat", ["pants_tpl.png"])
    out = {
        "Torso": [_box(prefix + "Torso", (2, 2, 1), (0, 0, 1.0), TORSO, shirt_pants)],
        "ArmR": [_box(prefix + "ArmR", (1, 2, 1), (0, 0, -0.8), RIGHT_LIMB, shirt)],
        "ArmL": [_box(prefix + "ArmL", (1, 2, 1), (0, 0, -0.8), LEFT_LIMB, shirt)],
        "LegR": [_box(prefix + "LegR", (1, 2, 1), (0, 0, -1.0), RIGHT_LIMB, pants)],
        "LegL": [_box(prefix + "LegL", (1, 2, 1), (0, 0, -1.0), LEFT_LIMB, pants)],
    }
    head = _head_mesh(prefix + "Head", (0, 0, 0.5), face)
    hair = _hair(prefix + "Hair", (0, 0, 0.5))
    out["Head"] = [head, hair]
    return out
