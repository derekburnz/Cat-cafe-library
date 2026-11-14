---
name: cat-cafe-alpha-build
description: Engineer builds during the friends alpha (2026-10-27 evening): night F66, crates F53, Index rewards F54, codes F65, intro F72, the queue after it and contracts other threads asked for (F64 potions, F73 quests)
metadata:
  type: project
  modified: 2026-10-28T00:45:00.000Z
---

State at 2026-10-27 23:17 UTC (Gameplay-Engineer thread).

Merged earlier: #266 to #335 (F66 night, F52 to F54 golden fish, crates, Index rewards, F65 codes; save v7 to v9).

Also merged: #348 F72 intro (save v10), #351 F68, #357 F56 (save v11), #363 F74 Tackle, #368 spawn spacing, #376 sky, #379, #384 F76.

State 2026-10-28 00:45: F75 merged (#390, save v12; next free save version 13). F55 getaway #392 (CatchBurst remote) auto-merge on, main merged in. F77 town v3.1 engineer half is PR #402 (in review): nook zone replaces square, Layout.gateTurn/gatePosition, AreaSpec.gateX, alley arrivalEast, World.Signpost tagged TownSignpost (UI #396), Layout.pawPrints. Next: place Model-Agent's area sets (#401, contract assets/cat-cafe/exports/area-sets.md: pivot at centre on floorY turned by gateTurn, drop graybox paths and props, town-facing wall invisible but colliding, spots from manifest points_roblox), tell Tools-Agent when #402 and the sets land. F78 (#393): leave area "spare" out of IndexRewards' all count (UI #399).

F54 contracts: Index pages are the five areas, "all" and "decor_<pool>"; prizes in the IndexPrize shape paid by Services/Payout. Forever bonuses read from claims by IndexRewards.totals (caps GoldLuckMax 1.5, BaitSpeedMax 0.5). Bait readyAt fixed at placement; a filled Big Bowl keeps its readyAt.

F65 codes: playtest active; launch and group inactive (group needs Config.GroupId, 0 now). Before going public: give playtest an endsAt or set it inactive, switch launch on.

Asked for by other threads, build to these: F64 potions now PAUSE while away (Design 22:16, data-model 11/12b/14): save buffs[potionId] = seconds left, in game endsAt = now + left, written back on save and leave; offline earnings and rateAtLogout leave potions out; ProfileSync sends endsAt; UsePotion adds minutes up to PotionMaxMinutes. Character attribute ActivePotions (comma ids, oldest first, set on UsePotion, buff end, CharacterAdded). Plot attributes MysteryVisitorUntil and MysteryGiftAt; client builds visitor and gift tagged MysteryVisitor / MysteryGift under the plot; MysteryGiftResult(kind, id, count) with kind potion|lure|fish|spin; clearing an unopened gift sends no result (VFX #346). F73 daily/weekly quests and achievements (docs/design/cat-cafe/quests.md section 6, Derek approved 22:14) comes after F64.

Queue after the sets: F78, Debug.addXp (N219), Gavin's rows F57, F58, F60, F61, F59, F62, F63, F64, then F67 Drop walks home, then F73. UI-Engineer's 2f names: lockCat(uid, locked) F62, BuyDealerFood on the v0.8 DealerStock shape F59, night bait moon from bait.readyAt F60.

Merging (Derek 22:02, Tools-Agent 22:09): after review, call enable_pr_auto_merge (mergeMethod MERGE); only if refused ("clean" or "unstable") add the automerge label. Labelling is blocked by the classifier unless the review at the head commit was fetched first in its own command. CI's luau-lsp 1.70.1 rejects `local ok, err = pcall(f)` when f returns nothing; use xpcall or `local ok = pcall(f)`. The cloud analyzer does not catch it.

**Why:** a later thread building on these needs the contracts and the queue.
**How to apply:** check main and the last publish time before telling Derek something is live. Related: [[cat-cafe-golden-fish]], [[cat-cafe-rewards-build]], [[cat-cafe-intro-cutscene]], [[cat-cafe-qa-status]], [[cat-cafe-repo-public]], [[cat-cafe-v10-round4]].
