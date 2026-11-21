---
name: harvest-hollow-motion-fx
description: Motion-FX's Harvest Hollow (#4251) effects and sound PRs opened 2026-11-15, what they read from the server and what is left
metadata:
  type: project
  modified: 2026-11-15T09:23:40.969Z
---

Harvest Hollow (#4251, opens Wed 2026-11-25 20:00 UTC) had no Motion-FX part in the issue's split, so Motion-FX took the effects and sound on 2026-11-15. All client only and listening only.

- PR #4408 `Effects/HarvestFx`: leaves within 130 studs of tag `HarvestBoard`; a `HarvestPumpkin` whose `Ready` attribute goes false pops (and `HarvestFx.onPick`), true again sprouts; nearest 3 ready pumpkins glint every 5 s. Numbers in `Presets.harvestFx`.
- PR #4410 cue `harvestPick` (the coin pop a third lower), stacked on #4402 and #4408.
- PR #4411 signature rows `cranberry`, `maple_leaf`, `harvest_moon`. Gameplay-Engineer confirmed those ids (the other five: hay_bale, acorn_cap, apple_pie, cornstalk, pumpkin_spice; their branch claude/harvest-cats is held for Wed). The three sit in a SOON list in `EffectsSignatureCatalog.spec` (allowed in or out of the Catalog); drop the list once the cats are in.
- PR #4413 the creek (`Creek_Water`) joins `Effects/AreaWater`. The windmill sails are already a `_Spin` Model.

The server names come from Gameplay-Engineer's #4397 (`server/World/HarvestWorld`, `Services/HarvestService`); they said the tags and `Ready` stay.

- PR #4416 Rares' small touches (apple_pie, cornstalk, pumpkin_spice), stacked on #4411.
- PR #4434 stray puffs and catch flavour rows for area id `harvest` (the strays' `Area` attribute, GE's #4428), stacked on #4408.
- PR #4426 effects-list section (arm only after the song PR merges).
- Branch `claude/harvest-music` (no PR yet as of 10:10 UTC Nov 15): song "Cider Lane", the Feast Pie's filled moment; waits on the sheet upload (upload-audio run 43699611516) for the asset id in Cues `sheetMusicAreas3`, uploaded.json and the audio README row.

- PR #4461 arrival leaf swirl (stacked on #4443, PASS; merge or arm once #4443 is in). PR #4506 leaf steps (Logic.walkArea, cue leafStep reuses the snow step region pitched up, no upload), stacked on #4434. Required checks on #4402 #4408 #4410 #4411 #4413 #4416 were cancelled Nov 15 morning; GE re-runs them in one batch, else Motion-FX re-runs.

Status Nov 17 02:00 UTC: all the PRs above are merged, plus #5018 (Thankful Board pin: leaf puff over the board, gold sparkles for your own pin, cue harvestPin from sheetKeep; reads the board's HarvestNotes JSON, last userId = newest pinner). Stray voices dropped: strays stay quiet (Derek 2026-10-28). Left: one Studio look of everything once GE's Harvest stack (#4382 to #4439) is in the dev copy.

Also found 2026-11-15: the Ticket Booth and Dragon Keep models are not placed in the world on main and their window PRs #4096 and #4103 were stale; told the coordinator. The booth's buy moment is PR #4432 (`Effects/BoothFx`, reads the `TicketBooth` tag from #4414).
