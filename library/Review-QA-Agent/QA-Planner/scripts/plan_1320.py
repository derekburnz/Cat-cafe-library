#!/usr/bin/env python3
"""QA: F83 harder catching and rescues (engineer PR #550, data-model v0.13.15)."""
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
    "#543, Derek 12:13 to 12:15). The Sewer v3.2 set (#491) is an asset only",
    "#543, Derek 12:13 to 12:15); F83 harder catching and rescues (engineer PR #550, data-model v0.13.15: the net's\n"
    "windows times the stray's `catchWindow` 0.9 to 0.5, the tree's falling cat too, and faster bars with narrower zones).\n"
    "The Sewer v3.2 set (#491) is an asset only",
)

# 3.1 spec rows
after_row(
    "| `Catching.spec` |",
    "| `CatchFeel.spec` | F83's feel in numbers (QA, data-model 10 and 10b v0.13.15): from the build's own `Circles.windowsFor`, each rarity's circles, the real bar (`RescueMarker`, speed, zone width and tolerance), `Rescue.hitsNeeded` and RescuePatience, the chance a try nets a stray matches the design's table within a point (Basic Net 95 / 85 / 67 / 44 / 21% and Master Net 100 / 99 / 97 / 88 / 69% at 50 ms presses; 84 / 63 / 39 / 18 / 6% and 98 / 92 / 80 / 59 / 33% at 70 ms), and so does a bar rescue (100 / 100 / 97 / 73 / 37% at 50 ms, 100 / 99 / 77 / 37 / 11% at 70 ms); a Basic Net Common stays at 94% or better (80% at 70 ms); every better net helps at every rarity and every rarer cat is harder; every hit and spare paw fits inside the 15 s deadline; the tree's falling cat, one circle on the Pro Net times its own `catchWindow`, stays over 85% and never harder than the same cat's net catch | data-model 10 and 10b, F83 |",
)
sub(
    "each rarity's speed, width, hits, three paws and a 15 s deadline;",
    "each rarity's speed, width, hits, three paws and a 15 s deadline (since F83, engineer PR #550: speeds 1.0 to 1.8, zones 0.26 to 0.10, the tree's circle on the Pro Net times the stuck cat's `catchWindow`);",
)

# 3.1 feature row
after_row(
    "| F81 (bigger side areas) |",
    "| F83 (v0.13.15) | `Circles.spec`, `Catalog.spec`, `Config.spec`, `Rescue.spec` (engineer PR #550), `CatchFeel.spec` and `Pace.spec` (QA) | `catchWindow` 0.9 / 0.8 / 0.7 / 0.6 / 0.5 by rarity; `Circles.windowsFor` the net's Perfect and Good times it with the net's jitter, judged on the server and sent in CatchSchedule, while `Circles.windows` stays the plain net; the tree's falling cat on the Pro Net times its own; the bar 1.0 to 1.8 bar lengths a second with zones 0.26 to 0.10. QA: the design's catch and rescue chances (`CatchFeel.spec`) and Tier 2 still at about 15 minutes with misses and chases (`Pace.spec`, section 6). Studio only: the narrower bands drawn on the circles, and how it feels on a phone (S57) |",
)

# S4 and S11, S12
sub(
    "Within 0.045 s of the target is Perfect, within 0.11 s Good, else Miss.",
    "Within 0.045 s of the target is Perfect, within 0.11 s Good, else Miss; since F83 (engineer PR #550) a Common's are 0.9 of that, 0.0405 and 0.099 s, and CatchSchedule's `windows` say so.",
)
sub(
    "The bar's marker moves at 0.8 bar lengths per second, the zone is 0.30 wide.",
    "The bar's marker moves at 1.0 bar lengths per second, the zone is 0.26 wide (0.8 and 0.30 before F83).",
)
sub(
    "(`RescueBarSpeed` Rare 1.0 up to Mythical 1.6, `RescueZoneWidth` 0.24 down to 0.12)",
    "(`RescueBarSpeed` Rare 1.2 up to Mythical 1.8, `RescueZoneWidth` 0.20 down to 0.10, F83)",
)
sub(
    "then one catch circle (Common shrink time, Pro Net windows 0.065 and 0.155) must score Good or Perfect;",
    "then one catch circle (Common shrink time, Pro Net windows 0.065 and 0.155 times the stuck cat's `catchWindow` since F83: 0.0585 and 0.1395 for a Common) must score Good or Perfect;",
)

# S57
after_row(
    "| S56 Cat Collector",
    "| S57 Harder catching and rescues (F83; engineer PR #550) | With a Basic Net by day, catch a Common (`tabby`), then an Epic (`D:Invoke(\"spawnStray\", \"sphynx\")`) and a Mythical (`midnight`) beside you, reading each `CatchSchedule`; then `D:Invoke(\"setUpgrade\", nil, \"net\", 3)` and catch another Mythical. Rescue a Legendary from a bin (`Debug.spawnStuckCat`) and a Rare from a Park tree. Then on the phone emulator (and a real phone on mobile data once) try a Common and an Epic five times each and count the catches | CatchSchedule's `windows` are the net's times `catchWindow`: Basic Common 0.0405 and 0.099, Epic 0.0315 and 0.077, Mythical 0.0225 and 0.055; Master Mythical 0.04 and 0.09. The bands drawn on the circles are as wide as those windows (a Mythical's half a Common's at the same net), and a press inside the drawn band is never judged a Miss. The Legendary bar runs at 1.6 with a 0.12 zone; the tree's falling Rare circle has Good 0.124. Tries stay unlimited, a failed rescue keeps the cat stuck, nothing is lost. On the phone a Common is caught in one or two tries and an Epic in about one try in two to three (data-model 10's feel targets); if the Basic Net feels mean on touch, report it with the ping (`[Catch]` lines) rather than retune | data-model 10 and 10b, F83 done when |",
)

# Section 5 checklist
sub(
    "- [ ] F57 A miss sends the cat about twice as far as before;",
    "- [ ] F83 Rarer cats have narrower timing bands (a Mythical's half a Common's) and rescue bars run faster with smaller zones; a Common still catches in one or two tries; a better net still helps (S57)\n"
    "- [ ] F57 A miss sends the cat about twice as far as before;",
)

open(path, "w", encoding="utf-8").write(text)
print("plan 1320 applied")
