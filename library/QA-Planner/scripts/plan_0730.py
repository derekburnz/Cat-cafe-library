#!/usr/bin/env python3
"""QA: F63 the Cat Collector (engineer PR #499, UI PR #501)."""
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
    "invisible caps on every area wall up to 30 studs (#469). The Sewer v3.2 set (#491) is an asset only until the\nengineer switches it in.",
    "invisible caps on every area wall up to 30 studs (#469); F63 the Cat Collector on both sides (engineer PR #499, UI\n"
    "PR #501; a placeholder `CatCafe_NPC_Collector` until the model lands). The Sewer v3.2 set (#491) is an asset only\n"
    "until the engineer switches it in.",
)

# 3.1 spec rows
after_row(
    "| `CodeEntry.spec` |",
    "| `Collector.spec` | The Cat Collector's rules (engineer, F63, PR #499): `Catalog.collectorOffers` the design's nine rows, lowest value first, with the crate rows at 6 and 11 (v0.13.11); a cat valued by rarity (1, 3, 8, 20 and 50), three times for gold, times a roll laid over 0.8 to 1.5; the best row the value reaches, else the first; a Common 5 fish, a Rare 3 Tuna and a spin or 15 fish, an Epic a crate or the crate and 20 fish, and the done-when's gold Epic a crate and 20 fish, two crates or a golden crate; `pickCat` only a resting, unlocked area cat, a catId evenly, then its lowest rated cat (the lowest uid on a tie); `prize` the cat's own area's crate and golden crate, every one a real crate. QA: the better rows come up as often as section 12b says (an Epic's 20 fish about one roll in six, a gold Rare's 40% of the time, a Mythical's 50 fish 15 rolls in 35, a Legendary's two crates 10 in 14); a better roll or the gold cat of the same kind never gets less, for every area cat; 500 seeded cafes of working, locked, gold, unknown and resting cats only ever give a resting, unlocked area cat, the lowest rated of its kind, and nil when none is askable; by the build's clock a cafe sees him about once every 25 minutes of play (one check every 120 s at 12% in the 285 s of each 390 s loop he may come, then his 180 s stay). Section 12b's \"about every 35 minutes\" dates from before the short night | data-model 12b, F63 |\n"
    "| `CollectorLogic.spec` | The Collector's card (ui-designer, F63, UI PR #501): the prize shows the wanted cat's own area crates, keeps foods and spins and drops empty parts, and shows no crate without the cat's area and nothing without an offer; Trade asks twice from Rare up and for any gold cat, as Sell does; the card opens within CollectorRangeStuds and closes a stud past it; the cat line reads its rarity with Gold in front of a gold cat; his time counts down to 0:00 | data-model 12b, ui-contract |",
)
sub(
    "QA: a save from any version 3 to 13 locks the same cats and an unlock survives the next load;",
    "QA: a save from any version 3 to 13 locks the same cats and an unlock survives the next load; version 15 (F63, engineer PR #499): `stats.collectorTrades` starts at 0;",
)

# 3.1 feature row
after_row(
    "| F62 |",
    "| F63 (v0.8) | `Collector.spec` (engineer PR #499; QA edges), `CollectorLogic.spec` (UI PR #501), `ProfileSchema.spec` | Who he asks for, the value, the offer and what a trade pays, as in the spec rows above. Studio only: when he comes, his card, Trade and No thanks, and every way a visit ends (S56, section 4.4) |",
)

# S56
after_row(
    "| S55 Bigger Park and Woods",
    "| S56 Cat Collector (F63; engineer PR #499, UI PR #501) | By day (`Debug.setPhase(\"day\")`) at a cafe with a table, give a second cat and an Epic (`D:Invoke(\"giveCat\", nil, \"ragdoll\")`, resting) and run `D:Invoke(\"collector\", nil, <its uid>, 0)`. Look at the counter from the street and from inside, then walk within 12 studs. Press No thanks. Call him again with roll 1 and press Trade (and the second ask); open the cat room and the Index's Park page. Call him again for another cat and, while he waits, lock it; again and put it to work; again and sell it; again and let night fall (`Debug.setPhase(\"night\")`); again and leave the game. On a fresh profile rest its starter Tabby in the cat room (its only cat), call him for it and press Trade. Read `telemetry(20)`. Then play a normal day at home with three cats and a table for half an hour | His toast \"The Cat Collector is at your cafe! He wants your Sleepy Cat.\", the plot's `CollectorUntil` (now + 180) and `CollectorCatId`, his placeholder at the counter's spot with a tag \"Cat Collector\" and his time left in outlined text, no box, for everyone on the street. Within 12 studs his card: the cat he wants, an arrow, his offer as pictures (roll 0: one Park crate; roll 1: a Park crate and 20 fish), \"Your Index keeps this cat\", No thanks and Trade. No thanks: he leaves, nothing lost. Trade asks twice (Rare and up, or gold), then the cat leaves the cat room, the Index still shows it, the crate and fish land in the wallet and crate list, \"Traded Sleepy Cat to the Cat Collector for ...\", and `stats.collectorTrades` goes up by one. Locking, a job, a sale, nightfall or leaving each ends the visit within a second with nothing lost. A one-cat cafe's Trade is refused \"You cannot trade your last cat.\" and he waits on; a normal one-cat cafe never gets a visit. `collector_visit` lines for arrived, declined, traded, withdrawn and timeout. In normal play he comes about once every 25 minutes, never at night or in the last 15 s before it, and nothing about him is sold, sped up or called with Robux | F63 done when, data-model 12b |",
)

# 4.4 abuse row
after_row(
    "| Cat lock (key `]`",
    "| Collector answer (manual; F63, engineer PR #499) | With a visit live at A's cafe (`D:Invoke(\"collector\", A)`), 1.1 s apart: `AnswerCollector(\"yes\")`, `(1)`, `(nil)`, `({})`; then `AnswerCollector(true)` from 30 studs; B fires `AnswerCollector(true)` from beside him; A fires `AnswerCollector(true)` twice in one frame; then with no visit `AnswerCollector(true)` and `(false)`; then a visit that has timed out | The junk is dropped with nothing said; from 30 studs \"Walk over to the Cat Collector to answer him\" and he waits; B's call does nothing (he is A's); the two in one frame make one trade (1 a second, and the visit is taken before the cat goes); with no visit or after the timeout nothing happens and no cat goes |",
)

# Section 5 checklist
sub(
    "- [ ] F62 Gold, Legendary and Mythical cats arrive locked; a locked cat cannot be sold; the lock stays as you set it after a rejoin\n",
    "- [ ] F62 Gold, Legendary and Mythical cats arrive locked; a locked cat cannot be sold; the lock stays as you set it after a rejoin\n"
    "- [ ] F63 The Cat Collector comes by day now and then, asks for a resting, unlocked cat and shows his offer first; Trade gives the prize and the Index keeps the cat; No thanks loses nothing; never your last cat\n",
)

open(path, "w", encoding="utf-8").write(text)
print("plan 0730 applied")
