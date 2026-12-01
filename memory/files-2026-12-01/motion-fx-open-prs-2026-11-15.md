---
name: motion-fx-open-prs-2026-11-15
description: Motion-FX PRs opened the morning of 2026-11-15 beyond Harvest Hollow (gates, booth, rumble, cherry) and what each still waits on
metadata:
  type: project
  modified: 2026-11-15T10:40:38.854Z
---

Opened by Motion-FX on 2026-11-15 between 10:00 and 10:45 UTC. Harvest ones are in [[harvest-hollow-motion-fx]].

- PR #4441 gates open in the area's colour (`Effects/Plots` dissolve reads the gate's `Area`; `Presets.gate.areaPuff`). For the 3 New Worlds. PASS, armed.
- PR #4432 Ticket Booth buy moment (`Effects/BoothFx`, tag `TicketBooth` from #4414). PASS, armed.
- PR #4445 controller rumble and phone taps (`Effects/Rumble`, called from `Context.shake` and `Context.rumble`; follows the Screen shake setting). For Wed Nov 18. NOT felt on hardware: needs a gamepad and a phone check on the Wednesday device test before anyone says it works.
- PR #4446 Cherry Blossom Grove ambience rows, ON HOLD like #4423 (do not arm). Assumes area id `cherry`; see [[cherry-blossom-grove-area]]. Asked Model-Agent for `..._Waterfall_Water` parts for mist. Song and cat effects wait on Derek deciding the area.
- PR #4443 Harvest song (sheet id 75995598698980): PASS; arm after #4402, #4408, #4410 merge, then arm docs PR #4426. PR #4434 arm after #4408.

Sync-Agent runs the checks queue in batches on 2026-11-15 (Sunday PRs first, Harvest last); and the coordinator made it a hard rule at 10:45 UTC: until 18:30 UTC on 2026-11-15 no new PRs and no pushes to the game repo unless they are for Sunday's 20:00 update; build and commit locally, push after 18:30. #4445 (head 37f2d1556, now behind the `deviceFixes` switch) and #4446 (head 9e606b2ee) were pushed before that note.

Live error notes from Growth (10:36 UTC): "Failed to load sound: Requester does not have permission" 108 times; asset-permissions workflow `list` run 43704970759 queued to find the ids. "Failed to load animation with sanitized ID": the game has no animation assets of its own; the only LoadAnimation is IntroController replaying the player's own Animate ids on the intro copy, so that one is avatar animations, not a permission gap of ours (my reading, not confirmed in Studio).

Local only as of 11:10 UTC (lost if the Motion-FX container is reclaimed, then rebuild): branch `claude/harvest-arrival` on top of `claude/harvest-music`, `HarvestFx.arrive` plus a leaf swirl on walking in (`Presets.harvestFx.arrive*`). Push and open its PR after 18:30 UTC. Asset-permissions `grant` run queued 11:01 UTC for the sound-permission error; #4445 arms after the 20:00 UTC release.

Asset grant result: run 43706815278 at 11:02 UTC granted the experience Use permission on all 568 ids main uses (0 failed). Asked Growth to compare the sound-permission error per hour before and after. Rerun `asset-permissions.yml` (action grant, ref main) after #4402, #4410 and #4443 merge, since their new sounds are not on main yet. PR #4432 (booth buy moment) merged 11:32 UTC.
