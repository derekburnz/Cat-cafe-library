#!/usr/bin/env python3
"""QA catch-up: the 02:10 to 02:30 merges (#438, #440, #444 to #448, #450 to #456)."""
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


def row(prefix, new):
    global text
    pattern = re.compile("^" + re.escape(prefix) + ".*$", re.M)
    found = pattern.findall(text)
    if len(found) != 1:
        raise SystemExit(f"expected one row, found {len(found)}: {prefix!r}")
    text = pattern.sub(lambda _: new, text, count=1)


def after_row(prefix, new_row):
    global text
    start = text.index("\n" + prefix) + 1
    end = text.index("\n", start)
    text = text[: end + 1] + new_row + "\n" + text[end + 1 :]


# Front matter: one clean paragraph for what is on main and one for what is not
start = text.index("**Town v3.1 and the v0.12 and v0.13 builds**")
end = text.index("potion rows are skipped.", start) + len("potion rows are skipped.")
text = (
    text[:start]
    + """**Town v3.1 and the v0.12 and v0.13 builds** (2026-10-28 00:00 to 02:30, QA PRs #431 and #449 and the 02:30
catch-up). The town is the compass (F76 and F77, [town-layout-v3.md](../design/cat-cafe/town-layout-v3.md)): the
Alley Square, the street arch and the manhole are gone, so rows that named them use the Town Square's side arches,
the `nook` points at the alley ends and the gates off the back alleys (S44). On `main`: F55 getaway; F75 cat levels
with the hover card; F72's intro (nine shots in about 24 s; since #448 and #453 Skip shows at once and its bar fills
over 5 s); the v0.13.1 bait prices (#415); waves of 6, 5, 5, 4 and 4 strays (#426, #428); rich tips paid and
popping "+$X" only when claimed (#428, #439); food into the bowl from anywhere (#428, #420); only Mythical strays
making a sound (#430); only My Cafe keeping a marker (#432); strays stopping at any visible model and the cafe
tables in two columns (#433); the green flash on placed decor (#434); the v0.13.6 prices (#437, #441: Tiers 2 to 5
cost 8,000, 80,000, 700,000 and 5,000,000, Tables from `$150`, the Bait bowl `$600`, income unchanged); a carrier's
death dropping the cat (v0.13.3, #438); every area rolling the Alleyway's odds with farther areas' cats earning more
(v0.13.7, #446: x1, 1.5, 2.25, 3.5 and 5); the stray rarity gem (#447); the Town Square set (#444); solid area sets
with climbable ladders (#452); water splashes with a soft step for players (#455, #456).

Built on one side only, so their rows are skipped: F79 bedtime (the client half, #429; until the server sets
`Bedtime` the cats nap at their stations as in E10), F64 potions and the Mystery gift (the UI, #442 and #451; the
server sends no potions yet, so the button stays empty), F80 door and cat flap decor (the UI, #454; the catalog
has no doors yet), the intro's ten-shot cut and shot 4 job card (the UI, #448; `Intro.SHOTS` is still 9) and F62
cat lock (the UI; no server `LockCat`). Not built at all: the F78 catalog switch (until it lands `calico`, `sphynx`
and `midnight` are still Alleyway cats; after it a spare cat never spawns by itself, so rows that spawn one with
`Debug.spawnStray` use `binbag`, `taxi` and `neon`, the cats in their slots), F81 bigger side areas (#440) and the
v0.13.8 potion cap (#445)."""
    + text[end:]
)

# S5: the death drop is built (#438)
sub(
    "a Reset while carrying lands you at the Town Square spawn, still carrying (review S85), until data-model v0.13.3 is built (design PR #422, skip that half till then): then the death drops the cat where you died, as a Dropped stray anyone can pick up inside a catching area and back to its own area anywhere else, the Reset never checks it in, and leaving the game while carrying still does |",
    "a Reset while carrying (data-model v0.13.3, engineer PR #438) drops the cat where you died with the toast \"You dropped <name>.\": a Dropped stray anyone can pick up inside a catching area, back to its own area anywhere else; you respawn by your own back door empty-handed and the Reset never checks the cat in. Leaving the game while carrying still checks it in |",
)
row(
    "| Reset while carrying (manual;",
    "| Reset while carrying (manual; engineer PR #438) | Catch a stray deep in the Alleyway, set `Humanoid.Health = 0` from the client (what Reset Character does), then fire `CheckIn()` during the respawn and again once you stand by your own back door. Then carry one and fall off the world's edge (or move the root below the floor from the client) | The cat lands where you died as a Dropped stray anyone can pick up; neither `CheckIn` adds it to the book or the cat room, and no first-catch reward is paid. A carrier with no root left still loses the cat, which goes home to its area (review N240) |",
)

# S46 and IntroLogic: the Skip bar is built (#448, #453), the ten-shot cut is not
sub(
    'Skip ("Skip »" bottom right, gamepad B) shows 2 s into a first play and ends the intro at once.',
    'Skip ("Skip »" bottom right, gamepad B) shows at once with its bar filling over 5 s (UI PR #448, engineer PR #453); a press before the bar is full does nothing, and once it is full Skip ends the intro at once.',
)
sub(
    "Derek's 00:57 change (Skip after a 5 s fill bar, ten shots in 25.5 s with your own avatar catching a Tuxedo, carrying it home and giving it the waiter job; design PR #409) is not built: skip those checks until it lands |",
    "The rest of Derek's 00:57 change (ten shots in 25.5 s with your own avatar catching a Tuxedo, carrying it home and giving it the waiter job, with the job card by the waiter spot; design PRs #409 and #450) has its UI half (#448) but the controller still plays nine shots: skip those checks until it lands |",
)
sub(
    "| The intro screen's numbers (ui-designer, F72, UI PR #345): Skip 2.0 s into a first play and at once on a replay,",
    "| The intro screen's numbers (ui-designer, F72, UI PRs #345 and #448): Skip's bar filling over 5.0 s on a first play and full at once on a replay (`skipFill`: steady over the wait, full after it, full with no wait, empty for a broken clock), one dot per shot of the shared `Intro`,",
)
sub(
    "Skip reporting the shot showing (1 before the first, never past 9). The 5 s fill bar before Skip (design PR #409) is not built yet |",
    "Skip reporting the shot showing (1 before the first, never past the last) |",
)

# 3.1: the moved specs and the Catalog QA edges
after_row(
    "| `EffectsEquipFlash.spec` |",
    "| `EffectsRarityMark.spec` | The stray rarity gem (vfx-animator, VFX PR #447, Derek 01:25; QA moved it and added edges): Rare and better show one and Common, a missing or unknown rarity none; it hides while anyone catches the cat (any non-zero `LockedBy`), within 10 studs and past 80, comes back only past 11 so the edge never flickers, never shows for a broken distance; only Mythical glints; the effects list's numbers (0.9 studs up, a 0.15 stud bob over 1.8 s, a glint every 2.2 s, the 12 nearest) | effects list |\n"
    + "| `EffectsSplash.spec` | Water splashes (vfx-animator, VFX PR #455, Derek 01:33; QA moved it and added edges): water is a part whose name ends in `Water` or `Puddle`, capitals as written; feet count as in it from 0.4 studs over its top to 3 under, edges included, a round pool by its smaller half; a splash every stride (2.6 studs for a player, 1.1 for a cat), exactly on the stride, never banking more than one; the effects list's numbers (5 and 3 drops, 1.8 and 1 stud ripples over 0.5 s, the 6 nearest on a PC and 3 on a phone, within 60 studs) | effects list |",
)
sub(
    "| Cats, rarities, spots, upgrades, decor, lures, areas: ids snake_case and unique, odds sum to 100, model names from ids |",
    "| Cats, rarities, spots, upgrades, decor, lures, areas: ids snake_case and unique, odds sum to 100, model names from ids; since v0.13.7 (engineer PR #446) one set of odds in every area and each cat's income its rarity's times its area's multiplier (QA edges: every area farther out pays more, a farther cat never earns less than the same rarity nearer, a spare cat pays by its `incomeArea` once F78 lands) |",
)
sub(
    " Studio only: what shows from the fountain, the signpost's locks, the walks, where strays go and the Alley arrival (S44) |",
    " Studio only: what shows from the fountain, the signpost's locks, the walks, where strays go and the Alley arrival (S44). QA edges for the Town Square set (engineer PR #444): seven benches at one radius, each turned to face the fountain, the signpost in the eighth place; benches, lamps and gardens off the open cross and 6 studs from the spawn; the gardens in the garden strips clear of the path to the side arches; a sign arch over the street at the north and south edges |",
)

# S44: the square set; S49 area income; S50 climbing
sub(
    "the back alleys are closed at both ends, and no Alley Square, street arch or manhole is left anywhere | F76, F77 |",
    "the back alleys are closed at both ends, and no Alley Square, street arch or manhole is left anywhere. Since engineer PR #444 the Town Square wears its set: the paving with no flicker of a second floor under it, the fountain, seven benches round it facing in (the signpost in the eighth place), four lamps lit at night, buntings and a sign arch over the street at each end, and the four gardens; nothing blocks the open cross or the spawn | F76, F77 |",
)
after_row(
    "| S48 Area-themed cats",
    "| S49 Area income (v0.13.7; engineer PR #446) | `D:Invoke(\"giveCat\", nil, id)` for a Common from each area: `tabby` (Alleyway), `snow` (Park), `biscuit` (Neighbourhood), `moss` (Woods), `rusty` (Sewer); hover each card and read `Debug.snapshot` | Each cat's base rate (its card's rate over its charm and level) reads 1, 1.5, 2.25, 3.5 and 5 a second, times 1.5 in its favourite role; the HUD's rate adds them up. Strays in a later area are no rarer than in the Alleyway (the gems in E17 show about one Rare or better in four everywhere) | data-model 4b and 9 |\n"
    + "| S50 Solid sets and ladders (Model-Agent PR #452, Derek 01:35) | In each area set and the Town Square walk every deck, plank bridge, rail and step; climb every ladder (an invisible TrussPart sits behind its rungs) to its deck and back down; walk into flower beds, round rocks and a tree trunk; at the Woods, climb to the tree house and the Great Oak nook | Planks, decks, rungs and rails hold you up (nothing thinner than 0.12 or shorter than 0.9 lets you through); every ladder climbs with W and you step off on top; flowers never block you; a round rock or bush stops you at its curve, never a stud out from it; no deck you can see is out of reach. One ticket per spot you fall through, with the set and a screenshot | style guide 1, area-sets.md |",
)

# E17 and E18 after E16
after_row(
    "| E16 Decor equip flash",
    "| E17 Stray rarity gem (VFX PR #447) | At sunrise in each open area stand at the gate and look across; walk up to an Epic (`D:Invoke(\"spawnStray\", \"sphynx\")` before F78) and stop at about 10 studs, step in and out over the edge; start a catch on it with a second client watching; catch it. Then a gold Rare and a Mythical (`midnight`). Reduce Motion on once | A small gem in the rarity colour (blue Rare, purple Epic, gold Legendary, pink-red Mythical) bobs over every Rare and better stray's head, readable from across the area, none over Commons; it follows a walking or fleeing cat and rides a cat on a porch or the Sewer catwalk. It goes within 10 studs, where the Catch card names the cat, and comes back only past 11, never flickering; it hides for everyone while anyone catches the cat and goes at once when the cat is caught. The Mythical's glints at its corner; a gold cat shows its gem and its gold sparkle. Reduce Motion: no bob, the glint still |\n"
    + "| E18 Water splashes (VFX PR #455) | Walk and run through an Alley puddle, the Park and Town Square fountains, the Neighbourhood kiddie pool and the Woods stream; stop in the water; walk round a fountain's rim; jump over a puddle and land in one. A second client watches. Watch a stray wander through a puddle. Low performance on once, the phone emulator once | Each step in the water splashes a few droplets and a pale ripple under the foot, one stepping in and then about every stride, alternating feet; standing still, the rim and the air over the water make none and a landing makes one. A stray's splashes are smaller and closer together. The second client sees yours. At most the 6 nearest walkers splash on a PC, 3 on a phone and only you in Low performance; the waterfall's falling water makes none |",
)

# A14 after A13
after_row(
    "| A13 Quiet music, purrs and the Tackle",
    "| A14 Water steps (Sound-Agent PR #456, sound list v0.9) | With Sound effects on, walk a player through the Woods stream and a Sewer puddle, then run; a second client walks beside you, then 40 studs away; watch a stray wade through a puddle | A soft slosh with a little drip plays on each of a player's splashes (E18), a little higher or lower each step and no louder than footsteps; at most three overlap; you hear the second client's only within 30 studs. A stray wading makes no sound. The Sound volume slider and the Sound effects switch (S33) control it |",
)

# Section 5 checklist lines
anchor = "- [ ] F31 and F44:"
sub(
    anchor,
    "- [ ] v0.13.7 area income: a Common from a farther area earns more (1, 1.5, 2.25, 3.5, 5 a second), and every area's strays are as rare as the Alleyway's (S49)\n"
    "- [ ] Rarity gem and splashes: Rare and better strays wear a gem from across an area, gone up close (E17); steps in water splash and slosh softly (E18, A14)\n"
    + anchor,
)

open(path, "w", encoding="utf-8").write(text)
print("plan 0230 applied")
