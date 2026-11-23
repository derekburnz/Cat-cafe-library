---
name: funnel-changes-2026-11-14
description: Nov 14 changes that break onboarding funnel reads (Tier 2 sooner, bowl at start, quietStart, palJoin)
metadata:
  type: project
---

Break points for before/after reads (continues [[funnel-changes-2026-11-13]]):
- quietStart ON about 22:00 UTC Nov 13. All-ages unlock 00:56 UTC Nov 14.
- #4106 Tier 2 sooner (4 kinds, 7,500 coins; five_cats step fires at 4 kinds) and #4110: live on new servers about 04:45 to 04:50 UTC Nov 14.
- #4125 (merged 09:14 UTC Nov 14, live about 09:35 on new servers, no switch): new saves start with the Bait bowl and one Kibble, start coins 850 -> 250, bowl tip waits until the tutorial bowl step. bowl_bought / bowl_afford steps change meaning for new saves; older saves keep the old start.
- #4141 palJoin switch (off when built): logs pal_join (invite/follow, new/returning, next door). pal_time tier field fixed in #4143 (was always 0 before).
- Onboarding reads for Gameplay-Engineer live in /mnt/project-files/Gameplay-Engineer/onboarding/.

**Why:** reads that straddle these times mix two games.
**How to apply:** split any onboarding or Tier 2 read at these times; old servers keep old rules until they close.
- palJoin ON in every server 11:54 UTC Nov 14 (GE). Money passes 2x 25 / 3x 59 / 4x 99 live 11:53 UTC Nov 14 (were 15/39/69), read Nov 17.
- Tier 2 at end of tutorial (#4188, Derek OK 12:44 UTC Nov 14: 3 kinds, bait cat always new kind, coins from Pace) and Tiers 3-5 re-pace to ~12/30/60 min plus quit_have at every tier (#4189). Split tier reads at their publish times. Nov 13 baseline: bait->Tier 2 loses 31%, Tier 3 29% (~20 min), Tier 4 41% (~43 min), Tier 5 42%.
- Derek 12:56 UTC Nov 14 "make that a priority": #4189 now = quick cut Tiers 3-7 (coins ~half: 300k/8M/180M/2.5B/25B; kinds 8/17/20/30/38; rarity needs unchanged; 4x Money 2 h floor dropped) + quit_have at every tier. Full ladder plan after the 3 new areas ship: #4192. Tier 7 reach Nov 13: 3 of 1,074.
- Tier reach baseline (Derek 13:02 UTC Nov 14 asked to keep it): Growth-Agent/tier-baseline/tier-reach-baseline-2026-11-13.md. Reached share of new players Nov 13: T2 42.3%, T3 26.1%, T4 12.5%, T5 6.5%, T6 1.9%, T7 0.3%; step churn 31/29/42/43/64/84%. Compare every tier read after #4188/#4189 to it.
- #4199 (GE, 13:24 UTC Nov 14; #4188+#4189 together): Tier 2 = 3 kinds + 1,500 coins, Tiers 3-7 per #4189, quit_have at every tier (from Tier 2 up: kinds short 0/1-2/3-5/6+, coin share, first missing need "t3_kinds" etc). Aimed live before 22:00 UTC; split tier funnels at its publish. Pace medians after: Tier 2 2.2 min, Tier 3 21 min, Tier 5 3 h 01, Tier 7 about 11.5 h total (old total not measured). Need names: kinds, rarity, coins, ready (t3_kinds, t5_rarity, t4_coins, t2_ready).
- 13:37 UTC update (Derek OK'd deeper cuts): #4199 Tiers 3-7 coins 150k/4M/90M/1.25B/12.5B (kinds 8/17/20/30/38). Pace: T2 2.2 min, T3 16 min, T4 1 h 10, T5 2 h 33, T6 4 h 40, T7 8 h 26 total. quit_have need adds "closed" (e.g. t8_closed). Supersedes the 13:24 figures above.
- 14:09 UTC Nov 14 publish e0305935f (new servers only): outfit pack store cards (packs on sale 13:20), Today's Deal product ids (dailyDeal switch off until Review-QA), purchase_source telemetry (sku, source, device), What's New card. #4199 tiers and #4198 restart warning on a later publish.
- Today's Deal switched on live about 15:18 UTC Nov 14 (GE).

Ads set up 2026-11-14 17:32 UTC (Derek): both campaigns All Players, every age (New Players and Female targeting reach opted-in 18+ only). "Female" campaign = 71.07 Ad Credit lifetime over 7 days from Nov 14 1 PM ET, cute ads (Growth-Agent/ads-2026-11-14/Female-campaign-cute-ads-12.zip). Other campaign $20 a day, action ads (All-campaign-action-ads-12.zip). Read Nov 17: cut over $0.20 a play or under 7 min a play at 30+ plays.

#4199 easier tiers (Tier 2 at 3 kinds and 1,500 coins, first bait cat always new kind, Tiers 3 to 7 cheaper): new servers from 17:19 UTC Nov 14 (place v656 17:30); old servers until the 22:00 UTC restart. Clean "after" starts 22:00 UTC Nov 14; 17:19 to 22:00 is mixed. Ads also started 18:00 UTC Nov 14, so separate ad players from Home players in the read.

Intro A/B ENDED 2026-11-14 18:12 UTC (Derek 18:07: short intro for the whole game). Experiment intro_abc_nov13 stopped, "short" rolled out as config condition RolloutCondition1 (new players: introMode "short"; default stays "full", unread for returning saves). Code PR #4253 (issue #4252) makes every new save short and every intro play short, without the config. Final: short 9.73 min, full 9.02, none 7.31.
