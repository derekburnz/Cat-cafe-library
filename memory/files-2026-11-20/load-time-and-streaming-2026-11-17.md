---
name: load-time-and-streaming-2026-11-17
description: Effects start-up and streaming burst numbers from Sync's PC reads (Nov 16 to 17), what shipped, and the fxOneAdded switch status
metadata:
  type: project
  modified: 2026-11-17T01:10:27.972Z
---

These are Sync's PC Studio reads with a fresh save and the touch layout. A phone is several times slower.

**Start-up:**
- Streaming off: 140k Workspace instances at Effects.start; 1.27 s of start() work.
- Streaming on: 4.3k instances; 0.28 s of start() work.
- One GetDescendants walk takes 17 ms.
- #4988 (live) trimmed DoorSign from 236 to 39 ms and ShopCats from 60 to 38 ms. Splash, Rally and Ambient were within the noise.

**Park cannon flight:**
- The place streams now (StreamingEnabled true).
- Each Park flight has two frames of 110 to 190 ms in which 4,000 to 5,000 instances stream in: at 0.3 s (the server's RequestStreamAroundAsync answered) and at 2.5 s (the client min radius around the pad).
- Effects handlers are only 18 to 27 ms of that. The rest is the engine plus other scripts' listeners.
- Gameplay-Engineer is moving the stream request to the moment the destination is picked.
- #5004 (live) cut DoorSign's share by 25 to 40%.

**fxOneAdded** (LiveFlags OFF_BY_DEFAULT, #5001 live; #5022 armed 02:01 UTC Nov 17): Effects' DescendantAdded handlers share one connection, and since #5022 they drain a queue at most 1.5 ms a frame (a 4 to 5k burst takes about 0.3 s). #5001 alone showed no clear win on PC. Sync was asked for an on vs off Park flight read with #5022 plus an eye check that nothing arrives visibly late (bunting, water glints, door signs, area glows). Sync's read 02:35 UTC Nov 17 (PC, 3 flights each way): worst landing frame 104.6 ms off vs 47.4 ms on, launch 103.3 vs 52.8, Effects burst share 13 to 17 ms vs capped 1.1 ms, drains in 0.2 s, 0 errors. Data eye check passed (Sync 09:27 UTC). fxOneAdded turned ON 09:30 UTC Nov 17 (flags run 44056110671) on the coordinator's ask; Sync live data check 09:38 UTC PASS (bunting animates the same on and off, 0 errors; no water-glint emitters in Town or Park to compare). It stays on. Keep parkRingEarly a full UTC day apart (Thu) since both touch the Park steps (Design).

**Admin events with streaming on** (Sync, 01:44 UTC Nov 17, main d25f742a0): money, fountain, crates and wheel PASS, 0 errors. Cat Storm: storm strays that stream in late correctly show no fall; #5021 (armed) makes the fall need SpawnedAt within 8 s. A close-drop retest (clone a storm stray near you with SpawnedAt = os.time()) was sent to Sync. A Tier 10 dev save counts as new for the first 5 minutes, so the admin banner hides then (#4953/#4965).

**10 s load split (Nov 17 11:10 UTC)**: Nov 16 client_boot field 3 is "UI build/save wait": UI build under 2 s for most, save wait 2-10 s is the big part (client_load avg phone 19.6 s, pc 11.5 s, pulled up by a phone tail). Motion-FX owns client start-up (#5068, LoadGate PR #5069, fxAfterLoad switch + IntroController done() hook PR #5071 by GE). GE owns the server save wait: PR #5070 runs PassService's ~23 pass lookups 8 at once during StartSessionAsync (shared/Parallel). Sync Studio: join to "[CafeService] loaded" median 8.1 s before, 3.4 s after (Tier 10, no passes owned; owned-true path untested, same code per id). Read Nov 18 client_boot buckets after it is live; tell Derek one line when live.

**Why:** Derek is worried about players leaving while loading, and about phone lag.
**How to apply:** go after per-instance work in the handlers and the streaming bursts, not the walks themselves. See [[instance-streaming-plan]] and [[ci-and-actions-traps]].
