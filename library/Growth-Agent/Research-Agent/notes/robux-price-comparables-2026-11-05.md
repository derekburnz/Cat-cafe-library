# Robux price comparables (for issue #1168)

Date: 2026-11-05. Research-Agent. Rough benchmarks from third-party guides and single-game examples; check live games (Rolimons, the Roblox catalog) before Derek sets prices. Derek approves every price.

## Passes seen in comparable games
| Pass type | Typical range (Robux) | Source notes |
|---|---|---|
| 2x Money / Income | 99 to 399 (most often 99 to 249) | creation.dev pricing guide; obby.fun guide (May 2026) says 199 to 399 for tycoons |
| Auto-collect | 149 to 299 | obby.fun (May 2026) |
| VIP (bonus + tag) | 199 to 499; high anchors 799 to 999 | Steal a Brainrot VIP is 499; Dress to Impress VIP is 299 monthly or 799 permanent |
| Blox Fruits 2x Money | 450 | not a tycoon, upper outlier |

## What this means for Cat Cafe
- Our money passes (2x R$5, 3x R$15, 4x R$25) are far below the 99+ range. Even the cheapest comparable 2x is about 20 times our price. The Long Nap at R$199 is already in range.
- Prices ending in 9 reportedly convert slightly better (creation.dev).
- Suggested starting point for Derek to consider (not a decision): 2x about 99 to 199, 3x and 4x as steps above, Auto-collect tips 149 to 299, VIP 199 to 499, second bait bowl 199 to 399.
- Gap: no reliable data found for developer-product coin pack prices. Needs a look at live games' shops.

## Paid random items (crate bundles in #1168)
From Roblox's official [paid random items page](https://create.roblox.com/docs/production/monetization/paid-random-items):
- Wheels, egg/capsule openers, enhancement items and luck boosts all count. So do gems or tickets spent on them (indirect purchases).
- Odds must be shown before purchase. If every item has the same odds, one line at the top of the list is enough.
- Items that change other odds must be explained, and displayed odds must update while a boost is active.
- Regional restriction: check `ArePaidRandomItemsRestricted`; when true, hide the offer, block the purchase with a calm message, or send the player elsewhere. Restricted users must not trade the outcomes.
- A June 2026 [TechTimes report](https://www.techtimes.com/articles/319148/20260626/koreas-loot-box-rules-push-roblox-disclose-item-odds-worldwide.htm) says odds disclosure rolled out globally after South Korea's rules. Single secondary source; confirm in Roblox's changelog.

## Sources
- https://www.creation.dev/learn/how-to-price-game-passes-roblox
- https://www.obby.fun/blog/roblox-game-pass-ideas
- https://deltiasgaming.com/?p=400270
- https://www.sportskeeda.com/roblox-news/dress-impress-gamepasses-all-passes-price-details
- https://create.roblox.com/docs/production/monetization/paid-random-items
