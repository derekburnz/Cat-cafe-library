---
name: cat-cafe-audio-quiet
description: Derek's 2026-11-03 sound feedback (music too repetitive, cafe too noisy, dings too loud) and what Sound-Agent changed; GitHub issues #978 #980 #981 #982 #983, PR #995
metadata:
  type: feedback
  modified: 2026-11-03T01:29:50.666Z
---

2026-11-03 01:04 to 01:26, playtest of v171, Derek on sound:
- "in game music is a little too repetitive and too long add more tracks it changes between etc"
- "Plate noises and eating noises too loud honestly not even needed"; "too much random ambient noises in the cafe, and ding's are too loud and too often I think its the money pop up dings"
- "The noise of hittin a button you can't click is also a little loud and change it to something less annoying"
- "the cat cafe bait and claim re-use ding is way too loud"
- New song drafts: "the random thumping or beat keeping the rythm is a little overpowering and loud but the actual tracks are good"
- Chose "Write our own songs" (no catalog music). Likes the 28 s store video track ("pretty good"), so the video uses our own music.

What changed (PR #995, closes #978 and #981):
- Music: no loops. Each play = 2 of 4 sections from a random section, fade, 15 to 30 s quiet, then another song of the phase, never the same twice in a row (Logic.songsFor, nextSong, songPlay). Dusk/dawn: fade, sting, new song from its top. Music cues carry `seconds` and `sections`.
- Cafe: only your own cafe sounds (Logic.ownPlot). orderPour, trayClink, tipSweep play nothing; orderDing own cafe only, minGap 2, 0.3; coinPop 0.2, minGap 4, 1 voice; WorkingCat purr max 1; foodDealer/baitArrive/baitLetGo/offlineClaim halved; uiError reuses the uiTab file at 0.8 speed, 0.45 (a comment after the row's brace stops upload.py write_cues writing the old id back).
- New songs (#980): Paw Prints (DayC), Market Morning (DayD), Night Owls (NightB) in synth/music.py, kick drum removed; Derek OK'd them 02:27 ("ok looks good"). Files only in /mnt/project-files/Sound-Agent/music-drafts-2026-11-03/, not in the repo, not uploaded: one sheet upload after 2026-11-25 or Derek's ID verification, then a PlaybackRegion player.
- PR #1003 merged: cannon cues read Config.CannonCloudsAt (2.0) and CannonTouchdownAt (3.5) via Logic.cannonBeats, fallbacks 1.4 and CannonLaunchSeconds.
- Open issues: #982 store video (own track, Animation-Engineer cuts), #983 own bait/claim files after 11-25 (optional).

**Why:** Derek hears the game as too busy and too loud; repeated loud or frequent sounds annoy him.
**How to apply:** default new sounds quiet and sparse; anything that repeats per order, per customer or per tick needs a long minGap or plays only in your own space. No heavy kick or sub thump in music. Work from GitHub issues (claim label) since 11-03. See [[cat-cafe-audio]], [[cat-cafe-audio-upload]], [[cat-cafe-store-video-audio]].
