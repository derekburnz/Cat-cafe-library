# Today's Deal: growth proposal for #3996 (Growth-Agent, 2026-11-14)

Goal: more spend days per payer, the Home signal that counts days with a purchase, not amounts. A small, plain buy that is new each day.

## The card
- One "Today's Deal" card at the top of the Store's Featured tab, the same size as one pack card.
- Fixed contents, fixed price, no random items, no odds needed.
- Text under the price: "A new deal every day." No countdown, no "only X left", no flashing. That fits the young audience rule.
- Once per player per UTC day. After the buy the card shows "Bought today. Back tomorrow with a new deal."
- Hidden until Tier 2, so it never adds to the first five minutes (quiet start).

## Rotation (by UTC day number mod 4)
All R$25, the price of Potion Pack S, so a small buy feels easy every day. Each is about 1.4x the value of the nearest normal pack, so it reads as a real deal without undercutting the bigger packs.

| Day | Contents | Nearest normal pack |
|---|---|---|
| 0 | 5 Big Money + 2 Swift Potions | Potion Pack S: 5 potions for R$25 |
| 1 | 7 Trait Tokens | 20 Trait Tokens for R$99 (about 5 per R$25) |
| 2 | 10 Steady Paw + 2 Big Money Potions | Steady Paw Pack: 10 for R$25 |
| 3 | 4 Big Money + 2 Swift + 2 Steady Paw Potions | Potion Pack S |

Trait Tokens only when the traitBundles switch is on; otherwise day 1 falls back to day 0.

## Build notes
- Four developer products (deal_0 to deal_3, R$25, regional pricing off), made with dev-products.yml and added to Config.ProductIds and products.json like the trait token bundles.
- Server picks today's deal from os.time() // 86400 % 4. ProcessReceipt grants only the deal that matches the day the receipt was made, and records the day in the profile, so a second buy the same day is refused before the prompt opens.
- Behind a switch (dailyDeal), off by default.
- Telemetry: store funnel sku product_deal_n, plus a deal_bought custom event with field 1 the deal number and field 2 the tier.

## How we judge it
Spend days per payer and payer conversion over 7 days, against the 7 days before the switch goes on. Also: share of deal buyers who buy again within 3 days, and whether pack sales drop (cannibalising).

## Open for Derek (settled at the recommended pick under his overnight OK, he can change it)
Price R$25 for every deal. The other option is R$15, which brings more spend days but also cuts into the R$10 to R$25 packs.
