# Keep new players past 60 seconds and 3 minutes (Growth-Agent, Nov 16 2026)
Roblox checks first-play bounce twice: left in under 60 s, and left between 61 and 180 s. Our Home number for 61 to 180 s is 35.6%.
Data: Nov 15 analytics (1,090 new players, phone 444 = 41%) and the Nov 14 touch read. Limits: no per-second timeline yet; first_circle_hit, first_catch and calm_miss by device come in the Nov 17 read (they started with v768), and one day is thin for step splits.

## What players do, by time played (share of joiners still there)
| Time | Phone | Tablet | Computer | Console |
|---|---:|---:|---:|---:|
| Moved | 78% | 79% | 91% | 88% |
| 1 min | 63% | 67% | 73% | 76% |
| 2 min | 45% | 55% | 63% | 58% |
| 5 min | 22% | 32% | 45% | 41% |
| 10 min | 15% | 19% | 37% | 24% |
So phone loses 37% in the first minute and another 18 points in minute 2; computer loses 27% then 10.

## Where new players quit (Nov 15, new players who left, by furthest step)
| Furthest step | Phone (438 left) | Computer (162 left) |
|---|---:|---:|
| Joined, loaded or first move only | 137 (31%) | 26 (16%) |
| Near the first stray, catch started | 36 (8%) | 5 (3%) |
| Bait cat resolved | 69 (16%) | 25 (15%) |
| Tier 2 or later | 142 (32%) | 87 (54%) |
Then after the bait cat: bait resolved to Tier 2 loses 40% on phone and tablet, 28% on computer and console. 35% of leavers hold only one cat kind. Second cat to five cats averages 158 s, and 44% take over 120 s. Rank up ready 431, pressed 283 (66%).
Causes already measured: phone waited over 10 s before the intro (32% vs 12%), about 49 FPS vs 86 on computer, cats bolt more on touch (19% vs 13%), rare or better found 47% on phone vs 67% on computer.

## Ranked changes (biggest expected effect first)
Seconds 0 to 60 (the first bounce window):
1. Playable within 10 s on phone. 31% of phone leavers never get past load or first move. Keep the loading screen with Skip, finish instance streaming (#4788) and auto Low performance on phone, and show the first cat and the net pointer the moment the screen appears. Owner: Gameplay-Engineer. Measure: client_load and client_fps by device, share who move.
2. First catch inside 30 s on phone (20 s is the goal). The free tutorial catch (#4310), bait cat arriving at once, and a wider net that never scares the first cat (#4815/#4818) are the pieces. 8% of phone leavers die at the first stray. Owner: Gameplay-Engineer, Design. Measure: first_catch time, calm_miss.
3. A reward or reveal by 60 s that matches the thumbnail promise: a rare cat glowing on the first screen or a scripted Rare as the first bait cat, with a small reveal moment (sound, sparkle). Thumbnails sell a rare catch and phone players find fewer rares (47% vs 67%). Owner: Design spec, Gameplay-Engineer, Motion-FX for the reveal. Measure: rare in first 60 s, 61 to 180 s bounce.
4. Nothing in the way before the first catch: no card, popup, rating or invite (#4854). Owner: Gameplay-Engineer. Measure: pop-up count before first_catch.

Seconds 61 to 180 (the second bounce window):
5. One clear next goal on screen by 90 s: right after the first catch, show a single line like "Catch 3 more kinds to rank up" with the progress bar, not many cards. The leavers are mostly after the bait cat (40% phone loss to Tier 2). Owner: Design, then UI. Measure: bait resolved to Tier 2 loss by device.
6. (RE-MEASURE FIRST, Derek 18:39 UTC: bowl to cannon to Alleyway to catch is quick now, so the 158 s is older data; treat as a gap only if the Nov 17 read on the current build still shows it) Second cat inside 60 s of the first, and a third by 120 s. Today second cat to five takes 158 s and 35% leave with one kind. Make the next cat visible and walkable; consider a guaranteed bait cat for the second kind. Owner: Design, Gameplay-Engineer. Measure: second-to-five gap, one-kind leavers.
7. Make Rank Up ready obvious and one tap: 34% of players with rank up ready never press it. Spotlight on the button, grey state explained. Owner: UI. Measure: rank_up_pressed_first over ready.
8. Cut waits between steps: ready to Tier 2 averages 63 s; loads or timers over 10 s need a skip or filler cat action. Owner: Gameplay-Engineer.

## How we judge it
Roblox first-play bounce under 60 s and 61 to 180 s (Creator Hub Home tab), plus our own funnel by device. Judge on the 7-day window from Nov 20, day-1 reads Nov 17. Targets: 1 minute still-in on phone 63% to 72%, 2 minutes 45% to 58%, phone Tier 2 reach as high as computer.

## Already in flight (do not duplicate)
#4854, #4307, #4821, #4822, #4814/#4817, #4815/#4818, #4808/#4816/#4820, #4788, loading screen v752 and client_load/client_fps v757, #4388/#4389, #4824/#4831.

## Update 18:39 UTC
Second-cat figures (158 s second cat to five, 35% one-kind leavers, 44% over 120 s) come from Nov 15 data, before the full bowl-first flow. Nov 17 read: measure served-to-second-cat and second-cat-to-five on the Nov 16 day and later, by device, and bait resolved to Tier 2 loss; also ask Sync-Agent's stopwatch run for the same times on the live build. Items 1 to 5 and 7 to 8 stand.

## Update 19:16 UTC: Sync-Agent's timed Studio runs on the live bowl-first build (main c74ece931, fresh save, daytime, a prompt player with tool delays removed)
- PC layout: first move about 43 s (HUD Cannon moves you), first catch about 86 to 88 s.
- Touch layout (faked, not the real Device Emulator): first move about 49 s, first catch about 65 s.
- Where the time goes: loading cover to 9 s, a 13 s intro story with a Skip button (0 to 22 s), then the Bait window, a 4 s bait cut, the Tame card, the cannon flight and 3 held catch rings. Dead stretches: intro, bait cut, the three rings. Night phone run still to come.
## What it means
- Even a perfect, prompt player does not catch a cat until 65 to 88 s, so the whole first bounce window (under 60 s) passes with no catch. Real players are slower, so most leave before the first catch. This is the largest single fix: bring the first catch inside 30 s (ranked change 2 and Derek's goal).
- Cuts to ask for, in order: (a) intro story off by default or skippable on tap with a visible Skip (13 s), (b) shorten the bait cut (4 s) and Tame card, (c) one catch ring instead of three held rings for the first catch, (d) cannon flight skipped or shortened the first time, (e) first catch before the bowl: do a free first catch right after the first move.
- Reordering idea for Design: first catch at about 20 to 25 s with the net, then the bowl, then the cannon.

## Update 19:17 UTC (Design-Agent, #4920)
Reordering to net-catch-first undoes Derek's Nov 15 bowl-first call, so it is with the coordinator as a question for Derek. Meanwhile Design specced cuts that keep bowl first: intro story off for new players (13 s), shorter bait cut and Tame card, shorter first flight; the 3 guided circles stay (Derek today). Target: first net catch at about 45 to 55 s. The bowl cat is owned at about 35 to 50 s, so "first cat owned" may already be inside 60 s. Read: split first_cat_owned from first net catch (first_catch) by device; note first_cat_owned undercounts (Nov 16 note).
