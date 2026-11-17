---
name: cat-cafe-bigger-areas
description: F81 town layout v3.2 (Derek 2026-10-28 01:42): side areas 4x floor with winding walks, solid bridges, near and deep spawn zones
metadata:
  type: project
---

Derek 01:42: "expand all areas on the side to at least 4x the size", "and the walking should feel longer", and the Sewer bridge "needs some way of getting up and also shouldn't be able to juts walk through it". Design PR #440, town-layout-v3.md section 8.

- Gates do not move (the compass from F77 stays). Each area grows away from the town:
  - Park 160 x 120 at (0, -186)
  - Neighbourhood 280 x 280 at (0, 266)
  - Woods 240 x 240 at (-215, 0)
  - Sewer 180 x 180 at (185, 0)
  - GroundSize 880
- Main paths wind about 1.6x the straight distance. Gate to far wall takes 10 to 23 s on foot.
- Raised walkways have steps (1 stud rise at most) or ramps (30 degrees at most) at both ends. Bridges and railings collide, and water is crossed only on bridges.
- Spawn points: 40, 72, 64 and 52, tagged near or deep. Epic and rarer strays spawn deep only. Traps double.
- Until Model-Agent's rebuilt sets land, Layout keeps each old set at its v3.1 place (a setCenter separate from the area center).
- Built (2026-10-28): Park #467, Woods #474 (CatCafe_Woods_SetV32, trap rotY = set turn + piece turn). #475 (review): zone "rare" for the Great Oak top (only Rare+ there, Rare+ go first; odds unchanged) and a "tree" trap up the tree house branch. Sewer and Neighbourhood sets still to come, with new set names.

**Why:** cramped with many players, and the walks felt short.
**How to apply:** new area art and spawn spots use these footprints. Related: [[cat-cafe-town-layout-v3]], [[cat-cafe-economy-pace]].
