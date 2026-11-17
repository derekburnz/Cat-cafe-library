---
name: cat-cafe-town-layout-v3
description: Town layout v3 (Cafe Street around a 96x64 Town Square, PR #365, live as version 17) and Derek's 2026-10-27 23:56 revision
metadata:
  type: project
  modified: 2026-10-27T22:53:39.671Z
---

Derek 2026-10-27 22:44: "the main town should be wider so that it can have a central middle area for like code cat and spin wheel and more cleaned up".

Spec: docs/design/cat-cafe/town-layout-v3.md (F76, features 2l, PR #365 merged 22:54; intro 2b shot 7 hard cut PR #372), sketch town-layout-v3.svg, PNG at /mnt/project-files/Design-Agent/town-layout-v3.png (scratch generator gen.py, not in the repo).
- StreetHalfWidth 16, street z -124 to 124. Town Square x -48 to 48, z -32 to 32, gardens to |x| 63, side arches at (±63, 0) into the back alleys. Safe zone; marker reads "Town Square" (was "Plaza").
- Cafe rows z ±58 (inner, plots 1 to 4) and ±102 (outer, 5 to 8), plot centre x ±38. Alleys x 63 to 93; Alley Square z 124 to 188 (manhole z 160); Park/Woods/Sewer gates z -125; Neighbourhood gate 187.5; GroundSize 680.
- Fountain (0, 0), spawn (0, -14) facing north; Spin Wheel (-28, 16), Fish Market (28, 16), Codes Cat (-28, -16), dealer cart (28, -16), all facing the fountain; paved cross x -8 to 8 and z -6 to 6 stays clear.
- Intro shots 4 to 9 re-positioned in intro-cutscene.md 2b. No save change.
- Handed 22:53 to Gameplay-Engineer (Config.World, Layout, stations, intro), Model-Agent (square dressing), Tutorial-Agent (2b heads-up), UI-Engineer (marker label).

Live: town v3 shipped as version 17 at 23:47 (PR #384 with wider gates #381); Town Square fountain and arches are placeholders until the area kits merge. Revision asked by Derek 23:56 and 23:57: drop the Alley Square at the top of town (too big), put the Neighbourhood at the north end of the street, move the Alley Square contents (rare cat spawns, garbage bags, Alleyway Index Board) into the back alleys, and make areas easier to reach without segmenting the map: Design-Agent lays the four areas out like a compass around the Town Square so each gate is straight down one arm, visible from the fountain. Done as v3.1, the compass (F77, town-layout-v3.md section 7, PR #391 merged 00:06; intro tuning #394 merged): Alley Square removed; Neighbourhood 140x140 at (0, 196), gate z 125 at the street's north end; Woods 120x120 at (-155, 0) and Sewer 90x90 at (140, 0), gates at (-94, 0) and (94, 0) straight across the back alleys from 12-wide side arches; Park unchanged; GroundSize 600. Alleyway = two back alleys closed at both ends (AlleyNorthZ 125.5), 16 lane + 8 `nook` points at the alley ends (Epic+ only on nooks), garbage bags on the west outer wall z 80, a board and the Alley arrival inside each side arch; manhole removed. Signpost by the fountain with tier locks, paw paths in area colours, see-through boundaries, area looks spilling out at gates. Area kits are sets with the gate on -Z, turned to face the square. Intro shots 5, 6, 8, 9 in intro-cutscene.md 2c. Sketch /mnt/project-files/Design-Agent/town-layout-v3-1.png (generator town-layout-gen.py there). Handed 00:05 to Gameplay-Engineer, Model-Agent, Tutorial-Agent, UI-Engineer.

Build state 00:40: Gameplay-Engineer's v3.1 world PR #402 (gates at Layout.gatePosition, gateTurn -90 Woods, 90 Sewer, openings 24 wide z -12 to 12; Park and Neighbourhood gates stay 32). Signpost `CatCafe_Square_Signpost` placed at (-9, 0.1, -7.5) unturned, arms aimed in world space at Park (0,-125), Neighbourhood (0,125), Woods (-94,0), Sewer (94,0); each arm a blank board long in X, tall in Y, thin in Z with a string `Area` attribute (UI-Engineer PR #396, ui-contract.md "Town signpost"). Area sets: [[cat-cafe-area-kits]].

**Why:** later threads placing the Neighbourhood kit or anything in town need the v3 numbers, not v2.
**How to apply:** areas-and-stations B2 is history; v3 wins. Related: [[cat-cafe-world-layout-v2]], [[cat-cafe-intro-cutscene]], [[cat-cafe-v08-night]].
