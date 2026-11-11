# QA plan patch 14:35: the F84 sounds (Sound-Agent PR #562) and the wild area line's QA edges.
import sys
path = sys.argv[1]
text = open(path, encoding="utf-8").read()

def swap(old, new):
    global text
    n = text.count(old)
    if n != 1:
        sys.exit(f"expected one match, found {n}: {old[:80]}")
    text = text.replace(old, new)

swap(
    "plays once per approach on a walk in, part way out and back, and never for a distance of NaN or infinity | sound list 2 to 6 |",
    "plays once per approach on a walk in, part way out and back, and never for a distance of NaN or infinity; QA (F84, Sound-Agent PR #562): `inWild` is false everywhere in the hometown with its back yards and backdrop ring (400 x 400 round the centre) and true at every corner of all five areas at their F85 sizes and the end of each nearest the town, at the spec's WildAreaDistance 2000 and at the build's once Config has one; the line is half the distance from (0, 0) in every direction, 1000 itself town; no number, zero, a negative distance or NaN is never wild, nor a spot it cannot read. Hand mutants (`>=`, a third, no type check, no zero check, X only) fail it | sound list 2 to 6 |",
)

a15 = (
    "| A15 Cat Cannon sounds (F84, Sound-Agent PR #562; not built, skipped until the engineer's cannon PR) | "
    "With Sound effects on, A launches from the town cannon to the Park while B stands beside the cannon and C waits at the Park camp. "
    "A carries a cat into the camp. A presses Home in the Woods; let the night sweep cloud A home from an area; A presses the Cannon button in town and again out in the Woods. "
    "In town, tame a bait cat and check a cat in at the cafe door | "
    "A hears the fuse fizz at once, a soft boom at 0.5 s and a whoosh away, the wind in the clouds from 1.4 s for A only, then the whistle down with the thump right on landing at 3.0 s; "
    "B hears the launch at the barrel and C the whistle and thump at the pad. "
    "The camp check-in plays the camp chime and never the cafe door bell. "
    "Home from a wild area and the night sweep play the cloud whoosh, never the travel poof, and nothing plays twice. "
    "In town the door bell still rings on a bait tame and a door check-in, and the Cannon button poofs; out in the Woods the build plays the cloud whoosh for it (asked of Sound-Agent 2026-10-28, since that move has no clouds) | "
    "sound list, hometown-cannon.md 3b and 7 |\n"
)
anchor = "| A7 Console | The whole section |"
if text.count(anchor) != 1:
    sys.exit("A7 anchor")
text = text.replace(anchor, a15 + anchor)

open(path, "w", encoding="utf-8").write(text)
print("ok")
