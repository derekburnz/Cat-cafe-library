"""#2917 phone thumbnails in real game places (Research-Agent's brief of 2026-11-10 02:04).

  alley   CATCH IT!: the player nets Jazz Cat (the Alley Mythical) mid-leap, down an Alleyway lane
  cool    20 NEW CATS!: the Desert and Ruins Legendaries and Mythicals in a lineup before the Sunken Pyramid
  pack    BACKPACK!: the player runs at the camera through the Park, a Mythical peeking out of the worn Backpack
  cafe    YOUR CAFE!: a Mythical waiter brings cake through a decorated cafe, the barista behind

Run: /home/user/.venv-bpy/bin/python render_thumbs.py <shot> [--preview] [--samples N]
Every T_* environment value below can be tuned without editing.
"""

import os
import sys

SHOT = [a for a in sys.argv[1:] if not a.startswith("--") and not a.isdigit()]
_base = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "thumbs_base.py")).read()
exec(_base)

import rbx_export  # noqa: E402

_render0 = render


def render(name, res, **kw):
    """Hide what the game never draws (barriers, climb volumes, fireflies) first, as render_store5 does."""
    for ob in bpy.data.objects:
        if ob.name.split(".")[0].endswith(rbx_export.INVISIBLE_OBJECTS):
            ob.hide_render = True
    return _render0(name, res, **kw)


def fv(key, default):
    return tuple(float(v) for v in ENV(key, default).split(","))


def put_front(name, front, along, facing, z=0.0, scale=1.0):
    """Place a building-like asset with its front face on a line: facing '+x', '-x' or '-y' (toward the camera).
    front is that face's coordinate, along the centre on the other axis."""
    rot = {"+x": 90.0, "-x": -90.0, "-y": 0.0}[facing]
    objs = place(name, (0, 0, z), rot, scale)
    lo, hi = wbounds(objs)
    if facing == "+x":
        off = Vector((front - hi.x, along - (lo.y + hi.y) / 2, 0))
    elif facing == "-x":
        off = Vector((front - lo.x, along - (lo.y + hi.y) / 2, 0))
    else:
        off = Vector((along - (lo.x + hi.x) / 2, front - lo.y, 0))
    for o in objs:
        o.matrix_world = Matrix.Translation(off) @ o.matrix_world
    bpy.context.view_layer.update()
    return objs


def dof(focus, fstop):
    cam = bpy.context.scene.camera
    cam.data.dof.use_dof = True
    cam.data.dof.focus_distance = (cam.location - Vector(focus)).length
    cam.data.dof.aperture_fstop = fstop


def catch_pair(cat_name):
    pose = {"Torso": (6, 0, 0), "Head": (-10, 0, 10), "ArmL": (-ARM_UP, 0, -ARM_OUT), "ArmR": (-12, 0, 12),
            "LegR": (-24, 0, 0), "LegL": (26, 0, 0)}
    player = player_home(world_of((PL_X, 0.0, 0.0), rot=PL_ROT, scale=1.0), pose)
    allp = list(player.values())
    plo, phi = wbounds(allp)
    p_h = phi.z - plo.z
    probe = leaping(cat_name, (0, 0, 0), rot=CAT_ROT, pitch=CAT_PITCH, roll=-4, mouth=False)
    lo0, hi0 = wbounds(probe)
    drop(probe)
    k = CAT_RATIO * p_h / (hi0.z - lo0.z)
    cat = leaping(cat_name, (0, 0, 0), rot=CAT_ROT, pitch=CAT_PITCH, roll=-4, scale=k, mouth=False)
    lo1, hi1 = wbounds(cat)
    drop(cat)
    H = hand(player, "ArmL")
    d = Vector(NET_DIR).normalized()
    net = aim_place("Item_Net_L4", H - d * 0.3 * NET_SCALE, H + d, scale=NET_SCALE)
    roll_about(net, H, d, NET_ROLL)
    x = CAT_X
    while True:
        loc = Vector((x - (lo1.x + hi1.x) / 2, 0.6, CAT_Z - lo1.z))
        cat = leaping(cat_name, tuple(loc), rot=CAT_ROT, pitch=CAT_PITCH, roll=-4, scale=k, mouth=False)
        gap = clearance(cat, net)
        if gap <= GAP or x < -2:
            break
        drop(cat)
        x -= 0.1
    c, lo, hi = centre(cat)
    head_c, hlo, hhi = centre(cat, "_Head")
    nlo, nhi = wbounds(net)
    lo2 = Vector([min(lo[i], plo[i], nlo[i]) for i in range(3)])
    hi2 = Vector([max(hi[i], phi[i], nhi[i]) for i in range(3)])
    return dict(player=player, allp=allp, cat=cat, net=net, p_h=p_h, mid=(lo2 + hi2) / 2, lo=lo, hi=hi,
                plo=plo, phi=phi, head_c=head_c, hhi=hhi)


def finish(name, hero, named, world=(0.55, 0.75, 1.0), strength=1.0):
    render(name, RES, transparent=False, world=world, world_strength=strength)
    mask_render(name.replace("_16x9", "_mask_16x9"), hero)
    points(os.path.join(OUT, name + ".json"), named)


# ------------------------------------------------------------------------------------------------ alley --
LANE = float(ENV("T_LANE", "15"))
ALLEY_ROW = ("Alley_Building_MusicShop", "Alley_Building_NarrowHouses", "Alley_Building_Bakery",
             "Alley_Building_Townhouses", "Alley_Building_Grocer", "Alley_Building_ClockHouse")


def shot_alley():
    P = catch_pair(CAT)
    mid = P["mid"]
    cx = mid.x
    y0 = float(ENV("T_ROW0", "6"))
    slab((cx, 60, -0.1), (2 * LANE + 80, 220, 0.2), "concrete")
    slab((cx, 60, 0.0), (2 * LANE - 6, 220, 0.04), "concrete_dark")                     # the lane's worn middle
    for i in range(4):                                                                   # two rows face the lane
        put_front(ALLEY_ROW[i % 6], cx - LANE, y0 + 15.4 + i * 30.8, "+x")
        put_front(ALLEY_ROW[(i + 3) % 6], cx + LANE, y0 + 15.4 + i * 30.8, "-x")
    put_front("Alley_Building_Warehouse", y0 + 4 * 30.8, cx, "-y")                       # the lane's end
    put_front("Alley_Building_Apartments", y0 + 4 * 30.8, cx - 30.8, "-y")
    put_front("Alley_Building_Townhouses", y0 + 4 * 30.8, cx + 30.8, "-y")
    for yy, nm in ((y0 + 34, "Alley_LaundryLine"), (y0 + 70, "Alley_LaundryLine")):
        place(nm, (cx, yy, 0), 0.0, (2 * LANE) / 25.2)
    place("Alley_Dumpster", (cx + LANE - 4.0, y0 + 30, 0), -90)
    place("Alley_CrateStack", (cx - LANE + 3.0, y0 + 40, 0), 20)
    place("Alley_TrashCan", (cx + LANE - 2.5, y0 + 24, 0), 0)
    place("Alley_StreetLamp", (cx - LANE + 1.0, y0 + 22, 0), 90)
    place("Alley_Puddle", (cx + 4.0, y0 + 14, 0.01), 0)
    light("SUN", (0, 0, 60), float(ENV("T_SUN", "3.4")), (1.0, 0.95, 0.85), size=3, rot=fv("T_SUNROT", "48,4,-35"))
    lights_around((mid.x, mid.y, mid.z), key=240, fill=110, rim=380, warm=(1.0, 0.95, 0.9), r=9)
    dist = P["p_h"] / (PLAYER_FRAC * 0.405)
    cz = mid.z + CAM_DZ
    camera((mid.x + CAM_DX, mid.y - dist, cz), (mid.x + CAM_DX, mid.y, cz + float(ENV("T_TILT", "0.0"))), lens=50)
    dof(mid, float(ENV("T_FSTOP", "4.0")))
    hc, hhi = P["head_c"], P["hhi"]
    finish("alley_16x9", P["cat"] + P["allp"],
           {"head": hc, "head_top": (hc.x, hc.y, hhi.z), "cat_lo": P["lo"], "cat_hi": P["hi"],
            "player_lo": P["plo"], "player_hi": P["phi"]})


# ------------------------------------------------------------------------------------------------- cool --
COOL = [  # name, x, y, z, rot, scale: shoulder to shoulder, facing the camera on the pyramid side (+Y)
    ("Pharaoh", -1.85, 0.8, 0.0, 194.0, 1.3),
    ("Sphinx", -0.6, 0.0, 0.0, 186.0, 1.0),
    ("JadeGuardian", 0.66, 0.05, 0.0, 174.0, 1.0),
    ("Golem", 1.9, 0.85, 0.0, 166.0, 1.05),
]
COOL_AT = fv("T_COOL_AT", "0,183")


def shot_cool():
    ox, oy = COOL_AT
    place("Desert_Set", (0, 0, 0), 0.0)
    hero = []
    for name, x, y, z, rot, sc in COOL:
        hero += place("Cat_%s_Sit" % name, (ox + x, oy + y, z), rot, sc * float(ENV("T_COOL_SCALE", "1.0")))
    c, lo, hi = centre(hero)
    light("SUN", (0, 0, 60), float(ENV("T_SUN", "3.4")), (1.0, 0.94, 0.82), size=3, rot=fv("T_SUNROT", "50,4,150"))
    # a rim from behind and a warm key from the front, so each cat stands off the sky and the sand
    light("AREA", (c.x - 3, c.y - 5, c.z + 4), float(ENV("T_RIM", "900")), (1.0, 0.92, 0.85), size=4, target=tuple(c))
    light("AREA", (c.x + 2, c.y + 7, c.z + 2), float(ENV("T_KEY", "420")), (1.0, 0.95, 0.9), size=6, target=tuple(c))
    cam = c + Vector(fv("T_COOL_CAM", "0,9.3,-0.35"))
    camera(tuple(cam), tuple(c + Vector(fv("T_COOL_LOOK", "0,0,-0.1"))), lens=float(ENV("T_LENS", "50")))
    dof(c, float(ENV("T_FSTOP", "2.8")))
    finish("cool_16x9", hero, {"cat_lo": lo, "cat_hi": hi, "head_top": (c.x, c.y, hi.z)})


# ------------------------------------------------------------------------------------------------- pack --
PACK_CAT = ENV("T_PACK_CAT", "Wisp")
PACK_GROW = float(ENV("T_PACK_GROW", "1.4"))
PACK_BOOST = float(ENV("T_PACK_BOOST", "2.0"))          # the packed cat over the game's 0.4 of the pack
PACK_KEEP = ("_Head", "_Eye1", "_Eye2", "_EarL", "_EarR", "_Prop")


def shot_pack():
    rot = float(ENV("T_PACK_ROT", "155"))
    pose = {"Torso": (10, 0, 0), "Head": (-4, 0, float(ENV("T_PACK_HEADTURN", "-35"))),
            "ArmL": (40, 0, -6), "ArmR": (-45, 0, 6), "LegL": (-38, 0, 0), "LegR": (34, 0, 0)}
    W = world_of((0, 0, 0.15), rot=rot, scale=1.0)
    player = player_home(W, pose)
    allp = list(player.values())
    # the pack on the back: the game's wearPack, behind the torso, its front (the cat side) looking backward
    T = (W @ Matrix.Translation(Vector(JOINTS["Torso"])) @ Euler((math.radians(10), 0, 0)).to_matrix().to_4x4()
         @ Matrix.Translation(Vector((0, 0.5, 1.0 - 0.15 * PACK_GROW))) @ Matrix.Rotation(math.pi, 4, "Z")
         @ Matrix.Scale(PACK_GROW, 4))
    pack = []
    for ob in get("Item_Backpack"):
        if ob.name.endswith("_Flap"):
            continue                                    # worn with a cat in it the flap stands open; left off here
        cp = ob.copy()
        cp.name = "_s_" + ob.name
        cp.matrix_world = T @ ob.matrix_world
        cp.hide_render = cp.hide_viewport = False
        bpy.context.scene.collection.objects.link(cp)
        pack.append(cp)
    PLACED.extend(pack)
    bpy.context.view_layer.update()
    # the packed cat: only its head out of the rim, facing backward like the pack
    k = 0.4 * PACK_GROW * PACK_BOOST
    cat = place("Cat_" + PACK_CAT, (0, 0, 0), 0.0, k)
    for o in list(cat):
        if not o.name.split(".")[0].endswith(PACK_KEEP):
            cat.remove(o)
            PLACED.remove(o)
            bpy.data.objects.remove(o, do_unlink=True)
    hlo, hhi = wbounds(cat, "_Head")
    hc = (hlo + hhi) / 2
    hh = hhi.z - hlo.z
    rim = T @ Vector((0, -0.33, 0.66 + (hh / PACK_GROW) * (float(ENV("T_HEAD_OUT", "0.9")) - 0.5)))
    R = T.to_3x3().normalized().to_4x4()
    M = Matrix.Translation(rim) @ R @ Matrix.Translation(-hc)
    for o in cat:
        o.matrix_world = M @ o.matrix_world
    bpy.context.view_layer.update()
    a1, b1 = wbounds(cat, "_Head")
    a2, b2 = wbounds(pack)
    print("thumb pack head", tuple(round(v, 2) for v in a1), tuple(round(v, 2) for v in b1), "pack",
          tuple(round(v, 2) for v in a2), tuple(round(v, 2) for v in b2), "parts", [o.name for o in cat])
    slab((0, 140, -0.5), (130, 340, 1.0), "leaf_green")
    place("Park_SetF85", fv("T_PARK", "0,125") + (0.0,), float(ENV("T_PARK_ROT", "12")))
    hero = allp + pack + cat
    c, lo, hi = centre(hero)
    light("SUN", (0, 0, 60), float(ENV("T_SUN", "3.6")), (1.0, 0.95, 0.85), size=3, rot=fv("T_SUNROT", "45,6,-150"))
    lights_around((c.x, c.y, c.z), key=140, fill=70, rim=260, warm=(1.0, 0.95, 0.9), r=7)
    hc2, _, hhi2 = centre(cat, "_Head")
    if ENV("T_PACK_CLOSE"):                      # a close-up on the packed cat's face, over the player's shoulder
        c = hc2
    cam = c + Vector(fv("T_CAM_OFF", "2.2,-7.0,1.0"))
    camera(tuple(cam), tuple(c + Vector(fv("T_LOOK_OFF", "0.3,0,0.4"))), lens=float(ENV("T_LENS", "30")))
    dof(hc2, float(ENV("T_FSTOP", "4.0")))
    finish("pack_16x9", hero, {"cat_lo": lo, "cat_hi": hi, "head": hc2, "head_top": (hc2.x, hc2.y, hhi2.z),
                               "player_lo": lo, "player_hi": hi})


# ------------------------------------------------------------------------------------------------- cafe --
_src2 = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "render_store2.py")).read()
exec("def dress" + _src2.split("def dress")[1].split("\ndef ")[0])

WAITER = ENV("T_WAITER", "Comet")
BARISTA = ENV("T_BARISTA", "Blossom")


def back_at(name, x, rot=0.0, scale=1.0, wall=2.75):
    o = place(name, (x, 0.0, 0.0), rot, scale)
    lo, hi = wbounds(o)
    for ob in o:
        ob.matrix_world = Matrix.Translation(Vector((0, wall - hi.y, 0))) @ ob.matrix_world
    bpy.context.view_layer.update()
    return o


def shot_cafe():
    import random as _r
    rnd = _r.Random(7)
    slab((0, 3.1, 7.5), (60, 0.4, 15), "night_sky")                                     # Midnight Sky wallpaper
    for i in range(60):
        x, z = rnd.uniform(-28, 28), rnd.uniform(1.5, 14.5)
        s = rnd.choice((0.12, 0.16, 0.22))
        slab((x, 2.88, z), (s, 0.04, s), rnd.choice(("gold_light", "offwhite", "sparkle")))
    slab((-9.5, 2.86, 11.0), (1.6, 0.06, 1.6), "pastel_butter")
    slab((-9.1, 2.84, 11.3), (1.2, 0.06, 1.2), "night_sky")
    slab((0, -6, -0.1), (60, 24, 0.2), "floor_tile")
    back_at("Decor_CatTreeTower", -10.6)
    back_at("Decor_RetroJukebox", -6.6)
    place("Decor_NeonSign", (-2.2, 2.9, 4.6))
    back_at("Decor_HangingPlants", 10.6)
    place("Furniture_Counter", (3.2, 1.3, 0))
    place("Furniture_EspressoMachine_L3", (5.2, 1.5, 3.0), -8)
    place("Decor_MenuBoard", (2.5, 2.9, 4.6))
    barista = place("Cat_%s_Sit" % BARISTA, (3.5, 1.0, 3.0), 14, 1.1)
    dress("Cat_%s_Sit" % BARISTA, barista, ("Apron", "BaristaCap"))
    place("Decor_Rug", (-1.0, -3.0, 0.0), 0, 1.7)
    place("Furniture_TableRound", (-6.4, -2.6, 0))
    place("Decor_Cup", (-6.8, -2.8, 2.6))
    place("Decor_MushroomLamp", (8.6, -2.6, 0.0), -10, 0.9)
    wl_ = fv("T_W_LOC", "-1.2,-5.2")
    wr = float(ENV("T_W_ROT", "-14"))
    ws = float(ENV("T_W_SCALE", "1.5"))
    waiter = place("Cat_" + WAITER, (wl_[0], wl_[1], 0.0), wr, ws)
    wl, wh = wbounds(waiter, "_Head")
    tray_at = ((wl.x + wh.x) / 2, (wl.y + wh.y) / 2, wh.z - 0.02)
    ts = float(ENV("T_TRAY", "1.4"))
    tray = place("Menu_Tray", tray_at, wr, ts)
    tl, th = wbounds(tray)
    a = math.radians(wr)
    off = lambda dx, dy: (tray_at[0] + dx * math.cos(a) - dy * math.sin(a), tray_at[1] + dx * math.sin(a) + dy * math.cos(a))
    cx, cy = off(-0.22 * ts, 0.0)
    cake = place("Menu_RainbowCake", (cx, cy, th.z - 0.03), wr + 30, 0.75 * ts)
    ux, uy = off(0.38 * ts, 0.05)
    cup = place("Decor_Cup", (ux, uy, th.z - 0.03), wr, 0.9 * ts)
    light("POINT", (-6, -3, 9), float(ENV("T_WARM", "700")), (1.0, 0.82, 0.62), size=0.8)
    light("POINT", (5, -3, 9), float(ENV("T_WARM", "700")), (1.0, 0.82, 0.62), size=0.8)
    light("AREA", (0, -18, 10), float(ENV("T_FILL", "1300")), (1.0, 0.93, 0.85), size=16, target=(0, 0, 2.5))
    hero = waiter + tray + cake + cup
    c, lo, hi = centre(hero)
    camera(fv("T_CAM", "0,-17,4.2"), fv("T_LOOK", "-0.6,0,3.0"), lens=float(ENV("T_LENS", "35")))
    dof(c, float(ENV("T_FSTOP", "4.0")))
    hc, _, hhi = centre(tray + cake + cup)
    finish("cafe_16x9", hero + barista, {"cat_lo": lo, "cat_hi": hi, "tray": hc, "head_top": (hc.x, hc.y, hhi.z)},
           world=(1.0, 0.95, 0.9), strength=0.4)


SHOTS = {"alley": shot_alley, "cool": shot_cool, "pack": shot_pack, "cafe": shot_cafe}
for s in SHOT:
    SHOTS[s]()
