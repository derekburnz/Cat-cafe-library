#!/usr/bin/env python3
"""QA catch-up: F80 door sets and cat flaps, server half (engineer PR #462), v0.13.9 (#464), Park barriers (#466)."""
import re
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
    start = text.index("\n" + prefix) + 1
    end = text.index("\n", start)
    text = text[: end + 1] + new_row + "\n" + text[end + 1 :]


# Front matter
sub(
    "the v0.13.8 rule refusing a drink that would pass 60 minutes is in).",
    "the v0.13.8 rule refusing a drink that would pass 60 minutes is in, and since #464 v0.13.9's 10 golden fish for a\ngift spin opened with the spin bank full); F80 door sets and cat flaps on both sides (engineer PR #462 with the UI's\n#454 and the flash, #457: twelve pieces a crate, placeholder leaves and flaps until the models land); the Park's\ninvisible walls on its hedge rows and outer walls, with hedges 8 to 8.8 high (#466).",
)
sub(
    "`Bedtime` the cats nap at their stations as in E10), F80 door and cat flap decor (the UI, #454; the catalog\nhas no doors yet), the intro's",
    "`Bedtime` the cats nap at their stations as in E10), the intro's",
)
sub(
    "the cats in their slots), F81 bigger side areas (#440) and v0.13.9's swap of a\nMystery gift's spin for 10 golden fish when the spin bank is full (#461; until it lands such a spin is dropped, so\nS52's full bank case is skipped).",
    "the cats in their slots) and F81 bigger side areas (#440).",
)

# 3.1 rows
sub(
    "(F53, engineer PR #316; QA edges): the 60 pieces, ten a pool, two of each kind at 4, 3, 1, 1 and 1 by rarity,",
    "(F53, F80, engineer PRs #316 and #462; QA edges): the 72 pieces, twelve a pool, two of each kind plus a door set and a cat flap (one Common, one Rare) at 5, 4, 1, 1 and 1 by rarity,",
)
sub(
    "decor spots 2 to 6 plus Extra Decor Spot; style slots and looks; Decor Index pages;",
    "decor spots 2 to 6 plus Extra Decor Spot; style slots and looks, door sets and cat flaps as style slots that swap models (`Door` and `CatFlap`, `CatCafe_Door_<Name>` and `CatCafe_CatFlap_<Name>`); Decor Index pages;",
)
sub(
    "NaN and infinite fish are ignored (engineer's guard after QA's note) | golden-fish.md 3, 4, 8 |",
    "NaN and infinite fish are ignored (engineer's guard after QA's note); F80: section 4b's twelve door sets and cat flaps by id, rarity, +2% or +4%, category and model name, with none extra; every piece its own id and model; each at 12% (Common) or 6.75% (Rare) on a plain crate and never on golden odds or the lucky twentieth; none in a colour slot or on a decor spot; the one in use only when owned and placed, each kind apart; a page's ten older pieces leaving it two short of full | golden-fish.md 3, 4, 4b, 8 |",
)
sub(
    "5 to 50 different cats on All Cats; 5 and 10 pieces on a Decor Index page);",
    "5 to 50 different cats on All Cats; 5 and all 12 pieces on a Decor Index page, `decor10` keeping its id since F80);",
)
sub(
    "60 seeded collections and claim orders keep each blocker's \"Find n more ...\" text, the claims and the summed bonuses in step | data-model 11b",
    "60 seeded collections and claim orders keep each blocker's \"Find n more ...\" text, the claims and the summed bonuses in step; F80 on every Decor page: the ten older pieces leave `decor10` \"Find 2 more pieces first\", then \"Find 1 more piece first\", a door set and a cat flap count toward `decor5`, a page claimed at ten before F80 stays \"Already claimed\" with its +5% on both sides, and the cards read \"5 pieces\" and \"All 12\" | data-model 11b",
)
sub(
    "a piece's pool, rarity and kind, nothing from coin decor; wallpaper, floor and paint as style kinds;",
    "a piece's pool, rarity and kind, nothing from coin decor; wallpaper, floor, paint, door sets and cat flaps as style kinds (F80, UI PR #454);",
)
sub(
    "a roll of 1 the last row; a gift with no id pays nothing;",
    "a roll of 1 the last row; a spin opened with the spin bank at its cap pays the table's 10 golden fish instead (v0.13.9, engineer PR #464), from the cap up only, the roll itself untouched and every other gift paid as rolled; a gift with no id pays nothing;",
)

# S35 and S40: twelve pieces a page and the new chances
sub(
    "The Decor Alley page's \"5 pieces\" pays 25 golden fish (\"Alley Crate Index reward: +25 golden fish\").",
    "The Decor Alley page's \"5 pieces\" pays 25 golden fish (\"Alley Crate Index reward: +25 golden fish\") and its last card reads \"All 12\" (F80: the door set and cat flap count).",
)
sub(
    "each piece's chance (15%, 9%, 10%, 2.5%, 0.5%) before any open.",
    "each piece's chance (12%, 6.75%, 10%, 2.5%, 0.5% since F80's door set and cat flap) before any open.",
)
sub(
    "The Decor tab shows six pages with the found pieces",
    "The Decor tab shows six pages of twelve with the found pieces",
)

# S50: the Park's barriers
sub(
    "at the Woods, climb to the tree house and the Great Oak nook |",
    "at the Woods, climb to the tree house and the Great Oak nook. In the Park (Model-Agent PR #466) jump at each hedge row from the path and from a bench or urn beside it, and at the outer wall from inside and, at Tier 1 while the Park is locked, from outside; back the camera into a hedge row |",
)
sub(
    "no deck you can see is out of reach. One ticket per spot you fall through,",
    "no deck you can see is out of reach. Nobody gets over a Park hedge row or its outer wall, so the only ways on are the two hedge gaps and the gate, and the camera never snaps in at the invisible walls. One ticket per spot you fall through or jump over,",
)

# S52: the full bank case
sub(
    "| S52 Mystery Visitor (F64; engineer PR #459, UI PR #451) |",
    "| S52 Mystery Visitor (F64; engineer PRs #459 and #464, UI PR #451) |",
)
sub(
    "(the spin once with `spins` at the bank cap)",
    "(the spin once with `D:Invoke(\"spins\", nil, 19)` and once with `D:Invoke(\"spins\", nil, 20)`, the bank cap)",
)
sub(
    "With the spin bank full the spin is dropped until v0.13.9 lands, then it pays 10 golden fish instead (skip that half till then).",
    "With 19 spins banked the spin gift banks the 20th; with the bank full (v0.13.9, engineer PR #464) it pays 10 golden fish instead, and the gift card, the fish counter and `mystery_gift` all say 10 golden fish while the bank stays at 20.",
)

# S53: door sets and cat flaps
after_row(
    "| S52 Mystery Visitor",
    "| S53 Door sets and cat flaps (F80; engineer PR #462, UI PR #454, VFX PR #457) | Join with a fresh profile at Tier 1. `D:Invoke(\"giveCrate\", nil, \"alley_crate\", 40)` and `D:Invoke(\"giveCrate\", nil, \"classic_crate\", 40)` and open them at the Market until the Decor screen lists the Fire Escape Door, the Neon Paw Flap and the Paned Glass Door. Note Tips/s and the free decor spots. A second client stands in the street before your cafe. In Decor press \"Use it\" on the Fire Escape Door; walk in and out of the front door and out of the back door to the yard. \"Use it\" on the Neon Paw Flap; then on the Paned Glass Door. The second client walks round to your yard. Remove the door set with the flap still in use, then Remove the flap. Use both again, leave and rejoin (API access on), then leave the game and look at the plot from the second client | The Decor screen files them under Door and Cat flap with their rarity and \"+2% tips while in use\" (Common) or \"+4%\" (Rare). A door set swaps both doors at once: the front doorway and the back door show its door (a placeholder leaf in its rarity colour with a gold knob until the models land), standing on the floor, filling the opening and facing out. You, customers and cats pass both doorways as before (the doors never collide) and the camera never snaps against them. The flap sits low at the bottom centre of the back door's yard face, on the door set's door when one is in use and on the cafe's own back door otherwise, and moves across when the door set changes. A new door set or flap takes the old one's place; neither uses a decor spot. Tips/s rises by the piece's share while it is in use and drops back on Remove. Each new door set flashes both doors green and a new flap its flap, for you only (E16). The second client sees the front door from the street and the back door and flap from the yard. Remove brings back the cafe's own doors and flap. After the rejoin the same door set and flap are in place; once you leave, the plot's For Rent cafe has its plain doors | golden-fish.md 4b, F80 done when |",
)

# E16: door flashes now run
sub(
    "| E16 Decor equip flash (VFX PR #434) |",
    "| E16 Decor equip flash (VFX PRs #434 and #457) |",
)
sub(
    "Once F80's doors are in the catalog (VFX PR #457), a new door set flashes both its doors and a new cat flap its flap.",
    "A new door set flashes both its doors and a new cat flap its flap (during S53; the server half came with engineer PR #462).",
)

# 4.4 abuse row
anchor = "| Rich tip none (manual) |"
sub(
    anchor,
    "| Door sets and cat flaps (manual; engineer PR #462) | On a profile without doors: `ToggleDecor(\"alley_fire_escape_door\", true)`. Then owning the Fire Escape Door and the Paned Glass Door: fire `ToggleDecor` true for both in one frame; `ToggleDecor(\"classic_bell_flap\", true)` 30 times in one second; `ToggleDecor(\"alley_fire_escape_door\", false)` when it is not in use; `ToggleDecor(\"alley_fire_escape_door\", \"yes\")` | An unowned door does nothing. The pair in one frame leaves one door set in use, the same one in both doorways, never two leaves in one doorway; the burst leaves one flap model; putting away a door not in use changes nothing; a non-boolean is dropped by `Guard`. No server error |\n"
    + anchor,
)

# Section 5 checklist
anchor = "- [ ] F31 and F44:"
sub(
    anchor,
    "- [ ] F80 door sets and cat flaps: a door set swaps both doors and a flap sits low on the back door, one of each in use, no decor spot, both passable, gone with the plot (S53); twelve pieces a crate and decor10 at all twelve (S35, S40)\n"
    + anchor,
)

open(path, "w", encoding="utf-8").write(text)
print("plan 0430 applied")
