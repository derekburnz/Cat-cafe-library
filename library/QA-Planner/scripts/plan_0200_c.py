#!/usr/bin/env python3
"""QA catch-up part C: #433 (strays stop at any visible model, cafe tables off the door to counter walk)."""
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
    "The green flash on decor you put out is on `main` (VFX PR\n#434, E16).",
    "The green flash on decor you put out (VFX PR #434, E16)\nand engineer PR #433 (strays stop at any visible model; the cafe tables in two columns off the door to counter walk)\nare on `main`.",
)

anchor = "| F76, F77 (town v3 and v3.1) |"
idx = text.index(anchor)
text = (
    text[:idx]
    + "| Cafe tables (engineer PR #433, Derek 01:27) | `Layout.spec` (QA edges) | Six tables, filled two a tier, as mirrored pairs on three rows; no table or chair reaches inside x -6.3 to 6.3, so the walk from the front door to the counter and the order point is clear; customers walk the aisle at x 2 either side, at least 2 studs from every waiter, and along each row's lane, which runs at least 2.6 studs from every table's middle; the straight walk from the back door to the front door passes every table a stud clear (N237); the rich tip's coin pile sits on table 1 |\n"
    + text[idx:]
)

sub(
    "| Table and two chairs appear, rate x1.10 exactly.",
    "| Table 1 and its two chairs appear at the front left, beside the walk from the door to the counter and never in it (engineer PR #433), rate x1.10 exactly.",
)

sub(
    "Each stops at the counter for about 2 s with an `Order` (coffee, cake or milk), sits, gets `Served`, leaves.",
    "Each stops at the counter for about 2 s with an `Order` (coffee, cake or milk), sits, gets `Served`, leaves. Since engineer PR #433 a customer walks down the middle aisle, then along the walkway beside its table's row to its chair, never through a table, a chair or a waiter; with all six tables (`Debug.setUpgrade(nil, \"tables\", 6)`) walk yourself from the front door to the counter and from the back door to the front door without bumping one.",
)

sub(
    "   floor a player can reach, never inside a wall strip or a prop (N84).",
    "   floor a player can reach, never inside a wall strip or a prop (N84). Since engineer PR #433 a stray stops just short\n   of anything a player can see, the area sets' fences, benches and stalls that do not collide included, never\n   halfway into one; a stray that lands against a decoration still runs away from it on its next flee; once in each\n   area set.",
)

open(path, "w", encoding="utf-8").write(text)
print("plan 0200 part C applied")
