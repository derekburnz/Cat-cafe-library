"""broke_to_best v3: "In this world, one cat can change everything." Forty coins, all on cat food, a comet brings a Gold Mythical.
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


def comet(name, p0, p1, t0, t1, n=7):
    Mc = mat("comet", GOLD, 0.2, emit=GOLD, estr=8.0)
    head = sphere(name, 1.0, p0, Mc, seg=20)
    cb.move(head, [(t0, p0), (t1, p1)])
    for i in range(n):
        s = sphere(f"{name}_t{i}", 0.8 - i * 0.1, p0, mat(f"cometT{i}", GOLD, 0.2, emit=GOLD, estr=5.0, alpha=0.8 - i * 0.1), seg=12)
        d = 0.06 * (i + 1)
        cb.move(s, [(t0 + d, p0), (t1 + d, p1)])
    lt = light(name + "_lt", "POINT", p0, 4000, GOLD, 2.0)
    cb.move(lt, [(t0, p0), (t1, p1)])
    return head


# ================================================================== HOOK
@S(1, 0, 8, "HOOK: one cat can change everything: gold cat glows at the bowl, low angle")
def s01(t0, t1):
    street_bowl(t0, t1)
    c = gold_cat("DragonKnight", (BOWL[0] + 1.6, BOWL[1], 0), -80, "sit", 1.5)
    aura(c, GOLD, t0 + 0.02, r=2.4, z=1.9, power=700)
    cb.wag(c, t0, t1, 0.45, 24)
    confetti("cf1", (BOWL[0] + 1.6, BOWL[1], 5), (5, 3, 3), t0 + 0.1, 1.4, 40, 1, 8)
    cam = Cam()
    cam.push(t0, t1, (BOWL[0] + 1, BOWL[1], 1.4), 9, 5.5, yaw=-60, pitch=-4, lens=24, yaw1=-75)
    cam.crash(w(7), 24, 30, 0.1)
    cam.handheld(1.0)
    sfx(t0, "sparkle", 0.7)


# ================================================================== BROKE
@S(2, 8, 15, "I had forty coins left: four coins in a palm, close")
def s02(t0, t1):
    street_bowl(t0, t1, food=False)
    M = me(t0, t1, "worried")
    M.pose(t0, loc=(0, -18, 0), rot=180, head=(0, 28, 0), armR=(70, -5), armL=(70, 5))
    Mg = mat("coin_gold", hexc("#f2c14e"), 0.25, metal=0.7, emit=hexc("#f2a81e"), estr=0.6)
    for i in range(4):
        cyl(f"pc{i}", 0.3, 0.08, (0.1 * i - 0.15, -16.6, 3.2 + 0.09 * i), Mg, 20)
    cam = Cam()
    cam.push(t0, t1, (0, -16.6, 3.2), 5.0, 3.6, yaw=200, pitch=30, lens=30)
    cam.handheld(0.6)
    sfx(t0 + 0.2, "coin", 0.4)


@S(3, 15, 20, "No cats. No customers. Nothing: empty cafe, crickets")
def s03(t0, t1):
    room(t0, t1)
    cam = Cam()
    cam.push(t0, t1, (0, 0, 1.6), 22, 16, yaw=-10, pitch=12, lens=24)
    cam.handheld(0.4)
    sfx(t0, "crickets", 0.8)


@S(4, 20, 28, "So I spent every coin on cat food: coins fly onto the counter, a food bag pops")
def s04(t0, t1):
    room(t0, t1)
    M = me(t0, t1, "determined")
    M.pose(t0, loc=(0, 5.5, 0), rot=0, armR=(100, -10))
    coins("pay", (0, 6.5, 3.2), w(22), w(27), 0.14)
    bowl = cb.place("CatCafe_Item_FoodBowl", (0, 8.6, 3.0), 0)
    r = bowl.root
    r.scale = (0.01,) * 3; r.keyframe_insert("scale", frame=F(w(27) - 0.02))
    r.scale = (2.4,) * 3; r.keyframe_insert("scale", frame=F(w(27) + 0.15))
    r.scale = (2.0,) * 3; r.keyframe_insert("scale", frame=F(w(27) + 0.3))
    cam = Cam()
    cam.push(t0, t1, (0, 7, 3.0), 6.5, 5.5, yaw=200, pitch=14, lens=24)
    cam.handheld(0.8)
    sfx(w(27), "pop", 0.6)


@S(5, 28, 34, "My friends said I was crazy: players laugh")
def s05(t0, t1):
    town_scene()
    for i, x in enumerate((-3.0, 0.0, 3.0)):
        k = townie(i + 2, t0, t1, "joy")
        k.pose(t0, loc=(x, -24 + abs(x) * 0.3, 0), rot=180)
        laugh(k, t0 + i * 0.06, t1, rate=4.5 + i * 0.4, amp=1.2)
    cam = Cam()
    cam.push(t0, t1, (0, -24, 3.0), 11, 9, yaw=180, pitch=6, lens=26, look=(0, -24, 3.2))
    cam.handheld(1.2)
    sfx(t0 + 0.1, "kids_laugh", 0.8)


# ================================================================== THE WAIT
@S(6, 34, 43, "I put the bowl down and held my breath: low angle at the bowl")
def s06(t0, t1):
    street_bowl(t0, t1)
    M = me(t0, t1, "worried")
    M.pose(t0, loc=(BOWL[0], BOWL[1] - 3.0, 0), rot=180, head=(0, 20, 0))
    cam = Cam()
    cam.push(t0, t1, (BOWL[0], BOWL[1] - 1.5, 2.6), 9, 7, yaw=150, pitch=6, lens=26)
    cam.handheld(0.5)
    sfx(w(40), "gasp", 0.3)


@S(7, 43, 47, "One minute. Two minutes: the bowl alone, wind")
def s07(t0, t1):
    street_bowl(t0, t1)
    cam = Cam()
    cam.push(t0, t1, (BOWL[0], BOWL[1], 0.6), 8, 7, yaw=150, pitch=18, lens=28, yaw1=170)
    cam.handheld(0.2)
    sfx(t0, "wind", 0.6)
    sfx(w(44), "ding", 0.3)
    sfx(w(46), "ding", 0.3)


# ================================================================== COMET
@S(8, 47, 54, "Then a comet streaked across the sky")
def s08(t0, t1):
    sky_scene((0, 0, 60))
    comet("cm8", (-6.5, 0, 71), (6.5, 0, 50), t0 - 0.1, t1 + 0.25)
    cam = Cam()
    cam.push(t0, t1, (0, 0, 60), 16, 13, yaw=180, pitch=0, lens=20)
    cam.handheld(1.0)
    sfx(t0, "rocket", 0.7)


@S(9, 54, 63, "and a cat landed right next to my bowl: thud, puff")
def s09(t0, t1):
    street_bowl(t0, t1)
    tl = w(57) + 0.1
    c = gold_cat("DragonKnight", (BOWL[0] + 1.6, BOWL[1], 12), -72, "sit", 1.5)
    cb.move(c.root, [(t0, (BOWL[0] + 1.6, BOWL[1], 14)), (tl, (BOWL[0] + 1.6, BOWL[1], 0))])
    aura(c, GOLD, t0 + 0.02, r=2.4, z=1.9, power=700)
    puff("land", (BOWL[0] + 1.6, BOWL[1], 0.4), tl, 1.1)
    cam = Cam()
    cam.push(t0, t1, (BOWL[0] + 1, BOWL[1], 1.6), 10, 8, yaw=-60, pitch=6, lens=24)
    cam.crash(tl, 24, 32, 0.1)
    cam.handheld(1.2)
    sfx(tl, "thud", 0.9)
    sfx(tl + 0.05, "poof", 0.6)


@S(10, 63, 69, "Gold Mythical! 0.09%: gold pillar, confetti")
def s10(t0, t1):
    street_bowl(t0, t1)
    c = gold_cat("DragonKnight", (BOWL[0] + 1.6, BOWL[1], 0), -72, "sit", 1.5)
    pillar((BOWL[0] + 1.6, BOWL[1], 0), GOLD, t0 + 0.02, t1, r=2.2, estr=1.6, alpha=0.14)
    aura(c, GOLD, t0 + 0.02, r=2.6, z=1.9, power=900)
    confetti("cf10", (BOWL[0] + 1.6, BOWL[1], 5), (6, 3, 4), t0 + 0.1, 1.6, 70, 10, 10)
    cam = Cam()
    cam.push(t0, t1, (BOWL[0] + 1.6, BOWL[1], 3.0), 13, 9, yaw=-70, pitch=6, lens=24)
    cam.crash(t0 + 0.05, 24, 32, 0.1)
    cam.handheld(1.4)
    sfx(t0, "cheer", 0.8)
    sfx(t0, "confetti")


# ================================================================== PAYOFF
@S(11, 69, 76, "The best cat in the whole server: it struts down the street, players gasp")
def s11(t0, t1):
    street()
    c = gold_cat("DragonKnight", (0, -20, 0), 0, "walk", 1.7)
    cb.walk(c, t0, t1, (0, -20, 0), (0, -32, 0), 0.2, 26)
    cb.wag(c, t0, t1, 0.6, 22)
    aura(c, GOLD, t0 + 0.02, r=2.4, z=1.9, power=500)
    for i, (x, rot) in enumerate(((-5, 90), (5, -90), (-6, 80))):
        k = townie(i + 2, t0, t1, "gasp")
        k.pose(t0, loc=(x, -27 - i * 2, 0), rot=rot)
        look_at(k, t0 + 0.2, (0, -26, 2))
    cam = Cam()
    cam.track(c, t0, t1, offset=(2.2, -9.5, 1.2), look_up=1.6, lens=26)
    cam.handheld(1.0)
    sfx(t0, "sparkle", 0.5)


@S(12, 76, 80, "Now everyone is jealous: grumpy faces")
def s12(t0, t1):
    town_scene()
    for i, x in enumerate((-3.0, 0.0, 3.0)):
        k = townie(i + 2, t0, t1, "angry")
        k.pose(t0, loc=(x, -24 + abs(x) * 0.3, 0), rot=180, torso=(0, 0, 0))
        k.pose(t0, armL=(30, 60), armR=(30, 60))
    cam = Cam()
    cam.push(t0, t1, (0, -24, 4.2), 9, 7, yaw=180, pitch=2, lens=28, look=(0, -24, 4.4))
    cam.handheld(0.7)
    sfx(t0 + 0.1, "snort", 0.5)


@S(13, 80, None, "And my cafe? Never empty again: full cafe, gold cat at the counter, coins")
def s13(t0, t1):
    full_cafe(t0, t1, 8)
    c = gold_cat("DragonKnight", (1.5, 6.9, 0), 0, "work")
    aura(c, GOLD, t0 + 0.01, power=350)
    for i, nm in enumerate("ABCDEF"):
        x, y = TABLES8[i]
        cb.place(f"CatCafe_NPC_Customer_{nm}_Sit", (x + 2.6, y, 0), 90)
    worker("Calico", (-13, -4.5, 0), (-3, -4.5, 0), t0, t1, 90, name="b1")
    coin_stacks("stk", [(-1.2, 8.3, 3.02, 12), (-0.35, 8.45, 3.02, 20), (3.3, 8.3, 3.02, 16), (4.15, 8.45, 3.02, 24), (5.0, 8.3, 3.02, 10)],
                w(83), t1)
    cam = Cam()
    cam.push(t0, t1, (0, -2, 2.0), 24, 18, yaw=-15, pitch=16, lens=24, yaw1=0)
    cam.handheld(0.8)
    sfx(t0, "crowd", 0.6)
    sfx(w(83), "cashier", 0.7)
