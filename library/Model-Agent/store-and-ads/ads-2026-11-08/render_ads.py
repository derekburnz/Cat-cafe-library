"""Ad set 2026-11-08 (#2422): slot 7, a rainbow Mythical (Wisp) mid-pounce, set 3 K's look.

Run: /home/user/.venv-bpy/bin/python render_ads.py [myth] [--preview] [--samples N]
"""

import os
import sys

_src3 = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "render_store3.py")).read()
exec(_src3.split("SHOTS3 = ")[0])

MYTH_CAT = os.environ.get("MYTH_CAT", "Wisp")
MYTH_ROT = float(os.environ.get("MYTH_ROT", "52"))


def shot_myth():
    pose = dict(LEAP, parts=dict(LEAP["parts"], Head=(-14, 0, -30)))
    hero = leaping(MYTH_CAT, (0.6, 0, 0), rot=MYTH_ROT, pitch=20, roll=4, pose=pose)
    body = [o for o in hero if not o.name.startswith("_s_mouth")]
    head_c, hlo, hhi = centre(hero, "_Head")
    tail_c, tlo, thi = centre(hero, "_Tail")
    rainbow_coat(body, tuple(head_c + Vector((0, 0, 0.5))), tuple(tail_c), bands=1.0, glow=0.5)
    c, lo, hi = centre(hero)
    softboxes(4.0, (1.0, 0.95, 0.9))
    lights_around((c.x, c.y, c.z), key=320, fill=130, rim=480, warm=(1.0, 0.95, 0.9), r=7)
    camera((-0.75, -8.6, c.z + 0.55), (-0.75, 0, c.z + 0.5), lens=50)
    render("myth_16x9", RES, world=(0.95, 0.92, 1.0), world_strength=0.5)
    mask_render("myth_mask_16x9", hero)
    points(os.path.join(OUT, "myth_16x9.json"),
           {"head": head_c, "head_top": (head_c.x, head_c.y, hhi.z), "cat_lo": lo, "cat_hi": hi})


_src2 = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "render_store2.py")).read()
exec("def dress" + _src2.split("def dress")[1].split("\ndef ")[0])

W_LOC = tuple(float(v) for v in os.environ.get("W_LOC", "-1.3,-2.3").split(","))
W_ROT = float(os.environ.get("W_ROT", "-58"))
W_SCALE = float(os.environ.get("W_SCALE", "1.0"))
W_CAM = tuple(float(v) for v in os.environ.get("W_CAM", "-1.0,-11.6,2.7").split(","))
W_LOOK = tuple(float(v) for v in os.environ.get("W_LOOK", "-0.7,0.0,2.25").split(","))
W_LENS = float(os.environ.get("W_LENS", "40"))


def shot_orders2():
    """Ad slot 1 (Derek2 2026-11-08: the tray read as food on the cat's head): set 2 G's cafe, with the waiter on its
    work body holding the tray out in its paw (poses work_waiter, the way waiters stand at work in the game)."""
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
    waiter = working("Ginger", (W_LOC[0], W_LOC[1], 0.0), "waiter", rot=W_ROT, scale=W_SCALE)
    light("POINT", (-3.3, -0.9, 6.5), 240, (1.0, 0.85, 0.68), size=0.5)
    light("POINT", (1.8, -1.5, 7.0), 240, (1.0, 0.88, 0.72), size=0.5)
    light("AREA", (-2, -12, 6), 760, (1.0, 0.95, 0.9), size=12, target=(0, 0, 2))
    camera(W_CAM, W_LOOK, lens=W_LENS)
    held = [o for o in waiter if "_Held_" in o.name]
    hc, hlo, hhi = centre(held) if held else centre(waiter)
    c, lo, hi = centre(waiter)
    render("orders2_16x9", RES, transparent=False, world=(1.0, 0.95, 0.9), world_strength=0.5)
    points(os.path.join(OUT, "orders2_16x9.json"), {"tray": hc, "tray_top": (hc.x, hc.y, hhi.z), "cat_lo": lo,
                                                    "cat_hi": hi, "customer": (-4.95, -0.2, 3.6)})


def cafe_room():
    """Set 2 G's cafe corner: the back wall, tiles, a window, the counter with the Barista dressed at the machine,
    the round table and a seated customer."""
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


def cafe_lights():
    light("POINT", (-3.3, -0.9, 6.5), 240, (1.0, 0.85, 0.68), size=0.5)
    light("POINT", (1.8, -1.5, 7.0), 240, (1.0, 0.88, 0.72), size=0.5)
    light("AREA", (-2, -12, 6), 760, (1.0, 0.95, 0.9), size=12, target=(0, 0, 2))


def shot_orders3():
    """Slot 1, Derek2 2026-11-08 15:03 ("hold it on their head its cute"): the F90 walking waiter with the tray on its
    head, as in the game, made to read: a bigger cat walking at the customer, the camera higher so the tray's top,
    the cake and the cup show."""
    cafe_room()
    waiter = place("Cat_Ginger", (W_LOC[0], W_LOC[1], 0.0), W_ROT, W_SCALE)
    wl, wh = wbounds(waiter, "_Head")
    tray_at = ((wl.x + wh.x) / 2, (wl.y + wh.y) / 2, wh.z - 0.02)
    ts = float(os.environ.get("W_TRAY", "0.95"))
    tray = place("Menu_Tray", tray_at, W_ROT, ts)
    tl, th = wbounds(tray)
    top = th.z
    import math as _m
    a = _m.radians(W_ROT)
    off = lambda dx, dy: (tray_at[0] + dx * _m.cos(a) - dy * _m.sin(a), tray_at[1] + dx * _m.sin(a) + dy * _m.cos(a))
    cx, cy = off(-0.22 * ts, 0.0)
    cake = place("Menu_RainbowCake", (cx, cy, top - 0.03), W_ROT + 30, 0.75 * ts)
    ux, uy = off(0.38 * ts, 0.05)
    cup = place("Decor_Cup", (ux, uy, top - 0.03), W_ROT, 0.9 * ts)
    cafe_lights()
    camera(W_CAM, W_LOOK, lens=W_LENS)
    hc, hlo, hhi = centre(tray + cake + cup)
    c, lo, hi = centre(waiter)
    render("orders3_16x9", RES, transparent=False, world=(1.0, 0.95, 0.9), world_strength=0.5)
    points(os.path.join(OUT, "orders3_16x9.json"), {"tray": hc, "tray_top": (hc.x, hc.y, hhi.z), "cat_lo": lo,
                                                    "cat_hi": hi, "customer": (-4.95, -0.2, 3.6)})


def back(name, x, rot=0.0, scale=1.0, wall=2.75):
    """A piece against the back wall: its back face at y = wall."""
    o = place(name, (x, 0.0, 0.0), rot, scale)
    lo, hi = wbounds(o)
    for ob in o:
        if ob.parent is None:
            ob.location.y += wall - hi.y
    bpy.context.view_layer.update()
    return o


D_CAM = tuple(float(v) for v in os.environ.get("D_CAM", "0,-24,7.5").split(","))
D_LOOK = tuple(float(v) for v in os.environ.get("D_LOOK", "0,0,3.2").split(","))
D_LENS = float(os.environ.get("D_LENS", "28"))


def shot_decor():
    """Slot 5 (Derek2 2026-11-08 15:03: the eight decor boxes "looks weird"): one cafe room filled with crate decor
    from the Catalog (Retro Jukebox, Blossom Tree, Cat Tree Tower, Ice Cream Counter, Bathtub Sofa, Duck Fountain,
    Mushroom Lamp, Potted Lemon Tree, Sunflower Pot, Cosy Knit Cushion; Hanging Plants; the shop's Neon Sign and Rug),
    cats lounging and one customer. The top third stays plain wall for the title."""
    slab((0, 3.1, 7.5), (60, 0.4, 15), "cream")
    slab((0, -6, -0.1), (60, 20, 0.2), "floor_tile")
    back("Decor_CatTreeTower", -11.2)
    back("Decor_BlossomTree", -7.1)
    back("Decor_RetroJukebox", -3.4)
    neon = place("Decor_NeonSign", (0.4, 2.9, 3.4))
    back("Decor_IceCreamCounter", 3.6)
    back("Decor_HangingPlants", 7.6)
    back("Decor_PottedLemonTree", 11.3)
    place("Decor_Rug", (0.0, -2.6, 0.0), 0, 1.7)
    place("Decor_BathtubSofa", (-6.6, -2.2, 0.0), 24)
    place("Cat_Ragdoll_Sit", (-6.4, -2.0, 1.25), 18, 0.95)
    place("Decor_CosyKnitCushion", (-1.2, -2.8, 0.1), 10)
    place("Cat_Blossom_Sit", (-1.2, -2.8, 0.8), -12, 1.0)
    place("Decor_MushroomLamp", (-3.6, -4.6, 0.0), 10, 0.9)
    place("Decor_DuckFountain", (2.9, -2.4, 0.0), -10)
    place("Cat_Snow", (1.2, -5.2, 0.0), -35, 1.0)
    place("Furniture_TableRound", (7.7, -3.9, 0.0))
    place("Decor_Cup", (7.3, -4.1, 2.6))
    place("Furniture_Chair", (9.3, -3.2, 0.0), -62)
    place("NPC_Customer_B_Sit", (9.3, -3.2, 0.0), -62)
    place("Decor_SunflowerPot", (-11.0, -4.4, 0.0), 15)
    light("POINT", (-6, -3, 9), 420, (1.0, 0.85, 0.68), size=0.8)
    light("POINT", (6, -3, 9), 420, (1.0, 0.85, 0.68), size=0.8)
    light("AREA", (0, -18, 10), 1600, (1.0, 0.95, 0.9), size=16, target=(0, 0, 2.5))
    camera(D_CAM, D_LOOK, lens=D_LENS)
    render("decor_16x9", RES, transparent=False, world=(1.0, 0.95, 0.9), world_strength=0.5)


for s in (args or ["myth"]):
    {"myth": shot_myth, "orders2": shot_orders2, "orders3": shot_orders3, "decor": shot_decor}[s]()
