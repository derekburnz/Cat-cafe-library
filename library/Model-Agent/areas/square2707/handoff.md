# #2707 roomier Town Square: numbers for Layout and Config (Model-Agent, 2026-11-09)

## Config.World
- TownSquareHalfDepth 32 -> 44 (width stays 48)
- StreetSouthZ / StreetNorthZ -140 / 140 -> -152 / 152 (outer cafe row now spans |z| 104..148)
- TownGroundDepth 332 -> 356 (the backdrop is rebuilt against 356: PLATE_Z 178)

## Layout.townSquare.props
Paste `props.luau` (53 rows, from the manifest's placements_roblox). Changes from today:
- Sign arches at z +-44.
- 16 lamps instead of 12: the east and west sides gained a lamp halfway (z +-25.75) between the corner (z +-43) and the lane's end lamp (+-8.5).
- New `CatCafe_Square_BuntingSide` (16.75 span, lamps 17.25 apart): 8 of them on the east and west sides, replacing the 4 east/west `CatCafe_Square_Bunting`. North/south `Bunting` and the 2 `BuntingShort` stay.
  WorldBuilder's Rally twin map needs `CatCafe_Square_BuntingSide = "CatCafe_Square_RallyBuntingSide"` (model is in).
- 8 benches again (the two south-west ones can come back, the Mystery corner no longer needs their ground).
- New `CatCafe_Square_GardenEnd` (12 x 12) at x +-58.5, z +-36.5, past each garden toward the corner.

## Stations (station(x, z) faces the cannon, unchanged helper)
| Layout key | today | new |
|---|---|---|
| spinWheel | (-28, 16) | (-28, 22) |
| fishMarket | (33.5, 20) | (33.5, 28) |
| codesCat | (-41, -25) | (-29, -16) |
| mysteryCart | (-27, -17) | (-36, -31) |
| dayCart | (-15, -25) | (-17, -35) |
| dealerCart | (29.5, -16) | (29.5, -22) |
| thanksBoard | (37, -20) | (37, -28.5) (still 8.5 behind the night cart) |
| bellhopStand | (-38, 0) | unchanged |
| leaderboards | (40, 0) | unchanged |
| cornerShop (legacy, built only without the Day Cart model; not in the check) | (21, 24) | (21, 33) |
| rallyBoards[1] | (-15, 25, rotY -21.04) | (-15.5, 35, rotY -17.55) (faces the spawn) |
| pitySign | (13.5, -23, rotY 123.69) | (15, -33, rotY 141.71) (faces the spawn) |
Cannon (0, -7.5), landing pad (0, -18) and the spawn (0, -14) stay where they are.

## Clearance check (fit.py, footprints from the manifest bounds, front rings r4 touching each walk-up station's front)
- Bodies at least 3 apart; rings at least 1 off any other body and 2 off any other ring; bodies 1 and rings 0.5 off the
  street line and lane (bellhop and leaderboards sit on the lane's ends on purpose); 1.5 off every lamp, bench and arch post.
- Sight lines: from the spawn and the cannon no nearer station covers more than 25% of another. Today's layout fails it:
  the Mystery cart covers 82% of the Codes Cat from the spawn and 100% from the cannon. New layout: all clear except the
  Thanks board behind the night cart (by design, #1388).
- Renders: above.png, spawn_sw.png (from the spawn toward the Codes Cat), spawn_n.png; both.png is the plan, today vs new.
