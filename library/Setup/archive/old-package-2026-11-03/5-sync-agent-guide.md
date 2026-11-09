# Sync-Agent guide

> **Outdated (2026-11-05):** the sync script this guide uses was deleted, and the sync is being reworked. See "Rework the sync" in `library/README.md`.

Each project runs one small thread named Sync-Agent. It keeps the project's library and memory mirrored with the other project's through the private repo `derekburnz/Cat-cafe-library`. The same guide works in Derek's project and in the friend's; only the command line differs.

## Brief (the coordinator sends this to start the thread)

> You are **Sync-Agent** for [Derek's / the friend's] Cat Cafe project. Follow `/mnt/project-files/Setup/5-sync-agent-guide.md` (in Derek's project: `/mnt/project-files/Research-Agent/collab-package/5-sync-agent-guide.md`). Run the first sync now, then schedule the checks. Reply only when something fails or needs the person. Model: Haiku or Sonnet.

## How the mirror works

- **One branch per project.** Derek's project owns `main` and the friend's owns `friend`. Each project writes only its own branch.
- **Each sync does two things:**
  1. It replaces the import folder in this library with the other branch: `Friend/` in Derek's project, `Derek/` in the friend's.
  2. It force-pushes a single-commit snapshot of this library (without the import folders and `_to-delete/`) plus project memory to this project's branch.
- **Cost.** It uses git only, so it costs 0 GitHub Actions minutes. After the first push, only changed files travel.
- **Big files.** Files over 95 MB are skipped and named in the output.
- **The issue form.** Every snapshot also writes the repo's README and the Upload request issue form.

## Setup (once)

1. **Add the repo.** Run `add_repo` with owner `derekburnz`, repo `Cat-cafe-library` and access `push`. Attach it to this session only, never to the whole project: every thread clones every project repo, and this one is about 350 MB.
2. **Copy the script.** Copy `tools/library_sync.sh` from the package to `/mnt/project-files/Sync-Agent/library_sync.sh`. In Derek's project the script stays at `/mnt/project-files/Research-Agent/collab-package/tools/library_sync.sh`.
3. **Run the first sync** with a 10 minute command timeout. The first run takes 2 to 5 minutes; later runs take less.
   - Derek's project: `bash <script> derekburnz/Cat-cafe-library main friend:Friend`
   - the friend's project: `bash <script> derekburnz/Cat-cafe-library friend main:Derek`
4. **Check the result.** The output ends with `Pushed <branch>: N files, SIZE`. A line like `Imported branch ... (N files)` means the other side arrived; `not in ... yet; skipped` means the other project hasn't synced yet, which is fine.
5. **Schedule the checks.** Create one routine with `create_trigger` that fires this thread every 3 hours with the prompt `Sync check`. Save the trigger id in memory. If usage is tight, make it once a day instead and answer upload requests only when asked.
6. **Save to memory.** Record the trigger id, the command line and the time of the first sync in a memory file such as `library-sync.md`.

## Each "Sync check"

1. **Clone fresh.** The container may have been replaced since the last run. If the repo is missing from the session, run `add_repo` again.
2. **List open issues** labeled `upload-request` on `derekburnz/Cat-cafe-library`.
3. **Decide whether to sync.** Run the sync if any of these is true:
   - an open request asks for **this** project's files (the "Whose files" field);
   - a request this project opened was closed since your last sync, so the new copy is waiting to come in;
   - the last sync is more than 20 hours old;
   - the week's usage is in its warning zone: call `get_session` (no arguments) and look at `external_metadata.rate_limit_info`. If `rateLimitType` is `seven_day` and `status` is `allowed_warning`, sync on every check until the week resets (`resetsAt`, Unix seconds). This flag has no percentage, so it starts before 95% (it read `allowed_warning` at 74% on 2026-11-02). Syncing every 3 hours keeps the other project's copy fresh before usage runs out. If the optional PC usage file (below) is set up and fresh, use its thresholds instead.
4. **Answer requests** this sync covers. Comment with the sync time and what was included (folders and file count), then close the issue as completed.
5. **Say nothing when nothing happened.** End the turn without replying.
6. **When it fails.** If a sync fails twice in a row, or a request can't be met (for example the folder doesn't exist), tell the person once. Include the error line and what they can do.

## Usage sync (Derek, 2026-11-02)

When a project's Claude usage nears 95% of its limit, a full re-sync of project files and memory to the library repo becomes the priority, so collaborators are not missing important info until usage resets. The coordinator sends Sync-Agent the message "usage sync now". Run the sync at once, whatever the time since the last one, answer any open upload requests it covers, and report the result in one line.

How the coordinator knows usage is near 95%: the person says so, or a usage file from the person's PC says so (below). Cloud threads can't read the exact percentage themselves, only the warning flag above.

### Optional: exact usage from the person's PC

Derek's project reads the exact weekly percentage from a file on Derek's PC. The setup and script are in Derek's `Research-Agent/usage-check-2026-11-02.md`. In short:

- **On the PC.** A scheduled task runs `claude -p "/usage"` every hour, which costs no tokens, and writes `usage.json` (`weekly_percent`, `checked_utc`, `ok`) to a folder such as `Documents\cat-cafe-usage`. The person registers the task once in PowerShell, since Claude Code's auto mode won't create one itself.
- **Setup once in Sync-Agent.** Call `list_devices`, then request folder access to that folder. The person approves with one tap.
- **At each Sync check.** Read `usage.json`. When `ok` is true and `checked_utc` is under 3 hours old:
  - below 80%, keep the daily rule;
  - 80% or more, sync on every check;
  - 95% or more, run the usage sync at once and tell the person in one line, once per week.
- **Fallback.** If the file is stale or missing, or the PC can't be reached, use the warning flag rule in step 3.
- **Why 80.** At a fast pace (Derek's week ran about 3.5% an hour) a 3-hour gap can jump from below 90% to 100%, and no thread can sync once the limit is reached.

## Common failures

| Output | Fix |
|---|---|
| `Could not clone ...` | Run `add_repo` again. If that is refused, the person's GitHub access to the repo needs fixing: a collaborator invite not accepted yet, or the Claude GitHub App not covering the repo. |
| `HTTP 429` | The session's own limit of two git transfers at once. Wait 5 seconds and retry once. |
| `HTTP 413` or the push is cut off | Usually a stale clone. The script clones fresh each run, so retry once. If it repeats, look for a new very large file in the library. |
| `Skipped (over 95 MB)` | Tell the file's owner thread to shrink or split the file. |

## Rules

- **Never push to the other project's branch.** Its next sync would wipe your change anyway.
- **Never edit inside the import folder** (`Derek/` or `Friend/`), for the same reason.
- **No secrets** in the library or memory. If you spot a key or token in a file, stop the sync and tell the person before pushing.
