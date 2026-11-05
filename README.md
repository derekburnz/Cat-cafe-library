# Catch a Cat Cafe: start here

This repo (`derekburnz/Cat-cafe-library`) is the shared library and memory for every Claude project that works on **Catch a Cat Cafe**, a Roblox game led by Derek (GitHub `derekburnz`). The game itself is in `derekburnz/Cat-Cafe`, the source of truth for code, design docs, assets, reviews and playtests.

**For the person:** create a Claude Project, attach both repos (`derekburnz/Cat-Cafe` and `derekburnz/Cat-cafe-library`), and say: *"go through the readme of cat-cafe-library repo to start"*. The Project's coordinator does the rest below and asks you only what it can't work out.

## For the coordinator: set up the Project (do these in order)

1. **Read the setup.** In this repo: `library/Setup/1-coordinator-guide.md` (your job, day to day), `library/Setup/2-threads-and-models.md` (every thread, its model, what it owns, the brief that starts it), `library/Setup/3-working-rules.md` (rules every thread follows), `library/Setup/4-library-and-sync.md` (how files and memory are shared). Then `library/README.md` (routing table and folders).
2. **Catch up on the game.** Read `library/Coordinator/handover-2026-11-05.md` (state at the last hand-off), `memory/MEMORY.md` (shared memory index) and, in the game repo, `CLAUDE.md`, `docs/plan.md`, `docs/studio-plan.md`, `docs/design/cat-cafe/gdd.md` and the newest part of `docs/decisions.md`. Check open issues labelled `claim` and `needs-derek`, and open PRs.
3. **Ask the person three things, in one message:**
   - Whose project is this: **Derek's** or **the friend's**? (It sets the branch prefix: `claude/` for Derek, `friend/` for the friend, and who does uploads and store settings.)
   - Their lane (for example UI and quests) and how they like replies written.
   - Their plan size (Pro, Max or Ultra), which decides how many threads run at once.
4. **Propose the project instructions.** Fill in `library/Setup/0-project-instructions.txt` with their answers and show it to them to paste into the Project's instructions. Don't wait on it to continue.
5. **Set up memory.** Copy `library/Setup/memory-seed/MEMORY.md` into the Project's memory, filled in. Shared, long-lived facts go in this repo's `memory/` (see `4-library-and-sync.md`).
6. **Propose threads, then start only what the person OKs.** Use the starter sets in `2-threads-and-models.md` (small plan: Coordinator plus one builder and Review-Agent). Start each thread with the brief there, on the model and effort in the table. Each thread's first read is its own file, `library/<Thread>/<Thread Name>.md`.
7. **Report** in one short message: what is set up, which threads are running and on what, and what is waiting on the person (the `needs-derek` or friend-labelled issues).

## Rules for everyone who writes here
- **One branch, `main`.** Add, don't replace: `git pull --rebase`, add or update files, commit, `git push`. Never force-push, never push a snapshot, never make per-project branches.
- **Write only in your own thread folder** (`library/<Thread>/`) and in `memory/` files you own. Don't delete during normal work; a cleanup agent, started by hand, removes what is no longer needed after the person OKs it.
- **Sync on request only:** when another collaborator asks for info, when a hand-off issue needs it, or when the person asks. No schedules.
- **Need something from the other project?** Open an issue here with the Upload request form (label `upload-request`) or comment on the game repo issue.
- **No secrets, ever.** Keys and tokens stay in environment variables and repo secrets. Scan before each push and stop on a hit.
- **Size:** the library is several hundred MB because of pictures and clips, and every thread with the repo attached clones it. Keep big renders and clips under 95 MB each, and let the cleanup agent trim old media.

Older setup material (the collaborator package of 11-02/11-03, the old READMEs) is kept in `library/Setup/old-package-2026-11-03/` and `library/Research-Agent/collab-package/` for reference only.
