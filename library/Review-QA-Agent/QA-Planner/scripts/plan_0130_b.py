#!/usr/bin/env python3
"""QA catch-up for the 00:00 to 01:30 merges, part B: sections 0 to 6 of docs/playtests/test-plan.md."""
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
    """Replace the whole table row that starts with `prefix`."""
    global text
    pattern = re.compile("^" + re.escape(prefix) + ".*$", re.M)
    found = pattern.findall(text)
    if len(found) != 1:
        raise SystemExit(f"expected one row, found {len(found)}: {prefix!r}")
    text = pattern.sub(lambda _: new, text, count=1)


# part A's feature rows point at the new rows by number
sub("Studio only: who is pushed, the push and the rush (S45) |", "Studio only: who is pushed, the push and the rush (section 4.3 item 7) |")
sub("the toast, the sparkle and the chime (S46) |", "the toast, the sparkle and the chime (S45) |")

# Which version applies: town v3.1 and the v0.12 and v0.13 builds
anchor = "the per-player dealer\nstock, the night owls and the front garden bowl are retired."
sub(
    anchor,
    anchor
    + """

**Town v3.1 and the v0.12 and v0.13 builds** (2026-10-28 00:00 to 01:30, QA PR #431). The town is the compass
(F76 and F77, [town-layout-v3.md](../design/cat-cafe/town-layout-v3.md)): the Alley Square, the street arch and the
manhole are gone, so rows that named them use the Town Square's side arches, the `nook` points at the alley ends
and the gates off the back alleys (S44). F55 getaway, F75 cat levels with the hover card and F72's intro (nine
shots, Skip after 2 s) are on `main`. Not built yet, so their rows are skipped: the F78 catalog switch (until it
lands `calico`, `sphynx` and `midnight` are still Alleyway cats; after it a spare cat never spawns by itself, so
rows that spawn one with `Debug.spawnStray` use `binbag`, `taxi` and `neon`, the cats in their slots), the F62
server lock, the intro's 5 s Skip bar and ten-shot cut (design PR #409) and the v0.13.1 bait prices (engineer
PR #415).""",
)

# Live version
sub(
    "**Live version.** Cat Cafe is published at roblox.com/games/119569792798199: version 11, built from `main` at\n`3939442` by the `publish` workflow on 2026-10-27 18:31 UTC (Report a bug included). Any thread republishes with Actions > publish > Run\nworkflow.",
    "**Live version.** Cat Cafe is published at roblox.com/games/119569792798199 (version 24 at 2026-10-28 01:17 UTC).\nSince 2026-10-28 the `publish` workflow runs after every merge to `main` and moves running servers onto the new\nversion (PR #395), so the live game follows `main` within minutes. Any thread republishes with Actions > publish >\nRun workflow.",
)

# S2, S3: the back alleys
sub(
    "(v0.4) The Alleyway is two back alleys behind the cafe rows meeting in the Alley Square; 24 alley spawn points with `Zone` `lane` (16) or `square` (8);",
    "(v3.1, F77) The Alleyway is the two back alleys behind the cafe rows, closed at both ends and joined only through the Town Square's side arches; 24 alley spawn points with `Zone` `lane` (16) or `nook` (8, two at each alley end);",
)
sub(
    "Catch a stray on the Square point farthest from that cafe (`Debug.spawnStray` puts it on a free point; move it with the hook if needed)",
    "Catch a stray on the nook farthest from that cafe (an alley end; `Debug.spawnStray` puts it on a free point; move it with the hook if needed)",
)
sub(
    "Alley lands inside the Square just past the street arch, every Areas card lands just inside its gate; the carry home under 25 s at walk speed 16 (`Layout.spec` bounds it at about 22 s by the back door).",
    "Alley lands just inside the Town Square's side arch on your own cafe's side, facing along the back alley (west with no cafe; v3.1, F77), every Areas card lands just inside its gate; the carry home under 25 s at walk speed 16 (`Layout.spec` bounds it from every nook).",
)

# S9: bait prices
sub(
    "With the bowl (S7) and Kibble (`$25`, or `Debug.giveLure(nil, \"kibble\", 2)`)",
    "With the bowl (S7) and Kibble (`$25`, `$30` once engineer PR #415 brings the v0.13.1 prices, or `Debug.giveLure(nil, \"kibble\", 2)`)",
)

# S19: one away card
sub(
    "Claim adds exactly that once; a second claim adds nothing. A bait placed before leaving is ready if 600 s passed |",
    "Claim adds exactly that once; a second claim adds nothing. One \"While you were away\" card shows, never two, so Claim closes it on the first click and no grey backdrop stays (UI PR #407). A bait placed before leaving is ready if 600 s passed. No cat gains XP for the time away (F75) |",
)

# S20: travel
sub(
    "then `H`; at Tier 1 tap the Park card; catch a cat",
    "then `H`; at Tier 1 look for a Park card; catch a cat",
)
sub(
    "Alley lands inside the Square just past the street arch, each unlocked Areas card just inside its gate, My Cafe and `H` back home from anywhere; the Areas panel shows five cards, locked ones greyed with their tier; the Park card does nothing at Tier 1;",
    "Alley lands just inside the side arch on your own cafe's side (S3), each Areas card just inside its gate, My Cafe and `H` back home from anywhere; the Areas panel lists only the areas your tier has opened, each with its icon, name and Go and no spawn rates (UI PR #408), so at Tier 1 there is no Park card;",
)

# S25: the manhole is gone
row(
    "| S25 Manhole",
    "| S25 Manhole (retired in F77) | Look for a manhole or a Climb down prompt anywhere in the Alleyway | The manhole went with the Alley Square in town layout v3.1 (engineer PR #402): no `Layout.manhole`, no `CatCafe_Sewer_Manhole`, no Climb down prompt. The Sewer is reached through its gate in the east back alley's outer wall, straight across from the side arch (S44). A manhole or Climb down prompt anywhere is a fail | F77 |",
)

# S26: the back alleys without their Square
row(
    "| S26 Alley dressing",
    "| S26 Alley dressing (v0.4, engineer PR #102; v3.1, engineer PR #402) | `screen_capture` both back alleys and their four dead ends by day and at night; stand within 60 studs of strays for 2 minutes and miss one near an outer wall and one at a dead end; `Debug.spawnStuckCat(\"ginger\", <spot>)` at each of the three rescue spots | Building backs, fire escapes, crate stacks, lights and laundry line the outer walls, leaving the Woods and Sewer gate openings clear; the mural and staff door stand on the west alley's north end wall, the fire escape and crates at the east one, and a dumpster corner at each south end; nothing blocks a yard gate, a side arch or the Woods or Sewer gate. Strays wander and sprint only on the open lane, never into the 5 stud strip along the outer walls or within 4 studs of an end wall (`Layout.alley.roam`), and never through a side arch into the Town Square or through a gate into the Woods or the Sewer (S44). The trash bins sit against the outer walls of both back alleys and the garbage bags against the west alley's outer wall at about z 80, between the cafe rows (F27), each with its prompt reachable on foot | F35, F77 |",
)

# S29: the Town Square is safe, no chip
sub(
    "the side passages between cafes, the street arch into the Square and the Park gate (`CatCafeDebug:Invoke(\"setTier\", nil, 2)` for the Park)",
    "the side passages between cafes, the Town Square's two side arches, the Park gate and the Neighbourhood gate (`CatCafeDebug:Invoke(\"setTier\", nil, 3)` for both)",
)
sub(
    "Walk, jump and open a prompt across every stripe. Watch the chip under the tier pill at every crossing; walk from the Alleyway back to the street twice within 20 s, then once more after 20 s |",
    "Walk, jump and open a prompt across every stripe; press Tackle anywhere in the Town Square. Walk from the Alleyway back to the street twice within 20 s, then once more after 20 s |",
)
sub(
    "The marks never block walking, jumping, the camera or a prompt. The chip under the tier pill (UI PR #183, engineer PR #182) is hidden until the first zone check after join, then reads \"🛡️ Safe zone\" in green on the street, on the cafe side of every stripe and inside a cafe, and \"🐾 Catching area · tackles on\" in orange just past the stripe, so it flips where the tackle starts landing (both read the same zone boxes). Each step back to the street pops the chip; the first return toasts",
    "The marks never block walking, jumping, the camera or a prompt. The whole Town Square and its gardens are safe like the street: no bar and no lunge anywhere in it, and A lunges one step past a side arch (town v3 check 4). Since UI PR #408 (Derek 2026-10-28) no zone chip shows under the tier pill; one there is a fail. The first return to the street toasts",
)
sub(
    "and the one after 20 s toasts again | F45, F41 |",
    "and the one after 20 s toasts again | F45, F41, F76 |",
)

# S32: markers
sub(
    "From spawn at Tier 1 look round the street. Walk to the Park gate, then into the Alleyway's Square.",
    "From spawn at Tier 1 look round the street and the Town Square. Walk to the Park gate, then through a side arch into the Alleyway.",
)
sub(
    "every area (its icon and colour over its gate; the Alleyway, which has no gate, over the middle of its biggest zone)",
    "every area (its icon and colour over its gate; the Alleyway, which has no gate, in the back alley on your own cafe's side just inside the side arch, west with no cafe, UI PR #396)",
)
sub(
    "Each starts fading about 60 studs out and is gone by 30, so nothing covers the place in front of you. A locked area is grey and reads \"🔒 Tier N · <distance>\"; after `setTier` 5 none is locked.",
    "Each starts fading about 60 studs out and is gone by 30, so nothing covers the place in front of you, and far ones draw smaller, down to about half size across the map (UI PR #408). A locked area's icon is hidden except within about 50 studs of its gate, full from 35 right up to the gate, grey with \"🔒 Tier N · <distance>\"; after `setTier` 5 every area shows from afar.",
)

# S35: the next reward card
sub(
    "and open the Index on the Alleyway page; scroll its strip.",
    "and open the Index on the Alleyway page; read the next reward card, then press Expand milestones and scroll the row.",
)
sub(
    "| Every area page has a strip of nine cards, the normal track",
    "| Above each area page's cats only the next reward shows, as one big card (\"Next reward · 3 cats · 2 to go\", \"Reward ready · 3 cats\" once reached, its prize pictures at 40 px on one line; UI PR #416, Derek 01:05), and Expand milestones opens the full row of nine cards, the normal track",
)

# S36: the Town Square and the axle
sub(
    "Follow the \"Plaza\" place marker to the wheel in the street plaza.",
    "Follow the \"Town Square\" place marker to the wheel in the Town Square's north-west quarter.",
)
sub("| The Plaza marker has a red dot", "| The Town Square marker has a red dot")
sub(
    "Spin! turns the wheel for about 4 s and it stops in the middle of a slice, never on an edge;",
    "Spin! turns the wheel for about 4 s, flat about its axle like a game show wheel with every part moving together, never flipping end over end or leaving pieces floating (VFX PR #410), and it stops in the middle of a slice, never on an edge;",
)

# S40, S41: the stations' quarters, the Codes pad
sub(
    "Walk to the fish stall beside the Spin Wheel in the street plaza",
    "Walk to the fish stall in the Town Square's north-east quarter",
)
sub(
    "Walk to the Codes Cat across the street from the Golden Fish Market in the plaza",
    "Walk to the Codes Cat in the Town Square's south-west quarter",
)
sub(
    "and on the ground in front of it a flat glowing ring with a ticket icon (radius 4 studs, walk-through).",
    "and on the ground in front of it a calm pad with a plain ticket and a paw stamp (asset PR #406), glowing only as a faint ring round its rim with the middle clear so the ticket reads (VFX PR #405; radius 4 studs, walk-through).",
)
sub(
    "Stepping into the ring opens the code box near the top of the screen with no key or prompt",
    "Stepping into the ring opens the code box in the middle of the screen (near the top only on a touch-only phone, UI PR #407) with no key or prompt",
)

# S42: the nooks
sub("Stand in the Alleyway's Square late in a day", "Stand in a back alley late in a day")
sub(
    "walk to the Alleyway's arch and the Park gate and walk into each fence",
    "walk to a side arch and the Park gate and walk into each fence",
)
sub(
    "every Epic, Legendary and Mythical stray of the wave in the Alleyway stands in the Square (`Position.Z` between SquareSouthZ 88 and SquareNorthZ 152), never in a back alley",
    "every Epic, Legendary and Mythical stray of the wave in the Alleyway stands on a `nook` point at an alley end (`Position.Z` 117 or more, or -119 or less; town v3.1 check 4), never by a cafe's yard",
)

# New smoke rows S44 to S48
anchor = "On the phone the badges stay readable and the list fits | data-model 8 and 11c, F69 done when |"
sub(
    anchor,
    anchor
    + """
| S44 The compass (F76, F77; engineer PRs #384 and #402, UI PR #396, asset PRs #401 and #403, area sets #413) | Join with a new profile at Tier 1 and look round from the spawn (0, -14); walk to the fountain and turn slowly, `screen_capture` toward each gate. Read the signpost's four arms. Walk from the fountain to each gate timing it with `os.clock()` in `execute_luau` (the Park and Neighbourhood down the street, the Woods and Sewer straight through a side arch and across the back alley), following the paw paths. Walk from the farthest cafe door to the fountain. Use each station from its own quarter, then stand in the Codes circle and look for the Spin Wheel's prompt. Watch strays in both back alleys for 3 minutes and miss one near each side arch and by the Woods and Sewer gates. Press Alley from your cafe, then from a profile on the other side of the street. `D:Invoke(\"setTier\", nil, 5)`, read the signpost again and walk into the Neighbourhood, the Woods and the Sewer | From the spawn the fountain, the signpost and the four stations (Spin Wheel north-west, Golden Fish Market north-east, Codes Cat south-west, the dealer's cart south-east at night) are in view, each facing the fountain and none on the paved cross (town v3 check 1). From the fountain all four gates show down the arms of the cross: the Neighbourhood north up the street, the Park south, the Woods west and the Sewer east, each a themed arch whose bars you see through while it is locked (7g checks 1 and 2). The signpost stands south-west of the fountain on its ring; its arms point at the right gates with each area's icon and name in its colour, and at Tier 1 the Park, Neighbourhood, Woods and Sewer arms read \"🔒 Tier 2\", \"🔒 Tier 3\", \"🔒 Tier 4\" and \"🔒 Tier 5\", dimmed; after `setTier` 5 none is locked. Paw prints in each area's colour (Park leaf green, Neighbourhood warm orange, Woods deep green, Sewer slate blue) run from the fountain to each gate and a few studs past it, never on the SAFE ZONE paint. Each gate is under 6.5 s on foot from the fountain in a straight line, about 6.3 s to the Park and Neighbourhood and 4.7 s to the Woods and Sewer (7g check 3), and the farthest cafe door reaches the fountain in under 6 s (town v3 check 3). Each station's prompt or circle works from its own quarter, and standing in the Codes circle never covers the Spin Wheel's prompt (check 2). Tackling is off in the whole square (S29, check 4). No stray walks into the Town Square, through the Woods or Sewer gate or out of those areas into a back alley (7g check 5); Epic and rarer alley strays stand only at the alley ends (S42, 7g check 4). Alley lands just inside the side arch on your own cafe's side (7g check 6). The Neighbourhood, Woods and Sewer stand as their area sets with strays on their ground, never inside a trap or a wall; the back alleys are closed at both ends, and no Alley Square, street arch or manhole is left anywhere | F76, F77 |
| S45 Cat levels and the hover card (F75; engineer PR #390, UI PRs #386, #389 and #416, VFX PR #373) | Join with a new profile and catch one cat (S4). Put it to work outside its favourite role and leave the starter Tabby on Barista (its favourite). Hover the mouse over each of your working cats, then over a resting one; tap one on the phone emulator; on a gamepad walk within 8 studs. Note each cat's XP, wait 2 minutes and read them again; `D:Invoke(\"snapshot\")` for `cats[uid].level`, `xp` and `stats.catLevelUps`. Stand by the Tabby when it levels. Leave for a few minutes (API access on, or `Debug.setLastSeen(nil, 3600)`) and rejoin. With a second player (Clients and Servers) hover their cats. With API access on, load a dev save from before PR #390 that has a level 10 cat (or `Debug.setSaveVersion(nil, 11)` and rejoin) | The hover card over your own cat shows its head, its name with the catalog name under it when named, the rarity badge, a Gold tag on a gold cat, the role with its icon and a berry heart in its favourite role (or 💤 \"Resting\"), a line \"Loves <role>\" in bold with the role's icon when it rests or works another role (UI PR #416), \"Level N\" and an XP bar with \"340 / 1,440 XP\"; the bar slides up as XP comes in. The Tabby in its favourite role goes from level 1 to 2 in 80 s (1.5 XP a second against 120), the other working cat in 120 s, and a resting cat earns a quarter of that, 0.25 a second; rarity and night change nothing. A level up toasts \"<name> reached level N!\" (several at once: \"<name> and N more cats reached a new level!\") with a small sparkle on the cat (`EffectsLevels.spec`) and the `catLevelUp` chime for you alone (A13), and `Level` on its model under `Plot/Cats` changes. The time away adds no XP. Another player's cat shows its name, rarity, role and level only, with no bar. The old level 10 cat loads as level 24 (1 + ceil(2.5 x 9)) with a rating no lower than before, xp 0. At level 50 the bar reads MAX and stays full | F75 done when |
| S46 Intro cutscene (F72; engineer PRs #348 and #394, UI PRs #345 and #407) | Join with a fresh profile (`Debug.resetProfile()`, rejoin) and watch the intro without touching anything; then `resetProfile` again and press Skip as soon as it shows; then once with the phone emulator. Rejoin. Press the Tutorial tile in the HUD's top right row, then its ×; rejoin; turn the Tutorial button back on in Settings and use Replay tutorial. On the server, `print(table.concat(game.ServerStorage.CatCafeDebug:Invoke(\"telemetry\", 20), \"\\n\"))`. Then fire `IntroDone` with junk from the command bar (section 4.4, Intro done) | The intro plays once to a fresh account: nine shots in about 24 s with one caption each, the HUD, prompts and controls off while it runs, letterbox bars, a dot per shot with the current one lit, and the Codes Cat named in shot 7 only when one stands in the world. Skip (\"Skip »\" bottom right, gamepad B) shows 2 s into a first play and ends the intro at once. Afterwards the character stands inside the cafe in front of the back door, facing it, with the first tutorial hint showing, no grey dim over the screen (UI PR #407) and nothing staged left in the world (demo cats, the wheel spin, the night lighting). A rejoin does not replay it. The Tutorial tile replays it with Skip ready at once; × hides the tile across a rejoin and Settings brings it back. The telemetry log has one `intro_cutscene` line per play: `finished` with shot 0, or `skipped` with the shot showing, and `first` or `replay`. Derek's 00:57 change (Skip after a 5 s fill bar, ten shots in 25.5 s with your own avatar catching a Tuxedo, carrying it home and giving it the waiter job; design PR #409) is not built: skip those checks until it lands | F72 done when, intro-cutscene.md |
| S47 Cat lock (F62; UI PR #353) | Open the cat room with a gold, a Legendary and a Common cat (`giveCat`). Tap the Lock row on one, then Sell | Skipped, not failed, until the server half lands (`LockCat`, the migration that locks owned gold, Legendary and Mythical cats, Sell refused while locked): until the server sends `locked` the cat room shows no lock at all (`CatLock.spec`). Once it lands: a lock badge on the locked cats' cards, the Lock row flipping at once and holding until the server agrees, Sell greyed while locked, and a new Legendary arriving locked | F62 done when |
| S48 Area-themed cats and the Spare page (F78; design PR #393, UI PRs #399 and #400, VFX PR #397, Animation-Engineer PR #398) | With a profile that owns Pirate Cat (`calico`), DJ Cat (`sphynx`) and Wizard Cat (`midnight`), working. Watch a full test night and sunrise in every area (`setTier` 5, `Debug.counts(areaId)` after each wave), roll bait 20 times (`baitReady`), read the dealer and the prize foods. Open the Index on each area page, then the Spare page. `D:Invoke(\"spawnStray\", \"balloon\", \"park\")`, `\"neon\"` in the alley and `\"gnome\"` in the Neighbourhood, gold too, and catch, carry, place and nap each | Skipped, not failed, until the catalog moves the ten cats to `area = \"spare\"` (engineer). Once it lands: no spare cat appears in any wave, bait, dealer, trap or prize; the owned Pirate, DJ and Wizard Cats still work in the cafe after the update; each area page lists its new ten (the Alleyway's Garbage Bag, Taxi and Jazz Cat in place of Pirate, DJ and Wizard Cat) and the Index count leaves spare cats out; the Spare page shows only the spare cats you have found. Every new cat wears its prop as a stray, carried, at work, napping and gold; Jazz Cat's notes, Balloon Cat's shining balloons and bob (lifting off its paws, never in a trap) and Gnome Cat's sparkles play, in gold on a gold cat | F78 done when, data-model 3d |""",
)

# 4.3 item 2: no aim arrow
sub(
    "Expected: while B can tackle, the bar is full and bright orange and a faint orange arrow on the ground in front\n   of B shows the 12 stud reach (B's screen only); the bar hides",
    "Expected: while B can tackle, the bar is full and bright orange, with no aim arrow on the ground (UI PR #414);\n   the bar hides",
)

# 4.3 item 7: the getaway
anchor = "A's rich customer when there is one. (F18, F25, F33, F31; P2, record only.)"
sub(
    anchor,
    anchor
    + """
7. Getaway (v0.8 F55, engineer PR #392; three clients by day in a back alley). A stands beside a stray
   (`Debug.spawnStray("ginger", "alley")`), B 5 studs from A and C 15 studs away; A catches it. Then B starts a
   catch on a second stray right beside A while A catches another; then A rescues a stuck cat (S11) with B
   beside the trap; then A misses a stray on purpose with B beside it; then A picks up a cat B dropped with `G`.
   Expected: on A's catch B is pushed about 8 studs straight away from A, flat (B's own client moves B along the
   `CatchBurst` direction; `PushedAt` on B's character), and C, past CatchBurstRadiusStuds 10, is not. It is not
   a tackle: B keeps a cat B carries, no cooldown is spent, no tackle toast, `bumpsTaken` unchanged. A walks at 24
   (CatchRushWalkSpeed) for 5 s with speed lines (`RushUntil` on A's character), then at carry speed 16, so A
   outruns B and C at 20. Everyone near sees the getaway ring as far as the push (`EffectsChase.spec`) and hears
   `getaway` (A12). B mid-catch beside A is never pushed and B's circles carry on; a rescue pushes like a catch;
   a miss and a pick up push nobody and give no rush.""",
)

# E7: the Town Square
sub("capture the street and the Square |", "capture the street and the Town Square |")

# E12: any avatar
sub(
    "then B turns on Reduce Motion and A tackles B again after the cooldowns |",
    "then B turns on Reduce Motion and A tackles B again after the cooldowns; once more with A on an R6 avatar (Animation-Engineer PR #411) |",
)
sub(
    "No pose is left on once a player walks. With Reduce Motion on, B's stars hold still and there is no bump |",
    "No pose is left on once a player walks. The poses play the same on an R6 avatar, on joints driven by AnimationConstraints and on a body that loads late (PR #411). With Reduce Motion on, B's stars hold still and there is no bump |",
)

# A12, A13: the getaway and the level up chime are built; F70's cues
sub(
    "`getaway`, `tipPile`, `visitorCollector`, `visitorMystery`, `uiTrade`, `giftOpen` and `potionDrink` wait for F55 and F61 to F64 and are skipped, not failed |",
    "`getaway` plays 3D at the catcher on a net catch or rescue that pushes someone (F55, engineer PR #392, section 4.3 item 7); `tipPile`, `visitorCollector`, `visitorMystery`, `uiTrade`, `giftOpen` and `potionDrink` wait for F61 to F64 and are skipped, not failed |",
)
sub(
    "`catLevelUp` waits for F75's `Moments.CatLevelUp` and is skipped, not failed |",
    "`catLevelUp` plays for the owner alone with the level up toast and sparkle (F75, S45). `uiDailyStamp` and `jingleDailyCard` (F70, Sound-Agent PR #417) have files but wait for the Daily Treat window: skipped, not failed, until F70 lands |",
)

# 4.4: IntroDone
anchor = "| Client time | Change the client clock or send stale timestamps in any payload |"
sub(
    anchor,
    "| Intro done (manual; F72, engineer PR #348) | On a fresh profile from the client command bar, `IntroDone` with shots -1, 10, 1.5, `\"3\"`, NaN and `math.huge` and replay values nil, 1, `\"true\"` and a table, 1.1 s apart; then `IntroDone(4, true)`; then 25 good calls `IntroDone(3, false)` 1.1 s apart; then ten in one frame | Nothing with a bad shot or replay is saved or logged (`Guard.int` 0 to 9, `Guard.bool`). `IntroDone(4, true)`, a replay, leaves `introSeen` false, so the intro still plays on the next join; the first non-replay call sets it. At most 20 `intro_cutscene` events per player per session (the rest dropped quietly) and 1 a second (the burst gets one through). The call only marks your own intro seen and logs; it pays nothing and moves nobody |\n" + anchor,
)

# Section 5 checklist
sub(
    "the Areas panel greys locked areas with their tier; all grey while carrying",
    "the Areas panel lists only the areas your tier has opened, with no spawn rates; all grey while carrying",
)
sub(
    "- [ ] F23 Day 5 minutes, night 5 minutes after a 2 minute first day; ten strays per unlocked area at each night start; uncaught strays vanish at the next night start; locked area gates hold",
    "- [ ] F23 and F66 Day 5 minutes and a 90 s night, the first day a full 5 minutes; ten strays in each open area at every sunrise; at nightfall every stray and stuck cat goes, the areas close and you are walked home; locked area gates hold",
)
sub(
    "- [ ] F35 (v0.4) The Alleyway is right behind the cafes, both back alleys and the Square feel roomy; rarer cats are in the Square",
    "- [ ] F35 and F77 The Alleyway is right behind the cafes, both back alleys feel roomy and are closed at both ends; rarer cats wait in the nooks at the alley ends",
)
sub(
    "- [ ] F45 Drop (G or the red Drop button): in the Alleyway the cat sits at your feet and only you can catch it for 8 s; on the street or in your cafe it runs back to its area; a re-catch earns no charm",
    "- [ ] F45 and F56 Drop (G or the red Drop button): in the Alleyway the cat hops down at your feet and anyone can pick it up with the hold, no circles; on the street or in your cafe it runs back to its area; a pick up earns no charm",
)
sub(
    "- [ ] F45 The chip under the tier pill reads Safe zone on the street and in the cafes and Catching area in an area, flipping at the stripes; coming back toasts once",
    "- [ ] F45 No chip under the tier pill (Derek 2026-10-28); walking back to the street toasts \"Safe zone: no tackling here\" at most once in 20 s",
)
sub(
    "- [ ] F49 Spin Wheel: the Plaza wheel gives",
    "- [ ] F49 Spin Wheel: the Town Square's wheel turns flat about its axle and gives",
)
anchor = "- [ ] F14 Everyone sees Epic and better catches, every gold cat and rank ups to Tier 3 and above"
sub(
    anchor,
    anchor
    + """
- [ ] F76 and F77 From the fountain every gate shows down its arm, the signpost points at each with its tier lock, and each gate is under 6.5 s away; the Town Square is safe
- [ ] F55 A catch or rescue next to other players pushes them back and you outrun them for 5 s; nobody mid-catch is pushed
- [ ] F75 A working cat goes from level 1 to 2 in 2 minutes (80 s in its favourite role), a resting one four times slower, none while you are away; the hover card shows the level and XP bar; a level up toasts once with a sparkle
- [ ] F72 A fresh account sees the intro once and lands inside its back door; Skip ends it; the Tutorial tile replays it, × hides it and Settings brings it back""",
)

# Section 6: the intro, the short night, bait prices
sub(
    "1. Join. Plot owned, Tabby working as Barista",
    "1. Join. The intro plays once (about 24 s, Skip after 2 s) and leaves you inside your back door (F72). Plot owned, Tabby working as Barista",
)
sub(
    "then Kibble at `$25` and put it in.",
    "then Kibble at `$25` (`$30` after engineer PR #415) and put it in.",
)
sub(
    "6. First night by minute two: ten strays in the alley and a stuck cat in each of the three traps with chance 0.6,\n   at least one always (RescueMinStuck). Rescue it with the bar. The rate drops to 60% for the night and the cafe closes until dawn.",
    "6. By day the Alleyway holds the sunrise wave: ten strays and a stuck cat in each of the three traps with chance\n   0.6, at least one always (RescueMinStuck). Rescue it with the bar. The first night comes 5 minutes after the\n   server opened (F66): the areas close, the rate drops to 60% and the cafe closes until sunrise 90 s later.",
)

open(path, "w", encoding="utf-8").write(text)
print("part B applied")
