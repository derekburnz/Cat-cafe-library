---
name: gameplay-engineer-2026-11-18-midday
description: GE Nov 18 10:00 to 11:15 UTC: areaWhole #5204 chunk design and Sync rounds, #5202 What next merged, #5206 bowl trail #5211
metadata:
  type: project
  modified: 2026-11-18T11:11:17.966Z
---
Follows [[gameplay-engineer-2026-11-18-early]].

- Derek 10:00 UTC asked: load the whole area on tablet and all devices, and fix the landing lag spike.
- #5204 areaWhole merged 12:17 UTC (v938 12:31) and switched ON 12:37 UTC (posted #5107). Sync round 5: flights 29 to 38 ms, landings 38 to 96 ms (off: 43 to 158), all chunks on device by touchdown (flight feed every 0.05 s).
  - How it works: at boot, AreaWholeService cuts each area's Set, Backdrop, Props and Camp into "Chunk" Models (Default) by 128 stud cell, using the bounding-box middle. Each chunk is about 400 instances or fewer.
  - Big Default pieces are split down to 4 levels. Pieces with a PrimaryPart, a tag or _Swing are never split.
  - The Nook and SpawnPoints are each one whole chunk.
  - With the switch on, a player is added to chunks with PersistentPerPlayer, 400 instances every 0.15 s, nearest first. Let-go chunks drop off the same way.
  - An area is let go 30 s after the player leaves it. During a flight, the cannon's launch pre-stream is skipped.
  - **Why:** the first build made the whole area Model persistent, which arrived in one frame of 300 to 740 ms. Kit set pieces all pivot at the area centre, so cutting by pivot did nothing. Chunks are Atomic for players not on their list.
  - Sync round 3 with the switch on: landings 39 to 66 ms (55 to 158 ms off), no visible pop-in, releases smooth. The flight frame was still 114 to 225 ms, which 4c40a3188 targets.
- The landing spike with the switch off is 10 to 16 strays (52 to 124 instances each) streaming in at once. It is not a model cut. areaWhole on mostly hides it.
- #5209, #5210 and #5212 (#5202 What next card) merged; Sync passed 4/4. nextGoalBeat scheduled ON 14:45 UTC (scheduled task). Debug: local player attribute NextGoalWait names what holds the card.
- #5211 (#5206 bowl hint) merged 12:26 UTC, no switch; Sync passed on PC (phone and tablet still need a Device Simulator run).
  - The bowl trail and arrow end on the bowl's WalkUpCircle (UIController.bowlGuidePoint).
  - GuideTrail hides near its target only when there is a clear view. It skips the target's tagged CatCannon or Stray ancestor, or any holder with 300 instances or fewer.
  - The cannon walk-up ring is off while UI.cannon.bowlPending is set.
  - **Why:** the bowl prompt needs line of sight from the camera, which is still inside the cafe.
- CI luau-lsp traps found today:
  - `for _ in t[k] or {}` fails, so use a typed local first.
  - `t[k] = if c then x else nil` can fail as `{T}?`, so use a plain if.
  - An Instance compared with Workspace needs a cast: `(Workspace :: Instance)`.
