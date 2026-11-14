# Secret tab copy (#4221)

For Design-Agent's Secret tab (spec: Design-Agent/secret-per-area-2026-11-14/secret-per-area-spec.md).
PRIVATE: the 7 new names and the found lines describe the cats, so they stay in the library and out of the public repo until each cat ships (dark-shape rule). Names are Model-Agent's draft names from the spec; swap them if the roster changes and the lines still mostly fit.
Lengths: header lines under 60 characters, hints under 48, found lines under 70, so they fit one or two lines on a phone card.

## Tab
- Tab label: `Secret`
- Header line 1: `One Secret cat hides in every area.`
- Header line 2 (small): `Not counted in the Index.`
- Counter: `3 / 10 found` (format `%d / 10 found`)
- All 10 found: `Every Secret found. You are a true Cat Legend!`
- Empty state (none found yet, counter shows 0 / 10): `Secret cats can turn up when a Mythical appears. Keep catching!`

## Card states
- Not found, area open: name `???`, hint line below (table)
- Area not open: `Tier N` (as spec), small line `Reach Tier N to search here`
- Model not in yet: `Coming soon`

## Hints (not found, area open) and found lines

The hint names the area and a feeling, never the look. The found line is shown under the name once owned.

| Area | Tier | Secret | Hint (shown as ???) | Found line |
|---|---|---|---|---|
| Alleyway | 1 | Cafe Ghost | Something floats past the cafe at night... | Still waiting for its last order. Since forever. |
| Park | 2 | Lucky Clover | The luckiest patch of grass is watching you. | Found on the fourth leaf. Brings good luck to everyone nearby. |
| Neighbourhood | 3 | Glitch | One house on the street keeps flickering. | It was here. Then it wasn't. Then it was again. |
| Woods | 4 | Moonstag | Antlers in the moonlight, deep in the trees. | Only walks the Woods when the moon is out. |
| Sewer | 5 | Ooze | Something glows in the pipes below. | Squishy, sparkly and very proud of it. |
| Desert | 6 | Djinn | A cat-shaped shimmer in the hot sand. | Grants three wishes. All of them are snacks. |
| Ruins | 7 | Phoenix | Warm ashes in the old stones. | Every time it naps, it wakes up brand new. |
| Snowy Mountain | 8 | Nebula | Stars fall on the highest peak. | Made of starlight and a little bit of snow. |
| Water Park | 9 | Abyss | A shadow at the bottom of the deep end. | Comes up from the deepest pool for one splash a day. |
| Medieval Castle | 10 | Excalipurr | A sword stuck in a stone, and a tail beside it. | Only the bravest cafe owner could pull it free. |

## Catch toast (the moment one is caught)
- `SECRET CAT! You found the %s Secret: %s!` (area, name) e.g. `SECRET CAT! You found the Woods Secret: Moonstag!`
- Server-wide line, optional: `%s found a Secret cat in the %s!` Only if a player's display name already appears in such lines today (filtered display name, no ids); otherwise use `Someone found a Secret cat in the %s!`

## Notes
- No odds wording changes: the existing Mythical odds lines stay. Do not add "rare chance" or "limited" pressure lines.
- "Cat Legend" in the all-found line: if that clashes with the Arcade Legend title, use `Every Secret found. Amazing!`
