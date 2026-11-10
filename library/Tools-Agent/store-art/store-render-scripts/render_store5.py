"""Store page renders, set 3 reworks (Derek 2026-11-03 00:00): the game itself in the picture, not a lone hero on a
flat background (his reference sheet: popular games show the avatar mid-action in the real place, with depth).

  cannon5   the player blasting out of the Town Square's Cat Cannon along its real arc, the square and cafes below
  earn5     the Mythical cat serving in a busy cafe, a customer tipping, the player amazed (image L)

Run: ../.venv-bpy/bin/python render_store5.py [shot ...] [--samples N] [--preview]
"""

import math
import os
import sys

_src4 = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "render_store4.py")).read()
exec(_src4.split("SHOTS4 = ")[0])

import cannon as cannon_mod  # noqa: E402
import square as square_mod  # noqa: E402
from common import RB  # noqa: E402


import rbx_export  # noqa: E402

_render0 = render


def render(name, res, **kw):
    """render_store's render, with the parts the game never draws (rbx_export.INVISIBLE_OBJECTS: barriers, climb
    trusses, firefly volumes) hidden first."""
    for ob in bpy.data.objects:
        if ob.name.split(".")[0].endswith(rbx_export.INVISIBLE_OBJECTS):
            ob.hide_render = True
    return _render0(name, res, **kw)


def place_rb(name, x, z, rot_y=0.0, y=0.1, scale=1.0):
    """Place by Roblox world coordinates (x, z on the floor, y up); rot_y as CFrame.Angles(0, rot_y, 0)."""
    return place(name, RB.p(x, y, z), rot_y, scale)


def cannon_frame(rot):
    """The Square cannon's muzzle and barrel direction in Blender world space when placed at the origin turned rot."""
    t = cannon_mod.TRUNNION
    d = cannon_mod.D
    m = (0.0, cannon_mod.TURRET_Y + t.y + d.y * cannon_mod.S_MOUTH, t.z + d.z * cannon_mod.S_MOUTH)
    R = Matrix.Rotation(math.radians(rot), 4, "Z")
    muzzle = R @ Vector(RB.p(*m))
    along = (R.to_3x3() @ Vector(RB.p(0, d.y, d.z))).normalized()
    return muzzle, along


def town_ground():
    """The town's grass plate, the street along Roblox Z (32 wide) and its sidewalks, under the square."""
    slab((0, 0, -0.5), (420, 520, 1.0), "leaf_green")
    slab((0, 0, -0.45), (40, 520, 1.0), "concrete")
    slab((0, 0, -0.42), (32, 520, 1.0), "concrete_dark")


def cafes(tiers):
    """Plot models at their real Layout.plotPlacement spots: x = side * 41, z = north * (62 + ring * 52), fronts to
    the street (west side turned -90, east side 90)."""
    for index, asset in tiers.items():
        i = index - 1
        side = -1 if i % 2 == 0 else 1
        pair = i // 2
        north = -1 if pair % 2 == 0 else 1
        ring = pair // 2
        z = north * (32 + 8 + 22 + ring * 52)
        shell, tier = asset
        place_rb(shell, side * 41, z, -90 if side < 0 else 90, y=0.0)
        place_rb(tier, side * 41, z, -90 if side < 0 else 90, y=0.0)


def boom(M, D, seed=7):
    """The in-game launch boom (effects-list: a ring of 8 cream smoke puffs round the muzzle, a puff out of it and
    confetti), built in 3D so it sits in the scene's light."""
    import random
    rnd = random.Random(seed)
    up = Vector((0, 0, 1))
    u = D.cross(up).normalized()
    w = D.cross(u).normalized()
    b = common.Builder()
    for i in range(10):
        a = 2 * math.pi * (i + 0.3) / 10
        c = M + D * (0.45 + rnd.uniform(-0.15, 0.25)) + (u * math.cos(a) + w * math.sin(a)) * 1.85
        b.sphere(tuple(c), rnd.uniform(0.62, 0.8), "cream", segments=24, rings=16)
    b.sphere(tuple(M + D * 2.9 + u * 0.4), 0.42, "cream", segments=20, rings=14)
    b.sphere(tuple(M + D * 3.6 - w * 0.5), 0.3, "cream", segments=20, rings=14)
    smoke = b.finalize("_s_boom_smoke", MAT)
    for poly in smoke.data.polygons:
        poly.use_smooth = True
    PLACED.append(smoke)
    b = common.Builder()
    cols = ("neon_pink", "sign_teal", "rarity_legend", "shirt_blue", "mint")
    for i in range(34):
        t = rnd.uniform(0.6, 6.5)
        spread = 0.6 + t * 0.55
        a = rnd.uniform(0, 2 * math.pi)
        c = M + D * t + (u * math.cos(a) + w * math.sin(a)) * rnd.uniform(0.4, 1.0) * spread
        rot = Euler((rnd.uniform(0, 6.3), rnd.uniform(0, 6.3), rnd.uniform(0, 6.3))).to_matrix()
        b.box(tuple(c), (0.42, 0.24, 0.05), cols[i % len(cols)], bevel=False, rot=rot)
    ob = b.finalize("_s_boom", MAT)
    PLACED.append(ob)
    return ob


def shot_cannon5():
    """The player fired out of the Town Square cannon, seen side on from just below the flight: the body runs
    along the arc head first, the square, its lamps, bunting and gardens below, and the street of cafes beyond."""
    ROT = -112
    town_ground()
    place("Square_Cannon", (0, 0, 0), ROT)
    for (a, x, z, r) in square_mod.PLACEMENTS:
        if a != "CatCafe_Square_Fountain":
            place_rb(a, x, z, r)
    cafes({3: ("Plot_Cafe_Mint", "Plot_Tier3"), 4: ("Plot_Cafe_Blush", "Plot_Tier4"),
           7: ("Plot_Cafe_Butter", "Plot_Tier2"), 8: ("Plot_Cafe_Lilac", "Plot_Tier5")})
    # two cats on the deck watching the launch
    # two cats on the square watching the launch, faces to the camera
    place_rb("Cat_Ginger_Sit", -9.5, -13.5, -30)
    place_rb("Cat_Tuxedo_Sit", -7.0, -15.2, -18)

    M, D = cannon_frame(ROT)
    v, g = 15.0, 4.6
    def arc(s):
        return M + D * (v * s) + Vector((0, 0, -0.5 * g * s * s))
    def tangent(s):
        return (D * v + Vector((0, 0, -g * s))).normalized()
    S = S5
    P, T = arc(S), tangent(S)
    if BOOM5:
        boom(M, D)
        light("POINT", tuple(M + D * 1.2), 260, (1.0, 0.86, 0.6), size=0.6)
    pose = {"Head": (-10, 0, 0), "ArmR": (-178, 0, 12), "ArmL": (-150, 0, -16),
            "LegR": (-6, 0, -6), "LegL": (18, 0, 8)}
    AV = 1.3   # the avatar a little larger than life so the face reads at phone size
    W = basis(P, T, (-0.3, -1.0, -0.25), scale=AV)
    player = avatar(W @ Matrix.Translation(Vector((0, 0, -2.6))), pose, face="face_laughing.png")
    allp = list(player.values())
    feet = P - T * 2.6 * AV
    light("SUN", (0, 0, 60), 3.6, (1.0, 0.96, 0.88), size=3, rot=(40, 8, -35))
    light("AREA", (P.x - 8, P.y - 14, P.z + 4), 900, (0.95, 0.97, 1.0), size=10, target=tuple(P))
    softboxes(1.4)
    cam_at = Vector(CAM5)
    camera(tuple(cam_at), tuple(LOOK5), lens=LENS5)
    render("cannon5_16x9", RES, world=(0.75, 0.85, 1.0), world_strength=0.9)
    mask_render("cannon5_mask_16x9", allp)
    named = {"muzzle": M, "feet": feet, "player_c": P, "head": player["Head"].matrix_world @ Vector((0, 0, 0.5)),
             "aim": M + D * 3.0}
    for i in range(0, 25):
        named[f"arc{i:02d}"] = arc(S * i / 24)
    points(os.path.join(OUT, "cannon5_16x9.json"), named)
    print("cannon5 muzzle", tuple(round(c, 2) for c in M), "player", tuple(round(c, 2) for c in P))


def shot_earn5():
    """Image L reworked: inside a Tier 4 cafe at the real Layout.plot points. Eclipse (the Sewer's Mythical) brings
    an order to the Rich customer's table, whose tip pops coins, customers at the other tables, a barista at the
    counter under the menu, the entertainer on the cat tree and the player cheering behind."""
    slab(RB.p(0, -0.2, 0), (44, 34, 0.4), "caramel_wood")          # WorldBuilder's plot floor, caramel planks
    for a in ("Plot_Cafe_Mint", "Plot_Interior", "Plot_Tier4"):
        place_rb(a, 0, 0, 0, y=0.0)
    place_rb("Furniture_Counter", 0, 14, 0, y=0.0)
    place_rb("Furniture_EspressoMachine_L3", 3, 14, 0, y=3.0)
    place_rb("Furniture_CatTree", -17.11, 9.71, 0, y=0.0)
    place_rb("Decor_Rug", 0, -2.43, 0, y=0.0)                   # decorAnchors.rug, in the aisle
    tables = ((-12.22, -10.32), (12.22, -10.32), (-12.22, -2.73), (12.22, -2.73), (-12.83, 4.86), (12.22, 4.86))
    seated = {(2, 0): "NPC_Customer_Rich_Sit", (4, 0): "NPC_Customer_A_Sit",
              (4, 1): "NPC_Customer_G_Sit", (0, 1): "NPC_Customer_C_Sit", (5, 0): "NPC_Customer_J_Sit"}
    for ti, (tx, tz) in enumerate(tables):
        place_rb("Furniture_TableRound", tx, tz, 0, y=0.0)
        for si, (ox, r) in enumerate(((-2.4, -90), (2.4, 90))):
            place_rb("Furniture_Chair", tx + ox, tz, r, y=0.0)
            if (ti, si) in seated:
                place_rb(seated[(ti, si)], tx + ox, tz, r, y=0.0)
    # the Rich customer's tip on table 3 (tops 2.6 up), coins popping off it, orders on the others
    place_rb("Prop_TipPile", -11.7, -2.3, 20, y=2.62, scale=1.15)
    place_rb("Menu_CakeSlice", -12.9, -3.2, -30, y=2.6)
    place_rb("Menu_Coffee", -12.9, 4.6, 0, y=2.6)
    place_rb("Menu_Sundae", -12.2, 5.3, 0, y=2.6)
    coins = []
    for (x, y, z, r, tilt) in ((-10.9, 3.5, -2.9, 30, (35, -10)), (-11.9, 4.3, -2.3, -20, (-25, 30)),
                               (-10.2, 4.9, -3.3, 60, (15, 50)), (-11.3, 5.6, -2.8, 0, (60, 0)),
                               (-9.6, 4.0, -2.2, -45, (-40, -20))):
        coins += place("Prop_FishCoin", RB.p(x, y - 0.3, z), r, 0.6, tilt=tilt)
    # Eclipse at the table's aisle side with the order, turned between the table and the camera
    hero = working("Eclipse", RB.p(-5.5, 0, -5.0), "waiter", rot=EARN_CROT, pitch=-4, roll=3, scale=1.3)
    working("Cream", RB.p(-0.2, 3, 14.45), "barista", rot=0)
    working("Tabby", RB.p(5.5, 0, -3.04), "waiter", rot=20)
    working("Calico", RB.p(-17.61, 4.47, 9.31), "entertainer", rot=-40)
    # the player behind, cheering at the tip
    pose = {"Head": (-10, 0, 14), "ArmR": (-165, 0, 22), "ArmL": (-160, 0, -24), "LegR": (-4, 0, 0),
            "LegL": (6, 0, 0)}
    player = avatar(world_of(RB.p(-4.5, 0, 5.5), rot=EARN_PROT, scale=1.0), pose, face="face_winning.png")
    for x, y, z in ((0, 9.5, -8), (0, 9.5, 4), (-12, 9.5, -4), (12, 9.5, -4), (-12, 9.5, 8)):
        light("AREA", RB.p(x, y, z), 650, (1.0, 0.92, 0.8), size=7, rot=(0, 0, 0))
    light("AREA", RB.p(-1, 4, -12), 700, (1.0, 0.96, 0.9), size=6, target=RB.p(-7, 2, -3))
    softboxes(0.8)
    camera(tuple(RB.p(*EARN_CAM)), tuple(RB.p(*EARN_LOOK)), lens=EARN_LENS)
    render("earn5_16x9", RES, transparent=False, world=(1.0, 0.95, 0.9), world_strength=0.4)
    mask_render("earn5_mask_16x9", hero)
    c, lo, hi = centre(hero)
    head_c, hlo, hhi = centre(hero, "_Head")
    named = {"head": head_c, "head_top": (head_c.x, head_c.y, hhi.z), "cat_lo": lo, "cat_hi": hi,
             "tips": RB.p(-11.7, 3.2, -2.3), "coins": RB.p(-11.3, 5.5, -2.5),
             "player_head": player["Head"].matrix_world @ Vector((0, 0, 0.5))}
    points(os.path.join(OUT, "earn5_16x9.json"), named)


def shot_catch5():
    """Image N reworked: the same catch (the player swoops the Master net down over Balloon Cat, the Park's
    Mythical, leaping in) inside the real F85 Park, near the camp end looking deep: the plaza, the first hedge
    island, the duck pond, willow and kiosk behind. Area point (0, -125) sits at the origin."""
    AV = CATCH_AV
    pose = {"Torso": (8, 0, 0), "Head": (-12, 0, -8), "ArmR": (-60, 0, 18), "ArmL": (-165, 0, -12),
            "LegR": (-26, 0, 0), "LegL": (22, 0, 0)}
    player = avatar(world_of((-2.6 * AV / 0.62, 0.3, 0.0), rot=40, scale=AV), pose, face="face_winning.png")
    allp = list(player.values())
    H = hand(player, "ArmR")
    d = Vector((1.0, -0.12, -0.3)).normalized()
    net = aim_place("Item_Net_L4", H - d * 0.3 * AV / 0.62, H + d, scale=AV * 0.6 / 0.62)
    roll_about(net, H, d, 180)
    blo, bhi = wbounds([o for o in net if o.name.split(".")[0].endswith("_Hoop")])
    mouth = (blo + bhi) / 2
    probe = leaping("Balloon", (0, 0, 0), rot=-55, pitch=20, roll=-4, scale=CATCH_CS)
    hc0, _, hhi0 = centre(probe, "_Head")
    for o in probe:
        PLACED.remove(o)
        bpy.data.objects.remove(o, do_unlink=True)
    want = Vector((mouth.x + 0.15, mouth.y - 0.2, blo.z - 0.25 - (hhi0.z - hc0.z)))
    loc = want - hc0
    gap = 0.0
    for step in range(40):
        cat = leaping("Balloon", tuple(loc), rot=-55, pitch=20, roll=-4, scale=CATCH_CS)
        gap = clearance(cat, [o for o in net if "_Handle" not in o.name])
        if gap >= 0.38:
            break
        for o in cat:
            PLACED.remove(o)
            bpy.data.objects.remove(o, do_unlink=True)
        loc = loc + Vector((0.04, 0, -0.05))
    print("catch5 net gap", round(gap, 2))
    c, lo, hi = centre(cat)
    head_c, hlo, hhi = centre(cat, "_Head")
    plo, phi = wbounds(allp)
    floor_z = min(plo.z, lo.z - 0.6)
    # the Park, its grass floor (WorldBuilder's GRASS) and the camp's plaza paving under the pair
    slab((0, 140, floor_z - 0.5), (130, 340, 1.0), "leaf_green")
    place("Park_SetF85", (CATCH_PARK[0], CATCH_PARK[1], floor_z), CATCH_PARK_ROT)
    span = Vector([max(hi[i], phi[i], bhi[i]) - min(lo[i], plo[i], blo[i]) for i in range(3)])
    mid = Vector([(max(hi[i], phi[i], bhi[i]) + min(lo[i], plo[i], blo[i])) / 2 for i in range(3)])
    light("SUN", (0, 0, 60), 3.8, (1.0, 0.96, 0.88), size=3, rot=(42, 6, -30))
    softboxes(1.6)
    lights_around((mid.x, mid.y, mid.z), key=180, fill=80, rim=320, warm=(1.0, 0.95, 0.9), r=8)
    cam = c + Vector(CATCH_CAM_OFF)             # from in front of the stray, low, so it is big and the player behind
    camera(tuple(cam), tuple((c + mid) / 2 + Vector(CATCH_LOOK_OFF)), lens=CATCH_LENS)
    render("catch5_16x9", RES, world=(0.8, 0.9, 1.0), world_strength=0.8)
    mask_render("catch5_mask_16x9", cat + allp)
    ph_c = (player["Head"].matrix_world @ Vector((0, 0, 0.5)))
    points(os.path.join(OUT, "catch5_16x9.json"),
           {"head": head_c, "head_top": (head_c.x, head_c.y, hhi.z), "cat_lo": lo, "cat_hi": hi,
            "player_head": ph_c, "player_lo": plo, "player_hi": phi})
    print("catch5 mid", tuple(round(v, 2) for v in mid), "span", tuple(round(v, 2) for v in span))


def shot_rainbow5():
    """Image K reworked: a rainbow coat (any net stray rolls it, 1 in 200) on Forest Cat, a striped Woods Rare,
    leaping at the camera by the Woods stream and its log bridge; the player behind, net up, shocked.
    Area point RAIN_AREA (Roblox x, z) sits at the origin."""
    AV = RAIN_AV
    pose = dict(LEAP, parts=dict(LEAP["parts"], Head=(-14, 0, RAIN_CHEAD)))
    hero = leaping("ForestCat", (0.0, 0.0, 0.0), rot=RAIN_CROT, pitch=20, roll=4, pose=pose, scale=RAIN_CS)
    body = [o for o in hero if not o.name.startswith("_s_mouth")]
    head_c, hlo, hhi = centre(hero, "_Head")
    tail_c, tlo, thi = centre(hero, "_Tail")
    rainbow_coat(body, tuple(head_c + Vector((0, 0, 0.5 * RAIN_CS))), tuple(tail_c), bands=1.0, glow=0.5)
    c, lo, hi = centre(hero)
    floor_z = lo.z - RAIN_HOP
    ppose = {"Torso": (-4, 0, 0), "Head": (-14, 0, RAIN_PHEAD), "ArmR": (-165, 0, 22), "ArmL": (-160, 0, -24),
             "LegR": (-4, 0, 0), "LegL": (6, 0, 0)}
    player = avatar(world_of((RAIN_P[0], RAIN_P[1], floor_z), rot=RAIN_PROT, scale=AV), ppose,
                    face=RAIN_FACE)
    allp = list(player.values())
    H = hand(player, "ArmR")
    d = Vector(RAIN_NETD).normalized()
    net = aim_place("Item_Net_L2", H - d * 0.3 * AV / 0.62, H + d, scale=AV * 0.6 / 0.62)
    nlo, nhi = wbounds(net)
    plo, phi = wbounds(allp)
    slab((0, 140, floor_z - 0.5), (170, 560, 1.0), "leaf_green")
    place("Woods_SetF85", (RAIN_AREA[0], -RAIN_AREA[1], floor_z), RAIN_SETROT)
    lo2 = Vector([min(lo[i], plo[i], nlo[i]) for i in range(3)])
    hi2 = Vector([max(hi[i], phi[i], nhi[i]) for i in range(3)])
    mid = (lo2 + hi2) / 2
    light("SUN", (0, 0, 60), 3.6, (1.0, 0.93, 0.82), size=3, rot=RAIN_SUN)
    softboxes(1.6)
    lights_around((c.x, c.y, c.z), key=220, fill=90, rim=380, warm=(1.0, 0.95, 0.9), r=7)
    cam = c + Vector(RAIN_CAM_OFF)
    camera(tuple(cam), tuple((c + mid) / 2 + Vector(RAIN_LOOK_OFF)), lens=RAIN_LENS)
    render("rainbow5_16x9", RES, world=(0.8, 0.9, 1.0), world_strength=0.8)
    mask_render("rainbow5_mask_16x9", hero + allp)
    mask_render("rainbow5_catmask_16x9", hero)
    ph_c = (player["Head"].matrix_world @ Vector((0, 0, 0.5)))
    points(os.path.join(OUT, "rainbow5_16x9.json"),
           {"head": head_c, "head_top": (head_c.x, head_c.y, hhi.z), "cat_lo": lo, "cat_hi": hi,
            "player_head": ph_c, "player_lo": plo, "player_hi": phi})
    print("rainbow5 mid", tuple(round(v, 2) for v in mid), "floor", round(floor_z, 2))


RAIN_AV = 0.85
RAIN_CS = 1.25
RAIN_CROT = -55
RAIN_CHEAD = 30
RAIN_HOP = 2.4
RAIN_P = (4.9, 7.8)
RAIN_PROT = -30
RAIN_PHEAD = -10
RAIN_FACE = "f_7317773.png"
RAIN_NETD = (0.35, 0.25, 1.0)
RAIN_AREA = (-11.0, -126.0)
RAIN_SETROT = 0.0
RAIN_SUN = (40, 6, 30)
RAIN_CAM_OFF = (-0.6, -6.4, 0.4)
RAIN_LOOK_OFF = (-1.4, 0.0, 0.6)
RAIN_LENS = 24.5


def loafing(name, loc, rot=0.0, scale=1.0, mouth=True):
    """A cat in the carry's loaf (Carry.luau: awake and loafing on the arms), with the open mouth."""
    spec = cats.ROSTER[cats.parse("CatCafe_Cat_" + name)[0]]
    out = poses.cat_pose_copies(get("Cat_" + name), dict(poses.CAT_POSES["loaf"], parts=dict(
        poses.CAT_POSES["loaf"]["parts"], Head=HOME_CHEAD)), spec, "walk",
        world=world_of(loc, rot, 0, 0, scale), prefix="_s_")
    PLACED.extend(out)
    bpy.context.view_layer.update()
    if mouth:
        head = next(o for o in out if o.name.split(".")[0].endswith("_Head"))
        out.append(open_mouth(head, spec, "walk"))
    return out


def mask_render(name, keep):
    """render_store3's, also hiding text objects (the sign names are FONT, not MESH)."""
    hidden = []
    for ob in bpy.data.objects:
        if ob.type in ("MESH", "FONT", "CURVE") and not ob.hide_render and ob not in keep:
            ob.hide_render = True
            hidden.append(ob)
    path = render(name, RES, transparent=True, samples=4)
    for ob in hidden:
        ob.hide_render = False
    return path


def sign_text(text, near, size=1.3, color=(60, 50, 40)):
    """The name on a shell's SignBoard (WorldBuilder's SignGui: the board's street face, dark GothamBold, here
    Fredoka): a flat text mesh just off the board nearest `near` (Blender xy), facing the street."""
    boards = [o for o in bpy.data.objects if o.name.startswith("_s_") and "SignBoard" in o.name and not o.hide_render]
    if not boards:
        print("sign_text: no SignBoard")
        return None
    def bb(o):
        cs = [o.matrix_world @ Vector(c) for c in o.bound_box]
        return Vector([min(c[i] for c in cs) for i in range(3)]), Vector([max(c[i] for c in cs) for i in range(3)])
    b = min(boards, key=lambda o: ((bb(o)[0] + bb(o)[1]) / 2 - Vector((near[0], near[1], 0))).xy.length)
    lo, hi = bb(b)
    cu = bpy.data.curves.new("_s_signtext", "FONT")
    cu.body = text
    cu.font = bpy.data.fonts.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "fonts", "Fredoka.ttf"))
    cu.align_x, cu.align_y = "CENTER", "CENTER"
    cu.size = size
    cu.extrude = 0.02
    ob = bpy.data.objects.new("_s_signtext", cu)
    bpy.context.scene.collection.objects.link(ob)
    m = bpy.data.materials.new("_s_signink")
    m.diffuse_color = (*srgb(color), 1)
    m.use_nodes = True
    m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (*srgb(color), 1)
    cu.materials.append(m)
    # the west side's street face looks to Blender -X (Roblox +X): text upright, reading left to right from the street
    ob.rotation_euler = (math.radians(90), 0, math.radians(-90))
    ob.location = (lo.x - 0.03, (lo.y + hi.y) / 2, (lo.z + hi.z) / 2)
    PLACED.append(ob)
    print("sign board", b.name, tuple(round(v, 2) for v in lo), tuple(round(v, 2) for v in hi))
    return ob


def shot_home5():
    """Image P reworked: home with a catch. The player carries a loafing Ginger (the carry, R6: both arms forward
    and in) along the sidewalk to a Tier 4 cafe on Cafe Street, plot 1 at Layout's (-41, -62) turned -90, its front
    lawn dressed (Tier 4 opens all six spots), cats working inside through the windows, the next cafes beyond."""
    town_ground()
    cafes({1: ("Plot_Cafe_Butter", "Plot_Tier4"), 5: ("Plot_Cafe_Mint", "Plot_Tier3"),
           2: ("Plot_Cafe_Blush", "Plot_Tier2"), 6: ("Plot_Cafe_Lilac", "Plot_Tier5"),
           9: ("Plot_Cafe_Blush", "Plot_Tier1"), 3: ("Plot_Cafe_Mint", "Plot_Tier2")})
    PX, PZ, PR = -41.0, -62.0, -90.0

    def lp(lx, lz):
        return PX - lz, PZ + lx

    def put(asset, lx, lz, r=0.0, y=0.0, scale=1.0):
        x, z = lp(lx, lz)
        return place_rb(asset, x, z, PR + r, y=y, scale=scale)

    slab(RB.p(PX, -0.2, PZ), (34, 44, 0.4), "caramel_wood")
    put("Plot_Interior", 0, 0)
    put("Furniture_Counter", 0, 14)
    put("Furniture_EspressoMachine_L3", 3, 14, y=3.0)
    put("Furniture_CatTree", -17.11, 9.71)
    tables = ((-12.22, -10.32), (12.22, -10.32), (-12.22, -2.73), (12.22, -2.73), (-12.83, 4.86), (12.22, 4.86))
    seated = {(0, 1): "NPC_Customer_A_Sit", (1, 0): "NPC_Customer_G_Sit", (2, 0): "NPC_Customer_C_Sit",
              (3, 1): "NPC_Customer_J_Sit"}
    for ti, (tx, tz) in enumerate(tables):
        put("Furniture_TableRound", tx, tz)
        for si, (ox, r) in enumerate(((-2.4, -90), (2.4, 90))):
            put("Furniture_Chair", tx + ox, tz, r)
            if (ti, si) in seated:
                put(seated[(ti, si)], tx + ox, tz, r)
    for (name, role, lx, lz, r) in (("Cream", "barista", -0.2, 14.45, 180), ("Tabby", "waiter", 5.5, -3.04, 200),
                                    ("Calico", "waiter", -6.0, -9.5, 160)):
        x, z = lp(lx, lz)
        working(name, RB.p(x, 0, z), role, rot=PR + r)
    # the front lawn: Lawn.SPOTS with a piece each, the red brick path
    for asset, lx, lz in (("Lawn_GardenBench", -18, -20.8), ("Lawn_UmbrellaTable", 18, -20.8),
                          ("Lawn_TulipBed", -5, -21.3), ("Lawn_SandwichBoard", 5, -21.3),
                          ("Lawn_PottedCatTopiary", -10.5, -20.3), ("Lawn_LampPost", 10.5, -20.3)):
        put(asset, lx, lz, y=-0.05)
    put("Lawn_Path_RedBrick", 0, -20.5)
    for (npc, x, z, r) in HOME_NPCS:                    # customers on their way in from the sidewalk
        place_rb(npc, x, z, r, y=0.0)
    bx, bz = lp(-18 - 0.9, -20.8)
    place("Cat_Tuxedo_Sit", RB.p(bx, 1.16, bz), PR + 20, 1.0)
    # the player on the sidewalk, turned to the camera, the Ginger loafing across the arms
    ppose = {"Head": HOME_PHEAD, "ArmR": HOME_ARMR, "ArmL": HOME_ARML, "LegR": (-18, 0, 0), "LegL": (16, 0, 0)}
    player = avatar(world_of(RB.p(HOME_P[0], 0.0, HOME_P[1]), rot=HOME_PROT, scale=1.0), ppose,
                    face="face_winning.png")
    allp = list(player.values())
    hr, hl = hand(player, "ArmR"), hand(player, "ArmL")
    mid_h = (hr + hl) / 2
    fwd = Vector((math.sin(math.radians(HOME_PROT)), -math.cos(math.radians(HOME_PROT)), 0))
    cat_loc = mid_h + fwd * HOME_CFWD + Vector((0, 0, HOME_CUP))
    cat = loafing(HOME_CAT, tuple(cat_loc), rot=HOME_PROT + HOME_CROT, scale=HOME_CS)
    sign_text(HOME_SIGN, RB.p(PX, 0, PZ)[:2], size=2.1)
    sign_text("Mia's Cafe", RB.p(PX, 0, PZ - 52)[:2], size=2.1)
    light("SUN", (0, 0, 60), 3.8, (1.0, 0.95, 0.86), size=3, rot=HOME_SUN)
    softboxes(1.4)
    c, lo, hi = centre(cat)
    lights_around((c.x, c.y, c.z), key=160, fill=70, rim=260, warm=(1.0, 0.95, 0.9), r=7)
    camera(RB.p(*HOME_CAM), RB.p(*HOME_LOOK), lens=HOME_LENS)
    render("home5_16x9", RES, world=(0.8, 0.9, 1.0), world_strength=0.8)
    mask_render("home5_mask_16x9", cat + allp)
    head_c, hlo, hhi = centre(cat, "_Head")
    plo, phi = wbounds(allp)
    points(os.path.join(OUT, "home5_16x9.json"),
           {"head": head_c, "head_top": (head_c.x, head_c.y, hhi.z), "cat_lo": lo, "cat_hi": hi,
            "player_head": player["Head"].matrix_world @ Vector((0, 0, 0.5)), "player_lo": plo, "player_hi": phi})


HOME_P = (-6.0, -50.0)             # Roblox x, z: on Cafe Street in front of plot 1
HOME_PROT = -118
HOME_PHEAD = (0, 0, 0)
HOME_ARMR = (-36, 0, 26)
HOME_ARML = (-36, 0, -26)
HOME_CFWD = 0.05
HOME_CUP = -0.25
HOME_CROT = 60
HOME_CS = 1.3
HOME_CHEAD = (0, 0, -35)
HOME_SUN = (42, 6, -60)
HOME_CAM = (1.5, 3.4, -45.0)
HOME_LOOK = (-14.0, 5.5, -63.0)
HOME_LENS = 24
HOME_SIGN = "Bacon's Cafe"
HOME_CAT = "Ginger"
HOME_NPCS = (("NPC_Customer_B", -19.0, -60.5, 90), ("NPC_Customer_E", -17.2, -67.0, 180))


CATCH_AV = 0.85
CATCH_CS = 1.15
CATCH_CAM_OFF = (1.8, -7.2, 0.0)
CATCH_LOOK_OFF = (0.4, 0.0, 0.25)
CATCH_LENS = 24.5
CATCH_PARK = (0.0, 125.0)
CATCH_PARK_ROT = 12.0


EARN_CAM = (-1.5, 3.1, -9.8)      # Roblox plot-local: in the aisle near the door, low
EARN_LOOK = (-10.0, 2.0, 1.5)
EARN_LENS = 24
EARN_PROT = -11
EARN_CROT = -25


CAM5 = (-1.0, -31.0, 16.0)
LOOK5 = (8.8, -2.0, 15.0)
LENS5 = 25
S5 = 0.86
BOOM5 = "noboom" not in sys.argv
for a in sys.argv:
    if a.startswith("cam="):
        CAM5 = tuple(float(v) for v in a[4:].split(","))
    if a.startswith("look="):
        LOOK5 = tuple(float(v) for v in a[5:].split(","))
    if a.startswith("lens="):
        LENS5 = float(a[5:])
    if a.startswith("s="):
        S5 = float(a[2:])
    if a.startswith("ecam="):
        EARN_CAM = tuple(float(v) for v in a[5:].split(","))
    if a.startswith("elook="):
        EARN_LOOK = tuple(float(v) for v in a[6:].split(","))
    if a.startswith("elens="):
        EARN_LENS = float(a[6:])
    if a.startswith("ccam="):
        CATCH_CAM_OFF = tuple(float(v) for v in a[5:].split(","))
    if a.startswith("clook="):
        CATCH_LOOK_OFF = tuple(float(v) for v in a[6:].split(","))
    if a.startswith("rcam="):
        RAIN_CAM_OFF = tuple(float(v) for v in a[5:].split(","))
    if a.startswith("rlook="):
        RAIN_LOOK_OFF = tuple(float(v) for v in a[6:].split(","))
    if a.startswith("rlens="):
        RAIN_LENS = float(a[6:])
    if a.startswith("rarea="):
        RAIN_AREA = tuple(float(v) for v in a[6:].split(","))
    if a.startswith("rsetrot="):
        RAIN_SETROT = float(a[8:])
    if a.startswith("rp="):
        RAIN_P = tuple(float(v) for v in a[3:].split(","))
    if a.startswith("rprot="):
        RAIN_PROT = float(a[6:])
    if a.startswith("rchead="):
        RAIN_CHEAD = float(a[7:])
    if a.startswith("rhop="):
        RAIN_HOP = float(a[5:])
    if a.startswith("rcs="):
        RAIN_CS = float(a[4:])
    if a.startswith("rcrot="):
        RAIN_CROT = float(a[6:])
    if a.startswith("rface="):
        RAIN_FACE = a[6:]
    if a.startswith("hcam="):
        HOME_CAM = tuple(float(v) for v in a[5:].split(","))
    if a.startswith("hlook="):
        HOME_LOOK = tuple(float(v) for v in a[6:].split(","))
    if a.startswith("hlens="):
        HOME_LENS = float(a[6:])
    if a.startswith("hp="):
        HOME_P = tuple(float(v) for v in a[3:].split(","))
    if a.startswith("hprot="):
        HOME_PROT = float(a[6:])
    if a.startswith("harmr="):
        HOME_ARMR = tuple(float(v) for v in a[6:].split(","))
    if a.startswith("harml="):
        HOME_ARML = tuple(float(v) for v in a[6:].split(","))
    if a.startswith("hcrot="):
        HOME_CROT = float(a[6:])
    if a.startswith("hchead="):
        HOME_CHEAD = tuple(float(v) for v in a[7:].split(","))
    if a.startswith("hcs="):
        HOME_CS = float(a[4:])
    if a.startswith("hcup="):
        HOME_CUP = float(a[5:])
    if a.startswith("hcfwd="):
        HOME_CFWD = float(a[6:])
    elif a.startswith("hcat="):
        HOME_CAT = a[5:]
    if a.startswith("park="):
        CATCH_PARK = tuple(float(v) for v in a[5:].split(","))
    if a.startswith("parkrot="):
        CATCH_PARK_ROT = float(a[8:])
    if a.startswith("clens="):
        CATCH_LENS = float(a[6:])
    if a.startswith("crot="):
        EARN_CROT = float(a[5:])
    if a.startswith("prot="):
        EARN_PROT = float(a[5:])


SHOTS5 = {"cannon5": shot_cannon5, "earn5": shot_earn5, "catch5": shot_catch5, "rainbow5": shot_rainbow5, "home5": shot_home5}
for s in (args or list(SHOTS5)):
    if s not in SHOTS5:
        continue
    SHOTS5[s]()
    clear()
    for ob in list(bpy.data.objects):
        if ob.name.startswith("_s_"):
            bpy.data.objects.remove(ob, do_unlink=True)
