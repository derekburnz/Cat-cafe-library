---
name: cat-cafe-specs-nov1
description: Index of the Cat Cafe design specs F87 to F103 written 2026-11-01 by Design-Agent, with their files and PRs
metadata:
  type: project
  modified: 2026-11-01T22:54:52.529Z
---

All of these are in docs/design/cat-cafe/, with features.md sections 2t to 2ac.
- **F87** easy-start.md: IntroAutoPlay false, a first catch that cannot fail, context tips, the feedback button, funnel v2. #586 and #591.
- **F88, F89** luck-and-rare-moments.md: the Lucky Cat statue, Luck x1 to x3, a Lucky Day every 4th day (replaces the Cat Parade), big pull cards, the decor quality bar and the Gold Leaf redo.
- **F90** cats-make-orders.md: a 12-item menu, Barista bob, Waiter head tray. Post-launch.
- **F91** front-lawn.md: 6 spots and coin pieces. Post-launch. Stays coin-bought, pending Set 6.
- **F92** playing-together.md: the pal bonus +10%/+15% and Team Rescue. F97 removes its pal collect.
- **F93** catch-rework.md: the net swing, circles 3 to 7 by rarity, nets widen bands only, harder rescues. #596.
- **F94** rewards-and-shops.md: no shop food in prizes, at most 2 pictures (3 for big prizes), a Fresh Catch potion shelf every 5 min by day, one night dealer stock per server per night, "money" not "tips" (Money Potion). #601.
- **F95** economy-ladder.md: area multipliers 1, 3, 9, 27, 81; KeepUpRarities empty ; tier costs 8k, 350k, 27M and 800M, raised 2026-11-02 to 10k, 500k, 40M and 1.2B (v2, #719) after F97's wave Epic made one-go T5 7 h; Tier 2 then 12k (v2.1, #868) after QA's cannon-trip Pace put Tier 2 at 9.8 min; Tier 3 and later prices x4, x8, x16; offline 50% for 8 h free and 100% for 16 h with the Long Nap pass; passMultiplier after potions; coin prizes halved; the Big Bowl a flat -2 min; potions stack to 24 h. #605.
- **F96** starter-cat.md: the free Bellhop Cat (exclusive, Rare rate, newest area), gated on tutorialStep 5 until the game is in a group, then on IsInGroupAsync. Asks never rewarded. Cafe Pass XP in quests.md section 8. #609.
- **F97** notes-10-28-to-10-30.md: tip piles pay at once, decor from crates only, food about 4x dearer and scaled 1, 1, 4, 8, 16 by tier, one Golden Fish picture, buff chips in place of stars, a silhouette Index without the Spare page, one Epic+ stray per wave per area. #615.

Pace model (F95): Tier 5 at about 10 h in one go, or day 5 at an hour a day. QA's Pace.spec (#664) is the check now; costs rise when it finds a tier too fast (rule v0.8).

Written 23:00 to 23:11 after Derek's 22:59 before-release rule (features.md 2ad to 2ah):
- **F98** leaderboards.md: Index, Playtime, Money (best rate without potions), top 50 all time plus weekly; Town Square chalkboards, Index Top tab, crown for top 10; writes off in Studio; hidden list in a DataStore. #619.
- **F99** rainbow-coat.md: third coat rolled before gold at 0.5% (rescue 1%), x3 money, flowing bands, glow, trail, spawn beam and toast, Rainbow Index tab and track, rainbowLuck cap 1.0, Collector x10. #622.
- **F100** camp-extras.md: Picnic Basket (Park), Yard Sale (Neighbourhood, 2 crates a day at 40 fish), Fish Pond (Woods, 2 fish per 30 min, holds 24), Lost and Found (Sewer, daily free prize); state on cannon picker cards. #625.
- **F101** rescue-rally.md: every weekend UTC, server bar, 30 points a player, prizes at 25/50/100%, Rally Crate, 4 paid laps max. #626.
- **F102** trading.md: cats only, Tier 3, safe zones, versioned offers, pending trade record, kill switch flag, lopsided warning. #627.
- **F103** crate-reel.md: Derek's 10-28 sideways crate spin; 40 tiles, won piece tile 34, 15 tiles/s, 0.8 s ease-out, stop at about 2.9 s every time, tiles 26 to 37 never rarer than the prize; replaces the card reveal (golden-fish.md 4) and moves F89 2b's rare glow to the stop. #629.
Not specced: cat team battles and the QoL list (Set 6 Q10, Q11).

**Why:** a later thread needs to know which asks are already specced.

**How to apply:** check this list before writing a new spec, and link [[cat-cafe-launch-plan]] for build order.
