---
name: cat-cafe-store-video
description: Store page gameplay video (Derek 11-03): in-game trailer director, PR #926, recording plan, music kit, Rocker Cat star
metadata:
  type: project
  modified: 2026-11-03T01:20:00.000Z
---

Derek 2026-11-03 00:04 asked for a gameplay video for the store page: the player catches a cat, the minigame is skipped, the player dodges 2 or 3 divers on the way home, then the cat is shown working in the cafe. Store videos and thumbnail videos are the same thing: they go in the thumbnail gallery, up to 30 s, real in-game footage only, 3 uploads a month (rejected ones count).

Animation-Engineer owns it. Storyboard: /mnt/project-files/Animation-Engineer/trailer/storyboard.md (28 s, cuts on Sound-Agent's 120 BPM cue: 0:02 approach, 0:18 home, 0:20 cafe, 0:26 logo). Star: Rocker Cat (tortie); Derek confirmed 00:36. Sound kit: /mnt/project-files/Sound-Agent/trailer/ (own music, no lyrics; caveat that Roblox only names catalog music).

The director is in PR #926, in assets/cat-cafe/anim/trailer/ (trailer.project.json, TrailerDirector.server.luau, TrailerCamera.client.luau, TrailerConfig.luau, README). It runs only in a Studio playtest of the Rojo-built local place and refuses to run if DataService.saves() is true. Keys: T starts a take, R re-stages. Tackle.luau: StagedCharacter + StagedTackle=true dives like a player who missed.

Recording: Derek OK'd (00:45) a Remote Control session on his PC AFTER QA-Planner's walk-through; I asked QA-Planner to ping me when it is done. Then edit in ffmpeg (1920x1080 MP4 under 30 s, captions "Catch strays", "Dodge the shoves", "Run them home", "Give them jobs", logo) and hand to Tools-Agent for upload (Creator Dashboard, Places > Thumbnails/Videos).

ON HOLD (Derek 00:59): record only when Derek says the build is ready, lots of fixes first. Director merged in PR #926 (11-03 01:11). Tracking issue #977 on derekburnz/Cat-Cafe. Depends on carry fix #951/#952.

**Why:** popular games have a gameplay video in the gallery (Derek).
**How to apply:** don't re-render in Blender (rejected as artificial visuals). Tune in TrailerConfig. Use the player's real avatar per [[cat-cafe-store-art]].
