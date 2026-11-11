# QA plan patch 14:40: the Cannon button poofs everywhere (Sound-Agent PR #574) and Logic.travelCue's QA edges.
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
    "and the Cannon button poofs; out in the Woods the build plays the cloud whoosh for it (asked of Sound-Agent 2026-10-28, since that move has no clouds) | sound list, hometown-cannon.md 3b and 7 |",
    "and the Cannon button poofs, out in the Woods too, since that move has no clouds (Sound-Agent PR #574) | sound list, hometown-cannon.md 3b and 7 |",
)
swap(
    "| A15 Cat Cannon sounds (F84, Sound-Agent PR #562; not built,",
    "| A15 Cat Cannon sounds (F84, Sound-Agent PRs #562 and #574; not built,",
)
swap(
    "no number, zero, a negative distance or NaN is never wild, nor a spot it cannot read. Hand mutants (`>=`, a third, no type check, no zero check, X only) fail it | sound list 2 to 6 |",
    "no number, zero, a negative distance or NaN is never wild, nor a spot it cannot read. Hand mutants (`>=`, a third, no type check, no zero check, X only) fail it. `travelCue` (PR #574) against the rule said another way for every destination, in town or wild, hopping or not: a fresh `CloudHopAt` is always the cloud hop, the Cannon button always poofs out of a hop, any other trip from a wild area (Home, the sweep's home, an id it does not know) is the cloud hop and every trip in town poofs; both cues are in the cue table | sound list 2 to 6 |",
)
open(path, "w", encoding="utf-8").write(text)
print("ok")
