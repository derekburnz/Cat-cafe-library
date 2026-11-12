import sys
sys.path.insert(0, "/home/user/Cat-Cafe/assets/cat-cafe/blender")
sys.argv = [sys.argv[0]]
import os
import icons, common
icons.SIZE = 1024
icons.OUT = sys.path[0] and os.path.join(os.path.dirname(os.path.abspath(__file__)), "big")
common.reset_scene()
mat = common.palette_material(os.path.join(icons.ROOT, "assets", "cat-cafe", "exports", "CatCafe_Palette.png"))
for n in ("Mouse", "MouseHit", "GoldMouse", "Kitten", "KittenAwake", "Hole", "HoleFront", "Paw", "PawBop", "Heart", "Cheese", "Dust", "Backdrop"):
    name = "CatCafe_Icon_Arcade_" + n
    b = icons.ICONS[name]
    if b[2]:
        icons.ICONS[name] = (b[0], b[1], b[2] * 2) + tuple(b[3:])
    print(icons.render_icon(name, mat), flush=True)
