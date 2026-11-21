---
name: night-change-lag-5164
description: Day/night change lag (#5164, player feedback Nov 17): client fixes merged, nightSlice on 01:39 UTC Nov 18, server half with Gameplay-Engineer
metadata:
  type: project
  modified: 2026-11-18T01:40:15.839Z
---

Player feedback (Derek, Nov 17 23:52 UTC): "The game lags every night and day". This is issue #5164.

Client half (Motion-FX):
- #5168 spreads WorldController.setNight's World walk and night look over frames (2 ms a frame). The walk goes folder by folder.
- #5176 moves each door sign in one BulkMoveTo.
- Both sit behind the switch `nightSlice` (OFF_BY_DEFAULT), which was set true at 01:39 UTC on Nov 18 (flags run 44217472043). It takes effect with the first publish after 01:36 UTC Nov 18.

Sync's Studio read, Tier 4 Alleyway (51.7k World descendants):
- setNight was 33 to 56 ms in one frame. It is now spread out.
- DoorSign was 30 to 61 ms. It is now 2 ms.
- Glow is correct both ways. The day Neon count difference is cats' own always-Neon details, not night parts.

Server half: handed to Gameplay-Engineer Nov 18 00:06 UTC.
- Dusk: CatService.nightFalls destroying strays takes 52 to 79 ms.
- Sunrise: RescueService.sunrise spawnStuck Clone takes 39 to 51 ms, plus placeWave at 36 ms.

**How to apply:** if lag at the change is reported again, look first at the server half or other Phase listeners. Do not re-slice the client.
