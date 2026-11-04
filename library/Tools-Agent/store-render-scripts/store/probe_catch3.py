import os, sys
sys.argv = [sys.argv[0], "--preview"]
_s = open("render_store3.py").read().split("SHOTS3 = ")[0]
exec(_s)
hero = leaping("Balloon", (-0.6, 0, 0), rot=-55, pitch=20, roll=-4)
for o in hero:
    lo, hi = wbounds([o])
    print(o.name, tuple(round(x, 2) for x in lo), tuple(round(x, 2) for x in hi))
c, lo, hi = centre(hero)
bag = Vector((hi.x + 0.45, c.y + 0.9, hi.z + 0.35))
d = Vector((-0.45, 0.3, -0.6)).normalized()
net = aim_place("Item_Net_L4", bag - d * 4.6, bag, scale=0.9)
for o in net:
    lo2, hi2 = wbounds([o])
    print("NET", o.name, tuple(round(x, 2) for x in lo2), tuple(round(x, 2) for x in hi2))
