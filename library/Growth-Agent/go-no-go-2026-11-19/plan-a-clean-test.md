# Plan A: the clean test (locked Nov 20 2026, 02:30 UTC)

Derek picked plan A on Nov 20 02:17 UTC ("plan a for go or no go for now") and added at 02:18 UTC: "first all issues and prs then plan a". Growth owns this plan and its reads. Review behind it: go-no-go-review.md in this folder.

## Order of work
1. **Clear the open issues and PRs first.** Open at 02:25 UTC Nov 20: #5516 (Rank Up card shows less after the cue), #5517 (1 in 4 Tier 3 players never reach the Neighbourhood), #5500 and #5496 (touch catch), #5505 (come back tomorrow), #5502 (advent calendar, Dec 1). Trackers that stay open by design: #5107, #5285, #4656, #5295. On hold: #4386 and PR #5339 (do not arm). PR #3092 waits on Derek to close.
2. **The three fixes.** All three are among those open issues, so step 1 and step 2 are mostly the same work.
   - Fix 1, a cat in the first 20 seconds: orderSplit (#5498, built in PR #5508, switch off). Half of new players start next to a Common with the net in hand. It goes on only when Derek says so (bowl first was his call on Nov 16). Asked Nov 20.
   - Fix 2, a missed catch on touch never costs the cat or a wait: #5500 with #5496 (and #5497, done). Gameplay-Engineer.
   - Fix 3, a reason to come back tomorrow: #5505 (away money as a promise, the return moment, days played milestones). Design-Agent writes the spec and prize table, then engineer build, review and QA as usual. The advent calendar #5502 follows from Dec 1.
3. **Freeze.** Nothing else ships.

## Dates (Toronto time)
- Everything above live by the end of Sun Nov 22.
- Freeze: Mon Nov 23 to Sun Nov 29, seven full days.
- Read next day return and playtime: Mon Nov 30. Read week later return and decide: Thu Dec 3.
- If the last change goes live late, the freeze starts the next morning and still runs seven full days, and both reads move by the same number of days. Growth tells the coordinator the new dates.

## Freeze rules
- No publish that changes what players see or do, no switch flips and no restarts. The one exception is a crash or data loss fix, with Derek's OK, and it is logged here with its minute.
- Logging only switches (tier3TripLog, holdout) stay exactly as they are at the start of the freeze. They do not change play.
- A split that is on at the start (orderSplit, if Derek says yes) stays on and unchanged all week. It is read arm against arm.
- Christmas (Dec 1) and the advent calendar start after the freeze. They land before the Dec 3 week later read, so that read is taken with that noted.
- Ads are Derek's. The ask is one steady setup all week, with no Plays campaigns.
- Building behind switches that stay off is fine during the freeze. Merging is fine if the published game does not change.

## Decision numbers (clean week average, all new players)
| | Now | Keep going | Stop |
|---|---|---|---|
| Come back next day | 2.7% | 6% or more | under 4% |
| Minutes per player | 7.7 to 9.8 | 12 or more | under 9 |
| Still playing at 5 minutes | 25% | 35% or more | under 28% |
| Come back a week later | 0.2% | 1% or more | still near zero |

Keep going if next day and minutes both clear the line. Stop if next day is under 4% and minutes under 9. In between: one more two week round only if both moved at least halfway. No third round.

## Log
- Nov 20 02:17 UTC: Derek picked plan A. 02:18 UTC: issues and PRs first.
- Nov 20 02:25 UTC: 11 open issues and 2 open PRs (71 issues closed and 92 PRs merged since Nov 19 00:00 UTC), so the dates above hold for now.
- Nov 20 02:22 UTC: fix 1 is a yes. The coordinator passed on Derek's Nov 19 21:59 UTC answer ("go with whatever recommended") to the catch first test for half of new players. Gameplay-Engineer switches orderSplit on once Sync's walk passes; it then stays on and unchanged through the freeze and is read arm against arm.
- Nov 20 02:24 UTC (Design): fix 3 is ahead of plan. Spec and prize table are at Design-Agent/retention-specs-2026-11-19/come-back-tomorrow-spec.md. Days played milestones (#5510) and the away row are merged behind awayPromise, which goes on after Derek's next restart (new save field). Left: the return moment (GE). #5516 fix is PR #5522 (switch autoRankFirst, off until Derek picks). #5517 fix is a Neighbourhood walk at Tier 3 (switch hoodTrail), GE builds it. All of these must be on before the freeze starts or wait until after it.
- Nov 20 02:27 UTC (Design): autoRankFirst dropped (Derek's rule: no menu opens by itself; #5522 closed). #5516's fix is now rankSpotStay, PR #5524. Its read is rank_up_cue_seen to rank_up_ready_shown against 12.1% lost now and 2.3% with auto open. Design sends the on-minute.
- Nov 20 03:08 UTC: rankCueLog on (logging only, #5516).
- Nov 20 03:10 UTC: **fix 1 on.** orderSplit: new saves outside the holdout split half order_catch and half order_bowl by account number; funnel field 3 carries the arm. Sync passed both arms on desktop and phone. Read arm against arm once each arm has 500 players (bounce under 60 s, first net catch, still playing at 5 minutes, D1).
- Nov 20 03:17 UTC: **fix 2 on.** missKeepsCommon (#5523): a missed Common stays put with no hiss, sprint, slow or wait; Rares and up bolt as before. The circle does not restart by itself, the player swings again. Read catch_started to first_catch and park_catch_started to park_catch by device, one day before against one day after (baseline last day to Nov 19: park step lost 26.5% all devices).
- Nov 20 03:25 UTC: hoodTrail on (#5517 fix, #5525). At Tier 3, until the first Neighbourhood landing or a Neighbourhood cat: goal line, paws to the cannon, the Neighbourhood card first with its ring, a sunrise line at night. Sync passed desktop and phone. Read tier3_trip and tier3_left (tier3TripLog, on since 01:09 UTC Nov 20) plus hood_trail shown and entered. Target: Tier 3 players who never land, now 22 to 27%, under 15%.
- Nov 20 03:32 UTC: rankSpotStay on (#5516 fix, #5524, flags run 44668331289, no restart: servers pick it up as they read switches, new clients as they join). Read rank_up_cue_seen to rank_up_ready_shown against 12.1% lost now and 2.3% with auto open on Nov 17. rankCueLog (03:08) and hoodTrail (03:25) landed in the same hour, so start the after window at 04:00 UTC Nov 20.
- Nov 20 03:58 UTC: rankTapLog on (#5526, logging only). It logs rank_tap: each Tier 1 tap on the goal card or the strip's rank up button, the window that opened half a second later (or none) and whether the rank up was ready, up to 6 a session. With rank_cue_next (on 03:08) it is the read for #5516 alongside rankSpotStay.
- Nov 20 03:59 UTC (Design): fix 3's promise side is already live: awayPromise (days played milestones and the away row, on 01:08 UTC Nov 20 after the restart), dailyGifts (01:07) and the tomorrow board. Earlier lines here that say awayPromise waits on a restart are out of date. The one piece left is the return moment (#5505, GE): a milestone line on the welcome back card, a "You can Rank Up!" strip line after it when the rank up is in reach, and a return_card event (hours away, rank up in reach, device, line kind), behind a new off switch returnMoment. No new save field, so no restart. Target live by Sun Nov 22; GE sends the on-minute.
- Nov 20 04:07 UTC: Growth's call for Review-QA and GE: returnMoment (#5528) joins the holdout's held-back switches (Holdout.KEYS, now dailyGifts, awayPromise, orderSplit), in the same PR and before it goes on. A held save (one new account in ten, first 7 days) gets the plain welcome back card, so holdout against live reads the whole come back tomorrow package. Nothing else joins; KEYS is frozen Nov 23 to 29.
- Nov 20 04:06 UTC (GE): done in #5528. returnMoment is in Holdout.KEYS; held saves get the plain card (no days line, no strip line). return_card logs everyone, third field "held" for held saves and milestone, next, hook or none for live ones, so held against live reads from one field. On-minute comes after review and Sync's look, before end of Sun Nov 22.
- Nov 20 04:52 UTC: **fix 3 on.** returnMoment (#5528) after Sync's 5 case pass. All three fixes are now live: orderSplit 03:10, missKeepsCommon 03:17, returnMoment 04:52 UTC Nov 20. Also on: hoodTrail 03:25, rankSpotStay 03:32, logging rankCueLog 03:08 and rankTapLog 03:58. GE has nothing left to publish before the freeze.
- Nothing from the plan is left to land. Dates hold: freeze Mon Nov 23 to Sun Nov 29, reads Mon Nov 30 and Thu Dec 3. Until Nov 23 other open issues and PRs may still land (Derek: issues and PRs first); log any that changes play here with its on-minute. First full UTC day with all three fixes on is Nov 21.
- Nov 20 11:08 UTC (Derek): "I paused which ads I wanted the rest I will leave to finish of ad credit." Traffic caveat for the reads: some ads keep running on ad credit until it runs out, so the ad mix is not one steady setup and may shift during the freeze when the credit ends. At each read, split new players by source (ads against organic) and by campaign, note which campaigns were still spending and on which day the credit ended, and judge the gates on the split as well as the total.

- **Nov 20 11:40 UTC: Derek dropped the freeze.** His words: "no build it now we need a huge change", "drop the freeze", "and a quick easy rankup system". A full start and tier rework ships now (issue #5533: noIntro, coinsOnly, rankOneTap, doorCatch, bowlGift, rankFly, parkMeets, onboarding_v10). The Nov 23 to 29 freeze is off. The Dec 3 read is now a before and after, not a clean test: before = Nov 13 to 19, after = the first full days with the new start on. Keep logging every on-minute here. Holdout: orderSplit goes off for new saves when doorCatch goes on.
- Nov 20 11:39 UTC: Derek on Home: "treating home as gone is treating game as dead because home is the only way a game runs without losing money on ads remember that". Home is never written off. Every plan is judged by whether it wins Home back.
- Nov 20 11:43 UTC: Derek asked for a Saturday push: Roblox event card "Device improvements" (phone, tablet, console, Rank Up rework), in-game sign and Notify Me pointed at it, hourglass icon back with two steps (1H and NOW), admin events during it, all live early. Growth's time pick: Sat Nov 21 20:00 to 22:00 UTC (3 to 5 PM ET). Run sheet: Growth-Agent/device-improvements-2026-11-21/run-sheet.md.
- **noIntro ON 11:48 UTC Nov 20** (Design, flags run 44730606232), on Growth's skip numbers (37% skip on first play, Growth-Agent/tutorial-skips-2026-11-20/tutorial-skips.md). Read before and after by device: loaded to first_move loss and seconds, and under 60 s bounce. Before window: Nov 18 00:00 to Nov 20 11:48 UTC. Derek rejected the tutorial part of #5533, so the new start is being redone from research; coinsOnly and rankOneTap (PR #5534) still ship before Saturday's event.

## Nov 20 12:26 to 12:32 UTC: Home pictures and icon changed (Derek OK'd 12:17 UTC)

- Home pictures, saved 12:26 UTC (Creator Hub started a new thumbnail test): active are BACK PACK plus the four new ones (one catch with the net, I GOT IT, GOLD CAT at the bowl, BEFORE and AFTER). Off: SECRET CATS, CAT TRAITS, and also the old cafe picture and BOOM, because Roblox allows only 5 active at once.
- Game icon: K2 (orange Excalipurr face) live from 12:31 UTC, image id 91819213940950. From 12:28 to 12:31 UTC the icon was a grey "no image" picture by my mistake (I loaded the picture without the sign-in and got Roblox's placeholder). Fixed in about 3 minutes.
- Read the new pictures no sooner than Nov 27 (Roblox says wait 7 days between tests), and only once Home shows the game again.

## Nov 20 12:42 UTC: notes from GE for the new start

- Device Improvements sign and Notify Me (#5538) merged about 12:32 UTC. GE sends the live minute when it publishes.
- New start funnel is onboarding_v10 (#5546), for saves on the new start (switch freeStart, needs a restart). Steps: joined, loaded, first_catch, first_home, catches_3, rank_ready, tier_2, park_arrived, park_catch, tier_3. It replaces v7 and v9 for those saves.
- Those saves read "free" in custom field 3 everywhere, so first_hour_v3 gives alive at 60 s, 3 min and 5 min for them.
- Event free_start: field "first_catch" carries play seconds to the first catch, field "joined" marks the join.
- tools/opencloud/analytics.sh does not list v10 yet. Until it does, read v10 from Creator Hub (FunnelName=onboarding_v10).
- Nov 20 12:43 UTC: Device Improvements sign and Notify Me (#5538) live in the publish of 4f87a49b6. New servers show it, running servers as they turn over. coinsOnly (#5536) went out in the same publish but stays OFF until the new start goes on (Design's plan, 03:00 UTC Sat Nov 21 at the latest).
- Nov 20 12:51 UTC: rankOneTap ON (flags run 44739163904, Design). A ready goal card is a gold one tap RANK UP button, logged as rankTap("goal") through rankTapLog. Shows only on servers started after the 12:25 UTC publish (double tap fix in servers started after 12:43 UTC), so the share of players seeing it grows through the day with no restart. Read: rank up ready to clicked (was a 6% loss) before and after 12:51 UTC, by device. coinsOnly still off, so Tier 2 still asks 3 cats.

## Nov 20 13:04 UTC: Derek ends all A/B tests

Derek: "Finish up with all A/B tests (I don't care how new they make it hard to track funnels)", two new funnels after the new start (onboarding v10 overall, and every detail of the first 5 minutes), and the tutorial skip rate. Read and calls: Growth-Agent/ab-wrap-2026-11-20/ab-tests-and-skips.md. Asked GE 13:22 UTC to switch orderSplit and holdout off and stop the intro_short label. Order test at the end: catch 31, bowl 29 in the funnel; Tier 2 68% vs 72%; Tier 3 39% vs 21% (p about 0.16). The catch arm logs onboarding_v7 and the bowl arm v9 (custom field 3 is filter only for funnels: order_catch, order_bowl, holdout, live, intro_short). Off minutes to come from GE.
- Nov 20 13:10:23 UTC: orderSplit OFF (GE). New saves get bowl first and log v9 until freeStart replaces it tonight. Saves already in the catch arm keep their arm and v7.
- Nov 20 13:11:39 UTC: holdout OFF (GE). Already held saves stay held until #5553 publishes (frees them).
- No new save takes intro_short since noIntro (GE says on since 11:50 UTC; Design said 11:48). No other split exists in src. GE takes #5551 (first_five_v1) once the new start is on.
- Derek 13:05 UTC (via Design): keep the first bait scene but quick (about 1.5 s, 3 s cap) with no skip, #5548, switch baitCutQuick. Its skipped outcome ends; read shown vs none after. Design is speccing companion unlock and station scenes the same way.

## Nov 20 13:28 UTC: THE NEW START IS ON

- Restart 13:27:43 UTC (run 44742886237, GE). Then on: freeStart 13:28:36, streetCats 13:29:03, goalChip 13:30:03, coinsOnly 13:30:31 UTC.
- Saves joining from 13:28:36 UTC read "free" in custom field 3 and log onboarding_v10. Before window for the before and after: up to 13:27 UTC Nov 20 (v9, bowl first; v7 for the catch arm).
- Not on yet: cutsQuick (#5554 plus #5556, quick scenes with no skip). GE sends its minute.
- first_five_v1 (#5551) is not built yet, so the first reads use onboarding_v10, playtime_v1 and free_start.
- More new start minutes (Design and Sync, UTC Nov 20): cannonGlow 13:31:40 (flags run 44744981983), stallGlow 13:32:37 (run 44745112690), baitCutQuick 13:37:16 on new servers only (published 13:35:56, #5549). **Clean start of the new start for the before and after and for onboarding_v10: 13:33 UTC.** Camp cannons keep the picker until #5555 publishes (Town Square cannon flies straight). Still to come: cutsQuick (#5554, #5556).

- 13:50 UTC Nov 20: baitCutQuick ON in every server (flags run 44747685841; it was on new servers only from 13:37:16). First bait scene is about 1.3 s with no skip. Expect first_bait_cutscene "skipped" near zero for saves outside freeStart; freeStart saves log "none" (camp auto bait has no scene).

- 13:57 UTC Nov 20: cutsQuick ON in every server (flags run 44748843887), on servers with the 13:56 UTC publish. No Tier 3 Cat Arcade scene (toast instead), no Cat Companion scene (quick card), Mystic Pool and Tier 8 to 10 station scenes about 2 s with no skip, Trading unlocked about 2 s. Station cut tip_shown "skipped" should go near zero; the Tier 3 key logs skipped "yes" because the toast fallback marks it that way, so read Tier 3 separately.

- 13:59 UTC Nov 20 (GE): first_five_v1 is built in #5565, in review: 23 steps in order with fill, field 3 "free", plus start_time, start_side, start_miss, start_cannon, start_window. start_stall is not in it yet (needs #5563). playtime_v1 already carries "free". analytics.sh finds both funnels. GE sends the on-minute when #5565 publishes.
- 14:00 UTC Nov 20: story 1 v4 (fixed scenes, same voice, Moonstag end card) is in the three Sun Nov 22 11 AM ET Buffer posts.

- 14:13 UTC Nov 20: live game icon is now Moonstag K7b orange Plain (asset 86982971395403, whole bacon), set by hand in Creator Hub after Model's store-media run 44751052800 failed with the same source-language 400. Verified live by eye (games/icons hash 939faa9c). Before this: K2 Excalipurr from 12:31 UTC.

- 14:23 UTC Nov 20: Friday (story 2) and Saturday (story 3) Buffer posts swapped to v4b: same videos and voice, last 3 s now the Moonstag icon end card. All 9 queued posts checked by seeking the preview to the end.

- 14:33:14 UTC Nov 20 (GE): first_five_v1 LIVE (publish of main 9fe5daef0 with #5565), new servers only, freeStart saves only (field 3 "free"). catch_2 and rank_ready_3 are checked when the v10 log runs, so a save can log them a little late (at its next logged step). Same publish carried #5563 and #5566 (stall glow, bowl card waits for the bait scene, easy Park catches any rarity), so first_five_v1 data starts on the fixed build.

- 14:33 UTC Nov 20 (Design, from Sync): from 13:33 to 14:33 UTC the goal chip was paid but hidden and the stall glow never fired. Both fixed in the 14:33:14 UTC publish (servers started after it only, no restart, so the share grows over time). READ RULE: treat 13:33 to 14:33 UTC as the new start WITHOUT its guides and from about 14:33 UTC as the full version; split there if numbers allow. first_five_v1 only exists on the full version.

- 15:33 UTC Nov 20 (Derek): the moment every PR and issue is done is the benchmark start. Sheet: Growth-Agent/benchmark-2026-11-20/benchmark-sheet.md. Waiting for the coordinator to call the board clear.

- 16:30 UTC Nov 20 (GE), new servers only, no restart: bowlNoPops 15:50, decorNoBang 15:50, giftBangMine 15:51 (published 15:48:57); feedInstant 16:27, richInside 16:28, townFast 16:29, catNames 16:30 (published 16:26:45). Coming: firstCatchCoins (#5598, event first_catch_coins with coins paid), rankPicker (#5600), steadySoft, firstCatArrow, codesRingTown, bowlPassOptions, rankDimTwo (Tier 2 dim and arrow anywhere), picnicParty. GE sends those minutes.

- 16:33:44 UTC Nov 20 (Design): rankTapLook ON (flags run 44774472545, #5593, published 16:26:45, servers after that only): the one tap RANK UP button is the green house button with a slow breath, look only, same one tap. Sits on rank_ready to tier_2. Next: askClean (#5610).

- Read note (Review-QA via coordinator, 17:12 UTC Nov 20): once spawnAlley (#5618) is on, saves that left before step 1 join the new start on a later session, so onboarding_v10 gets a few second-session joins. Count them separately or say so in reads; first-session joins are the clean group.

- 17:25:35 UTC Nov 20 (Design): askClean ON (flags run 44783102308, #5610, published 17:19:16): clean look for the slide-in ask cards, look only, same timing and events. Same publish fixed rankTapLook (button breathes, no white outline flash); both show on servers started after 17:19 UTC.

- 17:50 UTC Nov 20 first new start read: 51 free saves; Rank Up ready 69% but only 51% of them reach Tier 2 (old 88%); Park arrival to Tier 3 79%. File reads-2026-11-20/new-start-first-read.md.

- 17:38 UTC Nov 20 (GE): firstCatchCoins 16:38, rankDimTwo 16:58 (read rank_ready to tier_2 from here), spawnAlley #5618 published 17:07. See new-start-first-read.md.

- 18:43 UTC Nov 20 (GE), new servers only: steadySoft 17:08:56, firstCatArrow 17:41:59, spawnAlley 18:28:13, tier3Up 18:28:57 (Tier 3 now 25,000 coins), secondCatQuiet 18:29:42, catNamesLow 18:31:08, spotHeld 18:42:54. Earlier: rankDimTwo 16:58:28, picnicParty 16:59:19, codesRingTown 17:00:06. Coming: bowlPassOptions, padSkip, padHud (#5627). READ RULE: spotHeld fixes rankDimTwo (the dim closed a frame after opening), so read rank_ready to tier_2 from 18:43 UTC, not 16:58.

- 18:49 UTC Nov 20 (GE): PR #5628, switch rankLeftLog, on when it publishes (GE sends the minute). At session end a save that logged onboarding_v10 rank_ready and is still Tier 1 sends custom event rank_ready_left: value = seconds in that session, field 1 "funded" (still holds the Rank Up coins) or "short" (spent below it), field 2 device. Read it to split quit-holding-coins from spent-below.

- 19:17 UTC Nov 20 (GE), new servers only: bowlPassOptions 18:44:08, padSkip 19:16:14, padHud 19:17:08 (PS4 controller fixes from #5627, published 19:15:33). rankLeftLog (#5628) armed after a merge fix; GE sends its minute when it flips.

- 19:15:33 UTC Nov 20 (Design): #5626 published. The one-line context tips at the top of the screen share the askClean look (no new switch). Look only, same tips, timing and events.

- 19:41:24 UTC Nov 20 (GE): rankLeftLog ON, new servers only (#5628 published 19:40:32). rank_ready_left logs from here (f1 funded or short, f2 device, value seconds). Read funded vs short for sessions after 19:41 in the 21:30 UTC split.

- 19:47 UTC Nov 20 (Derek): Device Improvements event cancelled; benchmark is marked only after Derek tests the new tutorial on phone and iPad and says it is good. Benchmark sheet start stays NOT STAMPED until then.

- 20:10 UTC Nov 20: Device Improvements event card 8108785197822116451 DELETED in Creator Hub (Derek asked, Chrome was open 20:05). Scheduled list now shows Cherry Blossom Grove, Christmas Event, HARVEST HOLLOW! only; roblox.com/events/8108785197822116451 returns 404. The "Cat Follower & Bug Fixes" event (Active, ends in 5 days) is a different, older card.

- 20:57:53 UTC Nov 20 (GE, Derek OK): EVERY server restarted (restart-servers run 44815794343, 60 s warning), all servers now on main f4f59bc5a. Board clear with all switches on (bowlPassOptions 18:44:08, padSkip 19:16:14, padHud 19:17:08, rankLeftLog 19:41:24). Device Improvements removed from poster and Notify Me 20:20:42; Mystic Pool pad fix 20:09:01. Derek tests the new tutorial on phone and iPad next, then the benchmark is marked. Candidate benchmark start: 20:57:53 UTC (first minute with every server on the same build); Derek confirms.

- catNamesTop ON 21:46 UTC Nov 20 (4:46 PM ET), #5633 and #5636, published 21:45 UTC on main 5a1e52ba0. Look only: wild cat name tags sit above the rarity gem and NEW pill. Per Gameplay relay. Benchmark stamp moves to this minute if the stamp has not happened yet.

- bowlAutoFree ON 21:46:21 UTC Nov 20 (4:46 PM ET), #5635: Auto refill and Auto claim free from Tier 2, Auto Bowl pass no longer sold.
- picnicCardFix ON 22:17:39 UTC (5:17 PM ET), #5640: basket card fixed, basket opens full.
- parkCatchNormal ON 22:39:07 UTC (5:39 PM ET), #5638: no slow one-shot circle on Park cats; expect Park catch rates to drop a little. Park catch compare must split at this minute.
- Board clear: 0 PRs and 0 issues (Gameplay relay 22:39 UTC). Benchmark stamp still waits for Derek phone and iPad test; any change before it moves the stamp.

- BENCHMARK STAMPED
