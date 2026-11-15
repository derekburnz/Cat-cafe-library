# Tier ladder inputs for #4192 (Growth-Agent, 2026-11-15)

Source: analytics run 60 (Nov 8 to Nov 14, 7 whole UTC days), clean funnel onboarding_v7, players per step. Cohort funnel: players who joined late in the week had less time to climb, so Tier 5 to 7 are undercounts.

## Players per step, all devices
| Step | Players | Lost from previous tier | Kept from Tier 2 |
|---|---:|---:|---:|
| first_bait_resolved (end of tutorial) | 1180 | | |
| tier_2 | 654 | 45% | 100% |
| park_catch | 543 | | |
| tier_3 | 360 | 45% | 55% |
| neighbourhood_catch | 284 | | |
| tier_4 | 167 | 54% | 26% |
| woods_catch | 151 | | |
| tier_5 | 98 | 41% | 15% |
| sewer_catch | 82 | | |
| tier_6 | 42 | 57% | 6.4% |
| desert_catch | 38 | | |
| tier_7 | 16 | 62% | 2.4% |
| ruins_catch | 13 | | |

Tier 7 reach: 16 of 2283 joiners (0.7%), 16 of 654 who reached Tier 2 (2.4%).

## By device (tutorial end, then Tier 2 to 7)
| Device | tutorial end | T2 | T3 | T4 | T5 | T6 | T7 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Computer | 245 | 175 | 115 | 62 | 36 | 15 | 6 |
| Phone | 449 | 218 | 118 | 47 | 27 | 14 | 7 |
| Tablet | 351 | 173 | 77 | 32 | 18 | 6 | 1 |

## Play time when each tier came (step_time, average seconds of play)
| Step | Seconds | Minutes |
|---|---:|---:|
| tier_2 | 428 | 7.1 |
| tier_3 | 1475 | 24.6 |
| tier_4 | 2684 | 44.7 |
| tier_5 | about 3320 (computer new-player leavers only, thin) | about 55 |
| tier_6, tier_7 | too few rows (tier_7 has 1 to 6 players per device) | |

The proposed target (Tier 7 within about 3 hours of play) is not the problem by itself: the few who get there arrive around the 1 hour mark on computer. The problem is that 97.6% of Tier 2 players never get there.

## Where the stall sits inside each tier
The area's first catch comes easily; the loss is between that catch and the next rank up:
- tier_3 360 -> neighbourhood_catch 284 (21% lost) -> tier_4 167 (41% lost)
- tier_5 98 -> sewer_catch 82 (16%) -> tier_6 42 (49%)
- tier_6 42 -> desert_catch 38 (10%) -> tier_7 16 (58%)
So the gate is the coin and kinds bill for the next tier, not reaching the area.

## Full cat slots (slots_full, players who hit full slots, by tier, all players not just new)
Tier 1: 1763, Tier 2: 1121, Tier 3: 783, Tier 4: 412, Tier 5: 225, Tier 6: 96, Tier 7: 46. Full slots are common at every tier, which caps kinds owned unless players sell or buy slots. Worth counting in the kinds needs.

## Missing need of leavers above Tier 2 (quit_have field 3, #4189, rows still thin)
Leavers named by the first need they were short of for the next tier:
| Next tier | kinds | rarity | coins | ready |
|---|---:|---:|---:|---:|
| Tier 3 | 31 | | 2 | 4 |
| Tier 4 | 10 | 4 | | |
| Tier 5 | 2 | | 3 | |
| Tier 6 | | 2 | 6 | |
| Tier 7 | | 1 | 3 | |
Read: Tier 3 and 4 stall on kinds of cat (with full slots common, see above); Tier 5 to 7 stall on coins and rarity. These rows only started with #4189, so the 3 day read after it ships stays the one to plan on; I will rerun it Nov 17 with the #4307 read.
