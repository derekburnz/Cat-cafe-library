#!/usr/bin/env python3
"""QA: F67 a dropped cat walks home (engineer PR #502, perches #503 review S88; abuse client QA PR #504)."""
import sys

path = sys.argv[1]
text = open(path, encoding="utf-8").read()


def sub(old, new):
    global text
    count = text.count(old)
    if count != 1:
        raise SystemExit(f"expected one match, found {count}: {old[:90]!r}")
    text = text.replace(old, new)


sub(
    "F63 the Cat Collector on both sides (engineer PR #499, UI\nPR #501; a placeholder `CatCafe_NPC_Collector` until the model lands).",
    "F63 the Cat Collector on both sides (engineer PR #499, UI\nPR #501; a placeholder `CatCafe_NPC_Collector` until the model lands); F67 a dropped cat walking back to where it\nwas caught (engineer PR #502, perches review S88).",
)
sub(
    "| S28 Drop and pick up (F45, F56; engineer PRs #162 and #357, UI PR #168) |",
    "| S28 Drop and pick up (F45, F56, F67; engineer PRs #162, #357 and #502, UI PR #168) |",
)
sub(
    "Catch it, walk out onto the street (or into your cafe) and press the red Drop on the carry banner. Then on the server",
    "Catch it, walk out onto the street (or into your cafe) and press the red Drop on the carry banner, and follow it. Catch one more and drop it 40 studs away, then leave it alone and catch it again where it ends up. Catch a cat up on a perch (a porch, a rock, the Sewer catwalk or the Great Oak's top), carry it 20 studs off and drop it. Then on the server",
)
sub(
    "In the alley the carry ends at once (walk speed back to 20, banner and door marker gone) with \"You let <Cat> go.\"; the cat hops down in front of you as a stray with `Dropped` and `PickUp` true, its catId, variant, charm and rescued flag kept, and no `DropOwner` or `DropOwnerUntil`.",
    "In the alley the carry ends at once (walk speed back to 20, banner and door marker gone) with \"You let <Cat> go. It's walking home.\"; the cat hops down in front of you as a stray with `Dropped`, `PickUp` and `Returning` true, its catId, variant, charm and rescued flag kept, and no `DropOwner` or `DropOwnerUntil`, and walks back to where it was caught at 8 studs a second, round walls and props (F67, engineer PR #502).",
)
sub(
    "From the street or a cafe: \"<Cat> ran back to the Alleyway.\" and it waits on a free Alleyway spawn point as a Dropped stray anyone can pick up;",
    "From the street or a cafe it is the same: it walks from your feet back through the yard gate to where it was caught, and B can pick it up on the way (F67 done when). Left alone it reaches its spot and turns back into a normal stray within 2 studs of it (`Dropped`, `PickUp` and `Returning` false), whose card needs the circles again, and that catch adds no charm; a walk that gets stuck ends with the cat at its spot within 60 s. The perch cat walks to the floor under its perch and appears back up on it, never floating toward it or waiting the 60 s under it (review S88);",
)
sub(
    "The telemetry log has no `drop_outcome` line for either drop (N100) | F45, F07, F41, F56 |",
    "The telemetry log has no `drop_outcome` line for either drop (N100) | F45, F07, F41, F56, F67 done when |",
)
sub(
    "| The cat lands where you died as a Dropped stray anyone can pick up; neither `CheckIn` adds it to the book or the cat room, and no first-catch reward is paid. A carrier with no root left still loses the cat, which goes home to its area (review N240) |",
    "| By day the cat lands where you died as a Dropped stray (\"You dropped <Cat>. It's walking home.\") that walks back to where it was caught, anyone picking it up on the way (F67); neither `CheckIn` adds it to the book or the cat room, and no first-catch reward is paid. A carrier with no root left still loses the cat, which starts at its catch spot (review N240) |",
)
sub(
    "- [ ] F45 and F56 Drop (G or the red Drop button): in the Alleyway the cat hops down at your feet and anyone can pick it up with the hold, no circles; on the street or in your cafe it runs back to its area; a pick up earns no charm",
    "- [ ] F45, F56 and F67 Drop (G or the red Drop button): the cat hops down at your feet, wherever you are, and walks back to where it was caught; anyone can pick it up on the way with the hold, no circles; at its spot it needs the circles again; a pick up earns no charm",
)

open(path, "w", encoding="utf-8").write(text)
print("plan 0745 applied")
