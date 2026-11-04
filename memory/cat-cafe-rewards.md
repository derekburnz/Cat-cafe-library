---
name: cat-cafe-rewards
description: Tip Jar playtime gifts, per-area Index rewards (F47, F48, data-model 11b) and the Spin Wheel station (F49, 11c), 2026-10-27: contract shapes and what comes later
metadata:
  type: project
---

Derek asked on 2026-10-27 for the reward screens in his reference games (UI plan artifact, wave 2). The UI thread asked for a contract, so the designer put two of them in the slice in PR #198 (reviewed; S60 makes F48 save version 5 so an old server cannot drop bookRewards and let milestones pay twice; an area's normal and gold Book pieces do not stack, `replaces`).

- Tip Jar (F47): Catalog.tipJar, 12 steps from 2 to 120 minutes. Coins steps pay max(minCoins, floor(dayRate x seconds)); the rest are foods up to a Caviar at 120 min. ClaimTipJar(step) is checked against sessionStartedAt (server time at profile load). Claimed steps are kept in memory only and reset each session. TipJarState { sessionStartedAt, claimed } is sent on load and after each claim. stats.tipJarClaims.
- Index rewards (F48; the Book was renamed the Index by Derek 2026-10-27 14:34, PR #213, before save v5 shipped): per area, milestones cats3, cats6, cats10 and gold10. Coins scale by area (300 / 1,000 / 3,000 / 10,000 / 30,000 at 3 cats), then foods, then an Index decor piece (Alley Mural Print, Park Bench, Mailbox Planter, Mushroom Lamp, Pipe Fountain, +5%, ids index_<area>), and the gold version (+10%) for all 10 as gold cats. ClaimIndexReward(areaId, milestoneId); saved profile.indexRewards; Catalog.indexMilestones and Catalog.indexPrizes (never the same name as the claimed map, reviewer S61); decor source "index", never sold. TipJarState.claimed is a dense array of 12 booleans.
- Spin Wheel (F49, PR #220, 2026-10-27): a station in a street plaza, not a HUD button (Derek 14:36). One free spin per UTC day plus banked spins from Tip Jar steps 11 and 12 (cap 20); six weighted slices, chances shown; SpinWheel() 14 studs, 4 s cooldown, 1/s; SpinResult(slice, amount); profile.spin, save version 6; never sold, no Robux item adds or speeds a spin, no near-miss landing. Index Boards at area entries are F50.
- Later: the Daily Treat calendar as a stand next to the wheel (common-features 11, never resets), Mail as a mailbox at each cafe, and rarity set rewards plus the all-50 reward (Alpha).

**Why:** the UI and engineer threads build the screens and payouts in parallel and need the same numbers.
**How to apply:** change prizes in data-model 11b first and tell both threads. Gavin's round 3 Q15 to Q18 may change them. Never add a Robux skip. Related: [[cat-cafe-design]], [[game-ideas-doc]].
- Derek 2026-10-27 18:29 and 18:33: Index rewards must be worth doing and show the next reward as little pictures with amounts (Index strip and area Index Boards, UI thread). No decor handed out straight: give crates to open for a chance at decor, or wheel spins, "gives the player more to do and less forced". Design-Agent is rebalancing; the UI asked for prize fields coins, lures {id=n}, spins n, crates {crateId=n} with a crate catalog entry and its odds shown (free random items still show odds).
- Superseded proposal (PR #280, #281; waits on Derek's okay): the Index gets a normal and a separate gold track per area plus an All Cats track, prizes with permanent bonuses, crates and spins, no decor; see [[cat-cafe-golden-fish]].
