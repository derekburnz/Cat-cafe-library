---
name: advent-calendar-build
description: Advent calendar #5502 build facts: art PR #5511 names, board model layout, cat ids, locks
metadata:
  type: project
---
Advent calendar (#5502, due Wed Nov 25 2026). Art is in PR #5511 (Model thread). Cat models CatCafe_Cat_PeppermintSwirl, _Nutcracker, _NorthernLights, _SilentNight, each with _Sit and _Work; exclusive, so no gold twins. Ids: peppermint_swirl, nutcracker, northern_lights, silent_night, and they must go into DragonKeep.eventCat before Dec 1.
Board CatCafe_Square_AdventBoard: 7.4 wide, 14.2 tall, pivot at base centre, front -Z. Doors are child Models _Door01 to _Door24 pivoted on the hinge (turn negative about Y to open). Door 1 top left, rows of 4. Prize01 to Prize24 Attachments behind doors, PromptAnchor in front. Icons at exports/icons/CatCafe_Icon_Cat_<Name>.png and _Dark.png, not uploaded yet. Suggested spot beside the globe.
Locks: server UTC date (door 1 Dec 1 20:00 UTC, last open Jan 3 23:59 UTC) and switch adventCalendar (needs christmasEvent too). The door opens only on a player tap. See [[game-audit-2026-11-19]].
