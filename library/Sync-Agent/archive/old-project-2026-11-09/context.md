# Sync-Agent context (for a fresh session)

Written 2026-11-04 15:10 UTC by the first Sync-Agent session. A new session can carry on from this file alone. Read also the memory file `library-sync` (in project memory) and the guide `/mnt/project-files/Research-Agent/collab-package/5-sync-agent-guide.md`.

## Job

Keep Derek's project library and memory mirrored to the private repo `derekburnz/Cat-cafe-library` (branch `main`), and import the friend's project from branch `friend` into `/mnt/project-files/Friend/` (read only, replaced on each run). Answer upload requests. Stay quiet unless a sync fails twice, a request needs Derek, or something notable happens (the friend's first import was the one notable event so far). Use "friend", never a name, for the collaborator (Derek's rule 11-02).

## Commands and facts

- Sync command (about 3 minutes, use a 10 minute timeout): `bash /mnt/project-files/Research-Agent/collab-package/tools/library_sync.sh derekburnz/Cat-cafe-library main friend:Friend`. The script clones the repo itself, imports the friend branch, force-pushes a one-commit snapshot of the library plus project memory to `main`, stops on anything that looks like a key, skips files over 95 MB, and regenerates the repo README and the Upload request issue form each run (rules go inside the script, not the README file).
- Last known result: 964 files, 415 MB, friend branch 26 files, unchanged since 2026-11-03 03:22 UTC because Derek was out of usage.
- Repo access: call `add_repo` with owner derekburnz, repo Cat-cafe-library, access push, for this session only. Never save it to the project (350 MB clone per thread). The clone is not needed for the script.
- Upload requests: list open issues labeled `upload-request` on derekburnz/Cat-cafe-library with the GitHub MCP `list_issues` (load the tool with ToolSearch first). Answer a request for Derek's files by syncing, then comment with the time and the folders, then close it as completed. None has ever been opened.
- Notes: append one line per run to `/mnt/project-files/Sync-Agent/sync-log.md` (header holds the command and trigger id). Keep turns short.
- Memory file: `library-sync` in `/tmp/claude/memory/team/silo/` (also indexed in MEMORY.md).
- Do not push to the friend's branch, do not edit inside `Friend/`, keep GitHub Actions use at zero, no secrets in the library.

## Schedule

- Trigger `trig_01F49FbVQELiM7nttGWtVQk8` fires "Sync check" every 3 hours at minute 38 (00:38, 03:38 and so on, UTC) into the Sync-Agent session. If the session is replaced, the trigger still points at the old session id: create a new one with `create_trigger` (cron `38 */3 * * *`, prompt "Sync check", default mode) and delete the old one with `delete_trigger`. Check `list_triggers` first.
- DAILY MODE until the weekly usage reset on Sunday 2026-11-08 22:00 UTC (coordinator 11-04): on each 3-hourly check only list upload requests. Sync when the last sync is over 20 hours old, when a request asks for Derek's files, on any "usage sync now", or right after Derek posts anything. The last sync before this file was 2026-11-04 12:42 UTC, so the next daily one is due about 11-05 08:42 UTC.
- After the reset: back to the usage rule. Usage file below 80%: daily. 80% or more: sync on every check. 95% or more: run a full sync at once and tell Derek in one line (once a week).
- "usage sync now" from the coordinator means run the sync at once and report in one line.
- Pending now: the coordinator asked for one full sync after the other threads' own `context.md` files land (expected within a couple of hours of 15:06 UTC). Run it, log it, and report in one line.

## Usage file

Derek's PC (DESKTOP-DFOGFG7) writes `C:\Users\Derek\Documents\cat-cafe-usage\usage.json` with fields ok, weekly_percent (0 to 100), weekly_utilization, weekly_resets_at, checked_utc. Read it with `mcp__remote-devices__device_stage_files` on that path, then `cat /mnt/user-data/uploads/cat-cafe-usage/usage.json`. Trust it only when ok is true and checked_utc is under 3 hours old. The PC is often unreachable ("device not connected to the bridge"); retry once, then fall back to `get_session` (no arguments) and read `external_metadata.rate_limit_info`: rateLimitType seven_day with status allowed_warning means the week is in its warning zone. Last reading: 100% at 2026-11-03 23:19 UTC. If the device tools are missing, `connect_device` and `list_devices` refuse unless you are answering a message a person wrote; ask Derek once.

## Gotchas

- A read can fail with an I/O error while another thread rewrites a file on the mount (happened once, on Tools-Agent/going-public-plan.md). Retry the sync once; it worked.
- Sync time varied from 27 seconds to 9 minutes with no error; a long run is not a failure.
- The harness nags for checklist updates after long Bash calls: post a short `update_progress_checklist`, then continue.
- Derek's rules: no emojis, no em dashes or en dashes, no Oxford commas, prose over bullets, lead with the answer, keep replies short. Share everything with the friend (Derek 11-02 15:34): do not strip memory or files.
- Related docs: Research-Agent/collab-package/ (package for the friend, rebuilt zip beside it), Research-Agent/usage-check-2026-11-02.md (how usage is read).
