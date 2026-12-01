---
name: model-agent-2026-11-19-night
description: Model-Agent Nov 19 00:00-01:15 UTC: front doors frontDoors #5396, Fish Market walk-through #5399, chimney, chips, poster, townGround
metadata:
  type: project
  modified: 2026-11-19T01:13:43.344Z
---
Merged and switched on Nov 19 (silent publish, no restart):
- #5396 (closes #5385): new CatCafe_Plot_FrontDoor (doorsets.py build_front_open, style CafeOwn). The cafe's own front leaves stand open into the cafe and never move, plus a threshold over the 1 stud front wall depth (z -18..-17), where grass showed. CafeService.refreshDoors uses it as DoorFront when no door set is in use. Switch frontDoors went on at 01:04 UTC. Cafes built before the switch pick it up on their next refreshPlot or a rejoin.
- #5399 (closes #5398): Fish Market Fresh Catch board frame moved to the _Decor child (walk-through). Its legs, feet and frame had made a pocket with the crate and the post that wedged players.
- #5365 chimney, #5369 townGround (on 00:31), #5374 Cat Companion poster, #5376 decorChipIcons (on 01:03).
- decorChipIcons: off 01:53 to 02:27 UTC after Sync's 360 px FAIL. #5402 and #5403 merged (words shrink to 12 px, else picture only), Sync PASS on 5bef45391, switch back on 02:27 UTC. At 360 px every chip is picture only; Sync suggests the picked chip keep its word if a picture reads unclear (not done).
- frontDoors: Sync PASS 01:57 UTC. Fish Market walk #5399: Sync PASS 02:02 UTC. Sync checked all of these.
- chipPickedWord #5407 (closes #5406, coordinator ask): the picked Decor chip grows to keep its word on a phone. Merged 02:58, switch on 03:15 UTC. Sync asked for the 360 px check with each chip picked.
- Sync was asked to check the Town instance count, the chip fit at 360 px, the door walk-in and the Fish Market walk.

**Why:** the next thread should know these are live and only Sync checks are outstanding.
**How to apply:** never arm a PR labeled on-hold. #5339 Cherry Grove stays held (someone armed it at 00:31 and Model-Agent disabled it). Related: [[model-agent-lane]].

Nov 19 midday (Derek, 11:58 to 12:03 UTC): the Town Square walk ring (#5224 latte boxes) is removed for good ("remove the ring in town square its bad"): #5409, PR #5410. Paw prints patchy: areaWhole's town chunks (#5229) grabbed the TownGround models at start, which made them PersistentPerPlayer. Fix: #5411, PR #5412, where cutAll skips TownGround.TAG. Never put TownGround models back into areaWhole chunks.
- Nov 19 13:25 UTC: 8 tables #5441, PR #5448 (switch tablesEight; switch on as it publishes). Tables 7 and 8 are a back row at z 15.5 in the 60x46 room only (Layout.plot.tablesBig, WorldBuilder.setBigTables). Costs 25B (Tier 9) and 150B (Tier 10). cafefit.mjs runs out of wasm memory now, so a Studio look is needed for grown rooms.
- Review-QA PASS on #5448. HOLD tablesEight until after Derek's next restart: old servers clamp tables to 6 on load, so a Tables 7 buy would be lost on an old server. Turn it on right after the restart.
- 14:55 UTC Nov 19: tablesEight ON after the restart (e201ac4). Rummage bin now camp (33, -12.5) rotY 89.1 (#5454, #5469). Update poster scale 0.65, shows Christmas from 14:00 UTC Nov 19 (#5462). Treat Board spot (21.8, 5, 8.15) rotY 90, gift (20.6, 0, 8.15). Sync checks owed on all four.

Nov 19 17:59 UTC: Christmas town poster done. #5482 art is image 123740140740442 (dates clear of the name bar, face is 800x450 so bar starts at image y 433), #5484 hangs the Notify Me prompt 1.3 studs under the face. On phones the pill can sit behind the bottom HUD at some walk-up spots but stays tappable; left as is.

Nov 19 22:00 UTC: Derek asked for a Christmas advent calendar (limited Christmas cats as good as secrets, strong comeback rewards, hard Dec 1 date gate). Design writes the spec, GE builds; Model-Agent builds the calendar prop and new cat models from Design's spec.
Nov 19 22:26 UTC: advent art PR #5511 (Review-QA pass, auto-merge armed): CatCafe_Cat_PeppermintSwirl/Nutcracker/NorthernLights/SilentNight (exclusive, Secret look) and CatCafe_Square_AdventBoard (advent.py; _Door01.._Door24 hinged, negative Y turn opens; Prize01..24, PromptAnchor). Icons in exports/icons, teasers in project files Model-Agent/advent-calendar-2026-11-19/. Names sent to GE and Design.
Nov 20 11:40 UTC: #4656 plainFallback (#5529) on; Sync ran clean; #5537 merged 12:37 UTC deleted World/Placeholders.luau and the switch (clone of a missing model = plain grey block + one warning).
