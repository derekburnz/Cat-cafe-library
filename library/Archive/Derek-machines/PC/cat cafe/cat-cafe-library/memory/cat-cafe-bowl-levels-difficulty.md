---
name: cat-cafe-bowl-levels-difficulty
description: Cat Cafe F82 bowl levels, F83 harder catching by rarity, stuck cat poses and seated customers (2026-10-28): module names and contracts
metadata:
  type: project
  modified: 2026-10-28T12:58:45.605Z
---

F82 bowl levels (server #548 merged 12:54, UI #553 by UI-Engineer, published together): shared/Bait.luau has oddsFor(odds, bowlLevel) (BowlLuck share of each rarity moves up one, Mythical keeps its own), waitSeconds(level, bigBowl, night?) and bowlName (Bait, Comfy, Fancy, Deluxe, Royal Bowl). lure_bowl max 5, level n needs Tier n. Config.BigBowlLureWaitSeconds is left over and gets dropped once #553 is in.

F83 harder catching (#550): Catalog.rarities[r].catchWindow 0.9 Common to 0.5 Mythical. Circles.windowsFor(net, rarity) is what the server judges and sends in CatchSchedule; Circles.windows stays the plain net (QA's Pace.spec helper relies on that). Config.RescueBarSpeed and RescueZoneWidth are by rarity; Rescue.newAttempt(challenge, rarity) scales the tree circle.

Stuck poses (#554): Layout.stuckPoses for prop traps and Layout.setStuckPoses by TrapType for traps built into area sets, numbers from Animation-Engineer's stuck-placements.md.

Seated customers (#555): CustomerController swaps in CatCafe_NPC_Customer_<V>_Sit on the chair's pivot; looks A to F plus Rich.

2026-10-28 12:50: the auto mode permission check blocked the Gameplay-Engineer adding the `automerge` label (reason "Merge Without Review") on reviewed PRs. enable_pr_auto_merge still works while checks are pending; a "clean" PR then waits on Derek's Merge.

**Why:** UI, QA and Review threads build against these names, and the merge block changes how reviewed PRs land.
**How to apply:** check live code first; see [[cat-cafe-bait-dealer]], [[cat-cafe-economy-pace]].
