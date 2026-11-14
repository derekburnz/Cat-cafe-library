# Tier 9 and Tier 10 cafe work spots: proposal (Model-Agent, 2026-11-14 02:25 UTC)

Asked by Design-Agent (Design-Agent/notes/tier9-10-cafe-spots.md): Tier 9 adds greeter_5 and entertainer_5, Tier 10 adds barista_6 and entertainer_6. The room is full after Tier 8 (tier8-spots.md). Picture: `tier9-10-spots.png` (drawn by `tier9_10_spots_map.py`).

Status: Derek picked wall perches (option 1) on the decision card at 02:28 UTC Nov 14. The perch models are in Cat-Cafe PR #4117 (picture `wall-perches.png`). Wiring the four spots is Gameplay-Engineer's.

## 1. Wall perches (recommended)

No floor is used and the plot keeps its size. Each cat sits on a wall shelf 7 to 8 studs up, over head height, with a cushion and its role sign. Positions are first picks on the 44 x 34 room (inner walls x +-22, z +-17, wall 12.8 to the eave) and get checked against the wall pieces when the shelves are built.

| Spot | Tier | Where | First pick x, y, z | Faces |
|---|---|---|---|---|
| greeter_5 | 9 | a perch over the front door (the door is 7.5 tall) | 0, 8.4, -16.1 | into the room |
| entertainer_5 | 9 | a toy shelf on the west wall between decor 4 and bed 7 | -21.1, 7.0, -5.6 | east |
| barista_6 | 10 | a menu shelf on the back wall over the counter | 0, 8.0, 16.1 | toward the door |
| entertainer_6 | 10 | a toy shelf on the east wall over nap spot 3 | 21.1, 7.0, 7.9 | west |

Models (built): CatCafe_Furniture_WallPerch_Greeter, _Barista, _Entertainer. The pivot is on the wall face at the middle of the shelf top, front is -Z, and the cat sits at the `Seat` attachment (0, 0.24, -0.95 from the pivot). The x, y, z above are the shelf pivots pulled 0.9 in from the wall; put the pivot on the inner wall face (x +-22 or z +-17) at the same height and turn the front into the room. Gameplay needs spot y above the floor for these four (entertainer_4 already sits at y 4.47 on its tree).

## 2. Back room (not picked)

The cafe grows 8 studs deeper behind the counter wall and the four spots stand on the new floor, the entertainers on two more cat trees. Every plot gets bigger, so the back yard, the back door and the town street spacing all move, and the greeter ends up far from the door. More work and more risk.

## Update 03:40 UTC Nov 14 (Design-Agent)

Tiers 9 and 10 now use only two of the four perches: greeter_5 over the door and entertainer_5 on the west wall (both pass-only at Tier 10). barista_6 and entertainer_6 stay built and wait for Tier 11 and up. No model change. Design-Agent's table is the source: Design-Agent/notes/tier9-10-cafe-spots.md.
