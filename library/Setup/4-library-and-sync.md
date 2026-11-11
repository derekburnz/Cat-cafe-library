# Library and sync (2026-11-05)

Both projects share one repo, `derekburnz/Cat-cafe-library`, on one branch, `main`. There are no per-project branches, no import folders and no sync script. Never run `library_sync.sh`: it force-pushed snapshots (again on 2026-11-09, dropping 319 files) and was deleted on 2026-11-11; if an old copy turns up, do not run it.

## Layout
- `library/<Thread>/`: each thread's files (previews, sheets, write-ups, hand-offs) and its context file `<Thread Name>.md`. When both projects run a thread with the same name, both write in the same folder; add `-derek` or `-friend` to a file name when both write the same kind of file.
- `memory/`: shared memory, one file per subject with frontmatter, indexed in `memory/MEMORY.md`. Each Project also keeps its own memory; copy lasting facts both projects need into `memory/` and link them in the index.
- `library/Setup/`: this setup. Old project copies were deleted on 2026-11-11 (history stays in git).
- Shared folder: `/mnt/project-files/<Thread>/` in each Project mirrors `library/<Thread>/`; Sync-Agent copies both ways (newer file wins).
- `library/Setup/`: Files a person uploads go in the folder of the thread that uses them.

## Writing
1. `git pull --rebase origin main`.
2. Add or update files in your own folder (or a `memory/` file you own).
3. Secret scan the change: `ghp_`/`gho_`/`github_pat_` + 30 chars, `sk-ant-` + 20, `AKIA` + 16, `BEGIN ... PRIVATE KEY`. Stop and tell the person on a hit.
4. Commit with a clear message, `git push origin main`. If rejected, pull with rebase and push again. Never force-push.

Don't delete in normal work (a deliberate cleanup is the exception). Replace your own stale file in place rather than adding a new version.

## When to sync
Only on request: another collaborator asks for info, a hand-off issue needs something from the library, or the person asks. Plus: a thread pushes its `<Thread Name>.md` before every reset, and every thread pushes at about 95% weekly usage. No scheduled triggers.

## Asking the other project for files
Open an issue here with the Upload request form (label `upload-request`): whose files, which folders, and a link to your `claim` issue on the game repo. Work on something else until it closes. The owner pushes the files and closes it.

## Cleanup (Sync-Agent, on demand)
Done on 2026-11-11 by Sync-Agent: old-project copies, superseded setup packages, 93 stale memory notes and exact duplicate media removed (all in git history); threads merged into 7 roles. Next cleanups: only delete what is superseded, in one commit saying what went and why, and keep anything a handoff note references.

## Size
The library is several hundred MB, and every thread with the repo attached clones it. Keep files under 95 MB, prefer compressed previews, and let the cleanup agent trim old media.
