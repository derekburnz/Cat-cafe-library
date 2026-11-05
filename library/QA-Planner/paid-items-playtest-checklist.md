# Paid items playtest checklist (QA-Planner, 2026-11-05)

For Derek2. One row per paid item: what it should give in game and how to check it. Sources: `games/cat-cafe/tools/opencloud/passes.json` and `products.json` (names, prices and descriptions), `Catalog.products` (potion pack contents), `docs/design/cat-cafe/cafe-pass.md`. Prices are Robux.

**Before you start:** play on a test account in Studio or a private server, not your main save. Check the purchase prompt before you confirm: a test purchase should not charge real Robux. After each buy, rejoin once to confirm it was saved. Console must show no new errors. Mark each row PASS or FAIL with a screenshot.

## The 14 game passes (bought once, kept forever)
| # | Pass | R$ | Should give | How to check |
|---|---|---|---|---|
| 1 | 2x Money | 5 | All cafe income x2 | Note the HUD money rate, buy, rate doubles. Rejoin: still x2 |
| 2 | 3x Money | 15 | Income x3; takes the place of 2x (they do not stack) | Rate goes to 3x the base, not 5x |
| 3 | 4x Money | 25 | Income x4; takes the place of 3x | Rate goes to 4x the base |
| 4 | Long Nap | 199 | Full pay while you are away, up to 16 h (half pay, 8 h without it) | Leave, rejoin: the Welcome Back screen pays the full rate; compare to a no-pass account |
| 5 | VIP | 25 | +10% cafe money, a VIP chat tag, a gold VIP plate on the sign | Rate +10% in the Money boosts row; tag in chat; gold plate on your cafe sign |
| 6 | Cat Accessories | 149 | Dress cats in bows, hats and more; a dressed cat earns +15% | Open the dress-up menu, dress a cat, its earnings rise 15% |
| 7 | Uniform Styles | 149 | New uniform styles for every job, and +15% cafe money | New styles appear in the Staff menu; rate +15% |
| 8 | Cafe Style | 249 | A new cafe theme and name tag, +50% cafe money, rich visitors 25% more often | Theme and tag selectable; rate +50%; rich visitors a bit more frequent over a long watch |
| 9 | Grand Cafe Theme | 799 | The grand cafe look, +150% cafe money, twice as many rich visitors, +1 job slot at every tier | Theme shows; rate +150%; one extra job slot open at your tier |
| 10 | Extra Slot | 149 | One more job slot, so one more cat can work | Staff menu shows one more open slot; a cat can fill it |
| 11 | Royal Cat | 599 | Duchess Marzipan joins your cafe, earns like a Legendary cat from your newest area; cannot be traded | Cat in your list; try to trade her: refused |
| 12 | King Cat Pack | 999 | King Croissant (earns like a Mythical cat from your newest area) plus the Royal Crest sign style; cannot be traded | Cat in your list; Royal Crest in the sign styles; trade refused |
| 13 | Golden Pond | 99 | Collect the Fish Pond from anywhere, plus a golden pond look | Collect the pond from far away; golden look shows |
| 14 | Second Bait Bowl | 149 | A second bait bowl, two baits at once, same upgrades as the first | Place two foods at once; both finish; upgrades apply to both |

For every pass also check:
- [ ] Buying twice is refused or shows "already owned" (no second charge)
- [ ] The Store card changes to Owned
- [ ] Rejoin: the effect is still there

## Developer products (bought many times, except the Starter Bundle)
| Item | R$ | Should give | How to check |
|---|---|---|---|
| Potion Pack XS | 10 | 2 Big Money Potions | Bag shows +2 Big Money |
| Potion Pack S | 25 | 3 Big Money, 1 Swift, 1 Steady Paw | Bag shows each count |
| Potion Pack M | 49 | 5 Big Money, 3 Swift, 2 Steady Paw (10 potions) | Bag counts |
| Potion Pack L | 99 | 10 Big Money, 6 Swift, 6 Steady Paw (22 with 2 bonus) | Bag counts |
| Starter Bundle | 99 | Sprinkles (cat), 10 Big Money, 5 Swift, the Bakery Stripes sign style; once per account | Cat and sign style appear, potions in the Bag; the second buy is refused |
| Cafe Pass (paid track) | 299 | Unlocks the paid track of the running season; no potions at buy time | Pass screen shows the paid track unlocked; reached levels can be claimed; levels not reached cannot |

For the potions:
- [ ] Drinking one starts its timer (Big Money +50% money for 30 min); a second of the same kind adds time, never over 24 h
- [ ] Tip potions together add at most +100% money
- [ ] Buying while a potion runs does not waste it

## Cafe Pass (Season 1: Maple), more detail
- [ ] Pass XP comes from quests only (+100 per quest line, up to 800 per level, 30 levels); nothing sells a level
- [ ] Free track: a reward every second level (spins, fish, potions, income minutes, Classic Crates); claim once, a second claim is refused
- [ ] Paid track (after buying): a reward every level (the [Maple] tag, uniform colours, accessories, decor, a frame, potions, the Maple Muffin cat at level 30); named items stay forever
- [ ] Spins over the bank cap turn into 10 golden fish each
- [ ] Buying mid-season unlocks the paid rewards for levels already reached
- [ ] Season end: unclaimed reached rewards are paid on the next join (paid only if bought), then XP resets; items stay
- [ ] The Maple Muffin and pass items cannot be traded or gifted

## Policy checks (young audience)
- [ ] Every price shows in Robux before confirming; no countdown or "last chance" pressure
- [ ] Nothing paid is random (potions and items are fixed, named)
- [ ] Odds, where any random reward exists, are visible
