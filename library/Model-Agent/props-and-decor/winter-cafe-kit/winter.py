"""The Winter Cafe kit (#1949, release.md section 4a, 2026-12-05 to 2027-01-02). Each piece is its own asset, so one
can change or drop out without the others. All of it ships dormant: nothing shows until Gameplay's event flag uses it.

  CatCafe_Decor_SnowyCatTree   a two-level cat tree with a den, sisal posts and cream carpet, snow piled on every
                               top with drips over the edges, little icicles, a fir sprig and a red bow, a red ball
                               toy on a string
  CatCafe_Decor_CocoaStand     a wooden cocoa counter under a red and white striped awning with snow on its roof: a
                               brass cocoa pot with a tap, three mugs topped with marshmallows, a COCOA board on the
                               front; `_Bulbs` is the string of warm lights under the awning (lit at night)
  CatCafe_Decor_SnowCatStatue  a snow cat: a snowball body and head on a snow mound, snow ears with pink insides, coal
                               eyes, a pink nose and a W mouth, twig whiskers, a curled snowball tail and a red scarf
  CatCafe_Decor_WinterGarland  a freestanding garland arch: two wooden posts with an evergreen swag between them, red
                               bows, red, gold and sky ornaments, snow on top; `_Bulbs` is its warm lights

Decor pivots: base centre, front -Z (Roblox axes, RB). Snow is offwhite, its shade pastel_sky.
"""

import math

import bpy
from mathutils import Matrix, Vector

import accessories
import cats
import common
from common import RB, text_width
from plot import BACK, CHIMNEY, FRONT, HW, PITCH, RIDGE, SILL, SPRING, WIN_R, WX, rot_x, rot_z
from signstyles import FACE, X0, X1, Y0, Y1, _frame

SNOW, SHADE = "offwhite", "pastel_sky"


def _snow_cap(b, x, y, z, r, h=0.1, drips=8, seed=0):
    """A round cap of snow on a top at height y: a slab a little wider than the top, with drips over its edge."""
    b.cyl((x, y + h / 2, z), r + 0.04, h, SNOW, segments=16)
    b.cyl((x, y + h + 0.025, z), r * 0.75, 0.05, SNOW, segments=14)
    for k in range(drips):
        a = 2 * math.pi * (k + 0.37 * seed) / drips
        L = 0.08 + 0.06 * ((k * 7 + seed) % 3)
        b.span((x + (r + 0.02) * math.cos(a) - 0.05, y - L + 0.02, z + (r + 0.02) * math.sin(a) - 0.05),
               (x + (r + 0.02) * math.cos(a) + 0.05, y + 0.02, z + (r + 0.02) * math.sin(a) + 0.05), SNOW)


def _icicles(b, x0, x1, y, z, n, long=0.28):
    """A row of little icicles hanging from y between x0 and x1 at depth z."""
    for k in range(n):
        x = x0 + (x1 - x0) * (k + 0.5) / n
        L = long * (0.55 + 0.45 * ((k * 5) % 3) / 2)
        b.cyl((x, y - L / 2, z), 0.035, L, SHADE, r2=0.012, segments=5)


def build_snowy_cat_tree(mat):
    """A cat tree for the snow (pivot base centre, front -Z): a carpeted base, a den with a round door on the right,
    a tall sisal post up from the den to the top platform and a short one on the left to a lower platform; snow on
    every top with drips, icicles under the platforms, a fir sprig with a red bow, a red ball toy on a string."""
    name = "CatCafe_Decor_SnowyCatTree"
    b = RB()
    b.span((-0.85, 0.0, -0.6), (0.85, 0.16, 0.6), "caramel_wood")                       # the base
    b.span((-0.82, 0.16, -0.57), (0.82, 0.2, 0.57), "cream")                            # its carpet
    for x0, x1 in ((-0.85, -0.3), (0.4, 0.85)):                                         # snow on the base's front edge
        b.span((x0, 0.2, -0.6), (x1, 0.26, -0.3), SNOW)
    dx = 0.35                                                                           # the den
    b.span((dx - 0.45, 0.2, -0.45), (dx + 0.45, 1.0, 0.45), "caramel_wood")
    b.span((dx - 0.42, 0.24, -0.46), (dx + 0.42, 0.97, 0.42), "cream")
    b.cyl((dx, 0.58, -0.47), 0.27, 0.04, "fur_brown", axis="Z", segments=16)            # its round door
    b.cyl((dx, 0.58, -0.48), 0.21, 0.04, "dark_wood", axis="Z", segments=16)
    b.span((dx - 0.49, 1.0, -0.49), (dx + 0.49, 1.08, 0.49), SNOW)                       # snow on the den
    for k, x in enumerate((-0.05, 0.3, 0.62)):
        b.span((x, 0.9 - 0.04 * k, -0.52), (x + 0.12, 1.06, -0.47), SNOW)
    b.cyl((dx, 1.73, 0), 0.15, 1.3, "treat_tan", segments=10)                            # the tall post
    for y in (1.3, 1.75, 2.2):                                                          # its sisal wraps
        b.cyl((dx, y, 0), 0.16, 0.04, "fur_toffee", segments=10)
    b.cyl((-0.48, 0.85, 0.05), 0.14, 1.3, "treat_tan", segments=10)                      # the short post
    for y in (0.6, 1.05):
        b.cyl((-0.48, y, 0.05), 0.15, 0.04, "fur_toffee", segments=10)
    for (x, y, z, r, seed) in ((-0.48, 1.5, 0.05, 0.5, 1), (dx, 2.38, 0.0, 0.64, 2)):     # platforms
        b.cyl((x, y + 0.06, z), r, 0.12, "caramel_wood", segments=16)
        b.cyl((x, y + 0.13, z), r - 0.03, 0.03, "cream", segments=16)
        _snow_cap(b, x, y + 0.145, z, r - 0.02, seed=seed)
        for k in range(5):                                                              # icicles under its front
            a = math.radians(220 + 25 * k)
            L = 0.16 + 0.06 * (k % 2)
            b.cyl((x + (r - 0.05) * math.cos(a), y - L / 2, z + (r - 0.05) * math.sin(a)), 0.03, L, SHADE,
                  r2=0.01, segments=5)
    b.cyl((dx + 0.32, 2.05, -0.28), 0.012, 0.6, "offwhite", segments=4)                  # the toy's string
    b.ball((dx + 0.32, 1.7, -0.28), 0.1, "bowl_red")
    for k, (fx, fy) in enumerate(((-0.12, 0.0), (0.12, 0.02), (0.0, 0.1))):              # a fir sprig and a bow
        b.box((dx + fx, 1.95 + fy, -0.17), (0.26, 0.09, 0.05), "leaf_dark", rot=None)
    for sx in (-1, 1):
        b.box((dx + sx * 0.08, 2.0, -0.21), (0.13, 0.1, 0.04), "shirt_red")
    b.box((dx, 2.0, -0.23), (0.06, 0.07, 0.04), "bowl_red")
    return [b.finalize(name, mat)]


def build_cocoa_stand(mat):
    """A little cocoa stand (pivot base centre, front -Z): a planked wooden counter, a brass cocoa pot with a tap
    and three mugs with marshmallows on top, two posts at the back holding a red and white striped awning with snow on
    its roof and icicles at its front, a COCOA board on the counter's front and a string of warm lights."""
    name = "CatCafe_Decor_CocoaStand"
    b, lights = RB(), RB()
    X, Z0, Z1, YC = 1.15, -0.5, 0.5, 1.05
    b.span((-X, 0.0, Z0), (X, YC, Z1), "caramel_wood")                                 # the counter
    for k in range(6):                                                                  # front planks
        x = -X + 0.1 + (2 * X - 0.2) * k / 5
        b.span((x - 0.015, 0.05, Z0 - 0.01), (x + 0.015, YC - 0.05, Z0), "fur_hazel")
    b.span((-X - 0.06, YC, Z0 - 0.06), (X + 0.06, YC + 0.08, Z1 + 0.04), "dark_wood")   # its top
    b.span((-X - 0.06, 0.0, Z0 - 0.04), (X + 0.06, 0.08, Z1 + 0.02), "dark_wood")       # its foot
    px = 0.075                                                                          # the COCOA board
    w = text_width("COCOA", px)
    b.span((-w / 2 - 0.15, 0.42, Z0 - 0.05), (w / 2 + 0.15, 0.42 + 5 * px + 0.24, Z0 - 0.01), "cream")
    b.text("COCOA", (w / 2, 0.54, Z0 - 0.05), px, 0.02, "choco", right=(-1, 0, 0))
    yt = YC + 0.08                                                                      # the cocoa pot
    b.cyl((-0.6, yt + 0.25, 0.05), 0.3, 0.5, "brass", segments=14)
    b.cyl((-0.6, yt + 0.52, 0.05), 0.24, 0.06, "gold_dark", segments=14)
    b.ball((-0.6, yt + 0.58, 0.05), 0.07, "gold_light")
    b.cyl((-0.6, yt + 0.12, -0.3), 0.04, 0.12, "dark_wood", axis="Z", segments=6)        # its tap
    b.span((-0.63, yt + 0.12, -0.38), (-0.57, yt + 0.22, -0.34), "dark_wood")
    for k, x in enumerate((0.05, 0.4, 0.75)):                                           # three mugs
        z = -0.15 + 0.12 * (k % 2)
        b.cyl((x, yt + 0.13, z), 0.11, 0.26, ("cream", "apron_pink", "mint")[k], segments=10)
        b.cyl((x, yt + 0.255, z), 0.09, 0.02, "choco", segments=10)
        b.span((x + 0.1, yt + 0.06, z - 0.02), (x + 0.17, yt + 0.2, z + 0.02), ("cream", "apron_pink", "mint")[k])
        for mx, mz in ((-0.03, 0.02), (0.03, -0.02)):
            b.span((x + mx - 0.03, yt + 0.25, z + mz - 0.03), (x + mx + 0.03, yt + 0.31, z + mz + 0.03), "offwhite")
    for x in (-X + 0.05, X - 0.05):                                                     # the posts
        b.span((x - 0.06, YC + 0.08, Z1 - 0.12), (x + 0.06, 2.75, Z1), "dark_wood")
    ya, yb, zb, zf = 2.75, 2.25, Z1, Z0 - 0.35                                           # the awning, high at the back
    n = 8
    L = math.hypot(ya - yb, zb - zf)
    tilt = math.degrees(math.atan2(ya - yb, zb - zf))
    for k in range(n):
        x0 = -X - 0.15 + (2 * X + 0.3) * k / n
        x1 = -X - 0.15 + (2 * X + 0.3) * (k + 1) / n
        sw = "shirt_red" if k % 2 == 0 else "offwhite"
        b.box(((x0 + x1) / 2, (ya + yb) / 2, (zb + zf) / 2), (x1 - x0, 0.06 + 0.004 * (k % 2), L), sw,
              rot=rot_x(-tilt))
        b.cyl(((x0 + x1) / 2, yb - 0.04, zf), (x1 - x0) / 2, 0.06, sw, axis="Z", segments=10)   # its scallops
    for k in range(5):                                                                  # lumps of snow up top
        x = -X + 0.15 + (2 * X - 0.3) * k / 4
        f = 0.25 + 0.12 * (k % 2)                                                       # how far down the slope
        yy, zz = ya - (ya - yb) * f, zb - (zb - zf) * f
        b.ball((x, yy + 0.07, zz), 0.32, SNOW, scale=(1.0, 0.32, 0.75))
    b.box((0, ya - (ya - yb) * 0.12 + 0.05, zb - (zb - zf) * 0.12), (2 * X + 0.34, 0.08, L * 0.24), SNOW,
          rot=rot_x(-tilt))
    _icicles(b, -X, X, yb - 0.1, zf + 0.04, 9, long=0.22)
    for k in range(9):                                                                  # the lights
        x = -X + 0.1 + (2 * X - 0.2) * k / 8
        sag = 0.12 * 4 * (k / 8) * (1 - k / 8)
        lights.ball((x, yb + 0.05 - sag - 0.12, zf + 0.25), 0.06, "lamp_warm")
        lights.span((x - 0.02, yb + 0.05 - sag - 0.07, zf + 0.23), (x + 0.02, yb + 0.05 - sag, zf + 0.27), "dark_wood")
    return [b.finalize(name, mat), lights.finalize(name + "_Bulbs", mat)]


def build_snow_cat_statue(mat):
    """A snow cat (pivot base centre, front -Z): a snowball body and head on a little snow mound, snow ears with pink
    insides, coal eyes, a pink nose and a coal W mouth, twig whiskers, two snowball paws, a curled snowball tail and a
    red scarf with a hanging end."""
    name = "CatCafe_Decor_SnowCatStatue"
    b = RB()
    b.ball((0, 0.1, 0), 0.75, SNOW, scale=(1.0, 0.28, 0.85))                            # the mound
    b.ball((0, 0.62, 0), 0.52, SNOW, scale=(1.0, 0.95, 0.92))                           # the body
    for sx in (-1, 1):                                                                  # front paws
        b.ball((sx * 0.22, 0.24, -0.42), 0.16, SNOW, scale=(1.0, 0.75, 1.15))
    hy = 1.32
    b.ball((0, hy, -0.04), 0.42, SNOW, scale=(1.12, 0.92, 0.95))                         # the head
    for sx in (-1, 1):                                                                  # ears
        b.cyl((sx * 0.26, hy + 0.4, -0.06), 0.15, 0.3, SNOW, r2=0.02, segments=4)
        b.cyl((sx * 0.26, hy + 0.38, -0.15), 0.08, 0.18, "nose_pink", r2=0.01, segments=4)
        b.span((sx * 0.15 - 0.05, hy + 0.04, -0.43), (sx * 0.15 + 0.05, hy + 0.16, -0.37), "fur_charcoal")   # eyes
        for k, (dy, a) in enumerate(((-0.07, 8), (-0.13, -8))):                         # twig whiskers
            b.box((sx * 0.38, hy + dy, -0.3), (0.32, 0.025, 0.025), "fur_brown", rot=rot_z(sx * a))
    b.span((-0.05, hy - 0.04, -0.42), (0.05, hy + 0.03, -0.37), "nose_pink")            # the nose
    for sx in (-1, 1):                                                                  # the W mouth
        b.box((sx * 0.035, hy - 0.1, -0.385), (0.07, 0.025, 0.03), "fur_charcoal", rot=rot_z(sx * 35))
        b.box((sx * 0.1, hy - 0.1, -0.375), (0.07, 0.025, 0.03), "fur_charcoal", rot=rot_z(sx * -35))
    for k in range(7):                                                                  # the curled tail
        a = math.radians(-40 + 32 * k)
        b.ball((0.5 + 0.22 * math.cos(a) * (1 - 0.05 * k), 0.2 + 0.03 * k + 0.25 * math.sin(a) * 0.6,
                0.25 - 0.06 * k), 0.12 - 0.006 * k, SNOW)
    b.cyl((0, hy - 0.4, -0.02), 0.4, 0.13, "shirt_red", segments=14)                     # the scarf
    b.cyl((0, hy - 0.4, -0.02), 0.41, 0.03, SNOW, segments=14)
    b.span((0.12, hy - 0.85, -0.47), (0.28, hy - 0.42, -0.39), "shirt_red")              # its hanging end
    b.span((0.115, hy - 0.8, -0.48), (0.285, hy - 0.76, -0.38), SNOW)
    return [b.finalize(name, mat)]


def build_winter_garland(mat):
    """A freestanding garland arch (pivot base centre, front -Z): two wooden posts on little feet, an evergreen swag
    hanging between their tops and wound down each post, red bows on the post tops, ornaments in red, gold and sky
    blue hanging from the swag, snow dabs on top, and a string of warm lights along it."""
    name = "CatCafe_Decor_WinterGarland"
    b, lights = RB(), RB()
    X, H = 1.2, 2.6
    for sx in (-1, 1):                                                                  # posts
        x = sx * X
        b.span((x - 0.22, 0.0, -0.22), (x + 0.22, 0.12, 0.22), "dark_wood")
        b.span((x - 0.08, 0.12, -0.08), (x + 0.08, H, 0.08), "caramel_wood")
        b.span((x - 0.12, H, -0.12), (x + 0.12, H + 0.08, 0.12), "dark_wood")
        for k in range(9):                                                              # greenery round the post
            y = 0.35 + 0.25 * k
            a = math.radians(70 * k)
            b.ball((x + 0.12 * math.cos(a), y, 0.12 * math.sin(a) - 0.02), 0.13,
                   "leaf_dark" if k % 2 else "leaf_green")
        for s2 in (-1, 1):                                                              # a red bow on top
            b.box((x + s2 * 0.12, H + 0.22, -0.14), (0.2, 0.15, 0.06), "shirt_red")
        b.box((x, H + 0.22, -0.17), (0.08, 0.1, 0.06), "bowl_red")
        for s2 in (-1, 1):
            b.box((x + s2 * 0.06, H + 0.02, -0.15), (0.06, 0.32, 0.04), "shirt_red", rot=None)
    n = 16                                                                              # the swag
    for k in range(n + 1):
        t = k / n
        x = -X + 2 * X * t
        y = H + 0.05 - 0.55 * 4 * t * (1 - t)
        b.ball((x, y, -0.02), 0.17, "leaf_dark" if k % 2 else "leaf_green")
        if 0 < k < n and k % 2 == 0:
            b.ball((x, y + 0.14, -0.04), 0.09, SNOW, scale=(1.3, 0.6, 1.0))              # a dab of snow
        if 0 < k < n and k % 3 == 1:                                                    # an ornament
            sw = ("bowl_red", "gold_mid", SHADE)[(k // 3) % 3]
            b.cyl((x, y - 0.22, -0.08), 0.01, 0.16, "offwhite", segments=4)
            b.ball((x, y - 0.36, -0.08), 0.1, sw)
            b.cyl((x, y - 0.26, -0.08), 0.03, 0.04, "gold_dark", segments=6)
        lights.ball((x + 0.05, y + 0.02, -0.2), 0.05, "lamp_warm")
    return [b.finalize(name, mat), lights.finalize(name + "_Bulbs", mat)]


def _snowflake(b, x, y, z, r, sw, d=0.06, turn=0.0):
    """A six-armed snowflake facing -Z: three crossing bars, each arm with a pair of little branches, and a hexagon
    hub. Every piece stands at its own depth (a few thousandths apart) so no two faces share a plane."""
    for k in range(3):
        a = turn + 60 * k
        b.box((x, y, z + 0.004 * k), (2 * r, r * 0.16, d), sw, rot=rot_z(a))
    b.cyl((x, y, z - d / 2 - 0.006), r * 0.17, 0.02, sw, axis="Z", segments=6)
    for k in range(6):
        a = math.radians(turn + 60 * k)
        cx, cy = x + r * 0.67 * math.cos(a), y + r * 0.67 * math.sin(a)
        for j2, s2 in enumerate((-1, 1)):
            b.box((cx, cy, z - 0.006 - 0.004 * j2), (r * 0.42, r * 0.12, d), sw,
                  rot=rot_z(math.degrees(a) + s2 * 50))


def build_snowy_board(mat):
    """The Winter Cafe's sign style (#1949): a pine green board (SignBoard; the UI's white name text reads on it), a
    wooden frame (`_Frame`) with deep snow piled along its top and drips over its edge, icicles under its bottom
    rail, a holly sprig on each top corner and three snowflakes over the top centre, the middle one big."""
    b, board, frame = RB(), RB(), RB()
    board.span((X0, Y0, FACE), (X1, Y1, FACE + 0.1), "leaf_dark")                          # SignBoard, pine green
    f, zf, zb = 0.4, FACE - 0.13, FACE + 0.1
    _frame(frame, f, zf, zb, "caramel_wood")
    top = Y1 + f                                                                            # snow on the top rail
    b.span((X0 - f - 0.1, top, zf - 0.12), (X1 + f + 0.1, top + 0.32, zb), SNOW)
    for k in range(9):                                                                      # lumps along it
        x = X0 - f + (X1 - X0 + 2 * f) * (k + 0.5) / 9
        b.ball((x, top + 0.3, (zf + zb) / 2 - 0.05), 0.45, SNOW, scale=(1.3, 0.45, 0.5))
    for k in range(14):                                                                     # drips over the front
        x = X0 - f + (X1 - X0 + 2 * f) * (k + 0.5) / 14
        L = 0.15 + 0.12 * ((k * 5) % 3)
        b.span((x - 0.14, top - L, zf - 0.14), (x + 0.14, top + 0.05, zf - 0.04), SNOW)
    _icicles(b, X0 - f + 0.3, X1 + f - 0.3, Y0 - f, (zf + zb) / 2, 22, long=0.5)          # icicles under the frame
    for sx in (-1, 1):                                                                      # holly on the top corners
        x, y = sx * (X1 + f / 2), top + 0.35
        for k, a in enumerate((25, 75, 140)):
            t = math.radians(a if sx > 0 else 180 - a)
            b.box((x + 0.45 * math.cos(t), y + 0.45 * math.sin(t), zf - 0.2), (0.75, 0.32, 0.06), "leaf_green",
                  rot=rot_z(math.degrees(t)))
        for dx, dy in ((-0.12, 0.05), (0.1, 0.1), (0.0, -0.08)):
            b.ball((x + dx, y + dy, zf - 0.28), 0.13, "bowl_red")
    cy = top + 1.6                                                                          # three snowflakes on top
    b.span((-0.05, top + 0.3, zf + 0.02), (0.05, cy - 0.9, zf + 0.08), "offwhite")
    _snowflake(b, 0.0, cy, zf - 0.02, 1.1, "pastel_sky", d=0.12)
    _snowflake(b, 0.0, cy, zf - 0.09, 0.55, SNOW, d=0.06, turn=30)
    for sx in (-1, 1):
        _snowflake(b, sx * 2.0, top + 0.95, zf - 0.02, 0.5, SNOW, d=0.08, turn=15)
    return [b.finalize("CatCafe_Plot_SignSnowyBoard", mat), board.finalize("CatCafe_Plot_SignSnowyBoard_SignBoard", mat),
            frame.finalize("CatCafe_Plot_SignSnowyBoard_Frame", mat)]


def build_cafe_snow(mat):
    """The cafe in winter (#1949), at the Plot's pivot like the sign styles (floor top centre, -Z the street): snow
    lying on both roof slopes and over the barge boards' tops, with a soft lip over the side eaves, on the ridge cap and
    round the chimney's cap; icicles hanging off the snow before both front barge boards and both side fascias; snow
    on both window awnings with a lip and icicles at their front; lumpy snow on the window sills; and frost on the
    glass (`_Frost`) in the lower corners, up the sides and round the arch of both front windows. Nothing collides. Built for the 44 x 34 cafe (plot.py, CAFE_SIZE)."""
    name = "CatCafe_Plot_WinterSnow"
    b, frost = RB(), RB()
    t, st = 0.6, 0.4                                                                        # the roof's and snow's
    tan, cos, sin = math.tan(PITCH), math.cos(PITCH), math.sin(PITCH)                        # thickness
    eave_x = HW + 1.6
    zlen = 2 * (BACK + 1.4)
    L = eave_x / cos
    for s2 in (-1, 1):
        mid = eave_x / 2
        cx, cy = s2 * (mid + 0.5 * t * sin), RIDGE - mid * tan + 0.5 * t * cos
        n = Vector((s2 * sin, cos))
        c = Vector((cx, cy)) + n * (t / 2 + st / 2 + 0.08)                                   # over the shingle rows
        b.box((c.x, c.y, 0), (L - 0.3, st, zlen + 0.7), SNOW, rot=rot_z(-s2 * math.degrees(PITCH)))   # and barge boards
        ex = s2 * (eave_x + 0.05)                                                           # a lip over the side eave
        ey = RIDGE - eave_x * tan + t / cos + 0.1
        b.cyl((ex, ey, 0), 0.3, zlen + 0.6, SNOW, axis="Z", segments=8)
        for k in range(18):                                                                 # side icicles, hanging
            z = -zlen / 2 + 1.0 + (zlen - 2.0) * (k + 0.5) / 18                             # off the lip in front of
            Lk = 0.45 + 0.25 * ((k * 7) % 3)                                                # the fascia
            b.cyl((s2 * (eave_x + 0.3), ey - 0.12 - Lk / 2, z), 0.07, Lk, SHADE, r2=0.015, segments=5)
        for k in range(16):                                                                 # icicles off the snow's
            xa = 1.4 + (eave_x - 2.0) * (k + 0.5) / 16                                      # overhang, before the
            Lk = 0.35 + 0.2 * ((k * 5) % 3)                                                 # front barge board
            yb = RIDGE - xa * tan + (t + 0.08) / cos - 0.04
            b.cyl((s2 * xa, yb - Lk / 2, FRONT - 1.69), 0.07, Lk, SHADE, r2=0.015, segments=5)
    rt = RIDGE + t / cos + 0.45                                                             # the ridge cap
    b.cyl((0.0, rt - 0.26, 0), 0.75, zlen + 0.8, SNOW, axis="Z", segments=12)
    cx0, cx1, cz0, cz1 = CHIMNEY                                                            # round the chimney cap
    top = 24.5 + (HW - 19.0) * tan + 0.5
    for (xa, xb, za, zb2) in ((cx0 - 0.35, cx1 + 0.35, cz0 - 0.35, cz0 + 0.3), (cx0 - 0.35, cx1 + 0.35, cz1 - 0.3, cz1 + 0.35),
                              (cx0 - 0.35, cx0 + 0.3, cz0 + 0.3, cz1 - 0.3), (cx1 - 0.3, cx1 + 0.35, cz0 + 0.3, cz1 - 0.3)):
        b.span((xa, top - 0.02, za), (xb, top + 0.22, zb2), SNOW)
    drop, out, atop = 1.4, 3.0, 11.6                                                        # the window awnings
    La, ang = math.hypot(drop, out), math.degrees(math.atan2(drop, out))
    nrm = Vector((0, math.cos(math.radians(ang)), -math.sin(math.radians(ang))))
    for (x0, x1) in ((-WX - 5.0, -WX + 6.0), (WX - 6.0, WX + 5.0)):
        c = Vector(((x0 + x1) / 2, atop - drop / 2, FRONT - out / 2)) + nrm * (0.075 + 0.11)
        b.box(tuple(c), (x1 - x0 + 0.2, 0.22, La - 0.15), SNOW, rot=rot_x(-ang))
        for k in range(6):                                                                  # lumps
            f = 0.3 + 0.25 * (k % 2)
            p = Vector(((x0 + 0.9 + (x1 - x0 - 1.8) * k / 5), atop - drop * f, FRONT - out * f)) + nrm * 0.25
            b.ball(tuple(p), 0.7, SNOW, scale=(1.2, 0.3, 0.8))
        b.cyl(((x0 + x1) / 2, atop - drop + 0.12, FRONT - out - 0.02), 0.17, x1 - x0 + 0.2, SNOW, axis="X",
              segments=8)                                                                   # a lip at the front
        _icicles(b, x0 + 0.3, x1 - 0.3, atop - drop + 0.0, FRONT - out - 0.11, 10, long=0.4)
    for cxw in (-WX, WX):                                                                   # the window sills
        b.span((cxw - WIN_R - 0.55, SILL + 0.01, FRONT - 0.42), (cxw + WIN_R + 0.55, SILL + 0.16, FRONT + 0.39), SNOW)
        for k in range(5):
            b.ball((cxw - WIN_R + 2 * WIN_R * (k + 0.5) / 5, SILL + 0.16, FRONT - 0.2), 0.35, SNOW,
                   scale=(1.4, 0.4, 0.55))
        zg = FRONT + 0.4                                                                    # frost, just before the glass
        for sx, a0 in ((-1, 0), (1, 90)):                                                   # the lower corners
            ox = cxw + sx * WIN_R
            pts = [(ox + 1.3 * math.cos(math.radians(a0 + 90 * k / 6)), SILL + 1.3 * math.sin(math.radians(a0 + 90 * k / 6)))
                   for k in range(7)]
            frost.fan_z(zg, (ox, SILL + 0.06), pts, 0.03, SNOW)
            frost.span((ox - sx * 0.4 - 0.2, SILL + 0.8, zg - 0.019), (ox - sx * 0.4 + 0.2, SPRING + 0.7, zg - 0.011),
                       SNOW)                                                                # up the side
        for k in range(10):                                                                 # round the arch
            a = math.radians(8 + 164 * (k + 0.5) / 10)
            r = WIN_R - 0.3
            frost.box((cxw + r * math.cos(a), SPRING + r * math.sin(a), zg - 0.004 * (k % 2)),
                      (1.3, 0.35 + 0.1 * (k % 2), 0.03), SNOW, rot=rot_z(math.degrees(a) + 90))
    return [b.finalize(name, mat), frost.finalize(name + "_Frost", mat)]


STALL = "CatCafe_Town_SnowflakeStall"
STALL_CAT = dict(cats.ROSTER["Snow"], scale=1.5)       # the stall's shopkeeper: Snow, bigger like the Day Cart's
SW, SD = 3.2, 1.7                                      # the chalet's half width and half depth (walls' outer faces)
WALL_TOP = 6.0                                         # the walls' top, where the roof's underside starts
ROOF_A = math.radians(33)
EAVE = 3.95                                            # the eaves' half width
RIDGE_Y = WALL_TOP + SW * math.tan(ROOF_A)             # the roof's underside at the ridge (7.78)
COUNTER_Y, COUNTER_FZ = 3.1, -1.9                      # the counter top and its front
STOOL = (0.85, 2.2, 0.15)                             # where the shopkeeper sits (x, seat top y, z)
STALL_PROMPT = (0.0, 3.0, -2.5)                        # the prompt: before the counter, 3 up


def _gable_roof(b, bulbs, z0, z1):
    """The chalet's roof (its ridge along Z, so the gable faces the street): two shingled slabs, white barge boards
    at both ends, snow lying deep on both slopes with lumps along the ridge, icicles along both eaves and both front
    barge boards."""
    t = 0.3
    tan, cos, sin = math.tan(ROOF_A), math.cos(ROOF_A), math.sin(ROOF_A)
    L = EAVE / cos + 0.12
    for s2 in (-1, 1):
        mid = EAVE / 2
        uy = RIDGE_Y - mid * tan
        cx, cy = s2 * (mid + 0.5 * t * sin), uy + 0.5 * t * cos
        ang = -s2 * math.degrees(ROOF_A)
        b.box((cx, cy, (z0 + z1) / 2), (L, t, z1 - z0), "choco", rot=rot_z(ang))
        n = Vector((s2 * sin, cos))
        c = Vector((cx, cy)) + n * (t / 2 + 0.14)                                   # the snow on it
        b.box((c.x, c.y, (z0 + z1) / 2), (L - 0.1, 0.3, z1 - z0 - 0.16), SNOW, rot=rot_z(ang))
        for k in range(5):                                                          # lumps on the slope
            f = 0.25 + 0.5 * (k % 2)
            p = Vector((s2 * EAVE * f, RIDGE_Y - EAVE * f * tan)) + n * (t + 0.27)
            b.ball((p.x, p.y, z0 + 0.6 + (z1 - z0 - 1.2) * k / 4), 0.42, SNOW, scale=(0.9, 0.28, 1.1))
        ex = s2 * (EAVE - 0.05)                                                     # a soft lip over the eave
        b.cyl((ex, RIDGE_Y - (EAVE - 0.05) * tan + t / cos + 0.12, (z0 + z1) / 2), 0.2, z1 - z0 - 0.2, SNOW,
              axis="Z", segments=8)
        for k in range(9):                                                          # eave icicles
            z = z0 + 0.3 + (z1 - z0 - 0.6) * (k + 0.5) / 9
            Lk = 0.3 + 0.18 * ((k * 5) % 3)
            b.cyl((s2 * (EAVE - 0.1), RIDGE_Y - (EAVE - 0.1) * tan - Lk / 2 + 0.05, z), 0.06, Lk, SHADE, r2=0.012,
                  segments=5)
        for zf in (z0 - 0.08, z1 + 0.08):                                           # barge boards
            b.box((cx, cy - 0.06, zf), (L, t + 0.26, 0.16), "offwhite", rot=rot_z(ang))
            if s2 > 0:                                                              # a block where they meet
                b.box((0.0, RIDGE_Y + 0.12, zf), (0.42, 0.42, 0.15), "offwhite", rot=rot_z(45))
        for k in range(6):                                                          # icicles under the front one
            xa = 0.6 + (EAVE - 0.9) * (k + 0.5) / 6
            Lk = 0.28 + 0.16 * ((k * 7) % 3)
            yb = RIDGE_Y - xa * tan - 0.17
            b.cyl((s2 * xa, yb - Lk / 2 + 0.04, z0 - 0.08), 0.06, Lk, SHADE, r2=0.012, segments=5)
        for k in range(7):                                                          # lights along the front edge
            xa = 0.35 + (EAVE - 0.5) * k / 6
            bulbs.ball((s2 * xa, RIDGE_Y - xa * tan + 0.05, z0 - 0.2), 0.07, ("lamp_warm", "bowl_red", SHADE)[k % 3])
    b.cyl((0.0, RIDGE_Y + t / cos + 0.12, (z0 + z1) / 2), 0.4, z1 - z0 + 0.4, SNOW, axis="Z", segments=10)  # ridge snow


def _chalet(b, bulbs):
    """Walls, posts, counter, sign board and gables of the Snowflake stall."""
    b.span((-SW - 0.3, 0.0, -SD - 0.45), (SW + 0.3, 0.35, SD + 0.3), "dark_wood")             # the deck
    b.span((-SW - 0.32, 0.35, -SD - 0.47), (SW + 0.32, 0.45, SD + 0.32), SNOW)                # snow on it
    b.span((-SW, 0.45, SD - 0.3), (SW, WALL_TOP, SD), "caramel_wood")                         # back wall
    for sx in (-1, 1):                                                                        # side walls
        xa, xb = (SW - 0.3, SW) if sx > 0 else (-SW, -SW + 0.3)
        b.span((xa, 0.45, -SD + 0.3), (xb, WALL_TOP, SD - 0.3), "caramel_wood")
        b.span((xa, 0.45, -SD), (xb, WALL_TOP, -SD + 0.3), "dark_wood")                          # corner posts
        xo = sx * SW                                                                          # plank lines outside
        for k in range(6):
            y = 0.95 + 0.85 * k
            b.span((xo - 0.02, y, -SD + 0.32), (xo + 0.02, y + 0.06, SD - 0.32), "dark_wood")
    for k in range(6):                                                                        # plank lines inside
        y = 0.95 + 0.85 * k
        b.span((-SW + 0.3, y, SD - 0.32), (SW - 0.3, y + 0.06, SD - 0.3), "dark_wood")
        b.span((-SW + 0.02, y, SD), (SW - 0.02, y + 0.06, SD + 0.02), "dark_wood")             # and outside
    _snowflake(b, 0.0, WALL_TOP + 1.0, SD + 0.17, 0.6, SNOW, d=0.06)                          # the back gable's
    b.span((-SW + 0.3, 0.45, COUNTER_FZ + 0.15), (SW - 0.3, COUNTER_Y - 0.15, -0.9), "caramel_wood")   # the counter
    b.span((-SW - 0.05, COUNTER_Y - 0.15, COUNTER_FZ - 0.05), (SW + 0.05, COUNTER_Y, -0.75), "dark_wood")
    b.span((-SW - 0.07, COUNTER_Y, COUNTER_FZ - 0.07), (SW + 0.07, COUNTER_Y + 0.06, -1.5), SNOW)   # a snow lip
    for k in range(10):
        x = -SW + 2 * SW * (k + 0.5) / 10
        Lk = 0.1 + 0.07 * ((k * 3) % 3)
        b.span((x - 0.1, COUNTER_Y - Lk, COUNTER_FZ - 0.1), (x + 0.1, COUNTER_Y + 0.02, COUNTER_FZ - 0.02), SNOW)
    b.span((-2.6, 0.9, COUNTER_FZ + 0.1), (2.6, 2.6, COUNTER_FZ + 0.16), "pastel_sky")       # the counter's panel
    for k, x in enumerate((-1.8, 0.0, 1.8)):                                                  # snowflakes on it
        _snowflake(b, x, 1.75, COUNTER_FZ + 0.08, 0.6, SNOW, d=0.04, turn=15 * k)
    b.span((-SW, WALL_TOP - 0.85, -SD - 0.2), (SW, WALL_TOP, -SD), "leaf_dark")                          # the sign board
    b.span((-SW, WALL_TOP - 0.95, -SD - 0.26), (SW, WALL_TOP - 0.85, -SD), "offwhite")
    w = text_width("SNOWFLAKES", 0.12)
    b.text("SNOWFLAKES", (w / 2, WALL_TOP - 0.72, -SD - 0.19), 0.12, 0.05, "offwhite", right=(-1, 0, 0))
    for sx in (-1, 1):
        _snowflake(b, sx * 2.85, WALL_TOP - 0.43, -SD - 0.22, 0.28, SNOW, d=0.04)
    tan = math.tan(ROOF_A)                                                                    # gables
    for z, dz in ((-SD - 0.1, 0.2), (SD - 0.1, 0.2)):
        b.fan_z(z, (0.0, RIDGE_Y - 0.02), [(-SW, WALL_TOP), (SW, WALL_TOP)], dz, "caramel_wood")
    b.span((-SW - 0.02, WALL_TOP - 0.05, -SD - 0.24), (SW + 0.02, WALL_TOP + 0.08, SD + 0.02), "offwhite")  # the beam
    for sx in (-1, 1):                                                                        # gable plank lines
        for k in range(1, 4):
            x = sx * SW * k / 4
            yt = RIDGE_Y - abs(x) * tan - 0.1
            b.span((x - 0.03, WALL_TOP + 0.08, -SD - 0.22), (x + 0.03, yt, -SD - 0.2), "dark_wood")
    _snowflake(b, 0.0, WALL_TOP + 1.0, -SD - 0.28, 0.72, SNOW, d=0.08)                        # the big snowflake
    _snowflake(b, 0.0, WALL_TOP + 1.0, -SD - 0.33, 0.32, SHADE, d=0.04, turn=30)
    n = 14                                                                                    # the garland
    for k in range(n + 1):
        t = k / n
        x = -SW + 0.15 + (2 * SW - 0.3) * t
        y = WALL_TOP - 1.12 - 0.3 * 4 * t * (1 - t)
        b.ball((x, y, -SD - 0.12), 0.15, "leaf_dark" if k % 2 else "leaf_green")
        if 0 < k < n and k % 3 == 1:
            b.ball((x, y - 0.25, -SD - 0.16), 0.09, ("bowl_red", "gold_mid", SHADE)[(k // 3) % 3])
        bulbs.ball((x, y + 0.04, -SD - 0.27), 0.05, "lamp_warm")
    for sx in (-1, 1):                                                                        # red bows at its ends
        for s2 in (-1, 1):
            b.box((sx * (SW - 0.15) + s2 * 0.12, WALL_TOP - 1.05, -SD - 0.28), (0.2, 0.15, 0.06), "shirt_red")
        b.box((sx * (SW - 0.15), WALL_TOP - 1.05, -SD - 0.32), (0.08, 0.1, 0.06), "bowl_red")


def _display(b):
    """What the stall swaps Snowflakes for, on the counter: a little snow cat, a cocoa mug, a folded scarf and a
    garland coil; a stool for the shopkeeper behind it."""
    y = COUNTER_Y + 0.06
    x, z = -2.2, -1.3                                                                         # a snow cat
    b.ball((x, y + 0.25, z), 0.27, SNOW, scale=(1.0, 0.95, 0.9))
    b.ball((x, y + 0.66, z - 0.03), 0.21, SNOW)
    for sx in (-1, 1):
        b.cyl((x + sx * 0.12, y + 0.86, z - 0.03), 0.075, 0.15, SNOW, r2=0.01, segments=4)
        b.span((x + sx * 0.08 - 0.03, y + 0.68, z - 0.23), (x + sx * 0.08 + 0.03, y + 0.74, z - 0.19), "fur_charcoal")
    b.cyl((x, y + 0.47, z - 0.02), 0.2, 0.07, "shirt_red", segments=12)
    x = -1.35                                                                                 # cocoa
    b.cyl((x, y + 0.2, -1.3), 0.17, 0.4, "bowl_red", segments=12)
    b.cyl((x, y + 0.39, -1.3), 0.14, 0.03, "choco", segments=12)
    b.ball((x - 0.02, y + 0.44, -1.32), 0.1, SNOW, scale=(1.0, 0.6, 1.0))                     # a marshmallow
    b.span((x + 0.16, y + 0.1, -1.33), (x + 0.28, y + 0.3, -1.27), "bowl_red")               # handle
    x = 2.3                                                                                   # a folded scarf
    for k, sw in enumerate(("shirt_red", "offwhite", "shirt_red", "offwhite", "shirt_red")):
        b.span((x - 0.45, y + 0.06 * k, -1.55), (x + 0.45, y + 0.06 * (k + 1), -1.05), sw)
    b.span((x + 0.3, y - 0.25, -1.62), (x + 0.42, y + 0.3, -1.55), "shirt_red")              # its fringe end
    sx, sy, sz = STOOL                                                                        # the shopkeeper's stool
    b.cyl((sx, 0.45 + (sy - 0.45 - 0.12) / 2, sz), 0.12, sy - 0.45 - 0.12, "dark_wood", segments=8)
    b.cyl((sx, sy - 0.06, sz), 0.6, 0.12, "caramel_wood", segments=14)
    b.cyl((sx, 0.5, sz), 0.4, 0.1, "dark_wood", segments=10)


def _scarf_prop(cat, spec, base, mat):
    """The shopkeeper's scarf: the Snowflake cats' own scarf look, baked into the Head's frame so it rides it."""
    bpy.context.view_layer.update()
    sc = accessories.build_winter_scarf(mat)[0]
    head = next(o for o in cat if o.name.endswith("_Head"))
    part, off, r = accessories.slots(spec, "sit")["WinterScarf"]
    s = spec.get("scale", 1.0)
    base_m = head.matrix_world @ Matrix.Translation(Vector(off) * s) @ Matrix.Scale(s, 4)
    pivot = head.matrix_world.to_translation()
    M = Matrix.Translation(-pivot) @ base_m @ sc.matrix_world
    sc.data.transform(M)                                                            # its primitive log in step
    common.PRIMS[sc.data.name] = [(k, M @ m, sw, ex) for k, m, sw, ex in common.PRIMS.get(sc.data.name, [])]
    sc.matrix_world = Matrix.Translation(pivot)
    sc.name = base + "_Prop"
    sc["rides"] = "Head"
    return sc


def build_snowflake_stall(mat):
    """The Snowflake stall (#1949, release.md section 4a), free in the Town Square during the Winter Cafe event: a
    little wooden chalet with its gable to the street, snow deep on its roof and icicles along every edge, a pine
    green SNOWFLAKES board over the opening, a big snowflake in the gable, an evergreen garland with warm lights and a
    string of coloured lights along the barge boards (`_Bulbs`, lit at night), and on its snowy counter what it swaps
    Snowflakes for. Behind the counter on a stool sits Snow, bigger like the Day Cart's shopkeeper, in the winter
    scarf (`_Cat_Prop`, riding its Head). Pivot at the base centre, the counter (-Z) toward the players; an
    Attachment PromptAnchor before the counter, 3 up. Footprint 7.0 x 4.1 studs, 8.3 tall."""
    b, bulbs = RB(), RB()
    _chalet(b, bulbs)
    _gable_roof(b, bulbs, -SD - 0.6, SD + 0.45)
    _display(b)
    out = [b.finalize(STALL, mat), bulbs.finalize(STALL + "_Bulbs", mat)]
    base = STALL + "_Cat"
    cat = cats.build_cat("SnowflakeStallCat", mat, spec=STALL_CAT, base=base, body="sit")
    prop = _scarf_prop(cat, STALL_CAT, base, mat)
    for ob in cat + [prop]:
        ob.location = ob.location + Vector(RB.p(*STOOL))
    return out + cat + [prop]


def stall_prompt_attachment():
    """(object suffix, Attachment name, Blender 4x4) for rbx_export: PromptAnchor before the stall's counter."""
    return (STALL, "PromptAnchor", Matrix.Translation(Vector(RB.p(*STALL_PROMPT))))


ASSETS = {
    "CatCafe_Decor_SnowyCatTree": (build_snowy_cat_tree, 2500),
    "CatCafe_Decor_CocoaStand": (build_cocoa_stand, 3000),
    "CatCafe_Decor_SnowCatStatue": (build_snow_cat_statue, 2000),
    "CatCafe_Decor_WinterGarland": (build_winter_garland, 3000),
    "CatCafe_Plot_SignSnowyBoard": (build_snowy_board, 3000),
    "CatCafe_Plot_WinterSnow": (build_cafe_snow, 4000),
    STALL: (build_snowflake_stall, 7000),
}
