---
name: cat-cafe-audio-upload
description: How Cat Cafe audio gets uploaded: GitHub Actions upload-audio.yml with the repo key (default since 2026-10-27 23:00), laptop SecretStore fallback, and how the ids get committed
metadata:
  type: reference
  modified: 2026-11-02T09:20:00.000Z
---

DEFAULT since 2026-10-27 23:00: the upload-audio workflow (Tools-Agent, #361). Call actions_run_trigger run_workflow, workflow upload-audio.yml, ref main, inputs {branch: "<audio branch>"} (optional only, dry_run). It runs MAIN's upload.py on the branch's sounds with ROBLOX_PUBLISH_KEY (assets Read/Write), creator 40908216, and pushes nothing; the job log prints "uploaded <file> rbxassetid://..." lines and the diff. Commit those ids on the branch: add them to uploaded.json, then call upload.write_cues and write_log from the branch's upload.py, then stylua. First run 40598934462 uploaded 8 files in 30 s. Gotchas: an upload.py change must reach main before a run uses it; write_cues only matches rows written `<cue> = {` then `ids = ` (put a row's comment after its closing brace). Quota: 100 audio uploads per 30 days on an unverified account; ALL 100 used since 2026-10-26 (2026-11-02 19:13, run 41507899379 uploaded the Cafe sheet on Derek's OK; NONE left until the 30-day window starts rolling off from 2026-11-25; until then reuse uploaded files or regions). ID verification lifts it to 2,000 per 30 days (Derek needs ID for the under-16 unlock anyway). Since 2026-11-01 small batches go in sound sheets (one upload each, [[cat-cafe-audio-sheets]]).

Fallback (laptop): upload.py from the repo root of Derek's clone (Documents\cat-cafe on LAPTOP-CPTIHNGV; upload worktree Documents\cat-cafe-upload, detached at origin/main, so start with `git fetch origin; git checkout --detach origin/main` there), in one PowerShell window:
`$env:ROBLOX_API_KEY = Get-Secret ROBLOX_API_KEY -AsPlainText`
`$env:ROBLOX_CREATOR_USER_ID = "40908216"`
`python assets/cat-cafe/audio/upload.py`
A variable lasts only for its window. User id 257335 gives 403. The SecretStore vault needs a password, so Derek runs it himself; the easy path is Derek pasting the upload output and a cloud thread writing the ids (as in PR #338). After a folder rename run `git worktree repair ..\cat-cafe-upload` from the clone. The laptop's auto mode refuses `git merge --abort` and `git reset --hard`; give Derek those lines. The key never goes in chat, a log or the repo.

Load check without Studio MCP: /mnt/project-files/Sound-Agent/audio-id-check.luau (ids inline, ContentProvider:PreloadAsync, prints "N of M load"), pasted into Studio's command bar (Window > Script > Command Bar); regenerate it from uploaded.json after an upload.

**Why:** the upload used to need Derek's laptop and cost round trips.
**How to apply:** run the workflow on the audio branch; use the laptop only if the workflow or its key fails. See [[cat-cafe-audio]].
