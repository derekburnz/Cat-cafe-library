---
name: model-agent-2026-11-14-afternoon
description: Model-Agent state at 12:50 UTC Nov 14: Water Park Crate models #4182, Castle Crate models #4187, Tier 10 Medieval Castle server change (#4184 claim), menu overlap audit #3990
metadata:
  type: project
  modified: 2026-11-14T12:43:03.446Z
---

Model-Agent, 2026-11-14 about 12:50 UTC. Follows [[model-agent-2026-11-14-midday]].

**Water Park Crate models** PR #4182 (branch claude/waterpark-crate-decor): six models, six style samples, twelve `funfair_` pictures with ids in `src/client/UI/Components/DecorPictures.luau`, museum ninth room. Review-QA PASS, set to merge itself. Motion-FX's Tier 9 PR #4181 uses my colours and does not add picture ids.

**Castle Crate models** PR #4187 (branch claude/castle-crate-decor, stacked on #4182): FeastBench, RoundTable, ShieldRack, ArmourStand, Door_Drawbridge_Front/_Back, CatFlap_Portcullis, six styles (KeepStone, RoyalTapestry, HallFlagstones, DragonScales, BannerRed, RoyalBlue), twelve `castle_` pictures, museum tenth room (roof clearance 3.4). Pictures: `/mnt/project-files/Model-Agent/areas/next-three-2026-11-13/medieval-castle/castle-crate-models.png` and `castle-crate-pictures.png`. Picture upload run was queued 12:42 UTC; ids then go into DecorPictures.luau and `exports/icons/castle-crate-asset-ids.md`.

**Tier 10 Medieval Castle server change** (claim issue #4184, branch claude/castle-tier10, based on Motion-FX's claude/waterpark-tier9 = PR #4181): Catalog (ten cats, tier 10 "Royal Cafe", area castle, Castle Crate twelve pieces with ids `castle_*`), Config, LateTiers FLAGS[10] = "tier10" (off by default), perk dragon_warmth, Layout.castle, wall perch spots greeter_5 and entertainer_5 (pass only), beds 15 and 16, Intro.camp castle branch. Must merge Motion-FX's next push (Intro.camp funfair branch, BATCH_SIZE 24 in run-tests.mjs) before the tests go green. Studio checks before the switch: perches, beds, nook, stuck poses.

**How to** (model PR steps that cost time to rediscover): after `build_all.py --only ...` restore `exports/manifest.json` `assets` list to HEAD order with new ones appended; decor pictures are rendered at 512 into `exports/icons/decor/` and copied at 256 into `exports/icons/decor256/`, the 256 copies are what upload-image.yml uploads (inputs branch, owner "group", path space separated); ids come from the job log lines "Uploaded ... rbxassetid://".

**#3990 menu overlap audit**: `uigate.mjs --devices` then `--tablets` from tools/cloudcheck takes well over 30 minutes and all four cores; findings go to `/mnt/project-files/Model-Agent/menu-overlap-audit-3990/`.

**Update 13:50 UTC.** Sprinkles (Starter Bundle cat) rebuilt as PR #4190 (armed; popup picture rbxassetid://125781962090599; part names ending `_Candle_Glow` and `_Cherry_Glow` must stay, Motion-FX's #4193 reads them). Tier 10 server change is PR #4201 (stacked on #4181, closes #4184; merge each new push of claude/waterpark-tier9 into it; Waves.spec needs `runsFor` scaled by area count or it runs out of memory). #4187 is armed only after #4182 merges.

**Admin Wheel server side** (#4195, claim #4203, branch claude/admin-wheel stacked on Motion-FX's claude/bowl-frenzy = PR #4200; handed over by Gameplay-Engineer, PR due before Sun Nov 15 14:00 UTC): `shared/AdminWheel.luau` (8 prizes, odds 22/22/15/15/10/8/6/2), `AdminWheelService` (remotes AdminWheelSpin / AdminWheelResult, `PlayerState.adminWheel`), admin kind `wheel` so `/admin wheel [now]` works, spin marked in `codesRedeemed` under "giftw"+hash (no save field), 3x money = potion `admin_money_potion` with `PotionDef.tipsOver = 2` outside TimedTipsMax, started by `PotionService.give`. Studio hook `Debug.adminWheelPrize(player, prizeId)`. Wheel window: Design-Agent mocks, effects: Motion-FX.
