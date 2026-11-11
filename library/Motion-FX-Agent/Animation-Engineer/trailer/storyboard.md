# Store page video: storyboard and shot list (draft 2, 2026-11-03)

Derek, 2026-11-03 00:04 UTC: a gameplay-style video for the store page. He described it as "a scripted animation of a person catching a cat and running it home (skip the actual minigame part in the video) have him dodging players left and right a 2 or 3 times then making it home with his cat and showing the cat cafe having the cat in it at the end".

## Roblox's rules shape how it is made

Roblox's Creator Hub rules for store page videos (create.roblox.com/docs/production/publishing/thumbnails, "Videos"):

- It must be **authentic in-game footage**. Graphics must look like what a player sees ("Artificial Visuals" are rejected), so this video cannot be a Blender render like the store pictures. It has to be recorded inside the game.
- Allowed: cinematic camera angles, highlight-reel sequences that skip parts (so skipping the catch minigame is fine), the game's own UI text, small brightness or contrast fixes, our logo, and music from Roblox's catalog.
- Not allowed: voice-over, music with lyrics, real-world footage, ad-style claims ("best", "free"). Text overlays should be rare and only describe gameplay.
- Every video is reviewed. Uploads are free but limited to 3 a month, and a rejected video still uses one of the 3. The upload is in Creator Dashboard > Configurations > Places > Videos (Tools-Agent).

**How:** I write a trailer director that runs in a local copy of the game in Studio. It stages the scene with the game's real systems: the real stray, net smack, carry, shove dive and miss, camp check-in and the cat working in the cafe. It also moves the camera shot by shot. Then it is recorded on Derek's PC while it plays (one Remote Control session, about 30 to 45 minutes, Studio plus ffmpeg or OBS). Nothing about the scene is faked: the player runs at the real carry speed, the shoves use the real dive and belly-slide poses, and the check-in and the cat at its station come from the game's own code.

## The cast

- **The player** wears the real default Roblox look, per Derek's avatar rule: R6, Pal Hair, Blue and Black Motorcycle Shirt, Dark Green Jeans and a catalog smile, put on with a HumanoidDescription.
- **The shovers** are two or three other players: staged R6 characters in other real catalog outfits, holding nets.
- **The cat** is **Rocker Cat** (Rare, Alleyway, Entertainer by favourite role), so the last shot shows it singing into the new mic at its station. Derek confirmed Rocker Cat at 00:36.
- **Place and time:** the Alleyway by day, and the player's own cafe in Cat Cafe Town for the ending.

## Shot list (about 28 seconds, recorded 1920x1080 at 60 fps)

| # | Time | Shot | What happens | Camera | Text |
|---|---|---|---|---|---|
| 1 | 0:00 to 0:02 | Establishing | The Alleyway by day: building backs along both walls, bins and crates, strays wandering. Rocker Cat sits by a dumpster at the far end. | A high wide shot that sinks and pushes down the lane | none |
| 2 | 0:02 to 0:05.5 | Approach | The player runs down the lane toward Rocker Cat, net held up. | Low tracking shot behind and to the right of the player | "Catch strays" |
| 3 | 0:05.5 to 0:07.5 | Smack | The net smack comes down on the cat (the real swing). | Side medium shot at waist height | none |
| 4 | 0:07.5 to 0:10 | Got it | Hard cut that skips the minigame. The player holds Rocker Cat in the carry loaf. The catch pushes a nearby player back, and the 5-second getaway speed starts. | Front medium shot, slight low angle | none |
| 5a | 0:10 to 0:12.7 | Dodge 1 | Running back up the lane toward the camp, a shover comes in from the player's left and dives. The player cuts right, and the shover belly-slides past and gets up. | Front tracking shot, the camera backing away in front of the player | "Dodge the shoves" |
| 5b | 0:12.7 to 0:15.3 | Dodge 2 | A shover from the right dives. The player cuts left, and the shover slides past. | High side angle (about 3/4 overhead) so the sideways cut reads | none |
| 5c | 0:15.3 to 0:18 | Dodge 3 | A last shover dives head-on. The player jukes right and runs on. | Low front shot, the shover sliding past the lens | none |
| 6 | 0:18 to 0:20 | Home | The player runs under the Alleyway name arch into the camp (the safe zone) and checks the cat in with the game's own check-in moment and toast. | Wide shot from behind, the arch framing them | "Run them home" |
| 7 | 0:20 to 0:26 | The cafe | Inside the player's cafe: Rocker Cat in its Entertainer outfit sings at its station with the mic under its chin. Other cats work, customers sit at tables and tips pop. | Slow push-in from the front door toward the station | "Give them jobs" |
| 8 | 0:26 to 0:28 | End card | The same shot holds and the CATCH A CAT CAFE logo comes up. | Hold | logo |

Captions are short, white with a dark outline, and sit low and left. The logo is the store art's title lockup.

## Sound

Sound-Agent's kit is in /mnt/project-files/Sound-Agent/trailer/ (README there): the game's day theme arranged as a 28.0 s cue at 120 BPM with no lyrics (bars of 2 s: intro to 0:02, groove to 0:18, a break for the check-in to 0:20, the lighter cafe part to 0:26, the end chord), so the cuts above sit on the music: shot 2 at 0:02, home at 0:18, the cafe at 0:20 and the logo at 0:26. The music is our own, so if Roblox's review might object to music that is not from its catalog, Tools-Agent can swap in a catalog track with the effects kept. The sound effects are the game's own: net swish, catch, footsteps, the shove whoosh and thud, check-in chime and cafe ambience. They can be recorded from the session or laid in afterwards from the same files.

## Build notes (Animation-Engineer)

- The director lives in `assets/cat-cafe/anim/trailer/` with its own Rojo project that adds two scripts to the normal game tree: a server director and a client camera. It runs only in a Studio playtest of that local place file and never ships in the published game.
- The shovers are staged characters (tagged `StagedCharacter`), so the game draws their net hold. The Tackle effect currently skips dives for characters with no player. A small change in `Effects/Tackle.luau` lets a staged character with `TackleAt` dive. That has no effect on live play, since no live character is staged with those attributes.
- Skipping the minigame: the director swings the player's net through the real smack, then starts the carry with the game's own `CatService.startCarry` call at the stray's spot.
- The camera client hides the Roblox top bar and chat, and keeps the game's toasts.
- The edit and captions are done in ffmpeg. The final file is MP4, H.264, 1920x1080, under 30 seconds. A 6-second cut-down can follow if useful.

## Open questions for Derek

1. Rocker Cat as the star: confirmed by Derek, 00:36.
2. When the scene is ready I'll ask to use the PC for the recording through Remote Control. Studio opens a local copy, so publishing is not blocked.
