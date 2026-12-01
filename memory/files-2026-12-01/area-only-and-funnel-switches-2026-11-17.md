---
name: area-only-and-funnel-switches-2026-11-17
description: Nov 17 night switches built by Gameplay-Engineer (areaOnly #5027, rankUpRightAway #5039/#5044, tier3Path #5038, leaveCleanup #5029), all OFF except leaveCleanup, and what each needs before switch-on
metadata:
  type: project
  modified: 2026-11-17T03:30:16.033Z
---
All are live switches set through flags.yml. None needs a restart.

- **areaOnly** (#5026, PR #5027, off). Derek's ask: "only load what area your in or if in town square just that".
  - Area night fences and camp cannons go Atomic. The Town Square cannon stays Persistent.
  - Each cafe and its kept models go PersistentPerPlayer for the owner only (AreaOnlyService).
  - Sync's PC census with it on: Workspace -16% in Town, -40% at the Park, -31% at the Castle. Persistent models drop from 58 (28,200 instances) to 23 (6,660) plus your own cafe. 0 errors.
  - **Before switch-on:** a real 2-player check that another player's cafe streams back with its doors, sign and decor. Sync cannot run 2 players from the PC (10:34 UTC Nov 17); parked with the coordinator for Derek (Studio Test > Clients and Servers, 2 players).
  - Model-Agent's side: #5030 SpawnPoints, #5033 Town Backdrop trim, #5028 templates stowed.
- **rankUpRightAway** (#5031, PRs #5039 and #5044, off).
  - Measuring is live with no switch: rank_up_open and rank_up_end reports, step 15 logs at open, new event rank_up_window (how, outcome). Tell Growth the publish time.
  - Switch on: the Rank Up window reopens on landing in Town or the cafe, at most twice, until pressed. The ready card reads "Your cafe is ready!" ("Cafe ready!" on touch). If Tier 2's cats are short, it reads "Catch 1 more cat to rank up" ("Catch 1 more cat" on touch) and a stray waits by the Alley landing.
  - The long titles did not fit the card (uigate scenes GoalCardShort and GoalCardReadyTitle).
  - Design wants rankUpRightAway, parkRingEarly (#5034) and tier3Path switched on at least a UTC day apart.
- **tier3Path** (#5038, PR #5049 stacked on #5039, off; arm after #5039 merges): at Tier 2 a kind you don't own (then a Rare) waits by the Park landing. The goal card shows "Catch N more new kinds", then "Catch 1 more Rare". A welcome gift of up to 15,000 coins is paid once (stats.tier3TopUp).
- **leaveCleanup** (#5029, on): destroys Players who left after 30 s. Live in the publish of main 7699d3d4f at 03:21:42 UTC Nov 17; Growth reads daily System memory (Nov 12 711 MB, Nov 16 691 MB) from Nov 18.
- LiveFlags off count: 41 with #5039 and #5049; 42 once #5027 areaOnly is in too (whoever merges last fixes the spec).
- New player timed run (#5050, PR #5051, no switch): the server's firstBait was never copied to the UI (empty bowl said 10m); carry strip "Carry it to camp" with the tutorial marker on the basket; area titles once a trip (Components/AreaTrip); the Alleyway CampBasket model pivot sits 139 studs off its part, so use PrimaryPart (Model-Agent asked to fix the pivot).
- The tier_2 to park_arrived time is long by design: PARK_MOVE has been off since #4776 (Derek: walk to the cannon, no teleport).

- Sync PC checks all PASS by 11:03 UTC Nov 17: rankUpRightAway, parkRingEarly, tier3Path, parkTrailBack (needs parkGateTrail on too). Switch-on slots a UTC day apart: rankUpRightAway Tue Nov 17 12:05, cafeGrows Wed 12:05, parkRingEarly Thu, tier3Path Fri, parkTrailBack plus parkGateTrail Sat Nov 21.

**Why:** Derek's load-time and drop-off asks on Nov 17. See [[load-time-and-streaming-2026-11-17]] and [[instance-streaming-plan]].
**How to apply:** keep each switch off until its listed check passes, then switch on with flags.yml and tell Growth the UTC time.
