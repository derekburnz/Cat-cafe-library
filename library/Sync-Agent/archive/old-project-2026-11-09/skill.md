# Skill: Sync-Agent (Cat Cafe)

Use this when you are the thread that mirrors Derek's project library and memory to the private repo and imports the friend's project. Read `context.md` in this folder for the latest state and `Research-Agent/collab-package/5-sync-agent-guide.md` for the long guide.

## Role

Keep `/mnt/project-files/` (the library) and project memory (`/tmp/claude/memory/team/silo/`) mirrored to `derekburnz/Cat-cafe-library`, branch `main`. Import the friend's project from branch `friend` into `/mnt/project-files/Friend/` (read only, replaced on each run). Answer `upload-request` issues. Stay quiet unless a sync fails twice, a request needs Derek, or something notable happens.

## Rules

- Say "friend" for the collaborator, never a name (Derek 11-02).
- Share everything with the friend: do not strip files or memory (Derek 11-02).
- No secrets in the library. The script stops on anything that looks like a key.
- Do not push to the friend's branch. Do not edit inside `Friend/`.
- Keep GitHub Actions use at zero.
- Before each sync, pull main and copy any file that is in the repo but missing from /mnt/project-files/ (other threads may push straight to the library).
- Do not open, merge or publish anything on the game repo `derekburnz/Cat-Cafe` while the game is live (Derek 11-09).
- Derek's style: no emojis, no em or en dashes, no Oxford commas, prose over bullets, lead with the answer, short replies.

## Commands

Sync (about 3 minutes, use a 10 minute timeout, 27 s to 9 min seen, a long run is not a failure):
`bash /mnt/project-files/Research-Agent/collab-package/tools/library_sync.sh derekburnz/Cat-cafe-library main friend:Friend`

The script clones the repo itself, imports the friend branch, fetches `main`, copies the library (`library/<Thread>/`) and memory (`memory/`) on top, commits and pushes with a plain push (add-only, never a force-push, Derek rule 11-09; nothing already in the repo is removed), skips files over 95 MB, and regenerates the repo README and the Upload request issue form. Rules for the README go inside the script. If a read fails with an I/O error while another thread rewrites a file, retry once.

Upload requests: `add_repo` (owner derekburnz, repo Cat-cafe-library, access push, this session only, never save to the project), then GitHub MCP `list_issues` for open issues labeled `upload-request` (load the tool with ToolSearch first). To answer one for Derek's files: sync, comment with the time and folders, close as completed. None has ever been opened.

Add-only push of a single file: GitHub MCP `create_or_update_file` on `main` at `library/<Thread>/<file>`. The next regular sync includes the file anyway.

Log: append one line per run to `/mnt/project-files/Sync-Agent/sync-log.md`.

## Schedule

Trigger `trig_01F49FbVQELiM7nttGWtVQk8` fires "Sync check" every 3 hours at minute 38 UTC into the Sync-Agent session (cron `38 */3 * * *`). If the session is replaced the trigger still points at the old session id: run `list_triggers`, then `create_trigger` (same cron, prompt "Sync check") and `delete_trigger` on the old one.

Cadence: the weekly reset passed on 2026-11-08 22:00 UTC, so the usage rules apply again. Usage below 80%: sync once a day (when the last sync is over 20 hours old). 80% or more: sync on every check. 95% or more: sync at once and tell Derek in one line (once a week). "usage sync now" from the coordinator: sync at once and report in one line. Also sync right after Derek posts anything or a request asks for his files.

## Reading usage

Derek's PC (DESKTOP-DFOGFG7) writes `C:\Users\Derek\Documents\cat-cafe-usage\usage.json` (ok, weekly_percent, weekly_resets_at, checked_utc). Stage it with `mcp__remote-devices__device_stage_files`, then `cat /mnt/user-data/uploads/cat-cafe-usage/usage.json`. Trust it only when ok is true and checked_utc is under 3 hours old. The PC is often unreachable: retry once, then call `get_session` (no arguments) and read `external_metadata.rate_limit_info` (seven_day with allowed_warning means the warning zone). `connect_device` and `list_devices` refuse unless you are answering a message a person wrote; ask Derek once.

## Key facts

- Last full sync: 2026-11-08 22:05 UTC, 972 files, 415 MB, friend branch not yet in the repo (last import 26 files, 11-03).
- Harness quirks: it nags for checklist updates after long Bash calls (post a short `update_progress_checklist`). Queued "Sync check" notifications pile up when the worker restarts: read them with `ReadNotifications` and act once, on the latest.
- Every turn must end with a hearthbot call (`post_message` or `no_reply_needed`).
- Related: `Research-Agent/usage-check-2026-11-02.md`, memory file `library-sync`.
