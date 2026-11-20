"""Story kit (Growth, content plan v2 Lane A): build shots from the game's own Blender generators and render them
headless with the bpy pip module (Cycles CPU, since the cloud container has no EGL for Eevee).

    import story_kit as sk
    k = sk.Kit()                                   # palette material, empty scene
    cat = k.cat("Tabby", (0, 0, 0), 0)             # a rig: root Empty + hinged pieces
    k.walk(cat, (0, 0, 0), (0, -4, 0), 0, 30)      # walk cycle between frames 0 and 30
    k.camera((0, -12, 3), (0, 0, 1))
    k.render("/tmp/out/shot1", 0, 30)

Coordinates are studs, Z up. A cat faces -Y (its neck is at -Y, its tail +Y). rot is degrees about Z.
"""

import math
import os
import sys

B = "/home/user/Cat-Cafe/assets/cat-cafe/blender"
if B not in sys.path:
    sys.path.insert(0, B)

import bpy  # noqa: E402
from mathutils import Euler, Matrix, Vector  # noqa: E402

import build_all  # noqa: E402
import cats  # noqa: E402
import common  # noqa: E402
import palette  # noqa: E402

HEAD_KIDS = ("Eye1", "Eye2", "EarL", "EarR")


class Rig:
    def __init__(self, root, pieces, asset):
        self.root, self.p, self.asset = root, pieces, asset

    def piece(self, name):
        return self.p.get(name)


class Kit:
    def __init__(self, res=(720, 1280), fps=15, samples=8):
        common.reset_scene()
        os.makedirs("/tmp/sk", exist_ok=True)
        png = "/tmp/sk/" + palette.TEXTURE_NAME + ".png"
        palette.write_palette_png(png)
        self.mat = common.palette_material(png)
        self.assets = build_all.all_assets()
        self.built = {}
        self.copies = []
        sc = self.sc = bpy.context.scene
        sc.render.engine = "CYCLES"
        sc.cycles.device = "CPU"
        sc.cycles.samples = samples
        sc.cycles.use_denoising = True
        sc.cycles.max_bounces = 4
        sc.cycles.diffuse_bounces = 2
        sc.cycles.glossy_bounces = 1
        sc.cycles.transmission_bounces = 2
        sc.render.use_persistent_data = True
        sc.render.resolution_x, sc.render.resolution_y = res
        sc.render.resolution_percentage = 100
        sc.render.fps = fps
        sc.render.image_settings.file_format = "PNG"
        sc.view_settings.view_transform = "Standard"
        sc.view_settings.look = "None"
        w = bpy.data.worlds.new("World")
        sc.world = w
        w.use_nodes = True
        self.bg = w.node_tree.nodes.get("Background")
        self.sky((0.75, 0.85, 1.0), 0.7)
        cd = bpy.data.cameras.new("_Cam")
        cd.lens = 32
        cd.clip_start = 0.05
        cd.clip_end = 2000
        self.cam = bpy.data.objects.new("_Cam", cd)
        sc.collection.objects.link(self.cam)
        sc.camera = self.cam
        self.target = bpy.data.objects.new("_CamTarget", None)
        sc.collection.objects.link(self.target)
        con = self.cam.constraints.new("TRACK_TO")
        con.target = self.target
        con.track_axis = "TRACK_NEGATIVE_Z"
        con.up_axis = "UP_Y"
        self._emit = {}

    # ------------------------------------------------------------------ assets
    def asset(self, name):
        if name not in self.built:
            objs = self.assets[name][0](self.mat)
            for ob in objs:
                ob.hide_render = True
                ob.hide_viewport = True
            self.built[name] = objs
        return self.built[name]

    def place(self, name, loc=(0, 0, 0), rot=0.0, scale=1.0, skip_glass=True):
        """Copies of every object of an asset under one root Empty. Head pieces ride the Head copy, props the piece
        they ride, so turning a piece turns what rides it."""
        src = self.asset(name)
        root = bpy.data.objects.new("_r_" + name, None)
        self.sc.collection.objects.link(root)
        pieces = {}
        for ob in src:
            if skip_glass and ob.name.endswith("_Glass"):
                continue
            c = ob.copy()
            c.hide_render = False
            c.hide_viewport = False
            self.sc.collection.objects.link(c)
            suffix = ob.name[len(name) + 1:] if ob.name.startswith(name + "_") else ""
            pieces[suffix or "Root"] = c
            self.copies.append(c)
        local = {s: c.matrix_basis.copy() for s, c in pieces.items()}   # sources have no parent: basis = world
        for suffix, c in pieces.items():
            parent, ps = root, None
            if suffix in HEAD_KIDS and "Head" in pieces:
                ps = "Head"
            elif c.get("rides") and c["rides"] in pieces:
                ps = c["rides"]
            if ps:
                parent = pieces[ps]
            c.parent = parent
            c.matrix_parent_inverse = Matrix.Identity(4)
            c.matrix_basis = (local[ps].inverted() @ local[suffix]) if ps else local[suffix]
        root.location = loc
        root.rotation_euler = (0, 0, math.radians(rot))
        root.scale = (scale, scale, scale)
        self.copies.append(root)
        return Rig(root, pieces, name)

    def cat(self, name, loc=(0, 0, 0), rot=0.0, body="walk", scale=1.0):
        return self.place(f"CatCafe_Cat_{name}{cats.SUFFIX[body]}", loc, rot, scale)

    def clear(self):
        for ob in self.copies:
            try:
                bpy.data.objects.remove(ob, do_unlink=True)
            except ReferenceError:
                pass
        self.copies = []
        for ob in list(self.sc.objects):
            if ob.name.startswith("_fx") or ob.name.startswith("_lt"):
                bpy.data.objects.remove(ob, do_unlink=True)
        self.cam.animation_data_clear()
        self.target.animation_data_clear()

    # ------------------------------------------------------------------ simple geometry
    def box(self, center, size, swatch):
        b = common.Builder()
        b.box(center, size, swatch, bevel=False)
        ob = b.finalize("_fxbox", self.mat)
        self.copies.append(ob)
        return ob

    def emissive(self, rgb, strength=6.0):
        key = (tuple(round(v, 3) for v in rgb), strength)
        if key not in self._emit:
            m = bpy.data.materials.new("_emit")
            m.use_nodes = True
            nt = m.node_tree
            for n in list(nt.nodes):
                nt.nodes.remove(n)
            out = nt.nodes.new("ShaderNodeOutputMaterial")
            em = nt.nodes.new("ShaderNodeEmission")
            em.inputs["Color"].default_value = (*rgb, 1)
            em.inputs["Strength"].default_value = strength
            nt.links.new(em.outputs[0], out.inputs[0])
            self._emit[key] = m
        return self._emit[key]

    def glow_ball(self, loc, radius, rgb, strength=6.0):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=radius, location=loc, segments=24, ring_count=12)
        ob = bpy.context.active_object
        ob.name = "_fxglow"
        ob.data.materials.append(self.emissive(rgb, strength))
        self.copies.append(ob)
        return ob

    def ring(self, loc, radius, rgb, strength=6.0, thick=0.08):
        bpy.ops.mesh.primitive_torus_add(major_radius=radius, minor_radius=thick, location=loc)
        ob = bpy.context.active_object
        ob.name = "_fxring"
        ob.data.materials.append(self.emissive(rgb, strength))
        self.copies.append(ob)
        return ob

    # ------------------------------------------------------------------ lights and sky
    def sky(self, rgb, strength=0.7):
        self.bg.inputs["Color"].default_value = (*rgb, 1)
        self.bg.inputs["Strength"].default_value = strength

    def sun(self, energy=3.0, rgb=(1.0, 0.94, 0.86), rot=(50, -15, 35)):
        ld = bpy.data.lights.new("_lt_sun", "SUN")
        ld.energy = energy
        ld.angle = math.radians(6)
        ld.color = rgb
        ob = bpy.data.objects.new("_lt_sun", ld)
        ob.rotation_euler = tuple(math.radians(a) for a in rot)
        self.sc.collection.objects.link(ob)
        return ob

    def point(self, loc, energy=600, rgb=(1.0, 0.85, 0.65), size=0.5):
        ld = bpy.data.lights.new("_lt_pt", "POINT")
        ld.energy = energy
        ld.color = rgb
        ld.shadow_soft_size = size
        ob = bpy.data.objects.new("_lt_pt", ld)
        ob.location = loc
        self.sc.collection.objects.link(ob)
        return ob

    # ------------------------------------------------------------------ keyframes
    @staticmethod
    def key(ob, path, frame, value=None, interp="BEZIER"):
        if value is not None:
            setattr(ob, path, value)
        ob.keyframe_insert(data_path=path, frame=frame)
        if ob.animation_data and ob.animation_data.action:
            for fc in _fcurves(ob):
                if fc.data_path == path:
                    for kp in fc.keyframe_points:
                        if int(kp.co[0]) == int(frame):
                            kp.interpolation = interp

    def move(self, rig_or_ob, frames_locs, interp="BEZIER"):
        ob = rig_or_ob.root if isinstance(rig_or_ob, Rig) else rig_or_ob
        for f, loc in frames_locs:
            self.key(ob, "location", f, Vector(loc), interp)

    def turn(self, rig_or_ob, frames_degs, interp="BEZIER"):
        ob = rig_or_ob.root if isinstance(rig_or_ob, Rig) else rig_or_ob
        for f, d in frames_degs:
            self.key(ob, "rotation_euler", f, Euler((0, 0, math.radians(d))), interp)

    def rot_piece(self, rig, piece, frames_xyz, interp="BEZIER"):
        ob = rig.piece(piece)
        if ob is None:
            return
        base = ob.get("_rest")
        if base is None:
            ob["_rest"] = list(ob.rotation_euler)
            base = ob["_rest"]
        for f, (x, y, z) in frames_xyz:
            self.key(ob, "rotation_euler", f, Euler((base[0] + math.radians(x), base[1] + math.radians(y),
                                                     base[2] + math.radians(z))), interp)

    def scale_key(self, ob, frames_s, interp="BEZIER"):
        for f, s in frames_s:
            v = s if isinstance(s, (tuple, list)) else (s, s, s)
            self.key(ob, "scale", f, Vector(v), interp)

    def walk(self, rig, a, b, f0, f1, step=4, swing=28, bob=0.06):
        """Walk from a to b between f0 and f1: legs swing in diagonal pairs every `step` frames, body bobs."""
        self.move(rig, [(f0, a), (f1, b)], "LINEAR")
        sign = 1
        for f in range(f0, f1 + 1, step):
            for leg, s in (("LegF1", 1), ("LegB2", 1), ("LegF2", -1), ("LegB1", -1)):
                self.rot_piece(rig, leg, [(f, (swing * s * sign, 0, 0))])
            body = rig.piece("Body")
            if body is not None:
                self.rot_piece(rig, "Head", [(f, (3 * sign, 0, 0))])
            sign = -sign
        for leg in ("LegF1", "LegF2", "LegB1", "LegB2"):
            self.rot_piece(rig, leg, [(f1 + 2, (0, 0, 0))])
        # bob on the root's z through a second empty would fight `move`; bob the Body piece instead
        body = rig.piece("Body")
        if body is not None:
            z0 = body.location.z
            for i, f in enumerate(range(f0, f1 + 1, step // 2 or 1)):
                self.key(body, "location", f, Vector((body.location.x, body.location.y, z0 + (bob if i % 2 else 0))))
            self.key(body, "location", f1 + 2, Vector((body.location.x, body.location.y, z0)))

    def wag(self, rig, f0, f1, period=6, amp=25):
        s = 1
        for f in range(f0, f1 + 1, period // 2):
            self.rot_piece(rig, "Tail", [(f, (0, 0, amp * s))])
            s = -s

    def hop(self, rig, f, height=1.2, dur=8):
        loc = Vector(rig.root.location)
        for fc in _fcurves(rig.root):
            if fc.data_path == "location":
                loc = Vector([_eval(rig.root, "location", i, f) for i in range(3)])
                break
        self.move(rig, [(f, loc), (f + dur // 2, loc + Vector((0, 0, height))), (f + dur, loc)])

    def camera(self, frames_pos, frames_look=None, lens=None):
        """frames_pos: [(frame, (x,y,z)), ...] or one (x,y,z). frames_look likewise for the target."""
        if isinstance(frames_pos[0], (int, float)):
            frames_pos = [(0, frames_pos)]
        for f, p in frames_pos:
            self.key(self.cam, "location", f, Vector(p))
        if frames_look is not None:
            if isinstance(frames_look[0], (int, float)):
                frames_look = [(0, frames_look)]
            for f, p in frames_look:
                self.key(self.target, "location", f, Vector(p))
        if lens:
            if isinstance(lens, (int, float)):
                self.cam.data.lens = lens
            else:
                for f, l in lens:
                    self.cam.data.lens = l
                    self.cam.data.keyframe_insert("lens", frame=f)

    # ------------------------------------------------------------------ render
    def render(self, out_dir, f0, f1, still=None):
        os.makedirs(out_dir, exist_ok=True)
        self.sc.frame_start, self.sc.frame_end = f0, f1
        if still is not None:
            self.sc.frame_set(still)
            self.sc.render.filepath = os.path.join(out_dir, "still.png")
            bpy.ops.render.render(write_still=True)
            return
        self.sc.render.filepath = os.path.join(out_dir, "f_")
        bpy.ops.render.render(animation=True)


def _fcurves(ob):
    ad = ob.animation_data
    if not ad or not ad.action:
        return []
    act = ad.action
    if hasattr(act, "fcurves") and len(getattr(act, "fcurves", [])):
        return list(act.fcurves)
    out = []                                       # Blender 5 layered actions
    for layer in getattr(act, "layers", []):
        for strip in layer.strips:
            for bag in strip.channelbags:
                out += list(bag.fcurves)
    return out


def _eval(ob, path, index, frame):
    for fc in _fcurves(ob):
        if fc.data_path == path and fc.array_index == index:
            return fc.evaluate(frame)
    return getattr(ob, path)[index]
