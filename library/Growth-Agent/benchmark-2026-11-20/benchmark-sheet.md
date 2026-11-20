# Benchmark: the start line for the game from here

Growth, Nov 20 2026. Derek, 10:33 AM ET: "once all across the board is clear we will mark that as the benchmark start for the last hope of the game".

## Benchmark start

**NOT STAMPED YET.** The coordinator says when every PR and issue is done. Then this line gets the minute (UTC and ET), the place version, and the list of switches on at that minute. Everything after that minute is "after". Nothing below changes.

## What we measure, and the lines to beat

These are the same lines as the go or no-go review (Growth-Agent/go-no-go-2026-11-19/go-no-go-review.md). Decision day stays Thu Dec 3.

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
5. Thu Dec 3: the keep going or stop read.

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
