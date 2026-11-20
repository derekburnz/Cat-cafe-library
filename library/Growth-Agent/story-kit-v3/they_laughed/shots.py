"""they_laughed v3: "In this world, cats run your cafe." Day one empty cafe, cannon across town, the cafe fills up, the players who laughed want a job.
Catch a Cat Cafe's own models come in through rbx.catbridge."""
from shotkit import *
from rbx import story
from rbx.story import *
from rbx import catbridge as cb
import math, random
from mathutils import Vector

V = Video(__file__)
story.bind(V)

POOL = (-0.9, 0.45, 0.9)        # liquid centre of CatCafe_Camp_Park_MysticPool at the origin
CYAN = cb.hexrgb("#53E0FF")
GREY = cb.hexrgb("#9AA0A6")
GOLD = cb.hexrgb("#F4C430")
PINK = cb.hexrgb("#FF5E7E")
CS = 1.25                        # cat scale in shots (game cats are 2 studs tall, kit people 5.5)


def lin(c):
    return c if isinstance(c, tuple) else cb.hexrgb(c)


# ------------------------------------------------------------------ sets
def park(t0, t1, glow=CYAN, keys=None):
    world((0.62, 0.78, 1.0), 0.55)
    W.sun(3.2, rot=(50, 0, 30))
    g = box("park_grass", (80, 80, 0.4), (0, 0, -0.2), mat("park_grass", hexc("#7cc46a"), 0.9), 0)
    box("park_path", (5, 30, 0.42), (-0.9, -18, -0.19), mat("park_path", hexc("#e6d3a8"), 0.9), 0)
    rnd = random.Random(3)
    for i in range(10):
        a = i / 10 * math.tau
        r = rnd.uniform(24, 32)
        x, y = math.cos(a) * r, math.sin(a) * r + 6
        cyl(f"tree_t{i}", 0.5, 4, (x, y, 2), mat("trunk", hexc("#8a5a32"), 0.8))
        sphere(f"tree_c{i}", rnd.uniform(2.6, 3.4), (x, y, 5.6), mat("leaf", hexc("#4f9e4a"), 0.8))
    pool = cb.place("CatCafe_Camp_Park_MysticPool")
    e = cb.pool_glow(pool, keys or [(t0, glow, 5.0)])
    light("pool_lt", "POINT", (POOL[0], POOL[1] - 1.0, 2.5), 900, glow if not keys else keys[0][1], 2.0)
    return pool, e


def cafe(t0, t1, night=False, tables=True):
    world((0.95, 0.85, 0.75), 0.35)
    box("cafe_floor", (34, 26, 0.4), (0, 2, -0.2), mat("cafe_floor", hexc("#c99a6b"), 0.7), 0)
    box("cafe_wall_b", (34, 0.6, 12), (0, 15, 6), mat("cafe_wall", hexc("#f3dcc4"), 0.9), 0)
    box("cafe_wall_l", (0.6, 26, 12), (-17, 2, 6), mat("cafe_wall2", hexc("#efd2b6"), 0.9), 0)
    box("cafe_trim", (34, 0.7, 1.2), (0, 14.6, 0.6), mat("cafe_trim", hexc("#9a6a46"), 0.6), 0)
    cb.place("CatCafe_Furniture_Counter", (0, 9, 0), 180)
    cb.place("CatCafe_Furniture_EspressoMachine_L2", (-3, 9.5, 3.0), 180)
    cb.place("CatCafe_Furniture_CatTree", (-12, 10, 0), 180)
    for i, (x, y) in enumerate(((-7, -1), (6, -1), (0, -7)) if tables else ()):
        cb.place("CatCafe_Furniture_TableRound", (x, y, 0))
        cb.place("CatCafe_Furniture_Chair", (x + 2.6, y, 0), 90)
        cb.place("CatCafe_Furniture_Chair", (x - 2.6, y, 0), -90)
    light("cafe_key", "AREA", (4, -10, 14), 2600, (1.0, 0.86, 0.68), 14, rot=(35, 0, 15))
    light("cafe_fill", "AREA", (-10, 0, 10), 900, (1.0, 0.9, 0.8), 10, rot=(30, -30, 0))


def street():
    town_scene()


# ------------------------------------------------------------------ cats and FX
def cat(coat, loc, rot=0.0, body="walk", s=CS):
    return cb.cat(coat, loc, rot, body, s)


def aura(rig, color, t_on, t_off=None, r=1.9, z=1.4, power=350):
    c = lin(color)
    m = mat("aura" + str(round(c[0], 3)) + str(round(c[1], 3)), c, 0.5, emit=c, estr=0.5, alpha=0.06)
    s = sphere(rig.root.name + "_aura", r, (0, 0, z), m, parent=rig.root, seg=24)
    lt = light(rig.root.name + "_auralt", "POINT", (0, -1.2, z + 0.6), 0, c, 1.0)
    lt.parent = rig.root
    sets.set_obj_visible(s, t_on - 0.04, False)
    sets.set_obj_visible(s, t_on, True)
    lt.data.energy = 0; lt.data.keyframe_insert("energy", frame=F(t_on - 0.04))
    lt.data.energy = power; lt.data.keyframe_insert("energy", frame=F(t_on + 0.1))
    s.scale = (0.3,) * 3; s.keyframe_insert("scale", frame=F(t_on))
    s.scale = (1.1,) * 3; s.keyframe_insert("scale", frame=F(t_on + 0.15))
    s.scale = (1.0,) * 3; s.keyframe_insert("scale", frame=F(t_on + 0.3))
    noise(s, "scale", 0, 0.03, 6); noise(s, "scale", 2, 0.03, 7)
    if t_off is not None:
        sets.set_obj_visible(s, t_off, False)
    return s


def splash(name, loc, t, color=CYAN, n=14, seed=0, size=1.0):
    rnd = random.Random(seed)
    c = lin(color)
    Mw = mat("splash" + name, c, 0.2, emit=c, estr=1.2, alpha=0.85)
    for i in range(n):
        a = rnd.uniform(0, math.tau)
        p0 = Vector(loc)
        ob = sphere(f"{name}_d{i}", rnd.uniform(0.18, 0.38) * size, tuple(p0), Mw, seg=10)
        ob.scale = (0.01,) * 3; ob.keyframe_insert("scale", frame=F(t - 0.03)); ob.keyframe_insert("location", frame=F(t - 0.03))
        ob.scale = (1, 1, 1); ob.keyframe_insert("scale", frame=F(t + 0.05))
        ob.location = tuple(p0 + Vector((math.cos(a) * rnd.uniform(1.0, 2.4), math.sin(a) * rnd.uniform(0.6, 1.6),
                                         rnd.uniform(2.0, 4.0))) * size)
        ob.keyframe_insert("location", frame=F(t + 0.3))
        ob.location = tuple(p0 + Vector((math.cos(a) * rnd.uniform(2.0, 3.4), math.sin(a) * rnd.uniform(1.0, 2.2), -0.4)) * size)
        ob.scale = (0.3,) * 3
        ob.keyframe_insert("location", frame=F(t + 0.7)); ob.keyframe_insert("scale", frame=F(t + 0.7))
    ring = cyl(name + "_ring", 0.6, 0.06, loc, mat("ring" + name, c, 0.3, emit=c, estr=2.0, alpha=0.6), 32)
    ring.scale = (0.2, 0.2, 1); ring.keyframe_insert("scale", frame=F(t))
    ring.scale = (4.5, 4.5, 1); ring.keyframe_insert("scale", frame=F(t + 0.6))
    sets.set_obj_visible(ring, t + 0.6, False)
    sfx(t, "splat", 0.8)
    sfx(t + 0.02, "whoosh", 0.4)


def coins(name, origin, t0, t1, every=0.18, seed=0):
    rnd = random.Random(seed)
    Mg = mat("coin_gold", hexc("#f2c14e"), 0.25, metal=0.7, emit=hexc("#f2a81e"), estr=0.6)
    t, i = t0, 0
    while t < t1 - 0.3:
        c = cyl(f"{name}{i}", 0.38, 0.1, origin, Mg, 20, rot=(90, 0, 0))
        sets.set_obj_visible(c, t - 0.02, False); sets.set_obj_visible(c, t, True)
        c.keyframe_insert("location", frame=F(t))
        c.location = (origin[0] + rnd.uniform(-2.5, 2.5), origin[1] + rnd.uniform(-1.5, 0), origin[2] + rnd.uniform(2.5, 4.0))
        c.keyframe_insert("location", frame=F(t + 0.5))
        noise(c, "rotation_euler", 2, 2.0, 4)
        sets.set_obj_visible(c, t + 0.6, False)
        if i % 2 == 0:
            sfx(t, "coin", 0.5)
        t += every; i += 1


def coin_stacks(name, spots, t0, t1, seed=0, drop=2.6):
    """Coins rain onto growing stacks: spots = [(x, y, z, n_coins)], all stacks full by t1 - 0.15."""
    rnd = random.Random(seed)
    Mg = mat("coin_gold2", hexc("#f5c542"), 0.22, metal=0.85, emit=hexc("#f2a81e"), estr=0.25)
    Mr = mat("coin_rim2", hexc("#c98a1a"), 0.3, metal=0.8)
    TH = 0.11
    span = max(0.2, (t1 - 0.15) - t0)
    k = 0
    for si, (x, y, z, n) in enumerate(spots):
        off = rnd.uniform(0, 0.06)
        for j in range(n):
            t = t0 + off + span * j / n
            zz = z + TH * j + TH / 2
            dx, dy = rnd.uniform(-0.035, 0.035), rnd.uniform(-0.035, 0.035)
            c = cyl(f"{name}_{si}_{j}", 0.33, TH * 0.86, (x + dx, y + dy, zz + drop), Mg if j % 4 else Mr, 20)
            sets.set_obj_visible(c, t - 0.02, False); sets.set_obj_visible(c, t, True)
            c.rotation_euler = (rnd.uniform(-1.2, 1.2), rnd.uniform(-1.2, 1.2), 0)
            c.keyframe_insert("location", frame=F(t)); c.keyframe_insert("rotation_euler", frame=F(t))
            c.location = (x + dx, y + dy, zz); c.rotation_euler = (0, 0, rnd.uniform(0, 3))
            c.keyframe_insert("location", frame=F(t + 0.13)); c.keyframe_insert("rotation_euler", frame=F(t + 0.13))
            if k % 5 == 0:
                sfx(t + 0.12, "coin", 0.45)
            k += 1


def swing_leaf(rig, piece, hinge_x, deg):
    ob = rig.p.get(piece)
    if ob is None:
        return
    a = math.radians(deg)
    d = Vector(ob.location) - Vector((hinge_x, 0, ob.location[2]))
    ob.location = (hinge_x + d.x * math.cos(a) - d.y * math.sin(a), d.x * math.sin(a) + d.y * math.cos(a), ob.location[2])
    ob.rotation_euler[2] += a
    ob["_rest"] = tuple(ob.rotation_euler)


def cafe_front(t0, t1):
    """The cafe seen from the street: front wall, open double door at the origin facing -Y, warm room behind it."""
    world((0.62, 0.78, 1.0), 0.6)
    W.sun(3.4, rot=(52, 0, -28))
    box("cf_grass", (120, 120, 0.4), (0, -30, -0.22), mat("cf_grass", hexc("#7cc46a"), 0.9), 0)
    box("cf_path", (7.5, 60, 0.42), (0, -30.5, -0.2), mat("cf_path", hexc("#e6d3a8"), 0.9), 0)
    box("cf_step", (9.5, 2.2, 0.5), (0, -1.3, -0.1), mat("cf_step", hexc("#c9b08a"), 0.8), 0.04)
    Mw = mat("cf_wall", hexc("#f3dcc4"), 0.9)
    Mt = mat("cf_trim", hexc("#9a6a46"), 0.6)
    box("cf_wall_l", (14.5, 0.8, 14), (-10.75, 0.4, 7), Mw, 0)
    box("cf_wall_r", (14.5, 0.8, 14), (10.75, 0.4, 7), Mw, 0)
    box("cf_wall_t", (7.0, 0.8, 6.6), (0, 0.4, 10.7), Mw, 0)
    box("cf_base", (36, 1.0, 1.2), (0, 0.3, 0.6), Mt, 0.03)
    box("cf_roof", (37, 3.0, 0.8), (0, -0.4, 14.3), Mt, 0.05)
    box("cf_frame_l", (0.5, 1.0, 7.6), (-3.75, 0.2, 3.8), Mt, 0.03)
    box("cf_frame_r", (0.5, 1.0, 7.6), (3.75, 0.2, 3.8), Mt, 0.03)
    box("cf_frame_t", (8.0, 1.0, 0.5), (0, 0.2, 7.65), Mt, 0.03)
    Mg = mat("cf_glass", hexc("#ffe2a8"), 0.2, emit=hexc("#ffd58a"), estr=2.2)
    for i, x in enumerate((-10.6, 10.6)):
        box(f"cf_winf{i}", (7.2, 0.5, 5.4), (x, -0.1, 5.3), Mt, 0.04)
        box(f"cf_win{i}", (6.4, 0.3, 4.6), (x, -0.3, 5.3), Mg, 0.02)
        box(f"cf_awn{i}", (8.0, 2.4, 0.3), (x, -1.3, 8.6), mat("cf_awning", hexc("#e46f8a"), 0.7), 0.04, rot=(-18, 0, 0))
    box("cf_awn_d", (9.0, 2.6, 0.3), (0, -1.4, 8.7), mat("cf_awning", hexc("#e46f8a"), 0.7), 0.04, rot=(-18, 0, 0))
    cb.place("CatCafe_Plot_SignBakeryStripes", (0.6, 17.6, -3.0), 0)
    text("cf_sign_txt", "CAT CAFE", (0.6, -0.86, 11.15), 2.0, mat("cf_sign_ink", hexc("#7a4a2e"), 0.6), extrude=0.04)
    d = cb.place("CatCafe_Door_FrontPorch_Front", (0, 0.3, 0), 0)
    swing_leaf(d, "LeafL", 3.46, -82)
    swing_leaf(d, "LeafR", -3.46, 82)
    # the room behind the door
    box("cf_in_floor", (36, 22, 0.4), (0, 11.5, -0.18), mat("cafe_floor", hexc("#c99a6b"), 0.7), 0)
    box("cf_in_back", (36, 0.6, 14), (0, 22, 7), mat("cafe_wall", hexc("#f3dcc4"), 0.9), 0)
    box("cf_in_l", (0.6, 22, 14), (-17.7, 11, 7), Mw, 0)
    box("cf_in_r", (0.6, 22, 14), (17.7, 11, 7), Mw, 0)
    box("cf_in_ceil", (36, 22, 0.4), (0, 11, 14.2), Mw, 0)
    cb.place("CatCafe_Furniture_Counter", (0, 16, 0), 180)
    light("cf_in_lt", "POINT", (0, 8, 9), 5200, (1.0, 0.82, 0.58), 3.0)
    light("cf_fill", "AREA", (-14, -26, 16), 1800, (1.0, 0.95, 0.9), 16, rot=(55, 0, -30))


def pillar(loc, color, t_on, t1, h=16):
    c = lin(color)
    p = cyl("pillar", 1.3, h, (loc[0], loc[1], loc[2] + h / 2), mat("pillar", c, 0.3, emit=c, estr=4.0, alpha=0.45), 32)
    p.scale = (0.05, 0.05, 1); p.keyframe_insert("scale", frame=F(t_on))
    p.scale = (1, 1, 1); p.keyframe_insert("scale", frame=F(t_on + 0.2))
    noise(p, "scale", 0, 0.06, 5); noise(p, "scale", 1, 0.06, 5)
    sets.set_obj_visible(p, t_on - 0.04, False)
    sets.set_obj_visible(p, t_on, True)
    return p


def laugh_cat(rig, t0, t1, rate=0.22):
    t, i = t0, 0
    x, y, z = rig.root.location
    while t < t1:
        rig.root.location = (x, y, z + (0.35 if i % 2 == 0 else 0)); rig.root.keyframe_insert("location", frame=F(t))
        cb.bend(rig, "Head", [(t, (14 if i % 2 == 0 else -6, 0, 0))])
        t += rate; i += 1


def me(t0, t1, expr="neutral"):
    return story._live(chars.Char("Me", skin="#f1dfc6", shirt="#e46f8a", pants="#3d4a6a", hair="messy",
                                  hair_color="#5a3a22", face="kid"), t0, t1, expr)


TABLES8 = [(-10, -1), (-3.5, -1), (3.5, -1), (10, -1), (-10, -8), (-3.5, -8), (3.5, -8), (10, -8)]
ORDER = [2, 5, 1, 6, 0, 3, 4, 7]   # the one table first, then grow outward


def room(t0, t1):
    world((0.95, 0.85, 0.75), 0.35)
    box("cafe_floor", (60, 70, 0.4), (0, -20, -0.2), mat("cafe_floor", hexc("#c99a6b"), 0.7), 0)
    box("cafe_wall_b", (60, 0.6, 12), (0, 15, 6), mat("cafe_wall", hexc("#f3dcc4"), 0.9), 0)
    box("cafe_wall_l", (0.6, 70, 12), (-17, -20, 6), mat("cafe_wall2", hexc("#efd2b6"), 0.9), 0)
    box("cafe_wall_r", (0.6, 70, 12), (17, -20, 6), mat("cafe_wall2", hexc("#efd2b6"), 0.9), 0)
    box("cafe_trim", (34, 0.7, 1.2), (0, 14.6, 0.6), mat("cafe_trim", hexc("#9a6a46"), 0.6), 0)
    cb.place("CatCafe_Furniture_Counter", (0, 9, 0), 180)
    light("cafe_key", "AREA", (4, -10, 14), 2600, (1.0, 0.86, 0.68), 14, rot=(35, 0, 15))
    light("cafe_fill", "AREA", (-10, 0, 10), 900, (1.0, 0.9, 0.8), 10, rot=(30, -30, 0))


def table_set(i, x, y, t_pop=None):
    objs = [cb.place("CatCafe_Furniture_TableRound", (x, y, 0)),
            cb.place("CatCafe_Furniture_Chair", (x + 2.6, y, 0), 90),
            cb.place("CatCafe_Furniture_Chair", (x - 2.6, y, 0), -90)]
    if t_pop is not None:
        for o in objs:
            r = o.root
            r.scale = (0.01,) * 3; r.keyframe_insert("scale", frame=F(t_pop - 0.02))
            r.scale = (1.15,) * 3; r.keyframe_insert("scale", frame=F(t_pop + 0.12))
            r.scale = (1.0,) * 3; r.keyframe_insert("scale", frame=F(t_pop + 0.22))
        puff(f"tp{i}", (x, y, 1.0), t_pop, 1.6)
        sfx(t_pop, "pop", 0.5)
    return objs


def full_cafe(t0, t1, n=8, pops=None):
    room(t0, t1)
    cb.place("CatCafe_Furniture_EspressoMachine_L2", (-3, 9.5, 3.0), 180)
    cb.place("CatCafe_Furniture_CatTree", (-12, 10, 0), 180)
    for j in range(n):
        idx = ORDER[j]
        x, y = TABLES8[idx]
        table_set(idx, x, y, None if pops is None or j not in pops else pops[j])


def food_on_head(rig, name, color="#f6c6d8"):
    hd = rig.p["Head"]
    plate = cyl(name + "_plate", 0.55, 0.08, (0, 0, 0.95), mat("plate", hexc("#fbfbf6"), 0.4), 24, parent=hd)
    cake = cyl(name + "_cake", 0.34, 0.36, (0, 0, 1.17), mat("cake" + color, hexc(color), 0.6), 20, parent=hd)
    sphere(name + "_cherry", 0.1, (0, 0, 1.42), mat("cherry", hexc("#e0323a"), 0.3), parent=hd)
    return plate


def worker(coat, p0, p1, t0, t1, rot, food=True, name="w"):
    c = cat(coat, p0, rot, "walk")
    cb.walk(c, t0, t1, p0, p1, 0.16, 26)
    if food:
        food_on_head(c, name)
    return c


# ================================================================== HOOK
@S(1, 0, 15, "HOOK: In this world, cats run your cafe: busy cafe, cats carry food past camera")
def s01(t0, t1):
    full_cafe(t0, t1, 8)
    c1 = worker("Calico", (-13, -4.5, 0), (-2, -4.5, 0), t0, t1, 90, name="w1")
    worker("Tuxedo", (12, -4.2, 0), (5, -4.2, 0), t0 + 0.2, t1, -90, name="w2")
    c3 = cat("Siamese", (1.5, 7.2, 0), 180, "work")
    for i, nm in enumerate("ABCD"):
        x, y = TABLES8[i]
        cb.place(f"CatCafe_NPC_Customer_{nm}_Sit", (x + 2.6, y, 0), 90)
    cam = Cam()
    cam.track(c1, t0, t1, offset=(5.5, -2.2, 1.6), look_up=1.4, lens=24)
    cam.crash(w(11), 24, 30, 0.1)
    cam.handheld(1.0)
    sfx(t0, "crowd", 0.5)
    sfx(w(11), "whoosh", 0.6)


# ================================================================== DAY ONE
@S(2, 15, 26, "Day one: one table, zero cats, crickets")
def s02(t0, t1):
    room(t0, t1)
    x, y = TABLES8[2]
    table_set(2, x, y)
    cam = Cam()
    cam.push(t0, t1, (x, y, 1.2), 20, 14, yaw=-15, pitch=16, lens=24, yaw1=-8)
    cam.crash(w(24), 24, 30, 0.08)
    cam.handheld(0.5)
    sfx(w(22), "crickets", 0.7)


@S(3, 26, 33, "Everyone in my server laughed: players point and laugh at the door")
def s03(t0, t1):
    town_scene()
    for i, x in enumerate((-4.5, -1.5, 1.5, 4.5)):
        k = townie(i + 1, t0, t1, "joy")
        k.pose(t0, loc=(x, -24 + abs(x) * 0.3, 0), rot=180)
        laugh(k, t0 + i * 0.06, t1, rate=4.5 + i * 0.4, amp=1.2)
    cam = Cam()
    cam.push(t0, t1, (0, -24, 3.0), 13, 10, yaw=180, pitch=6, lens=26, look=(0, -24, 3.2))
    cam.handheld(1.2)
    sfx(t0 + 0.1, "kids_laugh", 0.8)


# ================================================================== CANNON
@S(4, 33, 39, "So I climbed into a cannon: whole cannon in frame, Me runs up, jumps and drops into the barrel")
def s04(t0, t1):
    town_scene()
    cn = cb.place("CatCafe_Square_Cannon", (0, -12, 0), 0)
    M = me(t0, t1, "determined")
    r = M.root

    def tilt(t, deg):
        r.rotation_euler[0] = math.radians(deg)
        r.keyframe_insert("rotation_euler", index=0, frame=F(t))

    # barrel axis in world space: (y, z) = (-12 + 4.85 k, 5 + 6.9 k), mouth at k = 1, leaning 35 degrees toward +Y
    M.pose(t0, loc=(0, -21.5, 0), rot=0); tilt(t0, 0)
    M.pose(t0 + 0.28, loc=(0, -17.6, 2.13)); tilt(t0 + 0.28, 0)
    M.pose(t0 + 0.68, loc=(0, -8.0, 14.2), armL=(175, 8), armR=(175, 8), legL=(-12, 4), legR=(12, 4)); tilt(t0 + 0.68, -18)
    M.pose(t0 + 0.80, armL=(0, 4), armR=(0, 4), legL=(0, 0), legR=(0, 0))
    M.pose(t0 + 0.98, loc=(0, -9.33, 8.8)); tilt(t0 + 0.98, -35)
    M.pose(t1, loc=(0, -9.58, 8.45)); tilt(t1, -35)
    cam = Cam()
    cam.push(t0, t1, (0, -11.6, 6.8), 33, 29, yaw=62, pitch=6, lens=24, yaw1=55)
    cam.handheld(0.6)
    sfx(t0, "footsteps", 0.5)
    sfx(t0 + 0.9, "pop", 0.5)


@S(5, 39, 43, "Boom! Right across town: Me flies over the rooftops")
def s05(t0, t1):
    sky_scene((0, 14, 14))
    M = me(t0, t1, "joy")
    p0, p1 = (0, -12, 6), (0, 40, 22)
    fly(M, t0, t1, p0, p1)
    M.pose(t0, armL=(170, 10), armR=(170, 10), legL=(-10, 5), legR=(10, 5))
    puff("boom", (0, -12, 4.5), t0 + 0.02, 2.4)
    cam = Cam()
    cam.track(M, t0, t1, offset=(5, -9, 1.5), look_up=0.0, lens=22)
    cam.crash(t0 + 0.02, 22, 28, 0.12)
    cam.handheld(1.4)
    sfx(t0, "boom", 0.9)
    sfx(t0 + 0.1, "wind", 0.6)


# ================================================================== CATCH
@S(6, 43, 45, "The alley: a cat hops out of a crate")
def s06(t0, t1):
    world((0.55, 0.6, 0.85), 0.5)
    W.sun(2.2, rot=(55, 0, -30))
    box("alley_ground", (40, 40, 0.4), (0, 0, -0.2), mat("asphalt", hexc("#5a5a66"), 0.9), 0)
    cb.place("CatCafe_Alley_Dumpster", (-4, 3, 0), 0)
    cb.place("CatCafe_Alley_CrateStack", (3.5, 3.5, 0), 0)
    cb.place("CatCafe_Alley_StreetLamp", (6.5, 1, 0), 0)
    box("alley_wall", (40, 0.6, 14), (0, 6.5, 7), mat("brick", hexc("#b4614a"), 0.9), 0)
    c = cat("Tabby", (1, 0, 0), 0)
    cb.hop(c, t0 + 0.15, 1.0, 0.35)
    cb.wag(c, t0, t1, 0.4, 25)
    cam = Cam()
    cam.push(t0, t1, (1, 0, 1.3), 8, 6.5, yaw=10, pitch=8, lens=28)
    cam.handheld(1.1)
    sfx(t0 + 0.15, "meow", 0.6)


@S(7, 45, 47, "The park: a cat on the grass")
def s07(t0, t1):
    world((0.62, 0.78, 1.0), 0.55)
    W.sun(3.2, rot=(50, 0, 30))
    box("park_grass", (80, 80, 0.4), (0, 0, -0.2), mat("park_grass", hexc("#7cc46a"), 0.9), 0)
    rnd = random.Random(5)
    for i in range(8):
        x, y = rnd.uniform(-14, 14), rnd.uniform(6, 18)
        cyl(f"pt{i}", 0.5, 4, (x, y, 2), mat("trunk", hexc("#8a5a32"), 0.8))
        sphere(f"pc{i}", rnd.uniform(2.4, 3.2), (x, y, 5.4), mat("leaf", hexc("#4f9e4a"), 0.8))
    c = cat("Calico", (0, 0, 0), 20, "sit")
    cb.wag(c, t0, t1, 0.35, 30)
    cam = Cam()
    cam.push(t0, t1, (0, 0, 1.2), 8, 6.0, yaw=-20, pitch=8, lens=28)
    cam.handheld(1.1)
    sfx(t0 + 0.1, "meow", 0.5)


@S(8, 47, 49, "The woods: a cat between dark pines")
def s08(t0, t1):
    world((0.4, 0.55, 0.5), 0.45)
    W.sun(2.0, rot=(60, 0, 60))
    box("woods_floor", (80, 80, 0.4), (0, 0, -0.2), mat("moss", hexc("#4d7a45"), 0.9), 0)
    rnd = random.Random(8)
    Mt = mat("pine", hexc("#2f5d3a"), 0.85)
    for i in range(14):
        x, y = rnd.uniform(-16, 16), rnd.uniform(3, 20)
        cyl(f"wt{i}", 0.45, 3, (x, y, 1.5), mat("trunk", hexc("#6b4428"), 0.8))
        for j, (r, z) in enumerate(((2.6, 3.8), (2.0, 5.4), (1.3, 6.8))):
            cyl(f"wp{i}_{j}", r, 1.6, (x, y, z), Mt, 10)
    c = cat("Tuxedo", (0, 0, 0), -15)
    cb.wag(c, t0, t1, 0.4, 25)
    cb.bend(c, "Head", [(t0, (0, 0, -15)), (t1, (0, 0, 15))])
    cam = Cam()
    cam.push(t0, t1, (0, 0, 1.3), 8, 6.0, yaw=15, pitch=6, lens=28)
    cam.handheld(1.1)
    sfx(t0 + 0.1, "meow", 0.5)


@S(9, 49, 57, "Every cat I caught came home to work: a parade of cats into the cafe")
def s09(t0, t1):
    room(t0, t1)
    x, y = TABLES8[2]
    table_set(2, x, y)
    M = me(t0, t1, "happy")
    M.pose(t0, loc=(-12, -4.5, 0), rot=-90)
    M.pose(t1, loc=(1, -4.5, 0))
    for i, ct in enumerate(("Tabby", "Calico", "Tuxedo", "Siamese", "Persian")):
        p0 = (-14.5 - i * 2.2, -4.5, 0)
        p1 = (-1.5 - i * 2.2, -4.5, 0)
        c = cat(ct, p0, 90)
        cb.walk(c, t0, t1, p0, p1, 0.16, 28)
        cb.wag(c, t0, t1, 0.4 + i * 0.03, 24)
    cam = Cam()
    cam.push(t0, t1, (-6, -4.5, 1.4), 14, 11, yaw=-30, pitch=12, lens=24, yaw1=-15)
    cam.handheld(0.9)
    sfx(t0, "footsteps", 0.5)
    sfx(w(53), "meow", 0.5)


# ================================================================== GROWTH
@S(10, 57, 61, "One table became four: tables pop in")
def s10(t0, t1):
    full_cafe(t0, t1, 4, pops={1: w(59), 2: w(59) + 0.15, 3: w(60)})
    cam = Cam()
    cam.push(t0, t1, (0, -4, 1.2), 26, 23, yaw=0, pitch=26, lens=24)
    cam.handheld(0.6)


@S(11, 61, 64, "Four became eight: four more pop in")
def s11(t0, t1):
    full_cafe(t0, t1, 8, pops={4: w(62), 5: w(62) + 0.12, 6: w(63), 7: w(63) + 0.12})
    cam = Cam()
    cam.push(t0, t1, (0, -4, 1.2), 30, 26, yaw=0, pitch=30, lens=24)
    cam.crash(w(63), 24, 30, 0.1)
    cam.handheld(0.6)


@S(12, 64, 71, "My cats carried food on their heads: close tracking on a waiter cat")
def s12(t0, t1):
    full_cafe(t0, t1, 8)
    c = worker("Calico", (-12, -4.5, 0), (-4, -4.5, 0), t0, t1, 90, name="wf")
    worker("Siamese", (-15.5, -4.5, 0), (-7.5, -4.5, 0), t0, t1, 90, name="wf2")
    cam = Cam()
    cam.track(c, t0, t1, offset=(5.8, -1.8, 1.5), look_up=1.6, lens=26)
    cam.handheld(0.8)
    sfx(t0 + 0.2, "ding", 0.4)


# ================================================================== LEGENDARY
@S(13, 71, 76, "Then I caught a Legendary: gold Siamese struts in")
def s13(t0, t1):
    full_cafe(t0, t1, 8)
    c = cat("Siamese", (-15, -4.5, 0), 90, "walk", 1.7)
    cb.walk(c, t0, t1, (-15, -4.5, 0), (-5, -4.5, 0), 0.2, 26)
    cb.wag(c, t0, t1, 0.6, 22)
    aura(c, GOLD, t0 + 0.02, r=2.4, z=1.9, power=500)
    cam = Cam()
    cam.track(c, t0, t1, offset=(6.5, -2.0, 1.4), look_up=1.8, lens=26)
    cam.crash(w(75), 26, 32, 0.1)
    cam.handheld(1.0)
    sfx(w(75), "sparkle", 0.7)


@S(14, 76, 83, "and the line went out the door: seen from the street, customers queue through the open door and down the path")
def s14(t0, t1):
    cafe_front(t0, t1)
    names = ["A", "B", "C", "D", "E", "F", "B", "A", "D", "C", "F", "E", "A", "C", "B", "E", "D"]
    for i, nm in enumerate(names):
        y = 5.6 - i * 2.55
        x = 0.35 * (-1) ** i
        c = cb.place(f"CatCafe_NPC_Customer_{nm}", (x, y - 1.3, 0), 180)
        cb.move(c.root, [(t0 + i * 0.05, (x, y - 1.3, 0)), (t1, (x, y, 0))])
    cam = Cam()
    cam.push(t0, t1, (0.3, -10.5, 3.0), 40, 35, yaw=-24, pitch=24, lens=24, yaw1=-18)
    cam.handheld(0.8)
    sfx(t0, "crowd", 0.7)
    sfx(t0 + 0.1, "door", 0.5)


@S(15, 83, 86, "Coins, every second: coins rain onto growing stacks on the counter beside the gold cat")
def s15(t0, t1):
    full_cafe(t0, t1, 8)
    c = cat("Siamese", (1.5, 6.9, 0), 0, "work")
    aura(c, GOLD, t0 + 0.01, power=350)
    coin_stacks("stk", [(-1.2, 8.3, 3.02, 9), (-0.35, 8.45, 3.02, 15), (3.3, 8.3, 3.02, 12), (4.15, 8.45, 3.02, 18), (5.0, 8.3, 3.02, 7)],
                t0 + 0.03, t1)
    cam = Cam()
    cam.push(t0, t1, (1.8, 7.8, 3.2), 11, 8.8, yaw=-18, pitch=14, lens=28)
    cam.crash(t0 + 0.05, 28, 33, 0.1)
    cam.handheld(0.8)
    sfx(t0, "cashier", 0.8)


# ================================================================== PAYOFF
@S(16, 86, 91, "And the players who laughed? Sheepish at the door")
def s16(t0, t1):
    town_scene()
    for i, x in enumerate((-4.5, -1.5, 1.5, 4.5)):
        k = townie(i + 1, t0, t1, "worried")
        k.pose(t0, loc=(x, -24 + abs(x) * 0.3, 0), rot=180, head=(0, 18, 0))
        k.pose(t1, head=((-1) ** i * 10, 22, 0))
    cam = Cam()
    cam.push(t0, t1, (0, -24, 3.0), 11, 9, yaw=180, pitch=4, lens=28, look=(0, -24, 3.2))
    cam.handheld(0.6)
    sfx(t0 + 0.2, "gasp", 0.4)


@S(17, 91, None, "Now they want a job at my cafe: players line up at the counter holding applications")
def s17(t0, t1):
    full_cafe(t0, t1, 8)
    c = cat("Siamese", (1.5, 7.2, 0), 180, "work")
    aura(c, GOLD, t0 + 0.01, power=300)
    Mp = mat("paper", hexc("#fbf6ea"), 0.8)
    for i, x in enumerate((-3.0, 0.0, 3.0)):
        k = townie(i + 1, t0, t1, "happy")
        k.pose(t0, loc=(1.5 + x, 4.0, 0), rot=0, armR=(150, 10), armL=(150, -10))
        pc = box(f"app{i}", (1.4, 0.05, 1.0), (1.5 + x, 3.2, 6.2), Mp, 0.02)
        cb.move(pc, [(t0, (1.5 + x, 3.2, 5.6)), (t0 + 0.3 + i * 0.1, (1.5 + x, 3.2, 6.4))])
    cam = Cam()
    cam.push(t0, t1, (1.5, 4.0, 4.6), 17, 14, yaw=0, pitch=4, lens=24, yaw1=8)
    cam.handheld(0.8)
    sfx(t0 + 0.2, "paper", 0.7)
    sfx(t0 + 0.5, "kids_laugh", 0.3)
