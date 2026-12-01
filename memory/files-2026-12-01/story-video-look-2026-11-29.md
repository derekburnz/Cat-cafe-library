---
name: story-video-look-2026-11-29
description: Derek's Nov 29 rules for story/trend videos - cozy default character, 0.5 s lead-in before the voice, louder voice
metadata:
  type: feedback
---
Derek, Nov 29 18:10 to 18:14 UTC, for ALL upcoming story/trend videos:
1. New default "Me" character: chars.cozy_me() (green Christmas jumper with cream band and red diamonds, cream paw on chest, red scarf, red cat-ear beanie with cream cuff, navy pants, "cozy" face, simple style since Derek Nov 29 23:37 UTC: small dark oval eyes, heavy lid line for bored, ^ ^ with a red open smile for joy, NO blush; the expression changes with the line). rbx/v4.py me() now returns it. Preview: Growth-Agent/story-kit-v3/cozy-me-preview.png.
2. Half a second before the voice starts: the assemble scripts hold the first frame 0.5 s (tpad) and delay voice+sfx 500 ms; music starts at 0.
3. Voice slightly louder: acompressor (threshold 0.25, ratio 2.5, makeup 2.0) on the voice+sfx track, music 0.55 -> 0.5.
**Why:** Derek said the default character looked plain, the "In this town" opener started too fast to hear, and the voice was too quiet.
**How to apply:** use scr/assemble.sh / assemble_sg.sh (copies in story-kit-v3/src/scr/) and cozy_me for every new video. After Jan 3 the Christmas jumper may need a non-holiday variant (ask nobody; pick one).
Related: [[story-voice-voicebox-2026-11-27]]
Nov 29 19:15 UTC: rendered Growth-Agent/story-videos-xmas-2026-11-26/rainbow-coat-cozy.mp4 and snow-globe-launch-cozy.mp4 (repo commit 05b73bb5). They come out about -11 LUFS, up from -15. rainbow-coat-cozy is swapped into all 3 Buffer posts for Mon Nov 30 at 4 PM ET (IG, TikTok, YT). Snow globe launch had already posted at 12 PM Sun, so its cozy copy is a spare.
Nov 30 00:15 UTC: Derek said the face was off (no blush, the faces should change like the trend creator's character). Made a new simple cozy face atlas (make_faces_layered.py, "simple" style) and removed the 3D blush. rainbow-coat-cozy2.mp4 (commit ac47f794) is now in all 3 Mon 4 PM ET Buffer posts. Face sheet: Growth-Agent/story-kit-v3/cozy-me-faces.png.
Nov 30 01:15 UTC: Derek wants richer worlds ("set the tone", like other in-this-town videos). Shots now stand inside the game's own zone sets via cb.place("CatCafe_<Zone>_Set", offset). The zone() helper is in rainbow_coat/shots.py (copy: story-kit-v3/src/rainbow_coat_shots.py). It has: stages Castle (18,78), Desert (8,96), Ruins (-22,12); a deep blue W.sky; sun 4.3; a shadowless fill; AgX Punchy at +0.4 exposure; a cloud_field; 6 idle townies; and it hides small props within 8 of the stage. rainbow-coat-world.mp4 (commit bebff563, voice +4 st) is in all 3 Mon 4 PM Buffer posts. Reuse zone() for every new video.
