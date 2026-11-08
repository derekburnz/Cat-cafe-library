---
name: cat-cafe-gold-and-placement
description: Shiny renamed gold (2026-10-27, PR #181) save and model-name contract, and the placement audit (PRs #190, #200): placeholder pivot rule, station spots, For Rent counter
metadata:
  type: project
  modified: 2026-10-27T14:25:38.830Z
---

**Gold rename** (Derek 2026-10-27 13:18), PRs #181, #189, #191, #192 merged.
- Variant "gold", model attribute "Gold", profile goldCollection, Config Gold*, Catalog.goldModelName gives CatCafe_Cat_<Name>_Gold, telemetry gold_found.
- ProfileSchema.VERSION 4: v3 saves load "shiny" as gold and shinyCollection as goldCollection. Old servers refuse newer saves (S31).
- AssetRegistry.cloneCat tries _Gold then the base cat.

**Placement audit** (Derek 13:20 "models sinking"), #190 and #200 merged.
- Placeholders put the base-centre origin on primary.PivotOffset; Model.WorldPivot is ignored when a PrimaryPart is set.
- Counter top fits only barista_1 (-0.2, 3, 11.45); barista_2 and _3 stand on the floor at (±5.2, 0, 11). Entertainers on the CatTree sit point.
- Empty plots hide plot.counter while Dressing/ForRent shows.
- Park rescue tree stuck pose: across the branch at (-2.35, 3.96, 0), identity rotation (manifest matches since #199).
- Alley BACK_SLOTS start at -84.2 so the first back clears the Woods and Sewer gates.

**How to apply:** the automerge script can skip its own merge (seen on #190): merge by hand on green CI. To re-audit, place model.json part boxes at Layout values dumped through a scratch spec and report overlaps over 0.05 studs. Related: [[cat-cafe-rewards-build]], [[cat-cafe-asset-pipeline]].
