# Picnic Basket: who uses it and where Park players leave

Growth, Nov 20 2026, for issue #5572. Source: Creator Hub, funnel onboarding_v9 and custom events camp_extra and quit_have. Window: Nov 17 to 19 UTC (three full days, before the new start and before Rank Up became coins only). Counts are unique players.

## Headline

Most Park arrivals never touch the basket. About 23% of them collect it while at Tier 2 (346 of 1,536). On phones and tablets it is under 20%. So the basket is not what makes players leave: it is missing from the stretch where they leave. That stretch is the Park itself: 40% of arrivals never catch a Park cat and only 28% reach Tier 3.

## The Park stretch (onboarding_v9)

| Step | Players | Kept from the step before |
|---|---|---|
| Tier 2 | 1,762 | |
| Arrived in the Park | 1,536 | 87% |
| Saw the first Park ring | 1,422 | 93% |
| Started a Park catch | 1,294 | 91% |
| Caught a Park cat | 920 | 71% |
| Ready for Tier 3 | 529 | 58% |
| Tier 3 | 436 | 82% |
| Arrived in the Neighbourhood | 326 | 75% |

The two big drops are catch started to caught (374 players lost) and Park catch to ready for Tier 3 (391 lost). The second one is where the basket sits in a player's time.

## Basket use by device

| Device | Park arrivals | Collected the basket at Tier 2 | Share | Arrivals who caught a Park cat | Arrivals who reached Tier 3 |
|---|---|---|---|---|---|
| Phone | 779 | 140 | 18% | 53% | 24% |
| Tablet | 419 | 78 | 19% | 59% | 24% |
| Computer | 223 | 85 | 38% | 82% | 54% |
| Console | 104 | 42 | 40% | 70% | 25% |
| All | 1,536 | 346 | 23% | 60% | 28% |

The basket collectors are counted from the camp_extra event with tier 2, so a few are returning Tier 2 players from earlier days. Treat the shares as about right, not exact.

Collected at any tier in the three days: 514 players (Tier 2: 346, Tier 3: 85, Tier 4 and up: 125). Treat picked: cupcake 279, sandwich 195, lemonade 72. For comparison the Pond was collected by 231 players and Lost and Found by 161.

## What Tier 2 leavers were short of (quit_have)

Of sessions that ended at Tier 2: short of cat kinds 1,404 players, ready to rank up but did not 145, short of coins 67, short of a rarity 46. So before today, Tier 2 players left needing cats, not money.

This changed on Nov 20 13:30 UTC: Rank Up is now a coin amount only. From now on a Tier 2 player is short of coins, so a money boost that runs at once matters more than it did in these numbers, and the three picnic cats matter as fun and as income, not as a Rank Up need.

## What I could not measure

- Quits within 60 s of collecting the basket. Nothing logs it today: the quit events past Tier 1 say what a leaver lacked, not what they last touched. The events in #5572 (picnic_ready_seen, picnic_started, picnic_cat_caught, picnic_ended) fix that if picnic_started and picnic_ended carry the seconds played, and a leaver's quit event carries the seconds since their last picnic step.
- Players who walk up to the basket and do not collect. Only collects are logged.
- The Tier 2 "Unlocked!" perk card. It is not in tip_shown, so there is no shown or skipped count for it.

## Which chart Derek is likely reading

The onboarding_v9 funnel in Creator Hub (Analytics, Funnels). Its largest drop after Tier 2 is Park catch to ready for Tier 3 (42% lost), then catch started to caught (29% lost). His own list from Nov 20 6:38 AM ET says "10% park arrive, big loss before Tier 3", which is this stretch. There is no step named for the basket in any funnel.

## What this means for the rework

1. Reach comes first. Three of four Park arrivals never collect today, so the sign, wobble and glow that call the player are worth more than the prize.
2. Put it before the drop. The picnic should be ready the moment the player lands in the Park, so its cats are the first easy Park catches for the 40% who never catch one.
3. Phones and tablets are 78% of Park arrivals and collect half as often as computers. Test the walk-up ring and sign on a phone first.
