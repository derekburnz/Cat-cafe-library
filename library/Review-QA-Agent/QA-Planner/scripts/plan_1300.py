#!/usr/bin/env python3
"""QA: the Common rarity gem, the stuck mark in view with its gem (VFX PR #543) and the crate on the counter (#525)."""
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
    "was caught (engineer PR #502, perches review S88). The Sewer v3.2 set (#491) is an asset only",
    "was caught (engineer PR #502, perches review S88); the opened crate on the Market counter with its lid (VFX PR #525,\n"
    "models #524); a grey gem over Common strays too, and the stuck mark only in view with the cat's gem over it (VFX PR\n"
    "#543, Derek 12:13 to 12:15). The Sewer v3.2 set (#491) is an asset only",
)

# 3.1 spec rows
sub(
    "and stays few (the nearest 6 within 160 studs) | effects list |",
    "and stays few (the nearest 6; within 100 studs and only in view since VFX PR #543, see `EffectsStuckMarkView.spec`) | effects list |",
)
after_row(
    "| `EffectsStuckMark.spec` |",
    "| `EffectsStuckMarkView.spec` | The stuck mark in view (vfx-animator, VFX PR #543, Derek 12:13 and 12:14; QA moved it and added edges): it stays half a second after the cat was last seen, then hides; that grace outlasts one check; a sight line looks past at most a few see-through parts; the cat's rarity gem, a stray's size, sits just over the \"!\"; Common strays get a grey gem; the gem's slots go to the nearest Rare and better first and Commons fill the rest. QA: the effects list's numbers (100 studs, the 6 nearest, 0.5 s, 3 see-through parts, the gem 0.8 studs 0.15 over the mark, gone within 10 and back past 11); a cat seen this instant counts with no grace; a Rare out of range, at a broken or infinite distance never takes a Common's slot and the Commons that fill in are the nearest; more Rares than slots fill every slot with the nearest Rares | effects list |",
)
sub(
    "| `EffectsRarityMark.spec` | The stray rarity gem (vfx-animator, VFX PR #447, Derek 01:25; QA moved it and added edges): Rare and better show one and Common, a missing or unknown rarity none;",
    "| `EffectsRarityMark.spec` | The stray rarity gem (vfx-animator, VFX PR #447, Derek 01:25; QA moved it and added edges): every known rarity shows one, Common in grey since VFX PR #543 (Derek 12:15), a missing or unknown rarity none;",
)
sub(
    "only Mythical glints; the effects list's numbers (0.9 studs up, a 0.15 stud bob over 1.8 s, a glint every 2.2 s, the 12 nearest) | effects list |",
    "only Mythical glints; the effects list's numbers (0.9 studs up, a 0.15 stud bob over 1.8 s, a glint every 2.2 s, the 12 nearest); each rarity's gem the colour data-model section 2 gives it (Common #8E97B2) | effects list, data-model 2 |",
)
after_row(
    "| `EffectsIntroPuff.spec` |",
    "| `EffectsMarketCrate.spec` | The opened crate on the Market counter (vfx-animator, F53, VFX PR #525, models #524; QA moved it and added edges): each crate names its model, the golden twin `_Gold`, nothing for no area; the lid swings open quickly to 105 degrees at most and the crate stays past the swing. QA: every crate in the Catalog names one of the twelve models in `assets/cat-cafe/rbx`, each once, golden only for golden crates; the effects list's numbers (0.6 size, 105 degrees over 0.3 s, gone 1.8 s after the open over 0.4 s); the lid never closes as it swings and ends wide open | effects list, golden-fish.md 4 |",
)

# Section 4 E rows
sub(
    "| A red \"!\" with a cream outline pops up out of every trap holding a stuck cat and bobs (still bobbing with Reduce Motion on), drawn over the bin's rim and the props, readable from the far end; at most the nearest 6 within 160 studs show.",
    "| A red \"!\" with a cream outline pops up out of every trap holding a stuck cat you can see and bobs, with the cat's rarity gem (grey for a Common) just over it bobbing with it; at most the nearest 6 within 100 studs show. Since VFX PR #543 (Derek 12:13) it shows only in view: a wall, a building or the far side of a rock hides it as it hides the trap, walking round into view pops it up, turning the camera away and back pops it again, a trap seen through a window or leaves still shows, and a lamp post or a player passing in front never makes it pop (it waits half a second). Reduce Motion: it appears with no pop or bob.",
)
sub(
    "| A small gem in the rarity colour (blue Rare, purple Epic, gold Legendary, pink-red Mythical) bobs over every Rare and better stray's head, readable from across the area, none over Commons;",
    "| A small gem in the rarity colour (grey Common since VFX PR #543, blue Rare, purple Epic, gold Legendary, pink-red Mythical) bobs over every stray's head, readable from across the area; with more than 12 strays in 80 studs the Rare and better ones keep their gems and the farthest Commons lose theirs;",
)
after_row(
    "| E19 ",
    "| E20 Crate on the counter (F53; VFX PR #525, models #524) | At the Golden Fish Market open an Alley Crate, a Park Crate, a Classic Crate and a golden crate (`D:Invoke(\"giveCrate\", ...)` per crate), then two in a row; a second player beside the stall watches; Reduce Motion on once | Each open puts that crate's own model on the counter at 0.6 size facing you, its golden twin for a golden crate, and its lid swings up on its back hinge over 0.3 s without passing through the body while the piece's rarity pops out of the open top in its colour at once; it stays until about 1.8 s after the open and fades; the second open replaces the first at once. Only the opener sees it. Reduce Motion: the lid is open from the start |",
)

# Section 5 checklist
sub(
    "- [ ] Rarity gem and splashes: Rare and better strays wear a gem from across an area, gone up close (E17);",
    "- [ ] Rarity gem and splashes: every stray wears a gem from across an area, Commons in grey, gone up close (E17); a stuck cat's \"!\" and gem show only in view (E14); an opened crate sits on the Market counter and its lid swings up (E20);",
)

open(path, "w", encoding="utf-8").write(text)
print("plan 1300 applied")
