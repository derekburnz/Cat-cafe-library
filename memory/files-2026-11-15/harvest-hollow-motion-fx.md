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

Still to do: open the song PR once the id is in, stray voices, and a Studio look of all of it once #4397 and #4428 are in the dev copy.

Also found 2026-11-15: the Ticket Booth and Dragon Keep models are not placed in the world on main and their window PRs #4096 and #4103 were stale; told the coordinator. The booth's buy moment is PR #4432 (`Effects/BoothFx`, reads the `TicketBooth` tag from #4414).
