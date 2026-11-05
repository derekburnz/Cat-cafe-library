# Library and sync (2026-11-05)

Both projects share one repo, `derekburnz/Cat-cafe-library`, on one branch, `main`. There are no per-project branches, no import folders and no sync script (the old `library_sync.sh` force-pushed snapshots and was deleted).

## Layout
- `library/<Thread>/`: each thread's files (previews, sheets, write-ups, hand-offs) and its context file `<Thread Name>.md`. When both projects run a thread with the same name, both write in the same folder; add `-derek` or `-friend` to a file name when both write the same kind of file.
- `memory/`: shared memory, one file per subject with frontmatter, indexed in `memory/MEMORY.md`. Each Project also keeps its own memory; copy lasting facts both projects need into `memory/` and link them in the index.
- `library/Setup/`: this setup. `library/uploads/`: files people uploaded, by id; leave them in place.

## Writing
1. `git pull --rebase origin main`.
2. Add or update files in your own folder (or a `memory/` file you own).
3. Secret scan the change: `ghp_`/`gho_`/`github_pat_` + 30 chars, `sk-ant-` + 20, `AKIA` + 16, `BEGIN ... PRIVATE KEY`. Stop and tell the person on a hit.
4. Commit with a clear message, `git push origin main`. If rejected, pull with rebase and push again. Never force-push.

Don't delete in normal work. Replace your own stale file in place rather than adding a new version.

## When to sync
Only on request: another collaborator asks for info, a hand-off issue needs something from the library, or the person asks. Plus: a thread pushes its `<Thread Name>.md` before every reset, and every thread pushes at about 95% weekly usage. No scheduled triggers.

## Asking the other project for files
Open an issue here with the Upload request form (label `upload-request`): whose files, which folders, and a link to your `claim` issue on the game repo. Work on something else until it closes. The owner pushes the files and closes it.

## Cleanup agent (Planning-Manager, started by hand)
Lists stale, duplicated or superseded files and memory; deletes or merges only what the person OKs, in one commit saying what went and why. Current candidates: the seven files with a "Merged from branch `friend`" section (both READMEs' old text is in `Setup/old-package-2026-11-03/old-readmes-2026-11-05.md`), dated handovers once the thread files cover them, `Setup/old-package-2026-11-03/` and `Research-Agent/collab-package/` once nobody needs them, and old large media.

## Size
The library is several hundred MB, and every thread with the repo attached clones it. Keep files under 95 MB, prefer compressed previews, and let the cleanup agent trim old media.
