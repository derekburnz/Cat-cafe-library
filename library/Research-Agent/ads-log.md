# Ads and acquisition log (Research-Agent)

Campaign "CCC Launch Test – Nov 8": Plays objective, All players, 16 USD/day, 10 image creatives 01-10, started about 19:10 UTC 2026-11-08. Plays can lag up to 48 h.

## Public snapshots (games.roblox.com, universe 10773193456)
| Time (UTC) | Visits (all time) | Playing now | Favorites | Likes / dislikes | Note |
|---|---|---|---|---|---|
| 2026-11-09 00:11 | 114 | 1 | 5 | 3 / 0 | About 5 h into ads; visits include Derek's and testers' sessions since 10-26 |
| 2026-11-09 03:41 | 182 | 3 (one server) | 7 | 4 / 0 | 15 min after previous read |
| 2026-11-09 03:24 | 180 | 5 (servers 4 + 1) | 7 | 4 / 0 | ~8 h of ads |
| 2026-11-09 01:55 | 132 | 5 (one server, max 8) | 5 | 4 / 0 | First ad players arriving |

## Spend notes
- 2026-11-09 00:20 UTC: only 0.12 USD spent about 5 h into the 16 USD/day campaign (Derek checked Ads Manager). Next report: check whether spend ramped; if still near zero, list causes to check (ads still in review, bid too low for All players, campaign start time, budget pacing).
- 00:25 UTC (Tools-Agent read): campaign status is Learning, which explains slow spend. Started Nov 8 3:30 PM Toronto. Ads are unnamed in Ads Manager, so they're numbered by thumbnail order. 830 impressions for $0.12 is very cheap reach; under about 1,000 impressions per ad, CTR differences are noise.

## Per-creative (from Ads Manager screenshots)
| Date | Ad | Spend | Impressions | CTR | Clicks | Plays | Cost per play |
|---|---|---|---|---|---|---|---|
| 11-09 00:25 | TOTAL (status Learning) | $0.12 | 830 | 1.6% | 13 | lagging | lagging |
| 11-09 03:24 | TOTAL (all Learning) | $5.32 | 20,166 | 1.5% | 301 | lagging | lagging |
| 11-09 03:24 | 1 "Mythical!" | $0.35 | 1,583 | 2.0% | 32 | | |
| 11-09 03:24 | 2 "1 in 5,000 Rainbow Mythical" | $0.89 | 3,507 | 1.7% | 60 | | |
| 11-09 03:24 | 3 "50 cats" grid | $0.41 | 1,746 | 1.7% | 29 | | |
| 11-09 03:24 | 4 "Golden cats!" | $0.52 | 1,542 | 1.1% | 17 | | |
| 11-09 03:24 | 5 "Earn while offline!" | $0.41 | 1,500 | 1.3% | 19 | | |
| 11-09 03:24 | 6 Logo with orange cat | $0.89 | 3,469 | 1.6% | 56 | | |
| 11-09 03:24 | 7 Cafe interior with logo | $0.40 | 1,455 | 1.6% | 24 | | |
| 11-09 03:24 | 8 "Decorate your cafe!" | $0.44 | 1,725 | 1.3% | 23 | | |
| 11-09 03:24 | 9 "+$6,075/s" | $0.57 | 2,126 | 1.2% | 26 | | |
| 11-09 03:24 | 10 Logo plus "Rainbow cats" (purple) | $0.44 | 1,513 | 1.0% | 15 | | |
| 11-09 02:00 | TOTAL (Learning) | $2.09 | 8,771 | 1.4% | 123 | lagging | lagging |
| 11-09 00:25 | 1 "Mythical!" | $0.01 | 50 | 0% | 0 | | |
| 11-09 00:25 | 2 "1 in 5,000 Rainbow Mythical" | $0.02 | 86 | 4.7% | 4 | | |
| 11-09 00:25 | 3 "50 cats" grid | $0.01 | 58 | 0% | 0 | | |
| 11-09 00:25 | 4 "Golden cats!" | $0.01 | 90 | 1.1% | 1 | | |
| 11-09 00:25 | 5 "Earn while offline!" | $0.02 | 94 | 1.1% | 1 | | |
| 11-09 00:25 | 6 Logo with orange cat | $0.04 | 199 | 2.0% | 4 | | |
| 11-09 00:25 | 7 Cafe interior with logo | $0.01 | 49 | 0% | 0 | | |
| 11-09 00:25 | 8 "Decorate your cafe!" | $0.01 | 65 | 1.5% | 1 | | |
| 11-09 00:25 | 9 "+$6,075/s" | $0.02 | 87 | 1.1% | 1 | | |
| 11-09 00:25 | 10 Logo plus "Rainbow cats" (purple) | $0.01 | 52 | 1.9% | 1 | | |

## Acquisition mix (from Creator Hub)
| Date | Home Rec | Friends | Search | Sponsored Ads | Teleport | Other | Friends share of non-ad joins |
|---|---|---|---|---|---|---|---|

## Launch-night funnel (Tools-Agent read, ~02:00 UTC 11-09, data to Nov 8 7 PM Toronto; includes testers, tiny sample)
- onboarding_v5: 15 joined, 15 loaded, 13 first_move, 12 first_cannon, 12 through first_checkin, **5 tackle_lesson_shown (biggest drop)**, 5 to first_customer_served, 3 second_cat to first_bait, 2 first_rescue_started to tier_2. 13.3% complete.
- first_hour: 14 joined, 7 at 2 min, 5 at 5 min, 3 at 10 min, 2 at 20 and 30 min.
- Errors 24 h: 106 (down 99.8%). Top: HUD:4298 and HUD:4147 at 17 each (new since v408, #2552), PBR "Failed to load object" 11, rate limits RescueBegin 12, EquipBest 6, TipSeen 5.
- Clicks vs visits: 123 ad clicks while visits rose about 18, so most clicks don't press Play yet (or plays lag).
- Correction: the separate tackle lesson was removed by #2545 (v406, 20:33 UTC 11-08), so this funnel is mostly from players who joined before the fix. Compare before and after 20:33 UTC.
- **Tracked metric: click-to-visit gap** (ad clicks vs new visits in the same window). 11-09 02:00: 123 clicks vs about 18 visits (about 15%). If the gap persists, the game page (icon, title, description) is the likely drop.

## Read 2026-11-09 03:24 UTC
- Spend on pace: $5.32 in about 8 h of a 16 USD/day budget (8/24 x 16 = $5.33). CPM about $0.26, cost per click about $0.018.
- Click-to-visit: clicks 13 -> 301 (+288) while visits 114 -> 180 (+66) between 00:11 and 03:24, so about 23% of clicks become a visit (upper bound, some visits aren't from ads). About $0.08 per new visit.
- Funnels: the Open Cloud run for 11-08 (dispatched 03:25) had only 3 players filled, so the newest funnel is Creator Hub at 02:00 (data to 00:00 UTC). catch_attempt has too few runs to read.
- Lowest CTR with 1,500+ impressions each: #10 purple Rainbow cats 1.0%, #4 Golden cats 1.1%, #9 +$6,075/s 1.2%. Top: #1 Mythical! 2.0%, #2 Rainbow Mythical 1.7%, #3 50 cats 1.7%.
- Tool bug: analytics.sh funnel-by-Platform queries fail (Platform is filter-only for FunnelUserTotalCount; needs a filter per platform, not a breakdown).
- **Rename:** the game was renamed to "[NEW] Catch a Cat Cafe 🐱" at about 03:44 UTC 11-09. Split click-to-visit before and after this time. Before: about 23% (00:11 to 03:24).
- **Paused:** creatives #4 (Golden cats) and #10 (purple Rainbow cats) were paused by Tools-Agent at about 04:00 UTC 11-09.
- **Overnight plan (Derek asleep, 11-09):** reads about every 2 h (06:05 and 08:05 UTC) plus the 10:45 daily report. Tonight's publish (Mystery Market, Buy All, Rally prizes, Mystery Gifts, UI fixes, save v44): split before/after once its time is posted.
- 04:08 UTC: the Tools-Agent thread was deleted mid-task, so the #4/#10 pause is unconfirmed. Check their state at the next read. Publish status now comes from Gameplay-Engineer.
- 04:30 UTC: Derek2 asked to cut the tackle steps from the tutorial, make it about 20% faster and teach tackling the first time a player is back in the safe zone after being tackled (#2626, UI-Engineer). Log the ship time and split retention before/after.
- 04:29 UTC: Derek2 wants no ad changes for a day (until about 11-10 04:30 UTC). Recommendations only; check whether #4/#10 are off and tell him.
- 04:35 UTC Ads Manager read (Remote Control, read-only): **all 10 creatives ON** (the #4/#10 pause never happened). Totals $5.56, 20,606 impressions, 1.5% CTR, 314 clicks, plays still "—". #4 Golden 1.1% (17 clicks), #10 purple Rainbow 1.2% (18). Derek: no ad changes until about 11-10 04:30 UTC.
- Acquisition page: daily data only to Nov 7 (6 new users, all "Other"); Nov 8 not selectable yet.
- Benchmarks: no "Benchmarks based on simulation genre" card for our game yet (likely needs more players or data). Overview 7-day: D1 9.05%, avg playtime 97.6 min, DAU 1 (testers, not meaningful).
