# Store: easier to buy from, and the King Cat bundle (proposal, 2026-11-06)
By Monetization-Agent for Derek2. Issues: #1821 (Starter Bundle missing), #1822 (King Cat bundle), #1823 (store UX).
Nothing here is uploaded or changed yet. Products and prices need Derek2's OK first.

## 1. What the live store shows today (screenshot, Featured tab)
- One big King Cat Pack card (R$999), then small cards: 2x Money R$5, Long Nap R$199, Royal Cat R$599.
- Tabs: Featured, Passes, Cats, Potions, Codes.
- Missing: Starter Bundle (UI bug, fix in #1750) and the Cafe Pass (no season date until #1725, now merged).
- Cards say what you get, but not what it is worth, and the big card is a single item, not a deal.

## 2. What works in popular stores (sources: Game Developer "Best practices for in-game shops" ch. 3; Roblox DevForum Monetization Foundations playbook, commenters only)
1. Build each bundle around one wanted main item, add real extras, and make it clearly better than buying the parts. Keep options few so nobody has to do maths.
2. Labels: "Best Value" where the gain is checkable, "Recommended" to guide a choice, "Most Popular" only if true. One label per card; stacked badges weaken each other.
3. Show bundle savings correctly ("Worth R$X, you pay R$Y"). Never round a discount up.
4. A starter pack for new players, a rare item for veterans: show each player the offer that fits them.
5. A time frame and countdown only for real, event-tied offers. Fake scarcity breaks trust (and our policy).
6. Roblox guidance: say plainly what a purchase gives, and disclose odds for anything chance-based (we sell nothing random).

## 3. Proposal for our store (all inside monetization-policy: fixed contents, nothing random, no dark patterns)
A. Featured tab = one hero card plus three small cards, in this order: the bundle that fits the player (Starter Bundle until bought, then the King Cat bundle), Cafe Pass (with a "Season ends in X days" line), then best sellers.
B. Every bundle card lists its contents as icons ("King Cat + Grand theme + crown sign + ...") and a "Worth R$X" line, with one badge only.
C. Cats tab: the cat alone sits beside its bundle, so the bundle looks like the better deal. Each cat card says what it earns ("earns like a Mythical") in plain words.
D. Navigation: keep five tabs, add a small "New" dot on a tab that gained an item, and a "Yours" tick on owned items so people never re-buy. A greyed, ticked card beats a hidden one.
E. One tap to buy: the price button is the buy button, with Roblox's own confirm. No extra pop-ups.
F. Young-audience safeguards: no countdown that restarts, no "only N left" unless real, no guilt text, no pop-up on first join.
G. Owner test mode (#1774) lets Derek2 judge all of this without spending Robux.

## 4. King Cat bundle: draft for Derek2's OK
Contents (all fixed, none tradeable, nothing random):
- The King Cat (earns like a Mythical from the newest area).
- The Grand theme (cafe look).
- The crown sign style (already in the pack today).
- Extras to choose from, each already exists: a Money Potion set, a decor piece, or a cat accessory. Derek2 picks 1 to 3.
Also sold alone in the Cats tab: the King Cat by itself.
Prices: I need Derek2's numbers. Rule of thumb from the research: the bundle should be clearly cheaper than the parts added up, so show "Worth R$X" with the real sum of the separate prices (read from Roblox at runtime, never hard-coded).
Needs from Derek2: (1) which extras, (2) price for the bundle and for the King Cat alone, (3) OK to create the new Roblox product for the alone-cat (a new product id).
Build: Gameplay (Products/Catalog), UI-Engineer (cards, badges, Worth line), Design-Agent (icons, layout).
