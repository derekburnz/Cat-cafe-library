---
name: gameplay-engineer-2026-11-17-pm
description: Gameplay-Engineer Nov 17 afternoon: Bellhop stand at Tier 2, Let go server block, return-day 50/50s, onboarding_v9, areaOnly on
metadata:
  type: project
  modified: 2026-11-17T15:42:26.928Z
---
Follows [[gameplay-engineer-2026-11-17]].

- areaOnly ON in every server 15:21 UTC Nov 17 (Sync 2-player pass; owner-keeps-own-cafe path untested in Studio because test ids are negative).
- Let go: client button gone since #4863 (merged 23:35 UTC Nov 16). Old servers still showed it until a restart. #5115 makes BaitService accept "tame" only.
- Derek's main goal (Rank Up ready at first Alleyway catch): the free Bellhop cat was Tier 2's third cat and skipped the Alleyway. #5118 puts BellhopStand at Tier 2 in StationTiers.BY_TAG (StarterCat.locked / NEEDS_TIER). Sync passed the fresh-save walk on iPhone. Spec guard #5113.
- #5122: SpotlightGuide clears an existing glow first (the dim was missing after X), and RankSpot.words gives Tap/Click/Select.
- Return-day 50/50s #5119 (shared/ReturnAB): tomorrowCard floor(id/2)%2 from firstDay 20775 (Nov 18), palDay floor(id/4)%2 from 20776 (Nov 19). Off group gets no card or gift. Event ab_return.
- onboarding_v9 #5123: 56 steps, field telemetry.cleanV9Step, moments read off custom events (Onboarding.cleanFromCustom). v8 not logged after it. Tell Growth the live minute.
- Design asks still open: CodesCat = 2 in StationTiers (check the intro shot uses hasCodesCat), #5112 station cut trigger (Motion-FX #5116 contract StationUnlockCut.play(newTier, done)), Town 195k instances with streaming on (Persistent or Atomic model?).
- 16:05 UTC: Derek "merge all harvest prs today ... behind a switch". Fold pushed to #4382 (claude/harvest-service) at 57db75c7d = owned e6e2fd555 + board 88d0a21a3 + main 8bfe228c. VERSION kept at 50 (Review-QA pick A); a version 51 PR must ride a restart before Nov 25. LiveFlags.spec 47. Full suite 6026 pass. After merge: flags set harvestHollow false (flags.sh only knows main's keys), close #4397 #4401 #4420 #4428 #4433 #4439 #4435 as folded. #4763 asked of Model-Agent: tablesSpread switch. #5118 and #5124 touch the same StationTiers lines: the second to merge needs a main merge.
- 16:27 UTC #4382 Harvest fold merged; harvestHollow set false 16:28 (log OFF everywhere). #5126 version 51 retargeted to main, unarmed, rides a restart before Nov 25 (Closes #4251). Publishes: v878 15:59 (#5113 #5115 #5116 #5118), v879 16:09 (#5119 #5123, onboarding_v9 + 50/50 live), v880 16:18 (#5122 #5121). main LiveFlags.spec = 47; #4763 and #5128 each need a bump. Stray weld net-burst fix (#4601) handed to Model-Agent.
- 16:41 UTC v882: whole tutorial batch live (incl #5124 Codes Cat Tier 2, Harvest fold off). #5132 stream radius 384 (Sync PASS: Town client instances -25%) armed. #5135 gamepad leftovers (#5129) armed. Cat bodies on demand NOT worth it: only base walking bodies (134, ~13.4k inst, ~7%) still reach clients; Work, most Sit, and Gold (goldTone on) already stowed in ServerStorage (AssetRegistry.stowServerOnly/stowGoldTwins). Posted on #4601. Restart routine reminder 19:40 UTC.
- 18:20 UTC: main 2f1984fb (#5130 merged) publishing; newest published v891 area (6a9fa19e). #5128 still open/armed. Final build match check at 19:39.
- 20:05 UTC: restart NOT done (Derek away). Build to restart onto: v896 (19:59 UTC, main e595b413, incl #5128 stationCut trigger, #5130/#5138 strayWalkSlow). On coordinator's relay of Derek's restart: tell Growth the minute (it reads CCU before/after), run events.yml admin "hunt" then "bowl", then flags set stationCut true. Container can't reach games.roblox.com; Growth reads CCU in Chrome.
- 20:21 UTC: Derek: "for future updates don't wait for me and make sure its on time". STANDING: GE restarts itself via publish.yml on main (Published, restart_servers true, warn_players true; adds 10 min warnings) on schedule, Growth reads CCU before and after. Restart of 20:21 run 44168351144. #5141 firstRankLock (off) up for Review-QA.
- 22:11 UTC: restart onto v901 (main 81cb0a54, save version 51, #5126 Harvest save). Live since then on all servers: firstRankLock (#5141), cafeGrows, tablesSpread, strayWalkSlow, palDay (Derek "switch on everything today"), stationCut. Christmas Event id 3056428113926947439 in Config.UpdateEvents (#5145). Deleted the now pointless cafeGrows, tier3Path and strayWalkSlow scheduled flips. harvestHollow stays off until Nov 25.
