# Sound-Agent handoff, paused 2026-11-11 12:25 UTC (Derek: pause while GitHub suspension is sorted out)

No GitHub calls, pushes or retries until the coordinator says resume. This note is local only.

## Open PRs (all auto-merge on, merge when checks pass)
- #3265 Rummage Bin prize and Golden find sounds from existing cues (branch claude/sound-rummage-golden).
- #3267 Console: soft tick when the gamepad selection moves between buttons (claude/sound-gamepad-focus). Cue uiFocus reuses the uiTab file.
- #3270 Station reveal fanfare on Moments.StationReveal (claude/sound-station-reveal). New file CatCafe_Sfx_StationReveal.ogg; the cue plays the indexReward id until uploaded.

## To do on resume
1. Check #3265, #3267 and #3270 merged (merge main into the branch if "dirty" or if main's check was red for an unrelated reason).
2. After #3270 merges: run upload-audio.yml on main with {only: "CatCafe_Sfx_StationReveal", owner: "group", dry_run: "false", record: "uploaded.json"}, wait, read the id from the job log, then on a fresh claude/ branch put the id in uploaded.json, the README id column (row stationReveal) and Cues.luau (stationReveal ids, replacing the indexReward id), PR with auto-merge.
3. Tell Gameplay-Engineer the new group ids (strayCall 115966888994390, catSold 74026102899667, arcadeStart 106809535338101, arcadeMilestone 123235784633608, arcadeEnd 102143051757899, plus stationReveal) need the experience grant at the next publish (new servers only, no forced restarts).
4. Keep sweeping merged features for silent spots; take open issues from other lanes (Gameplay-Engineer owns #2912, #3022, #3253; VFX-Agent #2913; Laptop-Tester #2996; Animation-Engineer #2687; leave #3033).
5. #3232: Home video with music is in the Library at Sound-Agent/video/CatCafe_HomeVideo_WithMusic_27s.mp4; Derek or a PC session uploads it in Creator Hub (Roblox has no API for videos).
6. Library note "Sound Agent.md" has the top rules and everything through #3022. Add: arcade (#3062, PRs #3244 and #3258), update gift and Golden find toasts (Logic.toastJingle), Rummage prize (Logic.rummageCue), gamepad focus tick (Logic.focusTick), station reveal, main's type-check fix (#3249).

## Facts worth keeping
- Upload workflow `only` must be the exact file stem; a prefix uploads nothing. Concurrent runs can cancel each other, so run one at a time.
- `Logic.speed(pitch, step, roll)` step is a scale index, not a semitone count.
- Audio.bindMoments skips moments that do not exist, so handlers can land before the moment does.
