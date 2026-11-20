# Park read, Nov 20 12:10 UTC (Growth)

Funnel onboarding_v9, whole UTC days, players per step by device. Wed Nov 18 against Thu Nov 19. This is not a clean test of one switch: dozens of switches went on from Nov 18 23:07 UTC through Nov 19 (parkFirstEasy, parkRankPoint, walkUpRetry, tier3Easy, tiersEasy and more), and the read plan of Nov 17 was overtaken. Read it as "the Park on Nov 19 against Nov 18".

## Park landing to first Park catch (park_arrived to park_catch), share lost
| Device | Nov 18 | Nov 19 | Change |
|---|---|---|---|
| Phone | 47.8% (469 to 245) | 47.4% (213 to 112) | flat |
| Tablet | 43.2% (229 to 130) | 39.8% (128 to 77) | 3 points better |
| Computer | 21.5% (93 to 73) | 18.2% (99 to 81) | 3 points better |
| Console | 35.2% (54 to 35) | 24.1% (29 to 22) | better, few players |
| All | 42.6% (852 to 489) | 38.1% (473 to 293) | 4.5 points better |

No device got 5 points worse, so nothing to switch off. The phone target (under 25%) is far away.

Where phones lose them on Nov 19: landing to ring seen 8.5% (213 to 195), ring seen to catch started 9.2% (195 to 177), **catch started to caught 36.7% (177 to 112)**. Computers lose 10% at that last step (90 to 81), tablets 29.4% (109 to 77). The Park problem on touch is the catch itself, not finding the cat. Same picture as #5496.

## Guard: Park catch to Tier 3, share lost
| Device | Nov 18 | Nov 19 |
|---|---|---|
| Phone | 60.0% (245 to 98) | 42.9% (112 to 64) |
| Tablet | 64.6% (130 to 46) | 44.2% (77 to 43) |
| Computer | 30.1% (73 to 51) | 37.0% (81 to 51) |
| All | 57.5% (489 to 208) | 42.7% (293 to 168) |

15 points better overall, which fits tier3Easy and tiersEasy going on Nov 19. Computers read 7 points worse on about 80 players, so treat that as noise until a second day.

Tier 2 to Park landing: 15.1% lost on Nov 18 (1,003 to 852), 9.7% on Nov 19 (524 to 473).

## Baseline for noIntro (on 11:48 UTC Nov 20): loaded to first_move, share lost
| Device | Nov 18 | Nov 19 |
|---|---|---|
| Phone | 2.9% (1,205 to 1,170) | 5.9% (509 to 479) |
| Tablet | 3.6% (604 to 582) | 6.4% (312 to 292) |
| Computer | 5.3% (188 to 178) | 7.9% (191 to 176) |
| Console | 5.3% (132 to 125) | 2.9% (70 to 68) |
| All | 3.5% (2,140 to 2,066) | 6.1% (1,091 to 1,024) |

Note: the funnel shows a smaller loss before the first move (3 to 6%) than the quit_scene event suggested (487 quits tagged intro_start in 2.5 days). The funnel is the trusted count; quit_scene seems to keep the intro_start tag for some players who leave later. The case for noIntro rests on the 37% skip rate, and the before and after will be read on these funnel steps.

## How this was pulled
Creator Hub analytics gateway, metric FunnelUserTotalCount, granularity none, breakdown FunnelStep, filters FunnelName onboarding_v9 and Platform (Phone, Tablet, Computer, Console), one UTC day per query. Steps: 2 loaded, 4 intro_started, 5 intro_done, 6 first_move, 27 tier_2, 28 park_arrived, 29 park_ring_seen, 30 park_catch_started, 31 park_catch, 32 tier_3_ready, 33 tier_3.

## Next reads
The tier3Path (Nov 22) and park trail (Nov 24) reads in the old plan are dropped: the freeze is off and the start is being rebuilt (#5533). Day after reads continue daily instead.
