# Benchmark: the start line for the game from here

Growth, Nov 20 2026. Derek, 10:33 AM ET: "once all across the board is clear we will mark that as the benchmark start for the last hope of the game".

## Benchmark start

**STAMPED Nov 21 00:23 UTC (Nov 20 7:23 PM ET), after Derek's word: "did both tests and they were good" (phone and iPad tutorial test passed).** The start is the last publish before that word, per the rule that a later change moves the start: **Nov 20 22:39:07 UTC (5:39 PM ET), parkCatchNormal ON (#5638)**. Everything on new servers after that minute is "after". Nothing below changes.

Place version: main after the Nov 20 20:57:53 UTC full restart (f4f59bc5a), plus the later look and fix publishes (latest seen: main 5a1e52ba0 at 21:45 UTC; parkCatchNormal publish 22:39 UTC; no later change found as of 00:23 UTC Nov 21, board 0 PRs and 0 issues).

Switches on at the stamp (all on, new servers): the new start (spawnAlley, noIntro, freeStart, coinsOnly, rankOneTap with rankTapLook, rankDimTwo, spotHeld, firstCatArrow, picnicParty, tier3Up 25,000, tiersEasy, askClean, catNamesLow, catNamesTop from 21:46, bowlPassOptions, padSkip, padHud, rankLeftLog from 19:41:24, cutsQuick and baitCutQuick, secondCatQuiet, codesRingTown, steadySoft), plus bowlAutoFree 21:46:21 (Auto refill and Auto claim free from Tier 2, Auto Bowl pass not sold), picnicCardFix 22:17:39 (basket card fixed, opens full), parkCatchNormal 22:39:07 (no slow one-shot circle on Park cats; Park catch rates expected to drop a little). Still off on purpose: adventCalendar, bowlOptionsList, nightLine, autoRankUp, harvestHollow, catchFirst, firstFlightDirect, nightCatch, rally, parkFirstCalm.

Caveat: servers started before 22:39 UTC kept their older builds until they closed (the 20:57:53 restart replaced everything, so the only older-build servers are those that kept running through the later publishes: bowlAutoFree, picnicCardFix, parkCatchNormal and catNamesTop reached new servers only). Treat the first hours after 22:39 UTC as a mix and read Park catch and basket numbers from the first full day (Nov 21 UTC) on. Leave 13:33 to 14:33 UTC Nov 20 out of both sides.

**Board state:** every PR and issue done at 20:15 UTC Nov 20. Derek OK'd a full server restart, done 20:57:53 UTC Nov 20 (run 44815794343), every server now on main f4f59bc5a with every switch on. This is the candidate start minute, because it is the first minute with one build on every server. The start is stamped after Derek's phone and iPad test; if he changes anything first, the stamp moves to that change's minute.

## What we measure, and the lines to beat

These are the same lines as the go or no-go review (Growth-Agent/go-no-go-2026-11-19/go-no-go-review.md). Decision day moved by Derek (Nov 21 00:23 UTC) from Thu Dec 3 to Mon Nov 30; same thresholds. Only the Nov 21 and 22 cohorts have a D7 by then.

| Measure | Before | Keep going | Stop | Typical game |
|---|---|---|---|---|
| Come back next day (D1) | 2.7% | 6% or more | under 4% | 7.9% |
| Come back a week later (D7) | about 0.2% | | | 0.7% |
| Minutes per player per day | 7.7 to 9.8 | 12 or more | under 9 | 12.2 |
| Still playing at 5 minutes | 28% | 35% or more | under 28% | |
| Home: press play when shown | 0.8% | 1.9% or more | | 1.9% |
| Home: quit in the first minute | 19% | 13% or less | | 13% |
| Home: quit between 1 and 3 minutes | 23% | 19% or less | | 19% |

Derek's own goal for both Home quit numbers is under 10% (Nov 18, was issue #5285). The "keep going" column is the first step toward it.

Home numbers only move when Roblox shows the game again (first chance: Saturday's event, then the Dec 1 update).

## Before numbers: the old start, Nov 17 to 19 UTC

Creator Hub, unique players, three full days. This is the last clean stretch of the old start (funnel onboarding_v9). The new start logs onboarding_v10 and first_five_v1, so only the shared milestones below can be compared.

### Milestones, share of players who joined

| Step | All | Phone | Tablet | Computer | Console |
|---|---|---|---|---|---|
| Joined | 3,821 | 2,014 | 1,082 | 444 | 258 |
| Loaded | 97% (3,719) | 97% (1,946) | 98% (1,062) | 99% (440) | 96% (248) |
| First move | 94% (3,575) | 93% (1,881) | 94% (1,019) | 93% (415) | 92% (237) |
| First catch | 56% (2,128) | 54% (1,078) | 57% (613) | 64% (283) | 52% (134) |
| First cat home | 55% (2,099) | 53% (1,068) | 56% (602) | 63% (278) | 51% (132) |
| Rank Up ready | 52% (2,004) | 50% (1,006) | 54% (579) | 61% (270) | 50% (130) |
| Tier 2 | 46% (1,762) | 45% (904) | 45% (483) | 54% (240) | 46% (119) |
| Arrived in the Park | 40% (1,536) | 39% (779) | 39% (419) | 50% (223) | 40% (104) |
| Park catch | 24% (920) | 20% (409) | 23% (248) | 41% (183) | 28% (73) |
| Tier 3 | 11% (436) | 9% (185) | 9% (102) | 27% (121) | 10% (26) |
| Tier 4 | 7% (251) | 5% (103) | 5% (57) | 17% (77) | 5% (13) |

### Still playing after (playtime_v1, share of players who joined)

| Time | All | Phone | Tablet | Computer | Console |
|---|---|---|---|---|---|
| Joined | 5,039 | 2,626 | 1,380 | 649 | 348 |
| Moved | 93% | 94% | 93% | 90% | 92% |
| 30 s | 82% | 85% | 81% | 74% | 78% |
| 1 min | 71% | 74% | 72% | 65% | 62% |
| 2 min | 54% | 55% | 56% | 53% | 47% |
| 3 min | 43% | 42% | 43% | 45% | 39% |
| 4 min | 34% | 33% | 34% | 40% | 33% |
| 5 min | 28% | 26% | 27% | 35% | 28% |
| 10 min | 16% | 14% | 14% | 26% | 16% |
| 15 min | 10% | 9% | 9% | 20% | 11% |
| 30 min | 4% | 3% | 3% | 12% | 5% |
| 1 hour | 2% | 1% | 1% | 6% | 2% |

playtime_v1 counts every save that joined in the window, new and returning, so its joined count is higher than the funnel's.

### The Park stretch and the basket

In Growth-Agent/reads-2026-11-20/picnic-basket-read.md: 60% of Park arrivals catch a Park cat, 28% reach Tier 3, 23% collect the Picnic Basket.

## What is not comparable

- From 13:33 to 14:33 UTC Nov 20 the new start ran without its guides (goal chip hidden, stall glow dead). That hour is neither before nor after. Leave it out.
- The new start reaches the first catch in seconds and skips the bowl steps, so "first catch" will jump for a reason that is not skill. Judge it on Tier 2, Park catch, Tier 3, minutes and D1.
- Rank Up is coins only since 13:30 UTC Nov 20, so Tier 2 and Tier 3 will come sooner by design.
- Ads: Derek runs them. If the ad mix changes after the start, device mix changes with it. Every read gives the numbers by device for that reason.

## Reads after the start

1. Start + 24 hours: onboarding_v10 and first_five_v1 by device, still playing at 1, 2, 5 and 10 minutes, seconds to first catch.
2. Start + 2 days: first D1 for the first day's players.
3. Start + 3 days: the same funnels on three full days, to match the before window above.
4. Start + 8 days: first D7.
5. Mon Nov 30 (moved from Dec 3, Derek Nov 21 00:23 UTC): the keep going or stop read, 16:00 UTC (11 AM ET).

## To keep it a clean benchmark

- After the start, every switch change, publish and restart gets its minute logged in Growth-Agent/go-no-go-2026-11-19/plan-a-clean-test.md.
- No A/B splits (Derek, Nov 20).
- Changes that land after the start are named in every read that could be touched by them.

## Carried over from the old reads list (was issue #5107)

Closed Nov 20 to clear the board. These are the lines that still matter. Each is read when Derek asks or when its date comes.

- Phone players lost before the game loads: 3.4% over Nov 17 to 19 (2,014 joined, 1,946 loaded). It was 4.0% on Nov 18. Read again with the start + 3 days read.
- Tablet crash rate and load time and frames by device: read with the start + 3 days read against the Nov 17 table (tablet crashes 1.53%, world ready in 19.6 s on phone).
- Pal Day: next day return of players with a pal against alone, due Nov 25.
- Home pictures and the Moonstag icon: first fair read Nov 27 or later, once Home shows the game again.
- Money reads (2x Money, purchase logging, Fish Store): numbers stay in project files, read only when Derek asks.
- Social: story results Sun Nov 22 11 AM ET (was issue #5295).

Retired without a read: the one-by-one switch reads from Nov 17 and 18 (rankUpRightAway, firstRankLock, cafeGrows, tablesSpread, strayWalkSlow, parkRankPoint, parkFirstEasy, netTiers, catFollower, tradeSpot, likeAskEarly, spinCat, nightSpread, storeRework, the tier ladder, first cat owned time). More than 30 switches went on inside the same two days, so no single one can be credited, and the start they tuned was replaced on Nov 20. Their combined result is the before column above.

## Changes after the Nov 20 15:33 UTC call (look only or small, new servers only)

rankTapLook 16:33:44 UTC Nov 20 (green house RANK UP button, same one tap; sits on rank_ready to tier_2). Others: bowlNoPops, decorNoBang, giftBangMine, feedInstant, richInside, townFast, catNames (full minutes in go-no-go-2026-11-19/plan-a-clean-test.md). If the benchmark minute is stamped after these, they are part of the start; if before, name them in the reads they touch.

## Standing goals (issues #5285 and #5295 merged into #5285, the single Growth goals issue, Nov 20, Derek's call; closed Nov 20 19:05 UTC, goals saved in memory growth-goals)

- **Bounce goal (was #5285, Derek Nov 18).** Both first-play bounce numbers under 10%, and fewer clickers who never join. Where it stands: leaving in under 60 s 20.31% and 61 to 180 s 23.44% (56 day read, Nov 18; Home test Nov 14 to 18: 19% and 23%). The "keep going" column above (13% or less) is the first step. Read both numbers from Creator Hub, Acquisition, Home recommendations, at the benchmark reads and on Nov 30. The game page to play loss (about 72% of clickers never join) stays a line in every ads and Home read.
- **Social plan (was #5295).** The weekly plan lives at Growth-Agent/social-2026-11-18/social-media-plan.md and the process at the story kit memory (every video opens "In this world", ends on the game icon and a join line, captions are the game name, the link and tags only). Posting stays on Derek's say. Results read Sun Nov 22 15:00 UTC, then weekly.

## Lines moved here from Review-QA (issues #5496 and #5516 closed Nov 20)

- **Touch catch gap (was #5496).** Park catch started to caught, by device. Before (onboarding_v9, Nov 17 to 19): phone 65% (409 of 629), tablet 70% (248 of 354), computer 88% (183 of 207), console 75% (73 of 97), all 71% (920 of 1,294). Goal: phones and tablets within 10 points of computers. The new start fixes (easy Park catches at any rarity, #5566) are in the "after".
- **Rank Up press rate (was #5516).** Tier 1 Rank Up ready to Tier 2. Before (onboarding_v9, Nov 17 to 19): all 88% (1,762 of 2,004), phone 90% (904 of 1,006), tablet 83% (483 of 579), computer 89% (240 of 270), console 92% (119 of 130). The old card lost 12% after the cue (it was 3% before rankUpSteps). After: the new start's first read (Nov 20) shows only 51% of Rank Up ready reaching Tier 2 (18 of 35), so this is the line to watch first. Read from 18:43 UTC Nov 20 (rankDimTwo on 16:58, made to hold by spotHeld at 18:42:54). Events for the exact press rate: rank_up_ready_first and rank_up_pressed_first.

**Full restart Nov 21 01:28:03 UTC (Nov 20 8:28 PM ET), run 44849268408 (10 minute warning from about 01:18 UTC):** every server is now on main 8eb118371, with bowlAutoFree, picnicCardFix and parkCatchNormal live everywhere. The benchmark start stays Nov 20 22:39:07 UTC. Before 01:28 UTC, older servers still ran older builds, so Park catch and basket reads are cleanest from 01:28 UTC Nov 21 on (the Nov 21 UTC day is a mix for its first 1.5 hours). The planned 06:00 UTC restart was done early by this one; no other restart is pending.

**Read Nov 22 15:20 UTC (Nov 21 UTC day, first whole day after the start, file reads-2026-11-22/nov-21-day-read.md):** of 549 new saves joined, first catch 78% (56%), Rank Up ready 77% (52%), Tier 2 60% (46%), Park arrived 47% (40%), Park catch 37% (24%), Tier 3 26% (11%). Still playing 1 min 69% (71%), 5 min 31% (28%), 10 min 19% (16%). D1 Nov 21 cohort 2.8% partial (2.7%). Tutorial far better, time played and D1 about flat.

## Baseline 2 for onboarding_v10 (Derek Nov 22 15:33 UTC)
Derek's six fixes (rich tips land on tables, Park station in the cannon menu, Rank Up delay between ranks, gentle arrow line plus PC click hint and net button pointer plus safe zone line, stronger cannon flash after a new area, arrow to a cat after landing in the Park) become baseline 2 once they ship. Stamp the start at the publish minute of the last of the six (or the restart minute if Derek orders one). Compare onboarding_v10 (field 3 free) and playtime_v1 against baseline 1 = the Nov 21 UTC day above (549 joined: first catch 78%, Rank Up ready 77%, Tier 2 60%, Park arrived 47%, Park catch 37%, Tier 3 26%; still playing 1/5/10 min 69/31/19%). First read 24 h after the stamp, then whole UTC days. If the fixes land before Nov 30, the go/no-go read still uses the benchmark start and names the fixes as a change inside the window.
- Also in the baseline 2 batch: #5664 hoodWelcome (new kind waits at the first Neighbourhood landing). Existing Tier 3+ players get one welcome stray on their next Neighbourhood visit, so its first counts include them; read it on new saves (field 3 free) only.

**BASELINE 2 START STAMPED: Nov 22 16:51:34 UTC (11:51 AM ET), picnicFromCannon, the last of Derek's six fixes.** Switch minutes UTC Nov 22: rankChain 16:14:39, rankFxLite 16:18, cloudsHold 16:19, arrowLine 16:31, netHint 16:32, cannonGlowBig 16:33, parkCatArrow 16:34, rankWhite 16:35, richOnTable 16:43:08, picnicFromCannon 16:51:34. No restart, so servers started before the publish may still run older code until they close; the first read names that. hoodWelcome (#5664) on 17:32:39 UTC Nov 22, inside the baseline 2 window (41 min after the stamp); it touches the Tier 3 to Neighbourhood steps only, so name it in any Tier 3 read. First read Nov 23 17:00 UTC, then whole UTC days from Nov 23 against baseline 1 (Nov 21 day).
- Blip: parkFirstEasy on about 20:12 to 20:14 UTC Nov 22, then off again (Design, after the Park catch read). Too short to matter.
- leaveLogFold on 21:03:41 UTC Nov 22 (logging only, no player change).
- tabletRankBig (#5670, 1.3x RANK UP on tablets) on 21:04:12 UTC Nov 22, new servers only. Tablet press rate before 75% (Tier 2) and 72% (Tier 3) on Nov 21; read Nov 23 against it.
- eventFold on 21:12:44 UTC Nov 22 (logging only).
- spawnRetry (#5673) on 21:52:46 UTC Nov 22: fresh starts log free_start field 1 spawn_alley / spawn_alley_retry / spawn_night / spawn_<why>; anything else than alley or alley_retry did not land in the Alleyway. Spawn retry can raise first_catch for baseline 2.

- Nov 23 00:28:13 UTC: picnicNet ON (#5679), the net works by your own Picnic blanket; picnic catches may rise from here. Money pass prices halved on Roblox ~23:47 UTC Nov 22 (2x R$5, 3x R$10, 4x R$15; #5674).
- Baseline 2 window, switch minutes (coordinator Nov 23): picnicNet ON 00:28:13 UTC Nov 23 (#5676 per coordinator, #5679 per GE; all 3 Picnic blanket cats catchable). syncSeed ON 00:37:29 UTC Nov 23 (#5677; first cat Click hint, Net ring and cheer now show).
- priceRetry ON 01:50:26 UTC Nov 23 (#5681, Store prices stuck on "..." asked again; publish 01:47:27 UTC, new servers only). Store only, not expected to move the funnel.

**+2 d read Nov 23 14:30 UTC (9:30 AM ET), file reads-2026-11-23/benchmark-plus-2d.md:**
- Home rec players: Nov 21 cohort D1 5.0% (1 of 20), against about 5.0% in the Nov 14 to 18 Home test. Day one minutes 13.0 against 16.2. Too few players to judge.
- All players: D1 2.8% (2.7% before). Session minutes 9.1 (7.0 to 8.3 before). 5 min 31% (28% before).

**Baseline 2 first read, Nov 23 17:00 UTC (12 PM ET), 17:00 to 17:00 UTC window, file reads-2026-11-23/baseline-2-first-read.md:**
- Funnel: 360 joined. First catch 81% (78%), Rank Up ready 79% (77%), Tier 2 63% (60%), Park 50% (47%), Park catch 39% (38%), Tier 3 27% (26%).
- Still playing: 1, 5 and 10 min 68/37/23% (69/31/18%).
- Tablets: 5 min 27%, Rank Up press 72%, unchanged.
- Spawn: 9% not in the Alleyway (17 spawn_gone of 181, partial).
- **spawnFollow ON at 17:43:47 UTC Nov 23** (#5687, flags run 45230702015). From that minute, free_start spawn misses split into three kinds:
  - spawn_left: the player left before landing.
  - spawn_new_char: the character was replaced. The new one still logs spawn_alley.
  - spawn_gone: removed, with no new character yet.
  Split the Nov 24 spawn read at 17:43:47.
- fpsBucket (#5689) is next. client_fps field 3 will read like "std:q0:30-45"; count 45-60 and 60+ together as smooth.
- **fpsBucket ON at 18:01:03 UTC Nov 23** (#5689, flags run 45233484806). client_fps field 3 now reads like "std:q0:30-45", with buckets lt20, 20-30, 30-45, 45-60 and 60+.
  - Smooth = 45-60 plus 60+.
  - Read tablet against phone at the m3 and m10 marks for #5686, from 18:01 UTC. First read with the Nov 24 03:00 UTC spawn read.
- **tabletScale ON at 19:59:08 UTC Nov 23** (#5686, publish 19:57:12): the whole UI is about 12% bigger on 4:3 tablets. It applies to joins after that minute, or to players who rotate.
  - Read tablet park_catch to tier_3 and still playing at 5 and 10 min, from joins after 19:59.
  - Before (17:00 to 17:00 UTC, Nov 22 to 23): park_catch to tier_3 61% (30 of 49); 5 min 27%; 10 min 14%.
- **+3 d read (Nov 24 00:05 UTC, Nov 21 to 23 UTC):** reads-2026-11-23/benchmark-plus-3d.md
  - Home rec D1: 5.0% on Nov 21, 5.6% on Nov 22 (about 20 players a day). Day one minutes: 13.0 and 19.7.
  - All players, new saves, against before:
    - First catch 79% (56%)
    - Tier 2 62% (46%)
    - Park catch 39% (24%)
    - Tier 3 28% (11%)
    - 5 min 34% (28%)
    - 10 min 21% (16%)
  - All-player D1 2.8% and 3.0% (2.7%).
  - Tablet is the weak spot: 10 min 16%, Park catch to Tier 3 63%.
  - Only 20 tablet joins after tabletScale, too few to read.
- **tabletLite ON at 02:03:25 UTC Nov 24 (#5702), and richAxes ON at 02:03:34 (#5692).** tabletView (#5701) is publishing; its minute will come from GE.
  - Read tabletLite and tabletView together, because both move tablet fps.
  - Use the fpsBucket share of 45+ on tablet at m3 and m10, plus tablet 5 and 10 min.
  - Read from joins after the later of the two minutes. Joins between 19:59 Nov 23 and 02:03 Nov 24 have tabletScale alone.
- **tabletView ON at 02:04:39 UTC Nov 24 (#5696).** The camera view is 80 on 4:3 iPads and about 75 on 16:10 tablets. client_fps field 3 gets a ":v80" or ":v75" suffix on those tablets.
  - Read tabletLite and tabletView from joins after 02:04:39.
  - Review-QA asks: compare client_fps buckets for v80 and v75 tablets against tablets with no v suffix before calling it a win, because a wider view draws more of the world.
  - secretWild (#5694) is next. GE will send its minute; read secret_spawn by day from then on.
- **secretWild ON at 02:30:41 UTC Nov 24 (#5694, flags run 45312746469).** A wild or rescue Mythical roll now turns Secret 1 in 6, up from 1 in 100 (or 1 in 50 with secretDouble). That means roughly 8 to 16 times more wild Secrets.
  - Read secret_spawn by day.
  - Also read Secret income and Dragon Keep set progress over the first day.
- **Spawn log fix pending (PR #5706, GE, Nov 24 03:04 UTC).** Until now, players who left during spawn were logged as spawn_gone instead of spawn_left, because PlayerRemoving fires while the player is still in the game. So the spawn_gone rates up to now (11% on Nov 23) overstate real misses. After the go-live minute, which GE will send, spawn_gone means only real misses.
- **Publish 03:39:26 UTC Nov 24 (run 45320863978): #5706 spawn_left fix and #5708.** A player who is already leaving now logs spawn_left, not spawn_gone. Do not compare spawn_gone across this minute. New servers only.
- **picnicFlow ON 03:40:48 UTC Nov 24 (#5707).** Missed picnic cats stay on the blanket, and carrying a cat near your blanket counts as at camp. Each picnic catch now shows a toast for the next cat that sits down. catch_finish calm_miss now includes picnic misses, so expect it to rise. New servers only.
  - Read picnic_started cat_2 and cat_3 against 38 / 7 / 1 (Nov 23), from joins after this minute.
- **picnicCount ON 03:51:04 UTC Nov 24 (#5709, Motion-FX picnic count sign).** Read it together with picnicFlow from joins after 03:51; Nov 25 UTC is the clean day.
- **Publish at 15:01:43 UTC Nov 24 (run 45420401103; the 14:10 publish failed on a smoke-test timeout).** New servers only, no restart. It carries:
  - **offlineAuto ON at 15:03:48 (#5714).** Welcome-back pay is now banked when the card is sent, and Collect only closes the card. offline_claim and first_offline_claim fire at the card, so do not compare claim rates across this minute. Read field 2 (tap or auto) instead.
  - **daily_treat** now carries the day in field 1, from this publish on.
  - **tier3Pointer ON at 15:03:00 (#5715; PRs #5716, #5717, #5718).** At Tier 2 in the Park, with the kinds and Rares met but coins short, an arrow points at a ready Picnic Basket, or else at the nearest Park cat. It logs tier3_path {coins_picnic|coins_cat, device}.
    - Read park_catch to tier_3 and the Tier 3 press (first_five_v1 steps 21 to 22) by device, for joins after 15:03.
    - Before (Nov 21 to 23): park_catch to tier_3 was 71% overall (phone 80%, tablet 63%). The Tier 3 press on Nov 23 was tablet 79% and phone 95%.
- Nov 24 whole day: 229 joined, first catch 77%, Tier 2 61%, Park catch 40%, Tier 3 28%, 5 min 35%, 10 min 21%. Tablet after tabletLite/tabletView 10 min 23% (vs 14%), Park catch to Tier 3 73% (vs 61%), small n. tier3_path not logging. Home rec Nov 24 not in yet. Growth-Agent/reads-2026-11-24/day-read.md
