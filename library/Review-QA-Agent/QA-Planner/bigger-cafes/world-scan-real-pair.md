# World scan

Made by `games/cat-cafe/tools/cloudcheck/worldscan.mjs`: the real `WorldBuilder.build()` run in the cloud with every model in `assets/cat-cafe/rbx/`, each cafe dressed at Tier 0,1,2,3,4,5,5,5 with its patio open. 34017 parts, 33485 of them drawn, 73 s. Every part is checked as a box (a cylinder or ball as the box round it), so a reported gap is at least that wide and a reported overlap at least that deep.

| | Cafes | Town | Areas | rows in the CSV |
|---|---|---|---|---|
| Floating: drawn parts joined to nothing that reaches the ground (gap over 0.1 studs) | 3 | 0 | 0 | 10 |
| Seams: two faces 0.05 to 0.6 studs apart with the space between them open | 63 | 31 | 0 | 2276 |
| Clipping: a part of one placed model at least 0.12 studs into another model | 4 | 6 | 0 | 91 |

Rows are folded: the eight cafes and the area sets' numbered pieces repeat, so one row stands for every copy, with `where` listing them and the worst copy's position. Positions are world studs (x, y, z) with y up and the Town Square at (0, 0, 0). "Placement" rows are between two separately placed things (fixed where they are placed, or by moving one model's pieces); "inside one model" rows are within one model file.

## Cafes

### Floating (3)

| scope | what | parts | where | at | gap to the nearest part | drop to the part under it |
|---|---|---|---|---|---|---|
| placement | ForRent (CatCafe_Plot_ForRent): CatCafe_Plot_ForRent | 8 | Plot_1 | (-21.8, 1.5, -68.5) | 0.2 to FrontGarden in Plot_1 | 0.2 to FrontGarden in Plot_1 |
| placement | Shell (CatCafe_Plot_Cafe_Mint): CatCafe_Plot_Cafe_Mint | 1 | Plot_1 Plot_2 | (-60, 0.2, -70) | 0.2 to Ground in World | 0.2 to Ground in World |
| placement | neon_sign (CatCafe_Decor_NeonSign): CatCafe_Decor_NeonSign_Board, CatCafe_Decor_NeonSign_Tube | 14 | Plot_2 Plot_3 Plot_4 Plot_5 Plot_6 Plot_7 Plot_8 | (57.6, 7.8, -79) | 0.2 to CatCafe_Plot_Cafe_Blush_Wallpaper in Shell (CatCafe_Plot_Cafe_Blush) | 2.6 to CatCafe_Plot_Interior in Interior (CatCafe_Plot_Interior) |

### Seams (63)

| scope | between | and | widest gap | where | at |
|---|---|---|---|---|---|
| placement | CatCafe_Lawn_PottedCatTopiary in small2 (CatCafe_Lawn_PottedCatTopiary) | CatCafe_Lawn_Fence_LowHedge in Fence (CatCafe_Lawn_Fence_LowHedge) | 0.58 | Plot_5 | (-18.8, 0.8, -109) |
| placement | CatCafe_Plot_Cafe_Mint_Glass in Shell (CatCafe_Plot_Cafe_Mint) | CatCafe_Plot_Interior in Interior (CatCafe_Plot_Interior) | 0.57 | Plot_1 Plot_2 Plot_3 Plot_4 Plot_5 Plot_6 Plot_7 Plot_8 | (-23.9, 8.7, -130.9) |
| placement | CatCafe_Lawn_GoldenPawStatue in big1 (CatCafe_Lawn_GoldenPawStatue) | CatCafe_Lawn_Fence_FlowerBoxFence in Fence (CatCafe_Lawn_Fence_FlowerBoxFence) | 0.55 | Plot_7 | (-18.7, 0.6, 95.2) |
| placement | CatCafe_Plot_Interior in Interior (CatCafe_Plot_Interior) | CatCafe_Cafe_Oven in Oven (CatCafe_Cafe_Oven) | 0.55 | Plot_2 Plot_3 Plot_4 Plot_5 Plot_6 Plot_7 Plot_8 | (-57.6, 0.3, -109.1) |
| placement | CatCafe_Plot_Cafe_Butter in Shell (CatCafe_Plot_Cafe_Butter) | CatCafe_Lawn_Fence_FlowerBoxFence in Fence (CatCafe_Lawn_Fence_FlowerBoxFence) | 0.52 | Plot_3 Plot_7 | (-18.7, 0.5, 49) |
| placement | CatCafe_Plot_Cafe_Mint in Shell (CatCafe_Plot_Cafe_Mint) | CatCafe_Plot_ForRent in ForRent (CatCafe_Plot_ForRent) | 0.5 | Plot_1 | (-22.5, 0.7, -67.4) |
| placement | CatCafe_Plot_Cafe_Mint_Glass in Shell (CatCafe_Plot_Cafe_Mint) | CatCafe_Plot_ForRent in ForRent (CatCafe_Plot_ForRent) | 0.47 | Plot_1 | (-23.2, 5.5, -75.1) |
| placement | CatCafe_Plot_Cafe_Blush_Roof in Shell (CatCafe_Plot_Cafe_Blush) | CatCafe_Plot_Interior in Interior (CatCafe_Plot_Interior) | 0.46 | Plot_1 Plot_2 Plot_3 Plot_4 Plot_5 Plot_6 Plot_7 Plot_8 | (33.7, 12.7, -125) |
| placement | CatCafe_Lawn_TulipBed in small2 (CatCafe_Lawn_TulipBed) | CatCafe_Lawn_Fence_FlowerBoxFence in Fence (CatCafe_Lawn_Fence_FlowerBoxFence) | 0.45 | Plot_3 | (-18.6, 0.4, 67) |
| placement | CatCafe_Lawn_LittleFountain in big1 (CatCafe_Lawn_LittleFountain) | CatCafe_Lawn_Fence_FlowerBoxFence in Fence (CatCafe_Lawn_Fence_FlowerBoxFence) | 0.44 | Plot_3 | (-18.6, 0.4, 43.1) |
| placement | CatCafe_Plot_Cafe_Lilac_Wallpaper in Shell (CatCafe_Plot_Cafe_Lilac) | CatCafe_Plot_Interior in Interior (CatCafe_Plot_Interior) | 0.4 | Plot_1 Plot_2 Plot_3 Plot_4 Plot_5 Plot_6 Plot_7 Plot_8 | (57.8, 9.3, 131.5) |
| placement | CatCafe_Plot_Cafe_Mint in Shell (CatCafe_Plot_Cafe_Mint) | CatCafe_Lawn_Fence_LowHedge in Fence (CatCafe_Lawn_Fence_LowHedge) | 0.37 | Plot_5 | (-18.7, 0.5, -127) |
| placement | Floor in Plot_5 | CatCafe_Cafe_Oven in Oven (CatCafe_Cafe_Oven) | 0.3 | Plot_2 Plot_3 Plot_4 Plot_5 Plot_6 Plot_7 Plot_8 | (-56.3, 0.3, -107.9) |
| placement | CatCafe_Plot_Tier1 in Tier1 (CatCafe_Plot_Tier1) | CatCafe_Lawn_Path_RedBrick in Path (CatCafe_Lawn_Path_RedBrick) | 0.27 | Plot_5 | (-19.4, 0.2, -117.2) |
| placement | CatCafe_Plot_Cafe_Mint in Shell (CatCafe_Plot_Cafe_Mint) | CatCafe_Plot_LuckyCat_5 in LuckyCat (CatCafe_Plot_LuckyCat_5) | 0.26 | Plot_2 Plot_3 Plot_4 Plot_5 Plot_6 Plot_7 Plot_8 | (-22.7, 0.8, -119.1) |
| placement | CatCafe_Plot_Cafe_Mint_Trim in Shell (CatCafe_Plot_Cafe_Mint) | CatCafe_Plot_ForRent in ForRent (CatCafe_Plot_ForRent) | 0.25 | Plot_1 | (-22.8, 6.4, -57.8) |
| placement | Floor in Plot_5 | CatCafe_Plot_Cafe_Mint_Paint in Shell (CatCafe_Plot_Cafe_Mint) | 0.2 | Plot_1 Plot_2 Plot_3 Plot_4 Plot_5 Plot_6 Plot_7 Plot_8 | (-58.1, 0, -96) |
| placement | CatCafe_Plot_Cafe_Mint_Glass in Shell (CatCafe_Plot_Cafe_Mint) | CatCafe_Plot_Tier3 in Tier3 (CatCafe_Plot_Tier3) | 0.2 | Plot_4 Plot_5 Plot_6 Plot_7 Plot_8 | (-23.7, 4.3, -130.5) |
| placement | CatCafe_Plot_Interior in Interior (CatCafe_Plot_Interior) | CatCafe_Decor_HollowLogBooth in Spot7_CatCafe_Decor_HollowLogBooth (CatCafe_Decor_HollowLogBooth) | 0.14 | Plot_5 | (-45.9, 1.8, -135.8) |
| placement | CatCafe_Plot_Interior in Interior (CatCafe_Plot_Interior) | CatCafe_Decor_HollowLogBooth in Spot4_CatCafe_Decor_HollowLogBooth (CatCafe_Decor_HollowLogBooth) | 0.14 | Plot_3 Plot_8 | (31.9, 1.8, 135.8) |
| placement | CatCafe_Plot_Interior in Interior (CatCafe_Plot_Interior) | CatCafe_Decor_HollowLogBooth in Spot2_CatCafe_Decor_HollowLogBooth (CatCafe_Decor_HollowLogBooth) | 0.14 | Plot_5 | (-24.2, 1.8, -106.8) |
| placement | CatCafe_Plot_Interior in Interior (CatCafe_Plot_Interior) | CatCafe_Decor_HollowLogBooth in Spot1_CatCafe_Decor_HollowLogBooth (CatCafe_Decor_HollowLogBooth) | 0.14 | Plot_6 | (24.2, 1.8, -106.8) |
| placement | CatCafe_Plot_Interior in Interior (CatCafe_Plot_Interior) | CatCafe_Decor_HollowLogBooth in Spot5_CatCafe_Decor_HollowLogBooth (CatCafe_Decor_HollowLogBooth) | 0.14 | Plot_2 Plot_7 | (-57.8, 1.8, 124.6) |
| placement | CatCafe_Plot_Interior in Interior (CatCafe_Plot_Interior) | CatCafe_Decor_HollowLogBooth in Spot3_CatCafe_Decor_HollowLogBooth (CatCafe_Decor_HollowLogBooth) | 0.14 | Plot_4 | (33.1, 1.8, 40.2) |
| placement | CatCafe_Plot_Interior in Interior (CatCafe_Plot_Interior) | CatCafe_Decor_HollowLogBooth in Spot6_CatCafe_Decor_HollowLogBooth (CatCafe_Decor_HollowLogBooth) | 0.14 | Plot_6 | (57.8, 1.8, -99.4) |
| placement | CatCafe_Plot_Interior in Interior (CatCafe_Plot_Interior) | CatCafe_Decor_HollowLogBooth in Spot8_CatCafe_Decor_HollowLogBooth (CatCafe_Decor_HollowLogBooth) | 0.14 | Plot_4 | (57.8, 1.8, 46.4) |
| placement | CatCafe_Plot_Cafe_Mint_Trim in Shell (CatCafe_Plot_Cafe_Mint) | CatCafe_Plot_YardFence in YardFence (CatCafe_Plot_YardFence) | 0.13 | Plot_1 Plot_2 Plot_3 Plot_4 Plot_5 Plot_6 Plot_7 Plot_8 | (-59.5, 3.6, -136.9) |
| placement | CatCafe_Plot_Cafe_Mint_Trim in Shell (CatCafe_Plot_Cafe_Mint) | CatCafe_Plot_ForRent_Shutter in ForRent (CatCafe_Plot_ForRent) | 0.13 | Plot_1 | (-22.6, 7.3, -58.2) |
| placement | CatCafe_Plot_Interior in Interior (CatCafe_Plot_Interior) | CatCafe_Furniture_CatBed in bed_1 (CatCafe_Furniture_CatBed) | 0.12 | Plot_4 Plot_5 Plot_6 Plot_7 Plot_8 | (-24.2, 0.6, -134.5) |
| placement | CatCafe_Plot_Cafe_Mint_Glass in Shell (CatCafe_Plot_Cafe_Mint) | CatCafe_Plot_Tier3_Sign_Tube in Tier3 (CatCafe_Plot_Tier3) | 0.1 | Plot_4 Plot_5 Plot_6 Plot_7 Plot_8 | (-23.6, 4.4, -130.4) |
| inside one model | CatCafe_Lawn_CatTreeSign in big2 (CatCafe_Lawn_CatTreeSign) | CatCafe_Lawn_CatTreeSign in big2 (CatCafe_Lawn_CatTreeSign) | 0.45 | Plot_3 | (-20.3, 5.6, 80.8) |
| inside one model | CatCafe_Lawn_CatTreeSign in big1 (CatCafe_Lawn_CatTreeSign) | CatCafe_Lawn_CatTreeSign in big1 (CatCafe_Lawn_CatTreeSign) | 0.45 | Plot_6 | (20.3, 5.6, -96.8) |
| inside one model | CatCafe_Plot_Interior in Interior (CatCafe_Plot_Interior) | CatCafe_Plot_Interior in Interior (CatCafe_Plot_Interior) | 0.4 | Plot_1 Plot_2 Plot_3 Plot_4 Plot_5 Plot_6 Plot_7 Plot_8 | (57.5, 8.9, 134.3) |
| inside one model | CatCafe_Plot_Tier4 in Tier4 (CatCafe_Plot_Tier4) | CatCafe_Plot_Tier4 in Tier4 (CatCafe_Plot_Tier4) | 0.4 | Plot_5 Plot_6 Plot_7 Plot_8 | (-63.2, 0.7, -126.3) |
| inside one model | CatCafe_Plot_Cafe_Mint_Glass in Shell (CatCafe_Plot_Cafe_Mint) | CatCafe_Plot_Cafe_Mint_Trim in Shell (CatCafe_Plot_Cafe_Mint) | 0.38 | Plot_1 Plot_2 Plot_3 Plot_4 Plot_5 Plot_6 Plot_7 Plot_8 | (-23.2, 9.7, -59.2) |
| inside one model | CatCafe_Plot_ForRent in ForRent (CatCafe_Plot_ForRent) | CatCafe_Plot_ForRent in ForRent (CatCafe_Plot_ForRent) | 0.31 | Plot_1 | (-55.1, 0.3, -57.5) |
| inside one model | CatCafe_Plot_Tier1 in Tier1 (CatCafe_Plot_Tier1) | CatCafe_Plot_Tier1 in Tier1 (CatCafe_Plot_Tier1) | 0.26 | Plot_2 Plot_3 Plot_4 Plot_5 Plot_6 Plot_7 Plot_8 | (-19.1, 1.1, -116.8) |
| inside one model | CatCafe_Plot_Cafe_Mint in Shell (CatCafe_Plot_Cafe_Mint) | CatCafe_Plot_Cafe_Mint in Shell (CatCafe_Plot_Cafe_Mint) | 0.22 | Plot_1 Plot_2 Plot_3 Plot_4 Plot_5 Plot_6 Plot_7 Plot_8 | (-22.7, 0.3, -108.9) |
| inside one model | CatCafe_Lawn_BalloonBunch_Balloons_Swing in small3 (CatCafe_Lawn_BalloonBunch) | CatCafe_Lawn_BalloonBunch_Balloons_Swing in small3 (CatCafe_Lawn_BalloonBunch) | 0.22 | Plot_5 | (-20.5, 3.7, -124.5) |
| inside one model | CatCafe_Lawn_BalloonBunch_Balloons_Swing in small1 (CatCafe_Lawn_BalloonBunch) | CatCafe_Lawn_BalloonBunch_Balloons_Swing in small1 (CatCafe_Lawn_BalloonBunch) | 0.22 | Plot_7 | (-19.5, 3.7, 109) |
| inside one model | CatCafe_Lawn_BalloonBunch_Balloons_Swing in small2 (CatCafe_Lawn_BalloonBunch) | CatCafe_Lawn_BalloonBunch_Balloons_Swing in small2 (CatCafe_Lawn_BalloonBunch) | 0.22 | Plot_2 | (19.5, 3.7, -67) |
| inside one model | CatCafe_Lawn_BalloonBunch_Balloons_Swing in small4 (CatCafe_Lawn_BalloonBunch) | CatCafe_Lawn_BalloonBunch_Balloons_Swing in small4 (CatCafe_Lawn_BalloonBunch) | 0.22 | Plot_8 | (20.5, 3.7, 103.5) |
| inside one model | CatCafe_Plot_Cafe_Mint_Glass in Shell (CatCafe_Plot_Cafe_Mint) | CatCafe_Plot_Cafe_Mint_Wallpaper in Shell (CatCafe_Plot_Cafe_Mint) | 0.22 | Plot_1 Plot_2 Plot_3 Plot_4 Plot_5 Plot_6 Plot_7 Plot_8 | (-23.7, 5.2, -124.7) |
| inside one model | CatCafe_Plot_Cafe_Mint in Shell (CatCafe_Plot_Cafe_Mint) | CatCafe_Plot_Cafe_Mint_Paint in Shell (CatCafe_Plot_Cafe_Mint) | 0.2 | Plot_1 Plot_2 Plot_3 Plot_4 Plot_5 Plot_6 Plot_7 Plot_8 | (-22.9, 1.8, -108.9) |
| inside one model | CatCafe_Decor_HollowLogBooth in Spot7_CatCafe_Decor_HollowLogBooth (CatCafe_Decor_HollowLogBooth) | CatCafe_Decor_HollowLogBooth in Spot7_CatCafe_Decor_HollowLogBooth (CatCafe_Decor_HollowLogBooth) | 0.14 | Plot_5 | (-44.8, 2.1, -135.1) |
| inside one model | CatCafe_Decor_HollowLogBooth in Spot4_CatCafe_Decor_HollowLogBooth (CatCafe_Decor_HollowLogBooth) | CatCafe_Decor_HollowLogBooth in Spot4_CatCafe_Decor_HollowLogBooth (CatCafe_Decor_HollowLogBooth) | 0.14 | Plot_3 Plot_8 | (30.8, 2.1, 135.1) |
| inside one model | CatCafe_Decor_HollowLogBooth in Spot2_CatCafe_Decor_HollowLogBooth (CatCafe_Decor_HollowLogBooth) | CatCafe_Decor_HollowLogBooth in Spot2_CatCafe_Decor_HollowLogBooth (CatCafe_Decor_HollowLogBooth) | 0.14 | Plot_5 | (-24.9, 2.1, -105.7) |
| inside one model | CatCafe_Decor_HollowLogBooth in Spot1_CatCafe_Decor_HollowLogBooth (CatCafe_Decor_HollowLogBooth) | CatCafe_Decor_HollowLogBooth in Spot1_CatCafe_Decor_HollowLogBooth (CatCafe_Decor_HollowLogBooth) | 0.14 | Plot_6 | (24.9, 2.1, -107.9) |
| inside one model | CatCafe_Decor_HollowLogBooth in Spot5_CatCafe_Decor_HollowLogBooth (CatCafe_Decor_HollowLogBooth) | CatCafe_Decor_HollowLogBooth in Spot5_CatCafe_Decor_HollowLogBooth (CatCafe_Decor_HollowLogBooth) | 0.14 | Plot_2 Plot_7 | (-57.1, 2.1, 123.5) |
| inside one model | CatCafe_Decor_HollowLogBooth in Spot3_CatCafe_Decor_HollowLogBooth (CatCafe_Decor_HollowLogBooth) | CatCafe_Decor_HollowLogBooth in Spot3_CatCafe_Decor_HollowLogBooth (CatCafe_Decor_HollowLogBooth) | 0.14 | Plot_4 | (34.2, 2.1, 40.9) |
| inside one model | CatCafe_Decor_HollowLogBooth in Spot6_CatCafe_Decor_HollowLogBooth (CatCafe_Decor_HollowLogBooth) | CatCafe_Decor_HollowLogBooth in Spot6_CatCafe_Decor_HollowLogBooth (CatCafe_Decor_HollowLogBooth) | 0.14 | Plot_6 | (57.1, 2.1, -98.3) |
| inside one model | CatCafe_Decor_HollowLogBooth in Spot8_CatCafe_Decor_HollowLogBooth (CatCafe_Decor_HollowLogBooth) | CatCafe_Decor_HollowLogBooth in Spot8_CatCafe_Decor_HollowLogBooth (CatCafe_Decor_HollowLogBooth) | 0.14 | Plot_4 | (57.1, 2.1, 47.5) |
| inside one model | CatCafe_Lawn_SandwichBoard in small3 (CatCafe_Lawn_SandwichBoard) | CatCafe_Lawn_SandwichBoard in small3 (CatCafe_Lawn_SandwichBoard) | 0.11 | Plot_7 | (-20.8, 1.2, 103.5) |
| inside one model | CatCafe_Lawn_SandwichBoard in small3 (CatCafe_Lawn_SandwichBoard) | CatCafe_Lawn_SandwichBoard_Chalk in small3 (CatCafe_Lawn_SandwichBoard) | 0.11 | Plot_7 | (-20.6, 1.2, 103.5) |
| inside one model | CatCafe_Lawn_SandwichBoard in small2 (CatCafe_Lawn_SandwichBoard) | CatCafe_Lawn_SandwichBoard in small2 (CatCafe_Lawn_SandwichBoard) | 0.11 | Plot_4 | (19.8, 1.2, 57) |
| inside one model | CatCafe_Lawn_SandwichBoard in small2 (CatCafe_Lawn_SandwichBoard) | CatCafe_Lawn_SandwichBoard_Chalk in small2 (CatCafe_Lawn_SandwichBoard) | 0.11 | Plot_4 | (19.6, 1.2, 57) |
| inside one model | CatCafe_Lawn_FlowerCart in big1 (CatCafe_Lawn_FlowerCart) | CatCafe_Lawn_FlowerCart in big1 (CatCafe_Lawn_FlowerCart) | 0.09 | Plot_5 | (-19.6, 1.3, -131.9) |
| inside one model | CatCafe_Plot_Tier3 in Tier3 (CatCafe_Plot_Tier3) | CatCafe_Plot_Tier3_Sign_Tube in Tier3 (CatCafe_Plot_Tier3) | 0.08 | Plot_4 Plot_5 Plot_6 Plot_7 Plot_8 | (-23.7, 4, -127) |
| inside one model | CatCafe_Decor_WindowPlants in plants (CatCafe_Decor_WindowPlants) | CatCafe_Decor_WindowPlants in plants (CatCafe_Decor_WindowPlants) | 0.07 | Plot_2 Plot_3 Plot_4 Plot_5 Plot_6 Plot_7 Plot_8 | (-24.4, 2, 129.3) |
| inside one model | CatCafe_Lawn_BalloonBunch in small3 (CatCafe_Lawn_BalloonBunch) | CatCafe_Lawn_BalloonBunch_Balloons_Swing in small3 (CatCafe_Lawn_BalloonBunch) | 0.07 | Plot_5 | (-20.9, 0.9, -124.7) |
| inside one model | CatCafe_Lawn_BalloonBunch in small1 (CatCafe_Lawn_BalloonBunch) | CatCafe_Lawn_BalloonBunch_Balloons_Swing in small1 (CatCafe_Lawn_BalloonBunch) | 0.07 | Plot_7 | (-19.9, 0.9, 108.8) |
| inside one model | CatCafe_Lawn_BalloonBunch in small2 (CatCafe_Lawn_BalloonBunch) | CatCafe_Lawn_BalloonBunch_Balloons_Swing in small2 (CatCafe_Lawn_BalloonBunch) | 0.07 | Plot_2 | (19.9, 0.9, -66.8) |
| inside one model | CatCafe_Lawn_BalloonBunch in small4 (CatCafe_Lawn_BalloonBunch) | CatCafe_Lawn_BalloonBunch_Balloons_Swing in small4 (CatCafe_Lawn_BalloonBunch) | 0.07 | Plot_8 | (20.9, 0.9, 103.7) |

### Clipping (4)

| part | sunk into | deepest | pokes through | where | at |
|---|---|---|---|---|---|
| CatCafe_Plot_Cafe_Mint in Shell (CatCafe_Plot_Cafe_Mint) | Floor in 1 | 0.2 | yes | Plot_3 Plot_4 Plot_5 Plot_6 Plot_7 Plot_8 | (-59.1, 0.1, -130.5) |
| CatCafe_Plot_Cafe_Mint in Shell (CatCafe_Plot_Cafe_Mint) | Floor in 2 | 0.2 | yes | Plot_4 Plot_5 Plot_6 Plot_7 Plot_8 | (-59.1, 0.1, -103) |
| FrontGarden in Plot_5 | CatCafe_Plot_Cafe_Mint in Shell (CatCafe_Plot_Cafe_Mint) | 0.2 | yes | Plot_1 Plot_2 Plot_3 Plot_4 Plot_5 Plot_6 Plot_7 Plot_8 | (-22.9, 0, -127.3) |
| CatCafe_Plot_Cafe_Mint_Trim in Shell (CatCafe_Plot_Cafe_Mint) | CatCafe_Plot_ForRent in ForRent (CatCafe_Plot_ForRent) | 0.21 |  | Plot_1 | (-22.8, 5.5, -81.4) |

## Town

### Floating (0)


### Seams (31)

| scope | between | and | widest gap | where | at |
|---|---|---|---|---|---|
| placement | CatCafe_Town_WelcomeArch in Arch (CatCafe_Town_WelcomeArch) | CatCafe_Plot_Cafe_Blush_Trim in Shell (CatCafe_Plot_Cafe_Blush) | 0.48 | Arch | (22.4, 5.3, -137.2) |
| placement | TownHedge in TownEdges | CatCafe_Town_WelcomeArch in Arch (CatCafe_Town_WelcomeArch) | 0.3 | TownEdges | (-20, 0.8, -141.3) |
| placement | TownHedge in TownEdges | CatCafe_Plot_YardFence in YardFence (CatCafe_Plot_YardFence) | 0.19 | TownEdges | (-68.9, 2.9, -136.2) |
| placement | Ground in World | CatCafe_Square_Garden in CatCafe_Square_Garden | 0.1 | TownSquare | (-59.5, 0, -26) |
| inside one model | CatCafe_Street_CodesCat in CodesCat (CatCafe_Street_CodesCat) | CatCafe_Street_CodesCat in CodesCat (CatCafe_Street_CodesCat) | 0.6 | CodesCat | (-30.4, 4.4, -14.7) |
| inside one model | CatCafe_Street_FishMarket in FishMarket (CatCafe_Street_FishMarket) | CatCafe_Street_FishMarket in FishMarket (CatCafe_Street_FishMarket) | 0.55 | FishMarket | (29.5, 0.3, 12.3) |
| inside one model | CatCafe_Square_SignArch in CatCafe_Square_SignArch | CatCafe_Square_SignArch_Flowers in CatCafe_Square_SignArch | 0.54 | TownSquare | (17.6, 8.3, -32.3) |
| inside one model | CatCafe_Street_CodesCat in CodesCat (CatCafe_Street_CodesCat) | CatCafe_Street_CodesCat_Cat_Body in CodesCat (CatCafe_Street_CodesCat) | 0.54 | CodesCat | (-28.7, 3.2, -16.4) |
| inside one model | CatCafe_Street_FishMarket in FishMarket (CatCafe_Street_FishMarket) | CatCafe_Street_FishMarket_Cat_Body in FishMarket (CatCafe_Street_FishMarket) | 0.52 | FishMarket | (28.8, 3.1, 16.4) |
| inside one model | CatCafe_Town_WelcomeArch in Arch (CatCafe_Town_WelcomeArch) | CatCafe_Town_WelcomeArch_Flowers in Arch (CatCafe_Town_WelcomeArch) | 0.51 | Arch | (-16.2, 0.9, -139.7) |
| inside one model | CatCafe_Town_Backdrop in CatCafe_Town_Backdrop | CatCafe_Town_Backdrop in CatCafe_Town_Backdrop | 0.5 | CatCafe_Town_Backdrop | (96, 4, -31.8) |
| inside one model | GardenWall in TownSquare | TownHedge in TownEdges | 0.5 | TownSquare | (-68.8, 2, 0) |
| inside one model | CatCafe_Square_Cannon in TownCannon (CatCafe_Square_Cannon) | CatCafe_Square_Cannon_Statue in TownCannon (CatCafe_Square_Cannon) | 0.5 | Cannons | (3, 2.2, -4.1) |
| inside one model | CatCafe_Town_Backdrop_Hills in CatCafe_Town_Backdrop | CatCafe_Town_Backdrop_HillsFar in CatCafe_Town_Backdrop | 0.47 | CatCafe_Town_Backdrop | (-178.5, -28.6, 52.5) |
| inside one model | CatCafe_Town_WelcomeArch in Arch (CatCafe_Town_WelcomeArch) | CatCafe_Town_WelcomeArch in Arch (CatCafe_Town_WelcomeArch) | 0.44 | Arch | (18.1, 14.2, -139) |
| inside one model | CatCafe_Town_LeaderboardRow_Index in Leaderboards (CatCafe_Town_LeaderboardRow) | CatCafe_Town_LeaderboardRow_Playtime in Leaderboards (CatCafe_Town_LeaderboardRow) | 0.4 | Leaderboards | (40, 5.4, -3.4) |
| inside one model | CatCafe_Town_LeaderboardRow_Playtime in Leaderboards (CatCafe_Town_LeaderboardRow) | CatCafe_Town_LeaderboardRow_Money in Leaderboards (CatCafe_Town_LeaderboardRow) | 0.4 | Leaderboards | (40, 5.4, 3.4) |
| inside one model | CatCafe_Street_BellhopStand in BellhopStand (CatCafe_Street_BellhopStand) | CatCafe_Street_BellhopStand in BellhopStand (CatCafe_Street_BellhopStand) | 0.4 | BellhopStand | (-38.1, 2.1, -1.4) |
| inside one model | CatCafe_Town_Backdrop in CatCafe_Town_Backdrop | CatCafe_Town_Backdrop_Hills in CatCafe_Town_Backdrop | 0.37 | CatCafe_Town_Backdrop | (-98.9, 5.4, -1.2) |
| inside one model | CatCafe_Street_SpinWheel in SpinWheel (CatCafe_Street_SpinWheel) | CatCafe_Street_SpinWheel_Wheel in SpinWheel (CatCafe_Street_SpinWheel) | 0.27 | SpinWheel | (-28.8, 4.8, 16.5) |
| inside one model | CatCafe_Town_LeaderboardRow in Leaderboards (CatCafe_Town_LeaderboardRow) | CatCafe_Town_LeaderboardRow_Index in Leaderboards (CatCafe_Town_LeaderboardRow) | 0.26 | Leaderboards | (40, 1.9, -10) |
| inside one model | CatCafe_Town_LeaderboardRow in Leaderboards (CatCafe_Town_LeaderboardRow) | CatCafe_Town_LeaderboardRow_Money in Leaderboards (CatCafe_Town_LeaderboardRow) | 0.26 | Leaderboards | (40, 1.9, 10) |
| inside one model | CatCafe_Street_SpinWheel_Cat_Body in SpinWheel (CatCafe_Street_SpinWheel) | CatCafe_Street_SpinWheel_Cat_Tail in SpinWheel (CatCafe_Street_SpinWheel) | 0.22 | SpinWheel | (-25.3, 2.5, 19.7) |
| inside one model | CatCafe_Street_CodesCat_Cat_Body in CodesCat (CatCafe_Street_CodesCat) | CatCafe_Street_CodesCat_Cat_Tail in CodesCat (CatCafe_Street_CodesCat) | 0.21 | CodesCat | (-28.5, 2.3, -17.2) |
| inside one model | CatCafe_Street_BellhopStand_Cat_Body in BellhopStand (CatCafe_Street_BellhopStand) | CatCafe_Street_BellhopStand_Cat_Tail in BellhopStand (CatCafe_Street_BellhopStand) | 0.2 | BellhopStand | (-37.9, 2.9, -0.7) |
| inside one model | CatCafe_Town_LeaderboardRow_Playtime in Leaderboards (CatCafe_Town_LeaderboardRow) | CatCafe_Town_LeaderboardRow_Playtime in Leaderboards (CatCafe_Town_LeaderboardRow) | 0.18 | Leaderboards | (40, 10.6, 2.7) |
| inside one model | CatCafe_Square_Cannon_Turret in TownCannon (CatCafe_Square_Cannon) | CatCafe_Square_Cannon_Turret in TownCannon (CatCafe_Square_Cannon) | 0.18 | Cannons | (-2.1, 4.1, 0.2) |
| inside one model | CatCafe_Street_SpinWheel in SpinWheel (CatCafe_Street_SpinWheel) | CatCafe_Street_SpinWheel in SpinWheel (CatCafe_Street_SpinWheel) | 0.17 | SpinWheel | (-28.1, 2, 16.3) |
| inside one model | CatCafe_Square_Cannon_Turret in TownCannon (CatCafe_Square_Cannon) | CatCafe_Square_Cannon_MoonCover in TownCannon (CatCafe_Square_Cannon) | 0.12 | Cannons | (-1.1, 12.1, 4) |
| inside one model | CatCafe_Street_SpinWheel_Wheel in SpinWheel (CatCafe_Street_SpinWheel) | CatCafe_Street_SpinWheel_Wheel in SpinWheel (CatCafe_Street_SpinWheel) | 0.09 | SpinWheel | (-26.8, 7.1, 17.5) |
| inside one model | CatCafe_Street_FishMarket in FishMarket (CatCafe_Street_FishMarket) | CatCafe_Street_FishMarket_Cat_Prop in FishMarket (CatCafe_Street_FishMarket) | 0.08 | FishMarket | (29.3, 4.6, 16.8) |

### Clipping (6)

| part | sunk into | deepest | pokes through | where | at |
|---|---|---|---|---|---|
| Ground in World | CatCafe_Town_Backdrop_Hills in CatCafe_Town_Backdrop | 18.89 |  | CatCafe_Town_Backdrop | (84.6, -0.5, 151.3) |
| CatCafe_Square_Paving in CatCafe_Square_Paving | CatCafe_Town_Backdrop in CatCafe_Town_Backdrop | 1.06 |  | TownSquare | (82, 0.1, -5.7) |
| Sidewalk in World | CatCafe_Town_WelcomeArch in Arch (CatCafe_Town_WelcomeArch) | 0.3 |  | Arch | (-17.9, 0.1, -138.4) |
| CatCafe_Town_WelcomeArch in Arch (CatCafe_Town_WelcomeArch) | FrontGarden in Plot_5 | 0.2 |  | Arch | (-20.1, 0, -136.9) |
| CatCafe_Square_Lamp in CatCafe_Square_Lamp | CatCafe_Square_BuntingShort in CatCafe_Square_BuntingShort | 0.18 |  | TownSquare | (-47, 9.6, 8.2) |
| CatCafe_Square_Lamp in CatCafe_Square_Lamp | CatCafe_Square_Bunting in CatCafe_Square_Bunting | 0.18 |  | TownSquare | (-47, 9.6, -8.8) |

## Areas

### Floating (0)


### Seams (0)


### Clipping (0)

