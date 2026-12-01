# Design #5645 reads (Nov 22 20:20 UTC), Nov 21 UTC day (first whole day after parkCatchNormal)

Creator Hub gateway, funnel first_five_v1 by device, tier3_trip custom event. Small numbers on console.

## 1. tier3_left by furthest stop: NO DATA
tier3_left and rank_ready_left have logged zero users on every day since their switches went on (checked Nov 18 to 22). tier3_trip logs fine (40, 60, 52 users a day), so the switches are on but the events sent when a player leaves never arrive. Most likely they fire after the player has left, when Roblox no longer records an event for that player. GE fix: log the "left" state on the next step the player still takes (or flush it on a heartbeat), not on PlayerRemoving.

Stand in from tier3_trip (Nov 21, all saves): cannon_open 49, picked 46, landed 44, refused 1. first_five_v1 had 139 reach Tier 3 that day. So about two out of three Tier 3 players never open the cannon in that session, and of those who open it 90% land. The leak is before the cannon, not inside the trip.

## 2. Rank Up ready to pressed, by device (rank_ready to rank_tapped)
| | All | Phone | Tablet | Computer | Console |
|---|---|---|---|---|---|
| Tier 2 press | 82% (349/424) | 87% (124/142) | 75% (114/151) | 85% (71/84) | 85% (35/41) |
| Tier 3 press | 81% (152/188) | 88% (59/67) | 72% (44/61) | 83% (34/41) | 82% (14/17) |
Tablet is about 12 points behind the others at both Rank Ups. Worth a tablet look at the Rank Up button (size and place on a tablet screen).

## 3. Park catch started to caught, by device
| | All | Phone | Tablet | Computer | Console |
|---|---|---|---|---|---|
| Nov 21 | 89% (232/260) | 87% (78/90) | 91% (81/89) | 90% (46/51) | 88% (23/26) |
| Before (v9, Nov 17 to 19) | 71% | 65% | 70% | 88% | 75% |
The touch gap is closed: phones and tablets are within 3 points of computers (goal was within 10). parkCatchNormal worked.
Also: Tier 2 to Park arrived is 83% (287/345), and Park arrived to catch started 91%.

# Nov 23 UTC day (read Nov 24 03:10 UTC), folded events
leaveLogFold has been on since 21:03 UTC Nov 22, and eventFold since 21:12. Every host is filtered by field 1.

## 1. Tier 3 leavers by furthest stop (tier3_trip left_*)
- 11 in total: left_cannon_open 6, left_none 4, left_picked 1, left_refused 0.
- By device:

| Furthest stop | Phone | Tablet | Computer | Console |
|---|---|---|---|---|
| left_cannon_open | 2 | 1 | 1 | 2 |
| left_none | 1 | 0 | 2 | 1 |
| left_picked | 0 | 0 | 1 | 0 |

- The same day's trip steps: welcome_shown 111, cannon_open 83, picked 70, landed 67, welcome_caught 46. About 120 new saves reached Tier 3 that day.
- Only 11 leaves were logged, so most Tier 3 leavers still log nothing; the fold catches only a few. Too few to rank stops.

## 2. Rank Up ready leavers (session_end field 2)
- 1_funded: 17 (phone 8, tablet 5, console 4, computer 0).
- 1_short: 0.
- Other Tier 1 leavers (plain 1): 77.
- So about 1 in 5 Tier 1 leavers had the 1,500 coins and did not press.

## 3. Picnic cats and the start cannon
- picnic_started: cat_1 38, cat_2 7, cat_3 1. Only 1 in 38 who got a blanket cat stayed for the third, which is the guaranteed Rare.
- start_cannon (free_start cannon_*): 0 on Nov 23.

## 4. tabletRankBig: Rank Up ready to pressed (first_five_v1, new saves)
| | Tablet | Phone | Computer | Console |
|---|---|---|---|---|
| Tier 2, Nov 21 | 81% (233/288) | 88% (228/260) | 85% (133/156) | 81% (52/64) |
| Tier 2, Nov 23 | 86% (83/96) | 88% (95/108) | 95% (54/57) | 74% (23/31) |
| Tier 3, Nov 21 | 77% (92/119) | 88% (113/128) | 85% (62/73) | 89% (24/27) |
| Tier 3, Nov 23 | 79% (37/47) | 95% (53/56) | 95% (18/19) | 87% (13/15) |

- Note: re-read today, the Nov 21 counts are larger than the Nov 22 read (tablet 81% and 77%, not 75% and 72%). Both days above come from the same query.
- At the Tier 2 press, tablet went from 7 points behind phone to 2 points behind, which is a gain of about 5. At the Tier 3 press, tablet is still about 16 points behind, on 47 players.
- Computer rose by a similar 10 points on small numbers, so part of the tablet gain may be day-to-day noise.

## 5. Spawn (for GE): free_start spawn_*
- spawn_alley 258 (89%), spawn_gone 32 (11%), spawn_left 1, spawn_alley_retry 0, nothing else. joined was 334.
- spawn_gone by device: unknown 25, console 3, phone 2, computer 1, tablet 1.
- So 25 of the 32 misses have no device yet when they log, which means they log before the client reports its device.

## Nov 25 UTC day, FULL (re-read Nov 29 16:50 UTC; replaces the Nov 26 partial read)
The day is complete. It was just small, because ads ended on Nov 24: daily active users were 594 on Nov 22, 418 on Nov 23, 312 on Nov 24, 56 on Nov 25 and 34 on Nov 26. All numbers here are tiny, so treat them as direction only.
- Picnic: picnic_started cat_1 15, cat_2 4, cat_3 0. cat_2 per cat_1 is 27%, against 18% on Nov 23 (38/7/1). The numeric field 1 values (10, 2, 8, 9, 3, 4, 7) are picnicCount, not cat steps.
- catch_finish calm_miss: 20 of 913 (2.2%), against 255 of 4,409 (5.8%) on Nov 23. Grades: purrfect 416, nice 231, great 209, bolt 37.
- tier3_path: 1 event all day (field 1 coins_picnic, field 2 pc). onboarding_v10 step 9 (park_catch): 18 players (joined 23, Tier 3 12). Still under the 20 Park catch bar, so there is no verdict on tier3_path.
- PR #5721 (the coin-read fix) was published at 01:10 UTC Nov 25 and only runs on servers started since then.
