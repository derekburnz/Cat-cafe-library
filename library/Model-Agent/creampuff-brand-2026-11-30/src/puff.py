"""Creampuff Games mascot: a cream puff with cat ears. Renders on a clear film.
Run: python puff.py out.png size  env: AZ (deg), EL (deg), EARS=1, FACE=1, S (samples), TILT (cap tilt deg)"""
import math
import os
import sys

import bpy
from mathutils import Vector

OUT = os.path.abspath(sys.argv[1])
SIZE = int(sys.argv[2])
E = lambda n, d: float(os.environ.get(n, d))
C = lambda n, d: tuple(float(x) for x in os.environ.get(n, d).split(","))

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene


def mat(name, base, rough=0.5, sss=0.0, noise=None, spec=0.4, coat=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    p = nt.nodes["Principled BSDF"]
    p.inputs["Roughness"].default_value = rough
    p.inputs["Specular IOR Level"].default_value = spec
    p.inputs["Coat Weight"].default_value = coat
    if sss:
        p.inputs["Subsurface Weight"].default_value = sss
        p.inputs["Subsurface Radius"].default_value = (0.5, 0.35, 0.25)
        p.inputs["Subsurface Scale"].default_value = 0.08
    if noise:
        # noise: (scale, dark, light) baked colour variation for the pastry crust
        tc = nt.nodes.new("ShaderNodeTexCoord")
        nz = nt.nodes.new("ShaderNodeTexNoise")
        nz.inputs["Scale"].default_value = noise[0]
        nz.inputs["Detail"].default_value = 6
        nz.inputs["Roughness"].default_value = 0.6
        cr = nt.nodes.new("ShaderNodeValToRGB")
        cr.color_ramp.elements[0].position = 0.38
        cr.color_ramp.elements[0].color = (*noise[1], 1)
        cr.color_ramp.elements[1].position = 0.62
        cr.color_ramp.elements[1].color = (*noise[2], 1)
        nt.links.new(tc.outputs["Object"], nz.inputs["Vector"])
        nt.links.new(nz.outputs["Fac"], cr.inputs["Fac"])
        nt.links.new(cr.outputs["Color"], p.inputs["Base Color"])
        if name == "Cap" and E("DUST", "1"):
            geo = nt.nodes.new("ShaderNodeNewGeometry")
            sep = nt.nodes.new("ShaderNodeSeparateXYZ")
            nt.links.new(geo.outputs["Normal"], sep.inputs["Vector"])
            n2 = nt.nodes.new("ShaderNodeTexNoise")
            n2.inputs["Scale"].default_value = 60
            n2.inputs["Detail"].default_value = 2
            nt.links.new(tc.outputs["Object"], n2.inputs["Vector"])
            r2 = nt.nodes.new("ShaderNodeValToRGB")
            r2.color_ramp.elements[0].position = 0.55
            r2.color_ramp.elements[1].position = 0.62
            nt.links.new(n2.outputs["Fac"], r2.inputs["Fac"])
            up = nt.nodes.new("ShaderNodeMapRange")
            up.inputs["From Min"].default_value = 0.55
            up.inputs["From Max"].default_value = 0.9
            nt.links.new(sep.outputs["Z"], up.inputs["Value"])
            mm = nt.nodes.new("ShaderNodeMath")
            mm.operation = "MULTIPLY"
            nt.links.new(r2.outputs["Color"], mm.inputs[0])
            nt.links.new(up.outputs["Result"], mm.inputs[1])
            mx = nt.nodes.new("ShaderNodeMix")
            mx.data_type = "RGBA"
            nt.links.new(mm.outputs["Value"], mx.inputs["Factor"])
            nt.links.new(cr.outputs["Color"], mx.inputs[6])
            mx.inputs[7].default_value = (0.97, 0.95, 0.92, 1)
            nt.links.new(mx.outputs[2], p.inputs["Base Color"])
    else:
        p.inputs["Base Color"].default_value = (*base, 1)
    return m


def displaced_sphere(name, r, sz, strength, scale, seed, m):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=96, ring_count=48, radius=r)
    ob = bpy.context.object
    ob.name = name
    ob.scale = (1, 1, sz)
    bpy.ops.object.transform_apply(scale=True)
    tex = bpy.data.textures.new(name + "_t", "VORONOI")
    tex.noise_scale = scale
    tex.distance_metric = "DISTANCE"
    tex.noise_intensity = 1.0
    tex2 = bpy.data.textures.new(name + "_c", "CLOUDS")
    tex2.noise_scale = scale * 0.6
    tex2.noise_depth = 3
    d = ob.modifiers.new("D", "DISPLACE")
    d.texture = tex
    d.strength = -strength
    d.mid_level = 0.0
    d.texture_coords = "LOCAL"
    d2 = ob.modifiers.new("D2", "DISPLACE")
    d2.texture = tex2
    d2.strength = strength * 0.9
    d2.texture_coords = "LOCAL"
    s = ob.modifiers.new("S", "SMOOTH")
    s.factor = 0.6
    s.iterations = 2
    ob.data.materials.append(m)
    bpy.ops.object.shade_smooth()
    tex.intensity = 1.0
    return ob


crust = mat("Crust", None, rough=0.55, sss=0.05, noise=(2.2, (0.50, 0.22, 0.05), (0.86, 0.52, 0.17)), coat=0.15)
cap_m = mat("Cap", None, rough=E("CAPROUGH", "0.6"), sss=0.05, noise=(2.2, C("CAPDARK", "0.55,0.25,0.06"), C("CAPLIGHT", "0.90,0.57,0.20")), coat=E("CAPCOAT", "0.15"))
cream = mat("Cream", C("CREAM", "0.98,0.95,0.88"), rough=0.35, sss=0.35, spec=0.5)
pink = mat("Pink", (1.0, 0.55, 0.62), rough=0.5, sss=0.2)
black = mat("Eye", (0.02, 0.015, 0.02), rough=0.08, spec=0.8, coat=1.0)
white = mat("Glint", (1, 1, 1), rough=0.2)
white.node_tree.nodes["Principled BSDF"].inputs["Emission Color"].default_value = (1, 1, 1, 1)
white.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 2.0
sugar = mat("Sugar", (1, 1, 1), rough=0.9)

# base shell, flat bottom
base = displaced_sphere("Base", 1.0, 0.62, 0.06, 0.45, 1, crust)
base.location = (0, 0, 0.3)
bpy.ops.object.convert(target="MESH")
bpy.ops.object.mode_set(mode="EDIT")
bpy.ops.mesh.select_all(action="SELECT")
bpy.ops.mesh.bisect(plane_co=(0, 0, 0.0), plane_no=(0, 0, 1), clear_inner=True, use_fill=True)
bpy.ops.object.mode_set(mode="OBJECT")
bpy.ops.object.shade_smooth()

# piped cream ring: star tip profile swept round a wavy circle
prof = bpy.data.curves.new("Tip", "CURVE")
prof.dimensions = "2D"
sp = prof.splines.new("POLY")
n = 16
pts = []
for i in range(n):
    a = 2 * math.pi * i / n
    rr = 0.15 if i % 2 == 0 else 0.11
    pts.append((rr * math.cos(a), rr * math.sin(a)))
sp.points.add(len(pts) - 1)
for p_, (x, y) in zip(sp.points, pts):
    p_.co = (x, y, 0, 1)
sp.use_cyclic_u = True
tip = bpy.data.objects.new("Tip", prof)
sc.collection.objects.link(tip)

path = bpy.data.curves.new("Ring", "CURVE")
path.dimensions = "3D"
ps = path.splines.new("POLY")
m_ = 220
ps.points.add(m_ - 1)
R = 0.84
for i, p_ in enumerate(ps.points):
    a = 2 * math.pi * i / m_
    # a gentle rosette: radius and height wobble like piped swirls
    rr = R + 0.04 * math.sin(a * 9)
    z = 0.62 + 0.05 * math.cos(a * 9)
    p_.co = (rr * math.cos(a), rr * math.sin(a), z, 1)
ps.use_cyclic_u = True
path.twist_mode = "Z_UP"
path.bevel_mode = "OBJECT"
path.bevel_object = tip
path.use_fill_caps = True
path.resolution_u = 4
ring = bpy.data.objects.new("Cream", path)
sc.collection.objects.link(ring)
ring.data.materials.append(cream)
# fill the middle so no gap shows under the cap
bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, radius=0.86, location=(0, 0, 0.64))
fill = bpy.context.object
fill.scale = (1, 1, 0.28)
fill.data.materials.append(cream)
bpy.ops.object.shade_smooth()

# cap
TILT = math.radians(E("TILT", "-9"))
cap = displaced_sphere("Cap", 0.92, 0.55, 0.06, 0.45, 2, cap_m)
bpy.ops.object.convert(target="MESH")
bpy.ops.object.mode_set(mode="EDIT")
bpy.ops.mesh.select_all(action="SELECT")
bpy.ops.mesh.bisect(plane_co=(0, 0, -0.05), plane_no=(0, 0, 1), clear_inner=True, use_fill=True)
bpy.ops.object.mode_set(mode="OBJECT")
bpy.ops.object.shade_smooth()
cap.location = (0.02, 0.02, 0.86)
cap.rotation_euler = (TILT, 0, 0)

parts = [base, ring, fill, cap]

if E("EARS", "1"):
    for sx in (-1, 1):
        bpy.ops.mesh.primitive_cone_add(vertices=48, radius1=0.28, radius2=0.06, depth=0.44)
        ear = bpy.context.object
        ear.scale = (1, 0.8, 1)
        bpy.ops.object.transform_apply(scale=True)
        b = ear.modifiers.new("B", "BEVEL")
        b.width = 0.04
        b.segments = 4
        ear.modifiers.new("S", "SUBSURF").levels = 2
        ear.data.materials.append(cap_m)
        bpy.ops.object.shade_smooth()
        bpy.ops.mesh.primitive_cone_add(vertices=48, radius1=0.15, radius2=0.02, depth=0.3)
        inner = bpy.context.object
        inner.scale = (1, 0.35, 1)
        inner.location = (0, -0.15, -0.04)
        inner.data.materials.append(pink)
        inner.modifiers.new("S", "SUBSURF").levels = 2
        bpy.ops.object.shade_smooth()
        inner.parent = ear
        ear.location = (sx * 0.45, -0.05, 1.33)
        ear.rotation_euler = (TILT * 0.8, sx * math.radians(-22), 0)
        parts += [ear]

if E("FACE", "1"):
    # face on the front of the base, under the cream (front is -Y)
    for sx in (-1, 1):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=0.1)
        eye = bpy.context.object
        eye.scale = (0.9, 0.45, 1.15)
        eye.location = (sx * 0.3, -0.92, 0.33)
        eye.rotation_euler = (0, 0, sx * math.radians(14))
        eye.data.materials.append(black)
        bpy.ops.object.shade_smooth()
        bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=8, radius=0.032)
        g = bpy.context.object
        g.location = (sx * 0.3 + 0.03, -0.965, 0.38)
        g.data.materials.append(white)
        bpy.ops.object.shade_smooth()
        # blush
        bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=12, radius=0.09)
        bl = bpy.context.object
        bl.scale = (1.3, 0.25, 0.7)
        bl.location = (sx * 0.5, -0.83, 0.2)
        bl.rotation_euler = (0, 0, sx * math.radians(32))
        bl.data.materials.append(pink)
        bpy.ops.object.shade_smooth()
    # little w mouth: two tori arcs
    for sx in (-1, 1):
        bpy.ops.mesh.primitive_torus_add(major_radius=0.05, minor_radius=0.014, major_segments=32, minor_segments=8)
        mo = bpy.context.object
        mo.rotation_euler = (math.radians(90), 0, 0)
        mo.location = (sx * 0.05, -0.965, 0.2)
        mo.data.materials.append(black)
        # keep the lower half only
        bpy.ops.object.mode_set(mode="EDIT")
        bpy.ops.mesh.select_all(action="SELECT")
        bpy.ops.mesh.bisect(plane_co=(0, 0, 0.2), plane_no=(0, 0, 1), clear_outer=True)
        bpy.ops.object.mode_set(mode="OBJECT")

# powdered sugar specks on the cap
import random  # noqa: E402

random.seed(3)
bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=0.012)
speck = bpy.context.object
speck.data.materials.append(sugar)
for i in range(int(E("SUGAR", "0"))):
    u = random.random() * 2 * math.pi
    v = math.acos(random.uniform(0.25, 1.0))
    x = 0.92 * math.sin(v) * math.cos(u)
    y = 0.92 * math.sin(v) * math.sin(u)
    z = 0.92 * 0.55 * math.cos(v) + 0.07
    o = speck.copy()
    o.location = Vector((x, y, z))
    o.parent = cap
    sc.collection.objects.link(o)
bpy.data.objects.remove(speck)

# camera
AZ, EL = math.radians(E("AZ", "-18")), math.radians(E("EL", "16"))
c = Vector((0, 0, 0.72))
dist = E("DIST", "7.2")
cam_d = bpy.data.cameras.new("C")
cam_d.lens = E("LENS", "85")
cam = bpy.data.objects.new("C", cam_d)
sc.collection.objects.link(cam)
cam.location = c + Vector((math.sin(AZ) * math.cos(EL), -math.cos(AZ) * math.cos(EL), math.sin(EL))) * dist
cam.rotation_euler = (c - cam.location).to_track_quat("-Z", "Y").to_euler()
sc.camera = cam


def light(kind, loc, energy, rgb, size=1.0):
    L = bpy.data.lights.new("L", kind)
    L.energy = energy
    L.color = rgb
    if kind == "AREA":
        L.size = size
    o = bpy.data.objects.new("L", L)
    sc.collection.objects.link(o)
    o.location = loc
    o.rotation_euler = (c - Vector(loc)).to_track_quat("-Z", "Y").to_euler()


light("AREA", (-3.5, -4.5, 4.5), 420, (1.0, 0.95, 0.88), 4)
light("AREA", (4.5, -3.0, 1.5), 140, (1.0, 0.85, 0.8), 4)
light("AREA", (1.5, 4.5, 4.0), 600, (1.0, 0.9, 0.75), 2.5)
light("AREA", (-3.5, 3.0, 2.0), 260, (0.85, 0.9, 1.0), 2.5)
w = bpy.data.worlds.new("W")
sc.world = w
w.use_nodes = True
w.node_tree.nodes["Background"].inputs["Color"].default_value = (1.0, 0.9, 0.8, 1)
w.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.35

# soft contact shadow catcher
if E("SHADOW", "1"):
    bpy.ops.mesh.primitive_plane_add(size=20)
    pl = bpy.context.object
    pl.is_shadow_catcher = True

sc.render.engine = "CYCLES"
sc.cycles.device = "CPU"
sc.cycles.samples = int(E("S", "64"))
sc.cycles.use_denoising = True
sc.render.film_transparent = True
sc.render.resolution_x = SIZE
sc.render.resolution_y = int(SIZE * E("ASPECT", "1"))
sc.view_settings.view_transform = "Standard"
sc.view_settings.look = "Medium High Contrast"
sc.render.filepath = OUT
bpy.ops.render.render(write_still=True)
print("WROTE", OUT)
