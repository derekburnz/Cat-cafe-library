# World scan

Made by `games/cat-cafe/tools/cloudcheck/worldscan.mjs`: the real `WorldBuilder.build()` run in the cloud with every model in `assets/cat-cafe/rbx/`, each cafe dressed at Tier 5 with its patio open. 46259 parts, 39925 of them drawn, 138 s. Every part is checked as a box (a cylinder or ball as the box round it), so a reported gap is at least that wide and a reported overlap at least that deep.

| | Cafes | Town | Areas | rows in the CSV |
|---|---|---|---|---|
| Floating: drawn parts joined to nothing that reaches the ground (gap over 0.1 studs) | 4 | 3 | 5 | 87 |
| Seams: two faces 0.05 to 0.6 studs apart with the space between them open | 10 | 9 | 26 | 3448 |
| Clipping: a part of one placed model at least 0.12 studs into another model | 1 | 1 | 20 | 158 |

Rows are folded: the eight cafes and the area sets' numbered pieces repeat, so one row stands for every copy, with `where` listing them and the worst copy's position. Positions are world studs (x, y, z) with y up and the Town Square at (0, 0, 0). "Placement" rows are between two separately placed things (fixed where they are placed, or by moving one model's pieces); "inside one model" rows are within one model file.

## Cafes

### Floating (4)

| scope | what | parts | where | at | gap to the nearest part | drop to the part under it |
|---|---|---|---|---|---|---|
| placement, lights | Interior (CatCafe_Plot_Interior): CatCafe_Plot_Interior, CatCafe_Plot_Interior_StringLights_Bulbs | 15 | Plot_1 Plot_2 Plot_3 Plot_4 Plot_5 Plot_6 Plot_7 Plot_8 | (-51.6, 11.1, -67) | 0.2 to CatCafe_Plot_Cafe_Mint_Wallpaper in Shell (CatCafe_Plot_Cafe_Mint) | 0.45 to CatCafe_Plot_Interior in Interior (CatCafe_Plot_Interior) |
| placement, lights | Tier3 (CatCafe_Plot_Tier3): CatCafe_Plot_Tier3, CatCafe_Plot_Tier3_StringLights_Bulbs | 15 | Plot_1 Plot_2 Plot_3 Plot_4 Plot_5 Plot_6 Plot_7 Plot_8 | (-19.8, 8.9, -68.5) | 0.13 to CatCafe_Plot_Cafe_Mint in Shell (CatCafe_Plot_Cafe_Mint) | 3.22 to CatCafe_Plot_Tier3 in Tier3 (CatCafe_Plot_Tier3) |
| placement | Tier3 (CatCafe_Plot_Tier3): CatCafe_Plot_Tier3, CatCafe_Plot_Tier3_Sign_Tube | 7 | Plot_1 Plot_2 Plot_3 Plot_4 Plot_5 Plot_6 Plot_7 Plot_8 | (-23.8, 4.1, -69) | 0.1 to CatCafe_Plot_Cafe_Mint_Glass in Shell (CatCafe_Plot_Cafe_Mint) | 0.89 to CatCafe_Plot_Cafe_Mint in Shell (CatCafe_Plot_Cafe_Mint) |
| inside one model | Tier5 (CatCafe_Plot_Tier5): CatCafe_Plot_Tier5 | 20 | Plot_1 Plot_2 Plot_3 Plot_4 Plot_5 Plot_6 Plot_7 Plot_8 | (-22.8, 27.6, -58) | 0.39 to CatCafe_Plot_Tier5 in Tier5 (CatCafe_Plot_Tier5) | 0.33 to CatCafe_Plot_Tier5 in Tier5 (CatCafe_Plot_Tier5) |

### Seams (10)

| scope | between | and | widest gap | where | at |
|---|---|---|---|---|---|
| placement | CatCafe_Plot_Cafe_Mint_Glass in Shell (CatCafe_Plot_Cafe_Mint) | CatCafe_Plot_Interior in Interior (CatCafe_Plot_Interior) | 0.57 | Plot_1 Plot_2 Plot_3 Plot_4 Plot_5 Plot_6 Plot_7 Plot_8 | (-32.3, 5.8, -120.1) |
| placement | CatCafe_Plot_Cafe_Mint_Roof in Shell (CatCafe_Plot_Cafe_Mint) | CatCafe_Plot_Interior in Interior (CatCafe_Plot_Interior) | 0.47 | Plot_1 Plot_2 Plot_3 Plot_4 Plot_5 Plot_6 Plot_7 Plot_8 | (-32, 12.7, -67) |
| placement | CatCafe_Plot_Cafe_Mint_Wallpaper in Shell (CatCafe_Plot_Cafe_Mint) | CatCafe_Plot_Interior in Interior (CatCafe_Plot_Interior) | 0.4 | Plot_1 Plot_2 Plot_3 Plot_4 Plot_5 Plot_6 Plot_7 Plot_8 | (-51.8, 9.3, -71.5) |
| placement | CatCafe_Plot_Cafe_Mint_Glass in Shell (CatCafe_Plot_Cafe_Mint) | CatCafe_Plot_Tier3 in Tier3 (CatCafe_Plot_Tier3) | 0.27 | Plot_1 Plot_2 Plot_3 Plot_4 Plot_5 Plot_6 Plot_7 Plot_8 | (-23.7, 4.5, -114.5) |
| placement | Ground in World | FenceSide in Plot_5 | 0.2 | Plot_1 Plot_2 Plot_3 Plot_4 Plot_5 Plot_6 Plot_7 Plot_8 | (-58, 0.1, -120.5) |
| placement | Ground in World | CatCafe_Plot_Cafe_Mint in Shell (CatCafe_Plot_Cafe_Mint) | 0.2 | Plot_1 Plot_2 Plot_3 Plot_4 Plot_5 Plot_6 Plot_7 Plot_8 | (-51.6, 0.1, -121.3) |
| placement | Ground in World | CatCafe_Plot_Cafe_Mint_Paint in Shell (CatCafe_Plot_Cafe_Mint) | 0.2 | Plot_1 Plot_2 Plot_3 Plot_4 Plot_5 Plot_6 Plot_7 Plot_8 | (-52.6, 0.1, -88) |
| placement | CatCafe_Plot_Interior in Interior (CatCafe_Plot_Interior) | CatCafe_Furniture_CatBed in bed_1 (CatCafe_Furniture_CatBed) | 0.12 | Plot_1 Plot_2 Plot_3 Plot_4 Plot_5 Plot_6 Plot_7 Plot_8 | (-24.2, 0.6, -118.5) |
| placement | CatCafe_Plot_Cafe_Mint_Glass in Shell (CatCafe_Plot_Cafe_Mint) | CatCafe_Plot_Tier3_Sign_Tube in Tier3 (CatCafe_Plot_Tier3) | 0.1 | Plot_1 Plot_2 Plot_3 Plot_4 Plot_5 Plot_6 Plot_7 Plot_8 | (-23.6, 4.4, -114.4) |
| placement | CatCafe_Furniture_CatTree in entertainer_1 (CatCafe_Furniture_CatTree) | CatCafe_Furniture_CatBed in bed_5 (CatCafe_Furniture_CatBed) | 0.07 | Plot_1 Plot_2 Plot_3 Plot_4 Plot_5 Plot_6 Plot_7 Plot_8 | (-45.9, 0.6, 42.9) |

### Clipping (1)

| part | sunk into | deepest | pokes through | where | at |
|---|---|---|---|---|---|
| CatCafe_Plot_Cafe_Mint in Shell (CatCafe_Plot_Cafe_Mint) | FenceSide in Plot_5 | 0.4 |  | Plot_1 Plot_2 Plot_3 Plot_4 Plot_5 Plot_6 Plot_7 Plot_8 | (-53.2, 1.7, -120.5) |

## Town

### Floating (3)

| scope | what | parts | where | at | gap to the nearest part | drop to the part under it |
|---|---|---|---|---|---|---|
| inside one model | ParkGate (CatCafe_Park_Gate): CatCafe_Park_Gate | 2 | Gates | (11.6, 13.9, -125) | 0.65 to CatCafe_Park_Gate in ParkGate (CatCafe_Park_Gate) | 0.65 to CatCafe_Park_Gate in ParkGate (CatCafe_Park_Gate) |
| inside one model | NeighbourhoodGate (CatCafe_Neighbourhood_Gate): CatCafe_Neighbourhood_Gate | 207 | Gates | (0, 14.8, 125) | 0.45 to CatCafe_Neighbourhood_Gate in NeighbourhoodGate (CatCafe_Neighbourhood_Gate) | 0 to CatCafe_Neighbourhood_Gate in NeighbourhoodGate (CatCafe_Neighbourhood_Gate) |
| inside one model | ParkGate (CatCafe_Park_Gate): CatCafe_Park_Gate, SignBoard | 7 | Gates | (0, 10.3, -124.3) | 0.4 to CatCafe_Park_Gate in ParkGate (CatCafe_Park_Gate) | 8.3 to Ground in World |

### Seams (9)

| scope | between | and | widest gap | where | at |
|---|---|---|---|---|---|
| placement | GardenWall in TownSquare | CatCafe_Square_Garden in CatCafe_Square_Garden | 0.5 | TownSquare | (-61.8, 0.4, -19.5) |
| placement | CatCafe_Sewer_Gate in SewerGate (CatCafe_Sewer_Gate) | Wall in Alley | 0.4 | Gates | (92.8, 5, -15) |
| placement | Ground in World | CatCafe_Park_Gate in ParkGate (CatCafe_Park_Gate) | 0.13 | Gates | (-19.4, 0.1, -122.7) |
| placement | Ground in World | CatCafe_Neighbourhood_Gate in NeighbourhoodGate (CatCafe_Neighbourhood_Gate) | 0.1 | Gates | (-20.3, 0.1, 123.3) |
| placement | Ground in World | CatCafe_Square_Garden in CatCafe_Square_Garden | 0.1 | TownSquare | (-56.5, 0, -26) |
| placement | Ground in World | Bars in WoodsGate (CatCafe_Woods_Gate) | 0.1 | Gates | (-94, 0, 0) |
| placement | Ground in World | Bars in ParkGate (CatCafe_Park_Gate) | 0.1 | Gates | (0, 0, -125) |
| placement | Ground in World | Bars in NeighbourhoodGate (CatCafe_Neighbourhood_Gate) | 0.1 | Gates | (0, 0, 125) |
| placement | Ground in World | Bars in SewerGate (CatCafe_Sewer_Gate) | 0.1 | Gates | (94, 0, 0) |

### Clipping (1)

| part | sunk into | deepest | pokes through | where | at |
|---|---|---|---|---|---|
| CatCafe_Square_Lamp in CatCafe_Square_Lamp | CatCafe_Square_Bunting in CatCafe_Square_Bunting | 0.23 |  | TownSquare | (-10.9, 9.5, -11) |

## Areas

### Floating (5)

| scope | what | parts | where | at | gap to the nearest part | drop to the part under it |
|---|---|---|---|---|---|---|
| placement | Set (CatCafe_Woods_SetV32): CatCafe_Woods_SetV32_076_Fern | 7 | Woods | (-139, 0.8, -72) | 0.1 to Floor in Woods | 0.1 to Floor in Woods |
| inside one model | Set (CatCafe_Sewer_SetV32): CatCafe_Sewer_SetV32_040_DripPuddle | 1 | Sewer | (114.2, 1.9, -9.6) | 1.15 to CatCafe_Sewer_SetV32_040_DripPuddle in Set (CatCafe_Sewer_SetV32) | 1.18 to CatCafe_Sewer_SetV32_040_DripPuddle_Water in Set (CatCafe_Sewer_SetV32) |
| inside one model | Set (CatCafe_Sewer_SetV32): CatCafe_Sewer_SetV32_004_Wall | 2 | Sewer | (179, 3.3, -85.6) | 0.75 to CatCafe_Sewer_SetV32_004_Wall in Set (CatCafe_Sewer_SetV32) | 2.25 to CatCafe_Sewer_SetV32 in Set (CatCafe_Sewer_SetV32) |
| inside one model | CatCafe_Alley_Building_Apartments: CatCafe_Alley_Building_Apartments | 8 | Alley | (-90.8, 17.8, 75.9) | 0.24 to CatCafe_Alley_Building_Apartments in CatCafe_Alley_Building_Apartments | 0 to CatCafe_Alley_Building_Apartments in CatCafe_Alley_Building_Apartments |
| inside one model | Set (CatCafe_Sewer_SetV32): CatCafe_Sewer_SetV32_015_Wall | 2 | Sewer | (226.6, 3.3, 85.6) | 0.18 to CatCafe_Sewer_SetV32_099_TyreStack in Set (CatCafe_Sewer_SetV32) | 0.02 to CatCafe_Sewer_SetV32_099_TyreStack in Set (CatCafe_Sewer_SetV32) |

### Seams (26)

| scope | between | and | widest gap | where | at |
|---|---|---|---|---|---|
| placement | Ground in World | CatCafe_Woods_SetV32_111_HollowLog in Set (CatCafe_Woods_SetV32) | 0.58 | Woods | (-242.2, 0.3, 95.3) |
| placement | Ground in World | CatCafe_Park_Set_011_WallStone in Set (CatCafe_Park_Set) | 0.57 | Park | (-77, 0.3, -148.9) |
| placement | CatCafe_Alley_Building_Grocer in CatCafe_Alley_Building_Grocer | CatCafe_Alley_Dumpster in CatCafe_Alley_Dumpster | 0.55 | Alley | (-91.3, 0.3, 115) |
| placement | CatCafe_Alley_Building_Warehouse in CatCafe_Alley_Building_Warehouse | CatCafe_Alley_CrateStack in CatCafe_Alley_CrateStack | 0.55 | Alley | (-91.7, 1.4, -82.8) |
| placement | Floor in Park | CatCafe_Park_Set_011_WallStone in Set (CatCafe_Park_Set) | 0.54 | Park | (-77, 0.4, -144.9) |
| placement | CatCafe_Alley_Building_NarrowHouses in CatCafe_Alley_Building_NarrowHouses | CatCafe_Park_Set_043_WallLow in Set (CatCafe_Park_Set) | 0.5 | Alley | (-70, 0.7, -126.3) |
| placement | CatCafe_Alley_Building_ClockHouse in CatCafe_Alley_Building_ClockHouse | CatCafe_Park_Set_035_WallLow in Set (CatCafe_Park_Set) | 0.5 | Alley | (70, 0.7, -126.3) |
| placement | CatCafe_Alley_Building_Warehouse in CatCafe_Alley_Building_Warehouse | CatCafe_Sewer_SetV32_026_TownWall in Set (CatCafe_Sewer_SetV32) | 0.5 | Alley | (95.3, 1.4, -70.8) |
| placement | CatCafe_Alley_Building_Apartments in CatCafe_Alley_Building_Apartments | CatCafe_Sewer_SetV32_026_TownWall in Set (CatCafe_Sewer_SetV32) | 0.5 | Alley | (95.3, 1.4, -36.5) |
| placement | CatCafe_Alley_Building_NarrowHouses in CatCafe_Alley_Building_NarrowHouses | CatCafe_Sewer_SetV32_025_TownWall in Set (CatCafe_Sewer_SetV32) | 0.5 | Alley | (95.3, 1.4, 29) |
| placement | CatCafe_Alley_Building_Townhouses in CatCafe_Alley_Building_Townhouses | CatCafe_Sewer_SetV32_025_TownWall in Set (CatCafe_Sewer_SetV32) | 0.5 | Alley | (95.3, 1.4, 70.8) |
| placement | Floor in Woods | CatCafe_Woods_SetV32_111_HollowLog in Set (CatCafe_Woods_SetV32) | 0.48 | Woods | (-242.2, 0.3, 95.3) |
| placement | CatCafe_Alley_Building_NarrowHouses in CatCafe_Alley_Building_NarrowHouses | CatCafe_Park_Set_038_Pillar in Set (CatCafe_Park_Set) | 0.4 | Alley | (-78.8, 3.1, -126.2) |
| placement | CatCafe_Alley_Building_ClockHouse in CatCafe_Alley_Building_ClockHouse | CatCafe_Park_Set_030_Pillar in Set (CatCafe_Park_Set) | 0.4 | Alley | (78.3, 3.1, -126.2) |
| placement | CatCafe_Alley_Building_Apartments in CatCafe_Alley_Building_Apartments | CatCafe_Alley_LaundryLine in CatCafe_Alley_LaundryLine | 0.4 | Alley | (-90, 7.5, 70.8) |
| placement | Wall in Alley | CatCafe_Neighbourhood_SetV32_047_TownHedge in Set (CatCafe_Neighbourhood_SetV32) | 0.3 | Alley | (-93.5, 1.8, 126.7) |
| placement | Floor in Neighbourhood | CatCafe_Neighbourhood_SetV32_054_HouseFrontC in Set (CatCafe_Neighbourhood_SetV32) | 0.3 | Neighbourhood | (-123.1, 0.3, 169.2) |
| placement | Floor in Neighbourhood | CatCafe_Neighbourhood_SetV32_097_HouseFrontA in Set (CatCafe_Neighbourhood_SetV32) | 0.3 | Neighbourhood | (-102.9, 0.3, 204.8) |
| placement | Floor in Neighbourhood | CatCafe_Neighbourhood_SetV32_100_HouseFrontB in Set (CatCafe_Neighbourhood_SetV32) | 0.3 | Neighbourhood | (-76.9, 0.3, 204.8) |
| placement | Floor in Neighbourhood | CatCafe_Neighbourhood_SetV32_334_RecyclingBins in Set (CatCafe_Neighbourhood_SetV32) | 0.3 | Neighbourhood | (-26.8, 0.3, 165.2) |
| placement | Floor1 in Alley | CatCafe_Alley_TrashBin_Bin in rescue_alley_1_Trap (CatCafe_Alley_TrashBin) | 0.15 | Alley | (-88.5, 0.2, -36) |
| placement | Floor2 in Alley | CatCafe_Alley_TrashBin_Bin in rescue_alley_2_Trap (CatCafe_Alley_TrashBin) | 0.15 | Alley | (88.5, 0.2, -40) |
| placement | WallFar in Woods | CatCafe_Woods_SetV32_001_OldTree in Set (CatCafe_Woods_SetV32) | 0.1 | Woods | (-334.4, 3, -88.6) |
| placement | WallRight in Woods | CatCafe_Woods_SetV32_028_OldTree in Set (CatCafe_Woods_SetV32) | 0.1 | Woods | (-303.6, 3, 119.5) |
| placement | WallLeft in Woods | CatCafe_Woods_SetV32_033_OldTree in Set (CatCafe_Woods_SetV32) | 0.1 | Woods | (-274.1, 3, -119.5) |
| placement | Floor in Neighbourhood | CatCafe_Neighbourhood_SetV32_284_DeckChair in Set (CatCafe_Neighbourhood_SetV32) | 0.06 | Neighbourhood | (-100, 0.1, 377.9) |

### Clipping (20)

| part | sunk into | deepest | pokes through | where | at |
|---|---|---|---|---|---|
| CatCafe_Woods_SetV32_060_Lantern in Set (CatCafe_Woods_SetV32) | Screen in WoodsIndexBoard (CatCafe_Woods_IndexBoard) | 0.69 | yes | Woods | (-103, 4.3, -7) |
| CatCafe_Woods_SetV32_060_Lantern_Bulb in Set (CatCafe_Woods_SetV32) | Screen in WoodsIndexBoard (CatCafe_Woods_IndexBoard) | 0.59 | yes | Woods | (-103, 4.8, -7) |
| CatCafe_Woods_SetV32_060_Lantern in Set (CatCafe_Woods_SetV32) | CatCafe_Woods_IndexBoard in WoodsIndexBoard (CatCafe_Woods_IndexBoard) | 0.41 | yes | Woods | (-103, 4.3, -7) |
| CatCafe_Alley_Building_MusicShop in CatCafe_Alley_Building_MusicShop | CatCafe_Alley_Crate in CatCafe_Alley_Crate | 0.36 | yes | Alley | (91.2, 0.3, 115.3) |
| CatCafe_Woods_SetV32_060_Lantern_Bulb in Set (CatCafe_Woods_SetV32) | CatCafe_Woods_IndexBoard in WoodsIndexBoard (CatCafe_Woods_IndexBoard) | 0.31 | yes | Woods | (-103, 4.8, -7) |
| CatCafe_Alley_Building_Grocer in CatCafe_Alley_Building_Grocer | CatCafe_Alley_Dumpster in CatCafe_Alley_Dumpster | 0.29 | yes | Alley | (-89.6, 4.2, 117.8) |
| Wall in Alley | CatCafe_Alley_Building_NarrowHouses in CatCafe_Alley_Building_NarrowHouses | 2.03 |  | Alley | (93.5, 7.1, 44) |
| Wall in Alley | CatCafe_Alley_Building_Apartments in CatCafe_Alley_Building_Apartments | 2.03 |  | Alley | (-93.5, 7.5, 70.8) |
| Wall in Alley | CatCafe_Alley_Building_Bakery in CatCafe_Alley_Building_Bakery | 2.03 |  | Alley | (-93.5, 7.7, -105.2) |
| Wall in Alley | CatCafe_Alley_Building_MusicShop in CatCafe_Alley_Building_MusicShop | 2.03 |  | Alley | (-93.5, 7.1, 36.5) |
| Wall in Alley | CatCafe_Alley_Building_Grocer in CatCafe_Alley_Building_Grocer | 2.03 |  | Alley | (-93.5, 7.3, 105.2) |
| Wall in Alley | CatCafe_Alley_Building_Warehouse in CatCafe_Alley_Building_Warehouse | 2 |  | Alley | (-93.5, 5.1, -70.8) |
| Wall in Alley | CatCafe_Alley_Building_Townhouses in CatCafe_Alley_Building_Townhouses | 2 |  | Alley | (-93.5, 5.1, -36.5) |
| WallFar in Woods | CatCafe_Woods_SetV32_006_WallCliff in Set (CatCafe_Woods_SetV32) | 0.57 |  | Woods | (-334.8, 2.3, -21.3) |
| WallLeft in Woods | CatCafe_Woods_SetV32_032_WallCliff in Set (CatCafe_Woods_SetV32) | 0.57 |  | Woods | (-300.7, 2.3, -119.8) |
| Wall in Alley | CatCafe_Alley_Building_ClockHouse in CatCafe_Alley_Building_ClockHouse | 0.56 |  | Alley | (86.8, 0.7, -125.8) |
| WallRight in Woods | CatCafe_Woods_SetV32_025_WallCliff in Set (CatCafe_Woods_SetV32) | 0.37 |  | Woods | (-265.9, 2.2, 119.7) |
| WallFar in Park | CatCafe_Park_Set_037_Pillar in Set (CatCafe_Park_Set) | 0.2 |  | Park | (-78.3, 0.5, -245.6) |
| WallLeft in Park | CatCafe_Park_Set_018_Pillar in Set (CatCafe_Park_Set) | 0.2 |  | Park | (-79.6, 0.5, -220.8) |
| WallRight in Park | CatCafe_Park_Set_021_Pillar in Set (CatCafe_Park_Set) | 0.2 |  | Park | (79.6, 0.5, -220.8) |

## Inside the model files (107 of the models in assets/cat-cafe/rbx)

Each model on its own at its pivot: pieces joined to nothing that reaches the model's base, and open seams between its own faces. `models.csv` has every piece with its position in the model.

| model | floating pieces | widest float gap | seams | widest seam | e.g. |
|---|---|---|---|---|---|
| CatCafe_Plot_Tier3 | 7 | 2.8 | 0 |  | CatCafe_Plot_Tier3, CatCafe_Plot_Tier3_Sign_Tube |
| CatCafe_Plot_Interior | 11 | 2.7 | 2 | 0.4 | CatCafe_Plot_Interior, CatCafe_Plot_Interior / CatCafe_Plot_Interior |
| CatCafe_Plot_ForRent | 4 | 1.59 | 1 | 0.1 | CatCafe_Plot_ForRent, CatCafe_Plot_ForRent / CatCafe_Plot_ForRent |
| CatCafe_Plot_Cafe_Blush | 1 | 0.99 | 26 | 0.52 | CatCafe_Plot_Cafe_Blush, CatCafe_Plot_Cafe_Blush_Glass / CatCafe_Plot_Cafe_Blush_Wallpaper, CatCafe_Plot_Cafe_Blush / CatCafe_Plot_Cafe_Blush |
| CatCafe_Plot_Cafe_Butter | 1 | 0.99 | 26 | 0.52 | CatCafe_Plot_Cafe_Butter, CatCafe_Plot_Cafe_Butter_Glass / CatCafe_Plot_Cafe_Butter_Wallpaper, CatCafe_Plot_Cafe_Butter / CatCafe_Plot_Cafe_Butter |
| CatCafe_Plot_Cafe_Lilac | 1 | 0.99 | 26 | 0.52 | CatCafe_Plot_Cafe_Lilac, CatCafe_Plot_Cafe_Lilac_Glass / CatCafe_Plot_Cafe_Lilac_Wallpaper, CatCafe_Plot_Cafe_Lilac / CatCafe_Plot_Cafe_Lilac |
| CatCafe_Plot_Cafe_Mint | 1 | 0.99 | 26 | 0.52 | CatCafe_Plot_Cafe_Mint, CatCafe_Plot_Cafe_Mint_Glass / CatCafe_Plot_Cafe_Mint_Wallpaper, CatCafe_Plot_Cafe_Mint / CatCafe_Plot_Cafe_Mint |
| CatCafe_Plot_Tier5 | 5 | 0.75 | 1 | 0.51 | CatCafe_Plot_Tier5, CatCafe_Plot_Tier5 / CatCafe_Plot_Tier5 |
| CatCafe_Plot_Tier2 | 2 | 0.65 | 0 |  | CatCafe_Plot_Tier2 |
| CatCafe_Park_Gate | 7 | 0.65 | 10 | 0.54 | CatCafe_Park_Gate, CatCafe_Park_Gate / CatCafe_Park_Gate_Flowers, CatCafe_Park_Gate / CatCafe_Park_Gate |
| CatCafe_Neighbourhood_Gate | 1 | 0.45 | 30 | 0.55 | CatCafe_Neighbourhood_Gate, CatCafe_Neighbourhood_Gate / CatCafe_Neighbourhood_Gate, CatCafe_Neighbourhood_Gate / CatCafe_Neighbourhood_Gate_Flowers |
| CatCafe_Alley_Building_Apartments | 1 | 0.24 | 5 | 0.1 | CatCafe_Alley_Building_Apartments, CatCafe_Alley_Building_Apartments / CatCafe_Alley_Building_Apartments |
| CatCafe_Square_Paving | 48 | 0.14 | 0 |  | CatCafe_Square_Paving |
| CatCafe_Door_FrontPorch_Back | 1 | 0.14 | 22 | 0.3 | CatCafe_Door_FrontPorch_Back_Leaf, CatCafe_Door_FrontPorch_Back_Leaf / CatCafe_Door_FrontPorch_Back_Sign, CatCafe_Door_FrontPorch_Back_Leaf_Glass / CatCafe_Door_FrontPorch_Back_Sign |
| CatCafe_Plot_BackDoor | 1 | 0.14 | 3 | 0.28 | CatCafe_Plot_BackDoor_Leaf, CatCafe_Plot_BackDoor_Leaf_Glass / CatCafe_Plot_BackDoor_Sign |
| CatCafe_Door_PanedGlass_Back | 1 | 0.14 | 3 | 0.28 | CatCafe_Door_PanedGlass_Back_Leaf, CatCafe_Door_PanedGlass_Back_Leaf_Glass / CatCafe_Door_PanedGlass_Back_Sign |
| CatCafe_Door_PortholeHatch_Back | 1 | 0.14 | 25 | 0.27 | CatCafe_Door_PortholeHatch_Back_Leaf, CatCafe_Door_PortholeHatch_Back_Leaf / CatCafe_Door_PortholeHatch_Back_Leaf, CatCafe_Door_PortholeHatch_Back_Leaf / CatCafe_Door_PortholeHatch_Back_Sign |
| CatCafe_Door_FireEscape_Back | 1 | 0.14 | 6 | 0.23 | CatCafe_Door_FireEscape_Back_Leaf, CatCafe_Door_FireEscape_Back_Leaf / CatCafe_Door_FireEscape_Back_Sign, CatCafe_Door_FireEscape_Back_Leaf_Glass / CatCafe_Door_FireEscape_Back_Sign |
| CatCafe_Door_GardenGate_Back | 1 | 0.14 | 12 | 0.23 | CatCafe_Door_GardenGate_Back_Leaf, CatCafe_Door_GardenGate_Back_Leaf / CatCafe_Door_GardenGate_Back_Sign, CatCafe_Door_GardenGate_Back_Leaf_Glass / CatCafe_Door_GardenGate_Back_Sign |
| CatCafe_Door_LogCabin_Back | 1 | 0.14 | 0 |  | CatCafe_Door_LogCabin_Back_Leaf |
| CatCafe_Cat_Bubbles | 1 | 0.12 | 0 |  | CatCafe_Cat_Bubbles_Prop |
| CatCafe_Cat_Bubbles_Gold | 1 | 0.12 | 0 |  | CatCafe_Cat_Bubbles_Gold_Prop |
| CatCafe_Camp_Woods | 2 | 0.1 | 71 | 0.52 | CatCafe_Camp_Woods_020_Fern, CatCafe_Camp_Woods_021_Fern, CatCafe_Camp_Woods / CatCafe_Camp_Woods |
| CatCafe_Cat_Bubbles_Gold_Sit | 1 | 0.1 | 0 |  | CatCafe_Cat_Bubbles_Gold_Sit_Prop |
| CatCafe_Cat_Bubbles_Sit | 1 | 0.1 | 0 |  | CatCafe_Cat_Bubbles_Sit_Prop |
| CatCafe_Street_DealerCart | 1 | 0.1 | 10 | 0.6 | CatCafe_Street_DealerCart_Cart, CatCafe_Street_DealerCart_Cart / CatCafe_Street_DealerCart_Cart, CatCafe_Street_DealerCart_Cart / CatCafe_Street_DealerCart_Cat_Body |
| CatCafe_Street_CodesCat | 0 |  | 29 | 0.6 | CatCafe_Street_CodesCat / CatCafe_Street_CodesCat, CatCafe_Street_CodesCat / CatCafe_Street_CodesCat_Cat_Body |
| CatCafe_Street_FishMarket | 0 |  | 11 | 0.6 | CatCafe_Street_FishMarket / CatCafe_Street_FishMarket, CatCafe_Street_FishMarket / CatCafe_Street_FishMarket_Cat_Body, CatCafe_Street_FishMarket / CatCafe_Street_FishMarket_Cat_Prop |
| CatCafe_Alley_Building_Townhouses | 0 |  | 7 | 0.59 | CatCafe_Alley_Building_Townhouses / CatCafe_Alley_Building_Townhouses_Flowers, CatCafe_Alley_Building_Townhouses_Pane / CatCafe_Alley_Building_Townhouses_Flowers, CatCafe_Alley_Building_Townhouses / CatCafe_Alley_Building_Townhouses |
| CatCafe_Alley_WallDoor | 0 |  | 4 | 0.58 | CatCafe_Alley_WallDoor / CatCafe_Alley_WallDoor |
| CatCafe_Camp_Sewer | 0 |  | 6 | 0.58 | CatCafe_Camp_Sewer / CatCafe_Camp_Sewer_002_PipeLarge, CatCafe_Camp_Sewer_005_Barrel / CatCafe_Camp_Sewer_011_Barrel, CatCafe_Camp_Sewer_012_TyreStack / CatCafe_Camp_Sewer_012_TyreStack |
| CatCafe_Camp_Cannon_Alleyway | 0 |  | 7 | 0.57 | CatCafe_Camp_Cannon_Alleyway_Turret / CatCafe_Camp_Cannon_Alleyway_Turret |
| CatCafe_Camp_Cannon_Neighbourhood | 0 |  | 7 | 0.57 | CatCafe_Camp_Cannon_Neighbourhood_Turret / CatCafe_Camp_Cannon_Neighbourhood_Turret |
| CatCafe_Camp_Cannon_Park | 0 |  | 7 | 0.57 | CatCafe_Camp_Cannon_Park_Turret / CatCafe_Camp_Cannon_Park_Turret |
| CatCafe_Camp_Cannon_Sewer | 0 |  | 7 | 0.57 | CatCafe_Camp_Cannon_Sewer_Turret / CatCafe_Camp_Cannon_Sewer_Turret |
| CatCafe_Camp_Cannon_Woods | 0 |  | 7 | 0.57 | CatCafe_Camp_Cannon_Woods_Turret / CatCafe_Camp_Cannon_Woods_Turret |
| CatCafe_Square_SignArch | 0 |  | 4 | 0.54 | CatCafe_Square_SignArch / CatCafe_Square_SignArch_Flowers |
| CatCafe_Square_Cannon | 0 |  | 20 | 0.5 | CatCafe_Square_Cannon_Turret / CatCafe_Square_Cannon_Turret, CatCafe_Square_Cannon / CatCafe_Square_Cannon_Statue, CatCafe_Square_Cannon_Turret / CatCafe_Square_Cannon_MoonCover |
| CatCafe_Sewer_Gate | 0 |  | 1 | 0.45 | Bars / SignBoard |
| CatCafe_Woods_Gate | 0 |  | 1 | 0.45 | Bars / SignBoard |
| CatCafe_Square_ArchAlley | 0 |  | 3 | 0.44 | CatCafe_Square_ArchAlley / CatCafe_Square_ArchAlley_Flowers |
| CatCafe_Alley_Arch | 0 |  | 3 | 0.44 | CatCafe_Alley_Arch / CatCafe_Alley_Arch_Flowers |
| CatCafe_Alley_ArchStreet | 0 |  | 3 | 0.44 | CatCafe_Alley_ArchStreet / CatCafe_Alley_ArchStreet_Flowers |
| CatCafe_Alley_Building_Warehouse | 0 |  | 11 | 0.4 | CatCafe_Alley_Building_Warehouse / CatCafe_Alley_Building_Warehouse, CatCafe_Alley_Building_Warehouse / CatCafe_Alley_Building_Warehouse_Flowers |
| CatCafe_Park_IndexBoard | 0 |  | 8 | 0.4 | CatCafe_Park_IndexBoard / CatCafe_Park_IndexBoard |
| CatCafe_Alley_FireEscape | 0 |  | 3 | 0.4 | CatCafe_Alley_FireEscape / CatCafe_Alley_FireEscape |
| CatCafe_Plot_Tier4 | 0 |  | 4 | 0.4 | CatCafe_Plot_Tier4 / CatCafe_Plot_Tier4 |
| CatCafe_Camp_Neighbourhood | 0 |  | 83 | 0.4 | CatCafe_Camp_Neighbourhood_018_PicketFence / CatCafe_Camp_Neighbourhood_018_PicketFence, CatCafe_Camp_Neighbourhood / CatCafe_Camp_Neighbourhood_002_RecyclingBins, CatCafe_Camp_Neighbourhood_017_PicketFence / CatCafe_Camp_Neighbourhood_017_PicketFence |
| CatCafe_Plot_Tier1 | 0 |  | 1 | 0.35 | CatCafe_Plot_Tier1 / CatCafe_Plot_Tier1 |
| CatCafe_Alley_Building_Bakery | 0 |  | 9 | 0.32 | CatCafe_Alley_Building_Bakery / CatCafe_Alley_Building_Bakery_Flowers, CatCafe_Alley_Building_Bakery / CatCafe_Alley_Building_Bakery |
| CatCafe_Alley_Building_ClockHouse | 0 |  | 9 | 0.32 | CatCafe_Alley_Building_ClockHouse / CatCafe_Alley_Building_ClockHouse_Flowers, CatCafe_Alley_Building_ClockHouse / CatCafe_Alley_Building_ClockHouse |
| CatCafe_Alley_Building_Grocer | 0 |  | 26 | 0.32 | CatCafe_Alley_Building_Grocer / CatCafe_Alley_Building_Grocer_Flowers, CatCafe_Alley_Building_Grocer / CatCafe_Alley_Building_Grocer_Pane, CatCafe_Alley_Building_Grocer / CatCafe_Alley_Building_Grocer |
| CatCafe_Alley_Building_MusicShop | 0 |  | 11 | 0.32 | CatCafe_Alley_Building_MusicShop / CatCafe_Alley_Building_MusicShop_Flowers, CatCafe_Alley_Building_MusicShop / CatCafe_Alley_Building_MusicShop |
| CatCafe_Alley_Building_NarrowHouses | 0 |  | 18 | 0.32 | CatCafe_Alley_Building_NarrowHouses / CatCafe_Alley_Building_NarrowHouses_Flowers, CatCafe_Alley_Building_NarrowHouses / CatCafe_Alley_Building_NarrowHouses |
| CatCafe_Alley_Mural | 0 |  | 2 | 0.32 | CatCafe_Alley_Mural / CatCafe_Alley_Mural |
| CatCafe_Sewer_IndexBoard | 0 |  | 2 | 0.3 | CatCafe_Sewer_IndexBoard / CatCafe_Sewer_IndexBoard |
| CatCafe_Street_SpinWheel | 0 |  | 15 | 0.27 | CatCafe_Street_SpinWheel / CatCafe_Street_SpinWheel, CatCafe_Street_SpinWheel / CatCafe_Street_SpinWheel_Wheel, CatCafe_Street_SpinWheel_Wheel / CatCafe_Street_SpinWheel_Wheel |
| CatCafe_Alley_IndexBoard | 0 |  | 2 | 0.25 | CatCafe_Alley_IndexBoard / CatCafe_Alley_IndexBoard |
| CatCafe_Neighbourhood_IndexBoard | 0 |  | 2 | 0.25 | CatCafe_Neighbourhood_IndexBoard / CatCafe_Neighbourhood_IndexBoard |
| CatCafe_Woods_IndexBoard | 0 |  | 2 | 0.25 | CatCafe_Woods_IndexBoard / CatCafe_Woods_IndexBoard |
| CatCafe_NPC_Collector | 0 |  | 1 | 0.23 | CatCafe_NPC_Collector_Lens / CatCafe_NPC_Collector_Coat |
| CatCafe_Alley_Dumpster | 0 |  | 1 | 0.21 | CatCafe_Alley_Dumpster / CatCafe_Alley_Dumpster |
| CatCafe_Alley_CrateStack | 0 |  | 5 | 0.2 | CatCafe_Alley_CrateStack / CatCafe_Alley_CrateStack |
| CatCafe_NPC_Dealer | 0 |  | 1 | 0.2 | CatCafe_NPC_Dealer_Body / CatCafe_NPC_Dealer_Body |
| CatCafe_NPC_Customer_D | 0 |  | 3 | 0.17 | CatCafe_NPC_Customer_D / CatCafe_NPC_Customer_D |
| CatCafe_Door_PortholeHatch_Front | 0 |  | 8 | 0.16 | CatCafe_Door_PortholeHatch_Front_LeafL / CatCafe_Door_PortholeHatch_Front_LeafL, CatCafe_Door_PortholeHatch_Front_LeafR / CatCafe_Door_PortholeHatch_Front_LeafR |
| CatCafe_Cat_Eclipse_Gold_Sit | 0 |  | 12 | 0.14 | CatCafe_Cat_Eclipse_Gold_Sit_Head / CatCafe_Cat_Eclipse_Gold_Sit_Prop |
| CatCafe_Cat_Eclipse_Sit | 0 |  | 12 | 0.14 | CatCafe_Cat_Eclipse_Sit_Head / CatCafe_Cat_Eclipse_Sit_Prop |
| CatCafe_Cat_Balloon | 0 |  | 1 | 0.14 | CatCafe_Cat_Balloon_Prop / CatCafe_Cat_Balloon_Prop |
| CatCafe_Cat_Balloon_Gold | 0 |  | 1 | 0.14 | CatCafe_Cat_Balloon_Gold_Prop / CatCafe_Cat_Balloon_Gold_Prop |
| CatCafe_Decor_CrateShelf | 0 |  | 5 | 0.13 | CatCafe_Decor_CrateShelf / CatCafe_Decor_CrateShelf |
| CatCafe_Decor_RubberDuckRow | 0 |  | 2 | 0.13 | CatCafe_Decor_RubberDuckRow / CatCafe_Decor_RubberDuckRow |
| CatCafe_Decor_LogStools | 0 |  | 1 | 0.13 | CatCafe_Decor_LogStools / CatCafe_Decor_LogStools |
| CatCafe_Alley_NightFence | 0 |  | 93 | 0.12 | CatCafe_Alley_NightFence / CatCafe_Alley_NightFence |
| CatCafe_Alley_NightFenceSegment | 0 |  | 23 | 0.12 | CatCafe_Alley_NightFenceSegment / CatCafe_Alley_NightFenceSegment |
| CatCafe_Decor_RetroJukebox | 0 |  | 5 | 0.12 | CatCafe_Decor_RetroJukebox / CatCafe_Decor_RetroJukebox_Glass |
| CatCafe_Neighbourhood_NightFence | 0 |  | 75 | 0.12 | CatCafe_Neighbourhood_NightFence / CatCafe_Neighbourhood_NightFence |
| CatCafe_Park_NightFence | 0 |  | 75 | 0.12 | CatCafe_Park_NightFence / CatCafe_Park_NightFence |
| CatCafe_Sewer_NightFence | 0 |  | 75 | 0.12 | CatCafe_Sewer_NightFence / CatCafe_Sewer_NightFence |
| CatCafe_Woods_NightFence | 0 |  | 75 | 0.12 | CatCafe_Woods_NightFence / CatCafe_Woods_NightFence |
| CatCafe_Decor_IceCreamCounter | 0 |  | 1 | 0.11 | CatCafe_Decor_IceCreamCounter / CatCafe_Decor_IceCreamCounter_Glass |
| CatCafe_Cat_Eclipse | 0 |  | 8 | 0.11 | CatCafe_Cat_Eclipse_Head / CatCafe_Cat_Eclipse_Prop |
| CatCafe_Cat_Eclipse_Gold | 0 |  | 8 | 0.11 | CatCafe_Cat_Eclipse_Gold_Head / CatCafe_Cat_Eclipse_Gold_Prop |
| CatCafe_Cat_Blossom_Gold_Sit | 0 |  | 2 | 0.1 | CatCafe_Cat_Blossom_Gold_Sit_Head / CatCafe_Cat_Blossom_Gold_Sit_Prop |
| CatCafe_Cat_Blossom_Sit | 0 |  | 2 | 0.1 | CatCafe_Cat_Blossom_Sit_Head / CatCafe_Cat_Blossom_Sit_Prop |
| CatCafe_Decor_MilkCrateStools | 0 |  | 2 | 0.1 | CatCafe_Decor_MilkCrateStools / CatCafe_Decor_MilkCrateStools |
| CatCafe_NPC_Customer_Rich | 0 |  | 3 | 0.1 | CatCafe_NPC_Customer_Rich / CatCafe_NPC_Customer_Rich |
| CatCafe_NPC_Customer_D_Sit | 0 |  | 2 | 0.1 | CatCafe_NPC_Customer_D_Sit / CatCafe_NPC_Customer_D_Sit |
| CatCafe_Alley_WallWindows | 0 |  | 1 | 0.08 | CatCafe_Alley_WallWindows / CatCafe_Alley_WallWindows |
| CatCafe_NPC_Customer_A | 0 |  | 1 | 0.08 | CatCafe_NPC_Customer_A / CatCafe_NPC_Customer_A |
| CatCafe_NPC_Customer_B | 0 |  | 1 | 0.08 | CatCafe_NPC_Customer_B / CatCafe_NPC_Customer_B |
| CatCafe_NPC_Customer_C | 0 |  | 1 | 0.08 | CatCafe_NPC_Customer_C / CatCafe_NPC_Customer_C |
| CatCafe_NPC_Customer_E | 0 |  | 1 | 0.08 | CatCafe_NPC_Customer_E / CatCafe_NPC_Customer_E |
| CatCafe_NPC_Customer_F | 0 |  | 1 | 0.08 | CatCafe_NPC_Customer_F / CatCafe_NPC_Customer_F |
| CatCafe_Plot_BackDoorClosed | 0 |  | 4 | 0.08 | CatCafe_Plot_BackDoorClosed / CatCafe_Plot_BackDoorClosed |
| CatCafe_Cat_Plumber_Gold_Sit | 0 |  | 1 | 0.07 | CatCafe_Cat_Plumber_Gold_Sit_Body / CatCafe_Cat_Plumber_Gold_Sit_Prop2 |
| CatCafe_Cat_Plumber_Sit | 0 |  | 1 | 0.07 | CatCafe_Cat_Plumber_Sit_Body / CatCafe_Cat_Plumber_Sit_Prop2 |
| CatCafe_Decor_WindowPlants | 0 |  | 4 | 0.07 | CatCafe_Decor_WindowPlants / CatCafe_Decor_WindowPlants |
| CatCafe_Decor_VelvetBooth | 0 |  | 2 | 0.07 | CatCafe_Decor_VelvetBooth / CatCafe_Decor_VelvetBooth |
| CatCafe_Cat_Balloon_Gold_Sit | 0 |  | 1 | 0.07 | CatCafe_Cat_Balloon_Gold_Sit_Prop / CatCafe_Cat_Balloon_Gold_Sit_Prop |
| CatCafe_Cat_Balloon_Sit | 0 |  | 1 | 0.07 | CatCafe_Cat_Balloon_Sit_Prop / CatCafe_Cat_Balloon_Sit_Prop |
| CatCafe_NPC_Customer_A_Sit | 0 |  | 1 | 0.06 | CatCafe_NPC_Customer_A_Sit / CatCafe_NPC_Customer_A_Sit |
| CatCafe_NPC_Customer_B_Sit | 0 |  | 1 | 0.06 | CatCafe_NPC_Customer_B_Sit / CatCafe_NPC_Customer_B_Sit |
| CatCafe_NPC_Customer_C_Sit | 0 |  | 1 | 0.06 | CatCafe_NPC_Customer_C_Sit / CatCafe_NPC_Customer_C_Sit |
| CatCafe_NPC_Customer_E_Sit | 0 |  | 1 | 0.06 | CatCafe_NPC_Customer_E_Sit / CatCafe_NPC_Customer_E_Sit |
| CatCafe_NPC_Customer_F_Sit | 0 |  | 1 | 0.06 | CatCafe_NPC_Customer_F_Sit / CatCafe_NPC_Customer_F_Sit |
| CatCafe_NPC_Customer_Rich_Sit | 0 |  | 1 | 0.06 | CatCafe_NPC_Customer_Rich_Sit / CatCafe_NPC_Customer_Rich_Sit |
