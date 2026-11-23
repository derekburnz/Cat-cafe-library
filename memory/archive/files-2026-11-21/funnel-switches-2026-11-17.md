---
name: funnel-switches-2026-11-17
description: Off-by-default funnel switches built Nov 17 night (rankUpRightAway #5032, parkRingEarly #5035, parkTrailBack #5047, fxOneAdded) and the rule to stagger them a day apart
metadata:
  type: project
---

Built 2026-11-17 02:40 to 03:00 UTC (Derek asleep, sleep mode):
- `rankUpRightAway` (#5031): GE builds the Rank Up reopen and "1 more cat" goal; Motion-FX #5032 adds one goal card glow and the rankUpReadyChime when RankUpReady turns 1. Targets onboarding_v8 step 14 to 15 (27 to 29% churn).
- `parkRingEarly` (#5034, PR #5035): the Park-first ring on the nearest free stray 12 s into each Park visit (was 90 s, once a session), held 90 s, until the first Park cat. Targets step 18 to 19 (29%, phones 37%, PC 7%; phone step time about 434 s).
- `parkTrailBack` (#5045, PR #5047): the Park paw trail rested at 120 s and only came back after 20 s standing still, so walkers lost it; with the switch a rest also ends after 30 s. Logs park_trail_back. Targets step 17 to 18 (12% never reach the Park, phones 16%). GE adds the LiveFlags key.
- #5032 and #5035 merged 03:19 UTC Nov 17 (switches still off). Small-phone admin strip fix #5041 merged 03:31 UTC (no switch).
- All three switches are read as `LiveFlag_<key> == true` in client code, so they stay off even before a LiveFlags key exists.
- `fxOneAdded` (#5022): halves the Park landing frame on PC; on after Sync's eye check.

**Why:** Design-Agent asked to stagger switch-ons so Growth's before/after split can tell them apart.
**How to apply:** turn parkRingEarly, rankUpRightAway and parkTrailBack on at least one UTC day apart, and tell Growth the minute each goes on. See [[load-time-and-streaming-2026-11-17]] and [[funnel-changes-2026-11-15]].

Switch-on order agreed with Design-Agent (06:59 UTC Nov 17): rankUpRightAway Tue Nov 17 no earlier than 12:00 UTC (after Growth's 10:30 and 12:00 baseline reads) and only after Sync's Studio look passes; skip Wed Nov 18 (Harvest fold and restart); parkRingEarly Thu Nov 19; tier3Path Fri Nov 20. Send Growth and Design the exact minute each goes on.

UPDATE 2026-11-17 13:00 UTC (Design-Agent read plan, library Design-Agent/specs-2026-11-17/park-switches-read-plan.md; schedule table updated, library a50518a): cafeGrows Wed Nov 18 and parkRingEarly Thu Nov 19 unchanged; tier3Path moves to Sat Nov 21 12:05 UTC; tomorrowCard (#5079) Sun Nov 22 12:05 UTC; parkTrailBack plus parkGateTrail move to Mon Nov 23 12:05 UTC. This wins over the dates above.
