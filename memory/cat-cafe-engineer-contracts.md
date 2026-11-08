---
name: cat-cafe-engineer-contracts
description: Server hooks other threads (VFX, Model, QA, Animation) expect from Gameplay-Engineer for F89, F99 and QA debug, as agreed 2026-11-01
metadata:
  type: project
  modified: 2026-11-01T23:38:16.699Z
---

- F89 2c Gold Leaf (Model-Agent #630): StyleController paints walls deep cream, PaintTrim parts metallic gold, sign letters gold; other paints leave PaintTrim alone. SecuredRare after a camp check-in once F89 is decided.
- F99 rainbow coat (VFX #633, README hook 18): Variant = "rainbow" on every rainbow cat model (strays, HeldCat, working and resting plot cats), set before parenting, next to Gold; clearing it restores colours; leave coat colours alone after. RainbowSpawned(areaId, catId) to all once the stray is in Workspace with CatId and SpawnedAt. SecuredRare(userId, catId, rarity, gold, variant) with variant "rainbow", fired for every rainbow secure, Common included. Config.RainbowAnimateMax = 10. Send VFX-Agent the PR number.
- QA-Planner debug hooks (rows S64 to S71, #628): force rainbow on the next stray (F99); RallyForce and set a player's Rally laps (F101); tradeMinTier 0 for one server (F102); force a Spin Wheel slice (F94, S63). Debug entry: game.ServerStorage.CatCafeDebug:Invoke(...).
- Sound #634: F100 Moments.CampExtraCollect Signal<string, Vector3> on the collecting client when the server confirms CollectCampExtra (ids picnic, pond, lostFound; Yard Sale stays a Purchase); F88 attribute LuckyDay (bool) on ReplicatedStorage.Clock, true at a Lucky Day's sunrise, false at dusk; F99 SecuredRare 5th arg as above, strays carry Variant.
- F90 walking (Animation #645 Effects/CafeWalk): CafeWalk.go(cat, route, {faceAt?, tray?, speed?, arrived?}) -> false if it cannot go; route = world points on the cafe floor (Logic.strollRoute(station, chair.Aisle, chair.Approach)); CafeWalk.home(cat, done). Tray Model is the engineer's to make and destroy. CustomerController only calls go/home.
- F97 section 2 (UI #658): set `source = "crate"` on the four coin rows in Catalog.decor; the Decor screen then hides them until owned and never shows a price.
- F97 section 5 (UI #665, 11-02): drop the charm stars from the CafeService "X is working as Barista" toast (near line 948); do it in the F97 PR.
- Claim All (UI-Engineer 11-02, Derek's 10-28/29 list, before release): remote ClaimAll(what "daily" | "weekly" | "achievements"), refresh() then every finished unclaimed slot in order (achievements in catalog order), each marked before paying as payQuest/onClaimAchievement, set prize via the existing check, one toast, one QuestResult(paid), one sync; nothing ready refuses "Nothing to claim yet"; 1 a second; telemetry per quest. UIController wires UI.events.claimAll(what) to Net.fire("ClaimAll", what); add Config.QuestClaimAll = true in the same PR.
- Passes (Tools-Agent 11-02): Grand Cafe is a pass (R$799) on Config.ExtraSlotPassIds; Royal cat (R$599) and Grand cat (R$999) are passes too. Tell Tools-Agent when that code lands; it sends the four F95 pass ids for Config once Derek adds game-pass read/write to the key. EquipBest.openSpots does not read passes.slots yet (QA asked to be told when it does, to re-run Pace 24x).
- Intro copy (Animation #631): tag only the copy "StagedCharacter"; HeldCat child plus CarryingCatId, NetLevel, NetHidden like a player; Carry.luau places the HeldCat each PreRender.

- F88 Lucky Cat statue (Model-Agent 11-02 07:11, PR to come): models CatCafe_Plot_LuckyCat_0 (plinth plus LUCKY CAT sign, no paw) to _5, pivot at plinth base centre, front -Z to the street, at plot space (-5.1, 0, -16.1) (Model-Agent removes the left potted shrub there). Levels 1 to 5 have child Model <asset>_Paw (pivot at shoulder, rests raised; wave turns it about its own X) and Attachment PawHinge on the body. Server swaps the model when lucky_cat changes; attribute Level on it.

**Why:** these are promises made in thread relays; a new thread would not see them.
**How to apply:** build each with its feature PR and tell the named thread the PR number.
