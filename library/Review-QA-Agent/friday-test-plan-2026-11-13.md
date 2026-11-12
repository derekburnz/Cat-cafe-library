# Friday update test plan (2026-11-13, 5 PM Toronto = 22:00 UTC)

Written by Review-QA-Agent 2026-11-12 12:40 UTC from Derek's asks of 12:21 UTC. Contents: Speed Shoes (new featured item, 500 golden fish base, on sale, faster while carrying a cat), three golden crates as the gift, the same party as Thursday, Secret cats switched on, one restart at 22:00 UTC. Numbers marked "spec" are filled in when Design-Agent's spec lands; the checks do not change.

## What the code looks like today (main, 2026-11-12)

- Walk speed 20, carry speed 16 (`Config.CarryWalkSpeed`), getaway rush 24 for a few seconds, town bonus +4 with no cat.
- Carry speed already adds Swift Paws (`SwiftPaws.bonus`) and the Swift Potion (`Potions.speedBonus`) in `CatService.setSpeed`. The rush never takes Swift Paws.
- The featured shelf is `Catalog.mysteryItems` (Backpack 400, Long Net 320). New items go at the end of the list.
- `Config.UpdateGift` holds one gift with `fish` and `spins` only. A crate gift is new code.
- Older servers drop item, perk and cat ids they do not know when they save.

## Review gates (every PR, before merge)

1. Speed Shoes
   - The item id is new and saved, so it ships behind a switch that is OFF by default and goes on only after the restart. A buy on a new server followed by a join on an old one must not lose the shoes or the fish.
   - Price: base 500, sale 375 from Friday 22:00 UTC for one week (spec: docs/design/cat-cafe/update-2026-11-13.md), switch `speedShoes`, the sale ends when the featured week ends, the price the server charges is the price shown, golden fish only, bought once, never for Robux.
   - Speed: the bonus applies only while carrying a cat. Not while walking empty, not on the rush, not while a catch or rescue holds the player still (speed 0 stays 0).
   - Stacking and limit (Derek 2026-11-12: 12:27 UTC "dont put a flat cap let it stac", then 12:31 UTC "limit on carrying speeds"; Design-Agent's rule on #3523): boosts stack, no flat cap of 20, but with shoes a carrier stops at their own no-cat walk speed minus 1. Checks: plain carry 19 (walk 20); with a Swift Potion 23 (walk 24); with Swift Paws carry never reaches the walk speed; shoes never make a carrier slower than the same player without them; the rush (24) is unchanged.
   - Speed is set on the server only. No remote takes a speed. A second buy is refused. A buy with too few fish is refused and takes nothing.
   - Backpack carrying two cats: the bonus is the same for one or two cats.
   - Drop, tackle, check in, death and rejoin all put the speed back to the right value (no speed left over after the cat is gone).
2. Featured slot swap
   - Speed Shoes becomes the featured item at the Friday publish, Backpack goes back to 400 with no sale tag, and players who own the Backpack keep it.
   - The rotation order for weeks already announced does not move (new item at the end of the list, or the spec says how the slot is forced).
   - The Mystery Market card, the HUD featured tile and the What's New row all name the same item and price.
3. Crate gift
   - Three golden crates, once per account per gift id, paid 3 minutes after the restart like Thursday's.
   - A full crate shelf: the spec must say what happens (my recommendation: the gift waits and pays when there is room, it is never lost and never overwrites).
   - The new gift config replaces the Thursday one. Anyone who has not claimed the 100 fish by then loses it. Fine if Derek knows; say so in the go or no-go.
   - #3526 (Saturday gift, id 2026-11-14) must be rebased on top so Saturday does not bring back an old config.
   - The banner shows the crate picture and count. The client refuses a gift bigger than its cap.
4. Party: same code path as Thursday (global 2x money for the hour, boosts). Check the start and end times are Friday's, and that Thursday's party is not still marked as running.
5. Secret cats (switch `secretCats`)
   - Nebula and Glitch are the new looks (#3534) and Derek has said yes to the picture.
   - 1 in 100 of a Mythical. Catch game is the harder one from the spec. The catch saves, shows in the collection, trades and sells like any cat.
   - No rollback before the restart: an old server would drop a Secret cat id on save, so the switch goes on only after every server is new.
   - In ads and store pictures a Secret cat is a dark shape only.
   - Glow (#3544, Motion-FX-Agent): a wild Secret cat glows the whole time it is out; an owned one glows in a cafe (walking, perched, carried, in the Backpack); other players see it; gold and rainbow Secrets still read as gold and rainbow; nothing shows through walls; phone frame cost inside the VFX budget; with `secretCats` off nothing changes.
   - Difficulty, roaming and spawn call (#3545): the catch uses 8 circles, 0.50 shrink, 0.64 window, trust 26, flee 72, 8 rescue hits, tries unlimited; a wild Secret roams at 9 studs a second over a 15 stud radius and never leaves its area or goes through walls; the banner and chat line "A Secret cat is roaming the [area]!" show once to players in other areas of the same server, also in the Rare Cats tab, and are never dropped by the #3539 thresholds; bait and rescue Secrets make no server announcement; with `secretCats` off nothing changes. Review also: the announce cannot be fired by a client, and it is rate limited per spawn.
   - Banner (#3540) and Speed Shoes trail (#3543): Studio look for the black shapes and the tap; the trail shows only while carrying and moving with the shoes on.
6. Restart run: same sheet as Thursday (#3424). Merge freeze from 21:00 UTC, player count at 21:47, publish with the 10 minute warning at 21:48, restart about 22:00, switches on after the restart in the written order, gift at 22:03.

## Cloud checks I run on every Friday PR

- `analyze.mjs --tests` clean, the feature's own spec, plus Catalog, Codes, Gift, Secret, CatDress, MysteryMarket and Carry specs.
- UI gate on phone, tablet and desktop for the Mystery Market, the featured tile, the gift banner and What's New. Small phone (a06) for the Market card.
- Merge with main at the exact head, save version unchanged.

## What needs Derek in Studio

The steps are in `Review-QA-Agent/studio-list-2026-11-13.md`. One sitting, about 15 minutes, any time Friday before 20:00 UTC (3 PM Toronto).

## Go or no-go, Friday 19:55 UTC

Go needs: all Friday PRs passed and merged before 21:00 UTC, main green, Studio steps 1 to 4 "looks good", Derek's yes on the Speed Shoes model picture and on the Nebula and Glitch picture. Anything short of that ships with its switch off and its What's New row taken out.
