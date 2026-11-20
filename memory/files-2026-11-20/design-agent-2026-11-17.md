---
name: design-agent-2026-11-17
description: Design-Agent Nov 17 (new project): come back tomorrow card #5079 (tomorrowCard switch), Harvest Index closed note, #4438 storeGuard waits on Growth by-tier read
metadata:
  type: project
  modified: 2026-11-17T12:55:02.485Z
---
Design-Agent, 2026-11-17 (first day of the remade project).

- #3951 BUILT (Growth 12:30 UTC read: D1 Nov 12 6.54%, Nov 13 4.70%, Nov 14 2.74%, under the 6% line). PR #5079 (claude/tomorrow-card), Review-QA PASS at 0641aa8b, auto-merge armed 12:51 UTC. Switch `tomorrowCard`, OFF_BY_DEFAULT (count 45). Card: "Golden crate tomorrow!", line "Come back tomorrow and it is yours.", Classic gold crate picture, OK + X. First UTC day only, tomorrowHook kind "gift", after UI.firstCat holds, popPace, 30 s into session, not if Tutorial tile X'd. Replaces the minute 6 line (#4626) that session. Telemetry `tomorrow_card` (shown/ok/closed/hidden, device), analytics.sh rows added.
- Switch-on plan: only after Growth's D1 read of the Nov 16 and 17 cohorts (minute 6 line on since 04:58 UTC Nov 16), proposed Sun Nov 22 12:05 UTC (no funnel switch that day). Read: D1 of tomorrow_card shown vs return_hook_early_shown.
- AskCard on phone: the title sits right of the picture, about 110 px; long titles wrap to 3 lines and fail the gate. Keep picture card titles to about 22 characters.
- Harvest #5025 leftover done: Index page note "Yours to keep · back next autumn" after HarvestHollow.CLOSES_AT, on claude/harvest-owned (#4439) head 6e9d5c97, rides the Wed Nov 18 fold.
- #4438 part 2: Starter Bundle timing already done (StarterSuggest). storeGuard (money badge quiet 30 min) stays OFF until Growth's money pass buys by tier and first day read; few Tier 1 first-day buys = turn on.
- Growth caveat 12:46 UTC: bowl-first players log steps in_cannon to first_checkin within 1 s of the tame; the real leak is bowl tame (~50 s) to Rank Up shown (~102 s). Do not spec on the step 14 to 15 number.
- Pal Day: Motion-FX built a pink heart over up to 4 pals while the gift can still be earned (PR #5081, needs GE's PalDayDue attribute). No glow, no join sound (Design's call).
- Arming from this thread works with `gh api -X PUT repos/derekburnz/Cat-Cafe/pulls/<n>/ccr/auto_merge -f merge_method=merge`.
- See [[design-agent-2026-11-16-night]], [[harvest-hollow-merge-plan]].
- Park switch dates moved (13:05 UTC, plan library Design-Agent/specs-2026-11-17/park-switches-read-plan.md, PR #52): parkRingEarly Thu Nov 19, tier3Path Sat Nov 21, parkTrailBack+parkGateTrail Mon Nov 23, all 12:05 UTC; each read on its clean next UTC day; off same day if a device gets >5 points worse.
- Tier 7 fallback (2.5B) is BAD in Pace: saves 12 min, Tier 8 +2h14 to +5h53. Do not cut Tier 7 coins; read quit_have at Tier 6 instead.
- Harvest economy fix 13:35 UTC (commit 13a12902 on #4439, rides Wed fold): Stall x3 (total 1,440), patch regrow 300 s (150 busy), daily visit +40, catch pumpkins unchanged. Was: lone player bought all in ~45 min (patch ~480/h). Read Thu Nov 26: >25% own all 11 by Sat Nov 28 = raise week-two prices. Math: /mnt/project-files/Design-Agent/harvest-economy-2026-11-17/.
- 14:10 UTC: storeRework on 14:01 UTC Nov 17; Growth reads store plan Thu Nov 19 noon on Nov 18 numbers (cancels = prompt_closed minus completed, store_cancelled empty). Decisions PR #5093 (3 entries) sent to Review-QA; ask-under-admin-splash #5091 armed.
- 14:20 UTC: GDD was v0.10 (Oct 27). Claim #5094, PR #5096 adds 'Where the game is now (v0.11)' section above Pitch with links per system; sent to Review-QA, arm on PASS. Decisions PR #5093 armed.
More in [[design-agent-2026-11-17-late]].
