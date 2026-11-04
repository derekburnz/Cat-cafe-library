"""Store page renders, set 2 (2026-11-02): the features added since the 10-28 set.

Run: ../.venv-bpy/bin/python render_store2.py [shot ...] [--samples N]
Shots: rainbow, orders, cannon, lucky. Each writes raw/<shot>_16x9.png; rainbow also writes a mask of the rainbow cat.
"""

import math
import os
import sys

_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "render_store.py")).read()
exec(_src.split("def shot_peek")[0])

import cats  # noqa: E402
import poses  # noqa: E402

HUES = [(255, 72, 88), (255, 150, 48), (255, 222, 60), (84, 214, 112), (72, 182, 255), (168, 108, 255)]


def srgb(c):
    def f(v):
        v /= 255.0
        return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4
    return tuple(f(v) for v in c)


def rainbow_coat(objs, start, end, bands=1.0, glow=0.35):
    """The F99 coat: six hues from nose to tail, the coat's own stripes still showing as darker bands. Eyes keep."""
    a, b = Vector(start), Vector(end)
    d = b - a
    step = d / d.length_squared * bands
    mats = {}
    for ob in objs:
        if ob.type != "MESH" or ob.name.split(".")[0].endswith(("_Eye1", "_Eye2")):
            continue
        for i, slot in enumerate(ob.material_slots):
            src = slot.material
            if src is None:
                continue
            if src.name not in mats:
                m = src.copy()
                m.name = "_s_rainbow_" + src.name
                nt = m.node_tree
                bsdf = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
                link = next((lk for lk in nt.links if lk.to_node == bsdf and lk.to_socket.name == "Base Color"), None)
                geo = nt.nodes.new("ShaderNodeNewGeometry")
                sub = nt.nodes.new("ShaderNodeVectorMath")
                sub.operation = "SUBTRACT"
                sub.inputs[1].default_value = a
                dot = nt.nodes.new("ShaderNodeVectorMath")
                dot.operation = "DOT_PRODUCT"
                dot.inputs[1].default_value = step
                fr = nt.nodes.new("ShaderNodeMath")
                fr.operation = "FRACT"
                ramp = nt.nodes.new("ShaderNodeValToRGB")
                el = ramp.color_ramp.elements
                el[0].position, el[0].color = 0.0, (*srgb(HUES[0]), 1)
                el[-1].position, el[-1].color = 1.0, (*srgb(HUES[0]), 1)
                for k in range(1, len(HUES)):
                    e = el.new(k / len(HUES))
                    e.color = (*srgb(HUES[k]), 1)
                nt.links.new(geo.outputs["Position"], sub.inputs[0])
                nt.links.new(sub.outputs[0], dot.inputs[0])
                nt.links.new(dot.outputs["Value"], fr.inputs[0])
                nt.links.new(fr.outputs[0], ramp.inputs[0])
                colour = ramp.outputs["Color"]
                if link is not None:
                    bw = nt.nodes.new("ShaderNodeRGBToBW")
                    mr = nt.nodes.new("ShaderNodeMapRange")
                    mr.inputs["From Min"].default_value = 0.08
                    mr.inputs["From Max"].default_value = 0.75
                    mr.inputs["To Min"].default_value = 0.5
                    mr.inputs["To Max"].default_value = 1.0
                    mul = nt.nodes.new("ShaderNodeMix")
                    mul.data_type = "RGBA"
                    mul.blend_type = "MULTIPLY"
                    mul.inputs["Factor"].default_value = 1.0
                    nt.links.new(link.from_socket, bw.inputs[0])
                    nt.links.new(bw.outputs[0], mr.inputs["Value"])
                    nt.links.new(ramp.outputs["Color"], mul.inputs[6])
                    nt.links.new(mr.outputs["Result"], mul.inputs[7])
                    colour = mul.outputs[2]
                nt.links.new(colour, bsdf.inputs["Base Color"])
                nt.links.new(ramp.outputs["Color"], bsdf.inputs["Emission Color"])
                bsdf.inputs["Emission Strength"].default_value = glow
                if "Roughness" in bsdf.inputs and not bsdf.inputs["Roughness"].is_linked:
                    bsdf.inputs["Roughness"].default_value = 0.35
                mats[src.name] = m
            if ob.data.users > 1:
                ob.data = ob.data.copy()
            ob.material_slots[i].link = "OBJECT"
            ob.material_slots[i].material = mats[src.name]


def dress(cat, cat_objs, pieces):
    """The role outfit pieces in their slots on a placed sitting cat (accessories.slots, as in the game)."""
    spec = cats.ROSTER[cats.parse("CatCafe_" + cat)[0]]
    built = {}
    for n in pieces:
        get("Accessory_" + n)
        built["CatCafe_Accessory_" + n] = BUILT["CatCafe_Accessory_" + n]
    out = poses.accessory_copies(built, cat_objs, spec, "sit", pieces)
    for ob in out:
        ob.name = "_s_" + ob.name
    PLACED.extend(out)
    bpy.context.view_layer.update()
    return out


def mask_render(name, res, keep):
    """Only `keep` visible, flat white, for the 2D glow and outline."""
    hidden = []
    for ob in bpy.data.objects:
        if ob.type == "MESH" and not ob.hide_render and ob not in keep:
            ob.hide_render = True
            hidden.append(ob)
    path = render(name, res, transparent=True, samples=4)
    for ob in hidden:
        ob.hide_render = False
    return path


def shot_rainbow():
    """The F99 rainbow coat on the crate, glowing, with Gold and a Common cat to show it beats them."""
    place("Alley_Crate", (0, 0, 0), 6)
    hero = place("Cat_Tabby_Sit", (0, 0, 1.5), 0, 1.3)
    lo, hi = wbounds(hero)
    rainbow_coat(hero, (0, lo.y, hi.z + 0.12), (0, hi.y * 0.3, lo.z + 0.1), bands=1.0, glow=0.5)
    place("Cat_Tabby_Gold_Sit", (-2.25, -0.9, 0), 46)
    place("Cat_Ginger_Sit", (2.25, -0.9, 0), -46)
    place("Prop_TipPile", (-0.95, -1.4, 0), 20)
    place("Prop_FishCoin", (0.95, -1.35, 0.0), -20, 0.38)
    catcher()
    softboxes(4.0, (1.0, 0.95, 0.88))
    lights_around((0, 0, 1.8), key=300, fill=120, rim=420, warm=(1.0, 0.95, 0.9), r=7)
    camera((0, -10.6, 1.9), (0, 0, 2.05), lens=50)
    render("rainbow_16x9", (1920, 1080), world=(0.95, 0.92, 1.0), world_strength=0.45)
    mask_render("rainbow_mask_16x9", (1920, 1080), hero)


def shot_orders():
    """F90: the Barista at the machine, a waiter cat trotting a Rainbow Cake to a waiting customer."""
    slab((0, 3.1, 5.5), (40, 0.4, 11), "cream")
    slab((0, -3, -0.1), (40, 16, 0.2), "floor_tile")
    slab((-6.4, 2.85, 3.9), (3.6, 0.1, 3.0), "offwhite")
    slab((-6.4, 2.78, 3.9), (3.3, 0.06, 2.7), "puddle")
    place("Furniture_Counter", (1.9, 1.3, 0))
    place("Furniture_EspressoMachine_L3", (3.9, 1.5, 3.0), -8)
    place("Decor_MenuBoard", (1.2, 2.9, 3.9))
    place("Decor_PlantPot", (6.2, 1.4, 0))
    barista = place("Cat_Tabby_Sit", (2.2, 1.0, 3.0), 18, 1.1)
    dress("Cat_Tabby_Sit", barista, ("Apron", "BaristaCap"))
    place("Furniture_TableRound", (-3.3, -0.9, 0))
    place("Decor_Cup", (-3.7, -1.1, 2.6))
    place("Furniture_Chair", (-4.95, -0.2, 0), 62)
    place("NPC_Customer_B_Sit", (-4.95, -0.2, 0), 62)
    waiter = place("Cat_Ginger", (-0.9, -2.1, 0), -58, 1.1)
    wl, wh = wbounds(waiter, "_Head")
    tray_at = ((wl.x + wh.x) / 2, (wl.y + wh.y) / 2, wh.z - 0.02)
    place("Menu_Tray", tray_at, -58, 0.8)
    place("Menu_RainbowCake", (tray_at[0], tray_at[1], tray_at[2] + 0.2), -20, 0.62)
    light("POINT", (-3.3, -0.9, 6.5), 240, (1.0, 0.85, 0.68), size=0.5)
    light("POINT", (1.8, -1.5, 7.0), 240, (1.0, 0.88, 0.72), size=0.5)
    light("AREA", (-2, -12, 6), 760, (1.0, 0.95, 0.9), size=12, target=(0, 0, 2))
    camera((-1.0, -11.6, 2.7), (-0.7, 0.0, 2.25), lens=40)
    render("orders_16x9", (1920, 1080), transparent=False, world=(1.0, 0.95, 0.9), world_strength=0.5)


def shot_cannon():
    """F84: the Town Square's Cat Cannon from below, barrel up toward the sky, cats watching from the deck."""
    place("Square_Cannon", (0, 0, 0), -28)
    place("Cat_Tuxedo_Sit", (-5.6, -4.4, 0.9), 35, 1.15)
    place("Cat_Ginger_Sit", (4.9, -5.0, 0.9), -30, 1.15)
    catcher(0.0, 120)
    softboxes(1.6)
    light("SUN", (0, 0, 30), 3.2, (1.0, 0.95, 0.86), size=3, rot=(40, 10, -30))
    light("AREA", (2, -22, 6), 1800, (0.92, 0.95, 1.0), size=16, target=(0, 0, 5))
    camera((3.2, -23.5, 2.4), (0.2, 0.0, 6.6), lens=40)
    render("cannon_16x9", (1920, 1080), world=(0.8, 0.9, 1.0), world_strength=0.7)


def shot_lucky():
    """F88: the gold Lucky Cat statue up close, paw raised, with two cats and the coins it brings."""
    place("Plot_LuckyCat_4", (0, 0, 0), -8, 1.0)
    place("Cat_Siamese_Sit", (-1.55, -0.9, 0), 32, 0.62)
    place("Cat_Calico_Sit", (1.6, -0.95, 0), -34, 0.62)
    place("Prop_FishCoin", (-0.55, -1.25, 0.0), 25, 0.22)
    place("Prop_TipPile", (0.65, -1.3, 0), -15, 0.6)
    catcher()
    softboxes(4.0, (1.0, 0.95, 0.85))
    lights_around((0, 0, 1.6), key=220, fill=90, rim=320, warm=(1.0, 0.93, 0.8), r=5)
    camera((0, -9.4, 1.5), (0, 0, 1.45), lens=50)
    render("lucky_16x9", (1920, 1080), world=(1.0, 0.92, 0.8), world_strength=0.5)


SHOTS2 = {"rainbow": shot_rainbow, "orders": shot_orders, "cannon": shot_cannon, "lucky": shot_lucky}
for s in (args or list(SHOTS2)):
    SHOTS2[s]()
    clear()
    for ob in list(bpy.data.objects):
        if ob.name.startswith("_s_"):
            bpy.data.objects.remove(ob, do_unlink=True)
