# #3001 Town Square 120 x 110: numbers for Config and Layout (Animation-Engineer, model lane, 2026-11-10)

Branch `friend/town-square-120`, PR #3004 (models only). **Please put your Config/Layout/Intro/spec commit on the same
branch**, so the paving and the layout go live together. Auto-merge is off on it until then, because the new paving
under the old 96 x 88 layout would put the gardens on the paving.

## Config.World
- TownSquareHalfWidth 48 -> **60**
- TownSquareHalfDepth 44 -> **55**
- StreetSouthZ / StreetNorthZ -152 / 152 -> **-163 / 163** (plot.STREET_END_Z, the cafes move back 11)
- TownGroundDepth 356 -> **378** (the backdrop is rebuilt against it: PLATE_Z 189)
- TownEdgeX **stays 69**, and TownGroundWidth stays 272. The square grows inside the town edge: the side beds are now 7
  deep (x 60.5 to 67.5, against the garden wall's inner face), so `Layout.townSquare.gardens` becomes x 60..69 per side.
  Nothing outside the square changes in x.

## Layout.townSquare.props
Paste `props.luau` (59 rows, from the manifest's placements_roblox). What changed:
- Sign arches at z +-55.
- 20 lamps instead of 16: the north and south sides gained a lamp halfway (x +-41.75) between the corner (+-59) and the
  lamp beside the arch (+-24.5). The east and west mid lamps are at z +-31.25.
- `CatCafe_Square_Bunting` is now 16.75 long. Eight of them run on the north and south sides (two per quarter).
  `CatCafe_Square_BuntingSide` is now 22.25. Eight of them run on the east and west sides. BuntingShort stays over the
  lane's ends. The Rally twins are rebuilt to the same lengths, so the WorldBuilder map is unchanged.
- 8 benches (under the outer north/south and east/west spans).
- Gardens at x +-64: Garden (26 long) at z +-21.5, GardenEnd (19) at z +-44, GardenMid at z 0.

## Stations (station(x, z) faces the cannon, unchanged helper)
| Layout key | today | new |
|---|---|---|
| spinWheel | (-28, 22) | (-35, 27.5) |
| fishMarket | (33.5, 28) | (42, 35) |
| codesCat | (-29, -16) | **(-45, -20)**. #3000 option A: in the gap between the Mystery Market and the Bellhop Cat. Its circle lands at about (-39.5, -17.6), 8.5 from the Mystery ring's edge and 9.6 from the Bellhop ring. |
| mysteryCart | (-36, -31) | (-45, -39) |
| dayCart | (-17, -35) | (-21, -44) |
| dealerCart | (29.5, -22) | (37, -27.5) |
| thanksBoard | (37, -28.5) | (46, -36) (still behind the night cart, as before) |
| bellhopStand | (-38, 0) | (-48, 0) (on the lane, as before) |
| leaderboards | (40, 0) | (50, 0) (on the lane, as before) |
| cornerShop (legacy) | (21, 33) | (26, 41) |
| rallyBoards[1] | (-15.5, 35, -17.55) | (-19, 44, rotY -18.14) (faces the spawn) |
| pitySign | (15, -33, 141.71) | (19, -42, rotY 145.84) (faces the spawn) |

The cannon (0, -7.5), its landing pad (0, -18) and the spawn (0, -14) stay where they are.

## Clearance check (fit.py here: `python3 fit.py new out.png`)
- These all pass: bodies at least 3 apart; rings at least 1 off any other body and 2 off any other ring; nothing on the
  street line or the lane (the bellhop and the leaderboards sit on the lane's ends on purpose); 1.5 off every lamp,
  bench and arch post; everything inside the square.
- Sight lines from the spawn and the cannon: all clear except the Thanks board behind the night cart. That's the same
  as today, by design (#1388).
- Plans: both.png (today on the left, new on the right) and new.png.

## Still to recheck on your side (the #3001 list)
Spawn and the faster walk zone (#2706), the cafe plots, passages and safe zone after the 11 stud move, the street ends,
paw prints, townsfolk and cat spots in the narrower gardens, effects zones, the music zone, and the intro's square,
stations and cannon shots.
