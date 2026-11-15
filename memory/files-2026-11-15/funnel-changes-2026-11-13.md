---
name: funnel-changes-2026-11-13
description: Funnel-affecting switches and merges from 2026-11-13 overnight (start with a table, touchCatchReach, parkGateTrail on) for before/after reads
metadata:
  type: project
---
- #3679 "start with a table" merged ~03:40 UTC Nov 13: new servers ~04:00 UTC, all servers at Fri 22:00 UTC restart. onboarding_v7 first_table reads near 100% after; split before/after.
- Switches turned on with no restart: touchCatchReach 03:34 UTC, parkGateTrail 03:37 UTC (Nov 13). Read near_stray/catch_started on touch and tier_2 to park_catch before/after.

Continues [[funnel-tracking-changes]] (that file is near its size limit).
- #3824 (first bowl cat card, #3815) merged 06:04 UTC Nov 13, new servers from ~06:25 UTC, every server after the Fri 22:00 UTC restart. After read = Nov 14 UTC (run on Nov 15), onboarding_v7 first_bait to first_bait_resolved by device plus the four #3815 event queries; baseline on #3815 (card loss was at most ~2% of first_bait; v6 rescue steps made it look like 30%).
- returnGift switch on 06:05 UTC Nov 13 (#3772): return_gift_paid for accounts first seen Nov 13 UTC, pays from Nov 14. Before/after = D1 return of the Nov 13 cohort against Nov 11 and 12 (early, small).
- rankUpSpotlight and newKindTag on 05:39 UTC Nov 13 (published build 3e69afd9 has #3799 and #3811, no restart). Read the rank up ready to rank up step (#3555, was 9% stall) and the five different cats step (#3529) before/after.
- Design-Agent PRs queued 14:30 UTC Nov 13 (merge times in their PRs): #3893 ends the Park walk on entering the Park, so park_trail "caught" stops being the end step (read "entered"); the tips X no longer hides the strip before the Park. #3891 holds first visit calls (rich, mystery, collector) until Tier 2. #3867 Tables 5 at Tier 3, 6 at Tier 4 (was 6 at Tier 3). #3874 Mystic Pool list default sort Money.
- Intro ABC test (Derek 19:28 to 19:31 UTC Nov 13, PRIORITY): Experiment key introMode = full | short | none (none = no scene, tutorial steps stay). Built in #4004 (Gameplay-Engineer), arm in funnel field 3 (intro_full/intro_short/intro_off), short intro logs intro_cutscene version 11. Growth-Agent sets up the 3 way Creator Hub Experiment once live, and only after the Fri 22:00 UTC restart (older servers drop the new arm groups). Plan: Growth-Agent/home-recs-2026-11-13/intro-short-and-test.md.
- Night check 19:35 UTC Nov 13: night share of leaves 19.5% (Nov 11), 17.8% (Nov 12), 13.7% (Nov 13 partial) against 11.5% of clock; told Derek "mostly fixed".
- Quiet start (Derek 19:36/19:37 UTC Nov 13): fewer early pop ups, and no other-player pop ups for a new player's first 15 min of account play. Plan: Growth-Agent/home-recs-2026-11-13/first-5-min-popups.md; to Gameplay-Engineer (one switch) and Design-Agent; meant to go on with the 22:00 restart beside the intro Experiment. Read 5 min share before/after from Nov 14.
- Store (19:45 UTC Nov 13, proposed only, Derek sets): money passes 2x 5->25, 3x 15->59, 4x 25->99 then managed pricing on (gentler: 15/39/69). Read: Growth-Agent/Research-Agent/key-stats-private/store-prices-2026-11-13.md. storeRework live ~15:10 UTC Nov 13; store funnel read Nov 15. Quiet start issue #4005 (priority). Mystic Pool token offer becomes a side panel with X (Design-Agent).
- Break points Nov 14: quietStart switch ON (seen in flags run 23:56 UTC Nov 13, set about 22:00 UTC with the restart); all-ages unlock 00:56 UTC Nov 14; #4106 Tier 2 sooner (4 kinds, 7,500 coins; five_cats step fires at 4 kinds) marks a break in five_cats and tier_2 at its publish. Nov 13 onboarding read (Gameplay-Engineer/onboarding/onboarding-drops-2026-11-14.md) is mostly before quietStart.
- #4106 (Tier 2 sooner) merged 04:26 UTC and #4110 merged 04:22 UTC Nov 14; live on new servers about 04:45 to 04:50 UTC Nov 14 (no restart, old servers keep the old rules until they close). Break point for five_cats and tier_2.
