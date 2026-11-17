---
name: cat-cafe-bait-dealer
description: Cat Cafe bait bowl (F28, #108), night dealer (F32, #110) and rescue minigames (F27, #115) contract: anchors, remotes, sync fields, prompts, tags, debug hooks
metadata:
  type: project
  modified: 2026-10-28T12:58:38.554Z
---

Bait bowl (F28, PR #108, merged 2026-10-27). Lures are no longer equipped and thrown at street spots: each owned plot has a bowl in its front garden. Plot-local anchors BaitBowl (9, 0, front garden z) and BaitCat (10.6, same z, rotY 90) plus folder Plot/Bait (Bowl, Food with attribute LureId, Cat with BaitKey catId@placedAt, CatId, Rarity, Shiny, OwnerUserId). Plot attribute BaitReadyAt. Remotes UseLure(lureId) and ResolveBait("tame" | "letgo"), each 1/s; within Config.BaitBowlRangeStuds 12 to add food, BaitResolveRangeStuds 20 to resolve. A cat arrives after Config.LureWaitSeconds 600 and is rolled at use time (rarity, cat via Catching.pickBaitCat, ShinyChanceBait 0.02, charm). ProfileSync carries bait = {lureId, readyAt, cat?}; cat is filled only once readyAt has passed, so a rejoin shows the right state. The client builds its own ProximityPrompt "BaitPrompt" on its own bowl only (Add food / Check / See the cat). Tame adds the cat with method "bait". EquipLure, equippedLure and Layout.lureSpots stay until QA's abuse client stops firing EquipLure. Studio: CatCafeDebug:Invoke("baitReady", player) skips the wait.

Night dealer (F32, PR #110, merged 2026-10-27). A cart parks mid-street at night start and leaves at day start: Layout.dealerCart (0, 0.1, 0) rotY 90, NPC at (5.4, 0, -0.4) relative to it, both grounded by bounding box. Model "DealerCart" tagged DealerCart, attribute Open, ModelStreamingMode Persistent, prompt "DealerPrompt" (range DealerRangeStuds 12 minus 2). Stock is per player from src/shared/Dealer.luau: 3 slots, window = floor(os.time() / DealerWindowSeconds 600), seeded from UserId, window and tier with its own Park-Miller generator, weights from Catalog.dealerSlotWeights; bought marks in profile.dealer clear only when the window moves forward. Remote BuyDealerFood(slot, lureId), 2/s; the server recomputes the slot and refuses on a mismatch ("Fresh stock just arrived"). Server sends DealerStock {slots = {lureId, cost, bought}, restocksAt} on change, after every buy attempt, and nil once by day. Client fires Moments DealerArrive and DealerLeave; UI side is UI.dealer.setStock / open / setCart.

Rescue minigames (F27, PR #115, merged 2026-10-27). RescueService owns stuck cats (CatService keeps strays and carry). Traps: alley TrashBin x2 (west z -30, east z 22 to keep off plot 6's lane spawn) and GarbageBags, park RescueTree x2 and TrashCan; anchors tagged RescueSpot with TrapType and RetryAt, trap model "<spotId>_Trap" beside it. RescueBegin -> RescueChallenge {kind bar|shake_catch|circle, startsAt, phase, speed, zoneWidth, zones, hitsNeeded, paws, endsAt}; RescuePress (no time, stamped) and RescueCancel; RescueResult(spotId, hits, pawsLeft, done, success). Marker maths in shared/RescueMarker, rules in shared/Rescue. Trees: hits-1 shakes then one Pro Net circle. Retry 3 s others, 6 s self. Debug spawnStuckCat(catId, spotId?, shiny?). Moments RescueStart/Hit/Miss/Drop/Done/Fail/Cancel.

Bowl levels, harder catching and stuck poses (2026-10-28): [[cat-cafe-bowl-levels-difficulty]].

**Why:** the UI, audio, VFX and QA threads build against these names.
**How to apply:** check the live code first if the PRs have merged since; see [[cat-cafe-world-layout-v2]], [[cat-cafe-ui-state]], [[cat-cafe-pr-stack]].
