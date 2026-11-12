# What the Nov 11 effects cost on a phone (2026-11-12)

How this was done: counted from the code on main at phone settings (the "low" budget). Nothing here was timed on a device, because this session has no Studio. The numbers are work per second, not milliseconds. A real timing needs a Studio MicroProfiler capture in phone emulation on a 30+ player server.

## Short answer

Updated 13:05 UTC with Growth-Agent's device data (Growth-Agent/Research-Agent/pc-reads/perf-read-2026-11-12-1300.md): there is no real drop. Phones and tablets ran at 45 to 58 fps before and after Nov 11, at busy and quiet hours alike. The daily average fell because a few very fast PCs lifted the Nov 10 number. So neither the Nov 11 effects nor the player count is costing frames that the data can show.

The count below still stands as a list of what is worth trimming. Two of the named effects are switched off on live (Cat Arcade, Secret cats), the station circles do no work per frame, and rainbow coats are the one real cost, capped. My first guess that tripled players explained the drop is withdrawn: busy hours ran the same as quiet ones.

## Each effect

| Effect | Live now | Per frame work at phone settings | Grows with | Verdict |
|---|---|---|---|---|
| Rainbow coats | on | Up to 6 cats repainted 20 times a second. A cat has 39 to 200 parts (median 60), about 40 to 60 of them coat. About 6,000 part colour writes a second at the cap, plus 6 lights, 3 outlines, 6 sparkle trails | cats in view, so players | Worst of the list. Capped, but a full server sits at the cap all the time |
| Rainbow coats, hidden part | on | Every rainbow cat in the world walked part by part 4 times a second, any distance, no cap | every rainbow cat on the server | Wasteful, fixed in #3567 |
| Station circles (radius 8) | on | None. Each is a still drawing, 384 x 384 px (was about 240 x 240), about 0.6 MB of picture memory each. About 15 in the world plus one per cafe | cafes, so players | Memory, not frame time. Could matter on phones short of memory |
| Cat Arcade cabinet glow | off (arcade switch) | One colour change every step and one small sparkle emitter, one cabinet | nothing | Negligible |
| Secret cat aura and sky beam | off (secretCats switch) | One beam and one aura per Secret stray | Secret strays (a few) | Negligible until on. The new glow (#3547) is capped at 4 cats, 2 in Low performance |
| Money bags, Mystic Pool, loot card | on | Bursts only when they happen | events | Negligible when idle |

## What grows with players and is not on the list

- 13 effects each listen to every object added to the Workspace (Rainbow, Splash, Lawn, ShopCats twice, Motion, Themes, Townsfolk, RuinsWater, CampWater, RallyBoard, Rally, DoorSign), and about ten UI boards do the same per model. Every part of every avatar, cat and customer that streams in runs all of them. Three times the players is three times that.
- 55 files hook the frame clock. Most are capped by distance, but each still wakes every frame.
- Cat motion itself: 8 cats at 30 updates a second on a phone, 39 to 200 parts each. At 11 players the cap is often not reached; at 35 it always is.

## What to trim, in order

1. #3567 (ready for review): rainbow colours 12 steps a second on phones instead of 20 and the part recount every 2 s. Same look, about 40% fewer colour writes.
2. If more is needed, visible but mild: phone rainbow cap 6 to 4 flowing cats and 3 to 1 outlines. The rest keep still bands.
3. Station circles drawn at 12 px a stud instead of 24 (a quarter of the memory, soft rings hide it). Server World code, Gameplay-Engineer's.
4. One shared "object added" listener that hands out to the 13 effects by tag or name. A day of work, after launch.

## What would settle it

- From telemetry: frame rate by players on the server, Nov 10 against Nov 12. If a 10 player server on Nov 12 still runs at 63, it is the players, not the new effects.
- One MicroProfiler capture on a phone in a full server, during Derek's Studio sitting or from a real phone.
