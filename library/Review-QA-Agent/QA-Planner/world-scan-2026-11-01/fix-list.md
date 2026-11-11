# World scan fix list (2026-11-01)

From QA-Planner's cloud world scan of main at 6a8fecb6 (the town layout v3 world; F84's cannon, camps and moved
areas are not built into the world yet, so their models are only checked on their own). Derek, 2026-10-30: "lots
of models are not connected to each other and are floating or have gaps especially around the cafe" and "models
with unfortunate placement clip into each other", with three screenshots.

Positions are world studs (x, y, z), y up, Town Square at (0, 0, 0), from the cafe on Plot_1 unless a row says
otherwise; every cafe row repeats on all eight plots. The full tables are in `world-scan.md` beside this file, every
row in the CSVs, and every part of the built world in `world-parts.tsv` (path, class, shape, CFrame, size). Re-run
with `cd games/cat-cafe/tools/cloudcheck && npm run worldscan` once the PR with the tool is on main.

Each part is checked as a box, so a gap here is at least that wide. Please check each in Studio before moving
anything, and send a before and after shot as usual.

## Model-Agent (model files in assets/cat-cafe/rbx)

| # | Model | What | Where (Plot_1) | Likely fix |
|---|---|---|---|---|
| M1 | `CatCafe_Plot_Interior` against every `CatCafe_Plot_Cafe_<colour>` shell | 63 wall-mounted pieces per cafe (trims, frames, shelves) stand 0.15 or 0.37 studs off the wallpaper all round the room. Probably Derek's first screenshot (a dark strip standing off a pink wall by the cat beds) | (-32.7, 5.8, -75.9), (-24.2, 11.4, -60.8), (-24.1, 8.2, -72.7), (-51.8, 9.3, -71.5) | fit the Interior's walls to the shell's inner faces, or move each wall piece flush |
| M2 | the same pair | 28 window frame pieces per cafe stand 0.47 to 0.57 inside the window glass, with open space between frame and glass. Probably the light leaking round the window in Derek's second screenshot | (-32.3, 5.8, -120.1) | bring the Interior's window frames out to the glass, or the glass in to the frames |
| M3 | the same pair | the Interior's top trim stands 0.42 to 0.47 under the roof: a line of light at the ceiling | (-32, 12.7, -67) | raise the trim to the roof or lower the roof edge |
| M4 | `CatCafe_Plot_Interior` | the string lights and bulbs (15 parts) float 0.2 off the wallpaper, held by nothing | (-51.6, 11.1, -67) | move them flush or add small hooks |
| M5 | `CatCafe_Plot_Cafe_<colour>` | the shell's outer walls and paint layer start at y 0.2, so outside the plot floor (back and sides) they stand 0.2 above the grass with light under them | (-51.6, 0.1, -121.3), (-52.6, 0.1, -88) | run the walls down to y 0 or a little below |
| M6 | `CatCafe_Plot_Tier3` | the outdoor string lights (15 parts) float 0.13 off the shell; the neon `Sign_Tube` (7 parts) floats 0.1 off the window glass with 0.9 studs under it | lights (-19.8, 8.9, -68.5), sign (-23.8, 4.1, -69) | lights flush with hooks; the sign on the glass or on two hanging wires |
| M7 | `CatCafe_Plot_Tier5` | a 20-part piece of the roof dressing floats 0.39 above the rest of the model | (-22.8, 27.6, -58) | drop it onto the roof |
| M8 | `CatCafe_Neighbourhood_Gate` | the whole top of the gate (207 parts) floats 0.45 above its posts | (0, 14.8, 125) | lower the top or raise the posts. Low if F84 removes the town gates |
| M9 | `CatCafe_Park_Gate` | two ornaments float 0.65 off the top; the SignBoard (7 parts) hangs 0.4 off the arch | (11.6, 13.9, -125), (0, 10.3, -124.3) | as M8 |
| M10 | area sets | props hovering over the area floor: Woods `HollowLog` 0.48, Park `WallStone` 0.54, Neighbourhood `HouseFrontA/B/C` and `RecyclingBins` 0.3 | (-242.2, 0.3, 95.3), (-77, 0.4, -144.9), (-102.9, 0.3, 204.8), (-26.8, 0.3, 165.2) | set them on the floor (y of the area floor's top). These move with the sets in F84, so a fix in the set carries over |
| M11 | `CatCafe_Sewer_SetV32` | `DripPuddle` 040 floats 1.15 above its water; two `Wall` pieces (004, 015) float 0.75 and 0.18 | (114.2, 1.9, -9.6), (179, 3.3, -85.6), (226.6, 3.3, 85.6) | drop to the floor |
| M12 | `CatCafe_Alley_Building_Apartments` | an 8-part piece (a balcony or sign) floats 0.24 off the building | (-90.8, 17.8, 75.9) | attach it |

`world-scan.md` section "Inside the model files" lists 109 models with smaller loose pieces and seams at their own
pivot; the ones above are the ones you can see from where players walk.

## Gameplay-Engineer (placement in `src/server/World/Layout.luau` and `WorldBuilder.luau`)

Gameplay-Engineer, 22:48: G1 to G6 go into the F84 PR, which rewrites the Alleyway and the town edges anyway; G3 goes
away with the Index Boards moving to the camps. QA re-runs the scan on that PR.

| # | What | Where | Placed at |
|---|---|---|---|
| G1 | The Alleyway dumpster's raised lid goes 0.29 into a frame on the Grocer's wall (x -91.4 to -89.1, y 4.1 to 6.4, z 117.66 to 117.94), while its foot stands 0.55 off the Grocer's step on the other side. Derek's third screenshot. Moving it 0.3 toward -z (z = AN - 7.8) should clear the lid and leave the foot 0.25 off the step | (-89.6, 4.2, 117.8) | Layout.luau line 535, `CatCafe_Alley_Dumpster` x = -AO + 3, z = AN - 7.5 |
| G2 | An Alleyway crate is 0.36 inside the Music Shop, and pokes out the other side | (91.2, 0.3, 115.3) | Layout.luau lines 544 to 546 |
| G3 | A Woods lantern (set piece 060) goes through the Woods Index Board's screen, 0.69 deep | (-103, 4.3, -7) | the board's spot in `Layout.indexBoards`; with F84 the board moves to the Alleyway camp, so only if the Woods keeps one |
| G4 | The cafe's side fence (`FenceSide`) stands 0.2 above the grass, and the shell's wall is 0.4 inside it | (-58, 0.1, -120.5), (-53.2, 1.7, -120.5) | WorldBuilder's plot fence |
| G5 | Town Square: a lamp is 0.23 inside the bunting; the garden wall stands 0.5 off the Square Garden | (-10.9, 9.5, -11), (-61.8, 0.4, -19.5) | Layout.luau lines 1088 to 1095; the garden wall |
| G6 | The Alleyway trash bin traps stand 0.15 above the alley floor | (-88.5, 0.2, -36), (88.5, 0.2, -40) | the `rescue_alley_1` and `_2` trap spots |

Low priority, out of sight: the Alleyway's boundary walls run 2 studs inside the buildings behind them, and the Woods
and Park boundary walls sit 0.2 to 0.57 inside cliff and pillar pieces. They only matter if a camera can get behind
a building.
