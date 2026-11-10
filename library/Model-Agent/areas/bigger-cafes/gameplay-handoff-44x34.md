# Bigger cafes: what moves (44 x 34 inside)

Derek, 11-02 21:52: "make the cafe's bigger so that decorations and things like can fit in it and it looks less
cluttered and the details more noticeable make sure up scaling the size doesn't break anything".

Every tier gets the same bigger room (today 36 x 28). Furniture, cats and decor keep their sizes; the space between
them grows. Model-Agent rebuilds the shell, interior dressing, tier sets, For Rent set, back door, yard fence, lawn
fences, square paving and town backdrop at this size on branch `assets/bigger-cafes`. Saves hold no positions (decor
and lawn by spot id), so no save migration.

Rules used for every point: a piece against a side wall keeps its distance to that wall; against the front or back
wall the `halfD` terms already do it; the counter, espresso machine, oven and baristas keep their x (the counter is 9
wide whatever the room); the rest of the room spreads with it. The back door, yard gate, deck, bait bowl and
respawn spot stay at x -8.

Fit check (every part of every piece, SAT depth, Tier 5 fully furnished): 0 clashes, including all 22 crate decor
pieces stood at all 8 decor spots, the customers' aisle and the six lanes. It also clears four small overlaps
today's cafe has (decor spot 2 into the Tier 4 window fish tank and window plants, bed 4 into the Park bench, the
Woods lamp into the wainscot rail, waiter 3 on table 6's lane).

## Config.World at 44 x 34

| Key | Today | New |
|---|---|---|
| PlotWidth | 36 | 44 |
| PlotDepth | 28 | 34 |
| TownEdgeX | 63 | 69 |
| StreetSouthZ | -124 | -140 |
| StreetNorthZ | 124 | 140 |
| TownGroundWidth | 260 | 272 |
| TownGroundDepth | 300 | 332 |

## Layout.plot points (halfW 22, halfD 17)

| Point | Today | New | Note |
|---|---|---|---|
| `spots.waiter_1` | (-4.5, 0, -2.5) | (-5.5, 0, -3.04) | between the tables, spread with the aisle |
| `spots.waiter_2` | (4.5, 0, -2.5) | (5.5, 0, -3.04) |  |
| `spots.waiter_3` | (4.5, 0, 3.5) | (5.5, 0, 4.25) |  |
| `spots.entertainer_1` | (-14.5, 4.47, 7.6) | (-17.61, 4.47, 9.31) | the tree's top cushion, as today |
| `spots.entertainer_2` | (13.5, 4.47, 7.6) | (16.61, 4.47, 9.31) |  |
| `spotFurniture.entertainer_1` | (-14, 0, 8) | (-17.11, 0, 9.71) | cat tree |
| `spotFurniture.entertainer_2` | (14, 0, 8) | (17.11, 0, 9.71) | cat tree |
| `decorAnchors.plants` | (11, 1, -halfD + 0.7) | (15, 1, -halfD + 0.7) | on the right window's sill (window centre halfW - 7) |
| `decorAnchors.rug` | (0, 0, -2) | (0, 0, -2.43) |  |
| `decorAnchors.neon_sign` | (13, 6.2, halfD - 0.2) | (17, 6.2, halfD - 0.2) | keeps its place by the back window |
| `INDEX_SPOTS.alley` | (13, 3.8, halfD - 0.2) | (17, 3.8, halfD - 0.2) |  |
| `INDEX_SPOTS.park` | (halfW - 1.2, 0, -2) | (halfW - 1.2, 0, -2.43) |  |
| `INDEX_SPOTS.neighbourhood` | (-halfW + 1.2, 0, -3.5) | (-halfW + 1.2, 0, -4.25) |  |
| `INDEX_SPOTS.woods` | (-halfW + 1.2, 0, halfD - 1.2) | (-halfW + 1.35, 0, halfD - 1.35) | 0.15 further from the corner: its cap touched the wainscot's rail by 0.07 |
| `decorSpots[1]` | (-9.5, 0, -halfD + 1.4, 180) | (-7.2, 0, -halfD + 1.6, 180) | front wall between the door and the left window (today it stood in front of the window, over the sill) |
| `decorSpots[2]` | (9.5, 0, -halfD + 1.4, 180) | (7.2, 0, -halfD + 1.6, 180) | the same right of the door, clear of the Tier 4 window fish tank and the window plants |
| `decorSpots[3]` | (halfW - 1.4, 0, -6.5, 90) | (halfW - 1.6, 0, -7.89, 90) | decor spots stand 0.2 further off their wall: the big pieces (Duck Fountain, Bathtub Sofa, Hollow Log Booth, Picnic Table, Porch Swing) touched the wainscot rail by up to 0.12 today |
| `decorSpots[4]` | (-halfW + 1.4, 0, -7.5, -90) | (-halfW + 1.6, 0, -9.11, -90) |  |
| `decorSpots[5]` | (9.8, 0, halfD - 1.4, 0) | (10.62, 0, halfD - 1.6, 0) | back wall, right of the oven |
| `decorSpots[6]` | (-12.6, 0, halfD - 1.4, 0) | (-14.6, 0, halfD - 1.6, 0) | back wall, left of the back door |
| `decorSpots[7]` | (-halfW + 1.4, 0, 4, -90) | (-halfW + 1.6, 0, 4.86, -90) |  |
| `decorSpots[8]` | (13.4, 0, halfD - 1.4, 0) | (15.61, 0, halfD - 1.6, 0) |  |
| `tables[1]` | (-10, 0, -8.5, lane -5.4) | (-12.22, 0, -10.32, lane -6.56) |  |
| `tables[2]` | (10, 0, -8.5, lane -5.4) | (12.22, 0, -10.32, lane -6.56) |  |
| `tables[3]` | (-10, 0, -2.25, lane 0.9) | (-12.22, 0, -2.73, lane 1.09) |  |
| `tables[4]` | (10, 0, -2.25, lane 0.9) | (12.22, 0, -2.73, lane 1.09) |  |
| `tables[5]` | (-10.5, 0, 4, lane 0.9) | (-12.83, 0, 4.86, lane 1.09) |  |
| `tables[6]` | (10, 0, 4, lane 0.9) | (12.22, 0, 4.86, lane 1.09) |  |
| `richTip` | (-10, 2.7, -8.5) | (-12.22, 2.7, -10.32) | on table 1 |
| `napSpots[1]` | (-6.6, 0, -12.1, 180) | (-13.5, 0, -15.1, 180) | under the front left window (swapped with decor spot 1) |
| `napSpots[2]` | (14.9, 0, -9.9, 135) | (18.9, 0, -12.9, 135) | front right window corner |
| `napSpots[3]` | (15.5, 0, 3.5, 90) | (19.5, 0, 5.47, 90) | beside the right cat tree, past bed 4 |
| `napSpots[4]` | (11, 0, 10, 0) | (12.28, 0, 12.4, 0) | the counter's right end, 0.6 further out so a big decor piece on spot 5 clears it |
| `beds[1]` | (-16.3, 0, -12.4, -135) | (-20.3, 0, -15.4, -135) |  |
| `beds[2]` | (16.3, 0, -12.4, 135) | (20.3, 0, -15.4, 135) |  |
| `beds[3]` | (-13.6, 0, -12.4, 180) | (-17.6, 0, -15.4, 180) |  |
| `beds[4]` | (16.4, 0, -1.5, 90) | (20.4, 0, 1.57, 90) | past the Park bench's end (it overlapped the bench by 0.12 today) |
| `beds[5]` | (-16.4, 0, 8.5, -90) | (-20.4, 0, 10.32, -90) |  |
| `beds[6]` | (16.4, 0, 8.5, 90) | (20.4, 0, 10.32, 90) |  |
| `fenceLine.halfWidth` | (19) | (23) | the plot's outer edge |
| `Lawn.SPOTS.small1` | (-5, -0.05, -18.3) | (-5, -0.05, -21.3) | front lawn (shared/Lawn.luau) |
| `Lawn.SPOTS.small2` | (5, -0.05, -18.3) | (5, -0.05, -21.3) | front lawn (shared/Lawn.luau) |
| `Lawn.SPOTS.big1` | (-14, -0.05, -17.8) | (-18, -0.05, -20.8) | front lawn (shared/Lawn.luau) |
| `Lawn.SPOTS.big2` | (14, -0.05, -17.8) | (18, -0.05, -20.8) | front lawn (shared/Lawn.luau) |
| `Lawn.SPOTS.small3` | (-8.5, -0.05, -17.3) | (-10.5, -0.05, -20.3) | front lawn (shared/Lawn.luau) |
| `Lawn.SPOTS.small4` | (8.5, -0.05, -17.3) | (10.5, -0.05, -20.3) | front lawn (shared/Lawn.luau) |

## Town (Layout and WorldBuilder already derive these from Config; listed to check)

- Plots: `plotPlacement` and `sidePassages` use PlotWidth and PlotDepth: rows at z +-62 and
  +-114 (today 58 and 102), cafe centres at x +-41 (today 38).
- Town edge hedges and walls (`townEdges`, `townEnds`, paw prints, arches) follow TownEdgeX 69 and the street
  ends +-140.
- `townSquare.gardens` rects already run to TownEdgeX. The four `CatCafe_Square_Garden` props are literal at x
  +-55.5 (the middle of 48..63): move them to x +-58.5, the middle of 48..69.
- Alley lane-space numbers (AlleyInnerX 63 and so on) belong to the wild Alleyway set and do not change.
- Intro: its shots that look into the cafe or along the row may hold literal offsets; worth a look in a playtest.

## Model files that come with it (Model-Agent)

`CatCafe_Plot_Cafe_*` (four colours), `_Interior`, `_Tier1` to `_Tier5`, `_ForRent`, `_ClosedSign`, `_BackDoor`,
`_YardFence`, `CatCafe_Lawn_Fence_*` (four styles, now 19.1 a side), `CatCafe_Square_Paving`,
`CatCafe_Town_Backdrop`. The manifest's `chimney_top_roblox` and `sign_board_roblox` move with the shell (Effects
finds the chimney by name, so nothing to change there).

## Ship together

Model PR and Gameplay PR merge back to back and publish in one go: the new shell on today's Config leaves the walls
outside the plot floor, and the new Config on today's shell leaves a gap round every cafe.
