# Town Square v5 station spots (Derek OK 13:50 UTC Nov 18, #5224)

Roblox world coords, square centre (0, 0), the south sign arch (spawn side) at z -82.5. Standing at the spawn looking north (+z), +x is on your LEFT, so these match the render as Derek saw it. rotY in degrees for CFrame.Angles(0, rad(rotY), 0), model front -Z, each turned to the cannon (Leaderboards straight across, Fish Market and Decor Stand turned 40 percent toward straight).
pivot x, z are where model:PivotTo goes (the model's own origin, base centre as built); foot x, z are its footprint centre, for reference. Use the pivot columns.
Square 108 x 165: TownSquareHalfWidth 54, TownSquareHalfDepth 82.5. Rally Board removed. The Night Cart (DealerCart) is its own spot beside the Mystic Pool. Cannon (0, 0) and pad (0, -18) stay.

| Model | pivot x | pivot z | rotY | foot x | foot z |
|---|---|---|---|---|---|
| CatCafe_Town_DayCart | -22.31 | 69.13 | -18.1 | -22.51 | 69.04 |
| CatCafe_Street_FishMarket | -38.13 | 50.32 | -58.0 | -37.65 | 50.53 |
| CatCafe_Square_DecorStand | -41.74 | 39.58 | -63.8 | -41.41 | 39.42 |
| CatCafe_Street_BellhopStand | -44.71 | 15.27 | -71.1 | -44.71 | 15.27 |
| CatCafe_Town_LeaderboardRow | -44.00 | -17.00 | -90.0 | -44.00 | -17.00 |
| CatCafe_Square_UpdatePoster | -37.99 | -49.80 | -142.7 | -37.98 | -49.78 |
| CatCafe_Town_FeedbackStand | -33.51 | -58.19 | -150.1 | 9.51 from the Update Poster |
| CatCafe_Street_ThanksBoard | -20.50 | -76.30 | 180.0 | 2x board, faces straight north at the cannon; 6.56 from the lamp at (-24.5, -81.5) |
| CatCafe_Square_PitySign | 21.18 | 69.80 | 16.9 | 21.18 | 69.80 |
| CatCafe_Town_ArcadeCabinet | 32.85 | 59.78 | 28.8 | 32.66 | 59.43 |
| CatCafe_Street_CodesCat | 46.67 | 46.49 | 45.1 | 41.03 | 40.87 |
| CatCafe_Camp_Park_MysticPool | 44.58 | 12.02 | 74.9 | 44.84 | 12.09 |
| CatCafe_Street_DealerCart | 44.91 | -12.64 | 105.1 | 44.84 | -12.09 |
| CatCafe_Street_SpinWheel | 40.32 | -44.35 | 137.7 | 40.08 | -44.09 |
| CatCafe_Square_MysteryCart | 28.69 | -65.08 | 156.2 | 28.43 | -64.41 |
| CatCafe_Square_MysterySign | 20.73 | -71.01 | 163.7 | 20.48 | -70.17 |

Updated 14:20 UTC Nov 18: the Thank You board is 2x (24 wide, 31.5 tall), so it gets its own spot by the south arch and the Feedback stand moves round the ring.
Updated 14:25 UTC Nov 18: Thanks board z -76.3 and Feedback (-33.51, -58.19) for the 8 and 6.5 stud fit rules.
