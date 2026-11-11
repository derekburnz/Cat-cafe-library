#!/usr/bin/env python3
"""QA catch-up part B: #434 decor equip flash, #443 area odds and income design, #425 door decor design."""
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
    "and until the server sets `Bedtime` the cats nap at\ntheir stations as in E10).",
    "and until the server sets `Bedtime` the cats nap at\ntheir stations as in E10), every area rolling the Alleyway's stray odds with farther areas' cats earning more\n(data-model v0.13.7, design PR #443; until it lands later areas still roll rarer strays and pay the same base\nrate) and F80 door and cat flap decor (design PR #425). The green flash on decor you put out is on `main` (VFX PR\n#434, E16).",
)

anchor = "| `EffectsBedtime.spec` |"
idx = text.index(anchor)
end = text.index("\n", idx)
text = (
    text[: end + 1]
    + "| `EffectsEquipFlash.spec` | The green flash on decor you put out (vfx-animator, VFX PR #434, Derek 01:25; QA moved it and added edges): only string ids newly marked exactly `true` since the last sync flash, sorted and each once, never on the first sync or a sync that held no table; floor styles flash the floor, wallpaper and paint nothing, every other kind its model; 0.15 s in, 0.6 s held, 0.75 s out, at most 4 at once within 150 studs | effects list |\n"
    + text[end + 1 :]
)

anchor = "| E8 Console | The whole section |"
sub(
    anchor,
    "| E16 Decor equip flash (VFX PR #434) | In your cafe, from the Decor menu put out a shop rug, a crate furniture piece and a crate decoration; put one away and out again; equip a crate floor style, then a wallpaper and a paint; place two more pieces quickly. A second client watches from inside the cafe. Then rejoin | Each piece flashes once: a leaf green outline and faint fill come in fast, hold about half a second and fade, about 1.5 s in all, drawn over the table on a rug so the rug still shows. Put away and back out, it flashes again. The floor style flashes the floor, behind the furniture. Wallpaper and paint flash nothing. Only you see it, never the second client; at most 4 at once; rejoining flashes nothing |\n"
    + anchor,
)

open(path, "w", encoding="utf-8").write(text)
print("plan 0200 part B applied")
