# Store page video, 2026-11-09 (#977): ads option only

**Not for the store page.** Derek picked the Laptop-Tester recording for the Home video and is directing its re-record (Woods, the cafe close-up, then a zoom out). Roblox's Home video rules ban on-screen text, captions, title cards and voice-over, so this cut's captions and end card would be rejected. Keep it as an option for ads.

`CatCafe_StoreVideo_28s_2026-11-09.mp4`: 28.0 s, 1920x1080, 30 fps, H.264 High, AAC 48 kHz stereo, about 12 MB, -14.8 LUFS. Contact sheet (one frame a second) beside it.

Source: Desktop-Tester's core-loop take (`/mnt/project-files/Laptop-Tester/video/core-loop-home-video-2026-11-09.mp4`, 27.5 s, build main 1a4c79b8). Real gameplay with the HUD on, hard cuts as recorded. The last frame holds 0.5 s to reach 28 s.

## What the cut adds
- Music: Sound-Agent's "Open for Business" (`CatCafe_Trailer_Music_28s.wav`, our own, 120 BPM, no lyrics). The break at 18 to 20 s falls on the run under the Desert arch, the cafe section starts as the Mythical reveal lands, and the end chord sits under the logo.
- Game sounds from Sound-Agent's kit at their in-game volumes: net swing 7.0 s, smack 7.4 s, catch sparkle 14.6 s (PURRFECT), carry pick-up 14.85 s, camp check-in 19.9 s, cafe bed from 22.9 s.
- Three short captions that only describe gameplay: "Catch strays" (6.0 to 9.6 s), "Run them home" (16.4 to 19.6 s), "Give them jobs" (23.2 to 25.9 s).
- End card 26 to 28 s: the cafe shot dims and "CATCH A CAT CAFE" fades in (Inter Display Black; there is no title lockup file yet, so this is text).

## Against Roblox's store video rules
Real in-game footage, under 30 s, no voice-over, no lyrics, no ad claims, rare gameplay captions plus our name. The one open question is the music: it is ours, not from Roblox's catalog. Sound-Agent's reading is that the catalog rule is about licensing, so our own track is fine; if Derek doesn't want to risk one of the 3 uploads a month on that, swap in a catalog track (edit `cut.sh`, input 1).

## Not in it
No shove dodges and no second player (solo Studio take). The star is a Mythical Sphinx in the Desert, not Rocker Cat in the Alleyway as the 11-03 storyboard planned.

Rebuild: `./cut.sh out.mp4` (needs ffmpeg, the take above and the library's `Sound-Agent/trailer/` kit).
