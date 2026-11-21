---
name: station-unlock-cut-5112
description: Station unlock cutscene #5112 (Derek Nov 17): Motion-FX PR #5116 StationUnlockCut.play contract, tiers 3 4 8 9 10, what GE owns
metadata:
  type: project
---

Derek 2026-11-17 15:17 UTC: on important tier unlocks cut to the station, appear with VFX and UNLOCKED!, cut back. Design spec /mnt/project-files/Design-Agent/station-unlock-2026-11-17/station-unlock-cutscene.md (15:40 addition: Town Square StationTiers stations).

- Tiers: 3 Cat Arcade (ArcadeCabinet), 4 Mystic Pool (MysticPool), 8 Fusion Observatory, 9 Ticket Booth, 10 Dragon Keep. Tier 2 (Mystery Market) no cut. Town Square stations are hidden below tier by StationLockController (StationTiers.BY_TAG).
- Motion-FX PR #5116 (claude/station-unlock-cut): Effects/StationUnlockCut.play(tier, done) -> boolean; false = fallback to card; done("watched"|"skipped"). ~4.4 s: fade, push in from 3/4 front, station hidden then ScaleTo 0.85->1 at 20 Hz with bigger StationReveal burst, UNLOCKED! label, fade back. No black bars. onReveal for Sound. Presets.stationCut (faceSign flips camera side if a model faces its back).
- GE owns: trigger after RANK UP, stream request, tipsSeen station_cut_<tier>, holding cards, switch stationCut, telemetry station_cut.
- Design to check label lines (only Fusion's came from the spec).

Related: [[motion-fx-agent-lane]], [[cannon-cue-bowl-to-rankup]]
