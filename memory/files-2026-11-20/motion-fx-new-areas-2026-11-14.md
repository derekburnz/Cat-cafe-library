---
name: motion-fx-new-areas-2026-11-14
description: Motion-FX state for the 3 new areas (#4069 Snowy, #4070 Water Park, #4071 Castle), Dragon Keep (#4062) and Fusion Observatory (#4104): what merged, ids and what is left
metadata:
  type: project
  modified: 2026-11-14T09:16:35.185Z
---

Derek 2026-11-13 23:59 UTC: work through the 3 new areas, "make the rarer ones more special". Derek 2026-11-14 03:24 UTC (asleep): keep going through issues and PRs, go with recommendations, assume where needed.

Tracking issues: #4069 Snowy, #4070 Water Park, #4071 Castle. Area ids "snowy", "waterpark", "castle". Cat ids are the snake case of Model-Agent's names: Snowy rares snow_boots, ski; Epics ice, snow_leopard; white_tiger; blizzard. Water Park rares candy_apple, cotton_candy; Epics clown, water_gun; coaster; water. Castle rares jester, rogue; Epics knight, mage; queen; dragon_knight.

Merged by 09:16 UTC Nov 14: every Motion-FX PR up to #4166 (effects, sounds, gold copies via GoldTone, CustomerWalk leak fix for #3918: Luau weak tables are not ephemerons, drop by hand on Destroying).

Open at 12:45 UTC: #4168 (draft, after Sunday, see [[climb-parts-are-ladders]]); #4178 (spec runner forgives a level 2 only failure, the WASM Luau fault that hit ProfileSchema.spec on #4088; armed, after it merges merge main into #4088 and carry down); #4181 (claude/waterpark-tier9 on #4135: Water Park as Tier 9, switch tier9, spot (2400, -2400), Catalog.areaArt for the WaterPark spelling, crate ids funfair_*; not armed until Studio look). On top of #4181: Gameplay-Engineer's #4185 (Desert camp launch) and Model-Agent's Tier 10 #4184, which must empty PENDING in EffectsSignatureCatalog.spec. Gameplay-Engineer's stack is #4088, #4089, #4135; LiveFlags off count is main's plus 2, 3, 4 (5 with tier9). Before touching another thread's PR, message its owner.

Parked: Shove trail fix unseen in Studio (needs two players). #3845 walking strays waits on Gameplay-Engineer's choice (plain welds would switch off stray motion: Pose only poses unanchored bodies through Motor6Ds). No ambience beds for new areas (Derek 2026-10-27: the area song plays instead).

Studio test attributes: AreaAuroraTest "snowy,12", DragonRiseTest 1 to 5 or "3,ruby", DragonCardTest "rare,legendary,mythic", FusionFxTest "gold" or "rainbow", ReduceMotionTest = true.

Left to do: commons' prop motion; water flow, ride lamps, banners, gate moments once each area is built and wired (Snowy wiring is Gameplay-Engineer's #4094, Tier 8 is #4135); Ticket Booth moments (#4061); phone budget measurements.

Dragon Keep facts: Gameplay-Engineer calls `DragonRise.play({stage, keep CFrame, colour?, dragon?, tower?, cheer?}, onDone)`; flag `dragonKeep`. Model rig (PR #4081): Assets.Dragon.CatCafe_Dragon_Hatchling/_Whelp/_Drake/_Elder/_Crowned, nested child Models posed with PivotTo, no Motor6Ds, WingL and left legs on +X, front is -Z.

Fusion facts: FusionFx.swirl(tiles, centre, coat, onDone?), burst(target, coat), onBeat (start, meet, collect), set(coat?, ready?), collected(coat). Dome model `CatCafe_Camp_Snowy_FusionObservatory` with `_Slit_Glow`, GlowAnchor.

CI traps: Selene fails on unused functions and locals and is not installed locally; luau-lsp in CI is stricter than local analyze. UI gate: the #3883 Feedback bubble shows by itself 90 simulated seconds after each shard's setup; #4165 made CatchHudBack ignore it, but it can hit another scene when timing shifts (sturdier fix: gate setup puts the bubble away). A gate failure that passes alone but fails in a shard: reproduce with `node uigate.mjs --profile desktop --shard k/4`. See [[beam-texture-trap]], [[next-areas-plan-2026-11-13]].
