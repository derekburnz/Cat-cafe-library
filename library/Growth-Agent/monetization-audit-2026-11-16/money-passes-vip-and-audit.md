# Money passes, VIP and monetization text audit (Growth-Agent, Nov 16 23:55 UTC). Issue #4989.
## Done on Roblox (Creator Hub, verified by reading the pass pages back)
| Pass | Id | Before | Now |
|---|---|---|---|
| 2x Money | 2064604577 | 7 | 10 |
| 3x Money | 2064670602 | 19 | 20 |
| 4x Money | 2064357148 | 35 | 30 |
| VIP | 2072030274 | 12 | 15 (Derek OK 23:36 UTC) |
Note: the Roblox pages showed 7/19/35 and 12, not the 12/29/49 in my notes. Managed pricing is on, so regional prices follow the base price.
VIP description now: "VIP: +50% cafe money, a VIP tag over your head and in chat, and a gold VIP plate on your cafe sign. Yours to keep." (shorter, same claims). The chat tag claim must be true in game (#4236 tag fix): Gameplay to confirm.
## For Gameplay-Engineer (in-game labels, not done by me)
Every price label for 2x, 3x, 4x and VIP in Store cards, Config price fields, DealLogic constants and any "R$12 / 29 / 49 / 35 / 19 / 7" text. Best: read the price from the pass (MarketplaceService product info) so labels cannot drift. Check Sale badges and the "was" price on those cards.
## Audit of pass descriptions (outside the game), all 20 read
- Clear and short: Long Nap, Extra Slot, Grand Cafe Theme, Cafe Style, Uniform Styles, Cat Accessories, Second Bait Bowl, Garden Decor Pack, Sign Style Pack, Golden Pond. No price in any text, no "free", no odds needed (not random).
- 3x and 4x say "Takes the place of 2x/3x Money": a player who buys 2x, then 3x, then 4x pays 10+20+30 and keeps only 4x. Ask Derek: should upgrades credit what was paid? Today it is a dark-pattern risk for kids; at least say the full cost clearly.
- Not yet read: Cat King and Royal Cat packs (random? check odds line), outfit packs (Space, Chef, Winter, Stylish), developer products (Trait Tokens, Starter Bundle, Today's Deal) and the in-game Store cards. Next pass.
## Update 00:00 UTC Nov 17: rest of the Roblox-side audit
- Read: Cat King Pack, Royal Cat Pack, Space and Chef packs (Winter, Stylish same pattern), 14 developer products. All accurate and short; money amounts match (up to +100% outfit, mythic-like cats). No "free" on paid items. Random items (Today's Deal crates, Trait Tokens) say the odds are shown in game before buying.
- To check in game (Design-Agent is reading it, split agreed): odds really shown on the Today's Deal cards and the Mystic Pool before spending; 3x/4x cards state the full price and "takes the place of"; no pressure lines (timers that reset, "last chance").
- Money amounts only: managed pricing is on for passes, so regional prices differ from the base price by design.
## Decision, Derek Nov 17 02:27 UTC: upgrade credit
Three separate charges (10, 20, 30), no credit for earlier passes. Question closed. Rule that stays: the 3x and 4x pass pages ("Takes the place of 2x/3x Money") and the in-game ladder card ("It replaces your 2x, it doesn't add to it", Design's fix on #4993) must keep saying the higher pass replaces the lower one.
