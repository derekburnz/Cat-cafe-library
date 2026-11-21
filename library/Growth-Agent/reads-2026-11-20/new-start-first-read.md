# New start: first read

Growth, Nov 20 2026, read at 17:50 UTC (12:50 PM ET). Creator Hub, unique players. New start saves are onboarding_v10 with custom field 3 "free", counted from 13:33 UTC. The first_five_v1 funnel counts from its go-live at 14:33 UTC.

## Headline

Too few players to call anything yet (51 joined in about four hours; only 2 in the first hour because new servers fill slowly). What the 51 show: the new start gets players to Rank Up ready much more often, but only about half of them press Rank Up.

## Numbers (51 new start players, all devices)

| Step | New start | Old start Nov 17 to 19 (of joined) |
|---|---|---|
| Rank Up ready | 35 (69%) | 52% |
| Tier 2 | 18 (35%) | 46% |
| Arrived in the Park | 14 (27%) | 40% |
| Caught a Park cat | 14 (27%) | 24% |
| Tier 3 | 11 (22%) | 11% |

Players who joined 14:33 to 15:30 UTC (2 or more hours to finish, so least cut off): 19 joined, 15 Rank Up ready, 7 Tier 2, 5 Park arrivals and Park catches, 4 Tier 3.

The step that costs players is Rank Up ready to Tier 2. Old start: 88% of Rank Up ready reached Tier 2. New start: 18 of 35 (51%); in first_five_v1 it is 37 ready, 20 pressed Rank Up, 20 reached Tier 2 (54%). After Tier 2 they do well: Park arrival to Tier 3 is 11 of 14 (79%) against 28% before, helped by the Park catch fixes.

Still playing (playtime_v1, free saves, 51 joined): 1 minute 73% (old 71%), 2 minutes 51% (54%), 5 minutes 31% (28%), 10 minutes 22% (16%). The last few joiners cannot have reached 5 or 10 minutes yet, so these are low estimates.

By device (joined, Tier 2): phone 21 and 8, tablet 13 and 3, computer 14 and 5, console 2 and 1. Too small to compare.

## first_five_v1 (since 14:33 UTC, 52 loaded)

Loaded 52, first move 49, first catch 41, first cat home 40, three catches 39, Rank Up ready 37, Rank Up pressed 20, Tier 2 20, cannon glow shown 20, Park flight 19, Park arrival 19, Park catch 19, Park cat home 18, Tier 3 ready 18, Tier 3 Rank Up pressed 14, Tier 3 11. After the first catch nobody drops until Rank Up. Catch started to first catch is 100% (41 of 41); loaded to first catch is 79%.

## What I could not confirm

- Seconds to first catch: GE's free_start event averages 53 seconds (tablet 61, computer 25; phone and console too few). The goal was 10 seconds. I do not know whether the clock starts at join or at load. Ask GE.
- Whether "Rank Up ready" is logged before a player has the coins (Rank Up is coins only since 13:30 UTC). If so, the 49% who do not press are short of coins, not unwilling. GE can check from the quit events.
- First bait scene after baitCutQuick: skipped 16 of 41 players after 13:50 UTC (39%), against 1,223 of 1,696 (72%) on Nov 18 and 19. It is not near zero because many servers still run the build from before the 13:37 UTC publish; the next restart should fix that.
- The first hour (13:33 to 14:33) ran without the goal chip and stall glow, so it is not a fair read (only 2 players).
- rankTapLook (16:33 UTC), askClean (17:25) and other look changes came after most of these players.

## Next

Re-read Nov 21 at 11 AM ET with the full Nov 20 day. By then the number of new start players should be several hundred if the server share grows. The first thing to check is Rank Up ready to Tier 2 and why half do not press.

## GE's answers (17:38 UTC)

1. rank_ready is already funded: it logs only when Rank Up has no blocker, and with coins only the coins are the need, so the 17 who did not reach Tier 2 had the coins and did not press Rank Up (or left first). firstCatchCoins tops up the coins on the first catch since 16:38 UTC. rankDimTwo (dim and arrow on the Tier 2 Rank Up until it is tapped) went on at 16:58 UTC and is aimed at exactly this gap. READ rank_ready to tier_2 from 18:43 UTC (spotHeld made the dim hold; rankDimTwo alone was 16:58). The 51 players above are mostly before it.
2. The seconds to first catch clock is the server's join time (PlayTime.seconds), not the client's game load, so loading time on phones and tablets counts (tablet 61 s against computer 25 s). spawnAlley (#5618, since 17:07 UTC when published) lands night first sessions in the Alleyway and should trim the slow tail.
3. Bait scene skips: servers keep the build they started with until they empty and only Derek calls restarts. Read only sessions that began after 14:33 UTC, knowing a few old servers may linger, or wait for the next restart.

## Rank Up split, read 21:30 UTC (17:30 ET), new start saves (onboarding_v10, field 3 free)

| Joined in window | Joined | Rank Up ready | Tier 2 | Ready to Tier 2 |
|---|---|---|---|---|
| 13:33 to 18:43 UTC (before spotHeld) | 96 | 65 | 36 | 55% |
| 18:43 to 20:58 UTC (after spotHeld) | 47 | 31 | 20 | 65% |
| All | 117 | 82 | 47 | 57% |

first_five_v1 after 18:43: 43 loaded, 30 first catch, 30 Rank Up ready, 19 Rank Up pressed (63%), 18 Tier 2. Of those at Tier 3 ready, 11 ready and 9 pressed.

The after side is better (65% against 55%) but it is 31 players, and its latest joiners had not finished when I read, so 65% is a floor. Windows are by event time, so a player ready before 18:43 who ranked after it counts on the after side; treat the split as rough. The after window excludes everything after the 20:57:53 UTC restart (Creator Hub shows 0 so far). rank_ready_left has no rows yet (it logs only for sessions that end after 19:41 UTC and Creator Hub is lagging).
