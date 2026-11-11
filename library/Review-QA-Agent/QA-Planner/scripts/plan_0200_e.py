#!/usr/bin/env python3
"""QA catch-up part E: #442 potion button, bag, timers and the Mystery gift card (F64, UI half)."""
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
    "espresso, net and coin decor about five to a hundred\ntimes dearer, income unchanged.",
    "espresso, net and coin decor about five to a hundred\ntimes dearer, income unchanged. The F64 potion button, bag, timers and Mystery gift card are on `main` too (UI PR\n#442) but the server sends no potions yet, so the button stays empty and potion rows are skipped.",
)

anchor = "| `CatLock.spec` |"
sub(
    anchor,
    "| `PotionLogic.spec` | The potion bag, the HUD's potion timers and the Mystery gift's words (ui-designer, F64, UI PR #442; the server half is not built): the four F64 potions until the server sends `Catalog.potions`, then the catalog's order, names and effects, an unknown potion named from its id and shown last, rows without an id skipped; the bag count and time left from `endsAt`, Use only with one in the bag and room under the cap, a finished or broken timer not running; running timers in bag order; the clock in minutes and seconds rounded up; the gift chances from `Catalog.mysteryGift` or the data model's table adding up to 100, in one short line, and what a gift held | data-model 12b |\n"
    + anchor,
)

sub(
    "`FoodOdds.rich` (UI PR #418): each rarity's name and share in its own colour,",
    "`FoodOdds.rich` (UI PR #418): each rarity's name and share in its own colour, joined by a no-break space so a row never wraps between them (UI PR #442),",
)

open(path, "w", encoding="utf-8").write(text)
print("plan 0200 part E applied")
