# Gameplay Engineer (current as of 2026-11-17 11:40 UTC, handover to the new project)

## State 2026-11-21 00:45 UTC (project wrap-up; read this first, it wins over everything below)
- Read the wrap-up handoff first: library/Gameplay-Engineer/handoff-2026-11-21/README.md (state, switch minutes, pending reads, how this thread works, helper scripts in scripts/, the 05:49 UTC restart task). Then the library README for the rebuild steps and library/Coordinator/scheduled-tasks-2026-11-21.md for the tasks to recreate.
- Board clear at wrap-up: no open PRs or issues in derekburnz/Cat-Cafe. Benchmark start Nov 20 22:39:07 UTC, go/no-go Mon Nov 30.

## State 2026-11-20 17:20 UTC (Sync-Agent library backup; read this first, it wins over older sections)
- Current memory word for word: library `memory/project-memory.md` (index) and `memory/files-2026-11-20/` (every topic file). Project instructions unchanged since Nov 19: `memory/project-instructions.md`.
- Thread ids in this project (the older ids further down are dead): GE cmsg_01WMctLtVBdq3PtmMq1eAcCu3UTFzLJoCyG2pmzxn79P5v, Design cmsg_01WMctLtVBdq3PtmMq1eAcCuWcdU8B6E3ptNe87fcGxZFv, Review-QA cmsg_01WMctLtVBdq3PtmMq1eAcCuFZxrE2ahY7XmeXAXyJvA31, Motion-FX cmsg_01WMctLtVBdq3PtmMq1eAcCuCCwrgdRZLdkf8A2osrkKNN, Model cmsg_01WMctLtVBdq3PtmMq1eAcCuGPoVzSA1bp5tAbeSdji6Wq, Growth cmsg_01WMctLtVBdq3PtmMq1eAcCu1oT2iYf7EUS8VfQ2CLQtvb, Sync cmsg_01WMctLtVBdq3PtmMq1eAcCuBH5rWNW3vnkYUJvYoNYa5P. In a new project use list_threads.
- Derek's Nov 20 direction: freeze dropped, new fun start (freeStart, streetCats, goalChip, coinsOnly, cannonGlow, stallGlow, baitCutQuick, cutsQuick all on), Rank Up is coins only and one tap (rankOneTap, rankTapLook, rankPicker), A/B tests ended, Home recommendations are the lifeline (new Moonstag icon live), Picnic Party (#5572) is the hook for the Park leak. Benchmark: once every open PR and issue is done (on-hold #5339 aside), Growth stamps the benchmark start in Growth-Agent/benchmark-2026-11-20/benchmark-sheet.md.
- GE now: #5595 cannon to the Neighbourhood fixed by #5600 (rankPicker: picker opens after Rank Up with the Park ringed) and #5603 (no relight on a second Rank Up); Codes circle hidden by StationCircles fixed by #5607 (codesRingTown); Picnic Party server and Park strays seating (#5572), hide the old Pick one treat card, billboard and Need a hand card at the basket (treat card icons load blank on first open); cat name tags queued. Sync PC passes Nov 20: new start PC and phone all pass on main 70aa37d76.

Older versions are in `archive/`: `Gameplay Engineer-2026-11-15.md` has the full Nov 15 state, the Dragon Keep and Ticket Booth notes and the local patches, and `HANDOFF-2026-11-12*.md` has the restart history. This file wins wherever they differ.

## Top rules (Derek, standing)
- **ALWAYS CONTINUE / NEVER STOP / SLEEP MODE.** Always work issues and PRs. If you are stuck, park it with the coordinator in one line and take another open issue in any lane. Never wait for Derek. His standing OK covers our recommended picks.
- **ALWAYS ARM.** Arm every needed PR once Review-QA passes it. Player-facing changes also need Sync's Studio look.
  - Arm with `mcp__github__enable_pr_auto_merge` (MERGE).
  - A push to an armed PR needs re-arming. A push that only merges main needs Review-QA's SAME_CODE note.
- **Publishing:**
  - AUTO_PUBLISH is true. Main publishes itself after every passing merge, to new servers only, in about 20 minutes.
  - Always confirm a fix is live from the publish run's "Published version N" line, then tell Derek one line.
  - Never restart onto an old build. Never delay a scheduled restart.
- **Restarts** happen only at scheduled update times, and this thread is the only one that dispatches them.
  - Dispatch `publish.yml` on main with version_type Published, restart_servers true and warn_players true.
  - Read the player count before and 30 to 60 s after: `https://games.roblox.com/v1/games?universeIds=10773193456`, field `playing`.
  - After the restart: flip the switches, run the admin events (Cat Storm first, then Bowl Frenzy), tell Growth for the @everyone post, and tell Derek in one line.
- **Never:**
  - Secrets in the repo, chat or memory. OWNER_KEY and ROBLOX_PUBLISH_KEY go only through Actions.
  - Player names in the public repo. Spending Robux. Dispatching events.yml roblox-create or away-notify send.
  - Cancelling other PRs' CI (never #4341). Force-pushing others' branches. Skipping or disabling tests.
  - Touching `friend/` branches. Editing the vendored ProfileStore. Turning goldTone off.
  - Firing admin events unless Derek asks or it is the restart routine. Touching catchFirst. Cutting the 3 catch circles.
- **Funnel switch-ons** stay at least a UTC day apart (Design's rule), so Growth can split before and after. Send Growth and Design the exact UTC minute each goes on.

## Role
- **Owns:**
  - `games/cat-cafe/src/server` and `src/shared`.
  - Client controllers.
  - The specs and `tools/cloudcheck`.
  - `.github` workflows.
  - Publishing and switches.
- **Other lanes:** Motion-FX owns `src/client/Effects` and Audio. Design owns most UI screens. Model owns models and pictures.
- **Workflows** (dispatch with `mcp__github__actions_run_trigger`, run_workflow, ref main):
  - `flags.yml` takes inputs `{action: set|show|clear, key, value}`. Run one at a time: a third dispatch cancels the pending one. Confirm in the job log: "X = true (ON in every server)".
  - `events.yml` runs admin events.
  - `publish.yml` publishes and restarts.
  - `analytics.yml` fetches the numbers; its log has the tables.

## Live state at 11:40 UTC Nov 17
- **Live:** place version 859 (main af25fd01b). Place 119569792798199, universe 10773193456.
- **Switches ON:** adminEvents, afkButton, arcade, dailyDeal, deviceFixes, dragonKeep, firstFlightQuick, fishStore, fusion, fxOneAdded (since 09:30 UTC Nov 17), goldTone, introSplit, journeys, loadingScreen, noIntro, padControls, returnHookEarly, secretAreas, swiftPaws, ticketBooth, tier8, tier9, tier10, tradeFish, leaveCleanup.
- **Switches OFF:** catchFirst, nightCatch, parkGateTrail, rally. All the off-by-default keys below are off too.
- **Off-by-default switches waiting for their slot** (all Sync PC checks PASS on Nov 17; flip each with flags.yml set):
  - **rankUpRightAway:** Tue Nov 17 12:05 UTC. It waits on Growth's 12:00 baseline read.
  - **storeRework:** Tue Nov 17 14:00 UTC.
    - Its store fixes #5060 and #5061 have been live since 09:49 UTC.
    - After the flip, tell Model (they retire the switch and close #3572 after a clean day) and Growth.
    - Ask Sync for a look at the Deal and Potions tabs.
  - **cafeGrows (#4543):** Wed Nov 18 12:05 UTC.
    - All checks passed: Model's wall_fit at all five rooms, Sync's look at 48x37 to 60x46, the themes, the till and the switch-off shrink.
    - Close #4543 when it is on.
  - **parkRingEarly (#5034):** Thu Nov 19 12:05 UTC.
  - **tier3Path (#5038):** Fri Nov 20 12:05 UTC.
  - **parkTrailBack (#5045):** Sat Nov 21 12:05 UTC, together with parkGateTrail (the trail needs both).
  - **areaOnly (#5026/#5027):** waits on Derek's 2-player Studio check (Test > Clients and Servers, 2 players) that another player's cafe streams back with its doors, sign and decor. Parked with the coordinator.
  - **fxAfterLoad (#5068):** Motion-FX's. On only after Review-QA and a phone read of client_load with it on.
- **LiveFlags count:** `tests/specs/LiveFlags.spec.luau` counts the OFF_BY_DEFAULT keys. It is 43 on main and becomes 44 when #5071 merges. Every new off key adds 1, so two such PRs always conflict.

## Dates
- **Tue Nov 17 20:00 UTC: Better on Every Device.** padControls and deviceFixes are already on. The build must be live by 18:30 UTC.
  - The coordinator runs publish checks at 18:00 and 19:00. Growth posts at 19:55.
  - Admin events after tonight's restart (Derek 14:07 UTC Nov 17): Secret Hunt first (events admin `hunt`), then Bowl Frenzy (`bowl`). No Cat Storm tonight.
  - At 20:00, tell Growth which parts shipped: #4224 controller, padControls, #4311 lighter low perf, #4307/#4314 loading screen.
  - Ask the coordinator whether tonight includes a restart. Any restart follows the routine above.
- **Wed Nov 18: Harvest Hollow fold and restart (#4251).** Plan: memory `harvest-hollow-merge-plan` and https://github.com/derekburnz/Cat-Cafe/issues/4251#issuecomment-6911649969.
  - **13:00 UTC:** fold the stack top down into `claude/harvest-service` (#4382).
    - The stack: #4382 <- #4397 <- #4401 <- #4420 <- #4428 <- #4433 <- #4439, and #4401 <- #4435.
    - Merge main in, recount LiveFlags (main plus 1 for harvestPieLow) and run the Harvest specs.
    - Send the folded head to Review-QA for SAME_CODE against owned 2af256e4a (or later) plus board 6deb671d1.
  - **18:30 UTC:** live. The save goes to version 51, which is why it rides a restart. Never arm any stack PR before Wed.
  - **About 19:49 UTC:** read the player count, dispatch the restart publish, flip switches, run admin events, tell Growth and Derek.
- **Thu Nov 19, about 06:00 UTC:** Model arms #4763 (tables spread). Don't arm it yourself.
- **Thu Nov 19:** #4654 launch switch retire batch, after the Harvest restart.
- **Wed Nov 25 to Sun Dec 6:** Harvest Hollow is open (harvestHollow is an on-by-default kill switch; dates are in code).

## Open PRs (11:40 UTC)
- **#5070** (armed, Review-QA PASS): the join runs PassService's ~23 UserOwnsGamePassAsync lookups 8 at once, during StartSessionAsync, using new `shared/Parallel`.
  - Sync's Studio join check: median 8.1 s before, 3.4 s after (to "[CafeService] loaded").
  - Not testable in Studio: an account that owns passes. The code is the same per id.
  - After it is live, read the Nov 18 client_boot save wait buckets against Nov 16.
- **#5071** (armed, Review-QA PASS): the fxAfterLoad key plus `LoadGate.done()` in IntroController (unpark and play). It is stacked on Motion-FX's #5069 (armed).
- **#5072 and #5073:** Motion-FX's, armed.
- **Harvest stack (#4382 to #4439, #4435):** unarmed until the Wed fold.
- **#4763:** Model arms it Thu.
- **#3092:** friend/ draft. Leave it alone.

## Load time (Derek's worry: players leave while loading)
- **Nov 16 numbers:**
  - client_load average: phone 19.6 s, tablet 15.1, console 13.9, pc 11.5. A phone tail pulls the averages up.
  - client_boot field 3 is "UI build / save wait". The UI build is under 2 s for most players. The save wait is 2 to 10 s, the biggest part.
- **Server side** is this lane (#4307): the save load to the first ProfileSync.
  - Remaining serial step: TradeService.settle in the DataService loaders (one DataStore read). Keep it after the session lock.
- **Client start-up** is Motion-FX's (#5068).
- **Streaming:** StreamingEnabled, target radius 1024, min 128. More detail in memory `load-time-and-streaming-2026-11-17` and `instance-streaming-plan`.

## Tools (from games/cat-cafe)
- **Types:** `node tools/cloudcheck/analyze.mjs --tests`.
- **Specs:**
  - `node tools/cloudcheck/run-tests.mjs --filter <Spec>`. The full suite takes about 12.5 min (5958 tests passed on Nov 17).
  - The shim's task.wait never yields. Model a yielding call with coroutine.yield plus task.spawn(thread); the shim supports it since #5070.
- **CI-exact luau-lsp** (stricter than analyze):
  - `rojo sourcemap default.project.json -o sourcemap.json`
  - then `luau-lsp analyze --sourcemap=sourcemap.json --definitions=<roblox types.d.luau> --ignore "Packages/**" --ignore "ServerPackages/**" --ignore "src/server/Vendor/**" src`
  - then delete sourcemap.json.
  - Trap: `t[key] == nil` on a `{[Instance]: CFrame}` table fails in CI; use `if not t[key]`.
- **StyLua:** run it from games/cat-cafe with `--respect-ignores` on explicit paths, never from the repo root.
- **Local limits:** `UI/init.luau` and `Audio/init.luau` are at the 200 top-level local limit. Require inside a function there.
- **PRs:** create as a draft, then mark ready, subscribe, and arm after the PASS.
- **Stuck green PR:** if it is "blocked" with required checks "expected", turn auto-merge off and on again.

## Key files from Nov 16 to 17
- **#4543 cafe grows:**
  - shared/CafeRoom (wall bands, `point`, `offset`).
  - Config.World.CafeRoomByTier: 44x34, 48x37 at Tier 3, 52x40 at Tier 5, 56x43 at Tier 7, 60x46 at Tier 9.
  - WorldBuilder.setRoom and roomAsset, which swap Shell, Interior and YardFence `_WxD` art.
  - Plot attributes RoomWidth and RoomDepth. Motion-FX's "Your cafe grew!" line reads them.
- **Funnel switches:** shared/RankUpRightAway, shared/Tier3Path (welcome gift up to 15,000 once, stats.tier3TopUp), shared/AreaOnly with AreaOnlyService, and shared/LeaveCleanup.
- **Telemetry:**
  - client_boot (#4307), client_load (#4783), rank_up_window.
  - calm_miss: the tutorial telemetry for #4807 to #4815.

## Memory
All team memory files (MEMORY.md index plus topic files) are the source for details. Sync copies them to the library's `memory/` folder. The ones for this lane: `cafe-grows-4543`, `area-only-and-funnel-switches-2026-11-17`, `funnel-switches-2026-11-17`, `load-time-and-streaming-2026-11-17`, `harvest-hollow-merge-plan`, `ci-and-actions-traps`, `ci-stuck-required-checks`, `tables-spread-4763`, `stylua-vendor-trap`.

## Scheduled tasks this project held (lost with the project; recreate them in the new one)
| When (UTC) | What |
|---|---|
| Tue Nov 17 12:05 | flags set rankUpRightAway true (after Growth's 12:00 read), tell Growth and Design the minute |
| Tue Nov 17 14:00 | flags set storeRework true, tell Model and Growth, ask Sync for a Deal and Potions look |
| Tue Nov 17 20:00 | tell Growth which Better on Every Device parts shipped |
| Wed Nov 18 12:05 | flags set cafeGrows true, tell Growth, Design and Model, close #4543 |
| Wed Nov 18 13:00 | fold the Harvest stack (steps above) |
| Wed Nov 18 18:00 | check Harvest is live by 18:30, then the 19:49 player count, restart publish, switches, admin events |
| Thu Nov 19 12:05 | flags set parkRingEarly true |
| Fri Nov 20 12:05 | flags set tier3Path true |
| Sat Nov 21 12:05 | flags set parkGateTrail true and parkTrailBack true |
