---
name: gameplay-engineer-2026-11-19-morning
description: GE Nov 19 morning batch (12:05 UTC on): seven switch PRs from Derek's asks, armed by Review-QA; switch each on the hour it publishes
metadata:
  type: project
  modified: 2026-11-19T12:33:02.245Z
---
Derek's asks from Nov 19 12:05 UTC. Each PR is armed by Review-QA. Turn each switch on the hour it publishes (no restart).
- #5420 walkUpCarry (#5415): the cannon ask works right after a drop off. Cause: the prompt hides while carrying, and the carry put the ring on the 2 s settle.
- #5421 areaCannonRings (#5416): cannon rings show again inside areas (townRings had hidden them).
- #5425 cannonReturnNow (#5417): the cannon menu opens the moment the rummage bar ends. Sync should check on a phone that the loot card is not hidden behind the picker.
- #5427 secretDouble (#5418): Secret share x2 (1/100 to 1/50, Eclipse 1/10 to 1/5) through Catching.secretShare. FoodOdds shows the same share. Plain foods show no Secret row (an older gap; adding one is a possible follow-up).
- #5429 keepNoEvent (#5428): Dragon Keep hides and refuses event cats (DragonKeep.eventCat checks area "harvest"). Before Dec 1, add the Christmas cats (jingle, star_topper, sugar_plum) to eventCat.
- #5430 tipPileOldest (#5422): the client drops its oldest tip pile, as the server does. Before this fix, the first pile stayed on the table.
On 12:51 UTC: walkUpCarry, areaCannonRings, cannonReturnNow. On 13:02: secretDouble, keepNoEvent, tipPileOldest.
Later asks (armed or in review): #5432 secretCompanionBig (Secret companion +60%/+0.90, +10% per area to Castle x1.9), #5437 bowlWalkQuiet, #5443 bowlHintRetry (new server's switches arrive late, so catchFirst default hid the bowl food ask) plus #5444 server age field (tell Growth when on), #5446 guard so rareCustomers (#3889, never on) can go on: it does Derek's rich/mystery any-seat ask, #5447 topTraitCompanion (on at once) and topTraitsMore (new trait ids: on only after a restart; decision card to Derek). #5441 8 tables moved to Model-Agent. #5440 rich customer with no bag: Sync reproducing.
Restart DONE 14:48 to 14:53 UTC (restart-servers.yml, countdown "300 120 30 0", build e201ac4, v1011). Then on: topTraitsMore 14:54, secretTraitTile 14:55, tablesEight 14:55. Also on: rareCustomers 14:00, bowlWalkQuiet 14:19, tomorrowBoard 14:37 (Growth told). Closed: #5439 #5440 #5441 #5445 #5449.
On 13:32 to 13:57 UTC: secretCompanionBig, bowlHintRetry, topTraitCompanion. #5444 live 13:53 (v1006, Growth told). #5451 tomorrowBoard (#5449) armed: switch on at publish, tell Growth (2-day D1 read). Nit for later: tomorrowCard.try should gate on TomorrowBoard.shows. Day 2 AwayNotify text needs a Creator Hub template (Derek).
Open: #5470 walkUpCardWait (the cannon ring waits for the new cat card; Derek 14:34 bug), so turn it on at publish. Derek is testing the cannon after the restart.
LiveFlags anchors used: tomorrowBoard, bigTreats, vipBoost, codes, newcomerQuiet, rankUpSteps, christmasEvent, townGround, cannonCloudsEarly, chipPickedWord, decorChipIcons, milestoneFunnel (see [[gameplay-engineer-2026-11-19-night]]).
