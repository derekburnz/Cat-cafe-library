---
name: cat-cafe-nap-beds-fit
description: Model-Agent's 2026-11-02 13:17 fit for cat beds under the four cafe nap spots (Derek's "cats sleep on the floor" ask), plot space
metadata:
  type: project
  modified: 2026-11-02T13:17:49.553Z
---

Derek's small ask "cats sleep on the floor: default beds in corners and sides". Gameplay-Engineer builds: a CatCafe_Furniture_CatBed at each nap spot from Tier 1, the resting cat on the bed's Sleep point.

Model-Agent's fit (plot space x, z, rotY; 0 clashes with a 0.15 margin against shell, window frames, Interior, Tier1-5 dressing, back door, the six F79 beds, eight decor spots, both cat trees, tables and chairs, fish tank, Index pieces, oven and the station cats):
- nap 1: (-6.6, -12.1, 180), under the front window left of the door (moved: the front left corner had no room)
- nap 2: (14.9, -9.9, 135), front right window corner
- nap 3: (15.5, 3.5, 90), right wall beside the right cat tree (same point)
- nap 4: (11, 10, 0), counter's right end, a stud forward of the old point (it met decor spots 5 and 8)
Turns face each bed's front dip into the room (like F79 beds), so cats face the room.

Sleep point: the bed's Sleep Attachment, 0.36 above the floor (cushion top), 0.05 behind centre. A sitting cat (_Sit) puts its pivot on it; a lying cat (body A, sleep or loaf pose) pivots on it then applies the pose's lift_roblox (0, -0.31, 0) x Scale, same as the F79 bed.at path. Cushion 1.84 across inside the rim.

**Why:** relayed by Model-Agent; would be lost with the thread.
**How to apply:** update Layout.plot.napSpots to these points (rotY as given) and build the beds in WorldBuilder; queue [[cat-cafe-gameplay-engineer-queue]].
