---
name: cat-cafe-store-video-audio
description: Sound kit for the 28 s Roblox store page video (music, SFX WAVs, license answer) and Roblox's music rule for videos, 2026-11-03
metadata:
  type: project
  modified: 2026-11-03T00:20:07.107Z
---

2026-11-03, Animation-Engineer asked for the store video's sound (storyboard Animation-Engineer/trailer/storyboard.md). Kit in /mnt/project-files/Sound-Agent/trailer/ (README.md has the table):
- CatCafe_Trailer_Music_28s.wav: the DayA theme as an upbeat cue at 120 BPM (bar = 2 s; intro 0-2, groove 2-18, break 18-20 for the check-in, cafe 20-26, end chord 26-28), rendered by assets/cat-cafe/audio/synth/trailer.py (PR #925). Not uploaded, not in the game.
- sfx/: the game's own NetSwing, NetSmack, CatchSparkle, CatPickUp, Getaway, TackleLunge, TackleMiss, Shove, CampCheckIn, CheckInBell, CarryPurr as 48 kHz WAV, plus CatCafe_Trailer_CafeBed_8s.wav mixed from game cafe sounds (no ambience bed in game since 10-27).
- License: every file ours ("original (Cat Cafe)" in the sources log), so yes for video. Footsteps are Roblox default sounds, taken from the recording.

Roblox's rule (Creator Hub thumbnails page): videos "can contain music from Roblox's catalog as governed by Roblox's internal licensing arrangements"; no lyrics, voice-over or narration. It does not mention a creator's own music. Our reading: own music is fine; the fallback is a Roblox catalog track via Tools-Agent if Derek won't risk one of the 3 uploads a month.

**Why:** Derek's store video needs authentic footage and cleared audio.
**How to apply:** reuse this kit for later cut-downs; rerun trailer.py for a new length or timing. See [[cat-cafe-audio]], [[cat-cafe-store-art]].
