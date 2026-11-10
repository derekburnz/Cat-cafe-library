"""Signature props for the themed cats (Derek, 2026-10-27: "a little hat or glasses and call it nerd cat").

Every Rare, Epic, Legendary and Mythical cat is a themed character with one prop (names and slots agreed with the
game-designer, data-model section 3). A prop is its own accessory, `CatCafe_Accessory_<Prop>`, pivoted at its slot,
so it survives a cat mesh swap: the cat model carries an Attachment `Prop` there and a `PropSlot` attribute.

Slots (part, offset local to that part's pivot, Blender axes; the same in every pose because they ride the part):
  Face  the Head, just in front of the eyes (accessories.ATTACH["Glasses"])
  Head  the Head, top centre (accessories.ATTACH["Hat"])
  Back  the Body, top of the back between the shoulders
A prop takes its slot, and the role outfit piece in that slot stays off while the cat works (Head drops the role
hat, Back drops the Entertainer's cape, Face never clashes).
"""

import math

from common import Builder

# cat -> (prop, slot)
THEMES = {
    "Calico": ("EyePatch", "Face"),          # Pirate Cat
    "Tortie": ("Guitar", "Back"),            # Rocker Cat
    "Sphynx": ("Headphones", "Head"),        # DJ Cat
    "MaineCoon": ("BanditMask", "Face"),     # Bandit Cat
    "Void": ("NinjaBand", "Head"),           # Ninja Cat
    "Midnight": ("WizardHat", "Head"),       # Wizard Cat
    "Siamese": ("NerdGlasses", "Face"),      # Nerd Cat
    "Bengal": ("SafariHat", "Head"),         # Explorer Cat
    "Ragdoll": ("Nightcap", "Head"),         # Sleepy Cat
    "Persian": ("TopHat", "Head"),           # Fancy Cat
    "Blossom": ("FairyWings", "Back"),       # Fairy Cat
    "Aurora": ("AstroHelmet", "Head"),       # Astro Cat
}

SLOTS = {
    "Face": ("Head", (0.0, -0.57, 0.2)),
    "Head": ("Head", (0.0, -0.18, 0.5)),
    "Back": ("Body", (0.0, 0.0, 1.13)),
}

EYE_X = 0.2           # eye centres either side of the face
HEAD_TOP_TO_CENTRE = -0.32


def _x(deg):
    return (math.radians(deg), "X")


def _y(deg):
    return (math.radians(deg), "Y")


def _z(deg):
    return (math.radians(deg), "Z")


def build_eye_patch(mat):
    """Pirate: a black patch over the right eye (screen left) on a strap across the forehead."""
    b = Builder()
    b.box((-EYE_X, -0.03, 0.0), (0.3, 0.05, 0.3), "fur_black")
    b.box((0.06, -0.01, 0.17), (0.62, 0.03, 0.06), "fur_black", bevel=False, rot=_y(-24))
    for sx in (-1, 1):
        b.box((sx * 0.42, 0.3, 0.12 if sx < 0 else 0.26), (0.03, 0.62, 0.06), "fur_black", bevel=False)
    b.box((-EYE_X + 0.06, -0.06, 0.06), (0.06, 0.02, 0.06), "bowl_red", bevel=False)              # a red skull dot
    return [b.finalize("CatCafe_Accessory_EyePatch", mat)]


def build_guitar(mat):
    """Rocker: a mini red electric guitar slung across the back, neck toward the head."""
    b = Builder()
    r = _z(30)
    b.box((0.12, 0.25, 0.08), (0.42, 0.34, 0.08), "shirt_red", rot=r)                            # body
    b.box((0.18, 0.2, 0.13), (0.2, 0.14, 0.02), "offwhite", bevel=False, rot=r)                   # pickguard
    b.box((-0.12, -0.2, 0.09), (0.08, 0.62, 0.05), "dark_wood", bevel=False, rot=r)               # neck
    b.box((-0.3, -0.52, 0.09), (0.14, 0.16, 0.05), "fur_black", bevel=False, rot=r)               # head stock
    for sx in (-1, 1):                                                                            # strap
        b.box((sx * 0.47, 0.02, -0.18), (0.04, 0.08, 0.4), "fur_black", bevel=False)
    return [b.finalize("CatCafe_Accessory_Guitar", mat)]


def build_headphones(mat):
    """DJ: big pink cups over the ears and a band over the head, behind the ears."""
    b = Builder()
    for sx in (-1, 1):
        b.box((sx * 0.45, 0.12, -0.3), (0.12, 0.3, 0.3), "neon_pink")                            # cups
        b.box((sx * 0.52, 0.12, -0.3), (0.04, 0.2, 0.2), "sign_teal", bevel=False)               # cup caps
        b.box((sx * 0.45, 0.12, -0.06), (0.06, 0.08, 0.2), "fur_black", bevel=False)             # arms
        b.box((sx * 0.33, 0.12, 0.08), (0.24, 0.08, 0.06), "fur_black", bevel=False, rot=_y(-sx * 35))
    b.box((0, 0.12, 0.15), (0.42, 0.08, 0.06), "fur_black", bevel=False)                          # band top
    return [b.finalize("CatCafe_Accessory_Headphones", mat)]


def build_bandit_mask(mat):
    """Bandit: a black eye mask with holes for the eyes and two ties flying out at the back."""
    b = Builder()
    for z in (0.16, -0.15):
        b.box((0, -0.02, z), (0.86, 0.04, 0.06), "fur_black", bevel=False)                       # above, below the eyes
    b.box((0, -0.02, 0.0), (0.14, 0.04, 0.26), "fur_black", bevel=False)                          # bridge
    for sx in (-1, 1):
        b.box((sx * 0.38, -0.02, 0.0), (0.1, 0.04, 0.3), "fur_black", bevel=False)               # outer sides
        b.box((sx * 0.43, 0.3, 0.02), (0.03, 0.6, 0.1), "fur_black", bevel=False)                # band round the head
    for sx, a in ((-1, 25), (1, -20)):
        b.box((sx * 0.12, 0.75, -0.02), (0.08, 0.32, 0.03), "fur_black", bevel=False, rot=_z(a))  # ties at the back
    return [b.finalize("CatCafe_Accessory_BanditMask", mat)]


def build_ninja_band(mat):
    """Ninja: a red headband round the forehead with a metal plate, two tails trailing behind."""
    b = Builder()
    z = -0.12
    b.box((0, -0.36, z), (0.84, 0.04, 0.1), "shirt_red", bevel=False)                             # front
    b.box((0, -0.385, z), (0.3, 0.02, 0.09), "metal", bevel=False)                                # plate
    b.box((0, -0.39, z), (0.1, 0.01, 0.03), "fur_black", bevel=False)                             # its mark
    for sx in (-1, 1):
        b.box((sx * 0.42, 0.0, z), (0.04, 0.74, 0.1), "shirt_red", bevel=False)                  # sides
    b.box((0, 0.37, z), (0.84, 0.04, 0.1), "shirt_red", bevel=False)                              # back
    b.box((0, 0.42, z), (0.12, 0.08, 0.12), "shirt_red", bevel=False)                             # knot
    for sx, a in ((-1, 30), (1, -15)):
        b.box((sx * 0.08, 0.66, z - 0.12), (0.08, 0.5, 0.03), "shirt_red", bevel=False, rot=_z(a))   # tails
    return [b.finalize("CatCafe_Accessory_NinjaBand", mat)]


def build_wizard_hat(mat):
    """Wizard: a tall violet cone with a bent tip, gold band, wide brim and sparkle stars."""
    b = Builder()
    b.cyl_base((0, 0, 0), 0.46, 0.05, "aurora_violet", segments=14, bevel=False)                 # brim
    b.cyl_base((0, 0, 0.05), 0.3, 0.07, "rarity_legend", segments=12, bevel=False)                # band
    layers = [(0.12, 0.3, 0.22, 0.0), (0.34, 0.22, 0.14, 0.02), (0.56, 0.14, 0.07, 0.06)]
    for z, r1, r2, dx in layers:
        b.cyl_base((dx, 0, z), r1, 0.22, "aurora_violet", segments=12, radius2=r2, bevel=False)
    b.box((0.13, 0, 0.82), (0.16, 0.08, 0.08), "aurora_violet", bevel=False, rot=_y(40))          # bent tip
    for (x, y, z) in ((0.0, -0.26, 0.25), (0.14, -0.17, 0.47), (-0.12, -0.18, 0.4), (0.08, -0.12, 0.66)):
        b.box((x, y, z), (0.07, 0.03, 0.07), "sparkle", bevel=False, rot=_y(45))                 # stars
    return [b.finalize("CatCafe_Accessory_WizardHat", mat)]


def build_nerd_glasses(mat):
    """Nerd: big round black glasses, tape on the bridge, lenses a pale glass blue."""
    b = Builder()
    for sx in (-1, 1):
        b.ring((sx * EYE_X, -0.02, 0.0), 0.2, 0.06, 0.05, "fur_black", segments=12, bevel=False, rot=_x(90))
        b.cyl((sx * EYE_X, -0.01, 0.0), 0.15, 0.02, "fish_belly", segments=12, bevel=False, rot=_x(90))
        b.box((sx * 0.4, 0.3, 0.03), (0.04, 0.62, 0.05), "fur_black", bevel=False)              # arms
    b.box((0, -0.03, 0.02), (0.08, 0.04, 0.05), "fur_black", bevel=False)                         # bridge
    b.box((0, -0.06, 0.02), (0.07, 0.02, 0.09), "offwhite", bevel=False)                          # tape
    return [b.finalize("CatCafe_Accessory_NerdGlasses", mat)]


def build_safari_hat(mat):
    """Explorer: a khaki pith helmet with a brown band and a wide brim."""
    b = Builder()
    b.cyl_base((0, 0, 0), 0.44, 0.04, "treat_tan", segments=14, bevel=False)                      # brim
    b.cyl_base((0, 0, 0.04), 0.31, 0.06, "dark_wood", segments=12, bevel=False)                   # band
    b.sphere((0, 0, 0.08), 0.31, "treat_tan", segments=12, rings=6, scale=(1, 1, 0.75))          # dome
    b.box((0, 0, 0.32), (0.08, 0.08, 0.04), "dark_wood", bevel=False)                             # button
    return [b.finalize("CatCafe_Accessory_SafariHat", mat)]


def build_nightcap(mat):
    """Sleepy: a striped nightcap that flops over to one side, a fluffy pom on the end."""
    b = Builder()
    b.cyl_base((0, 0, 0), 0.32, 0.08, "offwhite", segments=12)                                    # cuff
    steps = [((0.0, 0.0, 0.08), 0.28, "shirt_blue"), ((0.06, 0.0, 0.24), 0.22, "fish_belly"),
             ((0.16, 0.0, 0.36), 0.16, "shirt_blue"), ((0.3, 0.0, 0.42), 0.11, "fish_belly"),
             ((0.44, 0.0, 0.4), 0.08, "shirt_blue")]
    for c, r, sw in steps:
        b.cyl_base(c, r, 0.16, sw, segments=10, radius2=r * 0.8, bevel=False)
    b.ico((0.58, 0.0, 0.38), 0.1, "offwhite", subdivisions=1)                                     # pom
    return [b.finalize("CatCafe_Accessory_Nightcap", mat)]


def build_top_hat(mat):
    """Fancy: a black top hat with a lilac band, and a gold monocle on a chain over the right eye. Built for the
    Persian, whose flat face sits 0.12 further back than the others."""
    b = Builder()
    b.cyl_base((0, 0, 0), 0.34, 0.04, "fur_black", segments=14, bevel=False)                      # brim
    b.cyl_base((0, 0, 0.04), 0.22, 0.08, "pastel_lilac", segments=12, bevel=False)                # band
    b.cyl_base((0, 0, 0.12), 0.22, 0.3, "fur_black", segments=12)                                 # crown
    mx, my, mz = -EYE_X, -0.39 + 0.12, -0.32                                                       # right eye, Persian face
    b.ring((mx, my - 0.03, mz), 0.15, 0.04, 0.03, "rarity_legend", segments=12, bevel=False, rot=_x(90))
    b.cyl((mx, my - 0.02, mz), 0.11, 0.01, "fish_belly", segments=12, bevel=False, rot=_x(90))
    for k in range(4):                                                                            # chain
        b.box((mx - 0.12 - 0.05 * k, my - 0.02 + 0.03 * k, mz - 0.12 - 0.07 * k), (0.03, 0.03, 0.05), "rarity_legend",
              bevel=False)
    return [b.finalize("CatCafe_Accessory_TopHat", mat)]


def build_fairy_wings(mat):
    """Fairy: two pairs of see-through wings rising from the back, sparkle edges (glass is see-through in Studio)."""
    wings, edge = Builder(), Builder()
    for sx in (-1, 1):
        for (y, w, h, tilt) in ((-0.12, 0.5, 0.62, 55), (0.22, 0.38, 0.42, 65)):
            r = _y(sx * tilt)
            cx = sx * math.sin(math.radians(tilt)) * h / 2
            cz = math.cos(math.radians(tilt)) * h / 2 + 0.05
            wings.box((cx, y, cz), (0.03, w, h), "glass", bevel=False, rot=r)
            ex = sx * math.sin(math.radians(tilt)) * h
            ez = math.cos(math.radians(tilt)) * h + 0.05
            edge.box((ex, y, ez), (0.06, w * 0.6, 0.06), "sparkle", bevel=False)
    edge.box((0, 0.05, 0.03), (0.12, 0.4, 0.06), "nose_pink", bevel=False)                        # where they join
    return [edge.finalize("CatCafe_Accessory_FairyWings", mat), wings.finalize("CatCafe_Accessory_FairyWings_Glass", mat)]


def build_astro_helmet(mat):
    """Astro: a glass bubble round the whole head with a little antenna; glass is see-through in Studio."""
    bubble, trim = Builder(), Builder()
    c = (0, 0, HEAD_TOP_TO_CENTRE)
    bubble.sphere(c, 0.7, "glass", segments=14, rings=8)
    trim.box((0.0, 0.0, HEAD_TOP_TO_CENTRE + 0.7), (0.05, 0.05, 0.22), "metal", bevel=False)      # antenna
    trim.ico((0.0, 0.0, HEAD_TOP_TO_CENTRE + 0.86), 0.06, "neon_pink", subdivisions=1)
    trim.ring((0, 0, HEAD_TOP_TO_CENTRE - 0.38), 0.6, 0.08, 0.08, "metal", segments=14, bevel=False)   # rim at the jaw
    return [trim.finalize("CatCafe_Accessory_AstroHelmet", mat), bubble.finalize("CatCafe_Accessory_AstroHelmet_Glass", mat)]


ASSETS = {
    "CatCafe_Accessory_EyePatch": (build_eye_patch, 300),
    "CatCafe_Accessory_Guitar": (build_guitar, 300),
    "CatCafe_Accessory_Headphones": (build_headphones, 300),
    "CatCafe_Accessory_BanditMask": (build_bandit_mask, 300),
    "CatCafe_Accessory_NinjaBand": (build_ninja_band, 300),
    "CatCafe_Accessory_WizardHat": (build_wizard_hat, 400),
    "CatCafe_Accessory_NerdGlasses": (build_nerd_glasses, 400),
    "CatCafe_Accessory_SafariHat": (build_safari_hat, 400),
    "CatCafe_Accessory_Nightcap": (build_nightcap, 400),
    "CatCafe_Accessory_TopHat": (build_top_hat, 400),
    "CatCafe_Accessory_FairyWings": (build_fairy_wings, 300),
    "CatCafe_Accessory_AstroHelmet": (build_astro_helmet, 600),
}
