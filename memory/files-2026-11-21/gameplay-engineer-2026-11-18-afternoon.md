---
name: gameplay-engineer-2026-11-18-afternoon
description: GE Nov 18 13:00 to 13:30 UTC: priority fixes (trade dim #5217, stuck catch dim and Net flash #5220), sign #5226, Town Square whole #5229, follower report #5223
metadata:
  type: project
  modified: 2026-11-18T13:26:43.723Z
---
Follows [[gameplay-engineer-2026-11-18-midday]].

- 13:04 UTC parkRankPoint OFF and 13:05 UTC tradeSpot OFF, both flipped as an emergency after Derek's reports.
  - nextGoalBeat moved to 15:10 UTC (scheduled task) to keep the 2 h gap.
- #5216 issue / #5217 PR: tradeSpot key removed (LiveFlags count 59). The trade unlock now only pops the tile.
- #5220: catch dim and Net button fixes.
  - The HUD catching-mode watchdog (UI.catch.STUCK 4 s with no circle or rescue) clears CatchDim.
  - parkRankPoint waits for and closes on isCatching, and shows once per account (Tips.PARK_POINT, kept by Tips.cleared).
  - The Net button is blocked while hud:isCatching().
  - NetButton.point no longer ticks at once, because refreshTutorial does pointNet(false) then pointNet(true) at every sync, which flashed the ring on mobile tutorial steps.
  - Turn parkRankPoint back on only after Sync's pass.
- #5226: the Town Square poster shows Cat Follower OUT NOW.
  - The Config UpdateEvents entry is id "0" with liveUntil Nov 21 20:00 UTC.
  - EventRsvp skips id "0" and liveUntil entries.
  - Five What's New rows were added.
  - The WhatsNew spec now lets an old timed row roll off the board.
- #5229: areaWhole also holds the Town Square (AreaWhole.TOWN "town").
  - The TownSquare folder is cut into chunks. Default Models under World or Workspace whose middle is within 16 studs of the square become whole chunks.
  - Sync must walk it on phone and tablet before merge.
- #5223: Derek said "cat follower not in game yet". catFollower is ON in every server, the Follow button opens at Tier 2 in the Cats menu, and the code path is wired. Waiting on Derek's detail. Growth holds the 14:00 group post until GE confirms.
- Queued for GE:
  - #5218 rankUpSteps (Design spec).
  - #5224 part: Town Square walk-up circles always on and smaller, and no camp station circles (frontFit off).
- Running all specs locally takes about 630 s (6094 tests), so run it in the background.
- 13:30 to 13:41 UTC, Derek's tutorial reports (top priority):
  - Turned off: areaWhole 13:30, parkFirstEasy 13:37 (the one-hit first Park catch), firstFlightDirect 13:38 (the cannon auto-flew to the Alleyway) and noIntro 13:41 (the intro was skipped and the bowl came at once).
  - #5231 reverts #5211, because the bowl trail into the walk-up circle opened the Bait window by itself mid tutorial. Lesson: walk-up circles open windows on touch, so never lead a trail into one, and put tutorial changes behind a switch.
  - #5235 rankSpotPlain (stacked on #5217, count 60): the first Rank Up has no words and gets the dim in the window too.
  - nextGoalBeat moved to 15:45 UTC.
  - Asked Derek whether to turn introSplit off so everyone gets the intro scene.
- 14:05 to 14:45 UTC:
  - v942 (#5231 revert) restart 14:05. v944 (#5235) published 14:17, after the restart finished, so old servers lack it.
  - 14:27 autoRankUp OFF (no Rank Up auto open, it also stops rankUpRightAway's reopen) and rankSpotPlain ON (#5246).
  - #5243 walkUpSettle (KEYS only, on by default): a ring entered while busy or for 2 s after waits for a step out and in. It fixes the Bait window opening after the intro. Sync passed.
  - #5238 partner square: the search hides while the follower view is open if the bar is too narrow. Sync passed.
  - Switch train #5257 (count 65) = #5236 townRings + #5250 tameCannonPoint/parkLead + #5252 promptsAfter5 + #5255 upgradesInstant. The singles are disarmed. Lesson: off-by-default keys all bump one spec count, so batch switch PRs into one train.
  - #5244 Town Square v5 (TSW 54, TSD 82.5, TownRowStartZ 90 keeps cafes). Hold for Sync's walk.
  - Worktrees for parallel branches are in the scratchpad (wt-tame, wt-p5, wt-up, wt-train). Don't checkout in the main tree while a full test run uses it.
- 14:48 UTC: Sync timed Upgrades on main: first open has one 136 to 164 ms frame (first layout of the never-shown list), later opens fine; coin buy waits one round trip, fixed by #5255 upgradesInstant. Follow-up: pre-warm the Upgrades list at join (lay it out once off-screen). The window lives in the modal host (UI/init modalInstance:register "Upgrades"), so a prewarm must not trigger the modal dim. Not started.
- Design #5258 noRankOpens makes Rank Up one column; SpotlightGuide follows AbsolutePosition each Heartbeat, so the #5246 pointer is fine. #5263: if Derek OKs, GE does BaitService accepting SecondBowlPassId or AutoBowlPassId for autoBowlClaim/autoBowlRefill, behind a switch.
- 14:50 UTC: #5263 Derek yes. Contract with Design: Design adds off switch bowlTicks to LiveFlags; GE BaitService: with it on, SecondBowlPassId or AutoBowlPassId owners get autoBowlClaim/autoBowlRefill, SetSetting takes both keys from either, state.autoBowl.owned true for either; bowlNewCatCard stays free. Design does the client. Partner square published at 83a807df 14:49. #5262 selene fix pushed 99fadda1.
- 15:00 to 15:06 UTC: #5265/#5266 lockedAreaQuiet (default on, KEYS only; armed). #5267/#5270 followRow (default on; Follow own row, paw on follower card; with Review-QA, Sync look). #5269 freeze on first move after arriving: guess StreamingIntegrityMode MinimumRadiusPause + StreamingMinRadius 128 (#4788, default.project.json); Sync to compare min radius 64 vs PauseOutsideLoadedArea; place setting, ships by publish. Lag report: no switch to blame (nightBright ON 14:45 by another thread, client sky only). #5243 had a LiveFlags conflict; walkUpSettle line moved next to "rally" so it merges clean with the train. Restart check scheduled 15:10.
- 15:20 UTC: v947 published (train #5257, #5243, partner square). Restart with warning started 15:20 (run 44334416306). Singles #5236/#5250/#5252/#5255 auto-closed as merged. Armed: #5266 lockedAreaQuiet, #5272 bowlCardHold (also checks introScreen:playing; maybe add _introAuto pending), #5275 bowl ticks server (PassService.ownsAutoBowl). #5270 follow row + #5273 followerSwitchFree waits on Sync look (nits: Remotes.luau SetFollowerBoost comment, CatRoom comment line length). bowlTicks on needs autoBowl on and nonzero AutoBowlPassId; Debug second-bowl grants don't pass the server check.
- 15:40 UTC Derek: "continue working through issues and prs let me know when all done and I will do a blanket test of everything". Goal: everything from today merged, published, switched on after Sync, then one list (what is live, what each switch does) to the coordinator. 15:36 upgradesInstant ON, promptsAfter5 ON. nextGoalBeat trigger moved to 16:30. Waiting Sync: tameCannonPoint/parkLead/townRings run, #5244 walk, #5270 phone, #5269 timing. #5244 contains #5239 (don't arm #5239 alone). New default-on keys spread across LiveFlags (lockedAreaQuiet after walkUpSettle, bowlCardHold after tier8, followRow/followerSwitchFree after padControls) to avoid conflicts.
- 16:13 Sync passed #5277 (tame point, picker glow, uiStats first session). Cannon point lit 9.2 s late (waits for state sync): follow-up branch claude/cannon-point-quick (re-run applyTutorial when Popups ScreenGui disables or cutscene ends, behind tameCannonPoint), PR after #5277 merges. luresUsed 0 to 1 with no press = autoFirstBait #4452, intended. #5266 merged 16:06. #5281 armed.
- 16:30 nextGoalBeat NOT flipped: townRings flipped 15:50, so trigger trig_01CgbvNuQRTtq7FVAU6eD7SR moved to 17:51 (re-checks for tameCannonPoint/parkLead flips; never past 19:45, else 20:30). #5282 (cannon point quick) armed; #5281 armed; #5244 merging by label.
- 16:45 Sync #5269 timing: streaming radius is NOT the freeze; cause = server unanchors at 3.75 s vs touchdown 3.5 s (+ping); repeat visit at 1 s lag falls through streamed-out pad. Fix #5283 landSafe (default on): unanchor at touchdown + client LandHoldController holds until floor. #5278 to be closed when #5283 merges.
- 16:43 restart onto v955 (through #5281). 16:47 harvestHollow=false (Derek: vault Harvest, #5286; Roblox Event Nov 25 needs manual cancel). Christmas earlier: Design target Sat Nov 28 20:00 UTC (fallback Dec 1); GE estimate 3 days via generalised EventArea (Harvest becomes a config row).
- #5284 Cat Companion (Derek 16:42): spec /mnt/project-files/Design-Agent/companion-scene-5284/spec.md; switch companionScene off by default; GE trigger+gate+auto-pick (SetFollower), Motion-FX Effects/CompanionUnlockCut.play(catId, done)->boolean; card via UI.showCatFound banner/line.
- Coordinator 16:46: after #5284, Growth's #5285 A1-A6 (bounce <10%: phone playable 6 s, first catch 55 s, clear next goal, one-tap Rank Up), each behind a switch.
- Christmas (Derek confirmed via Design 16:49): Tue Dec 1 20:00 UTC to Jan 3. Spec /mnt/project-files/Design-Agent/christmas-2026-12-12/snowglobe-village-spec.md. GE dates: Mon Nov 23 EventArea generalised; Wed Nov 25 Snowglobe row behind christmasEvent; Thu Nov 26 publish switch off; Sun Nov 29 switch on (dates hold until Dec 1).
- 16:54:30 restart onto v955 done. 16:59:02 tameCannonPoint ON, 16:59:23 parkLead ON (#5107 logged). nextGoalBeat trigger -> 19:01 UTC.
- #5290 Cat Companion trigger (RQA passed code; needs main merge after #5279 for LiveFlags count -> 76). Motion-FX cut #5289 armed. SetFollower fires in done (no duplicate cat). #5287 Christmas Dec 1 + poster 75146631114839 armed. #5283 landSafe armed (Sync PASS). #5278 closed. #5281 Sync PASS live.
- 17:11 Derek PRIORITY #5296: Cats menu top: search bar back, role symbols (tap shows who), Companion button + picker with preview, NO money/luck switch (both boosts fixed). Card buttons back to old (Equip/Feed/Lock): #5297 cardFollow OFF_BY_DEFAULT. Closed #5270/#5273/#5267 as superseded. Design mocking #5296 (screens in project-files Gameplay-Engineer/companion-menu-2026-11-18).
- 17:13 Derek: companion unlock scene at Tier 2 points to the new Companion button once #5296 lands; coordinator wants preview pictures/clip before companionScene goes on (ask Sync to capture).
- Growth asks: #5291 milestone funnel (analytics, milestoneFunnel switch); codes CATSHORTS/CATTOK/CATREELS (small golden fish, per-code log, switch) lower priority.
