# Cafe fit check

Made by `games/cat-cafe/tools/cloudcheck/cafefit.mjs` in 67.5 s: the real `WorldBuilder.build()` with every model in `assets/cat-cafe/rbx/`, the eight cafes at tiers 0, 1, 2, 3, 4, 5, 5, 5 (0 is For Rent), each owned one dressed in full (cafefit-dress.luau) with DuckFountain, BathtubSofa, HollowLogBooth, PicnicTable, PorchSwing rotated over the eight decor spots. 33313 parts in the hometown.

| check | rows |
|---|---|
| dressed pieces clipping | 29 |
| customer route legs blocked | 0 |
| back doors with something in the way | 0 of 7 |
| town rows (floating, seams, clipping) | 47 |
| intro cameras inside a part / sight lines crossed | 0 / 66 of 248 |

## Dressed pieces clipping (decor at the spots, lawn, tables and chairs, beds, espresso, Lucky Cat)

| piece | sunk into | deepest | cafes (tier) |
|---|---|---|---|
| CatCafe_Decor_PorchSwing in Spot2_CatCafe_Decor_PorchSwing (CatCafe_Decor_PorchSwing) | CatCafe_Plot_Tier4 in Tier4 (CatCafe_Plot_Tier4) | 0.83 | 7 (T5) |
| CatCafe_Decor_DuckFountain in Spot2_CatCafe_Decor_DuckFountain (CatCafe_Decor_DuckFountain) | CatCafe_Plot_Tier4 in Tier4 (CatCafe_Plot_Tier4) | 0.72 | 8 (T5) |
| CatCafe_Decor_HollowLogBooth in Spot2_CatCafe_Decor_HollowLogBooth (CatCafe_Decor_HollowLogBooth) | CatCafe_Plot_Tier4 in Tier4 (CatCafe_Plot_Tier4) | 0.59 | 5 (T4) |
| CatCafe_Decor_PorchSwing in Spot2_CatCafe_Decor_PorchSwing (CatCafe_Decor_PorchSwing) | CatCafe_Plot_Tier4_Glass in Tier4 (CatCafe_Plot_Tier4) | 0.50 | 7 (T5) |
| CatCafe_Decor_DuckFountain_Water in Spot2_CatCafe_Decor_DuckFountain (CatCafe_Decor_DuckFountain) | CatCafe_Plot_Tier4_Glass in Tier4 (CatCafe_Plot_Tier4) | 0.48 | 8 (T5) |
| CatCafe_Decor_DuckFountain_Glow in Spot2_CatCafe_Decor_DuckFountain (CatCafe_Decor_DuckFountain) | CatCafe_Plot_Tier4_Glass in Tier4 (CatCafe_Plot_Tier4) | 0.45 | 8 (T5) |
| CatCafe_Decor_DuckFountain in Spot2_CatCafe_Decor_DuckFountain (CatCafe_Decor_DuckFountain) | CatCafe_Plot_Tier4_Glass in Tier4 (CatCafe_Plot_Tier4) | 0.44 | 8 (T5) |
| CatCafe_Decor_HollowLogBooth in Spot1_CatCafe_Decor_HollowLogBooth (CatCafe_Decor_HollowLogBooth) | CatCafe_Furniture_CatBed in NapBed_1 (CatCafe_Furniture_CatBed) | 0.41 | 6 (T5) |
| CatCafe_Decor_HollowLogBooth in Spot2_CatCafe_Decor_HollowLogBooth (CatCafe_Decor_HollowLogBooth) | CatCafe_Plot_Tier4_Glass in Tier4 (CatCafe_Plot_Tier4) | 0.40 | 5 (T4) |
| CatCafe_Decor_DuckFountain_Water in Spot2_CatCafe_Decor_DuckFountain (CatCafe_Decor_DuckFountain) | CatCafe_Plot_Tier4_Water in Tier4 (CatCafe_Plot_Tier4) | 0.38 | 8 (T5) |
| CatCafe_Decor_PorchSwing in Spot2_CatCafe_Decor_PorchSwing (CatCafe_Decor_PorchSwing) | CatCafe_Plot_Tier4_Water in Tier4 (CatCafe_Plot_Tier4) | 0.38 | 7 (T5) |
| CatCafe_Decor_HollowLogBooth in Spot2_CatCafe_Decor_HollowLogBooth (CatCafe_Decor_HollowLogBooth) | CatCafe_Decor_WindowPlants in plants (CatCafe_Decor_WindowPlants) | 0.38 | 5 (T4) |
| CatCafe_Decor_DuckFountain_Glow in Spot2_CatCafe_Decor_DuckFountain (CatCafe_Decor_DuckFountain) | CatCafe_Plot_Tier4_Water in Tier4 (CatCafe_Plot_Tier4) | 0.35 | 8 (T5) |
| CatCafe_Decor_DuckFountain in Spot2_CatCafe_Decor_DuckFountain (CatCafe_Decor_DuckFountain) | CatCafe_Plot_Tier4_Water in Tier4 (CatCafe_Plot_Tier4) | 0.34 | 8 (T5) |
| CatCafe_Decor_PorchSwing in Spot5_CatCafe_Decor_PorchSwing (CatCafe_Decor_PorchSwing) | CatCafe_Decor_HollowLogBooth in Spot8_CatCafe_Decor_HollowLogBooth (CatCafe_Decor_HollowLogBooth) | 0.32 | 4 (T3) |
| CatCafe_Decor_HollowLogBooth in Spot2_CatCafe_Decor_HollowLogBooth (CatCafe_Decor_HollowLogBooth) | CatCafe_Plot_Tier4_Water in Tier4 (CatCafe_Plot_Tier4) | 0.30 | 5 (T4) |
| CatCafe_Decor_PorchSwing in Spot1_CatCafe_Decor_PorchSwing (CatCafe_Decor_PorchSwing) | CatCafe_Furniture_CatBed in NapBed_1 (CatCafe_Furniture_CatBed) | 0.28 | 3 (T2), 8 (T5) |
| CatCafe_Decor_PorchSwing in Spot2_CatCafe_Decor_PorchSwing (CatCafe_Decor_PorchSwing) | CatCafe_Decor_WindowPlants in plants (CatCafe_Decor_WindowPlants) | 0.26 | 2 (T1), 7 (T5) |
| CatCafe_Decor_DuckFountain_Water in Spot2_CatCafe_Decor_DuckFountain (CatCafe_Decor_DuckFountain) | CatCafe_Plot_Tier4 in Tier4 (CatCafe_Plot_Tier4) | 0.25 | 8 (T5) |
| CatCafe_Decor_HollowLogBooth in Spot6_CatCafe_Decor_HollowLogBooth (CatCafe_Decor_HollowLogBooth) | CatCafe_Plot_BackDoor in BackDoorArt (CatCafe_Plot_BackDoor) | 0.23 | 6 (T5) |
| CatCafe_Decor_HollowLogBooth_Lights_Glow in Spot2_CatCafe_Decor_HollowLogBooth (CatCafe_Decor_HollowLogBooth) | CatCafe_Plot_Tier4_Glass in Tier4 (CatCafe_Plot_Tier4) | 0.21 | 5 (T4) |
| CatCafe_Decor_BathtubSofa in Spot5_CatCafe_Decor_BathtubSofa (CatCafe_Decor_BathtubSofa) | CatCafe_Decor_PorchSwing in Spot8_CatCafe_Decor_PorchSwing (CatCafe_Decor_PorchSwing) | 0.18 | 6 (T5) |
| CatCafe_Decor_BathtubSofa in Spot2_CatCafe_Decor_BathtubSofa (CatCafe_Decor_BathtubSofa) | CatCafe_Decor_WindowPlants in plants (CatCafe_Decor_WindowPlants) | 0.17 | 4 (T3) |
| CatCafe_Decor_HollowLogBooth in Spot2_CatCafe_Decor_HollowLogBooth (CatCafe_Decor_HollowLogBooth) | CatCafe_Plot_Interior in Interior (CatCafe_Plot_Interior) | 0.17 | 5 (T4), 6 (T5) |
| CatCafe_Decor_DuckFountain_Ducklings_Spin in Spot2_CatCafe_Decor_DuckFountain (CatCafe_Decor_DuckFountain) | CatCafe_Plot_Tier4 in Tier4 (CatCafe_Plot_Tier4) | 0.17 | 8 (T5) |
| CatCafe_Decor_BathtubSofa in Spot2_CatCafe_Decor_BathtubSofa (CatCafe_Decor_BathtubSofa) | CatCafe_Plot_Interior in Interior (CatCafe_Plot_Interior) | 0.15 | 4 (T3), 5 (T4) |
| CatCafe_Decor_DuckFountain in Spot2_CatCafe_Decor_DuckFountain (CatCafe_Decor_DuckFountain) | CatCafe_Decor_WindowPlants in plants (CatCafe_Decor_WindowPlants) | 0.15 | 3 (T2), 8 (T5) |
| CatCafe_Decor_DuckFountain_Glow in Spot2_CatCafe_Decor_DuckFountain (CatCafe_Decor_DuckFountain) | CatCafe_Decor_WindowPlants in plants (CatCafe_Decor_WindowPlants) | 0.14 | 3 (T2), 8 (T5) |
| CatCafe_Decor_DuckFountain in Spot6_CatCafe_Decor_DuckFountain (CatCafe_Decor_DuckFountain) | CatCafe_Plot_BackDoor in BackDoorArt (CatCafe_Plot_BackDoor) | 0.12 | 4 (T3) |

## Customer routes (Entry, Door, Order, Aisle, Approach, seat; a body 1.6 wide from 0.8 to 4.5 up)

84 chairs walked.

- cafe 2 (T1) in plot space: Entry (0.0, 0.0, -21.0), Door (0.0, 0.0, -14.0), Order (0.0, 0.0, 8.0)

Nothing drawn stands in any route.

## Back door to the old yard gate (3 wide, from 1.2 up, straight out to the yard fence, which closes the gate since F84)

| cafe (tier) | back door (plot space) | yard fence back z | low strips out from the door | in the way |
|---|---|---|---|---|
| 2 (T1) | (-8.00, 3.75, 14.50) | 24.90 | none | clear |
| 3 (T2) | (-8.00, 3.75, 14.50) | 24.90 | none | clear |
| 4 (T3) | (-8.00, 3.75, 14.50) | 24.90 | none | clear |
| 5 (T4) | (-8.00, 3.75, 14.50) | 24.90 | Tier4 x -11.50 to -4.50 | clear |
| 6 (T5) | (-8.00, 3.75, 14.50) | 24.90 | Tier4 x -11.50 to -4.50 | clear |
| 7 (T5) | (-8.00, 3.75, 14.50) | 24.90 | Tier4 x -11.50 to -4.50 | clear |
| 8 (T5) | (-8.00, 3.75, 14.50) | 24.90 | Tier4 x -11.50 to -4.50 | clear |

## Lawn fence ends and the cafe front (plot space)

| cafe (tier) | fence x | fence z | shell x | shell front z | x gap left, right |
|---|---|---|---|---|---|
| 2 (T1) | -19.14 to 19.14 | -20.07 to -19.63 | -19.48 to 19.48 | -15.40 | 0.34, 0.34 |
| 3 (T2) | -19.18 to 19.18 | -20.23 to -19.47 | -19.48 to 19.48 | -15.40 | 0.30, 0.30 |
| 4 (T3) | -19.12 to 19.09 | -19.97 to -19.71 | -19.48 to 19.48 | -15.40 | 0.36, 0.39 |
| 5 (T4) | -19.00 to 19.00 | -20.29 to -19.45 | -19.48 to 19.48 | -15.40 | 0.48, 0.48 |
| 6 (T5) | -19.14 to 19.14 | -20.07 to -19.63 | -19.48 to 19.48 | -15.40 | 0.34, 0.34 |
| 7 (T5) | -19.18 to 19.18 | -20.23 to -19.47 | -19.48 to 19.48 | -15.40 | 0.30, 0.30 |
| 8 (T5) | -19.12 to 19.09 | -19.97 to -19.71 | -19.48 to 19.48 | -15.40 | 0.36, 0.39 |

## Town and square from the scan

47 distinct rows outside the cafes (world-scan.md has them in full).

| check | place | parts | size |
|---|---|---|---|
| gaps | CatCafe_Town_Backdrop | CatCafe_Town_Backdrop in CatCafe_Town_Backdrop / CatCafe_Town_Backdrop_Hills in CatCafe_Town_Backdrop | 0.30 |
| gaps | CatCafe_Town_Backdrop | CatCafe_Town_Backdrop in CatCafe_Town_Backdrop / CatCafe_Town_Backdrop in CatCafe_Town_Backdrop | 0.53 |
| gaps | TownEdges | TownHedge in TownEdges / CatCafe_Plot_YardFence in YardFence (CatCafe_Plot_YardFence) | 0.18 |
| gaps | TownSquare | GardenWall in TownSquare / TownHedge in TownEdges | 0.50 |
| gaps | TownSquare | GardenWall in TownSquare / CatCafe_Square_Garden in CatCafe_Square_Garden | 0.50 |
| gaps | TownSquare | Ground in World / CatCafe_Square_Garden in CatCafe_Square_Garden | 0.10 |
| gaps | BellhopStand | CatCafe_Street_BellhopStand in BellhopStand (CatCafe_Street_BellhopStand) / CatCafe_Street_BellhopStand in BellhopStand (CatCafe_Street_BellhopStand) | 0.40 |
| gaps | BellhopStand | CatCafe_Street_BellhopStand_Cat_Body in BellhopStand (CatCafe_Street_BellhopStand) / CatCafe_Street_BellhopStand_Cat_Tail in BellhopStand (CatCafe_Street_BellhopStand) | 0.20 |
| gaps | CodesCat | CatCafe_Street_CodesCat in CodesCat (CatCafe_Street_CodesCat) / CatCafe_Street_CodesCat in CodesCat (CatCafe_Street_CodesCat) | 0.15 |
| gaps | CodesCat | CatCafe_Street_CodesCat in CodesCat (CatCafe_Street_CodesCat) / CatCafe_Street_CodesCat_Cat_Body in CodesCat (CatCafe_Street_CodesCat) | 0.54 |
| gaps | CodesCat | CatCafe_Street_CodesCat_Cat_Body in CodesCat (CatCafe_Street_CodesCat) / CatCafe_Street_CodesCat_Cat_Tail in CodesCat (CatCafe_Street_CodesCat) | 0.21 |
| gaps | SpinWheel | CatCafe_Street_SpinWheel in SpinWheel (CatCafe_Street_SpinWheel) / CatCafe_Street_SpinWheel in SpinWheel (CatCafe_Street_SpinWheel) | 0.16 |
| gaps | SpinWheel | CatCafe_Street_SpinWheel in SpinWheel (CatCafe_Street_SpinWheel) / CatCafe_Street_SpinWheel_Wheel in SpinWheel (CatCafe_Street_SpinWheel) | 0.27 |
| gaps | SpinWheel | CatCafe_Street_SpinWheel_Cat_Body in SpinWheel (CatCafe_Street_SpinWheel) / CatCafe_Street_SpinWheel_Cat_Tail in SpinWheel (CatCafe_Street_SpinWheel) | 0.22 |
| gaps | TownEdges | TownHedge in TownEdges / CatCafe_Town_WelcomeArch in Arch (CatCafe_Town_WelcomeArch) | 0.30 |
| gaps | Arch | CatCafe_Town_WelcomeArch in Arch (CatCafe_Town_WelcomeArch) / CatCafe_Plot_Cafe_Mint_Trim in Shell (CatCafe_Plot_Cafe_Mint) | 0.30 |
| gaps | Arch | CatCafe_Town_WelcomeArch in Arch (CatCafe_Town_WelcomeArch) / CatCafe_Plot_Cafe_Butter_Trim in Shell (CatCafe_Plot_Cafe_Butter) | 0.30 |
| gaps | Arch | CatCafe_Town_WelcomeArch in Arch (CatCafe_Town_WelcomeArch) / CatCafe_Town_WelcomeArch in Arch (CatCafe_Town_WelcomeArch) | 0.15 |
| gaps | Arch | CatCafe_Town_WelcomeArch in Arch (CatCafe_Town_WelcomeArch) / CatCafe_Town_WelcomeArch_Flowers in Arch (CatCafe_Town_WelcomeArch) | 0.51 |
| gaps | Cannons | CatCafe_Square_Cannon_Turret in TownCannon (CatCafe_Square_Cannon) / CatCafe_Square_Cannon_Turret in TownCannon (CatCafe_Square_Cannon) | 0.10 |
| gaps | Cannons | CatCafe_Square_Cannon in TownCannon (CatCafe_Square_Cannon) / CatCafe_Square_Cannon_Statue in TownCannon (CatCafe_Square_Cannon) | 0.50 |
| gaps | Arch | CatCafe_Town_WelcomeArch in Arch (CatCafe_Town_WelcomeArch) / CatCafe_Plot_Cafe_Blush_Trim in Shell (CatCafe_Plot_Cafe_Blush) | 0.30 |
| gaps | Arch | CatCafe_Town_WelcomeArch in Arch (CatCafe_Town_WelcomeArch) / CatCafe_Plot_Cafe_Lilac_Trim in Shell (CatCafe_Plot_Cafe_Lilac) | 0.30 |
| gaps | FishMarket | CatCafe_Street_FishMarket in FishMarket (CatCafe_Street_FishMarket) / CatCafe_Street_FishMarket in FishMarket (CatCafe_Street_FishMarket) | 0.20 |
| gaps | FishMarket | CatCafe_Street_FishMarket in FishMarket (CatCafe_Street_FishMarket) / CatCafe_Street_FishMarket_Cat_Body in FishMarket (CatCafe_Street_FishMarket) | 0.52 |
| gaps | FishMarket | CatCafe_Street_FishMarket in FishMarket (CatCafe_Street_FishMarket) / CatCafe_Street_FishMarket_Cat_Prop in FishMarket (CatCafe_Street_FishMarket) | 0.08 |
| gaps | Leaderboards | CatCafe_Town_LeaderboardRow in Leaderboards (CatCafe_Town_LeaderboardRow) / CatCafe_Town_LeaderboardRow_Index in Leaderboards (CatCafe_Town_LeaderboardRow) | 0.25 |
| gaps | Leaderboards | CatCafe_Town_LeaderboardRow_Index in Leaderboards (CatCafe_Town_LeaderboardRow) / CatCafe_Town_LeaderboardRow_Playtime in Leaderboards (CatCafe_Town_LeaderboardRow) | 0.40 |
| gaps | Leaderboards | CatCafe_Town_LeaderboardRow_Playtime in Leaderboards (CatCafe_Town_LeaderboardRow) / CatCafe_Town_LeaderboardRow_Money in Leaderboards (CatCafe_Town_LeaderboardRow) | 0.40 |
| gaps | Leaderboards | CatCafe_Town_LeaderboardRow in Leaderboards (CatCafe_Town_LeaderboardRow) / CatCafe_Town_LeaderboardRow_Money in Leaderboards (CatCafe_Town_LeaderboardRow) | 0.25 |
| gaps | CatCafe_Town_Backdrop | CatCafe_Town_Backdrop_Hills in CatCafe_Town_Backdrop / CatCafe_Town_Backdrop_Flowers in CatCafe_Town_Backdrop | 0.54 |
| gaps | TownSquare | CatCafe_Square_SignArch in CatCafe_Square_SignArch / CatCafe_Square_SignArch_Flowers in CatCafe_Square_SignArch | 0.15 |
| gaps | CatCafe_Town_Backdrop | CatCafe_Town_Backdrop in CatCafe_Town_Backdrop / CatCafe_Town_Backdrop_Sails in CatCafe_Town_Backdrop | 0.45 |
| gaps | CatCafe_Town_Backdrop | CatCafe_Town_Backdrop_Hills in CatCafe_Town_Backdrop / CatCafe_Town_Backdrop_HillsFar in CatCafe_Town_Backdrop | 0.47 |
| gaps | Cannons | CatCafe_Square_Cannon_Turret in TownCannon (CatCafe_Square_Cannon) / CatCafe_Square_Cannon_MoonCover in TownCannon (CatCafe_Square_Cannon) | 0.12 |
| gaps | SpinWheel | CatCafe_Street_SpinWheel_Wheel in SpinWheel (CatCafe_Street_SpinWheel) / CatCafe_Street_SpinWheel_Wheel in SpinWheel (CatCafe_Street_SpinWheel) | 0.09 |
| gaps | Leaderboards | CatCafe_Town_LeaderboardRow_Playtime in Leaderboards (CatCafe_Town_LeaderboardRow) / CatCafe_Town_LeaderboardRow_Playtime in Leaderboards (CatCafe_Town_LeaderboardRow) | 0.18 |
| clips | CatCafe_Town_Backdrop | Ground in World / CatCafe_Town_Backdrop_Hills in CatCafe_Town_Backdrop | 16.04 |
| clips | TownSquare | CatCafe_Square_Paving in CatCafe_Square_Paving / CatCafe_Town_Backdrop_Hills in CatCafe_Town_Backdrop | 3.03 |
| clips | TownSquare | CatCafe_Square_Paving in CatCafe_Square_Paving / CatCafe_Town_Backdrop in CatCafe_Town_Backdrop | 0.30 |
| clips | Arch | CatCafe_Town_WelcomeArch in Arch (CatCafe_Town_WelcomeArch) / FrontGarden in Plot_5 | 0.20 |
| clips | Arch | CatCafe_Town_WelcomeArch in Arch (CatCafe_Town_WelcomeArch) / FrontGarden in Plot_7 | 0.20 |
| clips | Arch | Sidewalk in World / CatCafe_Town_WelcomeArch in Arch (CatCafe_Town_WelcomeArch) | 0.30 |
| clips | Arch | CatCafe_Town_WelcomeArch in Arch (CatCafe_Town_WelcomeArch) / FrontGarden in Plot_6 | 0.20 |
| clips | Arch | CatCafe_Town_WelcomeArch in Arch (CatCafe_Town_WelcomeArch) / FrontGarden in Plot_8 | 0.20 |
| clips | TownSquare | CatCafe_Square_Lamp in CatCafe_Square_Lamp / CatCafe_Square_Bunting in CatCafe_Square_Bunting | 0.18 |
| clips | TownSquare | CatCafe_Square_Lamp in CatCafe_Square_Lamp / CatCafe_Square_BuntingShort in CatCafe_Square_BuntingShort | 0.18 |

## Intro cameras (Intro.shots on a new save, every cafe)

248 camera places over 8 cafes; 0 inside a part, 66 with something in the sight line.

| place in the intro | cafes | camera inside | first in the sight line (how far along) |
|---|---|---|---|
| shot 1 cut 1 via | 1 2 |  | CatCafe_Square_SignArch in CatCafe_Square_SignArch (78% to 78%) |
| shot 6 cut 1 from | 1 2 3 4 5 6 7 8 |  | Bars in ParkGate (CatCafe_Park_GateF85) (73% to 73%) |
| shot 6 cut 1 to | 1 2 3 4 5 6 7 8 |  | Bars in ParkGate (CatCafe_Park_GateF85) (71% to 71%) |
| shot 6 cut 2 from | 1 2 3 4 5 6 7 8 |  | Bars in NeighbourhoodGate (CatCafe_Neighbourhood_GateF85) (73% to 73%) |
| shot 6 cut 2 to | 1 2 3 4 5 6 7 8 |  | Bars in NeighbourhoodGate (CatCafe_Neighbourhood_GateF85) (71% to 71%) |
| shot 6 cut 3 from | 1 2 3 4 5 6 7 8 |  | Bars in WoodsGate (CatCafe_Woods_Gate) (73% to 73%) |
| shot 6 cut 3 to | 1 2 3 4 5 6 7 8 |  | Bars in WoodsGate (CatCafe_Woods_Gate) (71% to 71%) |
| shot 6 cut 4 from | 1 2 3 4 5 6 7 8 |  | Bars in SewerGate (CatCafe_Sewer_Gate) (73% to 73%) |
| shot 6 cut 4 to | 1 2 3 4 5 6 7 8 |  | Bars in SewerGate (CatCafe_Sewer_Gate) (71% to 71%) |
