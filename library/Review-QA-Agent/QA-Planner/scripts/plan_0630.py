#!/usr/bin/env python3
"""QA: intro v2 (#471, #473), F57 (#479, #481, #483), F58 (#480), F59 (#489, #492), F62 server half (#493),
F81 Park and Woods (#467, #474, #475, #478), wall caps (#469), Sewer v3.2 asset set (#491)."""
import sys

path = sys.argv[1]
text = open(path, encoding="utf-8").read()


def sub(old, new):
    global text
    count = text.count(old)
    if count != 1:
        raise SystemExit(f"expected one match, found {count}: {old[:90]!r}")
    text = text.replace(old, new)


def after_row(prefix, new_row):
    global text
    if text.count("\n" + prefix) != 1:
        raise SystemExit(f"expected one row starting {prefix!r}")
    start = text.index("\n" + prefix) + 1
    end = text.index("\n", start)
    text = text[: end + 1] + new_row + "\n" + text[end + 1 :]


# Front matter
sub(
    "minutes (section 6).\n\nBuilt on one side only, so their rows are skipped: F79 bedtime (the client half, #429; until the server sets\n`Bedtime` the cats nap at their stations as in E10), the intro's ten-shot cut and shot 4 job card (the UI, #448; `Intro.SHOTS` is still 9) and F62\ncat lock (the UI; no server `LockCat`). Not built at all: the F78 catalog switch (until it lands `calico`, `sphynx`\nand `midnight` are still Alleyway cats; after it a spare cat never spawns by itself, so rows that spawn one with\n`Debug.spawnStray` use `binbag`, `taxi` and `neon`, the cats in their slots) and F81 bigger side areas (#440).",
    "minutes (section 6). Since then: intro v2 (#471, the puff #473), ten shots in 25.5 s where your own avatar catches\n"
    "the Tuxedo, carries it home and gives it the waiter job; F57 the longer chase, the misser's 3, 6 and 10 s waits and\n"
    "the Startled slow (#479, the card's countdown #481 and #483); F58 a wave's Mythical told to the whole server (#480);\n"
    "F59 the dealer's 0 to 4 of each food every 5 minutes (#489, the screen #492); F62 the cat lock's server half (#493);\n"
    "F81 for the Park, 160 x 120 (#467), and the Woods, 240 x 240 (#474), with near and deep cat spots, the Great Oak's\n"
    "top as a rare nook, the tree house branch trap and perched strays that stay put after a miss (#475, #478); and\n"
    "invisible caps on every area wall up to 30 studs (#469). The Sewer v3.2 set (#491) is an asset only until the\n"
    "engineer switches it in.\n\n"
    "Built on one side only, so its rows are skipped: F79 bedtime (the client half, #429; until the server sets\n"
    "`Bedtime` the cats nap at their stations as in E10). Not built at all: the F78 catalog switch (until it lands\n"
    "`calico`, `sphynx` and `midnight` are still Alleyway cats; after it a spare cat never spawns by itself, so rows\n"
    "that spawn one with `Debug.spawnStray` use `binbag`, `taxi` and `neon`, the cats in their slots; engineer PR #477\n"
    "waits for the models) and F81 for the Neighbourhood and the Sewer, which keep their v3.1 boxes and spots.",
)

# 3.1 spec rows
sub(
    "(exactly 12 counts, 11.99 does not) | data-model 8 to 10b |",
    "(exactly 12 counts, 11.99 does not); F57 (engineer PR #479): sprints of 24, 32, 40, 52 and 64 studs, the misser's 3, 6 then 10 s by misses in a row, the streak starting again 60 s after the last miss; `spawnPool` (engineer PRs #467 and #475): a Rare or rarer stray takes a free `rare` point first, never a Common or a carried cat sent home, Epic and rarer only `nook` or `deep` points where an area has them (none free: none) and any free point where it has no zones; `waveShoutOut` (F58, engineer PR #480) names the area and not the cat, says gold, and is nil for anything but a Mythical. QA (F57, F58): the UI's StraySelfRetrySeconds is the first step and the steps rise; the longest wait for any rarity (64 studs at 26, the 1.5 s rest and 10 s) is well under the 60 s reset, so a player who retries the moment they may keeps the streak; the misser always waits longer than everyone else; Startled 12 under carry 16 under walk 20; every area's Mythical line names its area and no Catalog cat | data-model 8 to 10b |",
)
after_row(
    "| `Catching.spec` |",
    "| `Waves.spec` | Whole sunrise waves on the real layout (QA; F35, v3.1 and F81), placed as `CatService.spawnWave` places them: the wave rolled, the rarest first, each stray through `spawnPool` and `spreadPick` with the strays already standing. 160 fresh waves per area, half at the real odds and half at even odds so Epic and rarer come up, place every stray, Epic and rarer only on `nook`, `deep` or `rare` points; in 300 Woods waves the Great Oak's top holds the wave's rarest stray whenever it is Rare or better and stays empty otherwise, about 73% of waves at the real odds (town layout 8d); with up to every point held from the night, a stray waits only when no point its rarity may take is free. Hand mutants (the Epic rule off, the rare zone ignored) fail it | data-model 9, town-layout-v3 7e and 8d |",
)
sub(
    "| `Dealer.spec` | The dealer's stock roll and windows (engineer, PR #110): windows DealerWindowSeconds long that restock at the next one; the same three dealer foods for the same player, window and tier, Studio's negative test UserIds included; no Star Treat at Tier 1; the tier weights over many players and windows; bought marks clear only when the window moves forward and every slot counts as bought while the window is behind the saved one (N32). (v0.5) F43 makes one stock for everyone, see its row | data-model 8b |",
    "| `Dealer.spec` | The dealer's stock (engineer PR #110, F43 PR #141, F59 PR #489): windows DealerWindowSeconds long (300 since F59) that restock at the next one; every window an amount of 0 to 4 of each dealer food (Sardines, Caviar, Moon Milk and Star Treat, in that order), the same for everyone, and 0 for a food the dealer does not sell; amounts that change from window to window and follow `dealerAmountWeights` over 6,000 windows; `pickAmount` walking the weights from 0, never landing on a zero weight and clamping the roll; bought counts cleared only when the window moves forward, and every food bought out while the window is behind the saved one (N32). QA (F59): each row is five weights summing to 100 with the design's means (1.85, 0.95, 0.45 and 0.10 a window); over 70 days of real windows from 2026-10-28 no zero weight ever rolls; and each food's amount matches the one 1 to 12 windows before about as often as chance. That last check comes with engineer PR #496, which mixes the window into the seed: QA found the first build's amounts ran in a fixed cycle (Sardines repeating every 5 windows, Moon Milk out of stock 19 windows in a row) | data-model 8b |",
)
sub(
    "| `DealerRows.spec` | Night dealer shop rows (ui-designer, PR #105): a food rolled into two slots shows once with both open slot numbers, bought slots drop out of the open list so Buy sends the next one, the price is the server's, foods the catalog does not know are skipped; the restock clock counts m:ss and stops at 0:00 | data-model 8b |",
    "| `DealerRows.spec` | Night dealer shop rows (ui-designer, PR #105; F59 UI PR #492): `normalize` keeps F59's amounts and buys in the server's order with the window, reads the pre-F59 slots as amounts, drops broken entries and reads bad counts as 0; `group` gives every food a row with what is left, a 0 amount included, skips foods the catalog does not know and never goes below 0 left; `amountOdds` lists each amount's chance without the impossible ones and adds up to 100 for every dealer food; the restock clock counts m:ss and stops at 0:00 | data-model 8b |",
)
sub(
    "and `stats.catLevelUps` starts at 0 on an older save and keeps a saved count. QA:",
    "and `stats.catLevelUps` starts at 0 on an older save and keeps a saved count; version 14 (F62, engineer PR #493): an older save's gold, Legendary and Mythical cats come out locked and the rest do not, and a version 14 save keeps its locks as saved (an unlocked Mythical stays unlocked, junk reads unlocked) and loads the same twice. QA: a save from any version 3 to 13 locks the same cats and an unlock survives the next load;",
)
sub(
    "migrate keeps charm, remaps old levels, defaults missing fields and clamps nonsense | data-model 4, 4b v0.12 |",
    "migrate keeps charm, remaps old levels, defaults missing fields and clamps nonsense; F62 (engineer PR #493): every gold cat and every Legendary and Mythical arrives locked, the rest and unknown ids do not, and the view sends `locked` as a boolean, false when missing | data-model 4, 4b v0.12 |",
)
sub(
    "The server half (`LockCat`, the migration that locks owned cats, Sell refused while locked) is not built | data-model 4, F62 |",
    "The server half is in since engineer PR #493 (`LockCat`, save version 14 locking owned cats, Sell refused while locked; see `CatStats.spec` and `ProfileSchema.spec`) | data-model 4, F62 |",
)
start = text.index("| `Intro.spec` | ")
end = text.index("\n", start)
text = (
    text[:start]
    + "| `Intro.spec` | The intro cutscene's shots (engineer, F72, PRs #348 and #394; intro v2 PR #471): ten shots of 25.5 s starting at 0, 3.5, 6, 8, 10.8, 13.5, 15.3, 17.8, 20.5 and 23.5 s, each where the one before ends; you staged in shots 1 to 4 only, with the catch, the run and the job each in its own shot; one phone line of caption each; the Codes Cat named in shot 8 only once one stands in the world; shot 6 cut four times, 0.45 s each, with the area title cards; the west row mirroring the plot shots and leaving the map shots alone; you 3.5 studs from the stray on the line to your yard gate, run home through the yard gate and in at the back door out of sight before the shot ends, stepped in at shot 4's start, with the hop, Skip and the job inside their shots; a Tuxedo, an Alleyway Common whose own role is the waiter job it gets, its rate tag what a new cafe's Common waiter earns at Tier 1; the plots, the demo cat on alley point 2p - 1 and a newcomer's landing matching `Layout`; `shotAt` the shot showing, 0 once the last ends; `keepCuts`; the camera easing the TweenService Quad ways and shot 10 ending behind and above the character; the event's version 2. QA: every shot Skip can report, on every plot with and without the Codes Cat, is a whole number from 0 to `Intro.SHOTS` (the server's `IntroDone` guard), 0 only once the intro has ended, and a first play's Skip at 5 s reports shot 2 or later | intro-cutscene.md 2 to 3 |"
    + text[end:]
)
after_row(
    "| `EffectsSplash.spec` |",
    "| `EffectsIntroPuff.spec` | The intro's cat puff (vfx-animator, VFX PR #473; QA moved it and added an edge): two `smokePuff` bursts and one `gateSparkle` from emitters that exist and only burst, each under the default puff and the skill's 30. QA: `Moments.IntroCatSeated`, the moment it hooks, exists since engineer PR #471, so shot 4's swap puffs instead of cutting | effects list, intro-cutscene.md 2 |",
)

# 3.1 feature rows
after_row(
    "| F55 (v0.8) |",
    "| F57, F58 (v0.8) | `Catching.spec` (engineer PRs #479 and #480; QA edges), `EffectsChase.spec` | The longer chase, the misser's growing wait and the Startled slow, and the wave's Mythical line, as in the spec rows above. Studio only: the sprint, the card's countdown to `retryAt`, the slow and the stars (S4), the banner for everyone (S42) |\n"
    "| F59 (v0.8) | `Dealer.spec` (engineer PR #489; QA edges), `DealerRows.spec` (UI PR #492) | 0 to 4 of each dealer food a 300 s window, the same everywhere, up to that many each per player, refused across a roll. Studio only: the screen, the toasts and two servers (S13, section 4.4) |\n"
    "| F62 | `CatStats.spec`, `ProfileSchema.spec` (engineer PR #493; QA edge), `CatLock.spec` (UI PR #353) | Gold, Legendary and Mythical cats arrive locked; version 14 locks owned ones once; the view sends the lock. Studio only: `LockCat`, Sell refused while locked (S47, section 4.4) |",
)
after_row(
    "| F76, F77 (town v3 and v3.1) |",
    "| F81 (bigger side areas) | `Layout.spec`, `Catching.spec`, `Waves.spec` (engineer PRs #467, #474, #475 and #478, wall caps #469; QA edges) | The Park 160 x 120 centred at z -186 behind the same gate, its 40 cat spots 16 `near` the gate and 24 `deep` in the far half, its five traps (three deep) at the set's trap spots; the Woods 240 x 240 centred at x -215 with 26 near, 38 deep and one `rare` spot on the Great Oak's top 18.3 studs up, its fifth trap the tree house branch (a tree trap at y 15.45, turned with the branch); every spot on its set's ground clear of the traps; Epic and rarer only on deep or nook points and a Rare or better on the rare one first; whole waves placed by those rules. Studio only: the walks, the climb, the perched stray that stays put after a miss and the wall caps (S55). The Neighbourhood and the Sewer are still v3.1 |",
)

# S4 chase
sub(
    "Press `E` once while the circle shrinks, then press `Space` at its target time; on a second stray, press 0.3 s late on purpose; on a third, never press.",
    "Press `E` once while the circle shrinks, then press `Space` at its target time; on a second stray, press 0.3 s late on purpose; on a third, never press; on a fourth, with a second client B beside it, miss three times in a row, each as soon as you may, then wait a minute and miss once more.",
)
sub(
    "the cat hisses and sprints about 12 studs away (`fleeStuds` for a Common) at speed 26 with `FleeingUntil` set, its prompt hidden until then; `GrabBegin` is refused \"It's running!\" until it stops and rests 1.5 s, then anyone else can try at once and this player after 1 s (\"Catch your breath, then try again\", StraySelfRetrySeconds, S44), with no limit;",
    "the cat hisses and sprints about 24 studs away (`fleeStuds` for a Common, doubled by F57) at speed 26 with `FleeingUntil` set, its prompt hidden until then; `GrabBegin` is refused \"It's running!\" until it stops and rests 1.5 s, then anyone else can try at once (B gets straight in every time) and this player 3 s later, 6 s after a second miss in a row on that stray and 10 s after a third and every one after, back to 3 s after a minute without a miss (F57, engineer PR #479; \"Catch your breath, then try again\" on the card until the server's `retryAt`, UI PR #481 and engineer PR #483), with no limit; the misser is Startled: \"Your paws are shaking!\", the dizzy stars and walk speed 12 for 2 s (hook: `Humanoid.WalkSpeed`), carrying or not;",
)
sub(
    "Success: carry indicator, walk speed 16 (13 before F35; hook: `Humanoid.WalkSpeed`) | F26, F34, F40, F07 |",
    "Success: carry indicator, walk speed 16 (13 before F35; hook: `Humanoid.WalkSpeed`) | F26, F34, F40, F07, F57 done when |",
)

# S13 dealer
start = text.index("| S13 Dealer |")
end = text.index("\n", start)
text = (
    text[:start]
    + "| S13 Dealer (F59; engineer PR #489, UI PR #492) | At night within 12 studs of the cart, open the dealer screen (hook: `Debug.setCoins`) and read Details. Buy one of a food shown x2 or more, then buy it until it is gone; press Buy on a \"None this time\" row if there is one. Keep the screen open across a 5 minute window change (hook: a dealer window offset, or `Debug.setPhase(\"night\")` again to hold the night) and press Buy on a row as the countdown reaches 0:00. A second client in the same window, then a second server, opens the screen and buys a food the first client bought out. Note each window's amounts over a dozen windows | A row for each of Sardines, Caviar, Moon Milk and Star Treat with its cost and this window's amount (\"x2 Stock\", 0 to 4); Details lists the chance of each amount (`dealerAmountWeights`), and the strip says new stock comes every 5 minutes, with \"Fresh stock in m:ss\" counting to the next 300 s window. Buy sends `BuyDealerFood(lureId, window)`, toasts \"Bought Sardines (n)\" and counts the row down to \"Sold out\"; past it the server answers \"You bought the only one this time.\" or \"You bought them all this time.\"; a 0 row reads \"None this time\" and its Buy is refused with that toast. A `DealerStock` comes back after every Buy, bought or refused, so the button never hangs. At the change mid-night the amounts and your buys reset; the Buy at 0:00 either lands in the old window and buys, or lands after it and is refused \"Fresh stock just arrived. Take another look.\" with coins kept, never buying stock the screen did not show (reviewer S42). Dealer food lands in `lures` and works in the bowl. Every player on every server sees the same amounts in a window whatever their tier, and one player's buys never lower another's. The amounts change from window to window with no repeating pattern (no food the same for an hour; engineer PR #496) | F32, F43, F59 done when |"
    + text[end:]
)

# S42 Mythical announce
sub(
    "the fences open with \"Sunrise! Fresh cats in every area.\"",
    "the fences open with \"Sunrise! Fresh cats in every area.\"; when a wave brings a Mythical every player in the server, a Tier 1 player too, gets the banner \"A Mythical cat appeared in the Woods!\" (its area, never the cat; \"A gold Mythical cat ...\" when gold) once per Mythical, and a Mythical from `Debug.spawnStray`, the tutorial or bait is not announced (F58, engineer PR #480: judge it on the client's `Announce` with a forced wave, or over a few dozen sunrises, about 0.4% of Alleyway waves)",
)
sub(
    "and `stingDawn` at sunrise with Music on (A12). `Debug.clock()` gives 90 s of night and 300 s of day. On the phone the chip and the banners stay readable | data-model 9 (v0.9), F66 done when |",
    "and `stingDawn` at sunrise with Music on (A12). `Debug.clock()` gives 90 s of night and 300 s of day. On the phone the chip and the banners stay readable | data-model 9 (v0.9), F66 and F58 done when |",
)

# S46 intro v2
sub(
    "| S46 Intro cutscene (F72; engineer PRs #348 and #394, UI PRs #345 and #407) |",
    "| S46 Intro cutscene (F72; engineer PRs #348, #394 and #471, UI PRs #345, #407 and #448, VFX PR #473) |",
)
sub(
    "The intro plays once to a fresh account: nine shots in about 24 s with one caption each, the HUD, prompts and controls off while it runs, letterbox bars, a dot per shot with the current one lit, and the Codes Cat named in shot 7 only when one stands in the world.",
    "The intro plays once to a fresh account: ten shots in 25.5 s with one caption each, the HUD, prompts and controls off while it runs, letterbox bars, a dot per shot with the current one lit, and the Codes Cat named in shot 8 only when one stands in the world. In shots 1 to 4 a copy of your own avatar (your outfit, no placeholder) stands behind your cafe, the Tuxedo hops into its arms at PERFECT, it runs home through your yard gate and in at the back door, and inside (roof on) the job card shows by the waiter spot and the cat puffs out of your arms into the waiter spot in its outfit with a small cream puff and sparkles and its rate tag; skipped before shot 4, nothing puffs.",
)
sub(
    "The telemetry log has one `intro_cutscene` line per play: `finished` with shot 0, or `skipped` with the shot showing, and `first` or `replay`. The rest of Derek's 00:57 change (ten shots in 25.5 s with your own avatar catching a Tuxedo, carrying it home and giving it the waiter job, with the job card by the waiter spot; design PRs #409 and #450) has its UI half (#448) but the controller still plays nine shots: skip those checks until it lands |",
    "The telemetry log has one `intro_cutscene` line per play: `finished` with shot \"2:0\", or `skipped` with the version and the shot showing (\"2:4\"), and `first` or `replay` |",
)

# S47 cat lock
start = text.index("| S47 Cat lock")
end = text.index("\n", start)
text = (
    text[:start]
    + "| S47 Cat lock (F62; engineer PR #493, UI PR #353) | With a profile that owns a Common and a Legendary (`giveCat`, for example `tabby` and `blossom`), open the cat room. Catch a gold stray (`D:Invoke(\"spawnStray\", \"tabby\", \"alley\", true)`) and check it in. Tap the Lock row on the Common, then Sell it; unlock it and Sell. Sell the Legendary; unlock it, leave and rejoin. On an older save (`D:Invoke(\"setSaveVersion\", nil, 13)` with a Legendary owned and unlocked, rejoin, API access on) look at its card | The Legendary and the gold Tabby arrive locked with a lock badge on their cards, the Common unlocked. The Lock row flips at once and holds until the server agrees; Sell is greyed while locked, and a Sell fired anyway is refused \"This cat is locked. Unlock it to sell it.\" with the cat kept; unlocked, it sells. An unlock survives the rejoin; the version 13 save comes back with its Legendary locked once (data-model 4) | F62 done when |"
    + text[end:]
)

# S55 bigger areas
after_row(
    "| S54 Tip piles",
    "| S55 Bigger Park and Woods (F81; engineer PRs #467, #474, #475 and #478, wall caps #469, Model-Agent sets #460 and #470) | At Tier 4 (`Debug.setTier(player, 4)`) by day: walk from the Park gate to its far wall along the path and time it; the same in the Woods to the Great Oak. `Debug.counts(\"park\")` and `Debug.counts(\"woods\")` after a sunrise, and read the `Zone` attribute of the spawn point each wave stray stands on. Climb the ladder inside the Great Oak to its top nook. `D:Invoke(\"spawnStray\", \"pinecone\", \"woods\")` (a Rare), `D:Invoke(\"spawnStray\", \"toadstool\", \"woods\")` (an Epic) and `D:Invoke(\"spawnStray\", \"ragdoll\", \"park\")`; catch one up the oak and miss it on purpose. `D:Invoke(\"spawnStuckCat\", \"moss\", \"rescue_woods_5\")` and rescue it from the tree house deck. At Tier 1 jump at the Park, Neighbourhood, Woods and Sewer walls from the town side and from a bench, crate or prop beside them; jump at the back alleys' outer and end walls | The Park takes about 10 s and the Woods about 19 s on foot from the gate, each path winding, never a straight run to the far wall; every gate stays where it was. The waves hold 5 and 4 strays; every Epic, Legendary and Mythical among them stands on a `deep` point (or the oak top) in the far half, never by the gate. The Rare spawned while the oak top is free appears up there, the Epic deep, the Park Epic deep. The stray up the oak hisses after the miss and takes its breather where it is, never dropping through the branch or the floor, so the climb stays worth the retry. The stuck cat lies along the tree house branch, is shaken down from the deck and caught like a Park tree's. Nobody jumps over any area wall or alley wall: an invisible cap holds to 30 studs, and the camera never snaps at it. One ticket per spot reached that should not be, with a screenshot | F81 done when, town-layout-v3 8 |",
)

# 4.4 abuse rows
sub(
    "| Dealer by day (manual) | `BuyDealerFood(1, \"sardines\")` by day | Refused, coins kept |\n"
    "| Dealer far (manual) | `BuyDealerFood(1, <slot 1's food>)` 30 studs from the cart | Refused, coins kept |\n"
    "| Dealer slot (manual) | `BuyDealerFood(0, food)`, `(4, food)`, `(\"1\", food)`, `(1.5, food)` | Dropped |\n"
    "| Dealer twice (manual) | `BuyDealerFood(1, <slot 1's food>)` twice in one frame, then again after a rejoin the same night (API access on) | Bought once; the last `DealerStock` the client gets shows slot 1 bought |\n"
    "| Dealer server hop (manual, API access on) | Note the stock and buy slot 1, then join a second server (a second Studio session or a test place) at night within the same 600 s window | Same stock; slot 1 still bought |\n"
    "| Dealer window (manual) | `BuyDealerFood(1, <slot 1's food>)` just before a window change, then the same call just after | The first buys; the second is refused unless the new window rolled the same food into slot 1, because the server recomputes the stock from the seed at purchase, never from a client value (reviewer S42) |\n"
    "| Dealer food (manual) | At night by the cart: `BuyDealerFood(1, <a food not in slot 1>)`, `BuyDealerFood(1, \"kibble\")` (a shop food), `BuyDealerFood(1, \"jetpack\")`, `BuyDealerFood(1, nil)`, `BuyDealerFood(1, 7)` | Nothing bought, coins kept; the first two are refused with a `DealerStock` back, the rest refused or dropped |",
    "| Dealer by day (manual) | `BuyDealerFood(\"sardines\", <the window>)` by day (the window is `math.floor(os.time() / 300)` on the server, or the last `DealerStock`'s) | Refused \"The dealer only comes out at night.\", coins kept |\n"
    "| Dealer far (manual) | `BuyDealerFood(\"sardines\", <the window>)` 30 studs from the cart | Refused \"Walk back to the cart to buy.\", coins kept |\n"
    "| Dealer window junk (manual; F59) | By the cart at night: `BuyDealerFood(\"sardines\", -1)`, `(\"sardines\", 1.5)`, `(\"sardines\", \"5977200\")`, `(\"sardines\", nil)`, `(\"sardines\", 2^41)`, and the pre-F59 shape `BuyDealerFood(1, \"sardines\")`, 1 s apart (the limit is 2 a second) | Nothing bought, coins kept, a `DealerStock` back each time (an old client's call is dropped, never read as a slot) |\n"
    "| Dealer twice (manual) | With 1 Caviar in the window: `BuyDealerFood(\"caviar\", <the window>)` twice in one frame, then again after a rejoin the same night (API access on) | Bought once (the second refused \"You bought the only one this time.\"); the last `DealerStock` shows Caviar bought 1 of 1 |\n"
    "| Dealer none (manual; F59) | `BuyDealerFood(<a food with 0 this window>, <the window>)` | Refused \"None this time.\", coins kept |\n"
    "| Dealer server hop (manual, API access on) | Note the amounts and buy one food out, then join a second server (a second Studio session or a test place) at night within the same 300 s window | Same amounts; that food still bought out for you, and a second player there can still buy all of it |\n"
    "| Dealer window (manual) | `BuyDealerFood(\"sardines\", <the window>)` just before a window change, then the same call with the old window just after | The first buys; the second is refused \"Fresh stock just arrived. Take another look.\" whatever the new amounts, because the server checks the window the client saw against its own (reviewer S42) |\n"
    "| Dealer food (manual) | At night by the cart: `BuyDealerFood(\"kibble\", <the window>)` (a shop food), `(\"jetpack\", <the window>)`, `(nil, <the window>)`, `(7, <the window>)` | Nothing bought, coins kept; the first two refused \"That food isn't on the cart.\" with a `DealerStock` back, the rest dropped |",
)
sub(
    "| Intro done (manual; F72, engineer PR #348) | On a fresh profile from the client command bar, `IntroDone` with shots -1, 10, 1.5,",
    "| Intro done (manual; F72, engineer PRs #348 and #471) | On a fresh profile from the client command bar, `IntroDone` with shots -1, 11, 1.5,",
)
sub(
    "Nothing with a bad shot or replay is saved or logged (`Guard.int` 0 to 9, `Guard.bool`).",
    "Nothing with a bad shot or replay is saved or logged (`Guard.int` 0 to `Intro.SHOTS`, 10 since intro v2, and `Guard.bool`); `IntroDone(10, false)` is a good call and logs \"2:10\".",
)
after_row(
    "| Double sale (key =) |",
    "| Cat lock (manual; F62, engineer PR #493) | `LockCat(<own Common uid>, true)`, then `SellCat` it; `LockCat(<other player's uid>, true)`; `LockCat(uid, \"yes\")`, `(uid, 1)`, `(uid, nil)`, `(\"nope\", true)`; 20 `LockCat(uid, true/false)` flips in one second; `LockCat(<own Legendary uid>, false)` and `SellCat` it | The locked Common is not sold (\"This cat is locked. Unlock it to sell it.\"); the other player's cat is untouched; the junk calls are dropped with no toast; the burst stops at 4 a second and ends in the last state the server took; the unlocked Legendary sells |",
)

# Section 5 checklist
sub(
    "- [ ] F32 and F43: the dealer is there at night only; the same three foods for everyone on every server in a 10 minute window and after a rejoin; a bought slot cannot be bought again; odds shown before buying",
    "- [ ] F32, F43 and F59: the dealer is there at night only; 0 to 4 of each of its four foods, the same for everyone on every server in a 5 minute window and after a rejoin; each player can buy up to that many of each; \"None this time\" for 0; the amount odds shown before buying; the amounts change from window to window",
)
sub(
    "- [ ] F72 A fresh account sees the intro once and lands inside its back door; Skip ends it; the Tutorial tile replays it, × hides it and Settings brings it back",
    "- [ ] F72 A fresh account sees the intro once (ten shots in 25.5 s, your own avatar catching the Tuxedo, carrying it home and giving it the waiter job) and lands inside its back door; Skip ends it once its bar has filled; the Tutorial tile replays it, × hides it and Settings brings it back\n"
    "- [ ] F57 A miss sends the cat about twice as far as before; you wait 3, then 6, then 10 s on misses in a row while a friend can try at once; your paws shake and you walk slower for 2 s\n"
    "- [ ] F58 A Mythical in a sunrise wave is announced to everyone with its area and never its name\n"
    "- [ ] F62 Gold, Legendary and Mythical cats arrive locked; a locked cat cannot be sold; the lock stays as you set it after a rejoin\n"
    "- [ ] F81 The Park and the Woods are bigger with winding paths; rarer cats wait deep inside; a Rare or better waits up the Great Oak; nobody jumps over an area wall",
)

# Section 6 loop script
sub(
    "1. Join. The intro plays once (about 24 s, Skip after 2 s) and leaves you inside your back door (F72).",
    "1. Join. The intro plays once (25.5 s, Skip after 5 s) and leaves you inside your back door (F72).",
)

open(path, "w", encoding="utf-8").write(text)
print("plan 0630 applied")
