"""Area kit drafts for Derek (design v0.6, areas-and-stations.md Part A and B): Neighbourhood, Woods and Sewer kit
pieces, a hub vignette per area, the Spin Wheel station and Index Boards. Scratch drafts for picking, not repo
assets yet: pivot at the base centre, front -Y (Roblox -Z), studs, palette swatches only.
usage: python area_drafts.py -- outdir area [pieces]      area = nb | woods | sewer | stations
"""
import math
import os
import sys

BL = "/home/claude/purr-pot/assets/cat-cafe/blender"
sys.path.insert(0, BL)
import bpy  # noqa: E402
from mathutils import Matrix, Vector  # noqa: E402

import common  # noqa: E402
import palette  # noqa: E402
from common import RB, Builder  # noqa: E402

PI = math.pi


def rx(d):
    return (math.radians(d), "X")


def ry(d):
    return (math.radians(d), "Y")


def rz(d):
    return (math.radians(d), "Z")


# ------------------------------------------------------------------------------------------ shared bits --
def gable(b, cx, cy, z0, w, d, h, wall, roof, over=0.6, thick=0.4):
    """Front-gable roof on a box of width w (x) and depth d (y) whose walls end at z0: a gable triangle in the wall
    colour facing the front, two roof slabs meeting at a ridge that runs front to back."""
    b.fan((cx, cy, z0), (0, h), [(-w / 2, 0), (w / 2, 0)], d, wall, rot=rx(90))
    a = math.atan2(h, w / 2)
    L = math.hypot(w / 2, h) + over
    for s in (-1, 1):                                   # s -1 the left slab (down toward -X), +1 the right
        out = (s * math.cos(a), -math.sin(a))           # from the ridge toward this eave, in (x, z)
        nrm = (s * math.sin(a), math.cos(a))
        c = (cx + s * w / 4 + out[0] * over / 2 + nrm[0] * thick / 2, cy,
             z0 + h / 2 + out[1] * over / 2 + nrm[1] * thick / 2)
        b.box(c, (L, d + 2 * over, thick), roof, rot=ry(s * math.degrees(a)))
    b.box((cx, cy, z0 + h + 0.15), (0.5, d + 2 * over, 0.35), roof, bevel=False)          # ridge cap


def window(b, x, y, z, w, h, frame="offwhite", pane="glass", sill=True, cross=True):
    """A window on a wall facing -Y at depth y: frame, pane, a cross bar and a sill."""
    b.box((x, y - 0.06, z), (w + 0.4, 0.2, h + 0.4), frame, bevel=False)
    b.box((x, y - 0.18, z), (w, 0.06, h), pane, bevel=False)
    if cross:
        b.box((x, y - 0.22, z), (0.14, 0.05, h), frame, bevel=False)
        b.box((x, y - 0.22, z), (w, 0.05, 0.14), frame, bevel=False)
    if sill:
        b.box((x, y - 0.3, z - h / 2 - 0.25), (w + 0.7, 0.5, 0.2), frame, bevel=False)


def flowers(b, x, y, z, n=5, r=0.7, cols=("blush", "pastel_butter", "neon_pink", "pastel_lilac", "offwhite"), seed=0):
    for i in range(n):
        a = 2 * PI * (i + 0.3 * seed) / n + seed
        px, py = x + r * math.cos(a) * (0.5 + 0.5 * ((i * 7 + seed) % 3) / 2), y + r * math.sin(a) * 0.8
        b.box_base((px, py, z), (0.08, 0.08, 0.45), "leaf_dark", bevel=False)
        b.ico((px, py, z + 0.5), 0.2, cols[(i + seed) % len(cols)], subdivisions=1)


def tree_round(b, x, y, z=0.0, h=7.0, r=2.6, leaf="leaf_green", trunk="fur_brown"):
    b.cyl_base((x, y, z), 0.45, h * 0.6, trunk, segments=8, radius2=0.35)
    b.ico((x, y, z + h * 0.72), r, leaf, subdivisions=1)
    b.ico((x + r * 0.6, y - r * 0.2, z + h * 0.62), r * 0.6, leaf, subdivisions=1)
    b.ico((x - r * 0.55, y + r * 0.3, z + h * 0.66), r * 0.62, leaf, subdivisions=1)


def proxy(b, x, y, rotz=0.0):
    """An R15 player for scale (5 studs tall), as in poses.r15_proxy."""
    c, s = math.cos(math.radians(rotz)), math.sin(math.radians(rotz))

    def p(dx, dy, dz):
        return (x + dx * c - dy * s, y + dx * s + dy * c, dz)
    for dx in (-0.5, 0.5):
        b.box(p(dx, 0, 1.0), (0.9, 1.0, 2.0), "pants_navy", bevel=False, rot=rz(rotz))
    b.box(p(0, 0, 3.1), (2.0, 1.0, 2.2), "shirt_blue", bevel=False, rot=rz(rotz))
    b.box(p(0, 0, 4.85), (1.2, 1.2, 1.2), "skin_light", bevel=False, rot=rz(rotz))
    for dx in (-1.5, 1.5):
        b.box(p(dx, 0, 3.2), (1.0, 1.0, 2.0), "skin_light", bevel=False, rot=rz(rotz))


def board(b, w, h, face, frame, z0=2.2, posts="dark_wood", roof=None, header=None):
    """Index Board: two posts, a framed board (the 8 x 5 Screen), an optional little roof."""
    for sx in (-1, 1):
        b.box_base((sx * (w / 2 + 0.35), 0, 0), (0.5, 0.5, z0 + h + 0.6), posts)
    b.box((0, 0.05, z0 + h / 2), (w + 0.6, 0.4, h + 0.6), frame)
    b.box((0, -0.18, z0 + h / 2), (w, 0.1, h), face, bevel=False)                         # the Screen
    for i in range(10):                                                                    # cat cards
        cx, cz = -w / 2 + 0.9 + (i % 5) * (w - 1.8) / 4, z0 + h * (0.62 if i < 5 else 0.28)
        b.box((cx, -0.25, cz), (1.1, 0.04, 1.3), "offwhite", bevel=False)
        b.box((cx, -0.28, cz + 0.05), (0.6, 0.03, 0.55), "fur_black" if i % 3 else "fur_orange", bevel=False)
        b.pyramid((cx - 0.18, -0.28, cz + 0.32), 0.18, 0.18, "fur_black" if i % 3 else "fur_orange")
        b.pyramid((cx + 0.18, -0.28, cz + 0.32), 0.18, 0.18, "fur_black" if i % 3 else "fur_orange")
    if roof:
        b.box((0, -0.2, z0 + h + 0.75), (w + 1.8, 1.6, 0.3), roof, rot=rx(-12))


# ------------------------------------------------------------------------------------------ neighbourhood --
NB_WALLS = {"A": ("blush", "pants_navy", "offwhite"), "B": ("mint", "dark_wood", "offwhite"),
            "C": ("pastel_butter", "terracotta", "offwhite")}


def nb_house(letter):
    def build(mat):
        wall, roof, trim = NB_WALLS[letter]
        b = Builder()
        W, D, H1, H2 = 20.0, 10.0, 8.0, 15.5
        b.box_base((0, 0, 0), (W + 0.4, D + 0.4, 0.8), "concrete")                       # foundation
        b.box_base((0, 0, 0.8), (W, D, H2 - 0.8), wall)
        b.box((0, -D / 2 - 0.05, H1), (W + 0.3, 0.3, 0.4), trim, bevel=False)            # floor line
        for sx in (-1, 1):
            b.box_base((sx * (W / 2 + 0.05), -D / 2 + 0.2, 0.8), (0.4, 0.5, H2 - 0.8), trim, bevel=False)   # corners
        gable(b, 0, 0, H2, W, D, 5.0 if letter != "C" else 4.0, wall, roof)
        fy = -D / 2
        if letter == "A":
            window(b, 4.5, fy, 4.4, 4.5, 3.2)
            for x in (-5, 5):
                window(b, x, fy, 11.5, 3.0, 3.0)
            window(b, 0, fy, 18.0, 1.6, 1.6, sill=False)                                 # attic
            door_x = -4.5
            b.box_base((7.5, 2, H2 + 2), (1.6, 1.6, 6.0), "brick")                        # chimney
        elif letter == "B":
            window(b, -5, fy, 4.4, 3.2, 3.2)
            window(b, 5, fy, 4.4, 3.2, 3.2)
            window(b, -5, fy, 11.5, 3.0, 3.0)
            window(b, 5, fy, 11.5, 3.0, 3.0)
            b.cyl((0, fy - 0.1, 18.0), 1.1, 0.3, trim, segments=12, rot=rx(90))           # round attic window
            b.cyl((0, fy - 0.25, 18.0), 0.8, 0.1, "glass", segments=12, rot=rx(90))
            door_x = 0.0
        else:
            for x in (-6, 6):
                window(b, x, fy, 4.4, 3.4, 3.2)
            b.box((0, fy - 1.2, 11.5), (8.0, 2.4, 0.4), trim)                             # balcony
            for i in range(9):
                b.box_base((-3.8 + i * 0.95, fy - 2.3, 11.7), (0.2, 0.2, 1.4), trim, bevel=False)
            b.box((0, fy - 2.3, 13.2), (8.0, 0.3, 0.25), trim, bevel=False)
            window(b, 0, fy, 12.6, 3.4, 2.8, sill=False)
            door_x = 0.0
        # door, porch, steps, porch light and bench
        b.box_base((door_x, fy - 0.1, 0.8), (3.2, 0.3, 6.2), trim, bevel=False)
        b.box_base((door_x, fy - 0.22, 0.8), (2.6, 0.2, 5.7), "shirt_red" if letter != "B" else "sign_teal", bevel=False)
        b.box((door_x + 0.9, fy - 0.42, 3.6), (0.25, 0.2, 0.25), "rarity_legend", bevel=False)  # knob
        px0, px1 = (door_x - 4.5, door_x + 4.5) if letter != "B" else (-W / 2 + 0.5, W / 2 - 0.5)
        pw, pd = px1 - px0, 4.0
        pc = (px0 + px1) / 2
        b.box_base((pc, fy - pd / 2, 0), (pw, pd, 1.0), "caramel_wood")
        for i in range(2):
            b.box_base((door_x, fy - pd - 0.6 - i * 0.8, 0), (3.6, 0.8, 0.66 - i * 0.33), "caramel_wood")
        for x in (px0 + 0.4, px1 - 0.4):
            b.box_base((x, fy - pd + 0.4, 1.0), (0.5, 0.5, 6.0), trim)
        b.box((pc, fy - pd / 2 + 0.2, 7.3), (pw + 0.6, pd + 1.0, 0.4), roof, rot=rx(8))
        b.box((door_x - 2.0, fy - 0.35, 6.4), (0.5, 0.5, 0.7), "lamp_warm", bevel=False)   # porch light
        bx = px1 - 2.5
        b.box_base((bx, fy - 1.2, 1.0), (2.6, 0.9, 0.9), "caramel_wood")                     # porch bench
        b.box((bx, fy - 0.8, 2.6), (2.6, 0.2, 1.0), "caramel_wood")
        # gutter and downpipe on the right corner
        b.box((0, fy - 0.35, H2 + 0.1), (W + 0.6, 0.5, 0.35), "metal", bevel=False)
        b.box_base((W / 2 + 0.1, fy - 0.35, 0.3), (0.4, 0.4, H2), "metal", bevel=False)
        return [b.finalize(f"CatCafe_Neighbourhood_HouseFront{letter}", mat)]
    return build


def nb_fence(mat, gate=False):
    b = Builder()
    L = 8.0
    for i in range(17):
        x = -L / 2 + 0.25 + i * (L - 0.5) / 16
        if gate and abs(x) < 1.6:
            continue
        b.box_base((x, 0, 0), (0.32, 0.12, 2.4), "offwhite", bevel=False)
        b.pyramid((x, 0, 2.4), 0.32, 0.3, "offwhite")
    for z in (0.7, 1.8):
        b.box((0, 0.12, z), (L, 0.12, 0.25), "offwhite", bevel=False)
    for x in (-L / 2, L / 2):
        b.box_base((x, 0.05, 0), (0.45, 0.45, 2.8), "offwhite")
    if gate:
        for i in range(6):
            b.box_base((-1.2 + i * 0.48, -0.4, 0.15), (0.28, 0.1, 2.0), "offwhite", bevel=False, rot=rz(30))
        b.box((-0.1, -0.7, 1.5), (2.6, 0.1, 0.2), "offwhite", bevel=False, rot=rz(30))
    return [b.finalize("CatCafe_Neighbourhood_PicketFence" + ("Gate" if gate else ""), mat)]


def nb_mailbox(mat):
    b = Builder()
    b.box_base((0, 0, 0), (0.35, 0.35, 3.4), "dark_wood")
    b.box_base((0, 0, 3.4), (0.9, 1.6, 0.7), "shirt_blue")
    b.cyl((0, 0, 4.1), 0.45, 1.6, "shirt_blue", segments=10, rot=rx(90), scale=(1, 1, 1))
    b.box_base((0.55, 0.3, 3.7), (0.1, 0.2, 1.2), "bowl_red", bevel=False)                  # flag up
    b.box((0.55, 0.0, 4.75), (0.1, 0.6, 0.35), "bowl_red", bevel=False)
    b.box((0, -0.82, 3.9), (0.5, 0.06, 0.15), "offwhite", bevel=False)
    return [b.finalize("CatCafe_Neighbourhood_Mailbox", mat)]


def nb_hedge(mat):
    b = Builder()
    b.box_base((0, 0, 0), (6.0, 1.6, 2.4), "leaf_dark")
    for x in (-2.2, -0.6, 1.0, 2.4):
        b.ico((x, -0.2, 2.3), 0.9, "leaf_dark", subdivisions=1, scale=(1, 0.9, 0.6))
    return [b.finalize("CatCafe_Neighbourhood_Hedge", mat)]


def nb_flowerbed(mat):
    b = Builder()
    b.box_base((0, 0, 0), (5.0, 2.2, 0.6), "brick")
    b.box_base((0, 0, 0.3), (4.6, 1.8, 0.4), "choco", bevel=False)
    for i, x in enumerate((-1.6, -0.2, 1.4)):
        flowers(b, x, 0, 0.7, n=5, r=0.6, seed=i)
    return [b.finalize("CatCafe_Neighbourhood_FlowerBed", mat)]


def nb_gnome(mat):
    b = Builder()
    b.cyl_base((0, 0, 0), 0.5, 0.25, "leaf_green", segments=10)
    b.cyl_base((0, 0, 0.25), 0.45, 0.9, "shirt_blue", segments=10, radius2=0.35)
    b.sphere((0, 0, 1.4), 0.38, "skin_light", segments=10, rings=6)
    b.cyl_base((0, -0.15, 0.85), 0.35, 0.55, "offwhite", segments=8, radius2=0.05)          # beard
    b.cyl_base((0, 0, 1.6), 0.42, 1.1, "bowl_red", segments=10, radius2=0.02)
    b.sphere((0, -0.36, 1.38), 0.1, "nose_pink", segments=6, rings=4)
    return [b.finalize("CatCafe_Neighbourhood_GardenGnome", mat)]


def nb_pool(mat):
    b = Builder()
    for i, sw in enumerate(("shirt_blue", "offwhite", "shirt_blue")):
        b.ring((0, 0, 0.35 + i * 0.6), 3.0, 0.7, 0.6, sw, segments=16)
    b.cyl_base((0, 0, 0.05), 2.4, 1.2, "fish_blue", segments=16, bevel=False)
    b.ico((0.9, -0.6, 1.5), 0.45, "pastel_butter", subdivisions=1)                         # a rubber duck
    b.box((1.3, -0.6, 1.6), (0.35, 0.2, 0.12), "fur_orange", bevel=False)
    return [b.finalize("CatCafe_Neighbourhood_KiddiePool", mat)]


def nb_trampoline(mat):
    b = Builder()
    for k in range(6):
        a = 2 * PI * k / 6
        b.box_base((3.0 * math.cos(a), 3.0 * math.sin(a), 0), (0.25, 0.25, 1.6), "metal", bevel=False)
    b.ring((0, 0, 1.7), 3.4, 0.9, 0.3, "shirt_blue", segments=16)
    b.cyl((0, 0, 1.65), 2.6, 0.1, "fur_black", segments=16, bevel=False)
    return [b.finalize("CatCafe_Neighbourhood_Trampoline", mat)]


def nb_slide(mat):
    b = Builder()
    for x in (-1.2, 1.2):
        for y in (0.8, 3.2):
            b.box_base((x, y, 0), (0.35, 0.35, 5.6), "pastel_butter")
    b.box_base((0, 2.0, 3.8), (2.8, 2.8, 0.35), "caramel_wood")
    b.box((0, 2.0, 5.7), (3.2, 3.2, 0.3), "shirt_red", rot=rx(0))                          # little roof
    b.pyramid((0, 2.0, 5.85), 3.6, 1.4, "shirt_red")
    for i in range(6):                                                                      # ladder at the back
        b.box((0, 3.9, 0.6 + i * 0.6), (1.6, 0.25, 0.18), "caramel_wood", bevel=False)
    for x in (-0.9, 0.9):
        b.box_base((x, 3.9, 0), (0.2, 0.2, 4.0), "caramel_wood", bevel=False)
    a = math.atan2(3.9, 5.0)
    L = math.hypot(5.0, 3.9)
    b.box((0, 0.6 - 2.5, 3.9 / 2 + 0.1), (1.8, L, 0.25), "sign_teal", rot=rx(math.degrees(a)))
    for x in (-0.95, 0.95):
        b.box((x, 0.6 - 2.5, 3.9 / 2 + 0.35), (0.15, L, 0.5), "sign_teal", rot=rx(math.degrees(a)))
    b.box_base((0, -4.9, 0), (1.8, 1.2, 0.25), "sign_teal")
    return [b.finalize("CatCafe_Neighbourhood_Slide", mat)]


def nb_swings(mat):
    b = Builder()
    for x in (-4.0, 4.0):
        for s in (-1, 1):
            b.box((x, s * 1.1, 3.0), (0.35, 0.35, 6.4), "shirt_red", rot=rx(s * 20))
    b.box((0, 0, 6.0), (8.6, 0.4, 0.4), "shirt_red")
    for x, seat in ((-1.8, "pastel_butter"), (1.8, "sign_teal")):
        for dx in (-0.6, 0.6):
            b.box((x + dx, 0, 3.8), (0.08, 0.08, 4.4), "metal", bevel=False)
        b.box((x, 0, 1.55), (1.6, 0.7, 0.18), seat)
    return [b.finalize("CatCafe_Neighbourhood_Swings", mat)]


def nb_sandbox(mat):
    b = Builder()
    for s in (-1, 1):
        b.box_base((0, s * 2.9, 0), (6.2, 0.4, 0.8), "caramel_wood")
        b.box_base((s * 2.9, 0, 0), (0.4, 6.2, 0.8), "caramel_wood")
    b.box_base((0, 0, 0), (5.4, 5.4, 0.55), "fur_sand", bevel=False)
    b.ico((0.8, 0.6, 0.55), 0.9, "fur_sand", subdivisions=1, scale=(1, 1, 0.5))            # sand castle heap
    b.cyl_base((0.8, 0.6, 0.85), 0.35, 0.6, "fur_sand", segments=8)
    b.cyl_base((-1.4, -1.0, 0.55), 0.35, 0.55, "shirt_red", segments=8, radius2=0.42)     # bucket
    b.box((-0.4, -1.6, 0.65), (0.25, 1.2, 0.1), "sign_teal", bevel=False, rot=rz(30))     # spade
    return [b.finalize("CatCafe_Neighbourhood_Sandbox", mat)]


def nb_oak(mat):
    b = Builder()
    b.cyl_base((0, 0, 0), 1.3, 9.0, "fur_brown", segments=10, radius2=0.9)
    b.box((2.6, 0, 7.6), (5.5, 1.0, 1.0), "fur_brown", rot=ry(-12))                         # swing branch
    for (x, y, z, r, sw) in ((0, 0, 12.0, 5.0, "leaf_green"), (3.8, 0.5, 10.5, 3.2, "leaf_green"),
                             (-3.4, -0.5, 10.8, 3.4, "leaf_dark"), (0.5, 2.6, 11.0, 3.0, "leaf_dark")):
        b.ico((x, y, z), r, sw, subdivisions=1)
    for s in (-1, 1):                                                                       # roots
        b.box_base((s * 1.4, 0.3, 0), (1.4, 0.8, 0.6), "fur_brown", rot=rz(s * 20))
    b.box((4.4, 0, 5.2), (0.12, 0.12, 4.4), "cardboard", bevel=False)                       # rope
    b.ring((4.4, 0, 2.6), 1.0, 0.45, 0.7, "fur_black", segments=12, rot=rx(90))            # tyre
    return [b.finalize("CatCafe_Neighbourhood_TyreSwingOak", mat)]


def nb_garage(mat):
    b = Builder()
    W, D, H = 12.0, 12.0, 8.0
    b.box_base((0, 0, 0), (W, D, H), "pastel_lilac")
    b.box_base((0, -D / 2 - 0.02, 0), (8.0, 0.4, 6.2), "fur_black", bevel=False)            # dark inside
    for i in range(6):                                                                      # door, half up
        b.box((0, -D / 2 - 0.3, 6.0 - i * 0.55), (8.0, 0.3, 0.5), "offwhite", bevel=False)
    b.box((0, -D / 2 - 0.25, 6.5), (8.8, 0.5, 0.5), "offwhite", bevel=False)
    gable(b, 0, 0, H, W, D, 3.5, "pastel_lilac", "dark_wood")
    b.box_base((0, -D / 2 - 3, 0), (8.4, 6.0, 0.15), "concrete", bevel=False)               # driveway
    return [b.finalize("CatCafe_Neighbourhood_Garage", mat)]


def nb_bbq(mat):
    b = Builder()
    for k in range(3):
        a = 2 * PI * k / 3 + 0.3
        b.box((0.6 * math.cos(a), 0.6 * math.sin(a), 1.2), (0.15, 0.15, 2.5), "fur_black", rot=(0.25, "X"))
    b.sphere((0, 0, 2.5), 1.1, "fur_black", segments=12, rings=6, scale=(1, 1, 0.75))
    b.box((0, 0, 2.55), (2.3, 2.3, 0.08), "metal", bevel=False)
    b.box((0, -0.9, 3.3), (0.6, 0.15, 0.15), "metal", bevel=False)
    for x in (-0.4, 0.3):
        b.box((x, 0.1, 2.75), (0.6, 0.3, 0.25), "bowl_red", bevel=False)                     # sausages
    return [b.finalize("CatCafe_Neighbourhood_BBQGrill", mat)]


def nb_van(mat):
    b = Builder()
    b.box_base((0, 0.8, 1.0), (6.4, 11.0, 6.8), "fur_rose")
    b.box_base((0, -6.0, 1.0), (6.2, 3.4, 4.2), "fur_rose")                                 # cab
    b.box((0, -7.75, 3.9), (5.4, 0.1, 1.8), "glass", bevel=False)                            # windscreen
    b.box_base((0, 0.8, 0.9), (6.5, 11.1, 1.0), "offwhite")                                  # stripe
    b.box((3.25, 1.2, 5.0), (0.15, 5.0, 2.8), "night_sky", bevel=False)                     # serving hatch
    b.box((3.7, 1.2, 3.55), (1.0, 5.4, 0.25), "offwhite", bevel=False)
    b.box((3.35, 1.2, 6.9), (0.3, 5.6, 0.5), "mint", bevel=False)                            # awning
    b.cyl((3.3, -2.6, 5.2), 0.9, 0.1, "offwhite", segments=12, rot=ry(90))                  # cone sign
    b.cyl((3.36, -2.6, 5.2), 0.6, 0.1, "blush", segments=12, rot=ry(90))
    for (x, y) in ((-3.1, -5.0), (3.1, -5.0), (-3.1, 4.0), (3.1, 4.0)):
        b.cyl((x, y, 1.0), 1.0, 0.6, "fur_black", segments=12, rot=ry(90))
    b.cyl_base((0, 2.0, 7.8), 0.3, 2.6, "treat_tan", segments=10, radius2=1.2)              # big cone on the roof
    b.cyl_base((0, 2.0, 10.0), 0.9, 0.4, "treat_tan", segments=10)
    b.ico((0, 2.0, 10.9), 1.2, "blush", subdivisions=1)
    b.ico((0, 2.0, 12.1), 0.35, "bowl_red", subdivisions=1)
    for i, sw in enumerate(("mint", "pastel_butter", "blush", "pastel_lilac")):
        b.cyl((3.27, 3.0 + i * 0.0 + (i - 1.5) * 1.1, 2.6), 0.35, 0.1, sw, segments=8, rot=ry(90))   # scoop dots
    return [b.finalize("CatCafe_Neighbourhood_IceCreamVan", mat)]


def nb_bins(mat):
    b = Builder()
    for x, sw in ((-1.2, "shirt_blue"), (1.2, "shirt_green")):
        b.box_base((x, 0, 0.3), (2.0, 2.2, 3.6), sw)
        b.box((x, -0.1, 4.0), (2.2, 2.5, 0.25), sw)
        b.box((x, 1.2, 3.6), (1.8, 0.25, 0.25), "fur_black", bevel=False)
        for dx in (-0.7, 0.7):
            b.cyl((x + dx, 1.0, 0.35), 0.35, 0.3, "fur_black", segments=8, rot=ry(90))
        b.box((x, -1.12, 2.2), (0.9, 0.05, 0.9), "offwhite", bevel=False)                    # recycle sign
    return [b.finalize("CatCafe_Neighbourhood_RecyclingBins", mat)]


def nb_shed(mat):
    b = Builder()
    b.box_base((0, 0, 0), (6.0, 5.0, 5.5), "caramel_wood")
    for x in (-2.4, -1.2, 0, 1.2, 2.4):
        b.box_base((x, -2.52, 0), (0.08, 0.08, 5.5), "dark_wood", bevel=False)              # board lines
    gable(b, 0, 0, 5.5, 6.0, 5.0, 2.2, "caramel_wood", "leaf_dark")
    b.box_base((0.6, -2.55, 0), (2.4, 0.15, 4.4), "dark_wood", bevel=False)                 # door, ajar
    b.box((0.6, -2.75, 2.4), (3.4, 0.2, 0.4), "cardboard", bevel=False, rot=ry(-20))        # jammed plank
    b.box((-1.9, -2.6, 3.4), (1.2, 0.1, 1.0), "glass", bevel=False)
    b.box_base((-2.2, -3.2, 0), (0.9, 0.9, 1.1), "terracotta")                              # flower pot
    flowers(b, -2.2, -3.2, 1.1, n=4, r=0.3, seed=2)
    return [b.finalize("CatCafe_Neighbourhood_GardenShed", mat)]


def nb_sign(mat):
    rb = RB()
    rb.box((0, 4.0, 0), (0.35, 8.0, 0.35), "metal")
    w = common.text_width("WHISKER LANE", 0.17)
    rb.box((0, 7.0, -0.05), (w + 1.0, 1.4, 0.2), "shirt_green")
    rb.text("WHISKER LANE", (w / 2, 6.58, -0.15), 0.17, 0.08, "offwhite", right=(-1, 0, 0), up=(0, 1, 0))
    rb.box((0, 8.2, -0.05), (0.5, 0.5, 0.5), "metal")
    return [rb.finalize("CatCafe_Neighbourhood_StreetSign", mat)]


def nb_lamp(mat):
    b = Builder()
    b.cyl_base((0, 0, 0), 0.4, 0.4, "fur_black", segments=8)
    b.cyl_base((0, 0, 0.4), 0.18, 8.6, "fur_black", segments=8)
    b.box((0, 0, 9.3), (1.1, 1.1, 1.2), "lamp_warm", bevel=False)
    b.pyramid((0, 0, 9.9), 1.5, 0.7, "fur_black")
    b.box((0, 0, 8.65), (1.3, 1.3, 0.15), "fur_black", bevel=False)
    return [b.finalize("CatCafe_Neighbourhood_LampPost", mat)]


def nb_bike(mat):
    b = Builder()
    for y in (-1.3, 1.3):
        b.ring((0, y, 1.0), 0.95, 0.18, 0.12, "fur_black", segments=14, rot=ry(90))
    b.box((0, -0.2, 1.4), (0.14, 2.2, 0.14), "shirt_red", rot=rx(-8), bevel=False)
    b.box((0, 0.45, 1.25), (0.14, 0.14, 1.4), "shirt_red", rot=rx(20), bevel=False)
    b.box((0, -1.0, 1.3), (0.14, 0.14, 1.2), "shirt_red", rot=rx(-15), bevel=False)
    b.box((0, 0.6, 2.05), (0.4, 0.8, 0.15), "fur_black", bevel=False)                         # seat
    b.box((0, -1.2, 2.0), (1.3, 0.12, 0.12), "metal", bevel=False)                            # handlebar
    b.box((0, -1.55, 1.7), (0.6, 0.5, 0.4), "cardboard", bevel=False)                         # basket
    return [b.finalize("CatCafe_Neighbourhood_Bicycle", mat)]


def nb_road(mat):
    b = Builder()
    b.box_base((0, 0, 0), (24.0, 24.0, 0.2), "concrete_dark", bevel=False)
    for s in (-1, 1):
        b.box_base((0, s * 11.4, 0.2), (24.0, 1.2, 0.35), "concrete", bevel=False)
    for i in range(4):
        b.box_base((-9 + i * 6, 0, 0.2), (3.0, 0.35, 0.02), "offwhite", bevel=False)
    return [b.finalize("CatCafe_Neighbourhood_LoopRoad", mat)]


def nb_board(mat):
    b = Builder()
    board(b, 8.0, 5.0, "cardboard", "caramel_wood", roof="shirt_red")
    return [b.finalize("CatCafe_Neighbourhood_IndexBoard", mat)]


NB = [("HouseFrontA", nb_house("A")), ("HouseFrontB", nb_house("B")), ("HouseFrontC", nb_house("C")),
      ("PicketFence", nb_fence), ("PicketFence gate", lambda m: nb_fence(m, True)), ("Mailbox", nb_mailbox),
      ("Hedge", nb_hedge), ("FlowerBed", nb_flowerbed), ("GardenGnome", nb_gnome), ("KiddiePool", nb_pool),
      ("Trampoline", nb_trampoline), ("Slide", nb_slide), ("Swings", nb_swings), ("Sandbox", nb_sandbox),
      ("TyreSwingOak", nb_oak), ("Garage", nb_garage), ("BBQGrill", nb_bbq), ("IceCreamVan", nb_van),
      ("RecyclingBins", nb_bins), ("GardenShed (trap)", nb_shed), ("StreetSign", nb_sign), ("LampPost", nb_lamp),
      ("Bicycle", nb_bike), ("LoopRoad tile", nb_road), ("IndexBoard (cork)", nb_board)]


# ------------------------------------------------------------------------------------------ woods --
def w_pine(mat, h=18.0, name="CatCafe_Woods_PineTall"):
    b = Builder()
    b.cyl_base((0, 0, 0), 0.7, h * 0.35, "fur_brown", segments=8, radius2=0.5)
    for i, (z, r) in enumerate(((0.22, 4.2), (0.42, 3.4), (0.6, 2.6), (0.76, 1.7))):
        b.cyl_base((0, 0, h * z), r, h * 0.3 if i < 3 else h * 0.26, "leaf_dark", segments=8, radius2=0.25, bevel=False)
    return [b.finalize(name, mat)]


def w_oak(mat):
    b = Builder()
    tree_round(b, 0, 0, h=12.0, r=4.4, leaf="leaf_green")
    return [b.finalize("CatCafe_Woods_OakRound", mat)]


def w_great_oak(mat):
    b = Builder()
    b.cyl_base((0, 0, 0), 5.0, 26.0, "fur_brown", segments=12, radius2=3.4)
    b.box_base((0, -4.6, 0), (4.2, 1.6, 6.5), "choco", bevel=False)                          # hollow doorway
    b.cyl((0, -4.6, 6.5), 2.1, 1.6, "choco", segments=12, rot=rx(90), bevel=False)
    b.box((2.6, -4.7, 13.0), (1.6, 0.6, 1.6), "lamp_warm", bevel=False)                       # a little window
    b.box((2.6, -4.85, 13.0), (1.9, 0.3, 0.2), "caramel_wood", bevel=False)
    for k in range(7):                                                                       # roots, nooks between
        a = 2 * PI * (k + 0.5) / 7 - PI / 2
        if abs(math.cos(a)) < 0.2 and math.sin(a) < 0:
            continue
        b.box((6.0 * math.cos(a), 6.0 * math.sin(a), 1.0), (5.0, 1.8, 2.4), "fur_brown", rot=(a, "Z"))
    for (x, y, z, r, sw) in ((0, 0, 30, 10, "leaf_green"), (8, 2, 26, 6.5, "leaf_dark"), (-8, -1, 27, 7, "leaf_green"),
                             (2, 7, 27, 6.5, "leaf_dark"), (-2, -7, 25, 6, "leaf_dark")):
        b.ico((x, y, z), r, sw, subdivisions=1)
    for (x, z) in ((-5.5, 18), (5.5, 20)):                                                   # big branches
        b.box((x, 0, z), (6, 1.6, 1.6), "fur_brown", rot=ry(25 if x > 0 else -25))
    for k in range(4):                                                                       # mushrooms at the foot
        a = -PI / 2 + 0.7 + k * 0.5
        b.cyl_base((5.4 * math.cos(a), 5.4 * math.sin(a), 0), 0.25, 0.6, "offwhite", segments=6)
        b.cyl_base((5.4 * math.cos(a), 5.4 * math.sin(a), 0.6), 0.6, 0.35, "bowl_red", segments=8, radius2=0.1)
    return [b.finalize("CatCafe_Woods_GreatOak", mat)]


def w_stump(mat):
    b = Builder()
    b.cyl_base((0, 0, 0), 1.6, 1.6, "fur_brown", segments=10, radius2=1.4)
    b.cyl_base((0, 0, 1.6), 1.35, 0.06, "treat_tan", segments=10, bevel=False)
    b.ring((0, 0, 1.62), 0.8, 0.12, 0.04, "kibble", segments=10, bevel=False)
    b.cyl_base((1.2, -1.0, 0), 0.15, 0.5, "offwhite", segments=6)
    b.cyl_base((1.2, -1.0, 0.5), 0.4, 0.25, "bowl_red", segments=8, radius2=0.1)
    return [b.finalize("CatCafe_Woods_Stump", mat)]


def _log(b, L, r, moss=True, hollow=False):
    b.cyl((0, 0, r), r, L, "fur_brown", segments=10, rot=ry(90))
    for x in (-L / 2 - 0.02, L / 2 + 0.02):
        b.cyl((x, 0, r), r * 0.86, 0.06, "treat_tan", segments=10, rot=ry(90), bevel=False)
    if hollow:
        b.cyl((-L / 2 - 0.06, 0, r), r * 0.68, 0.1, "choco", segments=10, rot=ry(90), bevel=False)
    if moss:
        b.ico((L * 0.15, 0, r * 1.85), r * 0.6, "leaf_green", subdivisions=1, scale=(1.6, 1.0, 0.35))
        b.ico((-L * 0.25, 0.2, r * 1.8), r * 0.45, "leaf_green", subdivisions=1, scale=(1.4, 1.0, 0.35))


def w_fallen_log(mat):
    b = Builder()
    _log(b, 8.0, 0.9)
    b.box((1.5, 0.9, 1.4), (0.3, 1.4, 0.3), "fur_brown", rot=rx(40))                           # broken branch
    return [b.finalize("CatCafe_Woods_FallenLog", mat)]


def w_hollow_log(mat):
    b = Builder()
    _log(b, 7.0, 1.5, hollow=True)
    b.ico((3.0, -1.6, 0.5), 0.8, "leaf_dark", subdivisions=1, scale=(1, 1, 0.6))
    return [b.finalize("CatCafe_Woods_HollowLog", mat)]


def w_bramble(mat):
    b = Builder()
    b.ico((0, 0, 1.4), 2.0, "leaf_dark", subdivisions=1, scale=(1.4, 1.0, 0.8))
    for k in range(14):                                                                      # thorny canes
        a = 2 * PI * k / 14
        b.box((1.8 * math.cos(a), 1.3 * math.sin(a), 1.2 + 0.5 * math.sin(3 * a)), (0.14, 2.4, 0.14), "rust",
              rot=Matrix.Rotation(a, 3, "Z") @ Matrix.Rotation(0.6, 3, "X"))
    for k in range(9):
        a = 2 * PI * k / 9 + 0.3
        b.ico((2.3 * math.cos(a), 1.5 * math.sin(a), 1.1 + 0.6 * math.cos(2 * a)), 0.2, "pastel_lilac" if k % 2 else "bowl_red",
              subdivisions=1)
    return [b.finalize("CatCafe_Woods_BrambleBush", mat)]


def w_fern(mat):
    b = Builder()
    for k in range(7):
        a = 2 * PI * k / 7
        b.box((0.9 * math.cos(a), 0.9 * math.sin(a), 0.7), (0.5, 2.0, 0.08), "leaf_green",
              rot=Matrix.Rotation(a - PI / 2, 3, "Z") @ Matrix.Rotation(-0.6, 3, "X"))
    return [b.finalize("CatCafe_Woods_Fern", mat)]


def _shroom(b, x, y, s, cap, dots="offwhite", stem="offwhite"):
    b.cyl_base((x, y, 0), 0.22 * s, 0.8 * s, stem, segments=8)
    b.cyl_base((x, y, 0.8 * s), 0.75 * s, 0.45 * s, cap, segments=10, radius2=0.2 * s)
    for k in range(3):
        a = 2 * PI * k / 3
        b.ico((x + 0.45 * s * math.cos(a), y + 0.45 * s * math.sin(a), 1.02 * s), 0.12 * s, dots, subdivisions=1)


def w_mushroom(mat):
    b = Builder()
    _shroom(b, 0, 0, 1.6, "bowl_red")
    _shroom(b, 1.0, -0.6, 0.9, "bowl_red")
    return [b.finalize("CatCafe_Woods_MushroomSmall", mat)]


def w_mushroom_glow(mat):
    b = Builder()
    _shroom(b, 0, 0, 2.2, "sign_teal", dots="sparkle", stem="fish_belly")
    _shroom(b, 1.2, 0.8, 1.2, "mint", dots="sparkle", stem="fish_belly")
    return [b.finalize("CatCafe_Woods_MushroomGlowing", mat)]


def w_mushroom_ring(mat):
    b = Builder()
    b.cyl_base((0, 0, 0), 5.0, 0.05, "leaf_dark", segments=16, bevel=False)
    for k in range(9):
        a = 2 * PI * k / 9
        _shroom(b, 4.2 * math.cos(a), 4.2 * math.sin(a), 0.9 + 0.3 * (k % 3) / 2,
                ("sign_teal", "mint", "pastel_lilac")[k % 3], dots="sparkle", stem="fish_belly")
    return [b.finalize("CatCafe_Woods_MushroomRing", mat)]


def w_rock(mat):
    b = Builder()
    b.ico((0, 0, 0.9), 1.6, "concrete", subdivisions=1, scale=(1.3, 1.0, 0.75))
    b.ico((1.4, 0.4, 0.5), 0.8, "concrete_dark", subdivisions=1)
    b.ico((-0.2, 0, 1.75), 1.2, "leaf_green", subdivisions=1, scale=(1.2, 0.9, 0.3))
    return [b.finalize("CatCafe_Woods_MossyRock", mat)]


def w_stream(mat):
    b = Builder()
    for i in range(6):
        x = -10 + i * 4
        y = 1.2 * math.sin(i * 0.9)
        b.box_base((x, y, 0), (4.6, 4.6, 0.12), "fur_brown", bevel=False, rot=rz(10 * math.cos(i)))
        b.box_base((x, y, 0.05), (4.4, 3.2, 0.15), "fish_blue", bevel=False, rot=rz(10 * math.cos(i)))
        b.ico((x + 1, y + 2.4, 0.2), 0.45, "concrete", subdivisions=1, scale=(1, 1, 0.5))
    return [b.finalize("CatCafe_Woods_Stream", mat)]


def w_stones(mat):
    b = Builder()
    for i in range(5):
        b.cyl_base((-4 + i * 2, 0.4 * (-1) ** i, 0), 0.75, 0.45, "concrete", segments=8, scale=(1.2, 1, 1))
    return [b.finalize("CatCafe_Woods_SteppingStones", mat)]


def w_bridge(mat):
    b = Builder()
    n = 11
    for i in range(n):
        t = (i - (n - 1) / 2) / ((n - 1) / 2)
        y = t * 6.0
        z = 1.6 * (1 - t * t)
        b.box((0, y, z + 0.3), (4.4, 1.1, 0.3), "caramel_wood", rot=rx(-math.degrees(math.atan(-3.2 * t / 6.0))))
    for sx in (-1, 1):
        for i in range(5):
            t = (i - 2) / 2
            b.box_base((sx * 2.1, t * 5.4, 1.6 * (1 - t * t) * 0.9), (0.3, 0.3, 1.8), "dark_wood")
        for i in range(4):
            t0, t1 = (i - 2) / 2, (i - 1) / 2
            y0, y1 = t0 * 5.4, t1 * 5.4
            z0, z1 = 1.6 * (1 - t0 * t0) * 0.9 + 1.7, 1.6 * (1 - t1 * t1) * 0.9 + 1.7
            b.box((sx * 2.1, (y0 + y1) / 2, (z0 + z1) / 2), (0.25, math.hypot(y1 - y0, z1 - z0) + 0.2, 0.25), "dark_wood",
                  rot=rx(math.degrees(math.atan2(z1 - z0, y1 - y0))))
    return [b.finalize("CatCafe_Woods_WoodBridge", mat)]


def w_tent(mat, col="shirt_green"):
    b = Builder()
    b.fan((0, 0, 0), (0, 4.0), [(-2.8, 0), (2.8, 0)], 6.0, col, rot=rx(90))
    b.fan((0, -3.05, 0), (0, 3.3), [(-1.3, 0), (1.3, 0)], 0.1, "choco", rot=rx(90))          # door
    b.box((0.8, -3.6, 1.4), (1.4, 0.1, 2.6), "pastel_butter", rot=rz(-25), bevel=False)     # flap tied back
    for sx in (-1, 1):
        b.box((sx * 3.6, -3.5, 0.4), (0.15, 0.15, 1.0), "caramel_wood", bevel=False)
    return [b.finalize("CatCafe_Woods_Tent", mat)]


def w_campfire(mat):
    b = Builder()
    for k in range(9):
        a = 2 * PI * k / 9
        b.ico((1.6 * math.cos(a), 1.6 * math.sin(a), 0.3), 0.45, "concrete", subdivisions=1, scale=(1, 1, 0.7))
    for k in range(4):
        a = PI * k / 4
        b.box((0, 0, 0.35), (2.2, 0.35, 0.35), "fur_brown", rot=Matrix.Rotation(a, 3, "Z") @ Matrix.Rotation(0.3, 3, "Y"))
    b.cyl_base((0, 0, 0.3), 0.8, 1.6, "fur_orange", segments=6, radius2=0.05, bevel=False)    # flames
    b.cyl_base((0.25, 0.1, 0.3), 0.45, 1.1, "pastel_butter", segments=6, radius2=0.02, bevel=False)
    b.cyl_base((-0.3, -0.2, 0.3), 0.4, 1.0, "fur_ginger", segments=6, radius2=0.02, bevel=False)
    return [b.finalize("CatCafe_Woods_Campfire", mat)]


def w_log_bench(mat):
    b = Builder()
    for x in (-1.6, 1.6):
        b.cyl_base((x, 0, 0), 0.6, 1.2, "fur_brown", segments=8)
    b.cyl((0, 0, 1.55), 0.55, 5.0, "fur_brown", segments=8, rot=ry(90), scale=(1, 1, 1))
    b.box((0, 0, 2.0), (5.0, 1.0, 0.12), "treat_tan", bevel=False)                           # flat sawn top
    return [b.finalize("CatCafe_Woods_LogBench", mat)]


def w_treehouse(mat):
    b = Builder()
    tree_round(b, 0, 0, h=20.0, r=5.0, leaf="leaf_green")
    b.box((0, 0, 9.0), (8.0, 8.0, 0.5), "caramel_wood")
    b.box_base((0, 0.5, 9.25), (5.5, 5.0, 4.0), "treat_tan")
    gable(b, 0, 0.5, 13.25, 5.5, 5.0, 2.2, "treat_tan", "bowl_red")
    b.box_base((0, -2.05, 9.25), (1.6, 0.1, 2.6), "choco", bevel=False)
    b.box((1.8, -2.05, 11.4), (1.0, 0.1, 1.0), "lamp_warm", bevel=False)
    for x in (-3.8, 3.8):
        for y in (-3.8, 3.8):
            b.box_base((x, y, 0), (0.4, 0.4, 9.0), "dark_wood")
    for i in range(12):                                                                      # rope ladder
        b.box((-1.5, -4.3, 0.6 + i * 0.7), (1.4, 0.15, 0.15), "caramel_wood", bevel=False)
    for x in (-2.2, -0.8):
        b.box((x, -4.3, 4.6), (0.08, 0.08, 9.0), "cardboard", bevel=False)
    for i in range(9):                                                                       # railing
        b.box_base((-3.8 + i * 0.95, -3.8, 9.25), (0.2, 0.2, 1.6), "caramel_wood", bevel=False)
    return [b.finalize("CatCafe_Woods_Treehouse", mat)]


def w_tower(mat):
    b = Builder()
    for x in (-2.2, 2.2):
        for y in (-2.2, 2.2):
            b.box((x * 0.85, y * 0.85, 7.0), (0.5, 0.5, 14.2), "dark_wood", rot=Matrix.Rotation(-0.06 * y / 2.2, 3, "X")
                  @ Matrix.Rotation(0.06 * x / 2.2, 3, "Y"))
    for z in (4.5, 9.0):
        for s in (-1, 1):
            b.box((0, s * 2.0, z), (4.4, 0.25, 0.25), "dark_wood", bevel=False)
            b.box((s * 2.0, 0, z), (0.25, 4.4, 0.25), "dark_wood", bevel=False)
    b.box((0, 0, 14.0), (6.0, 6.0, 0.5), "caramel_wood")
    for s in (-1, 1):
        b.box((0, s * 2.9, 15.0), (6.0, 0.2, 1.4), "caramel_wood", bevel=False)
        b.box((s * 2.9, 0, 15.0), (0.2, 6.0, 1.4), "caramel_wood", bevel=False)
    for x in (-2.8, 2.8):
        for y in (-2.8, 2.8):
            b.box_base((x, y, 14.25), (0.3, 0.3, 4.0), "dark_wood")
    b.pyramid((0, 0, 18.2), 8.0, 3.0, "shirt_green")
    for i in range(18):
        b.box((0, -3.3, 0.5 + i * 0.75), (1.4, 0.2, 0.15), "caramel_wood", bevel=False)
    b.box((0.75, -3.3, 7.0), (0.15, 0.15, 14.0), "caramel_wood", bevel=False)
    b.box((-0.75, -3.3, 7.0), (0.15, 0.15, 14.0), "caramel_wood", bevel=False)
    return [b.finalize("CatCafe_Woods_LookoutTower", mat)]


def w_berry(mat):
    b = Builder()
    b.ico((0, 0, 1.3), 1.6, "leaf_green", subdivisions=1, scale=(1.3, 1.1, 0.85))
    for k in range(12):
        a = 2 * PI * k / 12
        b.ico((1.9 * math.cos(a), 1.6 * math.sin(a), 1.2 + 0.5 * math.sin(2 * a)), 0.22, "aurora_violet" if k % 3 else "bowl_red",
              subdivisions=1)
    return [b.finalize("CatCafe_Woods_BerryBush", mat)]


def w_leaves(mat):
    b = Builder()
    for k, sw in enumerate(("fur_orange", "fur_ginger", "pastel_butter", "fur_orange_dark", "terracotta")):
        a = 2 * PI * k / 5
        b.ico((0.7 * math.cos(a), 0.7 * math.sin(a), 0.5), 1.1, sw, subdivisions=1, scale=(1.2, 1.0, 0.5))
    b.ico((0, 0, 1.0), 1.0, "fur_orange", subdivisions=1, scale=(1.1, 1.0, 0.6))
    return [b.finalize("CatCafe_Woods_LeafPile", mat)]


def w_signpost(mat):
    rb = RB()
    rb.box((0, 3.5, 0), (0.4, 7.0, 0.4), "dark_wood")
    for i, (txt, ang) in enumerate((("CAMP", 15), ("OAK", -20), ("POND", 160))):
        y = 6.2 - i * 1.3
        w = common.text_width(txt, 0.16) + 1.0
        rot = Matrix.Rotation(math.radians(ang), 3, "Y")
        c = rot @ Vector((w / 2 - 0.2, 0, -0.25))
        rb.box((c.x, y, c.z), (w, 0.9, 0.2), "caramel_wood", rot=rot)
    return [rb.finalize("CatCafe_Woods_Signpost", mat)]


def w_lantern(mat):
    b = Builder()
    b.box_base((0, 0, 0), (0.35, 0.35, 6.0), "dark_wood")
    b.box((0.8, 0, 5.9), (1.8, 0.25, 0.25), "dark_wood", bevel=False)
    b.box((1.5, 0, 5.4), (0.05, 0.05, 0.8), "metal", bevel=False)
    b.box((1.5, 0, 4.7), (0.7, 0.7, 0.9), "lamp_warm", bevel=False)
    b.pyramid((1.5, 0, 5.15), 0.95, 0.4, "fur_black")
    b.box((1.5, 0, 4.2), (0.85, 0.85, 0.12), "fur_black", bevel=False)
    return [b.finalize("CatCafe_Woods_Lantern", mat)]


def w_waterfall(mat):
    b = Builder()
    for k in range(12):                                                                      # rock rim of the pond
        a = 2 * PI * k / 12
        b.ico((5.0 * math.cos(a), 4.0 * math.sin(a) - 1, 0.4), 0.9, "concrete", subdivisions=1, scale=(1.2, 1, 0.6))
    b.cyl_base((0, -1, 0.05), 4.6, 0.3, "fish_blue", segments=16, scale=(1, 0.8, 1), bevel=False)
    for (x, y, z, r) in ((-3, 4, 3.0, 3.0), (3, 4, 3.5, 3.2), (0, 5, 5.5, 3.4), (-5, 3, 1.6, 2.0), (5, 3, 2.0, 2.2)):
        b.ico((x, y, z), r, "concrete", subdivisions=1)
    b.ico((-2, 4.5, 6.0), 2.0, "leaf_green", subdivisions=1, scale=(1.4, 1, 0.5))
    b.box((0, 2.2, 3.4), (2.2, 0.4, 6.6), "fish_blue", bevel=False)                          # the falling water
    b.box((0, 1.6, 0.45), (3.0, 1.4, 0.1), "fish_belly", bevel=False)                        # foam
    for (x, y) in ((-2.5, -2.5), (2.0, -3.0)):
        b.cyl_base((x, y, 0.36), 0.6, 0.05, "leaf_green", segments=8, bevel=False)          # lily pads
    b.cyl_base((-2.3, -2.5, 0.41), 0.15, 0.15, "blush", segments=6, bevel=False)
    return [b.finalize("CatCafe_Woods_WaterfallPond", mat)]


def w_board(mat):
    b = Builder()
    board(b, 8.0, 5.0, "treat_tan", "fur_brown", posts="fur_brown", roof="leaf_dark")
    b.ico((-4.6, -0.3, 8.2), 0.6, "leaf_green", subdivisions=1, scale=(1.4, 1, 0.6))           # moss on the roof
    return [b.finalize("CatCafe_Woods_IndexBoard", mat)]


WOODS = [("PineTall", w_pine), ("OakRound", w_oak), ("GreatOak (hub)", w_great_oak), ("Stump", w_stump),
         ("FallenLog", w_fallen_log), ("HollowLog (trap)", w_hollow_log), ("BrambleBush (trap)", w_bramble),
         ("Fern", w_fern), ("MushroomSmall", w_mushroom), ("MushroomGlowing", w_mushroom_glow),
         ("MushroomRing", w_mushroom_ring), ("MossyRock", w_rock), ("Stream", w_stream),
         ("SteppingStones", w_stones), ("WoodBridge", w_bridge), ("Tent", w_tent), ("Campfire", w_campfire),
         ("LogBench", w_log_bench), ("Treehouse", w_treehouse), ("LookoutTower", w_tower), ("BerryBush", w_berry),
         ("LeafPile", w_leaves), ("Signpost", w_signpost), ("Lantern", w_lantern), ("WaterfallPond", w_waterfall),
         ("IndexBoard (wood)", w_board)]


def woods_vignette(mat):
    objs = []
    g = Builder()
    g.cyl_base((0, 0, -0.3), 70, 0.3, "leaf_green", segments=24, bevel=False)
    g.cyl_base((0, 0, 0), 17, 0.08, "fur_sand", segments=20, bevel=False)                    # the clearing
    for i in range(9):                                                                       # the dirt path in
        t = i / 8
        g.box_base((6 * math.sin(t * 3), -17 - t * 40, 0), (6.0, 6.0, 0.06), "kibble", bevel=False, rot=rz(20 * math.cos(t * 3)))
    for i in range(16):                                                                      # the stream across it
        x = -60 + i * 8
        dz = 0.006 * (i % 2)                    # neighbours never share a top face: coplanar overlaps render black
        g.box_base((x, -36 + 4 * math.sin(i * 0.7), 0.02 + dz), (8.6, 7.0, 0.1), "fur_brown", bevel=False, rot=rz(14 * math.cos(i * 0.7)))
        g.box_base((x, -36 + 4 * math.sin(i * 0.7), 0.05 + dz), (8.4, 5.0, 0.12), "fish_blue", bevel=False, rot=rz(14 * math.cos(i * 0.7)))
        if i:                                                                                # round joints, a bit lower
            jx, jy = x - 4, -36 + 2 * (math.sin(i * 0.7) + math.sin((i - 1) * 0.7))
            g.cyl_base((jx, jy, 0.02), 3.5, 0.09, "fur_brown", segments=12, bevel=False)
            g.cyl_base((jx, jy, 0.05), 2.5, 0.11, "fish_blue", segments=12, bevel=False)
    objs.append(g.finalize("_w_ground", mat))
    objs += place(w_great_oak(mat), 0, 6, 0)
    objs += place(w_bridge(mat), 4.5, -36.5, 5)
    objs += place(w_stones(mat), -28, -36, 80)
    objs += place(w_campfire(mat), -20, -6, 0)
    objs += place(w_tent(mat), -28, 4, 50)
    objs += place(w_tent(mat, "fur_orange"), -31, -15, -25)
    objs += place(w_log_bench(mat), -15, -12, 60)
    objs += place(w_log_bench(mat), -24, 1, -30)
    objs += place(w_mushroom_ring(mat), 18, -10, 0)
    objs += place(w_treehouse(mat), 30, 16, -30)
    objs += place(w_tower(mat), -38, 28, 20)
    objs += place(w_waterfall(mat), 34, -22, -60)
    objs += place(w_hollow_log(mat), 14, 22, 30)
    objs += place(w_bramble(mat), -14, 22, 0)
    objs += place(w_board(mat), -8, -48, 15)
    objs += place(w_signpost(mat), 7, -24, -20)
    objs += place(w_lantern(mat), -6, -18, 0)
    objs += place(w_lantern(mat), 9, -14, 180)
    for (x, y, f) in ((-10, -26, w_fern), (12, -28, w_fern), (-17, 14, w_berry), (20, 4, w_rock), (-6, 18, w_stump),
                      (12, -3, w_leaves), (-12, 8, w_mushroom), (24, -32, w_rock), (-20, -28, w_fallen_log)):
        objs += place(f(mat), x, y, (x * 7) % 90)
    for k in range(18):                                                                      # a ring of pines
        a = 2 * PI * k / 18 + 0.2
        r = 48 + 6 * ((k * 5) % 3)
        x, y = r * math.cos(a), r * math.sin(a)
        if y < -30 and abs(x) < 20:
            continue
        objs += place(w_pine(mat, h=16 + 4 * (k % 3)), x, y)
    for (x, y) in ((40, 0), (-44, -10), (26, 36), (-22, 40)):
        objs += place(w_oak(mat), x, y, 30)
    objs += cats_for(mat, [("Brownie", "walk", -4, -9, 20), ("Ginger", "sit", 5, -4, -10), ("Smoke", "sit", -19, -11.2, 60),
                           ("Bengal", "walk", 15, 18, 200), ("Cream", "sit", 18, -10, 0), ("Tortie", "walk", 6, -30, 40)])
    return objs


# ------------------------------------------------------------------------------------------ sewer --
def _arch(b, w, h, depth, y, sw="brick", n=9, thick=1.0):
    """A round arch of n blocks over an opening w wide whose sides are h tall, `depth` deep (along y)."""
    r = w / 2 + thick / 2
    for k in range(n):
        a = PI * (k + 0.5) / n
        L = 2 * r * math.sin(PI / n / 2) * 2 * 1.05
        b.box((r * math.cos(a), y, h + r * math.sin(a)), (L, depth, thick), sw if k != n // 2 else "concrete",
              rot=ry(-math.degrees(a) + 90))


def s_tunnel(mat):
    b = Builder()
    L, W = 16.0, 18.0
    b.box_base((0, 0, -1.2), (W, L, 0.4), "concrete_dark", bevel=False)                     # canal bed
    b.box_base((0, 0, -1.0), (6.0, L, 0.6), "sign_teal", bevel=False)                       # glowing water
    for sx in (-1, 1):
        b.box_base((sx * 6.0, 0, -1.2), (6.0, L, 1.2), "concrete")                          # walkways
        b.box((sx * 3.1, 0, 0.0), (0.3, L, 0.25), "rarity_legend", bevel=False)             # yellow edge line
        b.box_base((sx * (W / 2 + 0.5), 0, -1.2), (1.0, L, 7.0), "brick")                   # walls
        for y in (-5.0, 0.0, 5.0):
            b.box((sx * (W / 2 - 0.05), y, 2.5), (0.2, 4.0, 0.3), "concrete_dark", bevel=False)   # mortar bands
    for y in (-L / 2 + 0.6, L / 2 - 0.6):
        _arch(b, W, 5.8, 1.2, y)
    b.cyl((-W / 2 + 0.8, 0, 4.5), 0.7, L, "dumpster_green", segments=10, rot=rx(90))         # a pipe along the wall
    return [b.finalize("CatCafe_Sewer_TunnelStraight", mat)]


def s_arch(mat):
    b = Builder()
    for sx in (-1, 1):
        b.box_base((sx * 5.5, 0, 0), (2.0, 1.6, 7.0), "brick")
    _arch(b, 9.0, 7.0, 1.6, 0)
    b.box((0, -0.9, 12.3), (2.2, 0.2, 1.0), "sign_teal", bevel=False)                        # a little sign
    b.box((4.3, -1.2, 5.6), (0.6, 0.6, 0.9), "lamp_warm", bevel=False)
    b.box((4.6, -0.9, 5.6), (0.6, 0.4, 0.2), "fur_black", bevel=False)
    return [b.finalize("CatCafe_Sewer_TunnelArch", mat)]


def s_canal(mat):
    b = Builder()
    b.box_base((0, 0, 0), (8.0, 16.0, 0.4), "concrete_dark", bevel=False)
    b.box_base((0, 0, 0.2), (7.0, 16.0, 0.4), "sign_teal", bevel=False)
    for i in range(5):
        b.box((-2 + i, -6 + i * 3, 0.62), (1.4, 0.4, 0.04), "mint", bevel=False, rot=rz(20))   # glints
    b.cyl_base((1.5, 2.0, 0.6), 0.9, 0.5, "cardboard", segments=4, bevel=False)              # a floating crate
    return [b.finalize("CatCafe_Sewer_CanalWater", mat)]


def s_catwalk(mat):
    b = Builder()
    b.box((0, 0, 3.0), (3.0, 12.0, 0.2), "metal", bevel=False)
    for i in range(13):
        b.box((0, -5.8 + i * 0.97, 3.12), (2.9, 0.08, 0.05), "concrete_dark", bevel=False)  # grating
    for sx in (-1, 1):
        for y in (-5.6, 0, 5.6):
            b.box_base((sx * 1.4, y, 0), (0.25, 0.25, 4.6), "rust" if y == 0 else "metal", bevel=False)
        b.box((sx * 1.4, 0, 4.6), (0.15, 12.0, 0.15), "rarity_legend", bevel=False)
        b.box((sx * 1.4, 0, 3.8), (0.1, 12.0, 0.1), "metal", bevel=False)
    return [b.finalize("CatCafe_Sewer_Catwalk", mat)]


def s_ladder(mat):
    b = Builder()
    for x in (-0.8, 0.8):
        b.box_base((x, 0, 0), (0.2, 0.2, 10.0), "metal", bevel=False)
        b.box((x, 0.6, 10.2), (0.2, 1.4, 0.2), "metal", bevel=False)
    for i in range(13):
        b.box((0, 0, 0.6 + i * 0.75), (1.6, 0.15, 0.12), "rust" if i % 4 == 3 else "metal", bevel=False)
    return [b.finalize("CatCafe_Sewer_Ladder", mat)]


def s_pipe(mat):
    b = Builder()
    b.cyl((0, 0, 2.2), 1.8, 12.0, "dumpster_green", segments=12, rot=ry(90))
    for x in (-5.8, 0, 5.8):
        b.cyl((x, 0, 2.2), 2.05, 0.4, "metal", segments=12, rot=ry(90))
        for k in range(6):
            a = 2 * PI * k / 6
            b.box((x, 2.0 * math.cos(a), 2.2 + 2.0 * math.sin(a)), (0.5, 0.2, 0.2), "rust", bevel=False)
    for x in (-4, 4):
        b.box_base((x, 0, 0), (1.0, 3.0, 0.5), "concrete_dark")
    return [b.finalize("CatCafe_Sewer_PipeLarge", mat)]


def s_elbow(mat):
    b = Builder()
    b.cyl((0, 0, 1.5), 1.2, 5.0, "dumpster_green", segments=10, rot=ry(90), bevel=False)
    b.box((2.9, 0, 2.6), (2.0, 2.4, 3.4), "dumpster_green")
    b.cyl_base((2.9, 0, 2.6), 1.2, 6.0, "dumpster_green", segments=10)
    for (x, z, rot) in ((-2.5, 1.5, ry(90)), (2.9, 8.4, None)):
        b.cyl((x, 0, z), 1.45, 0.35, "metal", segments=10, rot=rot)
    return [b.finalize("CatCafe_Sewer_PipeElbow", mat)]


def s_outlet(mat):
    b = Builder()
    b.box_base((0, 1.5, 0), (10.0, 2.0, 12.0), "brick")
    b.cyl((0, -0.3, 8.0), 2.2, 2.2, "metal", segments=12, rot=rx(90))
    b.cyl((0, -1.45, 8.0), 1.7, 0.2, "choco", segments=12, rot=rx(90), bevel=False)
    b.box((0, -2.0, 4.6), (2.6, 0.5, 7.0), "fish_blue", bevel=False)                        # the waterfall
    b.box((0, -1.8, 7.0), (3.0, 1.0, 0.6), "fish_belly", bevel=False)
    b.cyl_base((0, -4.5, 0), 4.2, 0.6, "concrete", segments=14)
    b.cyl_base((0, -4.5, 0.1), 3.7, 0.6, "sign_teal", segments=14, bevel=False)
    b.ico((0, -2.8, 0.75), 1.0, "fish_belly", subdivisions=1, scale=(1.5, 1, 0.3))         # splash
    for (x, z) in ((-3.6, 10.5), (3.8, 3.0)):
        b.ico((x, -0.4, z), 0.5, "mint", subdivisions=1, scale=(1, 0.5, 1))                    # glow moss
    return [b.finalize("CatCafe_Sewer_PipeOutlet", mat)]


def s_valve(mat):
    b = Builder()
    b.box_base((0, 0.5, 0), (5.0, 1.0, 6.0), "brick")
    b.cyl((0, -0.6, 3.0), 0.6, 2.2, "metal", segments=10, rot=rx(90))
    b.ring((0, -1.8, 3.0), 1.6, 0.3, 0.3, "bowl_red", segments=14, rot=rx(90))
    for k in range(4):
        b.box((0, -1.8, 3.0), (3.0, 0.2, 0.2), "bowl_red", bevel=False, rot=ry(45 * k))
    b.cyl((0, -1.9, 3.0), 0.35, 0.4, "rarity_legend", segments=8, rot=rx(90))
    for (x, z, sw) in ((-1.8, 5.2, "pastel_butter"), (1.6, 5.4, "mint")):                    # little dials
        b.cyl((x, -0.1, z), 0.4, 0.2, "offwhite", segments=10, rot=rx(90))
        b.box((x, -0.22, z + 0.1), (0.06, 0.05, 0.3), "fur_black", bevel=False)
    return [b.finalize("CatCafe_Sewer_ValveWheel", mat)]


def s_grate(mat):
    b = Builder()
    b.box_base((0, 0, -0.1), (5.0, 5.0, 0.3), "concrete")
    b.box_base((0, 0, -0.05), (4.0, 4.0, 0.2), "fur_black", bevel=False)                    # the dark under it
    for i in range(7):
        b.box((-1.8 + i * 0.6, 0, 0.18), (0.2, 4.0, 0.15), "metal", bevel=False)
    b.box((0, 0, 0.22), (4.2, 0.25, 0.12), "metal", bevel=False)
    b.box((2.3, 0, 0.35), (0.3, 1.2, 0.3), "rust", bevel=False)                               # lift handle
    return [b.finalize("CatCafe_Sewer_Grate", mat)]


def s_drain(mat):
    b = Builder()
    b.box_base((0, 1.0, 0), (6.0, 2.0, 6.0), "brick")
    b.cyl((1.0, -0.4, 1.2), 0.9, 2.8, "metal", segments=10, rot=rx(90))
    b.cyl((1.0, -1.8, 1.2), 1.1, 0.3, "rust", segments=10, rot=rx(90))
    b.cyl((1.0, -1.95, 1.2), 0.65, 0.1, "fur_black", segments=10, rot=rx(90), bevel=False)
    b.box((1.0, -1.6, 0.05), (1.4, 1.2, 0.08), "puddle", bevel=False)
    b.ico((-1.6, -0.4, 4.5), 0.5, "mint", subdivisions=1, scale=(1, 0.5, 1))
    return [b.finalize("CatCafe_Sewer_DrainPipe", mat)]


def s_cart(mat):
    b = Builder()
    for y in (-0.8, 0.8):
        b.box_base((0, y, 0), (8.0, 0.25, 0.3), "metal", bevel=False)
    for i in range(6):
        b.box_base((-3.3 + i * 1.3, 0, 0), (0.6, 2.4, 0.15), "dark_wood", bevel=False)
    b.box_base((0, 0, 0.9), (3.6, 2.4, 2.0), "rust")
    b.box_base((0, 0, 2.6), (3.2, 2.0, 0.4), "fur_black", bevel=False)
    for (x, y) in ((-1.2, -0.8), (1.2, -0.8), (-1.2, 0.8), (1.2, 0.8)):
        b.cyl((x, y, 0.75), 0.55, 0.3, "concrete_dark", segments=10, rot=rx(90))
    b.ico((-0.6, 0.2, 3.1), 0.6, "shirt_red", subdivisions=1)                                 # a lost ball
    b.box((0.7, -0.2, 3.1), (0.8, 0.8, 0.8), "pastel_butter", rot=rz(20))                     # a toy block
    b.box((0, -1.25, 1.9), (1.4, 0.05, 0.5), "offwhite", bevel=False)
    return [b.finalize("CatCafe_Sewer_MaintenanceCart", mat)]


def s_rails(mat):
    b = Builder()
    for y in (-0.8, 0.8):
        b.box_base((0, y, 0.15), (16.0, 0.25, 0.3), "metal", bevel=False)
    for i in range(12):
        b.box_base((-7.3 + i * 1.33, 0, 0), (0.6, 2.4, 0.15), "dark_wood", bevel=False)
    b.box_base((7.4, 0, 0), (0.6, 2.6, 1.2), "rust")                                          # buffer stop
    return [b.finalize("CatCafe_Sewer_Rails", mat)]


def s_toys(mat):
    b = Builder()
    b.ico((0, 0, 1.0), 1.4, "cardboard", subdivisions=1, scale=(1.4, 1.2, 0.7))
    b.sphere((-1.0, -0.6, 1.6), 0.7, "shirt_red", segments=10, rings=6)
    b.box((-1.0, -1.26, 1.6), (1.0, 0.05, 0.25), "offwhite", bevel=False)
    b.sphere((0.9, -0.3, 1.9), 0.6, "fur_brown", segments=8, rings=6)                          # teddy
    b.sphere((0.9, -0.3, 2.6), 0.45, "fur_brown", segments=8, rings=6)
    for x in (0.6, 1.2):
        b.sphere((x, -0.3, 3.0), 0.16, "fur_brown", segments=6, rings=4)
    b.box((0.2, 0.8, 2.0), (0.7, 0.7, 0.7), "sign_teal", rot=rz(20))
    b.box((-0.3, 0.9, 2.5), (0.6, 0.6, 0.6), "pastel_butter", rot=rz(-15))
    b.ico((1.8, 0.8, 0.6), 0.45, "pastel_butter", subdivisions=1)                             # duck
    b.box((2.2, 0.8, 0.65), (0.3, 0.15, 0.1), "fur_orange", bevel=False)
    b.box((-2.2, 0.0, 0.5), (1.4, 0.7, 0.5), "shirt_blue")                                    # toy car
    for x in (-2.6, -1.8):
        b.cyl((x, -0.36, 0.25), 0.25, 0.1, "fur_black", segments=8, rot=rx(90))
    return [b.finalize("CatCafe_Sewer_LostToyPile", mat)]


def s_throne(mat):
    b = Builder()
    b.box_base((0, 0, 0), (6.0, 5.0, 1.6), "cardboard")                                      # crate platform
    for x in (-1.5, 1.5):
        b.box((x, -2.52, 0.8), (2.8, 0.05, 1.4), "dark_wood", bevel=False)
    for i in range(2):
        b.box_base((0, -3.0 - i * 0.7, 0), (2.4, 0.7, 1.2 - i * 0.6), "cardboard")          # steps
    b.box_base((0, 0.6, 1.6), (3.0, 2.4, 1.2), "metal")                                      # tin-can seat
    b.box_base((0, 1.6, 1.6), (3.0, 0.6, 4.2), "metal")                                      # back
    for k in range(5):                                                                        # bottle cap crest
        a = PI * (k + 0.5) / 5
        b.cyl((1.4 * math.cos(a), 1.5, 5.8 + 1.0 * math.sin(a)), 0.45, 0.15, ("bowl_red", "rarity_legend", "shirt_blue",
              "mint", "neon_pink")[k], segments=10, rot=rx(90))
    for sx in (-1, 1):
        b.cyl_base((sx * 1.7, 0.6, 1.6), 0.45, 1.6, "rust", segments=8)                      # can armrests
        b.cyl((sx * 1.7, 0.6, 3.25), 0.5, 0.1, "rarity_legend", segments=10)
    b.box((0, 0.4, 2.85), (2.4, 1.8, 0.1), "shirt_red", bevel=False)                         # a cushion
    return [b.finalize("CatCafe_Sewer_BottlecapThrone", mat)]


def s_glow(mat):
    b = Builder()
    for (x, y, s_, cap) in ((0, 0, 1.4, "mint"), (0.9, 0.5, 0.9, "sign_teal"), (-0.8, 0.3, 1.0, "aurora_violet"),
                            (0.3, -0.7, 0.7, "mint")):
        _shroom(b, x, y, s_, cap, dots="sparkle", stem="fish_belly")
    return [b.finalize("CatCafe_Sewer_GlowMushrooms", mat)]


def s_lantern(mat):
    b = Builder()
    b.box_base((0, 0.3, 0), (2.0, 0.6, 2.0), "brick")
    b.box((0, -0.3, 1.3), (0.2, 0.9, 0.2), "fur_black", bevel=False)
    b.box((0, -0.8, 0.95), (0.7, 0.7, 0.9), "lamp_warm", bevel=False)
    b.pyramid((0, -0.8, 1.4), 0.95, 0.4, "fur_black")
    b.box((0, -0.8, 0.45), (0.85, 0.85, 0.12), "fur_black", bevel=False)
    return [b.finalize("CatCafe_Sewer_WallLantern", mat)]


def s_graffiti(mat):
    b = Builder()
    b.box_base((0, 0.5, 0), (8.0, 1.0, 6.0), "brick")
    for i in range(4):
        b.box((0, -0.02, 1.0 + i * 1.4), (8.0, 0.05, 0.1), "concrete_dark", bevel=False)
    b.cyl((0, -0.05, 2.8), 1.2, 0.1, "neon_pink", segments=12, rot=rx(90), scale=(1.1, 0.85, 1), bevel=False)
    for (x, z) in ((-1.2, 4.0), (-0.4, 4.6), (0.4, 4.6), (1.2, 4.0)):
        b.cyl((x, -0.05, z), 0.45, 0.1, "neon_pink", segments=10, rot=rx(90), bevel=False)
    for (x, z) in ((-2.8, 1.2), (2.9, 4.8)):
        b.cyl((x, -0.05, z), 0.35, 0.1, "mint", segments=10, rot=rx(90), bevel=False)
    return [b.finalize("CatCafe_Sewer_PawGraffiti", mat)]


def s_puddle(mat):
    b = Builder()
    b.cyl_base((0, 0, 0), 1.6, 0.04, "puddle", segments=12, scale=(1.3, 1, 1), bevel=False)
    b.ring((0.4, 0.2, 0.06), 0.6, 0.08, 0.02, "fish_belly", segments=12, bevel=False)
    b.sphere((0.4, 0.2, 1.4), 0.12, "fish_blue", segments=6, rings=4, scale=(1, 1, 1.5))     # a drip on its way
    return [b.finalize("CatCafe_Sewer_DripPuddle", mat)]


def s_shaft(mat):
    b = Builder()
    for s_ in (-1, 1):
        b.box_base((s_ * 3.2, 0, 0), (0.8, 7.2, 22.0), "brick")
        b.box_base((0, s_ * 3.2, 0), (7.2, 0.8, 22.0), "brick") if s_ > 0 else None
    b.cyl((0, 0, 22.2), 2.6, 0.4, "concrete_dark", segments=14, bevel=False)                 # the manhole ring
    b.cyl((0, 0, 11.0), 2.0, 22.0, "sparkle", segments=10, bevel=False, radius2=2.4)       # daylight beam
    for i in range(26):
        b.box((0, 2.5, 0.7 + i * 0.8), (1.6, 0.15, 0.12), "metal", bevel=False)
    for x in (-0.8, 0.8):
        b.box_base((x, 2.5, 0), (0.2, 0.2, 21.5), "metal", bevel=False)
    b.cyl_base((0, 0, 0), 2.6, 0.05, "pastel_butter", segments=14, bevel=False)              # the sunny spot
    return [b.finalize("CatCafe_Sewer_DaylightShaft", mat)]


def s_board(mat):
    b = Builder()
    board(b, 8.0, 5.0, "metal", "rust", posts="concrete_dark", roof="dumpster_green")
    for (x, z) in ((-4.1, 2.2), (4.1, 2.2), (-4.1, 7.2), (4.1, 7.2)):
        b.cyl((x, -0.2, z), 0.15, 0.1, "rarity_legend", segments=6, rot=rx(90))               # rivets
    return [b.finalize("CatCafe_Sewer_IndexBoard", mat)]


SEWER = [("TunnelStraight", s_tunnel), ("TunnelArch", s_arch), ("CanalWater (glowing)", s_canal), ("Catwalk", s_catwalk),
         ("Ladder", s_ladder), ("PipeLarge", s_pipe), ("PipeElbow", s_elbow), ("PipeOutlet (waterfall)", s_outlet),
         ("ValveWheel", s_valve), ("Grate (trap)", s_grate), ("DrainPipe (trap)", s_drain),
         ("MaintenanceCart", s_cart), ("Rails", s_rails), ("LostToyPile", s_toys), ("BottlecapThrone", s_throne),
         ("GlowMushrooms", s_glow), ("WallLantern", s_lantern), ("PawGraffiti", s_graffiti), ("DripPuddle", s_puddle),
         ("DaylightShaft", s_shaft), ("IndexBoard (tin)", s_board)]


def sewer_vignette(mat):
    objs = []
    g = Builder()
    g.box_base((0, 0, -0.3), (90, 90, 0.3), "concrete", bevel=False)
    g.cyl_base((0, 6, -0.2), 13, 0.3, "concrete_dark", segments=20, bevel=False)            # the hub pool
    g.cyl_base((0, 6, -0.1), 12, 0.3, "sign_teal", segments=20, bevel=False)
    g.ring((0, 6, 0.0), 13.5, 1.2, 0.6, "concrete_dark", segments=20)
    g.box_base((0, -26, -0.2), (8, 40, 0.3), "concrete_dark", bevel=False)                  # the canal out
    g.box_base((0, -26, -0.1), (7, 40, 0.3), "sign_teal", bevel=False)
    for sx in (-1, 1):
        g.box_base((sx * 4.2, -26, 0), (0.4, 40, 0.35), "rarity_legend", bevel=False)
    for k in range(-7, 8):                                                                   # floor tile lines
        g.box_base((k * 6.0, 0, 0), (0.15, 90, 0.02), "concrete_dark", bevel=False)
        g.box_base((0, k * 6.0, 0), (90, 0.15, 0.02), "concrete_dark", bevel=False)
    walls = ((-45, -30.5, "back"), (-17.5, 17.5, "back"), (30.5, 45, "back"),                # gaps for the arches
             (-45, 1.5, "left"), (14.5, 45, "left"), (-45, -22.5, "right"), (-9.5, 45, "right"))
    for a, c, side in walls:
        m, L = (a + c) / 2, c - a
        if side == "back":
            g.box_base((m, 44, 0), (L, 2, 16), "brick")
            for i in range(5):
                g.box((m, 42.95, 3 + i * 3), (L, 0.2, 0.2), "concrete_dark", bevel=False)
        else:
            sx = -1 if side == "left" else 1
            g.box_base((sx * 44, m, 0), (2, L, 16), "brick")
            for i in range(5):
                g.box((sx * 42.95, m, 3 + i * 3), (0.2, L, 0.2), "concrete_dark", bevel=False)
    for (x, y, w, d) in ((-24, 44, 13, 2), (24, 44, 13, 2), (-44, 8, 2, 13), (44, -16, 2, 13)):   # wall over each arch
        g.box_base((x, y, 13.2), (w, d, 2.8), "brick")
    for (x, y, w, d) in ((-24, 48, 9, 6), (24, 48, 9, 6), (-48, 8, 6, 9), (48, -16, 6, 9)):     # dark tunnels beyond
        g.box_base((x, y, 0), (w, d, 13), "fur_black", bevel=False)
    objs.append(g.finalize("_s_ground", mat))
    o = s_outlet(mat)
    for ob in o:
        ob.data.transform(Matrix.Scale(1.6, 4))
    objs += place(o, 0, 25, 180 - 180)
    objs += place(s_throne(mat), -22, 22, 20)
    objs += place(s_toys(mat), -14, 28, 0)
    objs += place(s_valve(mat), 36, 42.5, 0)
    objs += place(s_rails(mat), 26, 10, 90)
    objs += place(s_cart(mat), 26, 14, 90)
    objs += place(s_catwalk(mat), 0, -24, 90)
    for (x, y, r) in ((-24, 44, 0), (24, 44, 0), (-44, 8, 90), (44, -16, 90)):
        objs += place(s_arch(mat), x, y, r)
    objs += place(s_pipe(mat), -28, 36, 0)
    objs += place(s_elbow(mat), 36, 34, 180)
    objs += place(s_graffiti(mat), 6, 42.5, 0)
    objs += place(s_board(mat), -10, -34, 20)
    objs += place(s_grate(mat), 18, -2, 0)
    objs += place(s_drain(mat), -40, 8, -90)
    for (x, y, r) in ((-16, 10, 0), (14, 20, 30), (-8, -12, 60), (30, -8, 0), (-30, 4, 0)):
        objs += place(s_glow(mat), x, y, r)
    for (x, y, r) in ((-43, -10, -90), (43, 20, 90), (-12, 43, 180), (12, 43, 180)):
        objs += place(s_lantern(mat), x, y, r)
    objs += place(s_puddle(mat), 8, -8, 0)
    import alleyway
    objs += place(alleyway.build_crate_stack(mat), -34, 30, 30)
    objs += cats_for(mat, [("Smoke", "sit", -22, 21.7, 0), ("Blue", "walk", 14, 4, 40), ("Siamese", "sit", 26, 13.6, 90),
                           ("Snow", "walk", -10, -4, -30), ("Void", "sit", -14.5, 26.5, 20), ("Cream", "walk", 20, -18, 200)])
    return objs


# ------------------------------------------------------------------------------------------ vignettes --
def place(objs, x, y, rot=0.0, z=0.0):
    bpy.context.view_layer.update()                                 # fresh builds have stale matrix_world
    M = Matrix.Translation((x, y, z)) @ Matrix.Rotation(math.radians(rot), 4, "Z")
    for ob in objs:
        ob.matrix_world = M @ ob.matrix_world
    return objs


def cats_for(mat, picks):
    """New body cats (A walking, B sitting) at (name, body, x, y, rot)."""
    import cats
    out = []
    for name, body, x, y, rot in picks:
        out += place(cats.build_cat(name, mat, body=body), x, y, rot)
    return out


def nb_vignette(mat):
    """About 140 x 140 (design PR #240): Whisker Lane from the gate to the loop, four lane houses with driveways,
    five houses round the loop, a back garden on each side."""
    objs = []
    C = (0.0, 22.0)                                                                         # loop centre
    g = Builder()
    g.box_base((0, 0, -0.3), (156, 156, 0.3), "leaf_green", bevel=False)
    g.ring((C[0], C[1], 0.1), 28, 8.5, 0.2, "concrete_dark", segments=40, bevel=False)      # loop road
    g.ring((C[0], C[1], 0.15), 30.5, 2.5, 0.35, "concrete", segments=40, bevel=False)       # outer pavement
    g.ring((C[0], C[1], 0.15), 20.2, 0.8, 0.35, "concrete", segments=40, bevel=False)       # hub kerb
    for k in range(20):
        a = 2 * PI * (k + 0.5) / 20
        g.box((C[0] + 23.75 * math.cos(a), C[1] + 23.75 * math.sin(a), 0.31), (0.4, 2.4, 0.02), "offwhite", bevel=False,
              rot=(a, "Z"))
    g.box_base((0, -42, 0.01), (14, 76, 0.2), "concrete_dark", bevel=False)                 # Whisker Lane
    for y in range(-76, -8, 6):
        g.box((0, y, 0.22), (0.4, 2.4, 0.02), "offwhite", bevel=False)
    for sx in (-1, 1):
        g.box_base((sx * 8.5, -43, 0.01), (3, 70, 0.34), "concrete", bevel=False)            # lane pavements
        for y in (-41.5, -11.5):                                                            # driveways
            g.box_base((sx * 23, y, 0.01), (26, 6, 0.3), "concrete", bevel=False)
    objs.append(g.finalize("_nb_ground", mat))

    def at(x, y, r, lx, ly):
        a = math.radians(r)
        return x + lx * math.cos(a) - ly * math.sin(a), y + lx * math.sin(a) + ly * math.cos(a)

    def lot(letter, x, y, r):
        out = place(nb_house(letter)(mat), x, y, r)
        for s in (-1, 1):                                                                   # fence either side of the path
            out += place(nb_fence(mat), *at(x, y, r, s * 6.8, -12.5), r)
        out += place(nb_mailbox(mat), *at(x, y, r, 3.2, -13.2), r)
        out += place(nb_flowerbed(mat), *at(x, y, r, -6.5, -7.6), r)
        out += place(nb_hedge(mat), *at(x, y, r, 7.0, -7.2), r)
        return out
    for letter, x, y, r in (("B", -27, -56, 90), ("C", 27, -56, -90), ("A", -27, -26, 90), ("B", 27, -26, -90)):
        objs += lot(letter, x, y, r)
    for letter, deg in (("A", 90), ("C", 40), ("C", 140), ("B", -10), ("A", 190)):
        x, y = C[0] + 44 * math.cos(math.radians(deg)), C[1] + 44 * math.sin(math.radians(deg))
        objs += lot(letter, x, y, math.degrees(math.atan2(-(x - C[0]), y - C[1])))
    objs += place(nb_oak(mat), C[0] + 3, C[1] + 4, 20)                                       # the hub playground
    objs += place(nb_slide(mat), C[0] - 11, C[1] + 6, 160)
    objs += place(nb_swings(mat), C[0] + 6, C[1] - 11, 0)
    objs += place(nb_sandbox(mat), C[0] - 9, C[1] - 9, 10)
    for sx in (-1, 1):                                                                      # back gardens behind the loop
        x0 = sx * 66
        for k in range(7):
            y = -16 + k * 8.4
            if k != 3:                                                                      # the gap cats squeeze through
                objs += place(nb_fence(mat), sx * 57, y, 90)
        for x in (sx * 61.2, sx * 69.6):
            objs += place(nb_fence(mat), x, -20.2, 0)
            objs += place(nb_fence(mat), x, 38.8, 0)
        if sx > 0:
            objs += place(nb_trampoline(mat), x0, 24, 0)
            objs += place(nb_pool(mat), x0, 6, 0)
        else:
            objs += place(nb_shed(mat), x0 - 1, -8, 90)
            objs += place(nb_bbq(mat), x0 + 2, 22, 30)
            for (dx, dy) in ((5, 30), (-4, 12), (6, 4)):
                objs += place(nb_gnome(mat), x0 + dx, dy, 200)
    hb = Builder()                                                                          # boundary hedge
    for k in range(25):
        t = -74 + k * 6.17
        for sx in (-1, 1):
            hb.box_base((sx * 76, t, 0), (1.7, 6.2, 2.8), "leaf_dark" if k % 2 else "leaf_green", bevel=False)
        hb.box_base((t, 76, 0), (6.2, 1.7, 2.8), "leaf_dark" if k % 2 else "leaf_green", bevel=False)
        if abs(t) > 12:
            hb.box_base((t, -77, 0), (6.2, 1.7, 2.8), "leaf_dark" if k % 2 else "leaf_green", bevel=False)
    objs.append(hb.finalize("_nb_hedges", mat))
    objs += place(nb_garage(mat), 45, -41.5, -90)
    objs += place(nb_bike(mat), -22, -41.5, 90)
    objs += place(nb_bins(mat), -34, -39, 90)
    objs += place(nb_bins(mat), 33, -14, -90)
    a = math.radians(-35)
    objs += place(nb_van(mat), C[0] + 23.75 * math.cos(a), C[1] + 23.75 * math.sin(a), -35)
    for deg in (20, 160, -50, 230):
        objs += place(nb_lamp(mat), C[0] + 29.3 * math.cos(math.radians(deg)), C[1] + 29.3 * math.sin(math.radians(deg)), 0)
    for sx in (-1, 1):
        for y in (-62, -34):
            objs += place(nb_lamp(mat), sx * 9.5, y, 0)
    objs += place(nb_sign(mat), 11.5, -72, -90)
    objs += place(nb_board(mat), -12.5, -71, 90)
    objs += cats_for(mat, [("Tabby", "walk", -16, -40.5, 90), ("Calico", "sit", 1.5, 55.5, 0), ("Blue", "sit", -9, 13, 20),
                           ("Tuxedo", "walk", -6, 26, 200), ("Snow", "sit", 25, 45, -50), ("Ginger", "walk", -3, -30, 10),
                           ("Siamese", "sit", 60, 20, -90), ("MaineCoon", "walk", 12.7, 8.2, -30), ("Persian", "sit", -37.5, -35.5, 90),
                           ("Sphynx", "walk", -60, 18, -60)])
    return objs


def shoot(objs, path, center, az, el, dist, res=(1600, 900), samples=32, lens=35, warm=True):
    sc = bpy.context.scene
    sc.render.engine = "CYCLES"
    sc.cycles.device = "CPU"
    sc.cycles.samples = samples
    sc.cycles.use_denoising = True
    sc.render.resolution_x, sc.render.resolution_y = res
    sc.render.resolution_percentage = 100
    sc.render.image_settings.file_format = "PNG"
    sc.view_settings.view_transform = "Standard"
    common._ensure_lights(warm)
    fl = bpy.data.objects.get("_PreviewFloor")
    if fl:
        fl.hide_render = True
    cam = bpy.data.objects.get("_Cam")
    if cam is None:
        cd = bpy.data.cameras.new("_Cam")
        cam = bpy.data.objects.new("_Cam", cd)
        sc.collection.objects.link(cam)
    cam.data.type = "PERSP"
    cam.data.lens = lens
    cam.data.clip_start = 0.1
    cam.data.clip_end = 2000
    sc.camera = cam
    a, e = math.radians(az), math.radians(el)
    d = Vector((math.sin(a) * math.cos(e), -math.cos(a) * math.cos(e), math.sin(e)))
    cam.location = Vector(center) + d * dist
    cam.rotation_euler = (Vector(center) - cam.location).to_track_quat("-Z", "Y").to_euler()
    common.hide_all_meshes()
    common.show(objs)
    for ob in objs:
        ob.hide_render = False
    sc.render.filepath = path
    bpy.ops.render.render(write_still=True)
    cam.data.lens = 50


KITS = {"nb": (NB, nb_vignette, dict(center=(0, 2, 0), az=20, el=48, dist=196)),
        "woods": (WOODS, woods_vignette, dict(center=(0, -4, 4), az=15, el=34, dist=120)),
        "sewer": (SEWER, sewer_vignette, dict(center=(0, 4, 2), az=18, el=42, dist=112, warm=False))}


if __name__ == "__main__":
    args = sys.argv[sys.argv.index("--") + 1:]
    out, area = args[0], args[1]
    only = args[2].split(",") if len(args) > 2 else None
    os.makedirs(out, exist_ok=True)
    common.reset_scene()
    png = os.path.join(out, "pal.png")
    palette.write_palette_png(png)
    palette.write_metal_png(png.replace(".png", "_Metal.png"))
    mat = common.palette_material(png)
    kit, vignette, cam = KITS[area]
    if not only or "vignette" in only:
        objs = vignette(mat)
        bpy.context.view_layer.update()
        print("vignette tris", common.tri_count(objs), flush=True)
        shoot(objs, os.path.join(out, f"{area}_vignette.png"), **cam)
        for ob in objs:
            bpy.data.objects.remove(ob, do_unlink=True)
    for i, (label, fn) in enumerate(kit):
        if only and label.split(" ")[0] not in only:
            continue
        objs = fn(mat)
        bpy.context.view_layer.update()
        lo, hi = common.bounds(objs)
        print(f"{label}: tris {common.tri_count(objs)} size {[round(v, 1) for v in hi - lo]}", flush=True)
        common.hide_all_meshes()
        common.show(objs)
        common.render_preview(objs, os.path.join(out, f"{area}_{i:02d}.png"), res=(480, 400), samples=16,
                              azimuth=30, elevation=22, margin=0.92)
        for ob in objs:
            bpy.data.objects.remove(ob, do_unlink=True)
