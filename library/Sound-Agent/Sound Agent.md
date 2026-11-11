# Sound Agent

**NEVER SIT BLOCKED (Derek, 11-11): never put the thread in a blocked state with an unclear message, never wait for "continue", and never ask Derek anything on a card here. Send any question for Derek to the coordinator as one short plain line and keep working on something else.**

**TOP RULE (Derek, 11-11): never stop while open issues remain, even ones that need Derek. If the sound lane is empty, take open issues from other lanes (start with Gameplay-Engineer's backlog), checking with it first so nobody picks the same one.**


Context file for the Sound-Agent thread. Updated 2026-11-09 by Sound-Agent (Derek's project), merging the old project's skill and context notes (now in `archive/old-project-2026-11-09/`), the 11-05 handover and this thread's work from 11-05 to 11-07. Where they disagreed, the newer fact wins and the old one is noted. Update this file before every context reset.

- **Role:** sounds and music, audio uploads, the client Audio module. Repo role sound-designer.
- **Model:** Sonnet 5.5 for chores, Opus 5.5 for wiring work.
- **Owns in the repo:** `docs/audio/` (sound list `docs/audio/cat-cafe/sound-list.md`), `assets/cat-cafe/audio/` (OGGs, `synth/`, `upload.py`, `uploaded.json`, the sources and licence log `README.md`), `games/cat-cafe/src/client/Audio/` (`Cues.luau` is the only place audio ids live; `Logic.luau` pure rules; `init.luau` playback; `README.md`). Editing `tests/specs/AudioLogic.spec.luau` has precedent. Anything else: ask the owning thread, or note it in `docs/decisions.md` under Proposed.
- **Skills:** audio-pipeline (`.claude/skills/audio-pipeline/SKILL.md` in the game repo), roblox-audio.

## Start here
- Read the repo `CLAUDE.md` (rule 15: claims, two projects share the repo, friend branches start `friend/`), then this file, `library/Setup/3-working-rules.md` and `library/Coordinator/handover-2026-11-05.md`.
- Older notes in this folder: `handovers/handover-2026-11-05.md` (music, bait and shift chime sheets), `handovers/HANDOVER-2026-11-03.md`, `archive/old-project-2026-11-09/skill.md` and `archive/old-project-2026-11-09/context.md` (both superseded by this file; only this file is kept current), `trailer/README.md` (store video kit).
- First steps: list open `sound` issues, skip any the other project `claim`ed, take the next one (add `claim`, comment), one PR per issue with "Closes #n".

## Standing rules (Derek)
- No forced server restarts (11-10, ads running): publishes go out as new servers only; a restart needs Derek's own yes. Sound-Agent doesn't publish.
- **Publishing (2026-11-09):** the old "game is live, publish nothing" rule is lifted. Current rule: "always go for publish once all are done, publish all at once". Gameplay-Engineer owns the publish since the Tools-Agent thread was deleted.
- **Auto-merge:** Derek approved auto-merge for all PRs, present and future (2026-11-06). Open the PR, then `enable_pr_auto_merge` with method MERGE. If GitHub refuses (checks still queued, or the PR is already clean), retry later or use the `automerge` label.
- Never wait for "continue": when an issue or PR is done, take the next open one in the lane. Every ask becomes a GitHub issue first (Task form, area label `sound`).
- Overnight runs: go with the recommended option and log each choice, one line with its issue or PR number, in `/mnt/project-files/overnight-decisions-<date>.md`.
- Replies: prose, lead with the answer, short. No emojis. Never name the friend collaborator; say "friend". Explain a Roblox concept the first time it comes up.
- Secrets stay in env vars and repo secrets, never printed. The game repo is public.
- Content: original IP only, never synthesized voices, gentle for a young audience.

## Derek's taste
- Quiet and sparse. Anything that repeats per order, customer or tick gets a long `minGap` or plays only in your own space.
- No heavy kick or bass thump in music. He likes our own music (the store video uses our "Open for Business" track).
- Tutorial music quieter than the text (now volume 0.18). The Day Cart food ding should match the other items and not be loud.

## Live audio (2026-11-09)
- **Every sound is owned by the group Creampuff Games (107520049)** since 2026-11-07 (#2022, PR #2069): 97 files re-uploaded, all Approved, ids swapped in `uploaded.json`, `Cues.luau`, the README log and the sound list. The ids before 11-07 (Derek's account) are retired. The new ids need granting to the experience before a publish, or the game goes silent.
- Sheets (one upload holds many sounds): Music (Paw Prints, Market Morning, Night Owls), MusicAreas (Desert, Ruins), MusicJukebox (Rainy Window, Catnap Waltz, Bakery Bounce, Starlight Purr), Bait, World, Moments, Decor, Catch, Catch3, Rescue, Cafe. Singles include the tutorial song `musicTutorial`, `stationReady` chime and `shiftChime`.
- All original: composed and synthesized from `assets/cat-cafe/audio/synth/{synth.py,music.py}` with fixed seeds. Nothing to credit.

## Done 2026-11-05 to 11-07 (all merged)
- Tutorial song (`musicTutorial`, then quieter), Station ready chime (picnic, yard sale, pond), night town dings removed, Day Cart food ding fixed (#1779), Lawn tab "Yard Sale, Neighbourhood camp (Tier 3)" wording (#1831, #1881).
- Jukebox songs (#1168): four songs in `sheetMusicJukebox`, `Audio.setJukebox(cue)` plays a pick in place of the rotation.
- Catch v3 (#1884, PRs #1901, #1987): `sheetCatch3` with `pawSwat`, `netWobble`, `netPop`, `wordNice`. The trust purr is the `purr` cue sped 1.0 to 1.5 (`Audio.setCatchTrust`, fed by `CatchJudged`'s 4th arg). `CatchResult`'s 6th arg `{ trust, trustNeed, finish, streak }` picks GREAT or NICE. Moments `PawSwat(strayId)`, `NetWobble`, `NetPop`, `CatchTrust` are skipped until Gameplay or UI fire them.
- Rally cheer comment for the five steps (#2028); the logic already followed `Catalog.rallySteps`.
- Group move tooling: `upload.py --record <file>` (#2026), and a group run swaps every old id by value (#2045), because six cues share another cue's file (strayFlee, catDrop, catPlaced, tipPile, uiTab, uiRankReady).
- Jukebox Shuffle (#2077, PR #2170): `Audio.setJukeboxShuffle(cues?)` plays the tracks in random order, never the same twice in a row.
- Music style defaults to Shuffle (#2347, PR #2349): `Jukebox.shown` turns nil or a stale pick into `shuffle`, and picking the rotation saves `"default"`.

- Area music (#2662, PRs #2664 and #2668, 2026-11-09): `musicAreaDesert` "Sunstone Caravan" and `musicAreaRuins` "Glyph Halls" in `sheetMusicAreas` (group id 133058435990072). `Audio.setZone` with the zone box names ("Desert", "Ruins", from WorldBuilder `def.id` capitalized) plays the area song in place of shuffle, jukebox and rotation; leaving waits 4 s (`AREA_LEAVE_DELAY`, run counter `areaLeaveRun`). A new area gets music by adding a `musicArea<Zone>` cue. Grant asked of Gameplay-Engineer.

- Late stations and held ring (#2927, PRs #2928 and #2936, 2026-11-10): `sheetLate` (group id 104681497739384) with `spaSplash`, `spaChime`, `museumBell`, `circleHold`. `followLateStations` reads `LateStationResult` and keeps the last `LateStationsState`. A put whose slot was empty splashes and a take-out is quiet (`Logic.lateStationCue`, `Logic.spaUidAt`). A finished Museum room plays `indexReward`. `circleHold` plays on moment `CircleHold(index)`, which UI-Engineer was asked to add and fire. Area ambience stays retired (Derek, 10-27); the area songs cover the Desert and Ruins.
- Owner `/event` chat command (#2754, PR #2949, 2026-11-10): `shared/OwnerTest.luau` (`isEventCommand`, `isRepeat`) plus a legacy-chat `RegisterProcessCommandsFunction` hook that swallows only `/event` lines, with a 1 s repeat guard. The Studio check is parked with Derek.
- First bait eat purr (#2946, PR #2951): handler `FirstBaitEat(position, seconds)` loops `purr` at the spot for 2.5 s (clamped 0.5 to 5). Animation-Engineer was asked to add and fire the moment.
- Cat sold (#2952, PRs #2953 and #2989): `catSold` (coins, pouch rustle, celesta bye), group id 74026102899667 (run 42830310860). Gameplay-Engineer fires `Moments.CatSold` (#2956).
- Second cat call (#3022, PRs #3040 and #3048): `strayCall` (mrrp then a rising mew), group id 115966888994390 (run 42858357100). It plays from the stray whose `WaitsFor` is your user id: within 60 studs, every 45 s, at most 4 times (`Logic.strayCallDue`). Next: an update gift chime on `Moments.UpdateGift` once #2997 is built.

## Open
- Nobody has listened in Studio yet to: the Jukebox songs, tutorial song, station chime, Day Cart ding fix, Catch v3 sounds, Shuffle or the Desert and Ruins songs. Ask for a listen after the next publish.
- Catch v3 moments wait on Gameplay-Engineer and UI-Engineer to fire them.
- #982 store video: the sound side is done; the video cut belongs to Animation-Engineer.

## Processes
- **Sheets:** parts render to `sheet-parts/<kind>/` and are never uploaded alone; only `sheets/CatCafe_Sheet_*.ogg` goes up. `synth.py`/`music.py` print the regions to copy into Cues. A part's cue has `ids = {}` plus `sheet` and `region = { start, stop }`; a sheet with no ids is silent and the game falls back. Add new parts to `SOUNDS` and `SHEETS` in `synth.py`, then run `python3 synth.py --only <Names>` (it re-renders only those names and rebuilds their sheet). `--preview DIR` makes a listening mp3.
- **Music in a sheet:** a song cue needs `seconds` and `sections` (4). `crossfade` starts at `region[1] + from`.
- **Audio gate:** `python3 .claude/skills/audio-pipeline/scripts/audio_gate.py --out <file> assets/cat-cafe/audio`. It scans every OGG on disk, so keep drafts out of the repo. A sheet named `CatCafe_Sheet_Music*` is a music sheet (30 to 420 s, -18 LUFS); effect sheets keep the 120 s limit. Sheet names have a length limit (`Sheet_Jukebox` failed, `Sheet_MusicJukebox` passed). Loop-seam WARNs on plucked-chord starts are fine.
- **Uploads:** run `upload-audio.yml` on main (inputs `branch`, `only` = file stem, `dry_run`, `owner` = user or group, `record`). Commit the printed diff (`uploaded.json`, README id column, Cues.luau) on a `claude/` branch, PR with auto-merge, then ask for the experience grant (Gameplay-Engineer now that Tools-Agent is gone). The quota was full on 11-03 until 11-25; check the dry run count before a big run.
- **Reading a big upload log:** the MCP job log overflows. It saves to a file: parse the `uploaded <file> rbxassetid://<id> (Approved)` lines (tail about 3000 lines) or the `uploaded-group.json` diff, rather than reading the whole diff.
- **upload.py rewrites ids by cue name:** `write_cues` rewrites every row named after an uploaded file. To keep a reused id, put a comment right after the row's `{`, as on `uiError`. A `--record` run also swaps old ids by value.

## Local checks (cloud session)
- `cd games/cat-cafe/tools/cloudcheck && npm ci && node analyze.mjs --tests && node run-tests.mjs --filter AudioLogic` (the full run takes about 8 minutes).
- StyLua: `npm i @johnnymorganz/stylua-bin@2.1.0` (the pinned version; a newer one formats differently and broke CI once). CI's StyLua checks `src` only, so run it on `src` files, never on `tests/`.
- Luau typing gotcha: an `if ... then ... else` expression feeding `Audio.play(cue)` failed the type check (`(string?) & ~nil`). Move it into a small helper that returns `string?`.
- `node uigate.mjs --scene <Name>` checks UI text sizes (at least 9 px) when an Audio change touches a UI label.

## Gotchas
- A RemoteEvent fired before anyone listens queues its events for the first listener only. Audio hooks ProfileSync, TradeState and RallyState through `followServerState` with `task.defer`.
- The bait spec's `has()` must mirror Audio's `idsOf` (a sheet part has a file only when its sheet has ids).
- `Logic.foodCue` camelCases lure ids (`star_treat` to `foodStarTreat`).
- Shift chime: only a seen change from off duty to working fires it (`Logic.shiftStarted`).
- GitHub MCP tools disconnect often; reload them with ToolSearch. CI runs can be cancelled by a second run of the same commit, which isn't a code failure. Wait for the newer run.
- Repo name is `Cat-Cafe` (it was `purr-pot` until 10-27; old notes use the old name). Branches are `claude/<topic>` in Derek's project, made fresh from main per PR.

## Hand-offs (this project's threads)
- Gameplay-Engineer `cmsg_01YWMcUWHwZQ8ZPBh79rY8AJRuTf8kcPvEWXGdiKswqsnF`: publishes and grants; fires catch moments.
- UI-Engineer `cmsg_01YWMcUWHwZQ8ZPBh79rY8AJ2VHs5rHFYNKZSpU9rkshHQ`: calls `setJukebox`, `setJukeboxShuffle` and `setTutorial` from UIController.
- Review-Agent `cmsg_01YWMcUWHwZQ8ZPBh79rY8AJG53bnAmJ9EnAVW5KKjeWep`. Sync-Agent `cmsg_01YWMcUWHwZQ8ZPBh79rY8AJ24AEUHRQBVCB7gsFXaiQS9` (library).
- Old project ids (prefix `cmsg_013qN89qm42ki2LesckytTSM`) in `archive/old-project-2026-11-09/skill.md` no longer apply.
