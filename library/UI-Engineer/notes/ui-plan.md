# Cat Cafe UI plan: chunky menus and new screens

2026-10-27 · UI-Engineer

> Rebuilt on 2026-10-27 at 22:15 UTC, word for word, from the session log of the UI-Engineer thread, after the original Claude Doc (published 12:38 the same day) was deleted in the artifact cleanup. This is the plan as it stood then. Since it was written, the Book became the **Index**, Shiny became **Gold**, and most of wave 1 and wave 2 has shipped; `docs/design/cat-cafe/ui-contract.md` in the repo is the up-to-date record of what is built.

## Summary

Every menu gets the chunky simulator look from Derek's references, in our own cat cafe art. The first wave covers the HUD, the Teleport to cafe button, location markers, the cat inventory with role slots, Upgrades with a Staff section and the new catch screen. Derek lifted the hold on 2026-10-27, so each piece merges as soon as its checks pass.

1. **Wave 1, UI on the current server:** the style kit and a reskin of every existing window, the new HUD layout with My Cafe and Alley teleport buttons, Drop cat, location markers, the Safe zone banner, the cat inventory with the crew strip, the Upgrades Staff section, and removal of the floating slot labels.
2. **Wave 1, catch screen:** built together with the engineer's catching rework (hold E, pop-up circles, Space).
3. **Wave 2, needs small server systems:** Book rarity sections and rewards, Settings with codes, Daily rewards, Playtime gifts, and the Items shop stock rows.
4. **Wave 3, needs bigger systems or art:** the free spin wheel, Mail, the Premium shop (game passes), world leaderboards, the invite button and decor skins.

One dependency runs under all of it: the references lean on bright icon art. Until the 3D thread renders our own icons and uploads them, buttons use emoji glyphs and live 3D cats, as the Book does today.

## The look

One style kit, built once in `UI/Components` and used by every window, so the whole game reads as one set. It takes the shapes from the references and swaps their colours and art for the Cozy Cream cafe palette.

| Piece | What it looks like | Cat cafe twist |
| --- | --- | --- |
| Window header | Bright bar with soft diagonal stripes, a big icon breaking out over its left edge, the title in white Fredoka One with a thick dark outline | Each window has its own colour: Cats mint, Book sky blue, Upgrades strawberry, Shop caramel gold, Rewards lemon, Settings peach |
| Close button | Red square with a white X and a darker bottom lip | Same everywhere, top right |
| Window body | Dark cocoa with a faint repeating pattern | Paw prints and coffee beans instead of studs |
| Item card | Rarity gradient fill, name along the bottom with an outline, count badge "x4" bottom right | Live 3D cat, a sparkle in the corner for a shiny coat, a green check when the cat is working in the cafe |
| Button | Chunky pill with a 4 px darker lip under it, outlined white text, an icon on the left, a squash when pressed | Green to buy or claim, gold for a coin price, pink for Equip Best, red to close or drop, grey when locked or claimed |
| Side tabs | Square icon tiles down the window's left edge with a red number badge | Cats, Bait and Decor in the inventory |
| Badge | Red circle with a white number or "!" | On HUD buttons when something can be claimed |

Icons: until real icons exist, each button uses an emoji glyph (cup, paw, book, gift, gear, envelope) on a coloured tile. Text: Fredoka One for titles, buttons and numbers; Builder Sans for small body lines.

## HUD and getting around

The HUD moves to the layout most simulators share: big labelled buttons on the left, small icon buttons top right, travel buttons bottom centre. The drawing at the end of this section shows where each sits.

- **Top left:** coins and tips per second, as now.
- **Top right:** a row of small icon buttons: Daily (calendar), Mail (envelope), Settings (gear), Invite (two cats). The day and night clock sits under them.
- **Left column:** three big pill buttons with icons: Cats (the inventory), Book, Shop.
- **Right column:** icon tiles with a label under each: Upgrades, Gifts (playtime, with its countdown), Spin, Passes. Wave 2 and 3 tiles appear only when their feature exists.
- **Bottom centre:** Equip Best (pink), **My Cafe** (gold, larger, teleports you to your front door), Alley (blue, teleports you to the nearest alley gate). My Cafe goes grey with "Walk your cat home" while you carry a cat, because the trip home is where shoves happen.
- **While carrying:** the carry banner above the bottom row gets a red **Drop** button, also on G (gamepad B). The cat lands at your feet and you keep the first try.

**Location markers.** A round icon with a short name floats over each place worth finding: My Cafe (your own cafe only), Alley gates, Cat Dealer, Items Shop. Each is a fixed 44 px on screen so it reads at any distance. It fades out between 60 and 30 studs and is gone when you are closer than 30, so nothing clutters the place you are standing in. Markers also hide while a window or the catch minigame is open, and Settings can turn them off.

**Safe zone.** The engineer paints SAFE ZONE strips on the ground at each gate between the cafe district and a catching area. Crossing one shows a green banner, "Safe zone: no shoving", for 2 seconds. Leaving shows an orange one, "Alley: watch out for shoves".

![HUD layout on a computer screen](ui-plan-hud-layout.svg)

*HUD layout on a computer screen.* My Cafe is the one large button, so going home is always one tap; the Catch button shows on phones only.

## Cat inventory with crew slots

The cat room list becomes a grid inventory like the fishing game reference, topped by a crew strip that shows every role slot in your cafe. Locked slots stay visible with a padlock and the tier that opens them.

- **Side tabs:** Cats, Bait, Decor, each a square icon tile with a red badge for anything new.
- **Crew strip (top):** four groups, Barista, Waiter, Greeter and Entertainer. Each group shows its slots as small squares. A filled slot shows the cat working there. An open slot shows a "+". A locked slot is grey with a padlock and "Tier 3" under it.
- **Grid:** one card per cat, 6 across on a computer and 4 on a phone. Each card has the rarity gradient, the live 3D cat, its name, its tips per second, a green check if it is working, and a sparkle if it is shiny.
- **Assigning:** tap an open "+" slot and the grid shows only cats that fit, then tap one. Or tap a cat first and pick a slot. A locked slot says "Opens at Tier 3" and points to Upgrades.
- **Cat details:** tapping a cat opens a side card with Rename, Place or Remove, and Sell.
- **Bottom bar:** Equip Best (yellow), Unequip All (orange), a search box, a favourites star filter, and a count such as "23 cats".
- **Bait and Decor tabs:** the same grid with "x4" count badges, since those items stack.

## Upgrades with a Staff section

Upgrades becomes a strawberry window with two tabs, Cafe and Staff, and the floating "Barista: opens at Tier 5" text leaves the cafes for good. The engineer removes the server's label and the UI removes its own slot pills.

**Cafe tab.** One row per upgrade, like the reference: an icon box, the name, a row of stars for its levels, a one-line effect, and a gold price button. A maxed row shows "MAX" in place of the price. The rows today:

| Upgrade | Stars | Effect line |
| --- | --- | --- |
| Tables | 6 | Each table seats two more customers and adds tips |
| Espresso machine | 5 | Better coffee, bigger tips from every cat |
| Net | 3 | A better net: higher odds on every swing |
| Bait bowl | 1 | A bowl on your back step. Food in, a cat in 10 min |

**Staff tab.** One row per role, each with its slots as squares (open, filled or locked), so you see at a glance what the next tier unlocks. Today's slots from the catalog:

| Role | Tier 1 | Tier 2 | Tier 3 | Tier 4 | Tier 5 |
| --- | --- | --- | --- | --- | --- |
| Barista | slot 1 |  | slot 2 |  | slot 3 |
| Waiter | slot 1 | slot 2 |  | slot 3 |  |
| Greeter |  | slot 1 |  | slot 2 |  |
| Entertainer |  |  | slot 1 |  | slot 2 |

The top of the Staff tab carries the Rank up card (next tier name, its coin cost and cat goal), so the reason to rank up sits next to the slots it opens. An open slot's "+" jumps to the inventory with that role picked.

## Catching screen

Catching becomes one clean sequence: hold E to start, circles pop up on their own, press Space as each ring closes, and the result is clear. The engineer owns the rules and the fix for a missed catch still handing over the cat; the UI owns what you see.

1. **Start:** walk up to a stray and hold E for half a second. The prompt card fills a ring while you hold. On a phone you hold the CATCH button.
2. **Minigame:** the screen dims a little and the cat's portrait sits at the top with "Catch it!". Circles pop up one at a time in the middle of the screen, each with a ring closing in on it.
3. **Press:** Space on a keyboard, a tap on the circle on a phone, A on a gamepad. E no longer counts, because it is the start key and letting go of it would fire a press.
4. **Feedback:** each circle pops PERFECT, GOOD or MISS with a paw stamp on a hit. A row of paw pips at the top fills in as you go, so you always know where you stand.
5. **Result:** caught shows the cat reveal card. A failed catch shows "It got away!", closes the minigame, and the cat runs. You never get the cat after a fail.
6. **Carrying:** the carry banner and its red Drop button stay up until you reach your cafe.

**Open question for Derek and the designer:** today one Miss ends the catch. Derek's note says the catch should fail only if you miss them all. The pips can show either rule, for example "Hit 2 of 4" if a catch needs a number of hits by rarity.

## Cat Book

The Book keeps its area tabs and silhouettes, and gains the three ideas from the index references: rarity sections, a Shiny tab, and a progress bar that pays out.

- **Header:** sky blue with the book icon and the total, such as "18/112 (16%)".
- **Area banner:** a tall picture of the area on the left (Alley, Park, Neighbourhood) with its name.
- **Rarity sections:** each area lists its cats under headings such as "Common (11/11)", rarest last. Cats you have not found are dark silhouettes with "???".
- **Variant tabs (right edge):** Normal and Shiny. The Shiny page shows each cat's shiny coat once you own one.
- **Detail card:** tap a cat for a big portrait, its name, rarity, the area it lives in and the bait that draws it. Unfound cats show "???" and only the rarity.
- **Rewards bar (bottom):** a progress bar for the area, such as "2/8", with the next reward's icons beside it and a green CLAIM! button when it is reached. The rewards themselves (coins, bait, a decor piece) are the designer's call; the server checks and pays them.

## Rewards

Four reward screens give players a reason to come back each day and to stay a little longer, all free and all paid out by the server.

| Screen | What the player sees | Rule that keeps it kind |
| --- | --- | --- |
| Daily rewards | Lemon window with a 7-day calendar. Claimed days show a big green check, today has a green Claim button, later days show "Day 4" in grey, and Day 7 is a big card with the best prize. | The calendar moves forward one step on each day you play. Missing a day never sends you back to Day 1. |
| Playtime gifts | A grid of 12 gift cards, each with its prize and a countdown such as "05:35" of play time left. A ready gift shows Claim. | Counts time actually played in the session. Nothing to buy to skip a timer. |
| Spin wheel | A wheel with 6 slices, each showing its prize and its chance, and a Spin button with your free spins, such as "Spin (3)". | Free spins only, earned from playtime and the daily calendar. Every slice shows its odds and they add up to 100%. |
| Mail | An inbox on the left, the open letter on the right, with Claim and Claim All. Empty shows "No mail yet". | Carries game gifts: update gifts, code rewards, make-goods after a bug. |

The HUD buttons for these screens show a red badge with a count when something can be claimed, and nothing pops up on its own after the first daily reward of the day.

## Shops

The shops copy the row layouts from the references, with coin prices for everything that affects which cats you get and Robux only on game passes.

- **Items shop (the bait stall):** one row per item: its picture with "Stock: 3" under it, the name, the coin price in green, a one-line effect and a yellow BUY button. The footer reads "Restocks in 00:56" from the real shared stock timer. No Robux buy or Robux restock buttons, because bait decides which cats come (see the policy checks).
- **Bait like the fishing rods:** each bait row also shows "Cats it can draw" as small portraits, with silhouettes for cats you have not found yet.
- **Premium shop (Passes):** a gold window of pass cards, two across: name, picture, a one-line effect and the Robux price on a green button. Candidates from the monetization plan: Double Tips, an extra cafe room, cosmetic decor packs. A gift button for buying a pass for a friend can come later.
- **Decor skins:** like the apple tree skins: pick a furniture piece on the left, see its skins on the right with "Unlocked by: Default", "Coins" or "Book", and an Equip or price button. Whether a skin also adds a small tip bonus is the designer's call.

## Settings, codes, invites and leaderboards

- **Settings:** a peach window with ON/OFF toggles on the left and a Code box on the right. Toggles: Music, Sound effects, Low graphics, Show other players' cats, Show cat name tags, Location markers, Screen shake. Settings save to your profile so they follow you between servers.
- **Codes:** type a code and press Redeem. The server checks it, allows one use per player, limits tries, and the prize arrives as a toast and in Mail.
- **Invite friends:** the Invite icon opens Roblox's own invite window (the dark "Invite Friends" screen in the references is Roblox's, not a game screen). No reward for inviting at launch.
- **Leaderboards:** boards on the cafe street like the references: Playtime, Coins earned, Tips per second and Cats caught, top 10 each with avatar pictures. The board frames are 3D models from the art thread; the lists on them are UI; the numbers come from the engineer's saved rankings and refresh every few minutes. The in-game player list already shows Tips/s, Cats and Cafe.

## Who builds what

The UI thread builds every screen; anything that saves, pays out or checks a rule is the engineer's, and the split for wave 1 is agreed with the engineer.

| Feature | UI thread | Engineer | Others |
| --- | --- | --- | --- |
| Style kit and reskin | All of it | None | 3D thread: icon renders later |
| HUD, My Cafe, Alley buttons | Buttons, greyed state while carrying | Travel to home and gates (exists) | None |
| Drop cat | Drop button, G key, `dropCat` event | DropCat remote, the owner's first try | None |
| Location markers | Markers and fading | Tags on the places | None |
| Safe zone | Banner on crossing | Ground strips, no shoves inside | Art: painted strip look |
| Inventory and crew strip | Screen | Uses today's place and remove remotes | None |
| Upgrades Staff tab | Tab, removal of slot pills | Removal of the server label | None |
| Catch screen | Circles, Space key, pips, result | Hold E, catch rules, the miss fix | Designer: pass rule; VFX and sound: hit effects |
| Book rewards, Daily, Playtime, Spin, Mail, Codes, Settings | Screens | Saved state, payouts, code list | Designer: prize tables |
| Premium shop | Screen | Game passes and receipts | Growth: pass list and prices |
| Leaderboards | Board lists | Saved rankings | Art: board models |

## Monetization and young audience checks

Every Robux button in the references was checked against the project's monetization policy; most of the random or timer ones stay free-only.

| Reference idea | Our version | Why |
| --- | --- | --- |
| Robux eggs with odds | Not built | Coins are not sold for Robux, and nothing random is sold for Robux at launch |
| Spin wheel with Robux spins | Free spins only, odds on every slice | Paid spins would be a paid random item |
| Items shop Robux buy and Robux restock | Coin prices only, real restock timer | Bait decides which cats come, so Robux bait would be a paid random item |
| Premium passes | Yes: Double Tips, extra room, decor packs | Fixed one-time purchases, price shown before confirm |
| Gift a pass | Later | Needs a second purchase type and a friend picker |
| Daily streak | Never resets | No pressure to log in every day |
| "Limited time" banners and crossed-out prices | Not used | Countdown pressure and fake discounts are dark patterns |
| Popups after a decline | Not used | A declined offer stays declined for the session |
