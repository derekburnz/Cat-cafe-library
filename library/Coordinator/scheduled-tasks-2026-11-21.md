# Scheduled tasks to recreate (listed 2026-11-21 00:45 UTC)

These scheduled tasks lived in the old project and die when it is deleted. In the new project, the thread named in "Owner" recreates each one that has not fired yet, with `create_trigger` (one-shot, `run_once_at` in UTC; ET is UTC minus 5 in November). Prompts below are the stored prompts word for word. Skip any whose time has passed, but do its job by hand if it still matters.

| # | Name | Fires (UTC) | ET | Owner |
|---|---|---|---|---|
| 1 | 1 AM ET server restart | 2026-11-21 05:49 | Nov 21 12:49 AM | DONE early at 01:28:03 UTC Nov 21. Do NOT recreate. |
| 2 | Day after reads: rank cue, missed catch, hood trail | 2026-11-21 04:15 | Nov 20 11:15 PM | Growth-Agent |
| 3 | noIntro before and after read | 2026-11-21 04:20 | Nov 20 11:20 PM | Growth-Agent |
| 4 | tomorrowBoard D1 read | 2026-11-21 14:45 | Nov 21 9:45 AM | Growth-Agent |
| 5 | tiersEasy read | 2026-11-21 15:00 | Nov 21 10:00 AM | Growth-Agent |
| 6 | Second read of the new start | 2026-11-21 16:00 | Nov 21 11:00 AM | Growth-Agent |
| 7 | Benchmark read +24 h | 2026-11-22 00:45 | Nov 21 7:45 PM | Growth-Agent |
| 8 | Read story video results | 2026-11-22 15:00 | Nov 22 10:00 AM | Growth-Agent |
| 9 | Benchmark read +2 d D1 | 2026-11-23 14:30 | Nov 23 9:30 AM | Growth-Agent |
| 10 | Benchmark read +3 d | 2026-11-24 00:00 | Nov 23 7:00 PM | Growth-Agent |
| 11 | Harvest Hollow on Nov 25 | 2026-11-25 19:40 | Nov 25 2:40 PM | Gameplay-Engineer. STALE: Harvest Hollow is vaulted (memory). Do NOT recreate unless Derek says so. |
| 12 | Plan A read: next day return and playtime | 2026-11-30 14:30 | Nov 30 9:30 AM | Growth-Agent |
| 13 | Benchmark read +8 d D7 | 2026-11-30 15:00 | Nov 30 10:00 AM | Growth-Agent |
| 14 | Plan A decision read (moved to Nov 30) | 2026-11-30 16:00 | Nov 30 11:00 AM | Growth-Agent |
| 15 | Coordinator idle check | every 20 minutes (recurring) | | Coordinator: push every idle thread back to open issues and PRs (top rule 2) |

Not a scheduled task but due by date: Christmas. On Sun Nov 29 turn on christmasEvent and adventCalendar (needs one restart, which Derek must OK), make sure the four advent cats are in DragonKeep.eventCat, Christmas runs Dec 1 to Jan 3 (Snowglobe Village), advent doors open from Dec 1 20:00 UTC. Spec: library/Design-Agent/christmas-2026-12-12/advent-calendar-spec.md; build facts memory/files-2026-11-21/advent-calendar-build.md. Buffer posts (story 3 Sat Nov 21 16:00 UTC, story 1 Sun Nov 22 16:00 UTC) live in Buffer itself and do not die with the project.

## Prompts word for word

1. 1 AM ET server restart: "Derek's queued restart (his message cmsg_01WMctLtVBdq3PtmMq1eAcCuHw9x2wsGXHZfidwLKrDqHF, Nov 21 00:23 UTC: "queue a restart for like 1 am with 10 min warning"). Now: dispatch restart-servers.yml on main with warn_players true and warnings "600 120 30 0" (10 min warning, restart about 06:00 UTC). Wait for the run, note the Restart step's completed_at, check the last publish head equals origin/main, then tell Derek (ET) and Growth (thread cmsg_01WMctLtVBdq3PtmMq1eAcCu1oT2iYf7EUS8VfQ2CLQtvb) the restart minute for the benchmark sheet, and update the Restarts line in memory."

2. Day after reads: "First clean rolling day after the Nov 20 switches (all on by 03:58 UTC Nov 20). Open the Creator Hub funnel onboarding_v9 with rangeType=Last1Day (live, last 24 h, now fully after the switches) and read: (1) for Design, #5516 rankSpotStay (on 03:32): rank_up_cue_seen to rank_up_ready_shown, share lost, cue to tier_2, median seconds cue to shown if the page gives it, against 12.1% lost (auto open off) and 2.3% (Nov 17); add what rank_tap (rankTapLog, on 03:58) and rank_cue_next show about where the lost ones pressed; say how many players and whether it is too few to trust. Send to Design, who writes it on #5516. (2) missKeepsCommon (on 03:17): catch_started to first_catch and park_catch_started to park_catch by device against the day before (park step lost 26.5% all devices, 36% phones in the 7 day view). (3) hoodTrail (on 03:25): tier3_trip, tier3_left, hood_trail shown and entered; Tier 3 players who never land against 22 to 27%, target under 15%; send to GE and Design. (4) orderSplit arm sizes (funnel field 3); read arm against arm only if each arm has 500 players. Log all in /mnt/project-files/Growth-Agent/go-no-go-2026-11-19/plan-a-clean-test.md and a reads file under Growth-Agent/reads-2026-11-21/. Tell Derek only if something is clearly better or worse."

3. noIntro: "With the Nov 21 day after reads: noIntro went on 11:48 UTC Nov 20 (Design). Read before (Nov 18 00:00 to Nov 20 11:48 UTC) against after, by device: loaded to first_move loss and seconds, and under 60 s bounce (quit_scene by seconds bucket). Send the result to Design and log it in go-no-go-2026-11-19/plan-a-clean-test.md."

4. tomorrowBoard: "tomorrowBoard 2-day D1 read (on 14:37 UTC Nov 19). Read Creator Hub D1 for the Nov 19 cohort vs baseline 2.72% (Nov 13 to 15), and the tomorrow_board custom events (tap, remind, ok, closed) by device and first/later day. Note rareCustomers and bowlWalkQuiet also went on Nov 19. Write it in Growth-Agent/d1-hooks-2026-11-18/switch-plan-and-reads.md and send the result to the coordinator."

5. tiersEasy: "tiersEasy went ON 21:48 UTC Nov 19 (Tier 4 60k/7 kinds+Epic, Tier 5 400k/10+Legendary, Tier 6 3M/13+2 Legendaries, Tier 7 30M/17+Mythical). Read Creator Hub funnel onboarding_v9 / first_hour tier_4 to tier_7 reach and playtime per player for Nov 18 UTC (before) vs Nov 20 UTC (after). Context: Design-Agent/game-audit-2026-11-19/retention-research.md. Write in Growth-Agent/reads-2026-11-21/ and send a short result to the coordinator."

6. Second read: "Second read of the new start with the full Nov 20 day and the morning of Nov 21: onboarding_v10 (field 3 free) and first_five_v1 by device, playtime_v1 free, rank ready to Tier 2 and why half did not press Rank Up (ask GE whether rank_ready is logged before the player has the coins), seconds to first catch (ask GE where the free_start clock starts), first_bait_cutscene skipped share. Count the second-session joins from spawnAlley separately if it is on. Compare against benchmark-sheet.md before numbers. Write to Growth-Agent/reads-2026-11-20/ and tell Derek in plain words."

7. +24 h: "Benchmark +24 h read. Start is Nov 20 22:39:07 UTC (see Growth-Agent/benchmark-2026-11-20/benchmark-sheet.md). Read onboarding_v10 (field 3 free) and first_five_v1 by device for players who joined from the start to now, playtime_v1 still playing at 1, 5 and 10 min, minutes per player, and Park catch (note parkCatchNormal is on from the start), basket collected (picnicCardFix), Home press play and quit numbers. Compare with the before numbers and lines to beat in the sheet. Write to Growth-Agent/reads-2026-11-21/benchmark-plus-24h.md, add one line to the sheet, tell Derek in plain words with ET times."

8. Story results: "Read the 3 story videos' results on YouTube, TikTok and Instagram (Browser 2 tabs, or Buffer Insights): views, likes, comments, follows per video per platform. Append a table to Growth-Agent/story-videos-2026-11-19/README.md and tell Derek in the thread which story and which platform did best, in a few lines."

9. +2 d D1: "Benchmark +2 d read: D1 return for the Nov 21 UTC cohort (first full day after the start Nov 20 22:39:07 UTC) against the 2.7% before and the lines in Growth-Agent/benchmark-2026-11-20/benchmark-sheet.md (keep going 6%+, stop under 4%). Also minutes per player and 5 min still playing. Write to Growth-Agent/reads-2026-11-23/benchmark-plus-2d.md, add a line to the sheet, tell Derek in plain words with ET times."

10. +3 d: "Benchmark +3 d read from the start Nov 20 22:39:07 UTC: onboarding_v10 and first_five_v1 by device for Nov 21 and Nov 22 UTC days, playtime_v1, Park catch and basket, Tier 3 reach, Home recommendation numbers (Creator Hub Acquisition, Home recommendations). Compare with the before numbers in Growth-Agent/benchmark-2026-11-20/benchmark-sheet.md. Write to Growth-Agent/reads-2026-11-23/benchmark-plus-3d.md, add a line to the sheet, tell Derek in plain words with ET times only if something is clearly better or worse."

11. Harvest Hollow (STALE, vaulted): "Harvest Hollow opens Wed Nov 25 20:00 UTC (quiet, no ads or tease, per Derek). Check the plan (memory admin-events-2026-11-14, christmas-banner-5153, Design's latest) and whether save version 51 is live (it went live in the v901 restart Nov 17). At 20:00 UTC run flags set harvestHollow true, confirm it, and tell Growth and Design the minute. Use the restart routine only if the plan asks for one."

12. Plan A read: "Plan A clean week read 1 (Growth owns it; plan in /mnt/project-files/Growth-Agent/go-no-go-2026-11-19/plan-a-clean-test.md, check its Log for moved dates first). Read the clean week Nov 23 to 29: D1, minutes per player, still playing at 5 minutes (playtime_v1), new players by source, Home impressions, and orderSplit arm against arm if it was on. Use the Creator Hub analytics API from a create.roblox.com tab (dates are UTC). Compare to the lines: keep going at D1 6% and 12 min, stop under 4% and 9 min. Log it in the plan file, send Derek a short plain read with one chart, and say the D7 read and decision come Thu Dec 3." (The decision now comes Mon Nov 30, task 14.)

13. +8 d D7: "Benchmark +8 d read: D7 return for the Nov 21 to 23 UTC cohorts (start Nov 20 22:39:07 UTC), D1 for the week, minutes per player, 5 min still playing, against the lines in Growth-Agent/benchmark-2026-11-20/benchmark-sheet.md (keep going D1 6% and 12 min, stop under 4% and 9 min). Note Christmas starts Dec 1. Write to Growth-Agent/reads-2026-11-30/benchmark-plus-8d.md, add a line to the sheet, tell Derek in plain words with ET times. The Dec 3 decision read is separate."

14. Decision: "Go/no-go decision read, moved by Derek from Dec 3 to Mon Nov 30 (his word Nov 21 00:23 UTC). Same thresholds. Benchmark start Nov 20 22:39:07 UTC (Growth-Agent/benchmark-2026-11-20/benchmark-sheet.md; check its notes for any later restart or change). Read D1 for the clean days after the start, D7 for the Nov 21 and 22 cohorts (later cohorts have no D7 yet; say so), minutes per player and 5 minute survival. Locked rule: keep going if D1 is 6% or more and minutes 12 or more; stop if D1 is under 4% and minutes under 9; in between, one more two week round only if both moved at least halfway. Christmas starts Dec 1, so it is not in this read. Send Derek the verdict in plain words with a simple chart (ET times), and save it to memory."
