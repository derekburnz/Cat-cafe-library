---
name: gameplay-engineer-2026-11-18-evening
description: GE Nov 18 evening PRs (#5321 perfectCatch, #5323 easyKeep, #5315 afkQuick, #5322 afkStay, #5329, #5332 nightLine, #5335 goalNeedLine, #5336 companionTraits, #5337 polish) and switch slots
metadata:
  type: project
  modified: 2026-11-18T19:01:33.158Z
---
GE PRs Nov 18 evening, all behind off switches unless noted. Review-QA armed all of them by 18:55 UTC.
- #5321 perfectCatch (#5300), #5323 easyKeep (#5311), #5315 afkQuick, #5329 bigNet reach fix.
- #5340 afkStay (#5322): armed. Before the switch goes on, watch the first real restart for two risks Review-QA raised. Our TeleportToPrivateServer could race Roblox's own server move (a failed or double hop). The save lock could kick the player, or money could be lost, when the profile loads in the reserved server and then in the public one.
- Strict type check: CI runs `node analyze.mjs --tests` in tools/cloudcheck. Run it before pushing, because plain luau-lsp missed two errors on Nov 18.
- #5332 nightLine (#5330): the "Areas open at sunrise in M:SS" hint strip. It uses areasShutForMe, so Night Pass holders never see it.
- #5335 goalNeedLine (#5331): the folded touch chip shows the biggest Rank Up need, and a takeover goal gets a grey need line (Components/GoalNeed).
- #5336 companionTraits (#5303): 11 Mystic Pool traits that raise companion Money and Luck. It is stacked on #5319 (companionMenu), so merge that first. It needs a restart publish before going on.
- #5337 polish (no switch): the King Pack chip sits inside the wide card, and the rankUpSteps window fits its step count.

Switch slots agreed Nov 18 (2 h apart): kingCatInfo 18:45 (Design), tier4Easy 19:00, rankUpSteps 21:00, nextGoalBeat 23:10 (GE), quickFirstRings 01:15 Nov 19 (Motion-FX). The 20:00 UTC restart is GE's.
Snowglobe: Motion-FX's #5334 added the christmasEvent key. GE's EventArea row reuses it (spec plan: generalise Nov 23, row Nov 25), and christmasEvent stays off until the row merges.
Related: [[gameplay-engineer-2026-11-18-afternoon]], [[christmas-event-dec1-2026]], [[bounce-goal-5285]].
Christmas client half: Motion-FX's #5348 (claim #5347). The Nov 25 GE wiring has three hooks.
- UI.giftStall.setView({snowflakes, items={{id,name,cost,owned}}}) fills the stall.
- UI.giftStall.setBuy(fn(id)) sets the buy handler.
- The flakes read the Ready attribute on each SnowglobeFlake model, and the pop reads state.snowflakes.
Item ids: santa_hat, reindeer_antlers, knit_beanie, present_pile, snowman, gingerbread_house, stocking_wall, little_tree. Cat ids must match #5344: jingle, star_topper, sugar_plum.
Nov 19 UTC switch slots:
- Motion-FX: quickFirstRings 01:15, firstCatchWow 05:25, gemsShrink 07:30.
- GE: bigNet 03:20. GE's next switch goes at 09:35, then 16:05 or later, because the Thu 14:00 D1 hook keeps 12:00 to 16:00 clear.
- Nov 18 21:19: train #5351 merged #5319 companionMenu, #5336 companionTraits, #5321 perfectCatch, #5323 easyKeep and #5340 afkStay (#5319 closed by hand). #5352 rankUpSteps portrait fit is armed. All of these switches are still off.
- GE flip plan, Nov 19 UTC: goalNeedLine 09:35 (trigger set), nightLine 16:05, easyKeep 18:10, perfectCatch 20:15 (after Sync's pass), companionMenu 22:20 (after Sync's pass). companionTraits goes after a restart publish. afkStay goes only at a restart someone watches.
The 20:00 Nov 18 restart ran 20:01 to 20:12 onto v969, with CCU 5 before.
