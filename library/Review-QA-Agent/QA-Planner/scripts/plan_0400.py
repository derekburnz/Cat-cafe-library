#!/usr/bin/env python3
"""QA catch-up: F64 potions and the Mystery Visitor, server half (engineer PR #459), and #460, #461."""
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
    "water splashes with a soft step for players (#455, #456).",
    "water splashes with a soft step for players (#455, #456); F64 potions and the Mystery Visitor on both sides\n(engineer PR #459 with the UI's #442 and #451; the v0.13.8 rule refusing a drink that would pass 60 minutes is in).",
)
sub(
    "F64 potions and the Mystery gift (the UI, #442 and #451; the\nserver sends no potions yet, so the button stays empty), F80 door",
    "F80 door",
)
sub(
    "F81 bigger side areas (#440) and the\nv0.13.8 potion cap (#445).",
    "F81 bigger side areas (#440) and v0.13.9's swap of a\nMystery gift's spin for 10 golden fish when the spin bank is full (#461; until it lands such a spin is dropped, so\nS52's full bank case is skipped).",
)

# Debug hooks
sub(
    "the Studio playtests' `s_` reports; needs API access on, PR #265).",
    "the Studio playtests' `s_` reports; needs API access on, PR #265), `givePotion(player?, potionId?, count?)`\n     (into the bag, every potion when the id is nil), `potionLeft(player?, potionId, seconds)` (a potion's time\n     left, 0 ends it within a second; returns the time before) and `mystery(player?, kind?)` (a Mystery Visitor sits\n     down now with a gift of that kind, `\"potion\"`, `\"lure\"`, `\"fish\"` or `\"spin\"`; returns `\"kind id xN\"`; all\n     three engineer PR #459).",
)

# 3.1 rows
sub(
    "(ui-designer, F64, UI PR #442; the server half is not built):",
    "(ui-designer, F64, UI PR #442; the server half came with engineer PR #459):",
)
sub(
    "a gift's pop in the colour of what was inside. The potions and the visitor themselves wait for F64 and F63 |",
    "a gift's pop in the colour of what was inside. F64's potions and visitor are built (engineer PR #459, E19); F63's quest potions wait for F73 |",
)
after_row(
    "| `PotionLogic.spec` |",
    "| `Potions.spec` | Potions and the Mystery gift's rules (engineer, F64, PR #459, data-model 12b; QA edges): the four potions in bag order with their minutes and the gift's chances adding up to 100; time left counted from `lastTick`, never below 0 and never more for a `lastTick` ahead of now, junk timers not running; a drink takes one from the bag and adds its minutes, refused whole (bag, timer and `potionsUsed` untouched) when it would pass 60 minutes (a 10 minute potion at 55 minutes left is Full, at 50 it fits; a Swift fits at 55 exactly) or with none in the bag; ticks count down only played time; a rejoin's order by time left, ties by id; Tip +25%, Swift +4 speed (gone the second it ends), Lucky doubles the bait gold chance, Steady the next net level; settle pays the Tip share only over the time it covers, split at nightfall, and nothing while away; the save (v13) keeps known potions and buffs; every roll a real gift (a known potion or food, a count above 0), each row reachable, a roll of 1 the last row; a gift with no id pays nothing; the Config numbers | data-model 12b, 13 and 14 |",
)
sub(
    "versions 5 (Index rewards), 6 (Spin Wheel) and 7 (golden fish,",
    "versions 5 (Index rewards), 6 (Spin Wheel), 13 (the potion bag and timers, engineer PR #459) and 7 (golden fish,",
)

# S rows: S51 potions, S52 Mystery Visitor
after_row(
    "| S50 Solid sets and ladders",
    "| S51 Potions (F64; engineer PR #459, UI PRs #442 and #451) | Join with a fresh profile; redeem `playtest2` at the Codes Cat (two of each potion). Open the potion bag from the HUD's potion button. Drink a Tip Potion and read the HUD rate; drink a second; `D:Invoke(\"potionLeft\", nil, \"tip_potion\", 55 * 60)` and try a third; drink a Swift Potion and walk; a Lucky Potion, then `baitReady` a few times; a Steady Paw Potion, then catch a Rare. Leave for 5 minutes and rejoin. `D:Invoke(\"potionLeft\", nil, \"swift_potion\", 3)` and wait. Read `telemetry(10)` | The bag lists Tip, Lucky, Swift and Steady Paw with 2 each and what each does. A drink takes one from the bag, pops sparkles at your chest (E19), starts a timer on the HUD and raises the rate by a quarter for Tip; a second adds 10 minutes to the same timer. At 55 minutes left Use reads Full and the server toasts \"Tip Potion is full: up to 60 minutes at once\" with nothing taken. Swift adds 4 to walk and carry speed; Lucky doubles the gold chance of food set while it runs; Steady makes the circles one net level easier. The timers stand still while you are away and resume on the rejoin, least time left first. When one ends its timer and glow go and the speed or rate drops back within a second. `potion_used` logs the id and tier per drink | data-model 12b, F64 done when |\n"
    + "| S52 Mystery Visitor (F64; engineer PR #459, UI PR #451) | By day at a cafe with a table and income, `D:Invoke(\"mystery\", nil, \"potion\")`; a second client watches from inside. Walk to the gift's table and hold E from 15 studs, then from beside it. Repeat with `\"lure\"`, `\"fish\"` and `\"spin\"` (the spin once with `spins` at the bank cap). Then call one and leave it 10 minutes; one and leave the game; one and `Debug.setPhase(\"night\")`. Read `telemetry(10)` | A hooded visitor sits at your last table with a wrapped gift beside it (E19's puffs and twinkle). The Open prompt (hold 0.5 s) shows only to you, from 12 studs; the second client sees the visitor and the gift but gets no prompt. Opening shows the gift card with what was inside: 1 potion of an even pick, 2 Salmon, 10 golden fish or 1 spin, paid once into the bag, the foods, the fish or the spins. With the spin bank full the spin is dropped until v0.13.9 lands, then it pays 10 golden fish instead (skip that half till then). Unopened, the gift is gone after 10 minutes or when you leave, with no pop and nothing paid; nightfall sends the visitor home but the gift stays until opened or its 10 minutes are up. `mystery_gift` logs opened or missed, kind:id and the tier | data-model 12b, F64 done when |",
)

# E19 potion glows and the visitor's effects
after_row(
    "| E18 Water splashes",
    "| E19 Potions and the Mystery Visitor (VFX PR #346, now live with engineer PR #459) | During S51 and S52: drink each potion and watch its pop and glow, then a second kind; let one run out; a second player drinks one beside you; Low performance once; Reduce Motion once. Watch the visitor arrive and leave, the gift appear, and open one gift of each kind; let one run out | A drink pops 10 sparkles in the potion's colour at your chest and a 3 stud ring at your feet, seen only by you. The newest potion glows: Tip gold glints rising, Lucky green and gold twinkles, Swift light blue wisps at the feet while you move, Steady mint sparkles on both hands; a glow goes when its potion ends. You see the other player's glow and they see yours (the 6 nearest on a PC, 3 on a phone); Low performance shows none but keeps the HUD timer. The visitor arrives and leaves in a puff of purple smoke; the gift sparkles as it appears and a faint twinkle stays over your own gift only. Opening pops confetti and a ring in the colour of what was inside from the first frame; a gift that runs out leaves with no pop. Reduce Motion drops the rings only |",
)

# 4.4 abuse rows
anchor = "| Rich tip none (manual) |"
sub(
    anchor,
    "| Use potion (manual; engineer PR #459) | `UsePotion(nil)`, `UsePotion(5)`, `UsePotion({})`, `UsePotion(\"nope\")`, `UsePotion(\"tip_potion\")` with none in the bag, then 30 times in one second with two in the bag, then at 55 minutes left | Junk and unknown ids are ignored and a potion you do not hold does nothing; the burst drinks at most the two you hold (the rest dropped by the rate limit or refused \"None\"), never below 0 in the bag; at 55 minutes left the \"full\" toast and nothing taken |\n"
    + "| Mystery gift (manual, two clients; engineer PR #459) | With a gift waiting on A's plot: B fires `OpenMysteryGift()` from beside it; A fires it from 30 studs; A fires it twice in one frame from beside it; A fires it after the gift's 10 minutes; A fires it with no gift | B gets nothing and A's gift stays; from 30 studs A gets \"Walk closer to open the gift\"; the double fire pays once and sends one `MysteryGiftResult`; after the time is up and with no gift nothing happens |\n"
    + anchor,
)

# Section 5 checklist
anchor = "- [ ] F31 and F44:"
sub(
    anchor,
    "- [ ] F64 potions and the Mystery Visitor: a drink runs its timer and glow, Full at 60 minutes, timers pause while away (S51); a visitor's gift pays only when its owner opens it, gone after 10 minutes or on leaving (S52)\n"
    + anchor,
)

open(path, "w", encoding="utf-8").write(text)
print("plan 0400 applied")
