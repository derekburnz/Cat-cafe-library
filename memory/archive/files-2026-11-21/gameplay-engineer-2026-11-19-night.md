---
name: gameplay-engineer-2026-11-19-night
description: GE Nov 19 00:00-01:51 UTC, all merged and switches on:: new switch PRs (bowlTicks fix, perfectFlagged, areasKept, cannonAnywhere, walkUpRetry, bangFixedText, crateUnstick, catchCurve) and the no-pause place setting
metadata:
  type: project
  modified: 2026-11-19T00:31:41.378Z
---
Nov 19 00:00 to 00:35 UTC, Gameplay-Engineer built these from Derek's issues. Each switch goes on the hour its PR publishes (Derek, 00:25: no restart; changes reaching only new servers is fine).
- #5378 bowl ticks (#5377): BaitService.autoBowl now runs for an owner with bowlTicks on, even though the autoBowl offer switch is off. The pop-ups tick makes the arrival card a toast. No new switch.
- #5380 perfectFlagged (#5379): the scripted-press flag (over 95% Perfect across 50 rings) no longer blocks the Perfect +50% mark.
- #5383 areasKept (#5381): with areaWhole on, every unlocked area stays on the device. Sync must read phone memory the hour it goes on, using a high-tier account.
- #5384 cannonAnywhere (#5382): the server skips the cannon range check.
- #5388 (#5387): StreamingIntegrityMode is Disabled in default.project.json, so there is no "Gameplay paused" on flights. It can't have a switch (place setting). Watch for falls on landing.
- #5389 walkUpRetry (#5386): the cannon or station menu opens after a claim or carry without stepping out of the ring.
- #5391 bangFixedText (#5390): the "!" bubbles size their text by hand. TextScaled drew blank in studs-sized billboards.
- #5395 crateUnstick (#5394): crate "..." waits 3 s and clears when the Market opens.
- #5397 catchCurve (#5392, Design spec catch-curve-2026-11-19): one difficulty curve by net, area tier and coat, plus a bigger net Perfect.
- #5372 strayMeets: I merged main in to fix a conflict with #5355.
Outcome (01:51 UTC): every PR above plus #5401 (Studio-only RecordMode bowl walk-in for Sync) merged and published in main 61e1072f4. Switches on: cannonAnywhere, strayMeets, crateUnstick, perfectFlagged, catchCurve, walkUpRetry, bangFixedText, areasKept. Sync has queued the areasKept memory read, a far phone flight and a "!" bubble look.
Then Sync measured areasKept at about 4x the parts (88k against 21k) and +300 MB, so #5405 areasKeptBig (on 02:52, published 03:07 UTC) keeps every area only on PC or console (Telemetry.device); phones and tablets keep one area. #5404: RecordMode walk-in picks a clear side by raycast and hides WorldMarkers.
#5408 areasKeptRecent (on 04:02, published 04:03 UTC): phones and tablets keep their 2 most recent areas (AreaWhole.KEPT_RECENT). Sync: +5k to 11k parts, +50 to 65 MB, swaps not grows; landing spike gain unproven without a real phone.
Conflict tip: switch PRs that all add LiveFlags lines after the same key conflict in a chain. Put each PR's KEYS, OFF_BY_DEFAULT and spec lines after a different anchor key.
Related: [[switches-on-asap-2026-11-18]], [[gameplay-engineer-2026-11-18-evening]].
