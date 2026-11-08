---
name: cat-cafe-f85-long-areas
description: F85 long wild areas, Model-Agent's model PRs and the Layout numbers the Gameplay-Engineer switch needs (Park #799, Neighbourhood #810)
metadata:
  type: project
  modified: 2026-11-02T12:15:48.717Z
---

F85 makes the wild areas long. Model-Agent ships models per area; Gameplay-Engineer switches Layout/Config to them (one PR per area or together). Pattern: a set suffix field on Layout's area for the F85 model names; spots and traps come from Model-Agent's manifest (exports/area-sets.md has the full lists).

Park (#799 models; switch #816 merged 11-02): ParkWidth 120, ParkDepth 310, openingHalfWidth 12; CatCafe_Park_SetF85, CatCafe_Camp_ParkF85, CatCafe_Park_GateF85, CatCafe_Park_NightFenceF85 (24 wide), CatCafe_Park_BackdropF85; spots and traps in #799's body. Picnic Basket camp extra to (19, -160.5) set space (flower bed moves to 26, -159).

Neighbourhood (#810 merged; switch PR #817 in review 11-02 12:45): NeighbourhoodWidth 180, NeighbourhoodDepth 430, openingHalfWidth 12; CatCafe_Neighbourhood_SetF85 (set CFrame), CatCafe_Camp_NeighbourhoodF85 (set CFrame), CatCafe_Neighbourhood_GateF85 (gate z -215 set space), CatCafe_Neighbourhood_NightFenceF85 (gate pivot), CatCafe_Neighbourhood_BackdropF85 (set CFrame). Camp rect x -89.5 to 89.5, z -246 to -216, gate line -216; pad, cannon, basket, index board stay at Layout's camp spots. 74 spots (45 deep) in manifest points_roblox. Traps with turn: trap_shed (65.4, 0, -33.3, near, 0), (76.7, 0, 108.6, deep, 90); trap_gutter (36.4, 7.05, 28.5, deep, 0), (62.4, 7.05, 180.5, deep, 0). Yard Sale to (22, -220.5) set space, same turn (clears mailbox x 15.4 to 16.4). Sheet /mnt/project-files/Model-Agent/long-areas-f85/neighbourhood-f85-sheet.jpg.

**Why:** relayed by Model-Agent; the switch is queued behind F101 and would be lost with the thread.
**How to apply:** build the switch from these numbers, check Layout.spec camp extra tests with the new spots. Queue: [[cat-cafe-gameplay-engineer-queue]].
