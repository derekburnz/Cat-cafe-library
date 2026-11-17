---
name: cat-cafe-f100-camp-extras-hooks
description: Model-Agent's F100 camp extras models (PR #750) and where Gameplay-Engineer places them, as relayed 2026-11-02 08:03 UTC
metadata:
  type: project
  modified: 2026-11-02T08:03:41.677Z
---

F100 camp extras (camp-extras.md section 4), models in Model-Agent PR #750: CatCafe_Camp_Park_PicnicBasket, CatCafe_Camp_Neighbourhood_YardSale, CatCafe_Camp_Woods_FishPond, CatCafe_Camp_Sewer_LostFound.

- Pivot at base centre on the camp ground, front -Z toward the camp, no turn; placed in area space like the camp set (same CFrame as the set, at these points).
- Layout.camps[area].campExtra spots (beside the way out, across from the Index Board): Park (23, -65.5), Neighbourhood (26, -145.5), Woods (21.5, -125), Sewer (20, -94.5).
- Each has Attachment PromptAnchor 1.5 up in front; measure CampExtraRangeStuds from it.
- VFX points: Steam (thermos), FishJump (pond water), Drip (Lost and Found pipe).
- Animation parts: _Sign_Swing (yard sale, sway about Z), _Rod (pond, cast about X), _Fish (under water), _Lid (Lost and Found, rattle about X). Pond _Water is walk-through.
- Sound wants Moments.CampExtraCollect Signal<string, Vector3> (see [[cat-cafe-engineer-contracts]]).
- Animation-Engineer (08:17): fire Moments.CampExtraCollect(extraId, position) on the collecting client ("pond" lands the fish, "lostFound" lets the prize out); fire Moments.CampExtrasState(state) on every CampExtrasState remote, with the Lost and Found count at state.lostFound.held (lid rattles while above 0). Review-Agent 08:57: client #757 (merged) accepts state.lostFound as a count or a table with held. It finds models by child names ending _FishPond_Rod and _LostFound_Lid under Workspace.World.

**Why:** F100 is later in the queue ([[cat-cafe-gameplay-engineer-queue]]); the relay would otherwise be lost.
**How to apply:** use these when building F100; tell Model-Agent, VFX, Animation and Sound the PR number.
