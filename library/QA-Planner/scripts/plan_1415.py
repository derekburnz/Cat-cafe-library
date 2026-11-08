#!/usr/bin/env python3
"""QA: hold the Alleyway and Tier 1 parts of the F84 rows (Derek 14:09: the Alleyway moves out too)."""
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
    "| F84 (hometown-cannon.md; not built) | `Layout.spec`, `Config.spec`, a cannon spec (engineer) | When built: the four wild areas at WildAreaDistance 2000",
    "| F84 (hometown-cannon.md; not built) | `Layout.spec`, `Config.spec`, a cannon spec (engineer) | When built: the wild areas at WildAreaDistance 2000 (Derek 14:09: the Alleyway moves out too as a cannon area with a camp, so Tier 1 starts with a flight; its rows wait for the spec update)",
)
sub(
    "At Tier 1 hop in the cannon; `Debug.setTier(player, 2)` and again; Tier 5 and launch to each area,",
    "At Tier 2 hop in the cannon; Tier 5 and launch to each area,",
)
sub(
    "Check 3: Tier 1 sees no cards and \"Rank up to Tier 2 to fly.\", Tier 2 only the Park.",
    "Check 3: Tier 2 sees the Park (the Tier 1 and Alleyway cards wait for the spec update after Derek's 14:09 ask).",
)
open(path, "w", encoding="utf-8").write(text)
print("plan 1415 applied")
