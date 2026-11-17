---
name: cat-cafe-f91-lawn-hooks
description: Model-Agent's F91 front lawn model names, pivots and hooks (PR #673, held for Derek's OK) that Gameplay-Engineer builds F91 against
metadata:
  type: project
  modified: 2026-11-02T02:13:41.414Z
---

Model-Agent 2026-11-02 02:13 UTC, PR #673 (held until Derek OKs /mnt/project-files/Model-Agent/front-lawn-f91/front-lawn-drafts.jpg):

- Names (style guide section 13): CatCafe_Lawn_<CatalogNameNoSpaces> (CatCafe_Lawn_TulipBed), CatCafe_Lawn_Path_<Style> (Path_RedBrick), CatCafe_Lawn_Fence_<Style> (Fence_WhitePicket).
- Pivots in plot space: pieces at base centre on the grass top (y -0.05), front -Z. Paths at (0, 0, -17.5), 7 wide by 5 deep (Layout.plot.frontPath is 5 wide today). Fences at (0, -0.05, -19.85), both halves x 3.9 to 19.
- Hooks: Mailbox `_Flag` (turn -90 about its pivot X to raise when a bait cat is ready); SandwichBoard `_Chalk` (front face, F90 item); CatTreeSign `_NameBoard` (-Z face, cafe name) and `_NameText` (hide when writing the name); GardenBench `NapSpot`; UmbrellaTable `Seat1`, `Seat2`.
- Shells: path is child Model ending `_Path`; beds, fence, flowers, bench, lamp, shrubs are child Model ending `_Garden`. CatCafe_Plot_Tier2_Bistro and Tier3_Bistro stand where spots open. Suggested: hide `_Path` when a path style is set; hide `_Garden` and both `_Bistro` once the lawn is in.
- Suggested spots: small by path (±5.0, -18.3), small by wall (±8.5, -17.3), big (±14.0, -17.8). Under a Tier 2 window a spot has 3.2 depth. Little Fountain (3.94 across) does not fit; Model-Agent can shrink it to 3.1 on request.
- Full lawn 6,600 to 10,300 triangles, 500 to 1,000 Parts (spec guessed 1,500; spec check 6 decides).

Design-Agent 02:14 (front-lawn.md section 1b, PR #674): once the lawn is live hide the shell's fixed fence, bench and lamp post and the Tier 2 and 3 bistro sets; keep shrubs and beds. Tier 2 rank up grants a free Garden Bench, Tier 3 a free Umbrella Table (LawnTierGifts), placed in an empty big spot if any, and granted on load to players already past those tiers.

Model-Agent 02:18 update: `_Garden` now holds only what the lawn replaces (beds, picket fence, bench, lamp post, round bush, clumps on spots, with _Flowers and _LampPost_Bulb inside); potted shrubs by the door, three flower clumps and _Fireflies stay on the shell root. Little Fountain is now 3.1 across and fits a big spot.

**Why:** F91 is later in the Gameplay-Engineer queue; a new thread would not have this relay.
**How to apply:** build F91 against these names and hooks; tell Model-Agent the PR number. Related: [[cat-cafe-gameplay-engineer-queue]], [[cat-cafe-engineer-contracts]].
