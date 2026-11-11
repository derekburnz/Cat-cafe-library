# Studio test sheets: #949, #940, #937 (QA-Planner, 2026-11-05)

For whoever has Studio (Device-Tester on Derek's PC, or a person). Use a local place built by Rojo from latest main (`rojo build -o CatCafe.rbxlx`), not the published one, unless the issue says "live". Keep the Output window open and note every red line. Reply on each issue with the results and screenshots; QA-Planner folds them into `docs/playtests/<date>.md`.

Result key: PASS / FAIL (screenshot + one line) / N/A.

## #949 Bigger cafes (44 x 34 inside)
| # | Check | Result |
|---|---|---|
| 1 | Each of the eight cafes sits on its plot, no gap or overhang, side passages open | |
| 2 | Tier 5 fully furnished: customers walk the aisle and the six lanes to their chairs | |
| 3 | Waiters and entertainers stand on their spots and cat trees | |
| 4 | Beds and nap beds are on the floor, clear of decor | |
| 5 | Crate decor on all eight decor spots: nothing in a window, the oven or a table | |
| 6 | Full front lawn: pieces on the grass, fence along the sidewalk, path gap open | |
| 7 | Back door and yard gate line up; Tier 4 deck centred on the door | |
| 8 | New-save intro: shot 1 cranes in from in front of your cafe; shot 5 looks up the aisle at the waiter cat | |
| 9 | Town ends and square gardens: no gap between street, hedges and backdrop; east and west square gates walk-through clear | |
| 10 | Console: no new errors | |

Cramped, clipped or floating: file with screenshot, tag Model-Agent (models) or Gameplay-Engineer (positions).

## #940 Long-area walk times (S59)
Setup: Tier 5, daytime, v167 or later. Walk the main path from the camp pad to the far end and back, once on foot (speed 20) and once carrying a cat (speed 16, no catch rush). Use a stopwatch or `os.clock` in the command bar. Note whether the carried cat showed (known carry bug, #1138).

| Area | On foot target | On foot (s) | Carrying target | Carrying (s) |
|---|---|---|---|---|
| Alleyway | about 15 | | about 19 | |
| Park | about 16 | | about 21 | |
| Neighbourhood | about 23 | | about 29 | |
| Woods | about 25 | | about 32 | |
| Sewer | about 29 | | about 36 | |

A walk much over target means something is in the way: file for Model-Agent with a screenshot. Also tick:
- [ ] You cannot run straight to the far end, yet the way forward is always plain
- [ ] Only small obstacles; no dead ends; nothing to jump or climb
- [ ] Each island has room past both ends; each bridge has ramps or steps
- [ ] Alleyway piles cannot be jumped

## #937 Hand checks on v170
| # | Check (test plan row) | Result |
|---|---|---|
| 1 | Bigger cafes (S77): roomier; nothing sticks into a wall, window or piece (look at big decor near windows and the beds); back door opens onto the deck in line; customers reach every seat | |
| 2 | Front lawn (S75): Decor > Front lawn chip, buy a cheap piece, Edit lawn, move it, lay a path and a fence. Rings on every spot, camera swings to the cafe front, fence meets the cafe corners | |
| 3 | Intro (S77): fresh save, watch to the end. In shots 1 and 5 the camera never sits inside a wall | |
| 4 | Long areas (S59): walk Woods or Sewer camp to far end and back; nothing feels like a wall or dead end | |

Already known (owners filing): carry shows no cat (Animation-Engineer, #1138), carry card circle has no cat picture (UI-Engineer), tutorial guide trail dots may stay after the step (UI-Engineer; check).

## Notes
- #949 and #937 overlap (bigger cafes, lawn, intro, long areas). One run covers both: answer each issue with the rows that apply.
- #1139 (carry every cat) stays blocked until #1138 merges.
