#!/usr/bin/env python3
"""QA: Pace.spec models catch misses and chases (Design-Agent's ask for F83, data-model v0.13.15, PR #544)."""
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
    "joining at a random point of a running server's day: the tutorial Common at 75 s, 4 or 5 Alleyway trips a day while the sunrise wave lasts, home between trips and all night,",
    "joining at a random point of a running server's day: the tutorial Common at 75 s, 4 or 5 Alleyway trips a day while the sunrise wave lasts, each stray netted with presses spread about 50 ms either side of the target (graded by `Circles` on the net level's windows times the stray's `catchWindow`, F83), a miss costing the real chase (`Catching.fleeUntil`, the misser's 3, 6 and 10 s steps, the walk over at the Startled speed first), a late trip delaying the next and a stray still loose at the dusk banner left behind, home between trips and all night,",
)
sub(
    "The median of 40 seeded runs reaches Tier 2 in 10 to 20 minutes, and the cats are ready before the coins | data-model 11 and 12, features 8, F60, F61 |",
    "The median of 40 seeded runs reaches Tier 2 in 10 to 20 minutes, and the cats are ready before the coins; a shakier player (presses within about 70 ms) too | data-model 10, 11 and 12, features 8, F60, F61, F83 |",
)
sub(
    "matches that player. Both sit inside the window, so the tier costs stay.",
    "matches that player. Both sit inside the window, so the tier costs stay. On 2026-10-28 (data-model v0.13.15, F83)\n"
    "`Pace.spec` started netting each stray with presses spread about 50 ms, so misses and chases cost their real time.\n"
    "On the build before F83 about 3% of tries miss and Tier 2 stays at about 15 minutes (12 for the saver). With F83's\n"
    "`catchWindow` patched in by hand (0.9 to 0.5) about 8% of tries miss, the chases cost about 8 s a run and Tier 2\n"
    "still lands at about 15 (12 for the saver); at 70 ms presses about a quarter of tries miss and it is still about\n"
    "15, and at 100 ms about 15 with the cats ready at 11. Tier 2 waits on coins, not on catching, because Alleyway\n"
    "strays are mostly Commons and Rares. A net at 0.15 of its windows takes it to 25 to 30 minutes and fails the check.",
)

open(path, "w", encoding="utf-8").write(text)
print("plan 1240 applied")
