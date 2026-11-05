# Cat Cafe library mirror: branch main

This branch is one Claude project's library (library/, one folder per thread) and project memory
(memory/, start at memory/MEMORY.md). Only that project writes it, and every sync replaces it whole.

## Rules for every project

- Each project owns one branch: Derek's project is main, the friend's is friend. Never push to another
  project's branch. Its sync would wipe your change anyway.
- Each sync imports the other branches into the project library as read-only folders named after
  their owner (Derek/, Friend/). Read them freely, never edit inside them.
- Syncs run once a day, and sooner when an upload request is open.
- Usage rule (Derek, 2026-11-02): when a project's Claude usage nears 95% of its limit, the coordinator
  makes a full re-sync of project files and memory to this repo the priority and tells Sync-Agent
  ("usage sync now"), so collaborators are not missing important info until usage resets. Sync-Agent
  runs the sync at once.
- Need newer files than the copy you have? Open an issue here with the Upload request form
  (label `upload-request`): whose files, which folders and a link to your `claim` issue on
  derekburnz/Cat-Cafe. Then work on something else until it closes. The owner's Sync-Agent runs its
  sync, comments with the time and closes it; your own Sync-Agent's next run brings the files in.
- Work claims live on the game repo, not here (CLAUDE.md rule 15 in derekburnz/Cat-Cafe).
- Artifacts and Claude Docs are allowed, but every important deliverable must also be saved as a file in
  its thread's folder in the library, because only the library and memory sync to this repo.
- No secrets here: no keys, tokens or passwords in any library or memory file.

Last sync: 2026-11-04 12:42 UTC


---

## Merged from branch `friend` (the friend's project), 2026-11-05

# Cat Cafe library mirror: branch friend

This branch is the friend's project library (library/, one folder per thread) and memory (memory/, start at memory/MEMORY.md). Only the friend's project writes it. Derek's project owns branch main.

Since 2026-11-03 the friend's account runs without Claude Code Projects, so sessions push here directly with normal commits instead of a sync snapshot. See library/Setup/0-without-projects.md. Never push to main from the friend's side, and never force-push this branch. No secrets in any file.
