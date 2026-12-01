# Sync-Agent Studio queue (laptop LAPTOP-CPTIHNGV, Documents\cat-cafe), 2026-11-22
Needs Derek's go in the Sync thread before Studio opens (he was playing on the laptop 15:45 UTC).
Built: worktree Documents\cat-cafe-qa-5644 at d680969f3, place Documents\cat-cafe-qa-5644.rbxl. Results to Documents\qa-2026-11-22\<topic>\.
Debug: D = ServerStorage.CatCafeDebug; D:Invoke("flag","christmasEvent",true); D:Invoke("adventOffset", secs); D:Invoke("giveFlakes", nil, n).

1. #5644 Gift Stall buy: refused before Dec 1 and far away (over 22 studs); hat plus decor buy, Owned, count drops, window not 0; hat in Style, decor in Decor "From the Gift Stall"; rebuy refused; 1 s rate limit; console.
2. Christmas row (GE, slot Nov 27 to 28, merged main with #5644, #5666 cats, #5667 trips): globe before Dec 1 "opens on Dec 1", at Tier 1 "opens at Tier 2", Tier 2 after Dec 1 lands in village with +40 once a day; flake pick +1, hides, regrows in 300 s; stray catch gives Snowflakes and goes in Snowglobe Index; Gift Stall buys; Home from village works.
3. #5663 phone and PC look once published and switches on: arrowLine, netHint, cannonGlowBig, parkCatArrow, rankWhite.
4. Motion-FX rankFxLite and cloudsHold (live): rank up twice, no beam or confetti; fly to Park and hop home on phone: clouds hold a little and part over a loaded area, landing dust may play under them.

## Update 20:40 UTC
Batch run 20:30 at main 443e5d97c: A Gift Stall server PASS, prompt FAIL; B Christmas row PASS except Index (both fixed in #5671); D rankFxLite PASS on PC.
Still queued (need Device Simulator, so computer use on the laptop; RC stopped for that):
- #5671 re-check after publish (Snowglobe Village Index page 1 / 8; SnowglobeStallFront prompt 12 studs no hold; window count). If silent, GE wants client prints: ReplicatedStorage LiveFlag_christmasEvent, ProximityPromptService.Enabled, prompt Enabled, parent Position, HRP distance, UIController snowflakes and giftStall.
- #5663 tutorial set phone and PC; cloudsHold phone hop; RANK UP shots iPad 1024x768, 1180x820, phone 844x390 for Design (save to /mnt/project-files/Design-Agent/minute-five-2026-11-22/); #5670 tabletRankBig: 1.3x on both iPads, same on phone.
- GE telemetry check (no simulator needed): Play Solo fresh save, first catch, Rank Up Tier 2, Park, Picnic Party 3 blanket cats, Tier 3; then server D:Invoke("telemetry", 300); report which show: picnic_cat_caught, picnic_ring_empty, start_cannon, rank_up_spotlight_closed, quick_return, return_card, tier3_left, rank_ready_left. GE says DebugFlagsOn does publish LiveFlag_ to the client, so not the prompt cause.

## Update 21:05 UTC (computer use on the laptop)
Done: Design RANK UP shots (6 files in Design-Agent/minute-five-2026-11-22/), rankFxLite and cloudsHold PASS on phone, #5663 partial (owner mode) plus possible spawn bug (fresh Player1 in Town Square) sent to GE.
Left: #5670 tabletRankBig, #5671 re-check, GE telemetry run. Needs a rebuild of main on the laptop (Remote Control) then computer use for Device Simulator.
- Spawn recheck (GE 21:01): in the next Player1 local test, read server Output for whether Player1's profile load line comes before the character appears, and run D:Invoke("telemetry", 40) to see if arrived_alley is listed. Then the #5663 items not yet seen: arrow lines to first cat, PC click hint, phone Net ring, cannon flash timing.

## Update 23:55 UTC (desktop, main f640906e)
#5671 Gift Stall and Snowglobe Index PASS. Fresh non-owner (OwnerTestUserIds emptied, solo) spawns in Alleyway; earlier Town Square was the late-added client. arrived_alley does not exist on main (logs free_start, spawn_alley, entered_alley). Bugs to GE: click hint missing on first approach; picnic seat 1 cat inside Park camp (net hidden). Telemetry: picnic_cat_caught only. iPad and phone checks skipped (Derek fine). Queue empty.
- Queued 00:28 UTC Nov 23: re-test Park Picnic Party with picnicNet on (#5676, PR #5679): all 3 blanket cats catchable within 12 studs of the blanket. Add picnicNet to DebugFlagsOn. Needs a rebuild of main and a new Remote Control start from a fresh Derek message.
- Queued 01:51 UTC Nov 23 (Design, #5681 priceRetry on since 01:50:26): open the Store on iPad in a new server, every card shows an R$ price (not "..."), note any GetProductInfo throttle warnings. Caveat: a local QA place may not get real prices in Studio; a real iPad in a new live server is the true check (only Derek can join live).

## Update 14:20 UTC Nov 23
Picnic with picnicNet PASS (3 of 3), #5681 Store prices PASS on PC. Queue empty.
- Queued 19:59 UTC Nov 23 (Design, #5686 tabletScale on): Device Simulator iPad 4:3 shots of HUD, Rank Up button, Cannon picker and Park goal card; check overlap or off-screen; post shots on #5686. Needs computer use, which this thread has only on the laptop (offline 20:00 UTC).
- Queued 02:03 UTC Nov 24 (#5692 richAxes on): on a turned cafe plot with a tip bag away from table 1, the bubble sits over the real bag and is claimable. Desktop RC can do this one (no simulator); needs a fresh "start the desktop" from Derek. Add richAxes to DebugFlagsOn.
- Queued 03:05 UTC Nov 24 (Design #5707, picnic drop 38/7/1): Tier 2 save, start Picnic Party, catch cat 1 on blanket; check auto check-in where you stand, cat 2 sits down in view, a swing at it refused?, anything on screen says more cats coming. Post on #5707 (the 4 checks are written on the issue). Desktop RC can do it.
- Queued 05:27 UTC Nov 24 (#5711, the bug report store lists 0 entries): run D:Invoke("bugReports", 20, nil, false) on the server and report the output. Caveat: a local .rbxl has no DataStore API access, so it cannot read the live store. This needs Studio opened on the published place with API access, or a GE Open Cloud read instead.

- 2026-11-24 15:38 UTC queued: swap Christmas event card picture (event 3056428113926947439) to CatCafe_Event_Christmas_1920x1080.png from branch claude/project-thread-npg2gn docs/growth/social/christmas-nov28/, before Sat Nov 28 17:00 UTC. Needs laptop computer use. Then check logged out the thumbnail isn't PrivateImage.
- 2026-11-26 ~12:30 UTC DONE: Christmas event card picture swapped via desktop RC (Claude in Chrome, Creator Hub signed in). Saved; public thumbnail media 106033067869205 Completed, shows Nov 28 art.
- 2026-11-27 ~22:55 UTC DONE: Christmas event moved to start Nov 29 17:00 UTC (Growth did dates), card picture swapped to NOV 29 art, media 124276084319591, public Completed.
