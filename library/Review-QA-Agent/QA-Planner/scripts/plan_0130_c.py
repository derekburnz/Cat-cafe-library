#!/usr/bin/env python3
"""QA catch-up part C: the 01:30 to 01:45 merges (#415, #418, #420, #426, #427, #428, #430)."""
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


def row(prefix, new):
    global text
    pattern = re.compile("^" + re.escape(prefix) + ".*$", re.M)
    found = pattern.findall(text)
    if len(found) != 1:
        raise SystemExit(f"expected one row, found {len(found)}: {prefix!r}")
    text = pattern.sub(lambda _: new, text, count=1)


# Bait prices are on main now (#415)
sub(
    "the intro's 5 s Skip bar and ten-shot cut (design PR #409) and the v0.13.1 bait prices (engineer\nPR #415).",
    "and the intro's 5 s Skip bar and ten-shot cut (design PR #409). Since 01:45 the v0.13.1 bait prices (engineer PR\n#415), waves of 6, 5, 5, 4 and 4 strays (#426 and #428), rich tips paid only when claimed and food from anywhere\n(#428 and #420) and only Mythical strays making a sound (#430) are on `main` too.",
)
sub("the F62\nserver lock, and the intro's", "the F62\nserver lock and the intro's")
sub(
    "With the bowl (S7) and Kibble (`$25`, `$30` once engineer PR #415 brings the v0.13.1 prices, or `Debug.giveLure(nil, \"kibble\", 2)`), press \"Add food\" and use Kibble from 15 studs, then beside the bowl.",
    "With the bowl (S7) and Kibble (`$30` since engineer PR #415, or `Debug.giveLure(nil, \"kibble\", 2)`), put Kibble in from the F menu inside the cafe, 40 studs from the bowl, then on a second profile press \"Add food\" beside the bowl.",
)
sub(
    "| From 15 studs: \"Walk to your bait bowl first.\", food kept. Up close: Kibble drops by 1 at once,",
    "| From anywhere (Derek 2026-10-28: engineer PR #428, UI PR #420): Use never greys out away from the bowl and the empty bowl hint does not say to walk there. Kibble drops by 1 at once,",
)
sub(
    "then Kibble at `$25` (`$30` after engineer PR #415) and put it in.",
    "then Kibble at `$30` and put it in from the F menu.",
)
sub(
    "5. Buy Table 1 at `$100` (rate x1.10), then the Bait bowl at `$400`, then Kibble at `$30` and put it in from the F menu.",
    "5. Buy Table 1 at `$100` (rate x1.10), then the Bait bowl at `$400`, then Kibble at `$30` (v0.13.1) and put it in from the F menu.",
)
sub(
    "- [ ] F28 Bait: Kibble in, 10:00 countdown,",
    "- [ ] F28 Bait: Kibble in from anywhere with F, 10:00 countdown,",
)
row(
    "| Bait far (manual) |",
    "| Bait from afar (manual; engineer PR #428) | `UseLure(\"kibble\")` 30 studs from the bowl, then from another player's plot | Accepted since 2026-10-28 (food goes in from anywhere): one Kibble into your own bowl only, never another player's; the other refusals (no bowl, full, none held) still hold |",
)

# Check-in path and range (#415)
sub(
    "| Within 8 studs: Cat found popup,",
    "| Within CheckInRangeStuds 10 of either door, or running straight past one (the server checks the carrier's path ten times a second since engineer PR #415): Cat found popup,",
)

# Respawn (#415)
sub(
    "| S5 Check in | `character_navigation` to own plot `Door`; (v0.4) next time to the back door |",
    "| S5 Check in | `character_navigation` to own plot `Door`; (v0.4) next time to the back door; once run straight past the door without stopping. Then Reset (Esc > Reset Character) once empty-handed and once carrying a cat |",
)
sub(
    "(v0.4) The back door checks in too | F07, F35 |",
    "(v0.4) The back door checks in too. A Reset lands you just inside your own back door with the cafe streamed in and no full reload; a Reset while carrying lands you at the Town Square spawn, still carrying (review S85) | F07, F35 |",
)

# Roofs stay solid (#415)
sub(
    "Inside any cafe its roof fades out over about 0.3 s on your screen only (the player outside still sees it) and the camera does not zoom in front of it; it fades back when you leave.",
    "Since engineer PR #415 (Derek 01:22) a cafe's roof stays on when you walk in, the camera does not zoom in front of it and you can still see the room; a roof that fades is a fail (only the intro fades your own roof, for its one shot).",
)
sub("inside, the roof fades (S23).", "inside, the roof stays on (S23).")
sub("(pastel shells, awnings, the roof lifts when you walk in)", "(pastel shells, awnings, a roof that stays on when you walk in)")

# Rich tips (#428)
sub(
    "Claiming within 12 studs adds the amount once (farther: \"Walk closer to collect the tip\"); leaving it unclaimed adds it at expiry; never both. Leaving before expiry still pays it (save-on-leave), and the next player on that plot sees no tip | F31 |",
    "Claiming within 12 studs adds the amount once (farther: \"Walk closer to collect the tip\"), with `RichTipOutcome` \"claimed\" and the payout sound; since engineer PR #428 (Derek 01:32: \"if you miss it you miss it\") an unclaimed tip is gone at expiry with `RichTipOutcome` \"missed\" and no coins, and so is one still waiting at nightfall or when the owner leaves. No rich customer comes in the dusk warning or at night, and no tip's expiry runs past dusk. The next player on that plot sees no tip | F31 |",
)
row("| Rich tip double (manual) |", "| Rich tip double (manual) | `ClaimRichTip()` twice in one frame; `ClaimRichTip()` exactly at expiry | Paid once in total; at expiry either the claim lands and pays or the tip is already missed and pays nothing |")
row("| Rich tip owner (manual, two clients) |", "| Rich tip owner (manual, two clients) | A has a tip and leaves; B takes A's plot before the expiry | A is not paid (missed on leave, engineer PR #428); B gets no tip and cannot claim A's |")
sub(
    "a rich tip pays 45 s of the day rate whether claimed or not",
    "a rich tip pays 45 s of the day rate only when you collect it, and never comes at night",
)

# Waves of 6, 5, 5, 4 and 4 (#426, #428)
sub("WaveSize 10 fits every area's spawn points;", "waves of 6, 5, 5, 4 and 4 strays (v0.13.5, `Catalog.spec`) fit every area's spawn points;")
sub(
    "At sunrise every area holds exactly 10 strays, scattered rather than clumped",
    "At sunrise every area holds exactly its wave (since #426 and #428: 6 in the Alleyway, 5 in the Park and the Neighbourhood, 4 in the Woods and the Sewer), scattered rather than clumped",
)
sub("ten strays in each open area at every sunrise;", "a wave in each open area at every sunrise (6, 5, 5, 4 and 4 strays);")
sub("6. By day the Alleyway holds the sunrise wave: ten strays and a stuck cat", "6. By day the Alleyway holds the sunrise wave: six strays and a stuck cat")

# A11: only Mythical strays make a sound (#430)
sub(
    "`Debug.spawnStray(\"sphynx\")` (DJ Cat, Epic) and `Debug.spawnStray(\"tabby\", \"alley\", true)` (gold) and stand within 40 studs of each, then catch the gold one |",
    "`Debug.spawnStray(\"sphynx\")` (DJ Cat, Epic), `Debug.spawnStray(\"tabby\", \"alley\", true)` (gold) and `Debug.spawnStray(\"midnight\")` (Wizard Cat, Mythical); walk up to each from 60 studs, back out to 40 and in again, then out past 50 and in again; catch the gold one |",
)
sub(
    "`shimmerRare` twinkles near the DJ Cat and the gold Tabby (no Common or Rare twinkles),",
    "since Sound-Agent PR #430 (Derek 01:34 and 01:41) only the Mythical makes a sound: `rareNear` once as you come within 30 studs, nothing on the way back from 40, and once more only after you have walked past 45 (`AudioLogic.spec`); the DJ Cat, the gold Tabby and every Common, Rare, Epic and Legendary stray stay silent (no `shimmerRare` loop anywhere),",
)

# FoodOdds row: the rich line (#418); the stuck mark spec (#427)
sub(
    "F78 (UI PR #399): the per-cat split leaves spare cats (`area = \"spare\"`) out, also with a catalog that lists no areas | data-model 8, 3d v0.13 |",
    "F78 (UI PR #399): the per-cat split leaves spare cats (`area = \"spare\"`) out, also with a catalog that lists no areas; `FoodOdds.rich` (UI PR #418): each rarity's name and share in its own colour, in order, every food's five rarities adding up to 100 like the plain line, and \"not set\" rather than nothing | data-model 8, 3d v0.13 |",
)
anchor = "| `EffectsWheelAxle.spec` |"
sub(
    anchor,
    "| `EffectsStuckMark.spec` | The red \"!\" over a stuck cat (vfx-animator, VFX PR #427, Derek 01:01; QA moved it): it shows from across an area while nobody is rescuing the cat, hides while someone is and once you are close enough for the Rescue card (10 studs, coming back only a stud farther out, review N230), and stays few (the nearest 6 within 160 studs) | effects list |\n"
    + anchor,
)

# S43 and S13: the food card's odds row (#418)
sub(
    "| Every food wears a badge and border in its grade's rarity colour wherever it shows",
    "| Since UI PR #418 the bait bowl's and the dealer's food cards show the odds as one short bold row, \"Common 40%   Rare 45%   ...\", each part in its rarity's ink, with Details opening the gold chance (with the Index's gold luck), the charm star odds and the per-cat split; the crate odds card colours each rarity's line. Every food wears a badge and border in its grade's rarity colour wherever it shows",
)

# E rows: the stuck mark
anchor = "| E8 Console | The whole section |"
sub(
    anchor,
    "| E14 Stuck mark (VFX PR #427) | At sunrise in the Alleyway, stand at the far end from the traps; walk to a trap with a stuck cat, stop at about 10 studs, step in and out over the edge; start its rescue with a second client watching; rescue it. Then `Debug.setPhase(\"night\")` with a stuck cat left. On the phone emulator once | A red \"!\" with a cream outline pops up out of every trap holding a stuck cat and bobs (still bobbing with Reduce Motion on), drawn over the bin's rim and the props, readable from the far end; at most the nearest 6 within 160 studs show. It goes once you are within 10 studs, where the Rescue card takes over, and standing on that edge never flickers it; it hides for everyone while someone rescues that cat, and goes when the cat is rescued or the trap empties at nightfall |\n"
    + anchor,
)

open(path, "w", encoding="utf-8").write(text)
print("part C applied")
