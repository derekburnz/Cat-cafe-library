# What keeps new players past minute 5 (Design-Agent, Nov 22 2026)

Issue #5645. Sources: Growth's Nov 21 day read (`Growth-Agent/reads-2026-11-22/nov-21-day-read.md`, 549 new saves), the Nov 20 first read, a pace run of main (3ba2cd460) with every tier switch that is live, and the live switch list (flags show, 15:38 UTC today).

## Short answer

Players do not leave at minute 5 because of a wall. They leave a little at every step, and most of them are gone before Tier 3. The one step that got worse since the new start is the Park: since Park cats went back to the normal circle (parkCatchNormal, Nov 20 22:39 UTC) and Tier 3 rose to 25,000 coins, a Park arrival reaches Tier 3 55% of the time, against 79% on the Nov 20 first read (small sample). That is the biggest lever we can pull without a new system.

## Where the players go (per 100 who joined, Nov 21)

| Minute (pace run) | Step | Left | Lost here |
|---|---|---|---|
| 0 to 1 | joined to first catch | 78 | 22 |
| 1 to 2 | first catch to Rank Up ready | 77 | 1 |
| 1 to 2 | Rank Up ready to Tier 2 | 60 | 17 |
| 2 to 3 | Tier 2 to Park arrival | 47 | 13 |
| 3 to 4 | Park arrival to first Park catch | 37 | 10 |
| 4 to 6 | Park catch to Tier 3 | 26 | 11 |
| 5 | still playing | 31 | |
| 5 to 10 | Tier 3 onward (Neighbourhood trip) | 19 at 10 min | 12 |

- Each step after the first catch loses 20 to 30% of whoever is left, whatever the step is. Every extra step is another chance to leave.
- Still playing at 5 minutes (31%) is about the players at Tier 3 (26%) plus a few still in the Park. So "past minute 5" mostly means "reach Tier 3 and keep going".

## What changed in the Park

| | Nov 20 first read (easy Park catches, Tier 3 10k) | Nov 21 (normal catches, Tier 3 25k) |
|---|---|---|
| Park arrival to first Park catch | 14 of 14 (100%) | 37 of 47 (79%) |
| Park arrival to Tier 3 | 11 of 14 (79%) | 26 of 47 (55%) |

The first sample is tiny and two changes landed together, so the size is uncertain. The direction is clear: one in five players who reach the Park never catches a cat there. Derek's #5637 rule stands (no slow one-shot circle in the Park). Live now: parkFirstEasy is off, parkFirstCalm is off, missKeepsCommon is on (a missed Common stays put).

## After Tier 3 the climb is quick

Pace run, every live tier switch on (model player, 20 runs, median and middle half):

| Tier | Median | Middle half |
|---|---|---|
| 3 | 5 min | 5 to 11 min |
| 4 | 10 min | 7 to 14 min |
| 5 | 17 min | 14 to 21 min |
| 6 | 22 min | 20 to 28 min |

A rank every 5 to 7 minutes, so coins are not the wall after Tier 3. The trip to the Neighbourhood is the step there (Growth Nov 19: 22 to 27% of Tier 3 players never land; those who catch there reach Tier 4 82 to 84% of the time). hoodTrail (goal line and paw prints to the cannon) is on.

## What I would do, in order

1. **Park first catch with wider bands (switch parkFirstEasy, already built, now off).** The Alleyway's 1.2 wider bands stay on until the player's first Park catch. It is the normal circle and the normal ring, so it is not the one-shot catch Derek removed. A switch flip, no build. It changes the benchmark mid read, so it needs Derek's yes. Recommended.
2. **A new kind waits at the Neighbourhood landing (new switch hoodWelcome, GE).** The Park's tier3Path already does this: a stray of a kind the player does not own waits near the camp landing. Same rule for the first Neighbourhood landing at Tier 3. Toast "A new kind is nearby". Normal catch, nothing free. Gives the trip a reward the player sees in the first 10 seconds there.
3. **No new D1 work.** D1 follows session length (GameAnalytics: 4 to 6 minute sessions 6.2%, 7 to 12 minutes 7.9%). Away money, Daily Treat, daily gifts, tomorrow board and the return moment are all live. Longer first sessions are the D1 lever.

## Reads I asked Growth for

- tier3_left by furthest stop (cannon opened, picked, landed) since Nov 21.
- rank_ready_left since Nov 21: the 17 lost at Rank Up ready, by device.
- Park catch started to landed by device since parkCatchNormal.

## Not in scope

Tier prices, night closing, new shops or currencies, restarts.
