---
name: cat-cafe-quests
description: Quests F73 (Derek 2026-10-27 21:59, 22:10, approved 22:14): five dailies, three weeklies, 42 standalone achievements, potions for full sets; potion timers pause while away
metadata:
  type: project
  modified: 2026-10-27T22:13:29.772Z
---

Derek 2026-10-27 21:59: "Add some gameplay for daily quests, weeklys quests, and achievements which keep progress forever for some rewards completing all dailys or completing all weekly quests should give good reward boosts towards progression".
Derek 22:10 on draft 1: "lets do 5 a day. Give potions that can be used not straight boosts immediately. Same thing for weekly. No tips boost for achievements grant money based on money per min calculation for  rewards or spins or crates or potions. Achievements not needed in order and add more should be at least 30".

APPROVED by Derek 22:14 ("looks good"). Spec docs/design/cat-cafe/quests.md (F73, features 2i), docs PR #343 (GitHub auto-merge on). Handed to Gameplay-Engineer and UI-Engineer 22:16 (after current rows; needs F52, F53, F64); VFX-Agent told about three more potion glows, Model-Agent about three bottles.
Also Derek 22:14: "Also make potion time left pause on exit": buffs saves seconds left, server holds endsAt only in game, offline earnings and rateAtLogout leave out potion multipliers (data-model 11, 12b, 14, v0.10.2).
- 5 dailies (two Streets, Cafe, Extra, Big Request) at 00:00 UTC; 3 weeklies (pools A, B, C) Monday 00:00 UTC (week = floor((os.time() - 345600) / 604800)).
- Progress = counter now minus `base` saved at pick time; one free reroll a day and a week; unclaimed finished quests paid at reset; no streaks, never sold.
- Full sets pay potions for the bag (not boosts that start at once): new potions Big Tip (+50% tips 30 min), Gold Rush (+0.25 goldLuck 30 min, outside GoldLuckMax), Quick Bait (+0.25 baitSpeed inside BaitSpeedMax, 30 min). Daily set 1 Big Tip + 1 Gold Rush + 10 fish + 1 spin; weekly set 3 + 3 + 2 Quick Bait + Golden Classic Crate + 40 fish + 3 spins. TimedTipsMax +100%, PotionMaxMinutes 60.
- 42 standalone achievements (any order, each pays once, sizes S/M/L/XL): coins scaled to day rate (300 to 3,600 s), spins, crates at L and XL, potions. No golden fish, no permanent bonus, no shove or pickup goals.
- New stats: rareCatches, goldCatches, tipPilesCollected, dailyQuestsDone, dailySetsDone, weeklyQuestsDone, weeklySetsDone. `achievements` = map id to true. ProfileSync adds quests, achievements, stats.
- Replaces Customer Requests (common-features 15).

**Why:** later threads build it and must not re-ask.
**How to apply:** numbers live in quests.md; change them there first and tell both engineer threads. Merge rule since #344: enable_pr_auto_merge (repo purr-pot in the MCP tools, MERGE), label only if refused. Related: [[cat-cafe-v10-round4]], [[cat-cafe-golden-fish]], [[cat-cafe-v08-night]].
