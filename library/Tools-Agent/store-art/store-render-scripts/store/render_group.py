"""Creampuff Games group art (Derek 2026-11-03 00:05): the emblem (a cream cat face) and the cover photo cats.

Run: ../.venv-bpy/bin/python render_group.py [gemblem] [gcover] [--samples N]
"""

import os

_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "render_store.py")).read()
exec(_src.split("\ndef shot_peek")[0])


def shot_gemblem():
    """One cream cat face, big and friendly, ears inside the frame so a round crop keeps them."""
    place("Cat_Cream_Sit", (0, 0, 0), -8)
    lights_around((0, -0.5, 1.25), key=230, fill=95, rim=230, r=4)
    camera((0.25, -3.75, 1.3), (0, -0.35, 1.0), lens=50)
    render("gemblem_1x1", (1024, 1024))


def shot_gcover():
    """Cats in two groups with room between for the name: Cream and Blossom left, Ginger, Tuxedo and Calico
    right, sitting on one floor line."""
    row = [("Cat_Blossom_Sit", -4.45, 0.9, 25, 1.05), ("Cat_Cream_Sit", -3.05, -0.3, 18, 1.15),
           ("Cat_Ginger_Sit", 3.0, -0.3, -16, 1.12), ("Cat_Tuxedo_Sit", 4.25, 0.6, -24, 1.0),
           ("Cat_Calico_Sit", 5.3, 1.4, -32, 0.98)]
    for n, x, y, r, s in row:
        place(n, (x, y, 0), r, s)
    softboxes(3.0)
    lights_around((0, 0, 1.2), key=520, fill=210, rim=440, r=8)
    camera((0.0, -15.8, 1.25), (0.0, 0, 1.05), lens=50)
    render("gcover_wide", (2880, 912))


SHOTSG = {"gemblem": shot_gemblem, "gcover": shot_gcover}
for s in (args or list(SHOTSG)):
    if s in SHOTSG:
        SHOTSG[s]()
        clear()
