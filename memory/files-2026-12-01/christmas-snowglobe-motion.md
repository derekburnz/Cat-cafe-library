---
name: christmas-snowglobe-motion
description: Christmas Snowglobe Village (Dec 1 2026 20:00 UTC launch): Motion-FX work due Wed Nov 25, cat ids, what reuses Harvest/Snowy
metadata:
  type: project
  modified: 2026-11-18T16:54:32.909Z
---

Derek Nov 18: Harvest Hollow goes to the vault; Christmas Event starts Tue Dec 1 20:00 UTC (was Dec 12). Spec: /mnt/project-files/Design-Agent/christmas-2026-12-12/snowglobe-village-spec.md. Limited area "Snowglobe Village" inside a giant snow globe, portal in Town Square.

Motion-FX due Wed Nov 25: globe portal (new; start from riftSwirl), snowfall (Presets snowfall + HarvestFx air pattern), fireplace and tree lights night glow (CampGlow/Campfire/ArcadeGlow pattern), idles for 8 cats, stall buy sparkle (HarvestFx pin/pie beat).

Cats: gingerbread, snowball, candy_cane, tinsel, jingle, mistletoe, sugar_plum, star_topper. Signature beats: star_topper's floating star glows at night; jingle has a bell jiggle.

Model-Agent sends tag names (globe, portal, fireplace, tree lights, stall) by about Nov 23. Estimate given: 3 build days + 1 review day.

Model-Agent Nov 18 17:10 UTC (PR #5294, not merged then): cat part names, same on _Sit and _Work bodies. Neon glow parts: CatCafe_Cat_StarTopper_Star_Glow (floating star, glows at night), CatCafe_Cat_StarTopper_Bulbs_Glow (tree lights on back), CatCafe_Cat_SugarPlum_Gem_Glow (tiara gem), CatCafe_Cat_SugarPlum_Wings_Glow (wing edges). Swing part: CatCafe_Cat_Jingle_Bell, pivot at its hang point. Village tags still by Nov 23.

Village part names (Model-Agent Nov 18 18:20 UTC, PR #5326; previews Model-Agent/snowglobe-village-2026-11-18/): globe CatCafe_Snowglobe_Portal_Glass, CatCafe_Snowglobe_Portal_Spin (child Model pivoted at globe centre, Seconds attr 18), CatCafe_Snowglobe_Portal_Portal_Glow (7 x 8.6 way in, front -Z), CatCafe_Snowglobe_Portal_Glow (wreath, bulbs); fireplace = existing CatCafe_Decor_StoneFireplace (_Fire_Glow, _Fire_Bob) placed by GE; CatCafe_Snowglobe_Set_003_TreeLights_Glow (all bulbs, string lights, windows), CatCafe_Snowglobe_Set_006_TreeStar_Glow (child pivoted at middle, 18 up); CatCafe_Snowglobe_Stall_Glow; snow box CatCafe_Snowglobe_Set_007_Snowfall (108 x 108, 6 to 40 up, invisible); sky CatCafe_Snowglobe_Set_001_Sky_Glass; pickup CatCafe_Snowglobe_Snowflake_Glow.
Part 1 (#5320, merged or armed): SnowglobeFx snow near tag SnowglobeCentre, swirl at tag SnowglobePortal; GE will tag exactly those names.

**How to apply:** start the portal and snowfall before the tags land; wire tags when Model-Agent posts them.
- #5327 (part 2) Review-QA passed and armed Nov 18 18:25 UTC. Later notes: the spin base is taken when the model is first seen, so if GE ever moves the village after client parenting, retake the base; a flake part that streams in after the spin started lands unrotated (invisible for scattered flakes).
- World side (from GE, Nov 18 18:30): #5334 (claim #5333) World/SnowglobeWorld + Services/SnowglobeService, village at (-2400,0,2400), globe on Harvest's arch spot (-21,55); switch christmasEvent added by Motion-FX (GE reuses it). Manifest turns are Blender yaws: Roblox yaw = -turn.
- Cat beats #5344 (Effects/ChristmasCats, Nov 18 19:20): Jingle bell jiggle via o.bell, Star Topper/Sugar Plum glows via LocalTransparencyModifier. Left for Nov 25: stall buy sparkle (waits on GE's stall window).
- Sync globe look before Nov 29: 26 wide globe at (-24,35) must clear the Day Cart and walk ring; walk round it on a phone.
- Nov 22 15:30 UTC (new project): stall buy sparkle built as Effects/GiftStallFx (issue #5641, PR #5642): plays on a Snowflake drop within 30 studs of tag SnowglobeStall, so it needs no hook from GE's buy remote (UI.giftStall.setBuy still uncalled). All Motion-FX Christmas items are now built.
