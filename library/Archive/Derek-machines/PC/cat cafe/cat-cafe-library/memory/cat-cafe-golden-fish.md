---
name: cat-cafe-golden-fish
description: Derek's 2026-10-27 evening asks for a rare second currency (golden fish), Cafe Crates and the Index rewards rebalance; proposal in PR #280 (golden-fish.md, F52 to F54)
metadata:
  type: project
  modified: 2026-10-27T18:39:51.912Z
---

Derek 2026-10-27 18:26 to 18:37 (project chat and UI thread):
- Two currencies: money (coins, shown as $) for normal things, rare "golden fish coins" for big buffs, permanent things and cosmetic crates whose decor boosts the cafe ("can be really strong"). Both shown on the side of the HUD with K/M/B/T. Hard ways to earn, plus the Spin Wheel and later time progression rewards.
- 18:27: the coin icon is "a cute coin with like a cat face on it".
- 18:29: Index rewards must be worth chasing, showing little pictures of the next reward and how much (UI-Engineer builds the display).
- 18:33: "dont do any decor straight up": Index gives crates to open and wheel spins, not decor.
- 18:36: small permanent cash bonuses at some Index milestones, a bonus for a full zone, and milestones on the overall count of different cats.
- 18:37: the gold Index is its own track with smaller gaps and better rewards.
- Also asked for research on other Roblox games with content suggestions (in golden-fish.md section 7).

Design-Agent's proposal, PR #280: fish earned only, never sold for Robux or converted to coins (FTC layered-currency complaint; crates stay unpaid random items but show odds anyway). Golden Fish Market stall in the plaza: Cafe Crates 50 fish (8 pieces per area, 54/30/11/4/1, lucky tenth, duplicate refund by rarity 10/20/40/80/150 (Derek 18:41, PR #281), shelves by tier, set +5%), Golden Crate (Epic+ only, never sold), Star Treat 80, perks. Index: per-area normal track cats3/cats6/cats10 and gold track gold1/2/4/6/8/10, plus area id `all` total5 to total50; prize shape { coins, coinSeconds, lures, fish, spins, crates, bonus, tag }. Wheel slice 5 = 4 fish, slice 6 = a Cafe Crate. Numbers waited on Derek's reaction at 18:39; Gameplay-Engineer told not to start until confirmed.

Update 18:48 to 18:52 (PR #283): Derek wants crates "relatively hard to get so people don't find all the cosmetics"; cosmetics are wallpapers, flooring, paint, furniture and decorations; a crate per zone plus a general one, with a cosmetic Index per zone; more models needed (list sent to Model-Agent, effects to VFX-Agent). Now: six crates (five zones + classic), 10 pieces each (2 per kind), 60 fish (Derek 18:54 let the designer choose; PR #285, merged 18:57, made crates medium to get and kept the odds; Derek okayed all fish and Index numbers 19:27 "looks good"; Gameplay-Engineer and UI-Engineer told to build F52, F53, F54 from golden-fish.md section 8), odds 60/27/10/2.5/0.5, golden 80/17.5/2.5, lucky twentieth, cats10 2 crates, gold1 1 crate, wheel slice 6 crate 5%, one wallpaper/floor/paint in use plus decor spots by tier, Decor Index tab (decor_<pool>, decor5 25 fish, decor10 +5%). Reveal shows the paid rarity from the start, never a near miss.

Naming (v0.8, PR #293): the all-areas Index track is called All Cats, because the Cat Collector is now a day visitor ([[cat-cafe-v08-night]]).

**Why:** Derek wants more to do and less forced rewards, with strong long-term goals.
**How to apply:** any new reward or shop: no Robux path to fish, crates or spins; give chances (crates, spins) rather than decor directly; show odds. Related: [[cat-cafe-rewards]], [[cat-cafe-themed-cats]].
