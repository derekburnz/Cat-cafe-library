---
name: design-agent-2026-11-15-dropoff
description: Second cat and Tier 2 drop-off research (Derek 02:01 UTC Nov 15): causes found, fixes #4388/#4389/#4385, switches rankFirst and checkInCalm, the read to run Nov 16
metadata:
  type: project
  modified: 2026-11-15T02:33:56.219Z
---
Derek 2026-11-15 02:01 UTC: "still the drop off at second cat and tier 2 upgrade seems to be huge ... do some deep research". Write-up: /mnt/project-files/Design-Agent/dropoff-2026-11-15/second-cat-and-tier2.md.

Findings:
- Most numbers Derek sees are the OLD Tier 2: easier Tier 2 (3 kinds, $1,500, #4199) reached every server only at the 22:00 UTC Nov 14 restart, and Roblox data lags a day. First clean read: Nov 15 data, the 10:17 UTC Nov 16 analytics run. Nov 13 baseline: bait cat to Tier 2 lost 31%, first job to second cat 18%; Tier 2 reach phone 37%, PC 51%.
- After the bait cat, StuckGoal took the goal card and strip for 120 s and sent players to the Alleyway, where RankSpot never shows. And any touch outside the rank spotlight after 2 s put it away for good (a phone's thumbstick touch).
- First check-in at the Alleyway camp: the bowl ask, the waiting stray beacon and call, two toasts, the catch card and the Grand Opening strip and prize all land within seconds.

Fixes (all default-on kill switches, so no LiveFlags OFF_BY_DEFAULT count race):
- #4383 issue / #4388 PR (Design-Agent): switch `rankFirst`, shared/RankFirst. Stuck cat goal waits while a Tier 1 cafe can rank up after the tutorial; strip "Rank up! Tap YOUR GOAL"; a press rests the spotlight 20 s, the third press puts it away. Passed review, armed 02:30 UTC.
- #4384 issue: switch `checkInCalm`. GE #4385 one check-in toast; Design-Agent #4389 Grand Opening strip and prize toasts wait for tutorialStep 5, phone bowl line "Tap Bowl, then Use on Kibble"; Motion-FX: waiting stray beacon waits during the bowl step.

- Nov 14 read (mixed day, Growth 03:45 UTC): bait to Tier 2 lost 56% (phone 67%); ready_first 225, pressed_first 124, spotlight shown 65. #4388 also fixed: cannon WRAP_UP_HINT gave way to the rank line (4cf2cf604, QA Studio pass). 343 leavers had 3+ kinds, only 50 ready: coin-short. Next lever if the Nov 15 read agrees (3+ kinds coin-short leavers >100/day): one-time bait cat top-up to $1,500 behind its own switch (pick), else Tier 2 at $1,000. Asked Growth for that cut.

- #4246 (Today's Deal, no potions) merged 05:53 UTC Nov 15. The dev-products `set` batch (deal_1..4 fromFile, renames Roblox prompts) must wait until a restart has moved ALL servers to the new build (Sun 20:00 UTC update restart), so an old server never sells potions under a new name. Then: batch `3731165229|fromFile=deal_1;3731165237|fromFile=deal_2;3731165246|fromFile=deal_3;3731165258|fromFile=deal_4`.

**Why:** the Nov 16 read decides whether the Tier 2 price or the second cat route needs more.
**How to apply:** ask Growth for rank_spot shown/closed by device, rank_up_ready_first to rank_up_pressed_first, quit_have at Tier 2, second cat by route, split at 22:00 UTC Nov 14 and at each fix's live time. Related: [[funnel-changes-2026-11-14]], [[design-agent-2026-11-14-night]].

Live: #4388 rankFirst and #4389 checkInCalm went live 07:14 UTC Nov 15 (publish of main b94374262, new servers only, no restart); clean "after" from the 20:00 UTC restart. Harvest HUD button #4398 (HarvestLogic.hudShown, LiveFlag_harvestHollow) armed 07:43 UTC; next Design-Agent Harvest pieces: arch sign states (tag HarvestArch) and Feast Pie board (tag HarvestBoard).
Feast Pie board contract (GE 08:48 UTC Nov 15): ReplicatedStorage HarvestPieSlices (0-8), HarvestPieCount, HarvestPieGoal (25,000); PlayerState.harvest.helped; board attribute HarvestNotes = JSON [{userId, note}] newest last, max 12, note 1-6; texts in shared/HarvestSave.NOTES; remote PinHarvestNote(note 1-6), 10 s limit, in area while open. Board face and note picker built: PR #4435 (stacked on GE #4401, Screens/ThankfulBoard, ThankfulNotes, Components/ThankfulLogic); ships with GE's stack.
Late station pictures and the #4103 way in: [[design-agent-late-station-pictures]].
