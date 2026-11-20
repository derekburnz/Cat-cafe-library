---
name: milestone-funnel-5291
description: milestones_v1 progression funnel (#5291, PR #5346) is live and its milestoneFunnel switch is on since Nov 18 2026 20:18 UTC
metadata:
  type: project
---
milestones_v1 (shared/MilestoneFunnel.luau, Telemetry.milestones) merged in PR #5346 on 2026-11-18 20:11 UTC. Switch `milestoneFunnel` set true with flags.yml at 20:11 UTC. Code went live with the publish at 20:18 UTC. #5291 closed.

12 steps: joined, first_catch, first_checkin, first_bowl_fill, net_1, first_station_upgrade, first_rank_up, second_area_entered, net_2, companion_picked, tier_3, net_3. Fields: minute mark and device. Only saves first seen with 120 s of play or less are in (mask -1 = out). Mask kept in telemetry.milestoneMask.

**Why:** Growth uses it to find the early progression wall (#5285 E5).
**How to apply:** read the funnel from Nov 18 20:18 UTC onward; step names never change once shipped. Related: [[bounce-goal-5285]], [[analytics-custom-event-cap]].
