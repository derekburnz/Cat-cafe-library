# Cat Cafe shop and Cafe Pass

Monetization-Agent, 2026-11-01, from Derek's answers at 22:31 (key-stats-plan section 8). Split with Design-Agent (their note 22:34): Design-Agent owns the free offline rule, the free starter cat stand and where the like, favourite, group and notification asks sit, plus renaming "tips" to "money". This file owns everything sold for Robux and the Cafe Pass. Prices are the normal prices; launch week is half price (section 4).

## 1. Rules for everything sold

- Nothing sold is random. No Robux path reaches golden fish, crates, spins, bait food, cats from the bowl or anything that changes odds. Lucky Potion, Gold Rush Potion and Quick Bait Potion stay earn-only (the first two change odds; Quick Bait speeds bait, which the gdd rules out for Robux). That keeps the whole shop outside the paid random item rules.
- No Robux purchase grants coins directly (no coin packs, no money bags on the pass). Coins buy bait food, so sold coins would turn every food into a paid random item (monetization-policy section 2.5). Multipliers and Money Potions raise income instead.
- Paid help is allowed (Gavin round 4 Q15, Derek 22:31) but never touches shoves, carry, catching windows or golden fish.
- No shop pop-up on join, buy and decline buttons the same size, a decline is respected for the session, price shown in Robux before the Roblox prompt, prices read from MarketplaceService at runtime (never hard-coded), no countdown timers anywhere.

## 2. Catalog

| Item | Type | Price | What it does | Notes |
|---|---|---|---|---|
| 2x Money | pass | R$5 | All cafe income x2 | The easy first purchase (Derek 22:43). |
| 3x Money | pass | R$15 | All cafe income x3 (replaces 2x) | Shown only once 2x is owned. |
| 4x Money | pass | R$25 | All cafe income x4 (replaces 3x) | Shown only once 3x is owned. The whole ladder is R$45. |
| VIP | pass | R$25 | VIP chat tag, a gold VIP plate on the cafe sign, +10% money | Derek's low-cost VIP (2026-10-30). |
| Long Nap | pass | R$199 | Offline earnings at 100% for up to 16 h (free: 50% for up to 8 h) | Config hooks OfflineRatePass and OfflineCapPassSeconds (Design-Agent). |
| Cat Accessories | pass | R$149 | Bows, hats, collars for any cat; a cat wearing one earns +15% | Bonus on every dressed cat. |
| Uniform Styles | pass | R$149 | Alternate colours for the four role uniforms; a cat in a styled uniform earns +15% | Bonus on every working cat. |
| Cafe Style | pass | R$249 | A full cafe theme plus a chat tag; +50% cafe income and rich visitors 25% more often | Medium buy with a big bonus (Derek 22:44). |
| Starter Bundle | product, once per account | R$99 | Starter-only cat, 10 Big Money Potions, 5 Swift Potions, a cafe sign style | The starter cat earns like an Epic from the player's newest area (the Keep Up rule), so it stays useful. |
| Potion Pack XS | product | R$10 | 2 Big Money Potions | Repeatable; the same R$5 a potion as the bigger packs. |
| Potion Pack S | product | R$25 | 5 potions: 3 Big Money, 1 Swift, 1 Steady Paw | Repeatable. |
| Potion Pack M | product | R$49 | 10 potions, same mix | Same price per potion. |
| Potion Pack L | product | R$99 | 20 potions plus 2 bonus, stated on the card | The only bonus; no "best value" badge. |
| Royal cat (name by design) | pass | R$599 | Shop-only cat, earns like a Legendary from the newest area | Fixed, never random. Unique model (Model-Agent). |
| Grand cat (name by design) | pass | R$999 | Shop-only cat, earns like a Mythical from the newest area | Fixed, never random. Unique model and effect. |
| Grand Cafe theme | pass | R$799 | A full premium cafe makeover; +150% cafe income, rich visitors twice as often and one extra role slot at every tier | Big buy with a huge bonus (Derek 22:44). Stacks with Cafe Style. |
| Cafe Pass, paid tier | product, per season | R$299 | Section 3 | Derek's range was R$150 to 500. |

Every medium or big item carries a real in-game bonus (Derek 2026-11-01 22:44: nobody buys something big or medium with no in-game reward). The bonuses raise income, rich visitors or role slots only. They never change odds, catching windows, shoves, bait speed or golden fish.

One-time items are game passes (Tools-Agent 2026-11-02): Roblox keeps ownership, so no saved receipt is needed. Only repeatable or consumable items (potion packs, the Starter Bundle with its potions, the Cafe Pass season) are developer products. Every pass shows on the game's Store tab on the website, so a player can buy 4x Money without 2x; the code takes the highest money pass owned.

How the bonuses combine: Cafe Style and Grand Cafe add into the cafe multiplier with tables, espresso and decor (owning both is +200%). Cat Accessories and Uniform Styles multiply each cat's own pay (x1.15 each). The money ladder applies last, after potions. A player who owns everything, with a Big Money Potion running, earns about 4 x 1.5 x 3 x 1.32 = 24 times a free player's cafe at the same tier, before the extra role slot. Money never skips the cats each tier needs, so ranking up still takes catching. Design-Agent and QA re-time Pace.spec for a free player, a 2x player and an everything player. If the everything player reaches Tier 5 in under about an hour, raise the later tier costs or the cat requirements, never cut a bonus someone paid for.

Shop-only cats work in any role, show on a separate Exclusive page and do not count toward tier "different cats" or the Index, so ranking up stays earned by catching. Derek decided 2026-11-01 22:42: exclusive, never gone. Shop cats stay for sale for good.

Price ladder: R$5, 10, 15, 25, 49, 99, 149, 199, 249, 299, 599, 799, 999. The genre median pass is R$180, most common R$99 (Statroblox, October 2026).

Why the money ladder is so cheap (Derek 2026-11-01 22:43): he has seen games price these at R$5, R$15 and R$25 and earn 20 to 50% of their revenue from them. I found no public data to confirm the share, but the logic holds. Many young players carry a few leftover Robux, a R$5 item turns them into payers, and Roblox ranks on spend days and Robux per user across all players, not per payer. After Roblox's 30% fee the ladder earns 3, 10 and 17 Robux. The big revenue comes from the cats, the theme, the Cafe Pass, Long Nap and the Starter Bundle. Turn regional pricing off on the R$5 to R$25 items if Creator Hub allows it, because a regional discount has no room left at that price. Read `ladder_step` and the share of first purchases that are 2x Money after two weeks.

## 3. Cafe Pass (battle pass)

- Season length 6 weeks, 30 levels, 800 pass XP per level (24,000 for the full pass). The season's end date is shown as a date, never a ticking countdown.
- XP comes from quests only: each daily quest 100, the Big Request 200, the daily set bonus 200 (800 a full day); each weekly quest 400, the weekly set bonus 400 (1,600 a full week). Achievements pay no pass XP, because they count from history and would let veterans skip levels on day one. Free and paid players earn XP the same way.
- Pace: all dailies on 5 days a week plus the weeklies is 5,600 XP a week, so the pass finishes in about 4.5 weeks. A casual player (3 dailies on 3 days, one weekly) reaches about level 12.
- Free track (everyone, a reward every second level): potions of any kind, spins, golden fish, Classic Crates, coins as "N minutes of income". These are free, so they may be random.
- Paid track (every level): fixed rewards only. Big Money, Swift and Steady Paw Potions, named cosmetics (specific cat accessories, uniform colours, decor pieces), a season chat tag and the season cat at level 30. Never crates, spins, golden fish, odds-changing potions or coins.
- Buying the paid tier mid-season unlocks every paid reward already reached. Rewards reached but not claimed when the season ends are granted automatically. No buying levels for Robux.
- Season items return later (a rerun season or the shop), so nothing is lost forever (Derek 2026-11-01 22:42: exclusive, never gone).
- Season 1 starts with going public, so it shares the launch week half price.

## 4. Launch week

- Every pass and product above is half price for the first 7 days after the game goes public (Cafe Pass R$149, Grand cat R$499 and so on), except the money ladder and Potion Pack XS, which are already as cheap as they go.
- The shop shows "Launch week: half price" with the normal price struck through. No timer, no "last chance" copy; the sale just ends.
- Tools-Agent sets the launch prices in Creator Hub and restores them on day 8. Regional pricing stays on.

## 4b. Roblox Plus, Premium and private servers

Derek's note of 2026-10-30 (Premium players' playtime pays the creator) describes Premium Payouts, which Roblox replaced with Creator Rewards on 2025-07-24. What pays now (Roblox Plus page, 2026-10-30):
- A player who subscribes to Plus through the game's own prompt (PromptRobloxSubscriptionPurchase) earns us 250 Robux a month for their first three months, up to 750 per subscriber, held 60 days.
- Plus subscribers get 10 to 20% off in-game purchases and Roblox pays the difference, so we earn the full price. The shop must read prices with GetProductInfoAsync or they show the wrong price to subscribers (already a rule above).
- Plus subscribers get paid private servers free, and we earn 70% of the server price, up to 100 Robux, for each subscriber who spends 60 minutes a month in a private server they made in our game.

Plus or Premium perk: +10% money and a small Plus badge on the cafe sign for any player with Plus (HasRobloxSubscription) or Premium (MembershipType). Non-members see one "Get Plus" card in the shop that opens Roblox's own subscription prompt. Never a pop-up, and the perk stays small so free players don't feel left out.

Private servers: change from free to R$50 a month. Plus subscribers then get them free and each one who plays an hour a month in one earns us 35 Robux. Everyone else pays about 60 cents a month. Free servers would earn nothing from Plus subscribers. Friends still play together for free on public servers through invites and joins, and those also count as co-play days.

## 5. Prompts and gates (facts for Design-Agent's easy start)

- Roblox gives a game no way to check whether a player liked it, and HttpService cannot reach roblox.com. A like can only be asked for, never rewarded or gated.
- Notifications can never gate anything (Roblox's notification rules forbid requiring them). The opt-in prompt only shows to players 13 and up, at most once per 30 days.
- Joining the group is checkable on the server (IsInGroupAsync), so it is the safe gate for the free starter cat once the group exists.
- Favourites: only the player's own client can check one (PromptSetFavorite, then GetFavoriteAsync), and an exploiter can fake it. Keep the favourite ask reward-free like the like ask; the DevForum consensus treats rewarding either as not allowed, though no staff source says so. Ask for a favourite and notifications separately, after the first tame. Details in Tools-Agent/like-favorite-check.md.

## 6. Analytics

Log the shop on the server: `shop_viewed`, `purchase_prompted` and `purchase_completed` per SKU (the robux_purchase funnel in analytics-plan.md 4.4), plus `ladder_step` (2x, 3x, 4x) and `pass_level` per season. Watch prompt-to-complete per SKU and the share of payers whose first purchase was 2x Money or a Potion Pack S.

## 7. Open with Derek

1. Limited items: decided 2026-11-01 22:42, exclusive and never gone.
2. Names and looks for the starter cat, the Royal cat, the Grand cat and the season 1 cat (Design-Agent and Model-Agent).
