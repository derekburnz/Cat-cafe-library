# World scan

Made by `games/cat-cafe/tools/cloudcheck/worldscan.mjs`: the real `WorldBuilder.build()` run in the cloud with every model in `assets/cat-cafe/rbx/`, each cafe dressed at Tier 5 with its patio open. 69265 parts, 66949 of them drawn, 95 s. Every part is checked as a box (a cylinder or ball as the box round it), so a reported gap is at least that wide and a reported overlap at least that deep.

| | Cafes | Town | Areas | rows in the CSV |
|---|---|---|---|---|
| Floating: drawn parts joined to nothing that reaches the ground (gap over 0.1 studs) | 0 | 3 | 1 | 4 |
| Seams: two faces 0.05 to 0.6 studs apart with the space between them open | 19 | 61 | 633 | 5023 |
| Clipping: a part of one placed model at least 0.12 studs into another model | 3 | 7 | 70 | 556 |

Rows are folded: the eight cafes and the area sets' numbered pieces repeat, so one row stands for every copy, with `where` listing them and the worst copy's position. Positions are world studs (x, y, z) with y up and the Town Square at (0, 0, 0). "Placement" rows are between two separately placed things (fixed where they are placed, or by moving one model's pieces); "inside one model" rows are within one model file.

## Cafes

### Floating (0)


### Seams (19)

| scope | between | and | widest gap | where | at |
|---|---|---|---|---|---|
| placement | CatCafe_Plot_Cafe_Mint_Glass in Shell (CatCafe_Plot_Cafe_Mint) | CatCafe_Plot_Interior in Interior (CatCafe_Plot_Interior) | 0.57 | Plot_1 Plot_2 Plot_3 Plot_4 Plot_5 Plot_6 Plot_7 Plot_8 | (-23.9, 8.7, -67.1) |
| placement | CatCafe_Plot_Interior in Interior (CatCafe_Plot_Interior) | CatCafe_Cafe_Oven in Oven (CatCafe_Cafe_Oven) | 0.55 | Plot_1 Plot_2 Plot_3 Plot_4 Plot_5 Plot_6 Plot_7 Plot_8 | (-51.6, 0.3, -97.1) |
| placement | CatCafe_Plot_Cafe_Blush_Roof in Shell (CatCafe_Plot_Cafe_Blush) | CatCafe_Plot_Interior in Interior (CatCafe_Plot_Interior) | 0.46 | Plot_1 Plot_2 Plot_3 Plot_4 Plot_5 Plot_6 Plot_7 Plot_8 | (32, 12.7, -111) |
| placement | CatCafe_Plot_Cafe_Lilac_Wallpaper in Shell (CatCafe_Plot_Cafe_Lilac) | CatCafe_Plot_Interior in Interior (CatCafe_Plot_Interior) | 0.4 | Plot_1 Plot_2 Plot_3 Plot_4 Plot_5 Plot_6 Plot_7 Plot_8 | (51.8, 9.3, 115.5) |
| placement | Floor in Plot_5 | CatCafe_Cafe_Oven in Oven (CatCafe_Cafe_Oven) | 0.3 | Plot_1 Plot_2 Plot_3 Plot_4 Plot_5 Plot_6 Plot_7 Plot_8 | (-50.3, 0.3, -95.9) |
| placement | Floor in Plot_5 | CatCafe_Plot_Cafe_Mint_Paint in Shell (CatCafe_Plot_Cafe_Mint) | 0.2 | Plot_1 Plot_2 Plot_3 Plot_4 Plot_5 Plot_6 Plot_7 Plot_8 | (-52.1, 0, -88) |
| placement | CatCafe_Plot_Cafe_Mint_Glass in Shell (CatCafe_Plot_Cafe_Mint) | CatCafe_Plot_Tier3 in Tier3 (CatCafe_Plot_Tier3) | 0.2 | Plot_1 Plot_2 Plot_3 Plot_4 Plot_5 Plot_6 Plot_7 Plot_8 | (-23.7, 4.3, -114.5) |
| placement | CatCafe_Plot_Cafe_Mint_Trim in Shell (CatCafe_Plot_Cafe_Mint) | CatCafe_Plot_YardFence in YardFence (CatCafe_Plot_YardFence) | 0.13 | Plot_1 Plot_2 Plot_3 Plot_4 Plot_5 Plot_6 Plot_7 Plot_8 | (-53.5, 3.6, -120.9) |
| placement | CatCafe_Plot_Interior in Interior (CatCafe_Plot_Interior) | CatCafe_Furniture_CatBed in bed_1 (CatCafe_Furniture_CatBed) | 0.12 | Plot_1 Plot_2 Plot_3 Plot_4 Plot_5 Plot_6 Plot_7 Plot_8 | (-24.2, 0.6, -118.5) |
| placement | CatCafe_Plot_Cafe_Mint_Glass in Shell (CatCafe_Plot_Cafe_Mint) | CatCafe_Plot_Tier3_Sign_Tube in Tier3 (CatCafe_Plot_Tier3) | 0.1 | Plot_1 Plot_2 Plot_3 Plot_4 Plot_5 Plot_6 Plot_7 Plot_8 | (-23.6, 4.4, -114.4) |
| placement | CatCafe_Furniture_CatTree in entertainer_1 (CatCafe_Furniture_CatTree) | CatCafe_Furniture_CatBed in bed_5 (CatCafe_Furniture_CatBed) | 0.07 | Plot_1 Plot_2 Plot_3 Plot_4 Plot_5 Plot_6 Plot_7 Plot_8 | (-45.9, 0.6, 42.9) |
| inside one model | CatCafe_Plot_Tier4 in Tier4 (CatCafe_Plot_Tier4) | CatCafe_Plot_Tier4 in Tier4 (CatCafe_Plot_Tier4) | 0.4 | Plot_1 Plot_2 Plot_3 Plot_4 Plot_5 Plot_6 Plot_7 Plot_8 | (-57.2, 0.7, -61.7) |
| inside one model | CatCafe_Plot_Interior in Interior (CatCafe_Plot_Interior) | CatCafe_Plot_Interior in Interior (CatCafe_Plot_Interior) | 0.4 | Plot_1 Plot_2 Plot_3 Plot_4 Plot_5 Plot_6 Plot_7 Plot_8 | (51.5, 8.9, 118.3) |
| inside one model | CatCafe_Plot_Cafe_Mint_Glass in Shell (CatCafe_Plot_Cafe_Mint) | CatCafe_Plot_Cafe_Mint_Trim in Shell (CatCafe_Plot_Cafe_Mint) | 0.38 | Plot_1 Plot_2 Plot_3 Plot_4 Plot_5 Plot_6 Plot_7 Plot_8 | (-23.2, 9.7, -55.2) |
| inside one model | CatCafe_Plot_Tier1 in Tier1 (CatCafe_Plot_Tier1) | CatCafe_Plot_Tier1 in Tier1 (CatCafe_Plot_Tier1) | 0.26 | Plot_1 Plot_2 Plot_3 Plot_4 Plot_5 Plot_6 Plot_7 Plot_8 | (-19.1, 1.1, -104.8) |
| inside one model | CatCafe_Plot_Cafe_Mint in Shell (CatCafe_Plot_Cafe_Mint) | CatCafe_Plot_Cafe_Mint in Shell (CatCafe_Plot_Cafe_Mint) | 0.22 | Plot_1 Plot_2 Plot_3 Plot_4 Plot_5 Plot_6 Plot_7 Plot_8 | (-22.7, 0.3, -96.9) |
| inside one model | CatCafe_Plot_Cafe_Mint_Glass in Shell (CatCafe_Plot_Cafe_Mint) | CatCafe_Plot_Cafe_Mint_Wallpaper in Shell (CatCafe_Plot_Cafe_Mint) | 0.22 | Plot_1 Plot_2 Plot_3 Plot_4 Plot_5 Plot_6 Plot_7 Plot_8 | (-23.7, 5.2, -117.3) |
| inside one model | CatCafe_Plot_Cafe_Mint in Shell (CatCafe_Plot_Cafe_Mint) | CatCafe_Plot_Cafe_Mint_Paint in Shell (CatCafe_Plot_Cafe_Mint) | 0.2 | Plot_1 Plot_2 Plot_3 Plot_4 Plot_5 Plot_6 Plot_7 Plot_8 | (-22.9, 1.8, -96.9) |
| inside one model | CatCafe_Plot_Tier3 in Tier3 (CatCafe_Plot_Tier3) | CatCafe_Plot_Tier3_Sign_Tube in Tier3 (CatCafe_Plot_Tier3) | 0.08 | Plot_1 Plot_2 Plot_3 Plot_4 Plot_5 Plot_6 Plot_7 Plot_8 | (-23.7, 4, -111) |

### Clipping (3)

| part | sunk into | deepest | pokes through | where | at |
|---|---|---|---|---|---|
| CatCafe_Plot_Cafe_Mint in Shell (CatCafe_Plot_Cafe_Mint) | Floor in 1 | 0.2 | yes | Plot_1 Plot_2 Plot_3 Plot_4 Plot_5 Plot_6 Plot_7 Plot_8 | (-53.1, 0.1, -116.5) |
| CatCafe_Plot_Cafe_Mint in Shell (CatCafe_Plot_Cafe_Mint) | Floor in 2 | 0.2 | yes | Plot_1 Plot_2 Plot_3 Plot_4 Plot_5 Plot_6 Plot_7 Plot_8 | (-53.1, 0.1, -93) |
| FrontGarden in Plot_5 | CatCafe_Plot_Cafe_Mint in Shell (CatCafe_Plot_Cafe_Mint) | 0.2 | yes | Plot_1 Plot_2 Plot_3 Plot_4 Plot_5 Plot_6 Plot_7 Plot_8 | (-22.9, 0, -113.3) |

## Town

### Floating (3)

| scope | what | parts | where | at | gap to the nearest part | drop to the part under it |
|---|---|---|---|---|---|---|
| inside one model | NeighbourhoodGate (CatCafe_Neighbourhood_GateF85): CatCafe_Neighbourhood_GateF85 | 207 | Gates | (0, 14.8, 1785) | 0.45 to CatCafe_Neighbourhood_GateF85 in NeighbourhoodGate (CatCafe_Neighbourhood_GateF85) | 0 to CatCafe_Neighbourhood_GateF85 in NeighbourhoodGate (CatCafe_Neighbourhood_GateF85) |
| inside one model | ParkGate (CatCafe_Park_GateF85): CatCafe_Park_GateF85, SignBoard | 7 | Gates | (0, 10.3, -1844.3) | 0.4 to CatCafe_Park_GateF85 in ParkGate (CatCafe_Park_GateF85) | 8.15 to SafeLine in Park |
| inside one model | YardSale (CatCafe_Camp_Neighbourhood_YardSale): CatCafe_Camp_Neighbourhood_YardSale, CatCafe_Camp_Neighbourhood_YardSale_Sign_Swing | 59 | CampExtras | (24.6, 1.9, 1779.5) | 0.2 to CatCafe_Camp_Neighbourhood_YardSale in YardSale (CatCafe_Camp_Neighbourhood_YardSale) | 1.08 to CatCafe_Camp_Neighbourhood_YardSale in YardSale (CatCafe_Camp_Neighbourhood_YardSale) |

### Seams (61)

| scope | between | and | widest gap | where | at |
|---|---|---|---|---|---|
| placement | TownHedge in TownEdges | CatCafe_Town_WelcomeArch in Arch (CatCafe_Town_WelcomeArch) | 0.6 | TownEdges | (0, 1.3, -125.2) |
| placement | CatCafe_Park_GateF85_Flowers in ParkGate (CatCafe_Park_GateF85) | CatCafe_Park_IndexBoard in ParkIndexBoard (CatCafe_Park_IndexBoard) | 0.58 | Gates | (12.7, 1.9, -1842.5) |
| placement | CatCafe_Neighbourhood_GateF85 in NeighbourhoodGate (CatCafe_Neighbourhood_GateF85) | CatCafe_Neighbourhood_IndexBoard in NeighbourhoodIndexBoard (CatCafe_Neighbourhood_IndexBoard) | 0.57 | Gates | (-11.9, 4.8, 1783.3) |
| placement | CatCafe_Park_GateF85 in ParkGate (CatCafe_Park_GateF85) | CatCafe_Park_IndexBoard in ParkIndexBoard (CatCafe_Park_IndexBoard) | 0.52 | Gates | (11.9, 4.8, -1843.4) |
| placement | GardenWall in TownSquare | CatCafe_Square_Garden in CatCafe_Square_Garden | 0.5 | TownSquare | (-61.2, 2.2, -27.9) |
| placement | CatCafe_Town_WelcomeArch in Arch (CatCafe_Town_WelcomeArch) | CatCafe_Plot_Cafe_Blush_Trim in Shell (CatCafe_Plot_Cafe_Blush) | 0.48 | Arch | (22.4, 5.3, -121.2) |
| placement | CatCafe_Woods_Gate in WoodsGate (CatCafe_Woods_Gate) | CatCafe_Woods_IndexBoard in WoodsIndexBoard (CatCafe_Woods_IndexBoard) | 0.39 | Gates | (-1753.4, 10.2, -11.9) |
| placement | CatCafe_Neighbourhood_GateF85_Flowers in NeighbourhoodGate (CatCafe_Neighbourhood_GateF85) | CatCafe_Camp_NeighbourhoodF85_001_Mailbox in CampSet (CatCafe_Camp_NeighbourhoodF85) | 0.19 | Gates | (16, 0.5, 1781.3) |
| placement | TownHedge in TownEdges | CatCafe_Plot_YardFence in YardFence (CatCafe_Plot_YardFence) | 0.19 | TownEdges | (-62.9, 2.9, -120.3) |
| placement | Ground in World | CatCafe_Square_Garden in CatCafe_Square_Garden | 0.1 | TownSquare | (-56.5, 0, -26) |
| inside one model | CatCafe_Park_GateF85 in ParkGate (CatCafe_Park_GateF85) | CatCafe_Park_GateF85 in ParkGate (CatCafe_Park_GateF85) | 0.6 | Gates | (13.2, 0.5, -1843.2) |
| inside one model | CatCafe_Street_CodesCat in CodesCat (CatCafe_Street_CodesCat) | CatCafe_Street_CodesCat in CodesCat (CatCafe_Street_CodesCat) | 0.6 | CodesCat | (-30.4, 4.4, -14.7) |
| inside one model | CatCafe_Camp_Cannon_Alleyway_Turret in AlleyCannon (CatCafe_Camp_Cannon_Alleyway) | CatCafe_Camp_Cannon_Alleyway_Turret in AlleyCannon (CatCafe_Camp_Cannon_Alleyway) | 0.57 | Cannons | (-1400, 1.9, -1247.9) |
| inside one model | CatCafe_Camp_Cannon_Park_Turret in ParkCannon (CatCafe_Camp_Cannon_Park) | CatCafe_Camp_Cannon_Park_Turret in ParkCannon (CatCafe_Camp_Cannon_Park) | 0.57 | Cannons | (0, 1.9, -1818.4) |
| inside one model | CatCafe_Camp_Cannon_Neighbourhood_Turret in NeighbourhoodCannon (CatCafe_Camp_Cannon_Neighbourhood) | CatCafe_Camp_Cannon_Neighbourhood_Turret in NeighbourhoodCannon (CatCafe_Camp_Cannon_Neighbourhood) | 0.57 | Cannons | (0, 1.9, 1758.4) |
| inside one model | CatCafe_Camp_Cannon_Woods_Turret in WoodsCannon (CatCafe_Camp_Cannon_Woods) | CatCafe_Camp_Cannon_Woods_Turret in WoodsCannon (CatCafe_Camp_Cannon_Woods) | 0.57 | Cannons | (-1728.4, 1.9, 0) |
| inside one model | CatCafe_Camp_Cannon_Sewer_Turret in SewerCannon (CatCafe_Camp_Cannon_Sewer) | CatCafe_Camp_Cannon_Sewer_Turret in SewerCannon (CatCafe_Camp_Cannon_Sewer) | 0.57 | Cannons | (1688.4, 1.9, 0) |
| inside one model | CatCafe_Town_Backdrop in CatCafe_Town_Backdrop | CatCafe_Town_Backdrop in CatCafe_Town_Backdrop | 0.56 | CatCafe_Town_Backdrop | (-128.7, 25.2, 81.9) |
| inside one model | CatCafe_Camp_Neighbourhood_YardSale in YardSale (CatCafe_Camp_Neighbourhood_YardSale) | CatCafe_Camp_Neighbourhood_YardSale in YardSale (CatCafe_Camp_Neighbourhood_YardSale) | 0.56 | CampExtras | (21.7, 2.8, 1779.5) |
| inside one model | CatCafe_Neighbourhood_GateF85 in NeighbourhoodGate (CatCafe_Neighbourhood_GateF85) | CatCafe_Neighbourhood_GateF85 in NeighbourhoodGate (CatCafe_Neighbourhood_GateF85) | 0.55 | Gates | (1.4, 13.1, 1786.2) |
| inside one model | CatCafe_Street_FishMarket in FishMarket (CatCafe_Street_FishMarket) | CatCafe_Street_FishMarket in FishMarket (CatCafe_Street_FishMarket) | 0.55 | FishMarket | (29.5, 0.3, 12.3) |
| inside one model | CatCafe_Park_GateF85 in ParkGate (CatCafe_Park_GateF85) | CatCafe_Park_GateF85_Flowers in ParkGate (CatCafe_Park_GateF85) | 0.54 | Gates | (12.6, 1.4, -1847) |
| inside one model | CatCafe_Square_SignArch in CatCafe_Square_SignArch | CatCafe_Square_SignArch_Flowers in CatCafe_Square_SignArch | 0.54 | TownSquare | (17.6, 8.3, -32.3) |
| inside one model | CatCafe_Street_CodesCat in CodesCat (CatCafe_Street_CodesCat) | CatCafe_Street_CodesCat_Cat_Body in CodesCat (CatCafe_Street_CodesCat) | 0.54 | CodesCat | (-28.7, 3.2, -16.4) |
| inside one model | CatCafe_Town_Backdrop_Hills in CatCafe_Town_Backdrop | CatCafe_Town_Backdrop_Flowers in CatCafe_Town_Backdrop | 0.54 | CatCafe_Town_Backdrop | (95.2, 0.3, 107) |
| inside one model | CatCafe_Street_FishMarket in FishMarket (CatCafe_Street_FishMarket) | CatCafe_Street_FishMarket_Cat_Body in FishMarket (CatCafe_Street_FishMarket) | 0.52 | FishMarket | (28.8, 3.1, 16.4) |
| inside one model | CatCafe_Town_WelcomeArch in Arch (CatCafe_Town_WelcomeArch) | CatCafe_Town_WelcomeArch_Flowers in Arch (CatCafe_Town_WelcomeArch) | 0.51 | Arch | (-16.2, 0.9, -123.7) |
| inside one model | GardenWall in TownSquare | TownHedge in TownEdges | 0.5 | TownSquare | (-62.8, 2, 0) |
| inside one model | CatCafe_Square_Cannon in TownCannon (CatCafe_Square_Cannon) | CatCafe_Square_Cannon_Statue in TownCannon (CatCafe_Square_Cannon) | 0.5 | Cannons | (3, 2.2, -4.1) |
| inside one model | CatCafe_Town_Backdrop_Hills in CatCafe_Town_Backdrop | CatCafe_Town_Backdrop_HillsFar in CatCafe_Town_Backdrop | 0.47 | CatCafe_Town_Backdrop | (-172.5, -28.6, 2.3) |
| inside one model | Bars in ParkGate (CatCafe_Park_GateF85) | SignBoard in ParkGate (CatCafe_Park_GateF85) | 0.45 | Gates | (0, 9.8, -1844.6) |
| inside one model | Bars in NeighbourhoodGate (CatCafe_Neighbourhood_GateF85) | SignBoard in NeighbourhoodGate (CatCafe_Neighbourhood_GateF85) | 0.45 | Gates | (0, 9.8, 1784.6) |
| inside one model | Bars in WoodsGate (CatCafe_Woods_Gate) | SignBoard in WoodsGate (CatCafe_Woods_Gate) | 0.45 | Gates | (-1754.6, 9.8, 0) |
| inside one model | Bars in SewerGate (CatCafe_Sewer_Gate) | SignBoard in SewerGate (CatCafe_Sewer_Gate) | 0.45 | Gates | (1714.6, 9.8, 0) |
| inside one model | CatCafe_Town_Backdrop in CatCafe_Town_Backdrop | CatCafe_Town_Backdrop_Sails in CatCafe_Town_Backdrop | 0.45 | CatCafe_Town_Backdrop | (-2, 19.6, 186.2) |
| inside one model | CatCafe_Town_WelcomeArch in Arch (CatCafe_Town_WelcomeArch) | CatCafe_Town_WelcomeArch in Arch (CatCafe_Town_WelcomeArch) | 0.44 | Arch | (18.1, 14.2, -123) |
| inside one model | CatCafe_Park_IndexBoard in ParkIndexBoard (CatCafe_Park_IndexBoard) | CatCafe_Park_IndexBoard in ParkIndexBoard (CatCafe_Park_IndexBoard) | 0.4 | IndexBoards | (19.2, 1, -1839.3) |
| inside one model | CatCafe_Town_LeaderboardRow_Index in Leaderboards (CatCafe_Town_LeaderboardRow) | CatCafe_Town_LeaderboardRow_Playtime in Leaderboards (CatCafe_Town_LeaderboardRow) | 0.4 | Leaderboards | (40, 5.4, -3.4) |
| inside one model | CatCafe_Town_LeaderboardRow_Playtime in Leaderboards (CatCafe_Town_LeaderboardRow) | CatCafe_Town_LeaderboardRow_Money in Leaderboards (CatCafe_Town_LeaderboardRow) | 0.4 | Leaderboards | (40, 5.4, 3.4) |
| inside one model | CatCafe_Street_BellhopStand in BellhopStand (CatCafe_Street_BellhopStand) | CatCafe_Street_BellhopStand in BellhopStand (CatCafe_Street_BellhopStand) | 0.4 | BellhopStand | (-38.1, 2.1, -1.4) |
| inside one model | CatCafe_Neighbourhood_GateF85 in NeighbourhoodGate (CatCafe_Neighbourhood_GateF85) | CatCafe_Neighbourhood_GateF85_Flowers in NeighbourhoodGate (CatCafe_Neighbourhood_GateF85) | 0.37 | Gates | (-16.6, 0.5, 1781.9) |
| inside one model | CatCafe_Town_Backdrop in CatCafe_Town_Backdrop | CatCafe_Town_Backdrop_Hills in CatCafe_Town_Backdrop | 0.32 | CatCafe_Town_Backdrop | (94.5, 9.7, -48) |
| inside one model | CatCafe_Camp_Sewer_LostFound in LostandFound (CatCafe_Camp_Sewer_LostFound) | CatCafe_Camp_Sewer_LostFound in LostandFound (CatCafe_Camp_Sewer_LostFound) | 0.31 | CampExtras | (1711.5, 0.9, -20.8) |
| inside one model | CatCafe_Camp_Park_PicnicBasket in PicnicBasket (CatCafe_Camp_Park_PicnicBasket) | CatCafe_Camp_Park_PicnicBasket in PicnicBasket (CatCafe_Camp_Park_PicnicBasket) | 0.3 | CampExtras | (-17.8, 1.2, -1840.3) |
| inside one model | CatCafe_Sewer_IndexBoard in SewerIndexBoard (CatCafe_Sewer_IndexBoard) | CatCafe_Sewer_IndexBoard in SewerIndexBoard (CatCafe_Sewer_IndexBoard) | 0.3 | IndexBoards | (1712.5, 8.9, 12) |
| inside one model | CatCafe_Street_SpinWheel in SpinWheel (CatCafe_Street_SpinWheel) | CatCafe_Street_SpinWheel_Wheel in SpinWheel (CatCafe_Street_SpinWheel) | 0.27 | SpinWheel | (-28.8, 4.8, 16.5) |
| inside one model | CatCafe_Town_LeaderboardRow in Leaderboards (CatCafe_Town_LeaderboardRow) | CatCafe_Town_LeaderboardRow_Index in Leaderboards (CatCafe_Town_LeaderboardRow) | 0.26 | Leaderboards | (40, 1.9, -10) |
| inside one model | CatCafe_Town_LeaderboardRow in Leaderboards (CatCafe_Town_LeaderboardRow) | CatCafe_Town_LeaderboardRow_Money in Leaderboards (CatCafe_Town_LeaderboardRow) | 0.26 | Leaderboards | (40, 1.9, 10) |
| inside one model | CatCafe_Alley_IndexBoard in AlleyIndexBoard (CatCafe_Alley_IndexBoard) | CatCafe_Alley_IndexBoard in AlleyIndexBoard (CatCafe_Alley_IndexBoard) | 0.25 | IndexBoards | (-1376.7, 8.9, -1271.9) |
| inside one model | CatCafe_Woods_IndexBoard in WoodsIndexBoard (CatCafe_Woods_IndexBoard) | CatCafe_Woods_IndexBoard in WoodsIndexBoard (CatCafe_Woods_IndexBoard) | 0.25 | IndexBoards | (-1752.5, 8.9, -12) |
| inside one model | CatCafe_Neighbourhood_IndexBoard in NeighbourhoodIndexBoard (CatCafe_Neighbourhood_IndexBoard) | CatCafe_Neighbourhood_IndexBoard in NeighbourhoodIndexBoard (CatCafe_Neighbourhood_IndexBoard) | 0.25 | IndexBoards | (-12, 8.9, 1782.5) |
| inside one model | CatCafe_Street_SpinWheel_Cat_Body in SpinWheel (CatCafe_Street_SpinWheel) | CatCafe_Street_SpinWheel_Cat_Tail in SpinWheel (CatCafe_Street_SpinWheel) | 0.22 | SpinWheel | (-25.3, 2.5, 19.7) |
| inside one model | CatCafe_Street_CodesCat_Cat_Body in CodesCat (CatCafe_Street_CodesCat) | CatCafe_Street_CodesCat_Cat_Tail in CodesCat (CatCafe_Street_CodesCat) | 0.21 | CodesCat | (-28.5, 2.3, -17.2) |
| inside one model | CatCafe_Street_BellhopStand_Cat_Body in BellhopStand (CatCafe_Street_BellhopStand) | CatCafe_Street_BellhopStand_Cat_Tail in BellhopStand (CatCafe_Street_BellhopStand) | 0.2 | BellhopStand | (-37.9, 2.9, -0.7) |
| inside one model | CatCafe_Town_LeaderboardRow_Playtime in Leaderboards (CatCafe_Town_LeaderboardRow) | CatCafe_Town_LeaderboardRow_Playtime in Leaderboards (CatCafe_Town_LeaderboardRow) | 0.18 | Leaderboards | (40, 10.6, 2.7) |
| inside one model | CatCafe_Square_Cannon_Turret in TownCannon (CatCafe_Square_Cannon) | CatCafe_Square_Cannon_Turret in TownCannon (CatCafe_Square_Cannon) | 0.18 | Cannons | (-2.1, 4.1, 0.2) |
| inside one model | CatCafe_Street_SpinWheel in SpinWheel (CatCafe_Street_SpinWheel) | CatCafe_Street_SpinWheel in SpinWheel (CatCafe_Street_SpinWheel) | 0.17 | SpinWheel | (-28.1, 2, 16.3) |
| inside one model | CatCafe_Camp_Sewer_LostFound in LostandFound (CatCafe_Camp_Sewer_LostFound) | CatCafe_Camp_Sewer_LostFound_Lid in LostandFound (CatCafe_Camp_Sewer_LostFound) | 0.13 | CampExtras | (1711.4, 1.7, -20.8) |
| inside one model | CatCafe_Square_Cannon_Turret in TownCannon (CatCafe_Square_Cannon) | CatCafe_Square_Cannon_MoonCover in TownCannon (CatCafe_Square_Cannon) | 0.12 | Cannons | (-1.1, 12.1, 4) |
| inside one model | CatCafe_Street_SpinWheel_Wheel in SpinWheel (CatCafe_Street_SpinWheel) | CatCafe_Street_SpinWheel_Wheel in SpinWheel (CatCafe_Street_SpinWheel) | 0.09 | SpinWheel | (-26.8, 7.1, 17.5) |
| inside one model | CatCafe_Street_FishMarket in FishMarket (CatCafe_Street_FishMarket) | CatCafe_Street_FishMarket_Cat_Prop in FishMarket (CatCafe_Street_FishMarket) | 0.08 | FishMarket | (29.3, 4.6, 16.8) |

### Clipping (7)

| part | sunk into | deepest | pokes through | where | at |
|---|---|---|---|---|---|
| Ground in World | CatCafe_Town_Backdrop_Hills in CatCafe_Town_Backdrop | 18.91 |  | CatCafe_Town_Backdrop | (-76.2, -0.5, 137.5) |
| CatCafe_Square_Paving in CatCafe_Square_Paving | CatCafe_Town_Backdrop_Hills in CatCafe_Town_Backdrop | 3.03 |  | TownSquare | (-91.3, 0.1, -5.7) |
| CatCafe_Square_Paving in CatCafe_Square_Paving | CatCafe_Town_Backdrop in CatCafe_Town_Backdrop | 1.14 |  | TownSquare | (74.3, 0.1, -4.8) |
| Sidewalk in World | CatCafe_Town_WelcomeArch in Arch (CatCafe_Town_WelcomeArch) | 0.3 |  | Arch | (-17.9, 0.1, -122.4) |
| CatCafe_Town_WelcomeArch in Arch (CatCafe_Town_WelcomeArch) | FrontGarden in Plot_5 | 0.2 |  | Arch | (-20.1, 0, -120.9) |
| CatCafe_Square_Lamp in CatCafe_Square_Lamp | CatCafe_Square_BuntingShort in CatCafe_Square_BuntingShort | 0.18 |  | TownSquare | (-47, 9.6, 8.2) |
| CatCafe_Square_Lamp in CatCafe_Square_Lamp | CatCafe_Square_Bunting in CatCafe_Square_Bunting | 0.18 |  | TownSquare | (-47, 9.6, -8.8) |

## Areas

### Floating (1)

| scope | what | parts | where | at | gap to the nearest part | drop to the part under it |
|---|---|---|---|---|---|---|
| inside one model | Set (CatCafe_Neighbourhood_SetF85): CatCafe_Neighbourhood_SetF85_210_VillageSign | 7 | Neighbourhood | (-2.4, 8.3, 1899) | 0.14 to CatCafe_Neighbourhood_SetF85_210_VillageSign in Set (CatCafe_Neighbourhood_SetF85) | 0 to CatCafe_Neighbourhood_SetF85_210_VillageSign in Set (CatCafe_Neighbourhood_SetF85) |

### Seams (633)

| scope | between | and | widest gap | where | at |
|---|---|---|---|---|---|
| placement | CatCafe_Alley_Building_NarrowHouses in CatCafe_Alley_Building_NarrowHouses | CatCafe_Alley_Building_ClockHouse in CatCafe_Alley_Building_ClockHouse | 0.6 | Alley | (-1415.3, 8.2, -1528.5) |
| placement | CatCafe_Alley_Building_Grocer in CatCafe_Alley_Building_Grocer | CatCafe_Alley_Building_ClockHouse in CatCafe_Alley_Building_ClockHouse | 0.6 | Alley | (-1384.3, 10.2, -1528.5) |
| placement | CatCafe_Alley_ArchStreet in Arch (CatCafe_Alley_ArchStreet) | CatCafe_Camp_Alleyway in CampSet (CatCafe_Camp_Alleyway) | 0.6 | Alley | (-1420.3, 2.3, -1274) |
| placement | CatCafe_Alley_Building_Warehouse in CatCafe_Alley_Building_Warehouse | CatCafe_Alley_CrateStack in CatCafe_Alley_CrateStack | 0.55 | Alley | (-1443.7, 1.4, -1482.8) |
| placement | CatCafe_Alley_Building_NarrowHouses_Pane in CatCafe_Alley_Building_NarrowHouses | CatCafe_Alley_Building_ClockHouse in CatCafe_Alley_Building_ClockHouse | 0.54 | Alley | (-1415.7, 10.2, -1528.5) |
| placement | Floor in Park | CatCafe_Park_SetF85_006_WallStone in Set (CatCafe_Park_SetF85) | 0.54 | Park | (-27.3, 0.4, -2152.1) |
| placement | Floor in Park | CatCafe_Park_SetF85_021_WallStone in Set (CatCafe_Park_SetF85) | 0.54 | Park | (-57, 0.4, -2022.9) |
| placement | Floor in Park | CatCafe_Park_SetF85_009_WallStone in Set (CatCafe_Park_SetF85) | 0.54 | Park | (-57, 0.4, -1865.3) |
| placement | Floor in Park | CatCafe_Park_SetF85_036_WallStone in Set (CatCafe_Park_SetF85) | 0.54 | Park | (57, 0.4, -2096.9) |
| placement | Floor in Park | CatCafe_Park_SetF85_048_WallStone in Set (CatCafe_Park_SetF85) | 0.54 | Park | (57, 0.4, -1931.1) |
| placement | CatCafe_Camp_Alleyway in CampSet (CatCafe_Camp_Alleyway) | CatCafe_Alley_IndexBoard in AlleyIndexBoard (CatCafe_Alley_IndexBoard) | 0.51 | Alley | (-1377.4, 2, -1273.3) |
| placement | Wall in Alley | CatCafe_Alley_Building_NarrowHouses in CatCafe_Alley_Building_NarrowHouses | 0.5 | Alley | (-1415.8, 8.2, -1526.8) |
| placement | Wall in Alley | CatCafe_Alley_Building_Grocer in CatCafe_Alley_Building_Grocer | 0.5 | Alley | (-1384.2, 9.2, -1526.8) |
| placement | Floor in Woods | CatCafe_Woods_SetF85_146_HollowLog in Set (CatCafe_Woods_SetF85) | 0.48 | Woods | (-2123.2, 0.3, -58.7) |
| placement | Floor in Woods | CatCafe_Woods_SetF85_111_HollowLog in Set (CatCafe_Woods_SetF85) | 0.48 | Woods | (-1870.8, 0.3, 65.3) |
| placement | CatCafe_Park_SetF85_186_Willow_Decor in Set (CatCafe_Park_SetF85) | CatCafe_Park_RescueTree_Trunk in rescue_park_2_Trap (CatCafe_Park_RescueTree) | 0.41 | Park | (45.4, 4.6, -2030) |
| placement | CatCafe_Camp_Alleyway in CampSet (CatCafe_Camp_Alleyway) | CatCafe_Camp_Cannon_Alleyway in AlleyCannon (CatCafe_Camp_Cannon_Alleyway) | 0.4 | Alley | (-1400, 0.3, -1243.6) |
| placement | CatCafe_Camp_NeighbourhoodF85 in CampSet (CatCafe_Camp_NeighbourhoodF85) | CatCafe_Camp_Cannon_Neighbourhood in NeighbourhoodCannon (CatCafe_Camp_Cannon_Neighbourhood) | 0.4 | Neighbourhood | (0, 0.3, 1754.1) |
| placement | CatCafe_Camp_WoodsF85 in CampSet (CatCafe_Camp_WoodsF85) | CatCafe_Camp_Cannon_Woods in WoodsCannon (CatCafe_Camp_Cannon_Woods) | 0.4 | Woods | (-1724.1, 0.3, 0) |
| placement | CatCafe_Camp_SewerF85 in CampSet (CatCafe_Camp_SewerF85) | CatCafe_Camp_Cannon_Sewer in SewerCannon (CatCafe_Camp_Cannon_Sewer) | 0.4 | Sewer | (1684.1, 0.3, 0) |
| placement | Floor in Neighbourhood | CatCafe_Neighbourhood_SetF85_251_SiteHut in Set (CatCafe_Neighbourhood_SetF85) | 0.4 | Neighbourhood | (-74, 0.3, 2000) |
| placement | CatCafe_Alley_Building_Apartments in CatCafe_Alley_Building_Apartments | CatCafe_Alley_LaundryLine in CatCafe_Alley_LaundryLine | 0.4 | Alley | (-1442, 7.5, -1329.2) |
| placement | CatCafe_Camp_SewerF85_010_TrafficCone in CampSet (CatCafe_Camp_SewerF85) | CatCafe_Sewer_IndexBoard in SewerIndexBoard (CatCafe_Sewer_IndexBoard) | 0.32 | Sewer | (1711.5, 2, 14) |
| placement | CatCafe_Camp_ParkF85 in CampSet (CatCafe_Camp_ParkF85) | CatCafe_Camp_Cannon_Park in ParkCannon (CatCafe_Camp_Cannon_Park) | 0.3 | Park | (0, 0.3, -1814.2) |
| placement | Floor in Neighbourhood | CatCafe_Neighbourhood_SetF85_130_HouseFrontC in Set (CatCafe_Neighbourhood_SetF85) | 0.3 | Neighbourhood | (-61.1, 0.3, 2029.2) |
| placement | Floor in Neighbourhood | CatCafe_Neighbourhood_SetF85_074_HouseFrontA in Set (CatCafe_Neighbourhood_SetF85) | 0.3 | Neighbourhood | (-58.9, 0.3, 1835.2) |
| placement | Floor in Neighbourhood | CatCafe_Neighbourhood_SetF85_152_HouseFrontB in Set (CatCafe_Neighbourhood_SetF85) | 0.3 | Neighbourhood | (-40.9, 0.3, 2064.8) |
| placement | Floor in Neighbourhood | CatCafe_Neighbourhood_SetF85_097_HouseFrontC in Set (CatCafe_Neighbourhood_SetF85) | 0.3 | Neighbourhood | (-38.6, 0.3, 1870.8) |
| placement | Floor in Neighbourhood | CatCafe_Neighbourhood_SetF85_078_HouseFrontB in Set (CatCafe_Neighbourhood_SetF85) | 0.3 | Neighbourhood | (-33.4, 0.3, 1835.2) |
| placement | Floor in Neighbourhood | CatCafe_Neighbourhood_SetF85_100_HouseFrontB in Set (CatCafe_Neighbourhood_SetF85) | 0.3 | Neighbourhood | (-13.2, 0.3, 1870.8) |
| placement | Floor in Neighbourhood | CatCafe_Neighbourhood_SetF85_136_HouseFrontA in Set (CatCafe_Neighbourhood_SetF85) | 0.3 | Neighbourhood | (-13.1, 0.3, 2029.2) |
| placement | Floor in Neighbourhood | CatCafe_Neighbourhood_SetF85_081_HouseFrontC in Set (CatCafe_Neighbourhood_SetF85) | 0.3 | Neighbourhood | (-7.8, 0.3, 1835.2) |
| placement | Floor in Neighbourhood | CatCafe_Neighbourhood_SetF85_157_HouseFrontC in Set (CatCafe_Neighbourhood_SetF85) | 0.3 | Neighbourhood | (7.1, 0.3, 2064.8) |
| placement | Floor in Neighbourhood | CatCafe_Neighbourhood_SetF85_104_HouseFrontA in Set (CatCafe_Neighbourhood_SetF85) | 0.3 | Neighbourhood | (12.3, 0.3, 1870.8) |
| placement | Floor in Neighbourhood | CatCafe_Neighbourhood_SetF85_139_HouseFrontC in Set (CatCafe_Neighbourhood_SetF85) | 0.3 | Neighbourhood | (10.9, 0.3, 2029.2) |
| placement | Floor in Neighbourhood | CatCafe_Neighbourhood_SetF85_161_HouseFrontA in Set (CatCafe_Neighbourhood_SetF85) | 0.3 | Neighbourhood | (31.1, 0.3, 2064.8) |
| placement | Floor in Neighbourhood | CatCafe_Neighbourhood_SetF85_295_HouseFrontA in Set (CatCafe_Neighbourhood_SetF85) | 0.3 | Neighbourhood | (33.9, 0.3, 2181.2) |
| placement | Floor in Neighbourhood | CatCafe_Neighbourhood_SetF85_091_HouseFrontB in Set (CatCafe_Neighbourhood_SetF85) | 0.3 | Neighbourhood | (40.9, 0.3, 1835.2) |
| placement | Floor in Neighbourhood | CatCafe_Neighbourhood_SetF85_164_HouseFrontB in Set (CatCafe_Neighbourhood_SetF85) | 0.3 | Neighbourhood | (55.1, 0.3, 2064.8) |
| placement | Floor in Neighbourhood | CatCafe_Neighbourhood_SetF85_113_HouseFrontC in Set (CatCafe_Neighbourhood_SetF85) | 0.3 | Neighbourhood | (61.1, 0.3, 1870.8) |
| placement | Floor in Neighbourhood | CatCafe_Neighbourhood_SetF85_190_RecyclingBins in Set (CatCafe_Neighbourhood_SetF85) | 0.3 | Neighbourhood | (41.2, 0.3, 1793) |
| placement | CatCafe_Alley_Building_Grocer in CatCafe_Alley_Building_Grocer | CatCafe_Alley_Dumpster in CatCafe_Alley_Dumpster | 0.25 | Alley | (-1443.9, 2.1, -1282.5) |
| placement | Ground in Alley | CatCafe_Alleyway_Backdrop in Backdrop (CatCafe_Alleyway_Backdrop) | 0.1 | Alley | (-1467.6, 0, -1384.5) |
| placement | Ground in Neighbourhood | CatCafe_Neighbourhood_BackdropF85 in Backdrop (CatCafe_Neighbourhood_BackdropF85) | 0.1 | Neighbourhood | (-120, 0, 1848.3) |
| placement | Ground in Sewer | CatCafe_Sewer_BackdropF85 in Backdrop (CatCafe_Sewer_BackdropF85) | 0.1 | Sewer | (1879.5, 0, -79) |
| placement | WallLeft in Woods | CatCafe_Camp_WoodsF85 in CampSet (CatCafe_Camp_WoodsF85) | 0.1 | Woods | (-1755, 1.7, -80) |
| placement | WallRight in Woods | CatCafe_Camp_WoodsF85 in CampSet (CatCafe_Camp_WoodsF85) | 0.1 | Woods | (-1755, 1.7, 80) |
| placement | WallLeft in Sewer | CatCafe_Camp_SewerF85 in CampSet (CatCafe_Camp_SewerF85) | 0.1 | Sewer | (1715, 1.7, -60) |
| placement | WallRight in Sewer | CatCafe_Camp_SewerF85 in CampSet (CatCafe_Camp_SewerF85) | 0.1 | Sewer | (1715, 1.7, 60) |
| placement | Ground in Park | CatCafe_Park_BackdropF85 in Backdrop (CatCafe_Park_BackdropF85) | 0.1 | Park | (22, 0, -2197) |
| placement | WallFar in Woods | CatCafe_Woods_SetF85_001_OldTree in Set (CatCafe_Woods_SetF85) | 0.1 | Woods | (-2244.4, 3, -46.9) |
| placement | WallFar in Woods | CatCafe_Woods_SetF85_003_OldTree in Set (CatCafe_Woods_SetF85) | 0.1 | Woods | (-2244.4, 3, -15.6) |
| placement | WallFar in Woods | CatCafe_Woods_SetF85_005_OldTree in Set (CatCafe_Woods_SetF85) | 0.1 | Woods | (-2244.4, 3, 15.6) |
| placement | WallFar in Woods | CatCafe_Woods_SetF85_007_OldTree in Set (CatCafe_Woods_SetF85) | 0.1 | Woods | (-2244.4, 3, 46.9) |
| placement | WallLeft in Woods | CatCafe_Woods_SetF85_041_OldTree in Set (CatCafe_Woods_SetF85) | 0.1 | Woods | (-2178.3, 3, -79.5) |
| placement | WallLeft in Woods | CatCafe_Woods_SetF85_043_OldTree in Set (CatCafe_Woods_SetF85) | 0.1 | Woods | (-2145.9, 3, -79.5) |
| placement | WallLeft in Woods | CatCafe_Woods_SetF85_045_OldTree in Set (CatCafe_Woods_SetF85) | 0.1 | Woods | (-2113.4, 3, -79.5) |
| placement | WallLeft in Woods | CatCafe_Woods_SetF85_047_OldTree in Set (CatCafe_Woods_SetF85) | 0.1 | Woods | (-2081, 3, -79.5) |
| placement | WallLeft in Woods | CatCafe_Woods_SetF85_049_OldTree in Set (CatCafe_Woods_SetF85) | 0.1 | Woods | (-2048.6, 3, -79.5) |
| placement | WallLeft in Woods | CatCafe_Woods_SetF85_051_OldTree in Set (CatCafe_Woods_SetF85) | 0.1 | Woods | (-2016.2, 3, -79.5) |
| placement | WallLeft in Woods | CatCafe_Woods_SetF85_053_OldTree in Set (CatCafe_Woods_SetF85) | 0.1 | Woods | (-1983.8, 3, -79.5) |
| placement | WallLeft in Woods | CatCafe_Woods_SetF85_055_OldTree in Set (CatCafe_Woods_SetF85) | 0.1 | Woods | (-1951.4, 3, -79.5) |
| placement | WallLeft in Woods | CatCafe_Woods_SetF85_057_OldTree in Set (CatCafe_Woods_SetF85) | 0.1 | Woods | (-1919, 3, -79.5) |
| placement | WallLeft in Woods | CatCafe_Woods_SetF85_059_OldTree in Set (CatCafe_Woods_SetF85) | 0.1 | Woods | (-1886.6, 3, -79.5) |
| placement | WallLeft in Woods | CatCafe_Woods_SetF85_061_OldTree in Set (CatCafe_Woods_SetF85) | 0.1 | Woods | (-1854.1, 3, -79.5) |
| placement | WallLeft in Woods | CatCafe_Woods_SetF85_063_OldTree in Set (CatCafe_Woods_SetF85) | 0.1 | Woods | (-1821.7, 3, -79.5) |
| placement | WallLeft in Woods | CatCafe_Woods_SetF85_065_OldTree in Set (CatCafe_Woods_SetF85) | 0.1 | Woods | (-1789.3, 3, -79.5) |
| placement | WallRight in Woods | CatCafe_Woods_SetF85_036_OldTree in Set (CatCafe_Woods_SetF85) | 0.1 | Woods | (-2210.7, 3, 79.5) |
| placement | WallRight in Woods | CatCafe_Woods_SetF85_032_OldTree in Set (CatCafe_Woods_SetF85) | 0.1 | Woods | (-2145.9, 3, 79.5) |
| placement | WallRight in Woods | CatCafe_Woods_SetF85_030_OldTree in Set (CatCafe_Woods_SetF85) | 0.1 | Woods | (-2113.4, 3, 79.5) |
| placement | WallRight in Woods | CatCafe_Woods_SetF85_026_OldTree in Set (CatCafe_Woods_SetF85) | 0.1 | Woods | (-2048.6, 3, 79.5) |
| placement | WallRight in Woods | CatCafe_Woods_SetF85_024_OldTree in Set (CatCafe_Woods_SetF85) | 0.1 | Woods | (-2016.2, 3, 79.5) |
| placement | WallRight in Woods | CatCafe_Woods_SetF85_022_OldTree in Set (CatCafe_Woods_SetF85) | 0.1 | Woods | (-1983.8, 3, 79.5) |
| placement | WallRight in Woods | CatCafe_Woods_SetF85_020_OldTree in Set (CatCafe_Woods_SetF85) | 0.1 | Woods | (-1951.4, 3, 79.5) |
| placement | WallRight in Woods | CatCafe_Woods_SetF85_018_OldTree in Set (CatCafe_Woods_SetF85) | 0.1 | Woods | (-1919, 3, 79.5) |
| placement | WallRight in Woods | CatCafe_Woods_SetF85_016_OldTree in Set (CatCafe_Woods_SetF85) | 0.1 | Woods | (-1886.6, 3, 79.5) |
| placement | WallRight in Woods | CatCafe_Woods_SetF85_014_OldTree in Set (CatCafe_Woods_SetF85) | 0.1 | Woods | (-1854.1, 3, 79.5) |
| placement | WallRight in Woods | CatCafe_Woods_SetF85_012_OldTree in Set (CatCafe_Woods_SetF85) | 0.1 | Woods | (-1821.7, 3, 79.5) |
| placement | WallRight in Woods | CatCafe_Woods_SetF85_010_OldTree in Set (CatCafe_Woods_SetF85) | 0.1 | Woods | (-1789.3, 3, 79.5) |
| placement | Wall in Alley | CatCafe_Camp_Alleyway in CampSet (CatCafe_Camp_Alleyway) | 0.1 | Alley | (-1445.2, 1.7, -1274.5) |
| placement | WallLeft in Neighbourhood | CatCafe_Camp_NeighbourhoodF85 in CampSet (CatCafe_Camp_NeighbourhoodF85) | 0.1 | Neighbourhood | (-90, 1.7, 1785) |
| placement | WallRight in Neighbourhood | CatCafe_Camp_NeighbourhoodF85 in CampSet (CatCafe_Camp_NeighbourhoodF85) | 0.1 | Neighbourhood | (90, 1.7, 1785) |
| placement | WallLeft in Park | CatCafe_Camp_ParkF85 in CampSet (CatCafe_Camp_ParkF85) | 0.05 | Park | (-60, 2.5, -1845) |
| placement | WallRight in Park | CatCafe_Camp_ParkF85 in CampSet (CatCafe_Camp_ParkF85) | 0.05 | Park | (60, 2.5, -1845) |
| inside one model | CatCafe_Neighbourhood_BackdropF85 in Backdrop (CatCafe_Neighbourhood_BackdropF85) | CatCafe_Neighbourhood_BackdropF85 in Backdrop (CatCafe_Neighbourhood_BackdropF85) | 0.6 | Neighbourhood | (20, 8.6, 1722.3) |
| inside one model | CatCafe_Neighbourhood_SetF85_221_VegBed_Decor in Set (CatCafe_Neighbourhood_SetF85) | CatCafe_Neighbourhood_SetF85_221_VegBed_Decor in Set (CatCafe_Neighbourhood_SetF85) | 0.6 | Neighbourhood | (-25.6, 1, 1953.3) |
| inside one model | CatCafe_Neighbourhood_SetF85_215_VegBed_Decor in Set (CatCafe_Neighbourhood_SetF85) | CatCafe_Neighbourhood_SetF85_215_VegBed_Decor in Set (CatCafe_Neighbourhood_SetF85) | 0.6 | Neighbourhood | (-80, 1, 1953.3) |
| inside one model | CatCafe_Neighbourhood_SetF85_219_VegBed_Decor in Set (CatCafe_Neighbourhood_SetF85) | CatCafe_Neighbourhood_SetF85_219_VegBed_Decor in Set (CatCafe_Neighbourhood_SetF85) | 0.6 | Neighbourhood | (-66, 1, 1977.3) |
| inside one model | CatCafe_Neighbourhood_SetF85_226_VegBed_Decor in Set (CatCafe_Neighbourhood_SetF85) | CatCafe_Neighbourhood_SetF85_226_VegBed_Decor in Set (CatCafe_Neighbourhood_SetF85) | 0.6 | Neighbourhood | (60, 1, 1993.3) |
| inside one model | CatCafe_Camp_Alleyway in CampSet (CatCafe_Camp_Alleyway) | CatCafe_Camp_Alleyway_013_Dumpster in CampSet (CatCafe_Camp_Alleyway) | 0.6 | Alley | (-1366.6, 0.4, -1243.7) |
| inside one model | CatCafe_Neighbourhood_SetF85_079_GardenWall in Set (CatCafe_Neighbourhood_SetF85) | CatCafe_Neighbourhood_SetF85_080_Hedge in Set (CatCafe_Neighbourhood_SetF85) | 0.6 | Neighbourhood | (-30.3, 0.9, 1828.7) |
| inside one model | CatCafe_Neighbourhood_SetF85_137_GardenWall in Set (CatCafe_Neighbourhood_SetF85) | CatCafe_Neighbourhood_SetF85_138_Hedge in Set (CatCafe_Neighbourhood_SetF85) | 0.6 | Neighbourhood | (-10, 0.9, 2022.7) |
| inside one model | CatCafe_Neighbourhood_SetF85_114_GardenWall in Set (CatCafe_Neighbourhood_SetF85) | CatCafe_Neighbourhood_SetF85_115_Hedge in Set (CatCafe_Neighbourhood_SetF85) | 0.6 | Neighbourhood | (58, 0.9, 1877.3) |
| inside one model | CatCafe_Camp_Alleyway in CampSet (CatCafe_Camp_Alleyway) | CatCafe_Camp_Alleyway_006_FlowerBed in CampSet (CatCafe_Camp_Alleyway) | 0.6 | Alley | (-1441, 0.4, -1273.3) |
| inside one model | CatCafe_Camp_Alleyway in CampSet (CatCafe_Camp_Alleyway) | CatCafe_Camp_Alleyway_002_FlowerBed in CampSet (CatCafe_Camp_Alleyway) | 0.6 | Alley | (-1359, 0.4, -1273.3) |
| inside one model | CatCafe_Camp_Alleyway in CampSet (CatCafe_Camp_Alleyway) | CatCafe_Camp_Alleyway_005_FlowerBed in CampSet (CatCafe_Camp_Alleyway) | 0.6 | Alley | (-1435.5, 0.4, -1273.3) |
| inside one model | CatCafe_Camp_Alleyway in CampSet (CatCafe_Camp_Alleyway) | CatCafe_Camp_Alleyway_004_FlowerBed in CampSet (CatCafe_Camp_Alleyway) | 0.6 | Alley | (-1427.5, 0.4, -1273.3) |
| inside one model | CatCafe_Camp_Alleyway in CampSet (CatCafe_Camp_Alleyway) | CatCafe_Camp_Alleyway_003_FlowerBed in CampSet (CatCafe_Camp_Alleyway) | 0.6 | Alley | (-1364.5, 0.4, -1273.3) |
| inside one model | CatCafe_Sewer_SetF85_023_Wall in Set (CatCafe_Sewer_SetF85) | CatCafe_Sewer_SetF85_039_VaultWall in Set (CatCafe_Sewer_SetF85) | 0.6 | Sewer | (2096.3, 5.3, 55.3) |
| inside one model | CatCafe_Neighbourhood_SetF85_157_HouseFrontC in Set (CatCafe_Neighbourhood_SetF85) | CatCafe_Neighbourhood_SetF85_159_FlowerBed in Set (CatCafe_Neighbourhood_SetF85) | 0.6 | Neighbourhood | (-7.3, 0.4, 2068.8) |
| inside one model | CatCafe_Neighbourhood_SetF85_164_HouseFrontB in Set (CatCafe_Neighbourhood_SetF85) | CatCafe_Neighbourhood_SetF85_166_FlowerBed in Set (CatCafe_Neighbourhood_SetF85) | 0.6 | Neighbourhood | (38.5, 0.4, 2068.8) |
| inside one model | CatCafe_Neighbourhood_SetF85_295_HouseFrontA in Set (CatCafe_Neighbourhood_SetF85) | CatCafe_Neighbourhood_SetF85_297_FlowerBed in Set (CatCafe_Neighbourhood_SetF85) | 0.6 | Neighbourhood | (52, 0.4, 2177.2) |
| inside one model | CatCafe_Woods_SetF85_052_WallCliff in Set (CatCafe_Woods_SetF85) | CatCafe_Woods_SetF85_183_PineTall in Set (CatCafe_Woods_SetF85) | 0.6 | Woods | (-2001.8, 4, -75.8) |
| inside one model | CatCafe_Woods_SetF85_157_GreatOak in Set (CatCafe_Woods_SetF85) | CatCafe_Woods_SetF85_157_GreatOak in Set (CatCafe_Woods_SetF85) | 0.6 | Woods | (-2201, 0.4, -33.5) |
| inside one model | CatCafe_Sewer_SetF85_024_Wall in Set (CatCafe_Sewer_SetF85) | CatCafe_Sewer_SetF85_024_Wall in Set (CatCafe_Sewer_SetF85) | 0.6 | Sewer | (2183.1, 9.1, 56.7) |
| inside one model | CatCafe_Park_SetF85_195_FlowerPatch_Flowers in Set (CatCafe_Park_SetF85) | CatCafe_Park_SetF85_195_FlowerPatch_Flowers in Set (CatCafe_Park_SetF85) | 0.6 | Park | (9.8, 0.7, -1976.1) |
| inside one model | CatCafe_Sewer_SetF85_000_Wall in Set (CatCafe_Sewer_SetF85) | CatCafe_Sewer_SetF85_000_Wall in Set (CatCafe_Sewer_SetF85) | 0.6 | Sewer | (1732.8, 9.9, -56.4) |
| inside one model | CatCafe_Neighbourhood_SetF85_263_KiddiePool in Set (CatCafe_Neighbourhood_SetF85) | CatCafe_Neighbourhood_SetF85_263_KiddiePool in Set (CatCafe_Neighbourhood_SetF85) | 0.59 | Neighbourhood | (-41.5, 1.6, 2137.1) |
| inside one model | CatCafe_Alley_Building_Townhouses in CatCafe_Alley_Building_Townhouses | CatCafe_Alley_Building_Townhouses_Flowers in CatCafe_Alley_Building_Townhouses | 0.59 | Alley | (-1443.6, 9.7, -1448.4) |
| inside one model | CatCafe_Alley_Building_Townhouses_Pane in CatCafe_Alley_Building_Townhouses | CatCafe_Alley_Building_Townhouses_Flowers in CatCafe_Alley_Building_Townhouses | 0.59 | Alley | (-1443.6, 9.7, -1424.6) |
| inside one model | CatCafe_Neighbourhood_SetF85_218_VegBed_Decor in Set (CatCafe_Neighbourhood_SetF85) | CatCafe_Neighbourhood_SetF85_218_VegBed_Decor in Set (CatCafe_Neighbourhood_SetF85) | 0.59 | Neighbourhood | (-79.2, 1.1, 1978.2) |
| inside one model | CatCafe_Neighbourhood_SetF85_220_VegBed_Decor in Set (CatCafe_Neighbourhood_SetF85) | CatCafe_Neighbourhood_SetF85_220_VegBed_Decor in Set (CatCafe_Neighbourhood_SetF85) | 0.59 | Neighbourhood | (-37.2, 1.1, 1954.2) |
| inside one model | CatCafe_Neighbourhood_SetF85_230_VegBed_Decor in Set (CatCafe_Neighbourhood_SetF85) | CatCafe_Neighbourhood_SetF85_230_VegBed_Decor in Set (CatCafe_Neighbourhood_SetF85) | 0.59 | Neighbourhood | (42.8, 1.1, 1972.2) |
| inside one model | CatCafe_Neighbourhood_SetF85_227_VegBed_Decor in Set (CatCafe_Neighbourhood_SetF85) | CatCafe_Neighbourhood_SetF85_227_VegBed_Decor in Set (CatCafe_Neighbourhood_SetF85) | 0.59 | Neighbourhood | (74.8, 1.1, 1994.2) |
| inside one model | CatCafe_Park_SetF85_036_WallStone in Set (CatCafe_Park_SetF85) | CatCafe_Park_SetF85_204_FlowerPatch_Flowers in Set (CatCafe_Park_SetF85) | 0.59 | Park | (56.8, 0.7, -2099.8) |
| inside one model | CatCafe_Sewer_SetF85_008_Wall in Set (CatCafe_Sewer_SetF85) | CatCafe_Sewer_SetF85_008_Wall in Set (CatCafe_Sewer_SetF85) | 0.58 | Sewer | (2076.5, 9, -56.7) |
| inside one model | CatCafe_Woods_BackdropF85 in Backdrop (CatCafe_Woods_BackdropF85) | CatCafe_Woods_BackdropF85 in Backdrop (CatCafe_Woods_BackdropF85) | 0.58 | Woods | (-2015.3, 10.5, -96.1) |
| inside one model | CatCafe_Sewer_SetF85_127_TyreStack in Set (CatCafe_Sewer_SetF85) | CatCafe_Sewer_SetF85_127_TyreStack in Set (CatCafe_Sewer_SetF85) | 0.58 | Sewer | (2084.7, 1.1, 50.2) |
| inside one model | CatCafe_Sewer_SetF85_146_TyreStack in Set (CatCafe_Sewer_SetF85) | CatCafe_Sewer_SetF85_146_TyreStack in Set (CatCafe_Sewer_SetF85) | 0.58 | Sewer | (2104.7, 1.1, -53.8) |
| inside one model | CatCafe_Sewer_SetF85_156_TyreStack in Set (CatCafe_Sewer_SetF85) | CatCafe_Sewer_SetF85_156_TyreStack in Set (CatCafe_Sewer_SetF85) | 0.58 | Sewer | (2210.7, 1.1, -51.8) |
| inside one model | CatCafe_Sewer_SetF85_013_TunnelMouth in Set (CatCafe_Sewer_SetF85) | CatCafe_Sewer_SetF85_015_Wall in Set (CatCafe_Sewer_SetF85) | 0.58 | Sewer | (1802.3, 9.9, 56.4) |
| inside one model | CatCafe_Sewer_SetF85_015_Wall in Set (CatCafe_Sewer_SetF85) | CatCafe_Sewer_SetF85_015_Wall in Set (CatCafe_Sewer_SetF85) | 0.58 | Sewer | (1835.4, 9.9, 56.4) |
| inside one model | CatCafe_Sewer_SetF85_074_TyreStack in Set (CatCafe_Sewer_SetF85) | CatCafe_Sewer_SetF85_074_TyreStack in Set (CatCafe_Sewer_SetF85) | 0.58 | Sewer | (1733, 2.3, -32.8) |
| inside one model | CatCafe_Sewer_SetF85_085_TyreStack in Set (CatCafe_Sewer_SetF85) | CatCafe_Sewer_SetF85_085_TyreStack in Set (CatCafe_Sewer_SetF85) | 0.58 | Sewer | (1842.5, 2.3, -50.5) |
| inside one model | CatCafe_Sewer_SetF85_099_TyreStack in Set (CatCafe_Sewer_SetF85) | CatCafe_Sewer_SetF85_099_TyreStack in Set (CatCafe_Sewer_SetF85) | 0.58 | Sewer | (1904.5, 2.3, 53.5) |
| inside one model | CatCafe_Sewer_SetF85_110_TyreStack in Set (CatCafe_Sewer_SetF85) | CatCafe_Sewer_SetF85_110_TyreStack in Set (CatCafe_Sewer_SetF85) | 0.58 | Sewer | (1936.5, 2.3, 51.5) |
| inside one model | CatCafe_Neighbourhood_SetF85_142_Bungalow in Set (CatCafe_Neighbourhood_SetF85) | CatCafe_Neighbourhood_SetF85_142_Bungalow in Set (CatCafe_Neighbourhood_SetF85) | 0.57 | Neighbourhood | (35.4, 0.6, 2029) |
| inside one model | CatCafe_Neighbourhood_SetF85_298_Bungalow in Set (CatCafe_Neighbourhood_SetF85) | CatCafe_Neighbourhood_SetF85_298_Bungalow in Set (CatCafe_Neighbourhood_SetF85) | 0.57 | Neighbourhood | (60.4, 0.6, 2181) |
| inside one model | CatCafe_Park_SetF85_121_Kiosk in Set (CatCafe_Park_SetF85) | CatCafe_Park_SetF85_121_Kiosk in Set (CatCafe_Park_SetF85) | 0.57 | Park | (-46.5, 4, -1919.7) |
| inside one model | CatCafe_Sewer_SetF85_005_Wall in Set (CatCafe_Sewer_SetF85) | CatCafe_Sewer_SetF85_005_Wall in Set (CatCafe_Sewer_SetF85) | 0.57 | Sewer | (1859.6, 8.9, -56.7) |
| inside one model | CatCafe_Park_SetF85_100_FlowerBed_Flowers in Set (CatCafe_Park_SetF85) | CatCafe_Park_SetF85_100_FlowerBed_Flowers in Set (CatCafe_Park_SetF85) | 0.57 | Park | (-30.5, 1.2, -1864.1) |
| inside one model | CatCafe_Neighbourhood_SetF85_209_FlowerBed_Flowers in Set (CatCafe_Neighbourhood_SetF85) | CatCafe_Neighbourhood_SetF85_209_FlowerBed_Flowers in Set (CatCafe_Neighbourhood_SetF85) | 0.57 | Neighbourhood | (28.5, 1.2, 1934.1) |
| inside one model | CatCafe_Park_SetF85_181_FlowerBed_Flowers in Set (CatCafe_Park_SetF85) | CatCafe_Park_SetF85_181_FlowerBed_Flowers in Set (CatCafe_Park_SetF85) | 0.57 | Park | (35.9, 1.2, -2134.8) |
| inside one model | CatCafe_Park_SetF85_205_FlowerPatch_Flowers in Set (CatCafe_Park_SetF85) | CatCafe_Park_SetF85_205_FlowerPatch_Flowers in Set (CatCafe_Park_SetF85) | 0.56 | Park | (-40.2, 0.7, -1989.3) |
| inside one model | CatCafe_Alleyway_Backdrop in Backdrop (CatCafe_Alleyway_Backdrop) | CatCafe_Alleyway_Backdrop in Backdrop (CatCafe_Alleyway_Backdrop) | 0.56 | Alley | (-1493, 17.7, -1465.4) |
| inside one model | CatCafe_Sewer_SetF85_007_Wall in Set (CatCafe_Sewer_SetF85) | CatCafe_Sewer_SetF85_007_Wall in Set (CatCafe_Sewer_SetF85) | 0.56 | Sewer | (2026.1, 8.9, -56.7) |
| inside one model | CatCafe_Sewer_SetF85_106_RubberDucks in Set (CatCafe_Sewer_SetF85) | CatCafe_Sewer_SetF85_106_RubberDucks in Set (CatCafe_Sewer_SetF85) | 0.56 | Sewer | (2000, 0.6, -13.9) |
| inside one model | CatCafe_Neighbourhood_SetF85_098_BoxHedge in Set (CatCafe_Neighbourhood_SetF85) | CatCafe_Neighbourhood_SetF85_099_FlowerBed_Flowers in Set (CatCafe_Neighbourhood_SetF85) | 0.56 | Neighbourhood | (-56.4, 1.2, 1877) |
| inside one model | CatCafe_Neighbourhood_SetF85_082_BoxHedge in Set (CatCafe_Neighbourhood_SetF85) | CatCafe_Neighbourhood_SetF85_083_FlowerBed_Flowers in Set (CatCafe_Neighbourhood_SetF85) | 0.56 | Neighbourhood | (6.7, 1.2, 1829) |
| inside one model | CatCafe_Neighbourhood_SetF85_140_BoxHedge in Set (CatCafe_Neighbourhood_SetF85) | CatCafe_Neighbourhood_SetF85_141_FlowerBed_Flowers in Set (CatCafe_Neighbourhood_SetF85) | 0.56 | Neighbourhood | (28.6, 1.2, 2023) |
| inside one model | CatCafe_Park_SetF85_072_LowHedge in Set (CatCafe_Park_SetF85) | CatCafe_Park_SetF85_073_Urn_Flowers in Set (CatCafe_Park_SetF85) | 0.56 | Park | (31.3, 2.8, -1888.1) |
| inside one model | CatCafe_Park_SetF85_088_LowHedge in Set (CatCafe_Park_SetF85) | CatCafe_Park_SetF85_089_Urn_Flowers in Set (CatCafe_Park_SetF85) | 0.56 | Park | (15.3, 2.8, -2074.1) |
| inside one model | CatCafe_Neighbourhood_SetF85_138_Hedge in Set (CatCafe_Neighbourhood_SetF85) | CatCafe_Neighbourhood_SetF85_181_LowHedge in Set (CatCafe_Neighbourhood_SetF85) | 0.55 | Neighbourhood | (-13.4, 2.3, 2023.7) |
| inside one model | CatCafe_Neighbourhood_SetF85_154_Hedge in Set (CatCafe_Neighbourhood_SetF85) | CatCafe_Neighbourhood_SetF85_180_LowHedge in Set (CatCafe_Neighbourhood_SetF85) | 0.55 | Neighbourhood | (-40.6, 2.3, 2070.3) |
| inside one model | CatCafe_Neighbourhood_SetF85_115_Hedge in Set (CatCafe_Neighbourhood_SetF85) | CatCafe_Neighbourhood_SetF85_129_LowHedge in Set (CatCafe_Neighbourhood_SetF85) | 0.55 | Neighbourhood | (61.4, 2.3, 1876.3) |
| inside one model | CatCafe_Park_SetF85_126_Glasshouse in Set (CatCafe_Park_SetF85) | CatCafe_Park_SetF85_126_Glasshouse_Glass in Set (CatCafe_Park_SetF85) | 0.55 | Park | (25, 4.2, -1984.5) |
| inside one model | CatCafe_Camp_Alleyway in CampSet (CatCafe_Camp_Alleyway) | CatCafe_Camp_Alleyway_021_CardboardBox in CampSet (CatCafe_Camp_Alleyway) | 0.55 | Alley | (-1431.7, 0.7, -1243.7) |
| inside one model | CatCafe_Woods_SetF85_038_WallPalisade in Set (CatCafe_Woods_SetF85) | CatCafe_Woods_SetF85_067_OldTree in Set (CatCafe_Woods_SetF85) | 0.55 | Woods | (-2238.9, 4.6, -77.2) |
| inside one model | CatCafe_Woods_SetF85_037_WallPalisade in Set (CatCafe_Woods_SetF85) | CatCafe_Woods_SetF85_071_OldTree in Set (CatCafe_Woods_SetF85) | 0.55 | Woods | (-2238.9, 4.6, 77.2) |
| inside one model | CatCafe_Sewer_BackdropF85 in Backdrop (CatCafe_Sewer_BackdropF85) | CatCafe_Sewer_BackdropF85 in Backdrop (CatCafe_Sewer_BackdropF85) | 0.55 | Sewer | (2330.2, 16.5, 102.7) |

### Clipping (70)

| part | sunk into | deepest | pokes through | where | at |
|---|---|---|---|---|---|
| CatCafe_Camp_Alleyway_000_Basket in CampSet (CatCafe_Camp_Alleyway) | Basket in CampBasket | 0.91 | yes | Alley | (-1389, 1.3, -1261.5) |
| CatCafe_Camp_ParkF85_000_Basket in CampSet (CatCafe_Camp_ParkF85) | Basket in CampBasket | 0.91 | yes | Park | (11, 1.3, -1832) |
| CatCafe_Camp_NeighbourhoodF85_000_Basket in CampSet (CatCafe_Camp_NeighbourhoodF85) | Basket in CampBasket | 0.91 | yes | Neighbourhood | (-11, 1.3, 1772) |
| CatCafe_Camp_WoodsF85_000_Basket in CampSet (CatCafe_Camp_WoodsF85) | Basket in CampBasket | 0.91 | yes | Woods | (-1742, 1.3, -11) |
| CatCafe_Camp_SewerF85_000_Basket in CampSet (CatCafe_Camp_SewerF85) | Basket in CampBasket | 0.91 | yes | Sewer | (1702, 1.3, 11) |
| CatCafe_Park_SetF85_186_Willow_Decor in Set (CatCafe_Park_SetF85) | CatCafe_Park_RescueTree_Branch in rescue_park_2_Trap (CatCafe_Park_RescueTree) | 0.5 | yes | Park | (45, 4.3, -2030) |
| CatCafe_Alley_Building_MusicShop in CatCafe_Alley_Building_MusicShop | CatCafe_Alley_Crate in CatCafe_Alley_Crate | 0.33 | yes | Alley | (-1357.2, 0.3, -1284.7) |
| CatCafe_Alley_Building_Bakery in CatCafe_Alley_Building_Bakery | CatCafe_Alleyway_Backdrop in Backdrop (CatCafe_Alleyway_Backdrop) | 0.26 | yes | Alley | (-1344, 3.6, -1400) |
| CatCafe_Alley_Building_Warehouse in CatCafe_Alley_Building_Warehouse | CatCafe_Alleyway_Backdrop in Backdrop (CatCafe_Alleyway_Backdrop) | 0.26 | yes | Alley | (-1344, 3.6, -1479.8) |
| CatCafe_Alley_Building_Townhouses in CatCafe_Alley_Building_Townhouses | CatCafe_Alleyway_Backdrop in Backdrop (CatCafe_Alleyway_Backdrop) | 0.26 | yes | Alley | (-1344, 3.6, -1338.2) |
| CatCafe_Alley_Building_MusicShop in CatCafe_Alley_Building_MusicShop | CatCafe_Alleyway_Backdrop in Backdrop (CatCafe_Alleyway_Backdrop) | 0.26 | yes | Alley | (-1344, 3.6, -1303.8) |
| CatCafe_Alley_Building_Apartments in CatCafe_Alley_Building_Apartments | CatCafe_Alleyway_Backdrop in Backdrop (CatCafe_Alleyway_Backdrop) | 0.26 | yes | Alley | (-1344, 3.6, -1445.7) |
| CatCafe_Alley_Building_Grocer in CatCafe_Alley_Building_Grocer | CatCafe_Alleyway_Backdrop in Backdrop (CatCafe_Alleyway_Backdrop) | 0.26 | yes | Alley | (-1344, 3.6, -1514.2) |
| CatCafe_Alley_Building_NarrowHouses in CatCafe_Alley_Building_NarrowHouses | CatCafe_Alleyway_Backdrop in Backdrop (CatCafe_Alleyway_Backdrop) | 0.26 | yes | Alley | (-1344, 3.6, -1367.5) |
| CatCafe_Alley_Building_ClockHouse in CatCafe_Alley_Building_ClockHouse | CatCafe_Alleyway_Backdrop in Backdrop (CatCafe_Alleyway_Backdrop) | 0.25 | yes | Alley | (-1456, 3.6, -1400) |
| Ground in Woods | CatCafe_Woods_BackdropF85_Hills in Backdrop (CatCafe_Woods_BackdropF85) | 22.87 |  | Woods | (-1673, -0.6, 66.2) |
| Ground in Park | CatCafe_Park_BackdropF85_Hills in Backdrop (CatCafe_Park_BackdropF85) | 17.11 |  | Park | (107.7, -0.6, -2064.2) |
| Ground in Neighbourhood | CatCafe_Neighbourhood_BackdropF85_Hills in Backdrop (CatCafe_Neighbourhood_BackdropF85) | 16.25 |  | Neighbourhood | (-88.4, -0.6, 1685.3) |
| Ground in Sewer | CatCafe_Sewer_BackdropF85_Hills in Backdrop (CatCafe_Sewer_BackdropF85) | 15.2 |  | Sewer | (1625.4, -0.6, 50.3) |
| Wall in Alley | CatCafe_Alley_Building_NarrowHouses in CatCafe_Alley_Building_NarrowHouses | 3.5 |  | Alley | (-1438, 5.1, -1526) |
| Wall in Alley | CatCafe_Alley_Building_ClockHouse in CatCafe_Alley_Building_ClockHouse | 3.5 |  | Alley | (-1400, 5.1, -1526) |
| Wall in Alley | CatCafe_Alley_Building_Grocer in CatCafe_Alley_Building_Grocer | 3.5 |  | Alley | (-1369.5, 5.1, -1526) |
| CatCafe_Park_SetF85_186_Willow in Set (CatCafe_Park_SetF85) | CatCafe_Park_RescueTree_Trunk in rescue_park_2_Trap (CatCafe_Park_RescueTree) | 2.2 |  | Park | (45.4, 7.3, -2030) |
| Wall in Alley | CatCafe_Alley_Building_Bakery in CatCafe_Alley_Building_Bakery | 2.15 |  | Alley | (-1445.5, 7.7, -1505.2) |
| Wall in Alley | CatCafe_Alley_Building_MusicShop in CatCafe_Alley_Building_MusicShop | 2.15 |  | Alley | (-1445.5, 7.1, -1363.5) |
| Wall in Alley | CatCafe_Alley_Building_Apartments in CatCafe_Alley_Building_Apartments | 2.1 |  | Alley | (-1445.5, 7.5, -1329.2) |
| Wall in Alley | CatCafe_Alley_Building_Warehouse in CatCafe_Alley_Building_Warehouse | 2 |  | Alley | (-1445.5, 5.1, -1470.8) |
| Wall in Alley | CatCafe_Alley_Building_Townhouses in CatCafe_Alley_Building_Townhouses | 2 |  | Alley | (-1445.5, 5.1, -1436.5) |
| CatCafe_Park_SetF85_186_Willow_Decor in Set (CatCafe_Park_SetF85) | CatCafe_Park_RescueTree_Trunk in rescue_park_2_Trap (CatCafe_Park_RescueTree) | 0.86 |  | Park | (45.1, 7.2, -2031.1) |
| CatCafe_Park_SetF85_186_Willow in Set (CatCafe_Park_SetF85) | CatCafe_Park_RescueTree_Branch in rescue_park_2_Trap (CatCafe_Park_RescueTree) | 0.81 |  | Park | (42.3, 4.7, -2029.9) |
| WallLeft in Woods | CatCafe_Woods_SetF85_040_WallCliff in Set (CatCafe_Woods_SetF85) | 0.57 |  | Woods | (-2207.9, 2.3, -79.8) |
| WallLeft in Woods | CatCafe_Woods_SetF85_052_WallCliff in Set (CatCafe_Woods_SetF85) | 0.57 |  | Woods | (-2003.3, 2.3, -79.8) |
| WallRight in Woods | CatCafe_Woods_SetF85_029_WallCliff in Set (CatCafe_Woods_SetF85) | 0.57 |  | Woods | (-2101.4, 3, 79.8) |
| WallRight in Woods | CatCafe_Woods_SetF85_017_WallCliff in Set (CatCafe_Woods_SetF85) | 0.57 |  | Woods | (-1914.4, 3, 79.8) |
| WallLeft in Woods | CatCafe_Woods_SetF85_046_WallCliff in Set (CatCafe_Woods_SetF85) | 0.37 |  | Woods | (-2110.7, 2.2, -79.7) |
| WallLeft in Woods | CatCafe_Woods_SetF85_058_WallCliff in Set (CatCafe_Woods_SetF85) | 0.37 |  | Woods | (-1906, 2.2, -79.7) |
| WallLeft in Woods | CatCafe_Woods_SetF85_066_WallCliff in Set (CatCafe_Woods_SetF85) | 0.37 |  | Woods | (-1776.4, 2.5, -79.7) |
| WallRight in Woods | CatCafe_Woods_SetF85_035_WallCliff in Set (CatCafe_Woods_SetF85) | 0.37 |  | Woods | (-2198.7, 3, 79.7) |
| WallRight in Woods | CatCafe_Woods_SetF85_023_WallCliff in Set (CatCafe_Woods_SetF85) | 0.37 |  | Woods | (-2011.6, 3, 79.7) |
| WallFar in Woods | CatCafe_Woods_SetF85_000_WallCliff in Set (CatCafe_Woods_SetF85) | 0.37 |  | Woods | (-2244.7, 2.2, -73.6) |
| WallFar in Woods | CatCafe_Woods_SetF85_008_WallCliff in Set (CatCafe_Woods_SetF85) | 0.37 |  | Woods | (-2244.7, 2.5, 51.4) |
| CatCafe_Camp_WoodsF85 in CampSet (CatCafe_Camp_WoodsF85) | CatCafe_Camp_Cannon_Woods in WoodsCannon (CatCafe_Camp_Cannon_Woods) | 0.25 |  | Woods | (-1724.4, 0.3, 0) |
| WallFar in Park | CatCafe_Park_SetF85_063_Pillar in Set (CatCafe_Park_SetF85) | 0.2 |  | Park | (-58.3, 0.5, -2154.6) |
| WallFar in Park | CatCafe_Park_SetF85_007_Pillar in Set (CatCafe_Park_SetF85) | 0.2 |  | Park | (-34.8, 0.5, -2154.6) |
| WallFar in Park | CatCafe_Park_SetF85_005_Pillar in Set (CatCafe_Park_SetF85) | 0.2 |  | Park | (-11.6, 0.5, -2154.6) |
| WallFar in Park | CatCafe_Park_SetF85_003_Pillar in Set (CatCafe_Park_SetF85) | 0.2 |  | Park | (11.6, 0.5, -2154.6) |
| WallFar in Park | CatCafe_Park_SetF85_001_Pillar in Set (CatCafe_Park_SetF85) | 0.2 |  | Park | (34.8, 0.5, -2154.6) |
| WallFar in Park | CatCafe_Park_SetF85_055_Pillar in Set (CatCafe_Park_SetF85) | 0.2 |  | Park | (58.3, 0.5, -2154.6) |
| WallLeft in Park | CatCafe_Park_SetF85_030_Pillar in Set (CatCafe_Park_SetF85) | 0.2 |  | Park | (-59.6, 0.5, -2127.5) |
| WallLeft in Park | CatCafe_Park_SetF85_028_Pillar in Set (CatCafe_Park_SetF85) | 0.2 |  | Park | (-59.6, 0.5, -2102) |
| WallLeft in Park | CatCafe_Park_SetF85_026_Pillar in Set (CatCafe_Park_SetF85) | 0.2 |  | Park | (-59.6, 0.5, -2076.5) |
| WallLeft in Park | CatCafe_Park_SetF85_024_Pillar in Set (CatCafe_Park_SetF85) | 0.2 |  | Park | (-59.6, 0.5, -2051) |
| WallLeft in Park | CatCafe_Park_SetF85_022_Pillar in Set (CatCafe_Park_SetF85) | 0.2 |  | Park | (-59.6, 0.5, -2025.5) |
| WallLeft in Park | CatCafe_Park_SetF85_020_Pillar in Set (CatCafe_Park_SetF85) | 0.2 |  | Park | (-59.6, 0.5, -2000) |
| WallLeft in Park | CatCafe_Park_SetF85_018_Pillar in Set (CatCafe_Park_SetF85) | 0.2 |  | Park | (-59.6, 0.5, -1974.5) |
| WallLeft in Park | CatCafe_Park_SetF85_016_Pillar in Set (CatCafe_Park_SetF85) | 0.2 |  | Park | (-59.6, 0.5, -1949) |
| WallLeft in Park | CatCafe_Park_SetF85_014_Pillar in Set (CatCafe_Park_SetF85) | 0.2 |  | Park | (-59.6, 0.5, -1923.5) |
| WallLeft in Park | CatCafe_Park_SetF85_012_Pillar in Set (CatCafe_Park_SetF85) | 0.2 |  | Park | (-59.6, 0.5, -1898) |
| WallLeft in Park | CatCafe_Park_SetF85_010_Pillar in Set (CatCafe_Park_SetF85) | 0.2 |  | Park | (-59.6, 0.5, -1872.5) |
| WallRight in Park | CatCafe_Park_SetF85_033_Pillar in Set (CatCafe_Park_SetF85) | 0.2 |  | Park | (59.6, 0.5, -2127.5) |
| WallRight in Park | CatCafe_Park_SetF85_035_Pillar in Set (CatCafe_Park_SetF85) | 0.2 |  | Park | (59.6, 0.5, -2102) |
| WallRight in Park | CatCafe_Park_SetF85_037_Pillar in Set (CatCafe_Park_SetF85) | 0.2 |  | Park | (59.6, 0.5, -2076.5) |
| WallRight in Park | CatCafe_Park_SetF85_039_Pillar in Set (CatCafe_Park_SetF85) | 0.2 |  | Park | (59.6, 0.5, -2051) |
| WallRight in Park | CatCafe_Park_SetF85_041_Pillar in Set (CatCafe_Park_SetF85) | 0.2 |  | Park | (59.6, 0.5, -2025.5) |
| WallRight in Park | CatCafe_Park_SetF85_043_Pillar in Set (CatCafe_Park_SetF85) | 0.2 |  | Park | (59.6, 0.5, -2000) |
| WallRight in Park | CatCafe_Park_SetF85_045_Pillar in Set (CatCafe_Park_SetF85) | 0.2 |  | Park | (59.6, 0.5, -1974.5) |
| WallRight in Park | CatCafe_Park_SetF85_047_Pillar in Set (CatCafe_Park_SetF85) | 0.2 |  | Park | (59.6, 0.5, -1949) |
| WallRight in Park | CatCafe_Park_SetF85_049_Pillar in Set (CatCafe_Park_SetF85) | 0.2 |  | Park | (59.6, 0.5, -1923.5) |
| WallRight in Park | CatCafe_Park_SetF85_051_Pillar in Set (CatCafe_Park_SetF85) | 0.2 |  | Park | (59.6, 0.5, -1898) |
| WallRight in Park | CatCafe_Park_SetF85_053_Pillar in Set (CatCafe_Park_SetF85) | 0.2 |  | Park | (59.6, 0.5, -1872.5) |
