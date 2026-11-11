# Sound-Agent HANDOFF (2026-11-11, project handed to a fresh one)

Read `library/Sound-Agent/Sound Agent.md` first (cues, ids, processes, gotchas). This file is only what is open now.

## Audio assets
- Synth sources: `assets/cat-cafe/audio/synth/synth.py` (SOUNDS and SHEETS). Files and license log: `assets/cat-cafe/audio/` (README id column, `uploaded.json`). Client code: `games/cat-cafe/src/client/Audio/` (`Cues.luau` is the only place asset ids live; `Logic.luau` pure rules; `init.luau` wiring; spec `tests/specs/AudioLogic.spec.luau`).
- Group ids uploaded 11-11 and granted by publish 2105 (new servers only): strayCall 115966888994390, catSold 74026102899667, arcadeStart 106809535338101, arcadeMilestone 123235784633608, arcadeEnd 102143051757899, sheetLate 104681497739384.

## Pipeline (short)
1. Add the sound to `SOUNDS`/`SHEETS`, run `python3 synth.py --only <Names>`, run the audio gate (`python3 .claude/skills/audio-pipeline/scripts/audio_gate.py --out <f> assets/cat-cafe/audio`).
2. Wire the cue in `Cues.luau`, a handler in `init.luau` (use an existing moment or a Toast match), a spec in `AudioLogic.spec.luau`. Checks: cloudcheck `node analyze.mjs --tests && node run-tests.mjs --filter AudioLogic`; StyLua on `src` only.
3. After merge: run `upload-audio.yml` on main with `only` = exact file stem, `owner` group, `dry_run` false, `record` uploaded.json; one run at a time (a prefix uploads nothing). Read the id from the job log, put it in `uploaded.json`, README and `Cues.luau` on a fresh `claude/` branch, PR with auto-merge. The next publish's grant step shares the id with the experience (Gameplay-Engineer owns publishing).
4. Rules in force: no forced server restarts (new servers only); do not arm auto-merge during a merge freeze; throttle GitHub calls.

## Still open
- PR #3267 (gamepad focus tick) and #3270 (station reveal fanfare) were open at hand-off. Both branches were merged with main at 17:30 UTC (conflicts resolved, AudioLogic 101 and 100 tests pass, StyLua ok), auto-merge is armed, and they merge when CI passes. If either shows conflicts again, merge main into it (`claude/sound-gamepad-focus`, `claude/sound-station-reveal`) and re-run the spec. #3265 merged.
- After #3270 merges: upload `CatCafe_Sfx_StationReveal`, then a PR putting its id in `uploaded.json`, README row `stationReveal` and the `stationReveal` cue (replacing the indexReward id).
- #3232 Home video with music: `Animation-Engineer/video/CatCafe_HomeVideo_WithMusic_v2_27s.mp4` must be uploaded in Creator Hub by Derek or a PC session (no API for videos). Close #3232 after.
- #3295 (sheetLate "no permission" on old servers) is closed; reopen only if a server started after 11-11 13:43 UTC shows it.
- Nobody has listened in Studio to the Jukebox songs, tutorial song, station chime, Catch v3 sounds, Desert and Ruins songs. Ask for a listen after the next publish.
- Upgrade pulse stays silent on purpose.
