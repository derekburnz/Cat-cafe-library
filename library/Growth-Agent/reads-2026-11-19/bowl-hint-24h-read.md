# Bowl hint fix (#5443, bowlHintRetry): 24 hour read

Growth, Nov 20 2026 13:50 UTC. Source: Creator Hub funnel onboarding_v9 (unique players) and custom event step_time. The fix went on at 13:33 UTC Nov 19 on new servers.

## Result

Players who moved but never saw the bowl hint fell from 8.7% to 3.4%.

| Window (UTC) | Moved | Saw the bowl hint | Lost |
|---|---|---|---|
| Before: Nov 18 13:00 to Nov 19 13:00 | 549 | 501 | 8.7% |
| After: Nov 19 14:00 to Nov 20 13:00 | 586 | 566 | 3.4% |

The baseline written down on Nov 19 (last day to 11:00 UTC) was 10.0%.

## By device

| Device | Before | After |
|---|---|---|
| Phone | 8.6% (27 of 313) | 4.9% (10 of 205) |
| Tablet | 9.6% (16 of 166) | 2.4% (4 of 165) |
| Computer | 5.9% (2 of 34) | 0% (0 of 161) |
| Console | 9.1% (3 of 33) | 13% (6 of 46) |

More computer players joined in the after window. At the old device mix the after loss would be about 4.3%, so the mix explains under one point of the gain. Console did not improve, but 46 players is too few to call.

## By server age (step_time field 2 from #5444, Nov 19 and 20)

| Server age when the player joined | Moved | Reached bowl food |
|---|---|---|
| Under 60 s, switches not read yet | 26 | 29 |
| Under 60 s, switches read | 5 | 5 |
| 60 to 300 s | 18 | 18 |
| Over 300 s | 463 | 429 (7.3% lost) |
| No age field (servers from before the publish) | 474 | 468 |

The group the fix was for, players joining a brand new server, now loses nobody. They are about 5% of joins, which matches the size of the gain (about 5 points). There is no server age data from before the fix, so this is a fit, not a proof.

## Not sure of

- Other changes landed in the same day (bowlHintRetry, walkUpCarry, the intro removed at 11:48 UTC Nov 20, the order test from 03:10 UTC Nov 20 which moved half of new players to the catch first funnel). The 3.4% is only bowl first players after 03:10.
- This read ends at 13:00 UTC Nov 20. The new start went on at 13:28 UTC and its saves use onboarding_v10, where the bowl hint is no longer a first step. So this is the last read of this step.
