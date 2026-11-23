# Story videos v4 (drafts, Nov 22 2026)

Derek's ask (Nov 22 22:39 UTC): 3 more AI story videos for Buffer, different new ideas, "In this town" format, and fix the
cats and characters that faced the wrong way in the old videos. Drafts only: NOT queued in Buffer until Derek picks.

Made with the v3 story kit (Blender bpy 5.3, Kokoro af_bella voice at the house 255 wpm, word-by-word captions, game
music Jukebox Bakery Bounce ducked under the voice, Moonstag icon end card with the join line). Rendered with Cycles at
6 samples, 540x960, scaled to 1080x1920 by finish.py.

## The three drafts

| File | Idea | Real game facts used |
|---|---|---|
| picnic-party.mp4 | In this town, step onto the picnic blanket and cats come sit with you. Counter 0/3 to 3/3, the third is a Rare, then 2x money for 3:00, ready again in 20:00. | Picnic Party (picnicParty, live): +100% money for 3 minutes, three blanket cats one after another, third is a Rare the first time, ready again 20 minutes later |
| moon-shadow.mp4 | In this town, a cat only walks the woods under a full moon. A night chase after a dark shape with glowing antlers that runs 3x faster, then vanishes. | Moonstag's in-game text ("Only walks the woods under a full moon. Its antlers glow."); a Secret stray walks three times as fast (SecretWanderSpeed 9 vs 3). Shown only as a dark shape, never caught |
| sunrise-rush.mp4 | In this town, new cats appear at sunrise and the rarest show up first. Night wait in the alley, lights off, 3 2 1, an Epic and a Rare pop in, caught before anyone else. | Sunrise wave: the rarest two of each area are there at once, the rest follow within 30 s (WaveAtOnce 2, WaveSpreadSeconds 30); areas close at night |

Rules kept: opens "In this town" over the payoff shot, no "free", no "first try", no Robux prices, no odds shown, the
Secret only as a dark shape, original models only (the game's own cats, props and buildings), kid-safe comment question
on the last line.

## Facing fix

The old videos had a few shots where a cat or a person moved one way while facing another (for example Biscuit flying
into the pool backwards in the trait reroll hook, and a chase where the kid ran with their back to the way they ran).
Cause: rotations were typed by hand per shot. Fix:
- `rbx/v4.py` turns every moving cat and person toward where it is going (`stroll`, `walker`, `run`) and every still one
  toward what it looks at (`cat(look=...)`, `stand`, `sit_down`, `turn_to`). No hand-typed rotations in the new shots.
- `tools/render.py <slug> facecheck` builds every shot and flags anything that moves without facing its travel, and
  anything that keeps its back to the camera. All three drafts pass with no wrong-way flags; the back-to-camera ones are
  over-the-shoulder shots on purpose.

## Captions for Buffer (when Derek picks)

Link: https://www.roblox.com/games/119569792798199

- Picnic Party: "the picnic blanket that gives you cats 🧺🐱 Catch a Cat Cafe on Roblox" + search words: roblox cat game,
  cat cafe, cute cats, picnic. Tags #roblox #robloxgames #catcafe #catgame #cozygames
- Moon Shadow: "has anyone actually caught this one? 🌕 Catch a Cat Cafe on Roblox" + search words: roblox secret cat,
  cat game, full moon, roblox mystery. Tags #roblox #robloxgames #catcafe #secret #catgame
- Sunrise Rush: "never be late for sunrise 🌅 Catch a Cat Cafe on Roblox" + search words: roblox cat game, rare cats,
  catch cats, cat cafe. Tags #roblox #robloxgames #catcafe #catgame #rare

Shorts titles: "The picnic blanket that gives you cats (Catch a Cat Cafe #roblox #shorts)", "The cat nobody has caught
(Catch a Cat Cafe #roblox #shorts)", "Rarest cats come at sunrise (Catch a Cat Cafe #roblox #shorts)".

## Rebuild

Scripts and shots: `src/<slug>/script.txt`, `src/<slug>/shots.py`, shared helpers `src/v4.py` (goes in rs/rbx/),
facecheck patch in `src/render.py` (goes in rs/tools/). Workspace: story-kit-v3/rs-workspace-cycles.tgz.
Render: `STORY_CYCLES=1 STORY_SAMPLES=6 STORY_PCT=50 python tools/render.py -- <slug> cues`, then `... final`, then
story-kit-v3/tools/assemble2.sh with the paths changed to the workspace.
