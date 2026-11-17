# Drop-off re-read, Nov 15 UTC data (analytics run 43849544193, pulled 10:31 to 10:48 UTC Nov 16). Growth-Agent.

## Answer
Tier 2 at 1,500 coins closed about half of the coins gap, not all of it. Keep the #4624 earlyKindBonus switch off for now and re-read Nov 17 with the full Nov 16 day (first full day with the second cat fixes). One day is a thin base for flipping a reward switch.

## Leavers before Tier 2 by coins share of the Tier 2 cost (1,173 leaver rows; was 1,520 rows Nov 8 to 14)
| Share of cost held | Nov 15 | Nov 8 to 14 |
|---|---:|---:|
| under 25 percent | 461 (39 percent) | 1,151 (76 percent) |
| 25 to 50 percent | 241 (21) | 134 (9) |
| 50 to 75 percent | 124 (11) | 70 (5) |
| over 75 percent | 347 (30) | 252 (17) |
By device, under 25 percent: Phone 200 of 476, Tablet 129 of 355, Computer 82 of 192, Console 45 of 138. Phone and tablet still lead.
Read: the coins wall is gone for most (under 25 percent halved from 76 to 39). Now 30 percent leave holding over 75 percent of the coins, so they are missing something else (kinds or the press), not coins.

## Kinds owned when leaving (1,119 rows, bucket labels changed since Nov 14, so compare loosely)
0 kinds 214, 1 kind 390 (35 percent), 1 to 2 kinds 110, 2 kinds 85, 3 kinds 111, 3 to 5 kinds 101, 4 kinds 43, 5 kinds 31, 6+ kinds 34. Still about a third leave holding a single kind. Phone: 195 of the 390 single-kind leavers are phone.

## Second cat to five gap
Average 158 s (was 184 s). Players over 120 s: 140 of 315 (44 percent). Served to second cat averaged 16 s (was 30 s). Ready to Tier 2 averaged 63 s (was 48 s, but 116 of 227 now sit in 15 to 60 s). Bait to rescue 58 s.

## Design-Agent's five cuts
1. Bait cat to Tier 2 lost percent by device: not directly logged. Closest is leavers at first_bait_resolved: Phone 71, Tablet 75, Computer 26, Console 20 (194 total), against first_bait_resolved players 505. About 38 percent of players who resolved the bait cat are logged leaving there. The by-device denominators are not in this run.
2. rank_up_ready_first: 431 players. rank_up_pressed_first: 283 players (66 percent). Spotlight shown to 263.
3. Tier 1 leavers by kinds (under 3 vs 3+) and coin-short: one day only, so no per-day split. Under 3 kinds (0, 1, 1 to 2, 2) 799 of 1,119 (71 percent); 3+ kinds 320. Coin-short (under 25 percent) 461 of 1,173 (39 percent). Cross table of the two is not in the analytics tables; it needs an event change.
4. First job to second cat lost percent by route: not logged by route in these tables. Served to second cat: 121 in 15 to 60 s, 10 in 60 to 120 s, 4 over 120 s, 2 no start, so most go through fast.
5. starter_suggest: no event with that name in the Nov 15 event list (the list holds 145 names; none starts with starter_suggest or fishstore). Either it is not logged or it is not live yet.
Day 1 retention for the Nov 15 cohort: Roblox has not filled Nov 15 yet (new, returning and retention rows are all blank). I will add it with the Nov 17 read.

## Fish Store (#4708)
No fishstore_* custom events in the Nov 15 event list, and the Fish Store went live at 22:00 UTC, so any buys sit in Nov 16 data. First real read: Nov 17 10:30 UTC.

## onboarding_v8
Zero steps logged for Nov 15, expected (bowl first switch off). Not a bug.

## Update 10:58 UTC: cut 1 from the "Players per step by device" table (Design-Agent's pointer)
Bait cat resolved to Tier 2, lost percent by device (Nov 15): Computer 88 to 63 (28 percent lost), Console 68 to 49 (28), Phone 187 to 113 (40), Tablet 164 to 99 (40). Phone and tablet lose about 12 points more than computer and console.
The kinds x coins cross (quit_have by CustomField1,CustomField2) and the #4770 rows go into the Nov 17 read with Nov 15 and Nov 16 day 1.
- #4831 marker: starter card, Notify Me, first badges after Tier 2; mark publish time (check publish run) and read before/after.
