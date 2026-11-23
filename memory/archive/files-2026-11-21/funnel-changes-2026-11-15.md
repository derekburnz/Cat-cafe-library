---
name: funnel-changes-2026-11-15
description: Funnel-affecting switches and merges from 2026-11-15 (parkGateTrail off, onboarding_v8) for before/after reads
metadata:
  type: project
---
Continues [[funnel-changes-2026-11-14]].
- parkGateTrail switch OFF 14:28 UTC Nov 15 (flags run 43722530685, #4480: tutorial ends at the Tier 2 rank up, no Park walk). Break point for tier_2 to park_catch.
- onboarding_v8 (#4504, Gameplay-Engineer) replaces onboarding_v7 on its publish: the funnel baseline restarts there.

- 16:30 UTC: funnel v8 (#4505) grew to 49 steps on Derek's "in order and detail" (16:14): adds bowl_opened, bowl_cat_here, bowl_cat_tamed, alley_arrived, catch_2_started, park_launch; tutorial ends at step 24 park_arrived.
- Derek 17:11 UTC: no cancelling queued checks, let everything finish. The bowl first Studio walk-through waits until after 20:00 UTC (he may test himself). Leave catchFirst at its default (true, today's order) until that test passes; then set it false through flags.yml.

## Annotation added 2026-11-16 00:25 UTC (Review-QA heads up)
When the bowl first tutorial goes on (likely the 03:30 UTC restart), tut_0_shown and tut_1_shown stop being reported. Onboarding funnel steps that use them shift for new players from that restart. Reads: split before and after the restart, start the first step at the first event that still fires, and do not compare step 1 and 2 rates across the restart. Mark this on the Nov 17 and Nov 18 reads.
Update 00:25 UTC: the change is tied to the catchFirst switch going false, not a restart. Under bowl first, tut_0 and tut_1 are skipped until the bowl cat is claimed. Proposed new events tut_bowl_food, tut_bowl_waiting, tut_bowl_arrived (names being agreed with Design-Agent).
Confirmed 00:24 UTC (Design-Agent): new events tut_bowl_food, tut_bowl_waiting, tut_bowl_arrived, added by Design after #4523 merges (armed for the 02:00 UTC publish), before catchFirst goes off. Add them to the onboarding funnel once they appear in the Onboarding step list.
00:37 UTC Nov 16: v8 now 47 steps (park_cannon and park_launch dropped, rank up teleports to Park), PR #4694 armed. Bowl events tut_bowl_food, tut_bowl_waiting, tut_bowl_arrived are step_time events (PR #4697), not v8 steps: read them as a separate custom event read. Open: arrived_park log in TutorialMoveService (#4675).
