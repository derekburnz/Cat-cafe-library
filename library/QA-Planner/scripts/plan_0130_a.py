#!/usr/bin/env python3
"""QA catch-up for the 00:00 to 01:30 merges, part A: section 3.1 of docs/playtests/test-plan.md."""
import sys

path = sys.argv[1]
text = open(path, encoding="utf-8").read()


def sub(old, new):
    global text
    count = text.count(old)
    if count != 1:
        raise SystemExit(f"expected one match, found {count}: {old[:80]!r}")
    text = text.replace(old, new)


# CatStats: F75 cat levels
sub(
    "| `CatStats.spec` | Charm roll and stars, level and XP, rating, sort order, view, migration of v1 cats, rescued flag | data-model 4, 4b |",
    "| `CatStats.spec` | Charm roll and stars, level and XP, rating, sort order, view, migration of v1 cats, rescued flag; F75 cat levels (engineer PR #390): XP to the next level CatXpBase 120 x n up to CatMaxLevel 50, kept in fractions so a resting cat's quarter a second adds up; each level +2% (CatLevelBonus 0.02, 1.98x at 50), so a perfect level 50 Tabby rates 2.376, a Ninja Cat 59.4 and a gold Wizard Cat 267.3; settle gives every owned cat XP, 1.5 a second in its favorite role, 1 in another and 0.25 resting, the same for every rarity and by night, an unknown spot counting as resting, and a long settle counts every level gained in `stats.catLevelUps`; `remapLevel` moves an old 10-level cat to 1 + ceil(2.5 x (L - 1)) (level 10 to 24) without lowering its rating; migrate keeps charm, remaps old levels, defaults missing fields and clamps nonsense | data-model 4, 4b v0.12 |",
)

# Config: F55
sub(
    "| `Config.spec` | Every constant in data-model section 17 by name and value, no undocumented constant, internal ordering | data-model 17 |",
    "| `Config.spec` | Every constant in data-model section 17 by name and value, no undocumented constant, internal ordering; F55 (engineer PR #392): the Catch Rush (CatchRushWalkSpeed 24) outruns a walking player (NormalWalkSpeed 20) and the getaway push (CatchBurstStuds 8) stays inside its own radius (CatchBurstRadiusStuds 10) | data-model 17 |",
)

# AudioLogic: the zone chip went in UI PR #408
sub(
    "QA: the chime agrees with the zone chip on every Catalog area",
    "QA: the chime agrees with the zone names `Wayfinding` reads (the zone chip itself went in UI PR #408) on every Catalog area",
)

# Wayfinding: #396 and #408
sub(
    "| `Wayfinding.spec` | Location markers and the Safe zone chip (ui-designer, PR #183; QA edges): a marker is gone within NEAR 30 studs, full from FAR 60, fades in between and never gets less visible walking away, NaN hidden; nil and `\"Cafe\"` are safe, an area is not; every Catalog area's zone box name (`\"Alley\"`, as WorldBuilder names it) maps back to its area id and is never safe | ui-contract, location markers |",
    "| `Wayfinding.spec` | Location markers, the zones and the signpost (ui-designer, PRs #183, #396 and #408; QA edges): a marker is gone within NEAR 30 studs, full from FAR 60, fades in between and never gets less visible walking away, NaN hidden; a locked area's marker shows only by its gate, full within LOCKED_NEAR 35 and gone from LOCKED_FAR 50, NaN hidden; markers draw full size to SCALE_NEAR 60 and shrink to SCALE_MIN 0.55 at SCALE_FAR 300 (about the map's width), never growing as the player walks away; nil and `\"Cafe\"` are safe, an area is not; every Catalog area's zone box name (`\"Alley\"`, as WorldBuilder names it) maps back to its area id and is never safe; `pickBox` takes the biggest zone box and, between two the same size, the one on the player's side (west with no cafe), nothing with no boxes; the signpost's arms (F77): `armArea` reads the `Area` attribute, else the end of the part's name after \"Arm\", and `armLock` reads \"🔒 Tier N\" above the player's tier and nothing once the area is open. QA: a locked marker never brightens and no marker grows walking away, a locked one full right at its gate and every size between SCALE_MIN and 1, the infinities included; boxes within 1% of the biggest count as the same size and one 1.1% smaller does not (it catches a same-size share of 1, which the engineer's cases miss) | ui-contract, location markers; town-layout-v3.md 7d |",
)

# FoodOdds and IndexRewards: F78 spare cats
sub(
    "the gold chance and the five charm star odds match `Config` | data-model 8 |",
    "the gold chance and the five charm star odds match `Config`; F78 (UI PR #399): the per-cat split leaves spare cats (`area = \"spare\"`) out, also with a catalog that lists no areas | data-model 8, 3d v0.13 |",
)
sub(
    "the bar's cats to go matching \"Find n more\" | data-model 11b, ui-contract |",
    "the bar's cats to go matching \"Find n more\"; F78 (UI PRs #399 and #400): spare cats stay off All Cats and every area page, count on a Spare page of their own, and the Index's whole count (\"12 / 50\") leaves them out, owned ones too | data-model 11b, 3d v0.13, ui-contract |",
)

# ProfileSchema: version 12
sub(
    "versions 5 (Index rewards), 6 (Spin Wheel) and 7 (golden fish, crates, crate luck and Market perks, engineer PR #295).",
    "versions 5 (Index rewards), 6 (Spin Wheel) and 7 (golden fish, crates, crate luck and Market perks, engineer PR #295); version 12 (F75, engineer PR #390): an older save's levels move onto the 50-level curve with xp 0 and never a lower rating, a version 12 save keeps its level and fractional xp and loads the same twice, and `stats.catLevelUps` starts at 0 on an older save and keeps a saved count.",
)

# New effects rows after EffectsTackle
effects_rows = """
| `EffectsCodes.spec` | The Codes Cat's circle glow (vfx-animator, F65, VFX PR #405 and its follow-up for asset PR #406's bigger ticket, Derek 00:47 \"too bright and can't see what symbol its showing\"; QA moved it): a faint ring round the inside of the rim with the middle clear, so the ticket reads; faint, a little brighter while you stand in it | effects list, F65 |
| `EffectsLevels.spec` | A cat levelling up (vfx-animator, F75, VFX PR #373; QA moved it): only a real rise in `Level` sparkles, never the first value a client sees; the sparkle stays small in every budget and smaller than a golden fish pickup | effects list, data-model 4b and 13 v0.12 |
| `EffectsPotions.spec` | Potion glows and the Mystery Visitor (vfx-animator, F64, VFX PR #346; QA moved it): every potion kind glows on a body part that exists with a modest steady emitter; the glows stay inside the budget with none in Low performance; the drinker shows their newest running potion, nothing for none or an unknown kind; the drink pop only when one of your own buffs runs longer; a gift's pop in the colour of what was inside. The potions and the visitor themselves wait for F64 and F63 | effects list, data-model 12b and 13 |
| `EffectsSignatureAreas.spec` | The area-themed cats' signature effects (vfx-animator, F78, VFX PR #397; QA moved it): Jazz Cat's music notes, Balloon Cat's shining balloons and Gnome Cat's lucky sparkles, gentle and in gold on a gold cat; the spare cats they replace keep theirs for owned copies; the notes float up and fade in and out | effects list, data-model 3d v0.13 |
| `EffectsFloat.spec` | The Balloon Cat's bob (Animation-Engineer, F78, PR #398): only the listed cats float, Balloon Cat among them; the cat lifts off its paws, hangs at the top and settles back onto them, every few bobs higher; less asleep or loafing and never stuck in a trap; legs hang and the tail lifts, but a lying cat keeps its legs folded | effects list, data-model 3d v0.13 |
| `EffectsWheelAxle.spec` | The Spin Wheel turns about its axle (vfx-animator, VFX PR #410, Derek 01:03 \"right now it flips it over and over\"; QA moved it): the axle is the disc's thinnest axis pointing to the back of the station, found from the placeholder's disc and not its pivot, and \"up\" across the face stays square to it, so the pointer knocks sideways in the wheel's plane. Studio only: every part of the Wheel turning together (S36) | effects list v0.4.23 |"""
anchor = "every tackle burst fits the budgets | effects list, data-model 10c and 13 v0.11 |"
sub(anchor, anchor + effects_rows)

# New rows at the end of the 3.1 table
end_rows = """
| `CatCardLogic.spec` | The cat hover card and the level up toast (ui-designer, F75, UI PRs #386 and #389): a named cat shows the catalog name under its own, an unnamed one the catalog name alone; the XP to the next level is the server's with commas, else worked out from Config, the bar stays inside its ends and reads MAX full at level 50, two digit levels show; the role named with the favourite marked, Resting with none; one level up toasts \"<name> reached level N!\", several \"<name> and N more cats reached a new level!\", none nothing; on a gamepad the nearest cat within the radius, the edge counting, and nothing past it | data-model 4b v0.12, ui-contract hover card |
| `CatLock.spec` | The cat lock in the cat room (ui-designer, F62, UI PR #353): nothing shows until the server sends `locked` on a cat, then any boolean, false included, turns it on; the saved lock shows, a missing one as unlocked; a fresh tap shows until the server agrees or the hold ends, then the saved lock again; gold, Legendary and Mythical cats arrive locked and the rest unlocked. The server half (`LockCat`, the migration that locks owned cats, Sell refused while locked) is not built | data-model 4, F62 |
| `Intro.spec` | The intro cutscene's shots (engineer, F72, PRs #348 and #394): nine shots of 23.7 s, each starting where the last ends, one phone line of caption each; the Codes Cat named in shot 7 only when one stands in the world; shot 5 cut four times, 0.45 s each, with the area title cards; the west row mirroring the plot shots and leaving the map shots alone; the plots where `Layout.plotPlacement` puts them, the demo cat on the tutorial stray's point (alley point 2p - 1) and a newcomer landing inside the cafe in front of the back door, facing it; `shotAt` the shot showing, 0 once the last ends; an area that has not streamed in drops out of shot 5 and the others share its time, all four playing when none has; the camera easing the TweenService Quad ways, starting and ending on each cut's places, passing shot 1's via point halfway and ending shot 9 behind and above the character, looking at its head. Derek's 00:57 change (ten shots in 25.5 s with your own avatar's catch and carry, design PR #409) is not built yet | intro-cutscene.md 2 to 2c |
| `IntroLogic.spec` | The intro screen's numbers (ui-designer, F72, UI PR #345): Skip 2.0 s into a first play and at once on a replay, the controller's `skipAfter` when it is a real number, never below 0; the demo circle closing onto its ring by 1.3 s at a steady speed (PERFECT at 1.3 s, gone by 2.0 s), never starting wider; the Skip pill 40 px tall on a desktop's lower bar, at least 44 real pixels on touch and 4 above the bottom edge when the bar is shorter; the current shot's dot lit and the ones to come dim, Skip reporting the shot showing (1 before the first, never past 9). The 5 s fill bar before Skip (design PR #409) is not built yet | intro-cutscene.md 2 and 4 |
| `DayLight.spec` | The sky through the day and night (engineer PRs #376 and #404, Derek 2026-10-27 22:37 and 2026-10-28 00:45): progress runs 0 to 1 over each phase and holds at the ends; each phase ends on the look the next one starts with; the sun only moves forward in small steps, past midnight too, and a small step back stays small instead of a lap of the sun; nothing changes by more than a little between two close moments; the day stays below the old preset's Brightness 2 and exposure 0, brightest about midday and dimmer at sunrise and sunset, with light haze and none at midday so the high camera sees no grey veil; the night holds #239's look through its middle; the sun is up by day and down by night, and any phase but night counts as day | Derek 2026-10-27 22:37, 2026-10-28 00:45 |"""
anchor = "| `CodeEntry.spec` | The code box's text rules (F65, UI PR #334): letters and digits kept in either case and the rest dropped as typed, cut at CodeMaxLength; Redeem lights once a letter or digit is in. `Codes.spec` checks the box against the server | data-model 11d |"
sub(anchor, anchor + end_rows)

# F35 row: town v3.1
sub(
    "| 24 alley spawn points, 16 `lane` and 8 `square`; Epic and rarer take only free `square` points, and with the Square full a rare stray waits for the next wave (world-and-feel 2, engineer PR #86), Commons and Rares any; NormalWalkSpeed 20, CarryWalkSpeed 16; the tutorial Common at the `lane` point behind the player's own cafe. Check 4 (docs PR #83) on a 1 stud grid over the Alleyway floor: every spawn point reachable from every yard gate, a spawn under 2 s from every back door at walk speed, the carry from any Square point to any back door under 25 s at carry speed (layout v2: 22.1 s worst, plot 1 to the far east of the Square); the roam rects (PR #102) lie on the floor clear of every wall, keep 5 studs off both outer walls and off the Square's north wall, and hold every spawn point 2 studs inside; the manhole sits on the Square floor inside the roam, more than its 8 stud prompt from the arrival point and out of every rescue's reach |",
    "| 24 alley spawn points, 16 `lane` (two behind every cafe, plot p owning points 2p - 1 and 2p) and, since town v3.1 (F77, engineer PR #402), 8 `nook` (two at each end of the two back alleys, at least 10 studs from every lane point; the `square` points went with the Alley Square); Epic and rarer take only free `nook` points, and with the nooks full a rare stray waits for the next wave (world-and-feel 2, engineer PR #86), Commons and Rares any; NormalWalkSpeed 20, CarryWalkSpeed 16; the tutorial Common at the `lane` point behind the player's own cafe. Check 4 (docs PR #83) on a 1 stud grid over the Alleyway floor: every back alley spawn point reachable from every yard gate onto that alley, a spawn under 2 s from every back door at walk speed, the carry from any nook to any cafe's nearer door under 25 s at carry speed; the roam rects (PR #102) lie on the floor clear of every wall, keep 5 studs off both outer walls and 4 off the end walls, and hold every spawn point 2 studs inside; both back alleys closed at their ends, each outer wall open only for its area's gate; rescue spots on the floor, two in the west back alley (a trash bin and the garbage bags at about z 80) and one in the east, each 9 studs from every spawn point (N77), and the loose props 6 studs from every lane point; the Alley travel arrival just inside the side arch on the player's side (check 6); a floor at least 5 times the old 60 x 44 box. The manhole is gone (F77) |",
)

# F45 row: the stripes since v3.1
sub(
    "and the street stripes span the whole way into the Square and the Park.",
    "and the street stripes span the whole way into the Park and the Neighbourhood (v3.1), with a SAFE ZONE inside each of the Town Square's side arches.",
)

# F76 and F77 feature row after F45
anchor = "Studio only: the hold (S4, S11), `DropCat` (S28), the marks (S29), the Staff tab (S30), Unequip All (S31) |"
sub(
    anchor,
    anchor
    + """
| F55 (v0.8) | `Shove.spec`, `Config.spec` (engineer PR #392), `EffectsChase.spec` | `Shove.inBurst`: a player within CatchBurstRadiusStuds 10 of the catcher, root to root in three dimensions (the edge counts, a player on a roof above is out), is in the getaway; the Catch Rush (24) outruns a walk (20) and the push (8) stays inside the radius. Studio only: who is pushed, the push and the rush (S45) |
| F75 (v0.12) | `CatStats.spec`, `ProfileSchema.spec`, `Config.spec` (engineer PR #390), `CatCardLogic.spec` (UI PRs #386 and #389), `EffectsLevels.spec`, `AudioLogic.spec` | See their rows. Studio only: `CatLevelUp` for the owner, `Level` on every cat model under `Plot/Cats`, the hover card, the toast, the sparkle and the chime (S46) |
| F76, F77 (town v3 and v3.1) | `Layout.spec`, `Config.spec` (engineer PRs #384 and #402, UI PR #396, asset PRs #401 and #403, area sets #413) | Town v3: plots 1 to 4 by the square and 5 to 8 one row out, west then east, every plot and yard off the square and inside the street's length; a side passage between every pair of neighbouring cafes and beside the gardens; each station in its own quarter, off the open cross, facing the fountain; the Codes circle clear of the cross and of the Spin Wheel's prompt (QA check 2); players spawning on the street's line in the square, looking north at the fountain; a side arch from each garden into its back alley on the alley's inner edge. v3.1, the compass: every gate in the middle of its opening, turned to face the town; every gate under 6.5 s on foot from the fountain straight down an arm of the cross (QA check 3); the Woods and the Sewer opening through the back alleys' outer walls across from the side arches; the signpost by the fountain's ring, south-west and off the cross; a paw path from the fountain to every gate and on into its area, every print off the safe zone paint and out of the walls; the area sets' cat spots on their set's ground, clear of its traps, turning with the set (its -Z side toward the gate). Studio only: what shows from the fountain, the signpost's locks, the walks, where strays go and the Alley arrival (S44) |""",
)

# Not covered list: the new pure UI modules
sub(
    "`BugReportLogic`, `CatRoomList`, `CatVariant`, `CodeEntry`,",
    "`BugReportLogic`, `CatCardLogic`, `CatLock`, `CatRoomList`, `CatVariant`, `CodeEntry`,",
)
sub(
    "`FoodOdds`, `IndexRewards`, `MarketLogic`,",
    "`FoodOdds`, `IndexRewards`, `IntroLogic`, `MarketLogic`,",
)

open(path, "w", encoding="utf-8").write(text)
print("part A applied")
