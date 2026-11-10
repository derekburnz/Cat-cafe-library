"""Cafe Event picture (#2488, launch-ops step 2): the Experience Event thumbnail, 16:9.
A rainbow Mythical (Wisp) leaping, a golden cat and a lucky cat with tips and fish coins, balloons behind: what a
Cafe Party gives (rainbow/golden/lucky days, money, rare cats).
Run: /home/user/.venv-bpy/bin/python render_event.py party [--preview]"""
import os

_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "render_ads.py")).read()
exec(_src.split("_src2 = open")[0])

E_CAM = tuple(float(v) for v in os.environ.get("E_CAM", "-0.6,-11.5,2.4").split(","))
E_LOOK = tuple(float(v) for v in os.environ.get("E_LOOK", "-0.6,0,2.2").split(","))


def shot_party():
    pose = dict(LEAP, parts=dict(LEAP["parts"], Head=(-14, 0, -30)))
    hero = leaping("Wisp", (1.15, -0.4, 0.45), rot=52, pitch=20, roll=4, pose=pose)
    body = [o for o in hero if not o.name.startswith("_s_mouth")]
    head_c, _, hhi = centre(hero, "_Head")
    tail_c, _, _ = centre(hero, "_Tail")
    rainbow_coat(body, tuple(head_c + Vector((0, 0, 0.5))), tuple(tail_c), bands=1.0, glow=0.5)
    gold = place("Cat_Tabby_Gold_Sit", (-1.6, 0.3, 0), 18, 1.15)
    place("Prop_TipPile", (-0.6, -1.3, 0), 20, 1.1)
    place("Prop_FishCoin", (-3.5, -1.2, 0.0), -20, 0.4)
    place("Prop_FishCoin", (0.4, -1.9, 0.0), 30, 0.36)
    place("Lawn_BalloonBunch", (-4.3, 1.8, 0), 10, 0.85)
    catcher()
    softboxes(3.0, (1.0, 0.95, 0.88))
    lights_around((0, 0, 1.6), key=320, fill=130, rim=420, warm=(1.0, 0.94, 0.85), r=7)
    camera(E_CAM, E_LOOK, lens=40)
    render("party_16x9", RES, world=(1.0, 0.93, 0.85), world_strength=0.45)
    mask_render("party_mask_16x9", hero)
    points(os.path.join(OUT, "party_16x9.json"), {"head_top": (head_c.x, head_c.y, hhi.z)})


for s in (args or ["party"]):
    {"party": shot_party}[s]()
