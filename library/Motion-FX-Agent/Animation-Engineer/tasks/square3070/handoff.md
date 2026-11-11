# #3070 Town Square 120 x 140: numbers for Config and Layout (Animation-Engineer, model lane, 2026-11-10)

Branch `friend/town-square-3070` (models only). Gameplay adds the Config/Layout/Intro/spec/WorldBuilder commit to the
same branch; auto-merge stays off until both halves are in (the 140 deep paving under the 110 deep layout would put the
cafes on the paving).

## Config.World
- TownSquareHalfDepth 55 -> **70**. TownSquareHalfWidth **stays 60** (the town edge 69 holds the width).
- StreetSouthZ / StreetNorthZ -163 / 163 -> **-178 / 178** (plot.STREET_END_Z: the cafes move back 15).
- TownGroundDepth 378 -> **408** (backdrop PLATE_Z 204). TownGroundWidth stays 272, TownEdgeX stays 69.

## Layout.townSquare.props
Paste `props.luau` (71 rows). What changed:
- Sign arches at z +-70.
- 24 lamps: the east and west sides have three spans a quarter, lamps at z +-8.5, +-28.667, +-48.833, +-69.
- `CatCafe_Square_BuntingSide` is 19.67 long, 12 of them (the Rally twin `RallyBuntingSide` matches).
- 12 benches: one more each side under the middle span.
- Gardens: GardenMid z 0, Garden z +-21.5, GardenEnd (now 34 long) at z +-51.5.

## Stations (station(x, z) faces the cannon; pitySign and rally face the spawn (0, -14))
| Layout key | today | new | rotY |
|---|---|---|---|
| spinWheel | (-35, 27.5) | (-35, 35) | |
| fishMarket | (42, 35) | (42, 44.5) | |
| codesCat | (-45, -20) | (-45, -25.5) | |
| mysteryCart | (-45, -39) | (-45, -49.6) | |
| dayCart | (-21, -44) | (-21, -56) | |
| dealerCart | (37, -27.5) | (37, -35) | |
| thanksBoard | (46, -36) | **(43, -47.8)**: out from behind the night cart | |
| pitySign | (19, -42, 145.84) | (19, -53.5) | 154.31 |
| rallyBoards[1] | (-19, 44, -18.14) | **(-26, 54)**: out from behind the cannon | -20.92 |
| bellhopStand | (-48, 0) | (-48, 0) | |
| leaderboards | (50, 0) | (50, 0) | |
| cornerShop (legacy) | (26, 41) | (26, 52.2) (not fitted; only built without the Day Cart) | |
| **feedbackStand** (#3066) | | **(34, 18)** | 62.10 |
| **arcadeCabinet** (#3062) | | **(-34, 18)** | -62.10 |

The cannon (0, 0), its front (0, -7.5), the landing pad (0, -18) and the spawn (0, -14) stay.

## Clearance check (fit70.py here)
All pass, with no exceptions this time:
- bodies 3 apart; walk-up rings 1 off any other body and 2 off any other ring
- prompts 12+ apart and 12+ from the spawn and the cannon's front (the closest pair: the Spin Wheel and the arcade, 14.8)
- 1.5 off every lamp, bench and arch post; nothing on the street line or the lane but the Bellhop and the leaderboards
- from the spawn and the cannon's front, nothing covers more than 25% of any station or board. The Thanks board is clear
  of the night cart now. The cannon is counted as its 7 x 7 turret, since its plinth is low.

Plan: new.png.

## Still to recheck on Gameplay's side
The spawn and its walk zone, the cafe plots, passages and safe zone after the 15 stud move, the street ends and the welcome
arch, paw prints, townsfolk and cat spots in the gardens, effects zones, the music zone, and the intro's square shots.
