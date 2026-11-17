---
name: cat-cafe-model-contracts-f64-f80
description: Model contracts for the Mystery Visitor and gift (F64), F80 doors and flaps, Collector, back door, F79 beds, town buildings and seated customers
metadata:
  type: project
  modified: 2026-10-28T10:52:00.000Z
---

Gameplay-Engineer contracts (2026-10-28) and what Model-Agent built.

- F64 (contract #459, built #530, mystery.py): `CatCafe_NPC_MysteryVisitor`, `CatCafe_Item_MysteryGift`; visitor is a charcoal sitting cat at scale 1.3, hood `_Prop` in Head (ear points, crescent), capelet `_Cloak`; pivot = floor under the seat centre (client uses seat XZ at floorY, lookAt table), cat at 1.57 and z -0.15 forward; clears chair back. Gift pivot base centre, "?" tag at -Z. 1,636 and 362 tris.
- F80 doors (PR #462): `CatCafe_Door_<Name>` with the piece name less " Door": FireEscape, GardenGate, FrontPorch, LogCabin, PortholeHatch, PanedGlass. Optional `_Front` and `_Back` versions. `CatCafe_CatFlap_<Name>` less " Flap": NeonPaw, Birdhouse, MailSlot, TreeStump, PipeRing, Bell.
- The server pivots a door at the bottom centre of its opening, facing out. Front opening 7 wide; back opening 6 wide by 7.5 tall. The flap goes at the door model's `CatFlap` attachment, at the bottom centre of the leaf's yard face.
- Collector (#499, Gameplay 06:52): `CatCafe_NPC_Collector` on the plot's CollectorSpot, pivot on the floor, front -Z, non-colliding, within 2 x 5. Built #532: grey tabby SITTING (scale 1.45), 2.7 tall, bowler `_Prop` in Head, `_Coat`, glass `_Lens` in raised LegF2. UI tag offset ~4.0.
- Default back door (#509, doors.py): `CatCafe_Plot_BackDoor` at Plot.cframe; `_Leaf` pivot = hinge (-10.88, 0, 14.72), -90 about Y = open into the yard; `_Flap` top hinge (-8, 2.35, 14.57); leaf `CatFlap` attachment (-8, 0.22, 14.72) faces +Z; an F80 flap must cover about 2.5 tall x 2.2 wide to hide the default hole.
- F79 bedtime (#511, 08:10): CatTree attachments `Sleep_Top`, `Sleep_Shelf`, `Foot`; `CatCafe_Furniture_CatBed` (floor pivot, front -Z, 2.65 across) has `Sleep` 0.36 up and `Foot` 1.5 in front; CatTreeTower has `Sleep_1` (9.9), `Sleep_2` (5.2), `Hop_1`..`Hop_5`, `Foot`. A cat hops through every lower Hop_/Sleep_ in height order, rises 2.6 max. Bed spots (x, z, turn): bed_1 (-16.3,-12.4,-135), bed_2 (16.3,-12.4,135), bed_3 (-13.6,-12.4,180), bed_4 (16.4,-1.5,90) (off the Tier 4 tank), bed_5 (-16.4,8.5,-90), bed_6 (16.4,8.5,90). Beds are code-placed, not in the tier models.
- Town buildings (#535, 11:45, townbuildings.py): eight `CatCafe_Alley_Building_<Name>` replace WallWindows/WallDoor/FireEscape (Derek 22:37). 30.6 wide; pivot = back plane, place 2.25 behind the outer wall's inner face (onOuterWall out 2.25), end walls out 1. Warehouse keeps the fire escape: ledges_roblox landing_1 (0, 9.35, -5.05) in its own frame, crates unchanged (along -12, out -2.8 from the wall face).
- All door and flap parts are made non-colliding (a closed leaf is walked through).
- Customers (#546, customers.py): `CatCafe_NPC_Customer_<A..F|Rich>` standing (feet pivot) plus `_Sit` twin pivoted at the chair's own pivot, front to the table, forearms on a table 2.4 ahead. Dealer cart has `_Bulbs` (#552).
- F80 built (Model-Agent PR #519, 2026-10-28 09:01; doorsets.py): every set has `_Front` (pivot plot (0,0,-14) wall inside face; `_LeafL`/`_LeafR` hinge pivots at x -/+3.4, z -0.03; -90 LeafL / +90 LeafR opens in) and `_Back` (pivot plot (-8,0,14.5) turned 180; `_Leaf` on the default hinge, -90 opens out; `CatFlap` attachment model (0,0.22,-0.22); `_Sign`/`_Sign_Bulb` for nights). Flaps incl. `CatCafe_CatFlap_Plain` (for a set with no flap); `_Flap` pivot on top hinge (turn about X); Bell has `_Bell`. Default door's surround is `_FlapFrame` under `_Leaf`. Flaps never go below the leaf foot.

**Why:** these names and pivots are what the server code loads; a mismatch silently shows nothing.
**How to apply:** build and place to these names and pivots; related [[cat-cafe-area-kits]], [[cat-cafe-asset-pipeline]].
