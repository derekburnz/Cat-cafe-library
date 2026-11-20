# Noon read, 12:05 UTC Nov 18 (Growth-Agent)
Source: Creator Hub Funnels, onboarding_v8, Last 1 day (about 12:00 Nov 17 to 12:00 Nov 18 UTC), by device. Daily analytics still delayed; funnels are live.

## rankUpRightAway (on 12:22 UTC Nov 17): v8 step 14 first_checkin to 15 rank_up_ready_shown
| Device | 14 | 15 | Churn now | Baseline | Change |
|---|---:|---:|---:|---:|---:|
| All | 436 | 353 | 19.0% | 25.2% | -6.2 pts |
| Phone | 217 | 171 | 21.2% | 27.3% | -6.1 |
| Tablet | 115 | 96 | 16.5% | 25.9% | -9.4 |
| Computer | 84 | 70 | 16.7% | 21.6% | -4.9 |
Better on every device, still above the 10% target. The window mixes rankUpRightAway with the Nov 17 tutorial switches (cannonCue, parkRingEarly, tier3Path, firstRankLock), so this is the stack's effect, not one switch.

## Park, the biggest leak (v8 18 park_arrived, 19 park_catch, 20 tier_3)
| Device | Park | Park catch | Tier 3 | Lost park to catch | Lost catch to Tier 3 |
|---|---:|---:|---:|---:|---:|
| Phone | 122 | 62 | 33 | 49% | 47% |
| Tablet | 65 | 36 | 8 | 45% | 78% |
| Computer | 53 | 47 | 33 | 11% | 30% |
Tablets reach the Park catch but almost never reach Tier 3 (8 of 36). Phones lose half at the Park catch itself. Mostly before parkFirstEasy (04:18) and parkRankPoint (04:17), so the after read is Nov 19.

## Tier 6 to 7 (ladder #5056)
Single digits in a 1-day window (computer tier_6 6), too few for the 40% call. Moved to a 7-day window on Nov 20.

## Pal friend vs alone D1/D7 baseline
Not in a funnel; needs the pal_join custom event split, which the delayed daily data does not have yet. Moved to the Nov 20 read with the palDay A/B (palDay split from Nov 19 00:00 UTC).

## Owed Nov 19 (Design ask 12:02 UTC Nov 18), with the 04:15 UTC netTiers read
Phone and tablet, Park to Park catch split into: Park pad landing, first net_swing, first catch try started, first bolt, quit with a stray in reach vs none loose. Give the full 24 h and the hours after 05:00 UTC Nov 18 only (after parkFirstEasy 04:18). Send to Design-Agent.

## Owed reads added 12:38 UTC Nov 18 (from GE)
- areaWhole on 12:37 UTC (servers v938+, older servers at the 20:00 restart). Performance only: from Nov 19 read phone and tablet crash rate, leave rate and client memory before against after.
- #5211 bowl trail and cannon ring wait, merged in v938 with no switch: bowl_opened from 12:31 UTC on new servers is its read (Thu noon after read).
- nextGoalBeat on 14:45 UTC: read new_kind_trail next to next_goal_tap cats.
- Overlap caution: areaWhole, #5211 and nextGoalBeat all land Nov 18 12:31 to 14:45 UTC.
- 15:36:47 UTC upgradesInstant on (Upgrades buys show at once). 15:36:52 UTC promptsAfter5 on (#5251: no notify, favourite or event prompts before 6 min of play). Read event_rsvp shown/going and notify asks before vs after 15:37; Cat Follower event card starts 16:00 so event_rsvp also shifts to the Christmas event then.
- 15:31 UTC all servers v947 (#5238 partner square, catFollower).
- 15:50:10 UTC townRings on (Town Square walk-up rings always show, smaller; camps none). tameCannonPoint and parkLead still off pending #5277.
- nextGoalBeat moved to 17:51 UTC (was 16:30), may move later; GE sends the exact minute.

## Switch times (16:30 to 17:00 UTC Nov 18)
- harvestHollow off 16:47:49 (vaulted, #5286)
- v955 restart 16:43:39 to 16:54:30
- tameCannonPoint on 16:59:02, parkLead on 16:59:23
- nextGoalBeat moved to 19:01
- Detail page thumbnail A (One Catch Net) saved first 17:00

## More switch times (Nov 18 evening)
- kingCatInfo on 18:45 UTC (cosmetic only).
- tier4Easy on 19:01 UTC (flags run 44376014682): Tier 4 asks 250K plus Epic or better, was 400K plus Legendary. Read Nov 19 19:01 and Nov 20: tier_3 to tier_4 time and Tier 3 leavers, one day before vs one day after.
- rankUpSteps on 21:00 UTC (planned).
- milestones_v1 funnel (#5291, PR #5346, switch milestoneFunnel, off until turned on): new accounts only (2 min play or less on first save). Steps carry play minutes and device. net_1/net_2/net_3 = Net upgrade levels (first buy, 200k Tier 3, Tier 5). Companion step = companion_picked. Creator Hub showed 22 named funnels at 19:33 UTC, no cap shown. Read two days after the switch, then send Design-Agent the first step under 60%.
- Correction (Design-Agent 20:13): tier4Easy and kingCatInfo only reached all servers with the v969 restart, done 20:12 UTC. Use 20:12 UTC Nov 18 as their on minute.
- milestoneFunnel live from 20:18 UTC Nov 18 (publish of #5349). Read two days from then.
- rankUpSteps on 21:01 UTC Nov 18 (flags run 44397052208, on v969). On minute for Rank Up reads.

## 04:15 UTC Nov 19: netTiers and Park split read deferred
Creator Hub has no hourly view (Explore is Days or Weeks only), and Nov 18 daily data has not landed: a custom Nov 18 day shows 40 phone users in catch_attempt against 2,166 on Nov 17, and Explore DAU stops at Nov 17. Funnels say "Data last updated Nov 18, 9:00 PM". So the hour windows Design asked for can't be cut, and a full Nov 18 day comes later. Moved to the 13:30 UTC check: Nov 17 (before) against Nov 18 (after, includes 00:00 to 03:37 pre-switch) by device, from catch_attempt, onboarding_v8 park and tier steps and Explore custom events. onboarding_v9 is too new for a before.

## 12:20 UTC Nov 19: areaWhole performance read (phone and tablet)
Source: Explore, daily by platform (no hourly view). Nov 18 is half after areaWhole (12:37 on v938+, all servers from 20:00), so this is a first look, and #5211 (12:31) and nextGoalBeat (14:45) overlap.
| Metric | Phone Nov 17 | Phone Nov 18 | Tablet Nov 17 | Tablet Nov 18 |
|---|---:|---:|---:|---:|
| Client memory (avg) | 1.106 GB | 1.060 GB | 1.204 GB | 1.225 GB |
| Client crash rate | 0.40% | 0.00% | 0.00% | 0.00% |
| Out of memory exits | 3 | 3 | 0 | 0 |
Week before (Nov 12 to 15): phone memory 1.30 to 1.46 GB, tablet 1.35 to 1.53 GB, tablet crash rate 2.3% to 3.9%. No sign areaWhole hurt phones or tablets. Tablet memory is up 2% (noise level). Crash counts are tiny, so Nov 18 zero is low sample. Leave rate per device is not in Creator Hub daily metrics; the Nov 19 full day (lands about Nov 20) is the clean after.

## 12:20 UTC Nov 19: D1 for Nov 16 and 17 cohorts
Not landed. ForwardD1Retention by platform stops at the Nov 15 cohort (phone 2.10%, tablet 4.18%, computer 3.82%, console 2.48%). Nov 13 to 15 phone D1 1.55% to 2.10%. Nov 16 and 17 cohorts move to the Nov 20 read with rankUpRightAway and Tier 6 to 7 (7-day window), as already planned. tomorrowCard compare starts after its Sun Nov 22 12:05 switch.

## 22:55 UTC Nov 19: tier4Easy one-day read (on minute 20:12 UTC Nov 18) and rankUpSteps early signs (on 21:01 UTC Nov 18)
Source: Creator Hub Funnels, by user, all devices. After = onboarding_v9 Last 1 day, data to 4:00 PM ET Nov 19 (about 21:00 UTC Nov 18 to 21:00 UTC Nov 19). Before A = onboarding_v8 custom day Nov 17 (v8 stopped logging after that; v8 has no rows for Nov 19). Before B = onboarding_v9 Last 7 days minus the last day (v9 start to about 21:00 UTC Nov 18; by-user windows overlap a little, so B flatters "before"). Custom single days in v9 are still thin (Nov 18: 86 joined, Nov 19: 64) because daily data lags, so they were not used. Custom day URLs need minTime and maxTime in ms (startDate/endDate are ignored).

### tier4Easy (Tier 4 asks 250K plus Epic or better, was 400K plus Legendary)
| Window | tier_3 | neighbourhood_arrived | neighbourhood_catch | tier_4 | Tier 3 to 4 | Tier 3 leavers | catch to Tier 4 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Before A, v8 Nov 17 | 194 | 151 (77.8%) | 139 (92.1%) | 100 | 51.5% | 94 (48.5%) | 71.9% |
| Before B, v9 earlier days | 265 | 201 (75.8%) | 190 (94.5%) | 155 | 58.5% | 110 (41.5%) | 81.6% |
| After, v9 last day | 178 | 130 (73.0%) | 116 (89.2%) | 97 | 54.5% | 81 (45.5%) | 83.6% |

Read: no measurable gain at Tier 3 to Tier 4. 54.5% after sits between the two befores (51.5% and 58.5%), and with 180 to 265 players a side the noise is about 5 points either way. Once a player has caught in the Neighbourhood, 82 to 84% reach Tier 4, so the price is not the wall. The wall is earlier: about 1 in 4 Tier 3 players never arrives in the Neighbourhood (22 to 27% in every window), and that did not move.
Time from tier_3 to tier_4: not readable today. It needs the rank_up custom event (value = lifetime minutes, field = tier) by day, and Nov 19 daily data has not landed. Owed at the Nov 20 read. The after window for tier4Easy alone closes at 21:48 UTC Nov 19, when tiersEasy changed Tier 4 again (60k, 7 kinds with an Epic).

### rankUpSteps early signs (v9, steps 24 to 27)
| Window | rank_up_cue_seen | rank_up_ready_shown | rank_up_pressed | tier_2 | cue to Tier 2 |
|---|---:|---:|---:|---:|---:|
| Before, v9 earlier days | 1,318 | 1,275 (lost 3.3%) | 1,214 (lost 4.8%) | 1,180 (lost 2.8%) | 89.5% |
| After, v9 last day | 684 | 601 (lost 12.1%) | 595 (lost 1.0%) | 585 (lost 1.7%) | 85.5% |

Read: after rankUpSteps the loss moved to the step before the card. 12.1% of players who saw the cue never got rank_up_ready_shown (3.3% before). Those who do see it now press and finish more often (lost 2.7% against 7.4%), but the net from cue to Tier 2 is 4 points worse (85.5% against 89.5%, about 2.6 standard errors). Other switches landed in the same day (tier3Easy, walkUpCardWait, shieldNoBump and more), so this is a sign and not proof. Worth a look by Design or GE at what stops the card from showing. Sent to Design-Agent 22:56 UTC Nov 19.

### 02:35 UTC Nov 20: Rank Up cue to card, autoRankUp or rankUpSteps (Design ask for #5516)
Creator Hub has no hourly cut, so the 14:27 UTC Nov 18 minute (autoRankUp off) can't be isolated. Closest clean before: onboarding_v9 custom day Nov 17 (564 joined, autoRankUp on, rankUpSteps off).
| Window | rank_up_cue_seen | rank_up_ready_shown | rank_up_pressed | tier_2 | cue to Tier 2 |
|---|---:|---:|---:|---:|---:|
| Nov 17 day, auto on | 302 | 295 (lost 2.3%) | 271 (lost 8.1%) | 264 (lost 2.6%) | 87.4% |
| v9 start to 21:00 UTC Nov 18 (mixed) | 1,318 | 1,275 (lost 3.3%) | 1,214 (lost 4.8%) | 1,180 (lost 2.8%) | 89.5% |
| Last day to Nov 19 (auto off, rankUpSteps on) | 684 | 601 (lost 12.1%) | 595 (lost 1.0%) | 585 (lost 1.7%) | 85.5% |
Read: this fits autoRankUp going off. With the window opening by itself almost everyone got the card and 8% never pressed; with it off 12% never open the card and nearly everyone who opens it presses. The mixed window's 3.3% is about what 6.5 hours of a 12% loss inside a 1.3 day window would give. Net cue to Tier 2 is 85.5% now against 87.4% on Nov 17, a 2 point gap that is inside the noise (about 2.4 points standard error). rankUpSteps' own share can't be separated. Sent to Design-Agent.
