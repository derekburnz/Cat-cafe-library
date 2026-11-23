---
name: gameplay-engineer-2026-11-18-night
description: GE Nov 17 to 18 night: open switch PRs (tradeSpot, parkRankPoint, nightSpread, parkFirstEasy), wall fix #5167, badges done, likeAskEarly on
metadata:
  type: project
  modified: 2026-11-18T00:21:00.541Z
---

State at 00:20 UTC Nov 18 (all passed Review-QA, armed, waiting CI):
- #5167 invisible wall at area gates (Closes #5166): streamed-back gate Bars stayed solid; warned restart after it publishes (Derek's standing rule covers restarts).
- Count chain (01:50 UTC): main at 53 after nightSlice (#5168). spinCat #5185 set to 54 with Wheel9 swap in SpinService (re-pass asked). All other open switch PRs (#5175, #5179, #5183, #5184, #5188, #5189, #5191) conflict on LiveFlags.spec; bump one at a time after each merge (keep both keys, count = main+1).
- Off switches waiting: tradeSpot (#5159), parkRankPoint (#5175, #5163), nightSpread (#5179, #5164 server half), parkFirstEasy (#5183, #5182). Each takes the LiveFlags.spec count; bump in merge order (main is 51 after likeAskEarly).
- #5177 Christmas gets the update ask and poster; Harvest entry removed from Config.UpdateEvents (#5174).
- #5180 new badge ids (Summit 946556433244703, Funfair 544644545466611, Royal 2486851953650943, Secret Finder 2624195981736362, Cat Master 3407092942179958). Six old badges disabled on Roblox; Growth reordered in Creator Hub.
- likeAskEarly ON 00:08 UTC Nov 18.
- Growth device split: phones lose 32% at park_catch_started to park_catch (PC 7%), 19% between tier_2 and park ring.
- Sync note: TradeService Guard.int(rawUserId, 1, ...) blocks Studio test players (negative ids); QuietStart blocks trade requests first 15 min.
- Trap: local cloudcheck analyze.mjs did NOT flag an unknown global `Shared` in client UI init.luau (CI luau-lsp did). In UI init use ReplicatedStorage:WaitForChild("Shared") unless a local Shared is in scope.
- 00:43 UTC restart done (wall fix live), CCU 6 before and after. tradeSpot merged (main count 52).
- netTiers #5184 and spinCat #5185 (count 53) open. spinCat: Catalog.spinWheel stays 8; Spin.setCat/Spin.wheel add slice 9; cat added with method "bait" (no save change); world wheel art 8 wedges, Model-Agent asked for 9-wedge variant before switch on.
- spinCat #5185 passed Review-QA, armed. Model-Agent made CatCafe_Street_SpinWheel_Wheel9 (PR #5187, SliceSpans 48x6,24x3): GE to swap it in for the station's _Wheel (PivotTo) while spinCat is on, after both merge.
- catFollower #5172: claim #5186. Part 1 PR #5188 (shared/Follower, FollowerService, save field follower no bump, coat x1.25/x1.5 per Derek, Money paid in settle like pal bonus, Pace case ok). Next: part 2 client walk (Player attrs FollowerUid/FollowerCat/FollowerVariant), part 3 Cats menu slot with coat chip and best-first sort. Related: [[badge-cleanup-5160]], [[gameplay-engineer-2026-11-17-pm]].
- Nov 18 night (03:40 UTC): merged #5185 spinCat (ON 02:42), #5179 nightSpread (ON 03:10), #5184 netTiers (ON 03:37), follower #5188/#5189/#5191 (publish 98009a9d 03:34; catFollower ON waits for Sync's restart). Main LiveFlags count 57. #5175 at 58 and #5183 at 59 stacked, re-passed. #5192 Boost sort passed. Claim #5186 closed. Trap: CI luau-lsp flags `if x then "a" else "b"` widening to string for literal-union types; local analyze misses it, so annotate locals with the union type. Stacking trick: merge the next PR branch into the following one so they land without another count conflict.
- 04:21 UTC Nov 18: catFollower ON 03:51 (Sync restart onto v922 98009a9d). #5175/#5183 merged, v924 04:10; parkRankPoint ON 04:17, parkFirstEasy ON 04:18, tradeSpot ON 04:21. #5192 Boost sort merged; #5193 What's New (c19 follower credit) armed. Only harvestHollow (Nov 25 reminder set), backdropsNear, harvestPieLow, catchFirst, nightCatch, rally off. Deleted stale Nov 23 park trail flip (already on).
