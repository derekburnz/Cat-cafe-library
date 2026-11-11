# Store video sound kit (2026-11-03)

This kit was made by Sound-Agent for Animation-Engineer's 28 second store video (storyboard in `Animation-Engineer/trailer/storyboard.md`). Every file is 48 kHz, 16 bit WAV. All of them are ours: the license log in `assets/cat-cafe/audio/README.md` lists every game sound as "original (Cat Cafe)", synthesized by our scripts. Nothing here comes from the Creator Store, Freesound or any other outside source, and nothing has lyrics or a voice.

## Music

`CatCafe_Trailer_Music_28s.wav` (with an `.mp3` preview beside it) is "Open for Business", the game's own day theme (DayA), arranged as an upbeat cue at 120 BPM with no lyrics. It is stereo at about -16 LUFS with peaks at -2.6 dBFS, and it ends on its own at 28.0 s. The source is `assets/cat-cafe/audio/synth/trailer.py`, and the same file comes out on every run.

At 120 BPM a bar is exactly 2 s, so each section starts on an even second and the edit can cut to it:

| Time | Section | Shots |
|---|---|---|
| 0 to 2 s | intro: piano, shaker and a cymbal swell into the groove | 1 |
| 2 to 18 s | the groove with the tune; a glockenspiel joins at 10 s | 2 to 5c |
| 18 to 20 s | a break: two stop hits, then a snare build, leaving room for the check-in sound | 6 |
| 20 to 26 s | the cafe: brushes and the tune on a music box, warmer and lighter | 7 |
| 26 to 28 s | the end chord and a glockenspiel sparkle for the logo | 8 |

The storyboard has shot 2 at 0:03 and the arrival home at 0:17. Moving those to 0:02 and 0:18 lines them up with the music. Shots 7 and 8 already land on 0:20 and 0:26.

**May it go in a video uploaded to Roblox? Yes, as far as rights go: we composed and synthesized it.** Roblox's page says only that videos "can contain music from Roblox's catalog as governed by Roblox's internal licensing arrangements" and forbids "music with lyrics" and voice-overs ([Creator Hub, thumbnails](https://create.roblox.com/docs/production/publishing/thumbnails)). It does not mention a creator's own music. I read the rule as a licensing rule, and we own this track outright. If Derek doesn't want to risk one of the 3 uploads a month on that reading, Tools-Agent can swap in a Roblox catalog music track (Creator Store, Audio, Music, by Roblox). The SFX below stay the same either way.

## Sound effects (`sfx/`)

These are the files the game plays, decoded from the uploaded OGGs. "In game" is the cue volume the game plays them at, a starting point for the mix.

| File | What it is | In game | Where in the video | Video OK |
|---|---|---|---|---|
| `CatCafe_Sfx_NetSwing.wav` | the net's whoosh | 0.8 | shot 3, just before the smack | yes |
| `CatCafe_Sfx_NetSmack.wav` | the net slapping down (mesh, padded thump, hoop tap) | 0.6 | shot 3, as the net lands | yes |
| `CatCafe_Sfx_CatchSparkle.wav` | the catch sparkle | 0.8 | shot 4, on the cut to "Got it" | yes |
| `CatCafe_Sfx_CatPickUp.wav` | a carry starts | 0.6 | shot 4, just after the sparkle | yes |
| `CatCafe_Sfx_Getaway.wav` | the catch pushing the crowd back | 0.7 | shot 4, as the nearby player is pushed | yes |
| `CatCafe_Sfx_TackleLunge.wav` | the shove dive's whoosh | 0.6 | shots 5a to 5c, as each shover dives | yes |
| `CatCafe_Sfx_TackleMiss.wav` | belly flop, skid and "bonk bonk" (the thud) | 0.7 | shots 5a to 5c, as each shover slides past | yes |
| `CatCafe_Sfx_Shove.wav` | a shove that lands (not needed, since every dive misses) | 0.7 | spare | yes |
| `CatCafe_Sfx_CampCheckIn.wav` | a cat banked at a camp, the check-in in the storyboard | 0.5 | shot 6, at the check-in toast | yes |
| `CatCafe_Sfx_CheckInBell.wav` | the cafe door bell (the cafe check-in) | 0.7 | spare | yes |
| `CatCafe_Sfx_CarryPurr.wav` | the purr while carrying, a 2.6 s loop | 0.33 | optional, very low under shots 4 to 6 | yes |
| `CatCafe_Trailer_CafeBed_8s.wav` | the cafe for shots 7 and 8, built from the game's own cafe sounds: a working cat's purr, the espresso pour, the order ding, plate clinks, tip coin pops and the till bag | mixed at game volumes | 0:20 to 0:28 | yes |

There is no cafe ambience bed in the game: Derek replaced the ambience with music on 2026-10-27. So `CafeBed` is what a cafe sounds like in game today, apart from the music. Footsteps are Roblox's default character sounds, not ours, and are best taken from the recording itself. They are part of the game's real audio, so they are fine in the video.

## Reference mix

`CatCafe_Trailer_ReferenceMix_28s.mp3` is the music at -5 dB with every effect placed at the storyboard times. It shows the intended balance and is not for upload. Here is where each effect goes:

- 6.15 s: net swing.
- 6.4 s: smack.
- 8.0 s: sparkle, pick up and getaway.
- Each dodge: a lunge, then the miss 0.35 s later, at 10.6 s, 13.1 s and 15.5 s.
- 18.5 s: camp check-in, in the music's break.
- 20 s: the cafe bed.
