# Snowy Mountain (Tier 8) cafe station spots (Model-Agent, 2026-11-13 21:15 UTC)

Fit: `stations_fit_tier8.py` (the Tier 6/7 fit with the Tier 7 and 8 beds and the third cat tree added). Map: `tier8-spots.png`.
The cafe is nearly full at Tier 8: these four are the only free places left that are big enough.

| Spot | x, y, z | rotY | Clear by | Note |
|---|---|---|---|---|
| barista_5 | 9.25, 0, 12.0 | 0 | 0.95 to nap spot 4 | beside the oven, right of barista_3, faces into the room |
| greeter_4 | -6.6, 0, -12.5 | -55.7 | 0.8 to decor spot 1 | mirror of greeter_3, turned to the door (greeterSlot's rule) |
| waiter_7 | 17.75, 0, -1.75 | 0 | 1.06 to bed_4 | between table 4's outer chair and the Park bench |
| entertainer_4 | cat 17.25, 4.47, -14.1; tree 16.75, 0, -14.5 | 180 (both) | tree 0.7 to the wall | the fourth cat tree, front right corner by the window, turned to face into the room |

The cat sits on the tree's sit point (-0.5, 4.47, -0.4 from its pivot, as for entertainer_3), turned 180 with the tree, so it is +0.5, +0.4 from the tree here. If spotFurniture cannot take rotY, use tree 16.75, 0, -14.5 and cat 16.25, 4.47, -14.9 unturned (the cat then faces the window).
Gameplay wires these: `Layout.plot.spots`, `spotFurniture.entertainer_4`, and the Catalog rows (tier, pass-only) per
Design-Agent's Tier 8 spec. Nothing goes live before the 22:00 UTC restart; a Studio look at a Tier 8 cafe after.
