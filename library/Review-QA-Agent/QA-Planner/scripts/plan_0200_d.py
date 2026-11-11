#!/usr/bin/env python3
"""QA catch-up part D: #437 pricier unlocks (data-model v0.13.6)."""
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
    "and engineer PR #433 (strays stop at any visible model; the cafe tables in two columns off the door to counter walk)\nare on `main`.",
    "and engineer PR #433 (strays stop at any visible model; the cafe tables in two columns off the door to counter walk)\nare on `main`, and so are the v0.13.6 prices (design PR #437, Derek 01:38): Tiers 2 to 5 cost 8,000, 80,000,\n700,000 and 5,000,000, Tables from `$150`, the Bait bowl `$600`, espresso, net and coin decor about five to a hundred\ntimes dearer, income unchanged.",
)

sub(
    "| Cafe multiplier, cat rate with favorite and variant, income sum, lazy settle, offline gain and cap, affordability, blockers in gate-before-coins order, seats, counts, the loop script in numbers |",
    "| Cafe multiplier, cat rate with favorite and variant, income sum, lazy settle, offline gain and cap, affordability, blockers in gate-before-coins order, seats, counts, the loop script in numbers (QA: its balance guards read the Catalog's prices since v0.13.6; Tier 2 takes more than 10 minutes on cafe income alone and every rank up costs at least five times the one before) |",
)

sub(
    "Tier 2 with 1,500 coins and 5 cats, refused with 4;",
    "Tier 2 with 8,000 coins (v0.13.6, design PR #437; Tiers 3 to 5 cost 80,000, 700,000 and 5,000,000) and 5 cats, refused with 4 and with 7,999 coins;",
)

sub(
    "| S14 Rank up | Hook: `Debug.setCoins(player, 1500)` and give 5 distinct cats, open the rank up card, rank up | Card ticks cost and 5 different cats; Tier 2: coins drop by 1,500,",
    "| S14 Rank up | Hook: `Debug.setCoins(player, 8000)` and give 5 distinct cats, open the rank up card, rank up | Card ticks cost (8,000 since v0.13.6) and 5 different cats; Tier 2: coins drop by 8,000,",
)

sub('`D:Invoke("setCoins", nil, 1500)` and rank up.', '`D:Invoke("setCoins", nil, 8000)` and rank up.')

sub(
    "| S7 Buy | At `$100` buy Tables; at `$400` buy the Bait bowl",
    "| S7 Buy | At `$150` buy Tables; at `$600` buy the Bait bowl (v0.13.6 prices)",
)

sub(
    "5. Buy Table 1 at `$100` (rate x1.10), then the Bait bowl at `$400`, then Kibble at `$30` (v0.13.1)",
    "5. Buy Table 1 at `$150` (rate x1.10), then the Bait bowl at `$600` (v0.13.6), then Kibble at `$30` (v0.13.1)",
)

sub(
    "the rank up card showing what Tier 2 still needs (1,500 coins and 5 different cats).",
    "the rank up card showing what Tier 2 still needs (8,000 coins and 5 different cats; since v0.13.6 the cats come\n   first, at about minute 9, and the coins later).",
)

open(path, "w", encoding="utf-8").write(text)
print("plan 0200 part D applied")
