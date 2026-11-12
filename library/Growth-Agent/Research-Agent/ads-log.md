# Ads and acquisition log (Research-Agent)

Campaign "CCC Launch Test – Nov 8": Plays objective, All players, 16 USD/day, 10 image creatives 01-10, started about 19:10 UTC 2026-11-08. Plays can lag up to 48 h.

## Public snapshots (games.roblox.com, universe 10773193456)
| Time (UTC) | Visits (all time) | Playing now | Favorites | Likes / dislikes | Note |
|---|---|---|---|---|---|
| 2026-11-09 00:11 | 114 | 1 | 5 | 3 / 0 | About 5 h into ads; visits include Derek's and testers' sessions since 10-26 |
| 2026-11-09 06:05 | 197 | 0 (no servers) | 7 | 4 / 1 | first dislike; game updated 05:57 UTC (publish with #2629 tutorial merged 04:53, #2637 funnels merged 05:47); no restart-servers run seen since 11-08 19:19 |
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
- 04:40 UTC errors (24 h, 254 total): HUD 4298/4147 50x each (fixed #2554, published 02:23; old V408 servers until restart). Filed #2630 (rate-limit warnings), #2631 (PBR load + forked assets), #2632 (15 s client script). Ignored: pity MemoryStore 1x, th-th locale 2x, sound loads 2x, OwnerTest /event 3x.
- Custom events: Creator Hub Explore stops at Nov 7; Nov 8 only in the raw last-100 log. One new_player_left on 11-08: first_checkin / no screen / 79 s.
- 04:38 Gameplay-Engineer: main publish tonight includes a restart (clears HUD #2554 on old servers); time goes on #2391. Server part of #2630 is #2634: rate-limit drops become one summary line a minute per player, logged as '[Net] rate limit drops for user N: ...'.

## Launch-day funnel (Creator Hub, data to Nov 8 22:00 Toronto, read 04:45 UTC 11-09; 68 players)
- onboarding_v5: joined 67, first_move 57, first_checkin 47, tackle_lesson_shown 24, tackle_lesson_done 18, first_customer_served 17, second_cat 12, first_bait 12, tier_2 7.
- By platform (joined / first_move / first_checkin / tackle shown): Phone 42/36/28/13, Computer 13/9/8/5, Tablet 13/12/11/6.
- first_hour (all / phone / computer / tablet): joined 60/38/10/12, 2m 34/24/6/4, 5m 24/17/4/3, 10m 18/14/3/1, 20m 10/6/3/1, 30m 9/6/2/1, 45m 5/2/2/1, 60m 4/1/2/1.
- Custom events lag (Explore only to Nov 7); judge them 11-10.
- Filed #2635 (tablet/phone first 2 min, likely tied to the TOUCH-only HUD crash #2552) and #2636 (first_hour 30 s/60 s steps, onboarding_v6 with a next_goal step).
- 04:46 UI-Engineer: #2635 emulator pass on the #2626 branch found no crash or blocked control on tablet or small phone; the touch HUD crash on unrestarted V408 servers is still the best explanation. A real iPad playtest after the restart is next. #2626 ships as PR #2629 (Intro.VERSION 10, auto-merge on). Split the funnel at its publish time.
- 04:47 Gameplay-Engineer: #2636 built as #2637, ships in tonight's restart publish with #2628 and #2629 (tutorial). New funnels onboarding_v6 (next_goal_shown step 16) and first_hour_v2 (played_30s, played_60s added); they count only players who start on them. analytics.sh reads the names from Onboarding.luau automatically.
- **Wave 1:** v44 live 05:57:45 UTC, all servers restarted 06:07:47 UTC, follow-ups v441 (06:09) and v442 (06:12) without restart. onboarding_v6 and first_hour_v2 count from about 06:08 UTC. Split every read here: before = v5/first_hour, after = v6/first_hour_v2.
- 08:05 | 203 visits (+6 since 06:05) | 3 playing (1 server, 2 listed) | 7 favorites | 4/1 likes. Place updated 07:49:28 UTC. Since wave 1, main has taken Tier 6/7 (Desert and Ruins) content merges with publishes but no server restart seen, so most players still run v44 to v442 code. No fresh Creator Hub or Ads Manager read overnight (Derek asleep, no Remote Control). Click-to-visit since the rename waits for the 10:45 read. Nothing filed.
- 10:45 | 211 visits (+8 since 08:05) | 1 playing | 7 favorites | 4/1 likes. Place updated 08:43 UTC; 9 more publishes 08:10 to 09:40 UTC (Tier 6/7 content), no restart. Scheduled 10:17 analytics run did not fire (GitHub cron runs late, 16:xx on past days); dispatched by hand with days=2.
- 10:55 Dislike: first dislike landed between about 04:20 (4/0) and 06:05 (4/1), before the 06:08 restart (old servers with the tackle step and touch HUD crash). Roblox doesn't expose voters. Filed #2681 (earlier faces ask for new players at about 4 min, feedback event gets furthest step, minutes bucket, platform, version, error flag; like_ask_shown; feedback_v1 funnel). Routed to Gameplay-Engineer and UI-Engineer. Analytics API run 10:46 (days=2) only reaches the end of Nov 8 (v5 3 players), so before/after comes from Creator Hub.
- 11:15 Daily report (Creator Hub via Remote Control, funnels to about 09:00 UTC). After wave 1: onboarding_v6 12 players, first catch 6 (50%), first customer 6 (50%, was 24% on v5), Tier 2 3 (25%, was 9%). first_hour_v2 11 > 30s 10 > 60s 6 > 2m 6 > 5m 4 > 10m 4 > 20m 1 (phone 8>5 at 2m, computer 2>1, tablet 1>0). v5 final 76 players, first_hour 67 > 2m 37. Engagement and acquisition still stop at Nov 7; no benchmark card. Errors 24 h: HUD 4298/4147 51 each, PBR 27, RescueBegin limit 20, anim 18, mesh 15, sound 10, 15 s script 1 on V446 (#2632 not fixed). Ads: $8.74, 30,510 impressions, 490 clicks, 1.6%, plays still "—"; creatives unnamed in table, lowest Ad 4 1.0% and Ad 10 1.2% (table order). Click-to-visit since 04:35 about 16% (176 clicks, 28 visits), so the rename didn't raise it. CCU: about 4.4 visits/h x 27.6 min session = about 2, matches 0 to 3 playing. Dashboard dashboard-2026-11-09-1115.png.
- 11:20 Derek asks: skip flash and mobile top bar (UI-Engineer, coordinator routed), #2703 per-device funnel read in analytics.sh (Gameplay-Engineer), highly active players: launch day 5 of 67 played 60 min+, 10 past 30 min; since restart 1 of 11 past 20 min. Add "1 hour+ players" and D1 returners to the dashboard from 11-10.
- 11:24 Ads by name (Ads Manager, all 10 ads saved as "Traffic driving ad", matched by thumbnail; Derek's PC screenshots in its scratchpad ads\1-10): Rainbow Mythical 1.9% (92 clicks, $1.33), Mythical! 1.9% (41, $0.50), Logo orange cat 1.7% (105, $1.58), Barista and waiter 1.7% (33), 50 cats grid 1.7% (55), +$6,075/s 1.6% (59), Earn while offline 1.5% (38), Decorate your cafe 1.4% (31), Rainbow cats purple 1.2% (31), Golden cats 1.1% (28). Total $8.96, 31,679 impressions, 513 clicks, 1.6%, plays 0 everywhere (lag). Per-ad on/off switch exists; campaign and all 10 on. Derek2 11:20: in 8 h turn off every ad at 1.5% or lower without stopping the campaign (scheduled 19:20 UTC, trig_018GNT4WBeCd36Ut1RWoSF2d). Always report ads by name.
- 11:24 Store description live (PR #2689, store-page set 200); #2684 closed. #2703 taken by Research-Agent: PR #2704 (analytics.sh per-platform funnel queries), review with Review-Agent.
- 11:47 left_after_restart_warning event coming in PR #2723 (#2720): value seconds since warning; fields warnings seen, seconds left on that warning, tier. Read it after the next restart wave.
- 12:10 PR #2704 merged 12:05. Store page set run 42614164831: 200, read-back shows Desert and Ruins NEW, 7 areas, 70 cats. Analytics run 42614169343: per-platform funnel queries accepted (dimension-values gives Phone, Tablet, Computer, ...; no more HTTP 400). v6 tables empty only because the API window ends Nov 8; device rows fill from the 11-10 read. Restart warnings now 600 120 30 0. What's new 11 rows ship with this publish.
- 12:17 #2743: tonight wave at 23:00 UTC (Gameplay-Engineer holds it, lines up from 22:15, warns by 22:30 if it moves). Store notice PR #2744; swap-out task 23:30 (trig_01Rw8g9G96HexXqgeYG4CLnF). Asked Derek whether to also make a Creator Hub Event with a picture.
- 12:17 Derek2 turned off two low ads himself (said 1.2/1.3%; at 11:24 the 1.1 and 1.2 were Golden cats and Rainbow cats purple), 8 running is plenty during Learning. 19:20 task changed to report-only unless 8 would still run (trig replaced).
- 12:22 Derek asked about a second campaign. Recommended: $8-10/day test campaign from 23:00 UTC with 4 new creatives (Desert/Ruins 20 cats, 1 in 10,000 Ruins Mythical, Backpack 2 cats, Cat Makeover before/after); main stays $16 with 8 ads. Math: ~$0.53/h, ~30 clicks/h, ~5 plays/h, CCU ~2; 8 CCU needs ~17 plays/h at 28 min (~$40/day) or ~$80-100/day at real new-player sessions.
- 12:30 OWNER_KEY reads Experience Events (events.yml roblox, HTTP 200, none yet). Event create/update added to events.sh and events.yml on PR #2744 (Review-Agent). Derek2 12:22: draft second campaign, 4 to 8 ads, tiny-on-mobile rule. 12:23: research what pulls players in (our ads by name, what 1h+ players did first, popular Roblox ads now) before locking the list.
- 12:45 #2748 second campaign drafted: 6 ads named Mythical net catch, 20 new cats, Secret Ruins cat, Backpack 2 cats, Cat makeover, Cafe money. Plays, New Players, $8-10/day, 23:00 UTC, waits on Derek's OK. Research: rarity hooks lead our CTR (both Mythical ads 1.9%); hour players ~ Tier 2 group (count match only); trending collect games use one big creature plus huge odds/rarity line (Net a Fish "1 IN 100M" closest to us). Dropped "1 in 10,000" (not a real odd; basic bowl Mythical 0.085%). No Ads API: Creator Hub via RC. Brief sent to Model-Agent.
- 12:30 Derek2: "1 in 10000 is fine to use". Ad 1 is now "1 in 10,000" (Rainbow Mythical in a net; true as an understatement, real odds about 1 in 78,000 on the basic bowl). #2748 and the Model-Agent brief updated.
- 12:36 Event picture uploaded (group 107520049): Image 103294554554700, moderation Reviewing. Event create waits on PR #2744 review (Review-Agent asked 12:25).
- 12:52 Derek2: Event cat chin looks off; always use a cooler Legendary/Mythical cat in pics and ads. Model-Agent redoing thumbnail; #2748 brief updated. Event create run 42619573682 queued since 12:44 (runner backlog); thumbnail swapped by roblox-update when the new one lands.
- 12:55 Derek2: number "1 IN 77,777" (true odds about 1 in 78,400). Ad renamed "1 in 77,777". Event create run 42619573682 failed HTTP 400 InvalidTitleOrDescription (key accepted); retrying with a plain title/subtitle to bisect.
- 12:57 Event create with OWNER_KEY: plain text got HTTP 403 NotAllowed (run 42620752204), so the key cannot create Experience Events (reads are fine). Handed to Laptop-Tester for Creator Hub creation via the local desktop session; commented on PR #2744.
- 13:06 PR #2744 merged 12:58. store-page set run 42622459473: 200, read-back starts with the UPDATE TONIGHT line (974 chars). Public games API still served the cached old text a minute later. Swap-out task at 23:30 stands.
- 13:07 Event card live via Creator Hub: https://www.roblox.com/events/8839991594911400494 (23:00-01:00 UTC, New content).
- 13:08 #2748 six pictures in ads-campaign-2/ (1 in 77,777 Rainbow Mythical, 20 new cats Pharaoh, Find it Jade Guardian, Carry 2 cats Ninja+Blossom, Makeover Golem, +$18,225/s Sphinx = 75 x Desert 243, verified Catalog.luau:112). 150 px strip reads. Waiting on Derek OK + budget.
- 14:30 Event promotion researched (event-2026-11-09.md). Update announcement saved for the 23:00 launch: "Cat Makeover is live! New looks + Backpack shows your cat" (57 chars), queued with Laptop-Tester for right after the publish is confirmed. Issue #2766 for in-game PromptOptIn and RSVP prompts.
- 14:40 Derek2 "do whatever you suggest" (via coordinator): group shout queued with Laptop-Tester now (202 chars, event link); #2766 updated with eligibility (100+ visits met, 16+ audience, under-13 auto-hidden, 30-day re-prompt, 1 notification per player per day). UI-Engineer builds #2766.
- 14:45 v467 live 14:42 with Backpack + cat polish. Derek2: fine to ship before the event. Shout posted with tightened text ("NEW now: Backpack ... TONIGHT makeover ... Notify Me" + link). Update line unchanged, still after 23:00 publish.
- 14:50 Derek2 approved campaign 2 at $10/day from 23:00 UTC. Setup handed to Laptop-Tester (desktop session), scheduled start.
- 14:52 Event edit via API (run 42638577998) HTTP 400 InvalidTitleOrDescription again; edit + campaign 2 setup handed to Laptop-Tester. Shout (makeover set, "more cats get a makeover") handed to Laptop-Tester as a Shout. Store notice unchanged (still true).
- 14:56 Derek2: money ad uses the Ruins Mythical (+$54,675/s = 75 x 729); every ad hero much bigger (85-90% frame height). All six re-export requested from Model-Agent.
- 14:57 Derek2: money ad text "+$67,420" (cash pop-up, tests the meme-number audience; true, Ruins Mythical earns 54,675/s).
- 15:04 Final makeover count: 16 tonight (PR #2772) + Glyph, Golem, Torch = 19. Event description "16 cats"; Update line "Cat Makeovers are live! 19 cats got a brand new look" after the publish confirms #2772.
- 15:05 Stats update (stats-2026-11-09-1505.md, dashboard + funnels PNGs). Ads $12, 50.4k imp, 825 clicks, 1.6%; Mythical! 2.0%, 1 in 5,000+ Rainbow Mythical 1.9%. onboarding_v6 35 > catch 18 > Tier 2 6; first_hour_v2 2 min 21 > 5 min 11. Tablet 0 of 10 past first rescue. No Desert/Ruins data (no area field). Event 1 interested.
- 15:42 Coordinator: Ads Manager has no drafts, Ad Credit 0. START-AT-23UTC.md rewritten: add credit, build, publish in one sitting.
- 15:49 Derek2 starting campaign 2 now (not 23:00). Sent campaign-2-ads.zip, title 'Update test 2026-11-09'.
- 18:19 Derek2 started campaign 2 "Update test 2026-11-09" ($10/day). Ad names in Ads Manager are phone file names; map by thumbnail:
  IMG_5443 = 1 in 77,777 | IMG_5444 = 20 new cats | IMG_5445 = Secret Ruins cat (FIND IT!) | IMG_5446 = Backpack 2 cats | IMG_5447 = Cat makeover | IMG_5448 = Cafe money (+$67,420)
- 21:42 store description set after v471 (21:26 live): "UPDATE TONIGHT" removed, top line "🐱 NEW: cat makeovers, and 20 new cats in the Desert and Ruins!" (PR #2840, run 42705044085, read-back 200).
- 2026-11-10 10:58 | 424 visits (+88 since 01:45) | 4 playing | 10 favorites | 6/1 likes. v482 (03:35) live: first flight lands by the tutorial stray, store_v1, Spa and Museum. Home thumbnails swapped to the phone-first set (personalization test 48d31e81 now runs the 5 new ones). Audience Reach 2 of 250 (Derek2); 16+ only until then.
- 2026-11-10 13:55 Derek2 started 2 new campaigns, same 7 creatives (his final pick): "CCC 18+ Plays Nov 10" (Plays, ages 18-24 + 25+) and "CCC 18+ Engagement Nov 10" (Engagement; Ads Manager locks the age and says it works toward the 250, so Roblox-managed audience). Creatives by file: IMG_5471 CARRY 2 CATS | IMG_5443 1 IN 77,777 | IMG_5448 +$67,420 | IMG_5445 FIND IT! silhouette | IMG_5467 1 IN 5,000+ Rainbow Mythical | IMG_5466 MYTHICAL! Park | IMG_5465 +$6,075/s cafe. Plan: day 4 (Nov 14) turn off any creative under 1.5%; day 7 (Nov 17) judge against 2.5%. CCC Launch Test kept as the paused baseline. Compare the two on clicks to visits and on Audience Reach (2/250 at start), not click rate alone. Dashboard gained per-campaign ad test cards (dashboard-2026-11-10-1400.png).
- 2026-11-10 14:15 | 451 visits (+27 since 10:58) | 1 playing | 13 favorites | 6/1 likes. Analytics run 42831058300 (branch, days 14): Nov 10 not filled, funnels same as 11:00. New Gender breakdown (analytics.sh, PR #2988): Male 12 new/12 ret, D1 5%, 20.8 min; Female 2/1, D1 50%, 31.6 min; Unknown 1/1. Ads API: OWNER_KEY reads campaigns (both old ones PAUSED) but no performance metrics. Dashboard + funnels 1415 posted.
- 2026-11-10 15:25 Night leaves (run 42841721578, to end of Nov 9): left_in_phase day 30 / dusk 1 / night 13 (30% vs 18% of clock; players 20/1/9). night_early 7, mid 4, late 2. Avg seconds before leaving: day 545, night 116. Night T1_first 6 of 13. Test funnels: pity_v1 2>1>1, feedback_v1 28>8, grand_opening 8>5, bait_cycle tamed 53 > set 43 (miscount), store old 80>3>1; store_v1 and station_open from Nov 10 data. Issues filed: #3022 second cat, #3024 tablet check. PR #3026 adds the night reads.
- 2026-11-10 15:23 Derek2 added 4 creatives to both 18+ campaigns (now 11 each, in Roblox review): IMG_5484 SECRET CAT! | IMG_5483 +$54,675/s cafe | IMG_5482 LEGENDARY! net | IMG_5481 CARRY 2 CATS! park. They start about 1.5 h after the first 7, so on Nov 14/17 judge by their own CTR and impressions. Same images going onto the game's thumbnails (Derek, from about 15:25 UTC): split store-page conversion and the personalization test 48d31e81 read at that time.
- 2026-11-10 16:26 v491 live, no restart: Drop buttons (#3010), Night Market foods (#3011), bigger Town Square (#3004), Global chat line (#3033). Coming: #3038 second cat nudge (step_time second_cat_trail_shown / _followed / second_cat_caught) and #3035 night catching for T1 first session (asked for step_time night_catch_first + flag in left_in_phase field 3). Judge #3035 on night share of leaves (baseline 30% vs 18% clock).
- 2026-11-10 16:50 v492 live, no restart: second cat nudge (#3038, for #3022). Read second_cat over first_customer_served from Nov 11 against baseline 41 of 52 (79%), plus step_time second_cat_trail_shown / _followed / second_cat_caught. Old servers drain over hours, so Nov 11 is mixed; Nov 12 is cleaner.
- 18:40 11-10 Markers for the 11-11 read: v493 live 17:16 UTC (second cat trail #3042). nightCatch switch ON 18:36:27 UTC (on window from 18:37; only servers started since 17:16). "_nc" suffix on left_in_phase third field and night_catch_first step apply from then. asset-permissions grant 18:19 UTC (sheetLate sound fixed, #3061). station_open live since about 02:00 UTC 11-10 (ring vs prompt, Derek's button question). PR #3071 merged: station_open by device, session_start by source and tier, robux_purchase and store_cancelled by sku. Monetization-Agent wants store_v1 numbers and an AgeGroupV2 funnel filter test.
- 19:20 11-10 Gameplay notes: (1) Draft PR #3095 (#3049 starter trap refill, switch starterRefill on by default) adds custom event rescue_refill, value 1, fields area id and players waiting for a first rescue. Judge: first_bait > first_rescue_started > first_rescue_done from its publish vs Nov 9-10, phone and tablet; rescue_refill near zero means wrong cause. Add a fieldEvents row once merged. (2) PR #3094: every opened area station usable from the Cat Cannon menu for free; Golden Pond pass becomes 2x pond fish (2 per 15 min, hold 48). camp_extra value doubles for owners from its publish; menu vs station collects not split.
- 20:00 11-10 VFX-Agent: First five minutes panel (#3098) events in PR #3099 (live after the publish that carries it, accounts below Tier 2 only): step_ready (value account s; step table_afford/bowl_afford/second_stray_up, kind coins/stray, device), step_stall (value 30/60/120; awaited step, bucket, hint pulse/help_shown/show_me/none), quit_snapshot (value session s; idle 0-5/5-15/15-60/60+, screen, afford yes/no/na). Table: analytics-plan.md 6.4a. Add fieldEvents rows once merged.
- 20:02 11-10 Pending: quit_snapshot fields may change to (1 furthest step, 2 idle+screen joined, 3 afford) via VFX-Agent before #3099 publishes; once confirmed, update the quit_snapshot rows from #3100 in a follow-up PR. Panel slow signal = share with step_stall 30 s.
- 22:56 11-10 nightCatch switch OFF 22:53 UTC (#3169, Derek treats new players staying out at night as a bug). Night-catch on window = 18:37 to 22:53 UTC 11-10 only; cut off every night-leave and _nc comparison there.
- 23:22 11-10 PR #3175 ships in publish 497: tutorial_step 5 logs when the first bowl cat is tamed or let go. Split the step 4 to 5 funnel at the 497 publish time (time not yet known).
- 00:16 11-11 Publish 497 at 00:03 UTC, all servers restarted 00:13:29 UTC (all on 497 after). From then: loading screen off, Alleyway held cats catchable (#3181), tutorial_step 5 at bait bowl tame. Save v47 unchanged. Split funnels at 00:13 11-11.
- 00:17 11-11 Gameplay 497 notes: Derek wants leave rate before vs after loading screen off (window from 00:13 UTC). New event drop_refused. Restart warnings 00:03 to 00:13 will bump left_after_restart_warning; exclude that window from leave-rate comparisons. Busy servers: anyone can catch a new player's waiting Alleyway cat, first-catch times may shift.
- 01:30 11-11 Stats pages dashboard/funnels-2026-11-11-0130 (Nov 10, 186 new players): first catch 80% (+18), 5 min 47% (+12), 10 min 32% (+13), Tier 2 32% (+12), bait 77% (+12), second cat 139>105, night leaves 20%, ring 78% of station opens (Cannon prompt 28%, Bait 48%), tablet rescue cancel 36%, 1 Starter Bundle. Funnel API 2001 error on this run; onboarding from step_time.
- 02:45 11-11 Correction from Gameplay (#3238): second_cat_trail_shown/followed/caught only exist from run 1988 (16:49 UTC 11-10, no restart; old servers can't fire them). The 51 of 139 'saw the trail' in the 01:30 pages is the wrong base (shown 51 > followed 34 > caught 40 caught of 51 = 78%, about the overall 76%). For the 10:45 read: divide trail_shown by first_customer_served only from 17:00 UTC 11-10 or Nov 11 only, and split players whose first customer came at night (no stray waits until sunrise; #3255, #3253 change that). The 01:30 'Only 51 of 139 saw the trail' claim and the improve line need that fix.
- 11:00 11-11 Daily check: snapshot visits 1021 (+401 since 01:30), 9 playing, 50 favorites (+35), likes 10 to 2. Report: 1 idea (tablet: luck perk for Night/Day Market rarity, v497). Analytics run 43006283715 (days=2) unchanged: Nov 11 fills tomorrow. No Creator Hub or Ads Manager read (no PC session). Pages dashboard/funnels-2026-11-11-1100.
- 11:48 11-11 Design-Agent asked on #3162: tutorial step hold read for players after #3175 (497, 00:03 UTC) and #3177 (00:28 UTC). Posted baseline (Nov 10) on #3162; real read on Nov 12 morning (Nov 11 fills tomorrow): completion per step, step_time, step_stall, intro leaves (quit_scene/first_scene need #3101 published). Post on #3162 and note publish version.
- 12:10 11-11 Votes 10 up / 2 down (still 2 at 12:10). Second dislike landed between 01:06 (7/1, 620 visits) and 10:46 (10/2, 1021 visits). No exact time; Roblox shows no vote times or voters. Overnight window had 497 (00:03, restart 00:13), then later publishes.

## 12:25 11-11 PAUSE from Derek (GitHub suspension)
All work stopped. No GitHub calls, no pushes, no retries until the coordinator says resume. Overrides NEVER STOP for now.
State at pause:
- Issue #3272 opened (thumbs up/down card at session end, for Gameplay-Engineer).
- PR #3263 (station_open by device row in analytics.sh): auto-merge was on, merge status unknown.
- Dislike 2 landed between 01:06 and 10:46 UTC Nov 11; votes 10 up / 2 down at 12:10. No per-vote demographics exist.
- Next on resume: Nov 12 reads (about 10:45 UTC), #3098 panel refresh, #2391 follow-ups, Nov 14 and 17 ad reads.
- 13:10 11-11 Derek2: first read of the 18+ ad tests, update everything against last night's pages, then make it the new baseline. Ads Manager per-ad numbers need a PC session (API has no metrics), not available yet. New baseline set for funnels and live numbers: dashboard/dashboard-2026-11-11-1300.png and funnels-2026-11-11-1300.png (Nov 10 funnel read, 1,103 visits, 56 favorites, votes 10/3). Ad baseline to be added when the Ads Manager read arrives.
- 23:50 11-11 Growth-Agent stats update: visits 1,670 (+509 since 14:10), 10 playing, 87 favorites (+27), votes 14/3. Funnels unchanged (Nov 11 fills tomorrow), no new Ads Manager read. Pages dashboard/funnels-2026-11-11-2350 are the new baseline (Derek 23:52), with new empty blocks for 3 and 4 min marks, arcade_v1 and the first five minutes panel.
