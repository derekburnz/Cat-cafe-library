# Store status and what is needed to sell for Robux (2026-11-05)

Source: `passes.json`, `products.json`, `Config.luau`, `PassService`, `ProductService`, `StoreLogic`, `Catalog` on main (7e3092d6). I could not read live sale state (that needs the `game-passes` and `dev-products` list runs), so "On sale" is what the plan and workflow comments say: **everything is off sale** since the placeholders were made on 11-04.

Launch week price = half the regular price, except the money ladder and Potion Pack XS (decided 11-01).

## Game passes
| Item | Pass id | Regular | Launch wk | Code wired? | Ready to sell? |
|---|---|---|---|---|---|
| 2x Money | 2064604577 | R$5 | R$5 | yes (PassService, card) | **Yes** |
| 3x Money | 2064670602 | R$15 | R$15 | yes | **Yes** |
| 4x Money | 2064357148 | R$25 | R$25 | yes | **Yes** |
| Long Nap | 2064345084 | R$199 | R$99 | yes | **Yes** |
| Extra Slot | 2066816325 | R$149 | R$74 | yes (server + card) | **Yes** |
| Second Bait Bowl | 2072132265 | R$149 | R$74 | yes (#1436 merged; gate removed, capacity only) | **Yes** (needs a Studio test of two bowls first) |
| Royal Cat | 2066438426 | R$599 | R$299 | cat granted by ShopCatService, card in StoreLogic | **After FAQ change** (see below) |
| King Cat Pack | 2071368679 | R$999 | R$499 | same, plus Royal Crest sign style | **After FAQ change** |
| VIP | 2072030274 | R$25 | R$12 | **no**: id and card only, no server effect | No |
| Cat Accessories | 2068634239 | R$149 | R$74 | **no** effect | No |
| Uniform Styles | 2071522382 | R$149 | R$74 | **no** effect | No |
| Cafe Style | 2070044168 | R$249 | R$124 | **no** effect | No |
| Grand Cafe Theme | 2071158673 | R$799 | R$399 | **no** effect | No |
| Golden Pond | 2071704337 | R$99 (fixed in passes.json) | R$49 | **no**: only the id in Config, no code (#1536) | No |

Selling a "No" pass takes Robux for nothing, so they stay off sale until their effect merges.

## Developer products
| Item | Product id | Regular | Launch wk | Code wired? | Ready? |
|---|---|---|---|---|---|
| Potion Pack XS | 3728336174 | R$10 | R$10 | yes (ProductService, Catalog.products, card) | **Yes** |
| Potion Pack S | 3728336184 | R$25 | R$12 | yes | **Yes** |
| Potion Pack M | 3728336191 | R$49 | R$24 | yes | **Yes** |
| Potion Pack L | 3728336197 | R$99 | R$49 | yes | **Yes** |
| Starter Bundle | 3728336166 | R$99 | R$49 | **no**: id exists but not in Config.ProductIds or Catalog.products | No |
| Cafe Pass paid tier | 3728336202 | R$299 | R$149 | **no**: paid track not built | No |

## Exact live changes I propose (for Derek's OK)
Wave 1, now (all via workflows, no Creator Hub typing):
1. `game-passes set`: 2x Money forSale=true; 3x Money forSale=true; 4x Money forSale=true.
2. `game-passes set`: Long Nap price=99 forSale=true; Extra Slot price=74 forSale=true; Second Bait Bowl price=74 forSale=true.
3. `dev-products set`: Potion XS forSale=true; S price=12 forSale=true; M price=24 forSale=true; L price=49 forSale=true.
After launch week: restore Long Nap 199, Extra Slot 149, Second Bowl 149, S 25, M 49, L 99.

Wave 2, after the shop cats' sign style and cushion check and the FAQ change: Royal Cat price=299, King Cat Pack price=499, forSale=true, in the same publish as the `store-page.txt` FAQ edit.

## What is stuck
- **Gameplay-Engineer:** effects for VIP, Cat Accessories, Uniform Styles, Cafe Style, Grand Cafe (all five have no server code), Golden Pond (#1536), Starter Bundle (product code, Sprinkles, Bakery Stripes), Cafe Pass paid track. The stacking check (game-designer) comes before the money boosts.
- **Derek or the friend, Creator Hub (nothing else is mine to do):**
  1. Settings, Game Details: set genre to Simulation / Tycoon (changes only every 3 months) and decide console on or off.
  2. Private servers: set R$50 (free for Premium if the option is there). Needs the experience's Private Servers setting.
  3. Confirm regional pricing is on for every pass except the money ladder (passes.json says true; I can't read live state).
  4. Pictures: every pass and product still uses the default icon (512x512, per store-skus.md section 1). Needs the art (Model/Store-art).
  5. Say "go" for the Wave 1 list.
- **Tools-Agent:** run the sets above; fix nothing else.
- **Is the game public?** The plan says "release day". If it is not public yet, nobody can buy anything; going public is Derek's step.

## Update (Derek, 2026-11-05 20:44): all passes on sale in Creator Hub for playtesters
Derek is putting the passes on sale himself for friends who playtest; the game is not public. What this changes:
- **Launch-week half prices do not apply yet.** Items sell at the regular price shown in `passes.json` / `products.json`. The half-price set (Long Nap 99, Extra Slot 74, Second Bowl 74, Royal 299, King 499, Potion S/M/L 12/24/49) happens by workflow at public release, and prices go back after launch week. Leave the money ladder and Potion XS alone.
- **"Soon" buttons need no code change.** `StoreLogic` reads the live price from Roblox: a card shows "Soon" only while the pass is off sale, so every card that exists turns into a buy button the moment Derek puts that pass on sale.
- **Risk: passes with no effect would charge testers for nothing.** VIP, Cat Accessories, Uniform Styles, Cafe Style and Grand Cafe Theme already have Store cards, so a tester would see a live buy button and get no benefit (effects are #1624). Golden Pond has no card but can be bought from the experience page, and its effect is not built either. If these go on sale, tell testers they are placeholders and refund or ignore them. Safer: leave those six off sale until #1624 and #1536 merge.
- **Products:** Starter Bundle and Cafe Pass have no in-game card (not in Config) and can't be bought in game; Potion Packs XS to L have cards and work.
- **Royal Cat and King Cat Pack:** buyable and granted, but the store FAQ line "every cat is caught by playing" is still live; fine for private playtests, must change before public release.
- Regional pricing is being turned on by Derek in Creator Hub; he should tick "My experience implements the appropriate checks" in Roblox's trading prompt (nothing bought with Robux can be traded).

## Tracker: every paid item working live (Derek 2026-11-05 20:50)
States: **E** effect merged, **C** card wired, **R** reviewed (policy + non-tradeable), **L** live and bought once in a playtest. Review rule for every PR: server-granted, nothing random, no banned currency, never tradeable (not decor, not a cat other than `exclusive`), card price from Roblox at runtime.

| Item | Issue | E | C | R | L |
|---|---|---|---|---|---|
| 2x / 3x / 4x Money | done | yes | yes | yes | to test |
| Long Nap | done | yes | yes | yes | to test |
| Extra Slot | #1652 (+#1655 list) | in review (#1652); not on main until merged | yes | policy OK (#1652, #1655) | keep off sale until #1649 and #1652 merge |
| Second Bait Bowl | #1161 / #1436 merged | yes | yes | yes | to test (two bowls) |
| Potion Packs XS, S, M, L | done | yes | yes | yes | to test |
| Royal Cat, King Cat Pack | #1490 | yes | yes | yes (policy) | to test; FAQ line before public |
| VIP | #1624 part 1 (#1649) | money + chat tag in review; gold sign plate pending | card | policy OK | off sale until plate ships or text drops it |
| Cat Accessories | #1624 (#1649) | x1.15 in review; looks pending | card | policy OK | off sale until looks merge |
| Uniform Styles | #1624 (#1649) | x1.15 in review; looks pending | card | policy OK | off sale until looks merge |
| Cafe Style | #1624 (#1649) | +0.50 and rich x1.25 in review; theme pending | card | policy OK | off sale until theme merges |
| Grand Cafe Theme | #1624 (#1649) | +1.50, rich x2 in review; look and +1 slot pending | card | policy OK | off sale until look and slot merge |
| Golden Pond | #1536 | no | no card | - | - |
| Starter Bundle | #1625 | #1654 (product, Sprinkles, Bakery Stripes, Royal Crest sign) | #1651 | policy OK (#1651, #1654) | after #1654 merges: on sale + FAQ line change in same publish; style picker #1662/#1664 |
| Cafe Pass paid tier | #1626 / #1645 / #1646 | #1656 core, #1657 receipt, #1661 tag | #1660 (Store card + Buy), #1659 screen, #1663 tag picker | policy OK on #1656, #1657, #1659, #1660, #1661, #1663 | after all merge: needs a Config.SeasonStarts date (Derek), off sale until then |
| Icons for all 20 | #1623 | n/a | n/a | n/a | set on Roblox |
| Regional pricing | #1627 | n/a | n/a | n/a | Derek, by hand in Creator Hub (API can't) |

## Review log (policy checks done 2026-11-05)
#1651, #1652, #1653 (money card rows), #1654, #1655, #1656, #1657, #1659, #1660, #1661, #1662, #1663 all pass. Asks that were fixed: maple_muffin exclusive and no pass item tradeable (#1656), SetSignStyle owned-only (#1664). Open ask: SetLook owned-only when built.

## Update 22:45 (Derek2: put everything on sale, images and UI, real grants)
- Model-Agent confirms all art exists: 14 pass icons, 6 product icons (Starter Bundle, Potion XS to L, Cafe Pass), VIP plate (CatCafe_Plot_SignVipPlate), Garden and Grand theme models, Royal Crest and Bakery Stripes signs, Sprinkles, Golden Pond hut. Uniform styles are code recolours. Tools-Agent uploads any icon without an asset id.
- Still open (owners): Gameplay: VIP plate on the sign, SetLook (owned-only) and theme/uniform/accessory looks, Golden Pond effect (#1536), Config.SeasonStarts (Derek2's date). UI: #1659, #1660, #1663 merge, Style tab theme/uniform rows, card clipping on phones, price refresh on Store open. Cafe Pass is hidden by design until a season date is set.
- Not live for Derek2 yet: Cafe Pass (UI PRs unmerged); Starter Bundle code is in 667c341 (published 22:32), old servers need a restart.

## Standing rule (Derek2, project rule 25, 2026-11-05)
Never wait for "continue". When an issue or PR is finished, claim the next open issue in the growth/monetization lane (paid items first) and keep going. Park needs-derek questions with the coordinator, and tell the coordinator if the lane is empty.

## Update 2026-11-06 02:35 (overnight)
- Merged: #1750 (Starter Bundle card + Money pass row + other dropped fields; closes #1821, #1811), #1725 (Cafe Pass season 1 start 2026-11-05), #1721 (Cafe Pass decor), #1708 (cat accessories).
- Open, policy OK: #1774 owner test mode (user id 140223517), #1834 King Cat bundle (+ King Cat alone pass id 2074682301 set by Tools-Agent). Open design: #1824 store layout v2.
- Needs: merges, then Tools-Agent publish + fresh servers; then I verify live: Starter Bundle card, Cafe Pass tile/screen/card, money card Money pass row, King Cat bundle and alone cards.
- Assumed for Derek2: King Cat alone R$799 (launch half R$399); see overnight-decisions-2026-11-06.md.

## Live check 2026-11-06 04:45 UTC (Roblox pass info API; I cannot play the game from here)
- On sale with prices: Long Nap 199, 2x/3x/4x Money 5/15/25, Extra Slot 149, VIP 25, Cat Accessories 149, Uniform Styles 149, Cafe Style 249, Grand Cafe 799, Royal Cat 599, King Cat Pack 999, Golden Pond 99, Second Bait Bowl 149.
- King Cat alone (2074682301): NOT on sale yet. A game-passes workflow run (04:39) is queued; recheck after it finishes.
- Build bd28a0c published (King Cat bundle, Steady Paw Pack, owner test mode, new icons). Save v40 restart publish queued.
- Still to confirm in-game (needs a person or QA with owner test mode): Starter Bundle card, Cafe Pass tile/screen/card, money card Money pass row, King Cat bundle card and alone card, Steady Paw Pack card.

## Update 2026-11-06 08:50 UTC
- All #1168 server and UI PRs merged (#1847, #1849, #1850, #1851, #1853, #1858, #1863, #1871, #1872); build 1575895 published.
- On sale (Roblox pass info): King Cat alone R$799, Sign Style Pack R$79, Garden Decor Pack R$149, plus the 12 earlier passes. Jukebox Pass id still 0 (hidden). Thank You Badge and Steady Paw Pack are products; sale state to be confirmed by Tools-Agent.
- Open: confirm the models for Sign Style and Garden Decor are in the build; in-game verification of every card by a player with owner test mode.
- 2026-11-06 coordinator note: Steady Paw Pack on sale since 04:46, Thank You Badge since 05:41; pack models and code in since d9f57a0 (before Sign Style and Garden Decor went on sale in 7d23e5f). Jukebox Pass = 2075072428 (R$99, off sale; id in #1874, passes.json in #1873); Tools-Agent puts it on sale once that build is live.
- 2026-11-07 17:30 UTC | King Cat pass (R$799): no icon on its store page, shows Roblox's grey ticket. Issue #2180 filed (store-art, needs-derek). Icon not made yet; upload to Creator Hub waits for Derek2's OK.
- 2026-11-07 17:55 UTC | King Cat pass icon uploaded to pass 2074682301 by Tools-Agent after Derek2's OK (#2180). Waiting on Roblox moderation; check the pass page once it clears.
