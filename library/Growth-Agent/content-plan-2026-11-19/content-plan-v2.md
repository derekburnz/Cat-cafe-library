# Content plan v2: scripted, code-made story videos (Nov 19)

Derek's ask (Nov 19 02:35 UTC): use the two skills he found (content-principles and the Roblox story skill) and make a better content plan, where videos become scripts and code rather than recording and editing.

## What I read
- **content-principles** (github.com/aiwithremy/content-principles): one SKILL.md and no code. It's a set of principles: write for one viewer; each line must sell the next; open a curiosity loop before explaining; use specific objects (numbers, names); deliver the first real payoff by 5 to 10 s; open a fresh loop at 60 to 70%; keep sentences under about 9 words; cut anything that doesn't serve the hook; answer the one objection the video raises; hold no frame for long.
- **Roblox story skill** (al.ghaili.ai landing page): one sentence goes in. Claude Code writes the story, builds a blocky town in Blender through a Blender connector, animates and renders 30 to 45 s at 1080x1920, then adds narration and captions. There's no music. The kit itself (roblox-story-kit.zip, 20 MB, on a personal Google Drive) can't be fetched from the cloud container or the PC VM, because the network blocks Google Drive downloads. I haven't read its scripts yet, and nothing from it gets installed or run until every file has been read.

## The change
Recording in Studio is slow (Sync has to stage saves, clear pop-ups and retake shots) and luck has to be forced. Most of that goes away when the video is generated.

**Lane A: animated story shorts, all code (the main lane, about 3 a week).**
A one-sentence idea becomes a script file: beats with voice lines, captions, shot type, characters and the set. A Blender scene script then builds the set from **our own asset generators** (`assets/cat-cafe/blender/`: 50 rigged cats with hinged head, ears, tail and legs, customers, cafe furniture, decor, crates, town props) and animates the cats and camera from the beats. It renders headless (Eevee, 1080x1920 at 30 fps), adds Kokoro af_bella narration, burns the captions in, and finishes on our end card. Every character and set is the game's own art, so it's original IP and looks like the real game.

**Lane B: gameplay proof clips (about 1 a week, and the last 2 to 3 s of every Lane A video).**
These are short real recordings cut with the existing `story.py`. Each Lane A video ends on 2 to 3 s of real gameplay before the end card, so a viewer knows exactly what they'll get. That answers the "is this even a real game?" objection and keeps the no-clickbait rule.

## Script rules (from content-principles, fitted to our viewer)
- **The viewer:** one Roblox kid aged 9 to 14 who wants rare cats, likes showing off and hates grinding.
- **Line 1 is the first loop, with a specific object:** "I had 40 coins and one bowl.", not "In this world...". The headline card on screen restates that loop.
- **Payoff early:** the reveal or first payoff lands by 8 s. A second loop opens at 60 to 70% ("but then the whole server saw it...").
- **Lines:** under 9 words, roughly one cut per line, and about 20 to 30 s total.
- **Honest odds and money:** odds appear only as the real game number (Mythical 0.09%, Mythic trait 4.9%). Never say "first try" or "free", and never show Robux prices.
- **One objection per video,** answered in a single line (for example "No Robux. Just one bowl of food.").

## Layout and shot rules (Derek, Nov 19 02:42 UTC)
- The video fills the whole screen. The talking narrator cat is a small overlay in the bottom left (about 340 px tall), not half the screen. The headline sits over the top of the video on a soft dark fade, and the caption pill sits in the lower middle.
- No blank shots: no sky-only flight, no empty white snow, no dark night shots where you can't see the action, and no frame where the character just stands still (for example a burst effect over an idle avatar).
- Every shot has to show something happening and be readable on a phone. When in doubt, cut it.
- Crop the side UI and the bottom HUD out of every gameplay shot. Recordings hide the side UI with its arrow first.
- Tool: `story_full.py` in Growth-Agent/story-videos-2026-11-19 (a full-screen layout, with a per-beat 9:16 crop).

## Pipeline and owners
| Step | Owner | Output |
|---|---|---|
| Idea and script JSON (beats, lines, shots) | Growth | `stories/*.json` |
| Story scene kit: sets, cat posing, walk cycles, camera moves, read from the script JSON | Model-Agent (sets, poses) and Motion-FX (animation, camera) | `story_kit.py`, built on the existing generators |
| Headless render, voice, captions, end card | Growth (render in the cloud container with the `bpy` pip module, or on the PC) | mp4 in `Growth-Agent/story-videos-*` and `short-video\ready\` |
| Real gameplay tail clips (a pool recorded once, reused) | Sync | `raw\tails\` |
| Queue in Buffer, once Derek says go | Growth | posts with the game name and link |

## First batch (Lane A)
1. "I had 40 coins and one bowl." Broke cat owner, last kibble, Gold Mythical shows up, the whole cafe crowds round.
2. "A cat stole my only fish." Chase across town by cannon; the thief turns out to be a rare coat and joins the cafe.
3. "My cafe had zero customers." One cat starts serving, the line goes out the door, ending on coins ticking up.
4. "The cat nobody wanted." The plain Tabby every player skipped gets a Mythic trait.
5. "Day 1 vs day 7." The same cafe built up shot by shot.

## Test and read
The 4 current story videos (3 queued in Buffer, 1 drafted) are the baseline for Lane B. Lane A starts with ideas 1 and 2. Each Sunday I compare views, watch time and follows per video per platform, keep the better lane and drop the weakest idea.

## Asks
- **Derek:** to read the Roblox story kit, put `roblox-story-kit.zip` in `Downloads\catch a cat cafe\` on the PC. The network blocks the download from here. I'll read every file before using any of it.
- **Model-Agent and Motion-FX:** first a pose-and-walk test of one cat in the cafe set, rendered headless, 5 s. Once that works, idea 1.
