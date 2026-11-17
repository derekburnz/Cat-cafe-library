---
name: cat-cafe-f96-bellhop-hooks
description: Model-Agent's F96 Bellhop Cat model names, stand attachments and placement (PR #708, held for Derek's OK) that Gameplay-Engineer builds F96 against
metadata:
  type: project
  modified: 2026-11-02T05:07:46.026Z
---

Model-Agent 2026-11-02 05:07 UTC, PR #708 (held for Derek's OK; names are fixed, build against them):

- Cat: catalog id `bellhop_cat` maps to CatCafe_Cat_BellhopCat and its _Sit twin through Catalog.catModelName. No _Gold models exist, so never ask for one. PropSlot = Head (the cap), so at work the role hat stays off; PropSlot2 = Face (the collar), so role body pieces stay on.
- Stand: CatCafe_Street_BellhopStand, tagged BellhopStand by the exporter. Pivot at base centre, sign (-Z) toward the street. Round dais 9.2 across, 7.7 tall. Attachments: PromptAnchor (front of the dais, 3 studs up) and CatSeat (the cat's pivot on the suitcase).
- The display cat is baked into the stand at 1.5x as `_Cat_<Piece>`, like the Codes Cat. Dais and cart collide; the sign's `_Bulbs` light at night.
- Spec spot: the plaza between the Codes Cat and the Spin Wheel.

**Why:** F96 is next in the Gameplay-Engineer queue after F97; a new thread would not have this relay.
**How to apply:** build F96 against these names; tell Model-Agent the PR number when it opens. Related: [[cat-cafe-gameplay-engineer-queue]], [[cat-cafe-engineer-contracts]].

Animation-Engineer 05:23 UTC, PR #712: plays the Bellhop Cat's happy hop when this client gets `StarterCatResult(ok)` with ok == true (hooked via Context.whenRemote, so the remote may land later), from the nearest BellhopStand within 20 studs of the claimer; only the claimer sees it. Reads: tag BellhopStand (only stands under Workspace), attribute `CatId = "bellhop_cat"` on the station model (ring, tip, bow, sleepy cap), `Presets.bellhop.sitModel = "CatCafe_Cat_BellhopCat_Sit"`. Build F96 with remote name StarterCatResult and catalog id bellhop_cat, or tell Animation-Engineer what differs.
