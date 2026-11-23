---
name: todays-deal-contents-2026-11-14
description: Derek's rule for Today's Deal (no potion packs, only genuinely good items) and the deal pool built for it (#4238, PR #4246)
metadata:
  type: project
  modified: 2026-11-14T17:44:55.365Z
---
Derek 2026-11-14 17:12 UTC: Today's Deal must never be a potion pack ("those suck"); only genuinely good stuff, e.g. 10 gold crates from the player's best area, trait tokens, 250 golden fish.

Built by Design-Agent in PR #4246 (issue #4238), same four R$25 products deal_1..deal_4: 1 = 250 golden fish (fallback, not random); 2 = 10 Trait Tokens (only where token bundles may be); 3 = 10 golden crates of the best open area ("highest_golden"); 4 = Golden Haul, 5 golden crates + 100 golden fish. Crate deals are paid random items: odds on the card ("Odds: Epic 70%, Legendary 24%, Mythical 6%") and shown only where CafeService.dealCratesOk (policy read, paid random not restricted), else deal 1.

**Why:** Derek's own words; potion deals felt worthless.
**How to apply:** never add potions to any deal or deal-like offer. After #4246 merges, run Dev products set with fromFile=deal_N for each deal so Roblox's prompt names match products.json. Picture: Design-Agent/todays-deal-2026-11-14/todays-deal-new-cards.png. Related: [[store-and-afk-2026-11-12]].
