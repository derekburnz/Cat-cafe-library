#!/usr/bin/env python3
"""QA: F81 for the Sewer (#497) and Neighbourhood (#508); F84 and F85 hometown and Cat Cannon (hometown-cannon.md,
Derek's yes 14:05) and F86 keep up (data-model v0.13.16) rows, not built yet."""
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


# Front matter: F81 is in for every side area
sub(
    "The Sewer v3.2 set (#491) is an asset only\nuntil the engineer switches it in.",
    "F81 for the Sewer, 180 x 180 (engineer PR #497, set #491), and the Neighbourhood, 280 x 280 (engineer PR #508,\n"
    "set #505), so every side area is at its v3.2 size.",
)
sub(
    "waits for the models) and F81 for the Neighbourhood and the Sewer, which keep their v3.1 boxes and spots.",
    "waits for the models); F84 the hometown and the Cat Cannon and F85 the long areas (hometown-cannon.md, Derek's yes\n"
    "2026-10-28 14:05; S58 and S59); F86 older Legendaries and Mythicals keeping up (data-model v0.13.16; S60). When F84\n"
    "lands the gate rows change (S2, S44, S55, the F76, F77 and F81 lines) and area Travel goes; until then they stand.",
)

# 3.1 F81 row
sub(
    "Studio only: the walks, the climb, the perched stray that stays put after a miss and the wall caps (S55). The Neighbourhood and the Sewer are still v3.1 |",
    "Since engineer PR #497 the Sewer 180 x 180 centred at x 185 with 20 near and 32 deep spots by region (past the cross wall's arch is deep) and four traps built into its set, the two grates and two drain pipes, two of them deep; since engineer PR #508 the Neighbourhood 280 x 280 centred at z 266 with 28 near and 44 deep spots and its two sheds and two gutters (7 up on house corners), one of each deep. Studio only: the walks, the climb, the perched stray that stays put after a miss and the wall caps (S55) |",
)

# S55
sub(
    "| S55 Bigger Park and Woods (F81; engineer PRs #467, #474, #475 and #478, wall caps #469, Model-Agent sets #460 and #470) | At Tier 4 (`Debug.setTier(player, 4)`) by day: walk from the Park gate to its far wall along the path and time it; the same in the Woods to the Great Oak. `Debug.counts(\"park\")` and `Debug.counts(\"woods\")` after a sunrise,",
    "| S55 Bigger side areas (F81; engineer PRs #467, #474, #475, #478, #497 and #508, wall caps #469, Model-Agent sets #460, #470, #491 and #505) | At Tier 5 (`Debug.setTier(player, 5)`) by day: walk from the Park gate to its far wall along the path and time it; the same in the Woods to the Great Oak, in the Neighbourhood to the allotments and in the Sewer past the cross wall's arch. `Debug.counts(\"park\")`, `(\"woods\")`, `(\"neighbourhood\")` and `(\"sewer\")` after a sunrise,",
)
sub(
    "| The Park takes about 10 s and the Woods about 19 s on foot from the gate, each path winding, never a straight run to the far wall; every gate stays where it was.",
    "| The Park takes about 10 s, the Woods about 19 s, the Neighbourhood about 23 s and the Sewer about 15 s on foot from the gate, each path winding, never a straight run to the far wall; every gate stays where it was. A Neighbourhood gutter stuck cat sits 7 up on its house corner and a Sewer one in its grate or drain pipe, each reachable for the Rescue prompt.",
)
sub(
    "- [ ] F81 The Park and the Woods are bigger with winding paths;",
    "- [ ] F81 Every side area is bigger with winding paths (Park, Woods, Neighbourhood, Sewer);",
)

# 3.1 feature rows for F84 to F86
after_row(
    "| F83 (v0.13.15) |",
    "| F84 (hometown-cannon.md; not built) | `Layout.spec`, `Config.spec`, a cannon spec (engineer) | When built: the four wild areas at WildAreaDistance 2000 with their sets turned as now, the town gates closed, `Layout.cannons`, `camps` and `landingPads`; `LaunchCannon(cannonId, destination)`'s checks in order (range 10, destination open for the tier, `AreasOpen`, not the dusk warning, not carrying, no catch or rescue lock, not launching or tackled, off CannonCooldownSeconds 3), 1 a second; seventeen landing spots a pad, then the nearest free point beside it; the camp rect for check-in, the safe zone and the tackle edge at the fence line; the sweep skipping `Launching` and `CloudHopAt`; a drop within 2 studs of a camp moved 3 studs past its fence. QA: hometown-cannon.md section 8 checks 1 to 10 (S58) and the Cannon launch abuse row |\n"
    "| F85 (hometown-cannon.md 6b; not built) | `Layout.spec`, `Waves.spec` | When built: each set a long rectangle with the camp across its town end (Park 120 x 340, Neighbourhood 180 x 460, Woods 160 x 520, Sewer 120 x 600); three quarters of the traps in the far half and none within 100 studs of the camp; spawn points at least the v3.2 counts with about 60% deep; waves placed by the same rules. QA: check 11 (S59) |\n"
    "| F86 (v0.13.16; not built) | `CatStats.spec`, `Economy.spec`, `EquipBest.spec` | When built: `CatStats.areaMultiplier(def, tier)` gives a Legendary or Mythical from an older area the `incomeMultiplier` of the area one step behind the owner's newest (KeepUpStepsBehind 1), never less than its own, and every other rarity its own; `rating(cat, def, tier)` with the owner's tier at every caller. QA: at charm 50, level 1, base coat, an older Legendary rates 25, 37.5, 56.25 and 87.5 and an older Mythical 75, 112.5, 168.75 and 262.5 at Tiers 2 to 5, a newest-area Legendary 37.5, 56.25, 87.5 and 125; an Epic never changes with the tier; a rank up lifts the rate at once; Equip Best puts an older Mythical ahead of a newest-area Legendary; offline gain and the Collector's values follow the same rate (S60) |",
)

# S58 to S60
after_row(
    "| S57 Harder catching",
    "| S58 Hometown and Cat Cannon (F84; hometown-cannon.md section 8 checks 1 to 10; not built, skipped until the engineer's PR) | Two clients A and B and, for check 2, twenty test clients. Join with a new profile and look from the spawn; walk to every station and both side arches. At Tier 1 hop in the cannon; `Debug.setTier(player, 2)` and again; Tier 5 and launch to each area, timing Launch to control. Twenty launch to the Park together. With `Debug.clock()` under 15 s of day try to launch; at night open the picker. In the Park catch a cat and try Home, Alley, the Cannon button and the camp cannon, then walk into the camp. In the camp, A tackles B, then B steps one stud past the fence and A tackles again; watch a stray chased toward the camp. Stay in an area into night, once carrying. Reset in the Woods, once carrying. From the Park camp launch to Town Square 2 s before night. A carries a cat just outside the camp opening and B tackles A | Check 1: the cannon fills the view ahead of the spawn and nothing blocks a station or an arch. Check 2: 3.0 s from Launch to control every time, the boom, the arc and the clouds with the area's name, landing on that area's pad; the twenty land apart, seventeen on the pad and three beside it, nobody inside anybody. Check 3: Tier 1 sees no cards and \"Rank up to Tier 2 to fly.\", Tier 2 only the Park. Check 4: no launch into an area in the last 15 s, and at night every card shows the moon and the sunrise countdown. Check 5: Home, Alley and every cannon refuse \"Bring your cat to the camp first\" while carrying; walking into the camp checks the cat in with the basket puff and the toast, and it rests in the cat room. Check 6: no tackle lands anywhere inside the camp, one lands one step past the fence, and no stray crosses into the camp. Check 7: at night start everyone in an area is clouded home, a carried cat checked in. Check 8: the reset comes back on the Woods pad, the carried cat dropped where the character died. Check 9: the late flight lands in town once, unanchored, and the sweep never moves that player again. Check 10: the tackled carrier's cat drops on the wild side and B picks it up at once. `cannon_launch` and `camp_checkin` lines in `telemetry(20)` | hometown-cannon.md 3 to 5 and 8, F84 done when |\n"
    "| S59 Long areas (F85; hometown-cannon.md 6b and check 11; not built, skipped until each set lands) | At Tier 5 by day, in each area walk the main path from the camp to the far end and back carrying a cat, timing both; try to run straight at the far end from the camp; count the traps in each half with `Debug.counts(<area>)`; stand at the camp and watch a second client carry a cat home | On foot about 21, 29, 33 and 38 s and carrying about 27, 36, 41 and 47 s for the Park, Neighbourhood, Woods and Sewer; no straight line to the far end; at least three quarters of the traps in the far half and none within 100 studs of the camp; the carrier is in view across the low blockers for most of the way, with a few tall pieces to slip behind | hometown-cannon.md 6b and 8, F85 done when |\n"
    "| S60 Older rare cats keep up (F86; data-model 4b, 11 and 17, v0.13.16; not built) | At Tier 2 give an Alleyway Legendary and Mythical and a Park Legendary and Epic (`D:Invoke(\"giveCat\", ...)`), hover each card and read `Debug.snapshot`; `Debug.setTier(player, 3)`, then 4 and 5, reading them again each time without rejoining; press Equip Best at Tier 5; leave for ten minutes and rejoin | Each card's income line shows the kept-up rate with a \"Keeps up\" tag on the older Legendary and Mythical only; at charm 50, level 1, base coat the older Legendary rates 25, 37.5, 56.25 and 87.5 and the older Mythical 75, 112.5, 168.75 and 262.5 at Tiers 2 to 5, rising the moment the tier does; the Park Epic never changes; Equip Best puts the older Mythical ahead of the newest-area Legendary; the offline gain uses the kept-up rate | F86 done when |",
)

# 4.4 abuse row
after_row(
    "| Travel (v0.4, key `,`;",
    "| Cannon launch (manual; F84, not built) | Beside the town cannon, 1.1 s apart: `LaunchCannon` with nil, 5, `{}`, `\"moon\"`, `(\"town\", \"town\")`, `(\"town\", \"sewer\")` at Tier 2, `(\"park\", \"park\")` from the Park camp; then `(\"town\", \"park\")` from 30 studs, while carrying, during a catch, mid-flight, within CannonCooldownSeconds of landing, in the dusk warning and at night; two valid launches in one frame; `Travel(\"park\")` | Junk is dropped with nothing said or a toast reason; a locked, own-area, closed or too-far launch is refused with its reason and nothing moves; carrying refuses \"Bring your cat to the camp first\"; mid-flight and cooldown launches are refused; the two in one frame make one flight (1 a second); area Travel is gone and refused |",
)

# Section 5 checklist
sub(
    "- [ ] F83 Rarer cats have narrower timing bands",
    "- [ ] F84 (when built) The cannon flies you to any area your tier opens in 3 s; a cat is checked in by walking it into the camp; nothing teleports you while carrying; night clouds everyone home (S58)\n"
    "- [ ] F85 (when built) Each area is a long run home from its far end, in view of hunters (S59)\n"
    "- [ ] F86 (when built) Older Legendaries and Mythicals keep earning close to the newest area's (S60)\n"
    "- [ ] F83 Rarer cats have narrower timing bands",
)

# Section 6 note
sub(
    "strays are mostly Commons and Rares. A net at 0.15 of its windows takes it to 25 to 30 minutes and fails the check.",
    "strays are mostly Commons and Rares. A net at 0.15 of its windows takes it to 25 to 30 minutes and fails the check.\n"
    "F86 (v0.13.16) cannot move Tier 2: until Tier 2 the Alleyway is the newest area, so no cat is older. The design's\n"
    "model puts Tier 5 at 2 h 14 with it (2 h 21 before); QA checks F86 through the rates it pays (S60 and the F86\n"
    "spec rows) rather than a two hour run, and F85's longer carries cost time on Tier 3 and up, never coins.",
)

open(path, "w", encoding="utf-8").write(text)
print("plan 1420 applied")
