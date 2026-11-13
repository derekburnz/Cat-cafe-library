# Daily read Nov 13 10:50 UTC: prep

Source: the scheduled analytics run at 10:17 UTC (days 14, today left out, so the newest day is Nov 12 UTC).
Parse: `python3 parse.py <log> <out>` (scratchpad copy in Growth-Agent notes), then the steps below.

What the run can show
1. Launch day Nov 12 UTC (update at 22:00 UTC): joins, playtime, D1 for Nov 11 only (early, small). No D7 (Derek: too early).
2. onboarding_v6 and first_hour_v3 for Nov 12: last full day of the old funnels. Report bait loss without the rescue step.
3. Intro split (intro_on vs intro_off) Nov 12. #3795 changes intro_on from its restart, so mark this as the "before".
4. Launch features from 22:00 UTC Nov 12 (two hours of Nov 12 only): trait_roll by rank (odds changed at 02:42 Nov 13,
   so Nov 12 is the old odds), badge_awarded metOwner, chip_picked, Mouse Dash plays and prizes, rummage bin rolls.
5. Store: launch gift caveat, 100 golden fish to new accounts 22:03 Nov 12 to 02:42 Nov 13, so golden fish spend and
   store visits run high for that window.

What waits for the Nov 14 run (and later)
- First onboarding_v7 and playtime_v1 numbers (v7-funnels.py is ready and tested).
- Before/after for table start (#3679, ~04:00 UTC Nov 13), touchCatchReach (03:34) and parkGateTrail (03:37):
  compare Nov 13 against Nov 12 at the matching v6 and v7 steps (first_table will read near 100% after the change).

Format for Derek: one PNG plus at most five lines, answer first. Money numbers go to key-stats-private only.
- #3815 after read: Nov 14 UTC data (Nov 15 run), #3824 card on every server after the Friday restart.
- #3772 return gift: D1 return of the Nov 13 cohort (switch on 06:05 UTC Nov 13) against Nov 11 and 12.

## rarity_v1 (#3878, live with secretCats at 22:00 UTC Nov 13)
First full day is Nov 14 (Nov 15 run). Reading notes from Review-QA: found_common is about everyone (the starter cat is in every Index), so read the steps from found_rare_plus down. Steps can come from bought or gift cats (Starter Bundle's Sprinkles and other spare cats), not only catches. Each session re-logs steps; FunnelUserTotalCount counts a player once.
