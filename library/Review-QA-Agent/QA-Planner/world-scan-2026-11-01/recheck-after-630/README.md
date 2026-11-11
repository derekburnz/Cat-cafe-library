# Recheck after Model-Agent's PR #630 (main at b5b8024d, 2026-11-01 23:40 UTC)

Floating parts went from 87 rows to 8 (cafes 0, areas 0; the 8 left are the town gates M8 and M9, skipped since F84
removes them). M4, M6, M7, M11 and M12 are confirmed fixed.

Still open in every cafe (Plot_1 numbers, the same on all eight):

| Row | Before | After | What is left | Example (world) |
|---|---|---|---|---|
| M1 | 43 at 0.15, 15 at 0.37 | 43 at 0.15, 13 at 0.37, 2 at 0.35 | the Interior's window jambs (y 3.8 to 7.8, 0.9 wide) stand 0.15 off the wallpaper beside every window; the top trim rail (y 11.37 to 11.47) stands 0.37 off it | jamb x -32.9 to -32.0, z -75.85 to -75.65 against the wallpaper at z -76.0 |
| M2 | 24 at 0.57 | 24 at 0.57 | the same jambs stand 0.57 behind the window glass, so light shows in the slit between jamb and wall edge | (-32.3, 5.8, -120.1) |
| M3 | 6 at 0.47 | 6 at 0.455 | the Interior's top trim stands 0.455 under the roof | (-32, 12.7, -67) |
| M5 | 14 Paint, 6 Shell at 0.2 | 14 Paint, 2 Shell at 0.2 | the new base strip fixes the back wall; the side walls' Paint layer (x -53 to -52.2) still starts at y 0.2 over the grass, and two corner posts too | Paint at (-52.6, 0.1, -88); post x -51.78 to -51.42 at z -121.3 |

New clipping rows, harmless: the shell's new base now sits 0.2 into the plot floors, the front garden and the side
fence, which is what sinking it was for. The side fence trim 0.4 into the shell is G4 (in the F84 PR).

## Second recheck: Model-Agent's PR #641 branch (01239aa8, 2026-11-02 00:05 UTC)

- M1 and M2 closed. Wallpaper seams at 0.15 went from 43 to 15 per cafe. The 15 left are the curtain poles on their brackets and two shelf ornaments, which is by design. The curtains now lie on the wallpaper. They stay 0.375 to 0.57 behind the glass because the glass sits in the middle of the wall (by design).
- M5 closed. No wall paint or downpipe stands above the grass now. Three "Floor vs Paint 0.2" rows are a slot under the wallpaper at floor level, covered by the Interior's skirting, so nothing shows.
- By design per Model-Agent: the 0.37 rows are the string light strand hanging on its hooks (the M4 fix), and the M3 rows are the tie beams ending 0.455 under the sloping roof.
- Floating: cafes 0 and areas 0. The 8 rows left are the town gates that F84 removes.
