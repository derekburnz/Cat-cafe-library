"""it_chose_me v3: "In this world, the rarest cats only come to you for the right food." Nothing stays, one bowl, a Gold Mythical chooses me.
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


import gold as _gold


def gold_cat(name, loc, rot=0.0, body="walk", s=CS):
    """The game's own gold version of a cat (gold.py builds it from the base model), so a Gold Mythical looks like one."""
    key = f"CatCafe_Cat_{name}_Gold{cb.cats.SUFFIX[body]}"
    if key not in cb._ASSETS:
        cb._ASSETS[key] = (lambda m, n=name, b=body: _gold.build_gold(n, m, b),)
    return cb.place(key, loc, rot, s)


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


def pillar(loc, color, t_on, t1, h=16, r=1.3, estr=4.0, alpha=0.45):
    c = lin(color)
    p = cyl("pillar", r, h, (loc[0], loc[1], loc[2] + h / 2), mat("pillar", c, 0.3, emit=c, estr=estr, alpha=alpha), 32)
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


BOWL = (0, -24, 0)


def street_bowl(t0, t1, food=True):
    town_scene()
    cb.place("CatCafe_Item_FoodBowl", BOWL, 0)
    if food:
        Mk = mat("kibble", hexc("#b8743a"), 0.7)
        rnd = random.Random(2)
        for i in range(10):
            sphere(f"kb{i}", 0.13, (BOWL[0] + rnd.uniform(-0.35, 0.35), BOWL[1] + rnd.uniform(-0.35, 0.35), 0.42), Mk, seg=8)


def alley_set():
    world((0.55, 0.6, 0.85), 0.5)
    W.sun(2.2, rot=(55, 0, -30))
    box("alley_ground", (40, 40, 0.4), (0, 0, -0.2), mat("asphalt", hexc("#5a5a66"), 0.9), 0)
    cb.place("CatCafe_Alley_Dumpster", (-4, 3, 0), 0)
    cb.place("CatCafe_Alley_CrateStack", (3.5, 3.5, 0), 0)
    cb.place("CatCafe_Alley_StreetLamp", (6.5, 1, 0), 0)
    box("alley_wall", (40, 0.6, 14), (0, 6.5, 7), mat("brick", hexc("#b4614a"), 0.9), 0)


def park_set():
    world((0.62, 0.78, 1.0), 0.55)
    W.sun(3.2, rot=(50, 0, 30))
    box("park_grass", (80, 80, 0.4), (0, 0, -0.2), mat("park_grass", hexc("#7cc46a"), 0.9), 0)
    rnd = random.Random(5)
    for i in range(8):
        x, y = rnd.uniform(-14, 14), rnd.uniform(6, 18)
        cyl(f"pt{i}", 0.5, 4, (x, y, 2), mat("trunk", hexc("#8a5a32"), 0.8))
        sphere(f"pc{i}", rnd.uniform(2.4, 3.2), (x, y, 5.4), mat("leaf", hexc("#4f9e4a"), 0.8))


def snow_set():
    world((0.75, 0.85, 1.0), 0.6)
    W.sun(3.0, rot=(50, 0, 40))
    box("snow_ground", (80, 80, 0.4), (0, 0, -0.2), mat("snow", hexc("#f4f8ff"), 0.6), 0)
    rnd = random.Random(9)
    Mt = mat("pine_s", hexc("#2f5d3a"), 0.85)
    Ms = mat("snowcap", hexc("#ffffff"), 0.5)
    for i in range(12):
        x, y = rnd.uniform(-16, 16), rnd.uniform(4, 22)
        cyl(f"st{i}", 0.45, 3, (x, y, 1.5), mat("trunk", hexc("#6b4428"), 0.8))
        for j, (r, z) in enumerate(((2.6, 3.8), (2.0, 5.4), (1.3, 6.8))):
            cyl(f"sp{i}_{j}", r, 1.6, (x, y, z), Mt, 10)
            cyl(f"sc{i}_{j}", r * 0.75, 0.3, (x, y, z + 0.9), Ms, 10)
    for i in range(3):
        box(f"mtn{i}", (30, 30, 30), (-30 + i * 30, 60, 0), mat("mtn", hexc("#e8eef8"), 0.7), 0, rot=(0, 45, 0))


def runaway(ct, p0, p1, t0, t1, rot):
    c = cat(ct, p0, rot)
    cb.walk(c, t0, t1, p0, p1, 0.1, 34)
    return c


# ================================================================== HOOK
@S(1, 0, 14, "HOOK: a gold glow at the bowl on the street, the right food")
def s01(t0, t1):
    street_bowl(t0, t1)
    c = gold_cat("Midnight", (BOWL[0], BOWL[1] - 1.6, 0), 180, "sit", 1.5)
    aura(c, GOLD, t0 + 0.02, r=2.4, z=1.9, power=600)
    cb.wag(c, t0, t1, 0.5, 22)
    cam = Cam()
    cam.push(t0, t1, (BOWL[0], BOWL[1] - 1, 1.2), 11, 6.0, yaw=200, pitch=10, lens=24, yaw1=185)
    cam.crash(w(13), 24, 30, 0.1)
    cam.handheld(1.0)
    sfx(t0, "sparkle", 0.6)
    sfx(w(13), "whoosh", 0.5)


# ================================================================== CHASE
@S(2, 14, 22, "Every cat I chased ran away: Me runs after a cat in the alley")
def s02(t0, t1):
    alley_set()
    runaway("Calico", (-2, -4, 0), (6, -4, 0), t0, t1, 90)
    M = me(t0, t1, "worried")
    M.pose(t0, loc=(-7, -4, 0), rot=-90, armL=(80, 10), armR=(80, -10))
    M.pose(t1, loc=(4, -4, 0))
    cam = Cam()
    cam.push(t0, t1, (0, -4, 2.0), 14, 13, yaw=-5, pitch=8, lens=24, yaw1=15)
    cam.handheld(1.3)
    sfx(t0, "footsteps", 0.6)


@S(3, 22, 24, "The alley: a cat bolts out of frame")
def s03(t0, t1):
    alley_set()
    runaway("Tabby", (-1, -1, 0), (3, -1.5, 0), t0, t1, 90)
    cam = Cam()
    cam.push(t0, t1, (1, -1, 1.2), 8, 7, yaw=-15, pitch=8, lens=28)
    cam.handheld(1.2)
    sfx(t0, "whoosh", 0.5)


@S(4, 24, 26, "The park: a cat dashes behind a tree")
def s04(t0, t1):
    park_set()
    runaway("Persian", (0, 0, 0), (-4, 3, 0), t0, t1, -120)
    cam = Cam()
    cam.push(t0, t1, (-1, 1, 1.2), 9, 8, yaw=10, pitch=8, lens=28)
    cam.handheld(1.2)
    sfx(t0, "whoosh", 0.5)


@S(5, 26, 30, "Even the snowy mountain: a cat runs off through the snow")
def s05(t0, t1):
    snow_set()
    runaway("Tuxedo", (5, -2, 0), (8, 3, 0), t0, t1, 150)
    M = me(t0, t1, "worried")
    M.pose(t0, loc=(-2, -6, 0), rot=170)
    M.pose(t1, loc=(-1, -3, 0), head=(0, 10, 0))
    cam = Cam()
    cam.push(t0, t1, (0, 0, 2.0), 16, 13, yaw=-20, pitch=12, lens=24)
    cam.handheld(1.0)
    sfx(t0, "wind", 0.6)


# ================================================================== THE BOWL
@S(6, 30, 41, "So I went home and filled my bowl one last time: kibble pours in")
def s06(t0, t1):
    street_bowl(t0, t1, food=False)
    Mk = mat("kibble", hexc("#b8743a"), 0.7)
    rnd = random.Random(6)
    tf = w(35)
    for i in range(18):
        t = tf + i * 0.05
        p = (BOWL[0] + rnd.uniform(-0.3, 0.3), BOWL[1] + rnd.uniform(-0.3, 0.3))
        k = sphere(f"kp{i}", 0.13, (p[0], p[1], 3.0), Mk, seg=8)
        sets.set_obj_visible(k, t - 0.02, False); sets.set_obj_visible(k, t, True)
        k.keyframe_insert("location", frame=F(t))
        k.location = (p[0], p[1], 0.42); k.keyframe_insert("location", frame=F(t + 0.3))
    M = me(t0, t1, "determined")
    M.pose(t0, loc=(BOWL[0] + 1.6, BOWL[1] + 1.2, 0), rot=135, armR=(110, 10))
    cam = Cam()
    cam.push(t0, t1, (BOWL[0], BOWL[1], 0.6), 7, 4.5, yaw=200, pitch=30, lens=28)
    cam.handheld(0.7)
    sfx(tf, "pop", 0.5)
    sfx(tf + 0.2, "clink", 0.5)


@S(7, 41, 44, "Then I waited: Me sits by the bowl, crickets")
def s07(t0, t1):
    street_bowl(t0, t1)
    M = me(t0, t1, "bored")
    M.pose(t0, loc=(BOWL[0] + 2.0, BOWL[1] + 1.5, -1.2), rot=150, legL=(90, 0), legR=(90, 0), hipz=-1.0)
    cam = Cam()
    cam.push(t0, t1, (BOWL[0] + 1, BOWL[1], 1.4), 12, 11, yaw=190, pitch=8, lens=26)
    cam.handheld(0.3)
    sfx(t0, "crickets", 0.7)


@S(8, 44, 52, "Something glowed at the end of the street: gold light far away")
def s08(t0, t1):
    street_bowl(t0, t1)
    c = gold_cat("Midnight", (0, -50, 0), 0, "walk", 1.5)
    cb.walk(c, t0, t1, (0, -50, 0), (0, -42, 0), 0.2, 24)
    aura(c, GOLD, t0 + 0.02, r=2.6, z=1.9, power=1500)
    cam = Cam()
    cam.push(t0, t1, (0, -40, 2.0), 18, 12, yaw=180, pitch=4, lens=40, look=(0, -46, 1.8))
    cam.handheld(0.6)
    sfx(w(45), "rise", 0.6)


@S(9, 52, 58, "It walked right past everyone else: townies reach out, it ignores them")
def s09(t0, t1):
    street_bowl(t0, t1)
    c = gold_cat("Midnight", (0, -40, 0), 0, "walk", 1.5)
    cb.walk(c, t0, t1, (0, -40, 0), (0, -28, 0), 0.2, 24)
    cb.turn(c.root, [(t0, 180)])
    aura(c, GOLD, t0 + 0.02, r=2.4, z=1.9, power=600)
    for i, (x, y, rot) in enumerate(((-3.5, -36, -90), (3.5, -33, 90), (-3.5, -30, -90))):
        k = townie(i + 1, t0, t1, "gasp")
        k.pose(t0, loc=(x, y, 0), rot=rot, armL=(70, 10), armR=(70, -10))
        look_at(k, t0 + 0.2, (0, y, 1))
    cam = Cam()
    cam.track(c, t0, t1, offset=(2.5, 9, 1.6), look_up=1.6, lens=24)
    cam.handheld(1.0)
    sfx(t0 + 0.3, "gasp", 0.5)


@S(10, 58, 64, "and sat down at my bowl: close up")
def s10(t0, t1):
    street_bowl(t0, t1)
    c = gold_cat("Midnight", (BOWL[0], BOWL[1] - 3, 0), 180, "walk", 1.5)
    cb.move(c.root, [(t0, (BOWL[0], BOWL[1] - 3, 0)), (w(59), (BOWL[0], BOWL[1] - 1.6, 0))])
    cb.turn(c.root, [(t0, 180), (w(60), 180)])
    aura(c, GOLD, t0 + 0.02, r=2.4, z=1.9, power=600)
    cb.bend(c, "Head", [(w(60), (0, 0, 0)), (w(62), (20, 0, 0))])
    cam = Cam()
    cam.push(t0, t1, (BOWL[0], BOWL[1] - 1.2, 1.3), 8, 6.0, yaw=200, pitch=10, lens=28)
    cam.handheld(0.6)
    sfx(w(60), "meow", 0.6)


@S(11, 64, 71, "Gold Mythical! 0.09%: gold pillar and confetti")
def s11(t0, t1):
    street_bowl(t0, t1)
    c = gold_cat("Midnight", (BOWL[0], BOWL[1] - 1.6, 0), 180, "sit", 1.5)
    pillar((BOWL[0], BOWL[1] - 1.6, 0), GOLD, t0 + 0.02, t1, r=2.2, estr=1.6, alpha=0.14)
    aura(c, GOLD, t0 + 0.02, r=2.6, z=1.9, power=900)
    confetti("cf11", (BOWL[0], BOWL[1] - 1.6, 5), (6, 3, 4), t0 + 0.1, 1.6, 70, 11, 10)
    cam = Cam()
    cam.push(t0, t1, (BOWL[0], BOWL[1] - 1.2, 2.6), 13, 9, yaw=195, pitch=8, lens=24)
    cam.crash(t0 + 0.05, 24, 32, 0.1)
    cam.handheld(1.4)
    sfx(t0, "cheer", 0.8)
    sfx(t0, "confetti")


@S(12, 71, 79, "Out of the whole server, it chose me: cat looks up at Me")
def s12(t0, t1):
    street_bowl(t0, t1)
    c = gold_cat("Midnight", (BOWL[0], BOWL[1] - 1.6, 0), 0, "sit", 1.5)
    aura(c, GOLD, t0 + 0.02, r=2.4, z=1.9, power=500)
    cb.bend(c, "Head", [(t0, (0, 0, 0)), (t0 + 0.4, (-24, 0, 0))])
    M = me(t0, t1, "joy")
    M.pose(t0, loc=(BOWL[0], BOWL[1] - 4.2, 0), rot=180, head=(0, 25, 0))
    cam = Cam()
    cam.push(t0, t1, (BOWL[0], BOWL[1] - 2.5, 2.2), 10, 8, yaw=60, pitch=8, lens=26)
    cam.handheld(0.7)
    sfx(w(77), "aww", 0.5)


@S(13, 79, 86, "Now everyone wants to trade for it: players crowd in, arms out")
def s13(t0, t1):
    street_bowl(t0, t1)
    M = me(t0, t1, "smug")
    M.pose(t0, loc=(BOWL[0], BOWL[1] - 4.2, 0), rot=0, armL=(80, 10), armR=(80, -10))
    c = gold_cat("Midnight", (BOWL[0], BOWL[1] - 5.6, 2.6), 0, "sit", 1.0)
    aura(c, GOLD, t0 + 0.02, r=1.8, z=1.2, power=400)
    for i, (x, y) in enumerate(((-4, -10), (-1.3, -11), (1.3, -11), (4, -10))):
        k = townie(i + 1, t0, t1, "gasp")
        k.pose(t0, loc=(BOWL[0] + x, BOWL[1] + y - 2, 0), rot=180, armL=(90, 5), armR=(90, -5))
        k.pose(t1, loc=(BOWL[0] + x, BOWL[1] + y, 0))
    cam = Cam()
    cam.push(t0, t1, (BOWL[0], BOWL[1] - 6, 3.6), 15, 13, yaw=-30, pitch=22, lens=24, yaw1=-20)
    cam.handheld(1.0)
    sfx(t0, "crowd", 0.6)


@S(14, 86, None, "Not a chance: Me shakes head holding the gold cat")
def s14(t0, t1):
    street_bowl(t0, t1)
    M = me(t0, t1, "smug")
    M.pose(t0, loc=(BOWL[0], BOWL[1] - 4.2, 0), rot=0, armL=(80, 10), armR=(80, -10))
    for j, t in enumerate((t0 + 0.1, t0 + 0.3, t0 + 0.5, t0 + 0.7)):
        M.pose(t, head=(18 if j % 2 == 0 else -18, 0, 0))
    M.pose(t0 + 0.9, head=(0, 0, 0))
    c = gold_cat("Midnight", (BOWL[0], BOWL[1] - 5.6, 2.6), 0, "sit", 1.0)
    aura(c, GOLD, t0 + 0.02, r=1.8, z=1.2, power=400)
    cam = Cam()
    cam.push(t0, t1, (BOWL[0], BOWL[1] - 5, 3.6), 7, 5.5, yaw=0, pitch=4, lens=30)
    cam.crash(t0 + 0.05, 30, 36, 0.08)
    cam.handheld(0.8)
    sfx(t0 + 0.1, "rimshot", 0.5)
