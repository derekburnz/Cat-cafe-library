#!/usr/bin/env python3
"""QA catch-up: the 01:55 merges (#422 carry death design, #429 bedtime client half, #439 rich tip outcome)."""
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


# Front matter: what landed at 01:55 and what is designed but not built
sub(
    "only Mythical strays making a sound (#430) and only\nMy Cafe keeping a location marker (#432).",
    "only Mythical strays making a sound (#430) and only\nMy Cafe keeping a location marker (#432). Since 01:55 the rich tip's \"+$X\" shows only for a claimed tip (UI\nPR #439). Designed but not built, so skipped too: a carrier's death dropping the cat (data-model v0.13.3, design PR\n#422; until it lands a Reset keeps the carried cat) and F79 bedtime on the server (data-model 12c; the client half,\n`EffectsBedtime.spec`, came with Animation-Engineer PR #429, and until the server sets `Bedtime` the cats nap at\ntheir stations as in E10).",
)

# 3.1: the bedtime spec
anchor = "| `EffectsWheelAxle.spec` |"
idx = text.index(anchor)
end = text.index("\n", idx)
text = (
    text[: end + 1]
    + "| `EffectsBedtime.spec` | Bedtime (F79, Animation-Engineer PR #429, data-model 12c): a working cat with `Bedtime` true walks like a stray on its way to its sleep spot and back and naps like a stray once `Asleep` is true; with `Bedtime` false, missing or not a boolean the station idles and the old station nap run as before | effects list |\n"
    + text[end + 1 :]
)

# S5: Reset while carrying, now and after v0.13.3
sub(
    "a Reset while carrying lands you at the Town Square spawn, still carrying (review S85) | F07, F35 |",
    "a Reset while carrying lands you at the Town Square spawn, still carrying (review S85), until data-model v0.13.3 is built (design PR #422, skip that half till then): then the death drops the cat where you died, as a Dropped stray anyone can pick up inside a catching area and back to its own area anywhere else, the Reset never checks it in, and leaving the game while carrying still does | F07, F35 |",
)

# S16: what the owner sees for each outcome (#439)
sub(
    "and no tip's expiry runs past dusk. The next player on that plot sees no tip | F31 |",
    "and no tip's expiry runs past dusk. The next player on that plot sees no tip. On the owner's screen (UI PR #439) a claimed tip floats \"+$X\" up from the coin pile with a toast; a missed one shows only the info toast \"Rich tip missed\", with no \"+$X\" and no payout sound; a tip already waiting when you join shows, and is never reported as collected | F31 |",
)

# E15: bedtime, after E14
anchor = "| E8 Console | The whole section |"
sub(
    anchor,
    "| E15 Bedtime (F79; Animation-Engineer PR #429; skipped until the server sets `Bedtime`, data-model 12c) | A Tier 3 cafe with six working cats, a barista on the counter and an entertainer on a cat tree. `Debug.setPhase(\"night\")` and watch until all lie down; hover one; then `Debug.setPhase(\"day\")`. Once more with a second client watching, and once with a Cat Tree Tower placed. Then at night put a resting cat to work and take one out | At nightfall the cats set off one after another (about 0.3 s apart), each with the get-up stretch and out of its role outfit, and walk round the tables at their real pace, legs moving like a stray's, never sliding or floating; the barista and the entertainer hop down first. The best rated cats take the cat tree tops, then the shelves, the tower's pedestals, then the corner beds; every cat gets its own spot. Each hops up (two hops to a top perch), turns to face the room and naps like a stray, breath and z's, paws out; the hover card says \"Asleep\". The second client sees the same. A cat put to work at night appears asleep on the next free spot without walking; one taken out goes to the nap spots. At sunrise each gets up, hops down, walks back, sits in its outfit and works. A cat stuck behind furniture is on its spot within 15 s. Without the server half the E10 station nap still plays |\n"
    + anchor,
)

# 4.4: a carrier's Reset (v0.13.3)
anchor = "| Rich tip none (manual) |"
sub(
    anchor,
    "| Reset while carrying (manual; skipped until data-model v0.13.3 is built) | Catch a stray deep in the Alleyway, set `Humanoid.Health = 0` from the client (what Reset Character does), then fire `CheckIn()` during the respawn and again once you stand by your own back door | The cat lands where you died as a Dropped stray anyone can pick up; neither `CheckIn` adds it to the book or the cat room, and no first-catch reward is paid |\n"
    + anchor,
)

open(path, "w", encoding="utf-8").write(text)
print("plan 0200 applied")
