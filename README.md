# Catch a Cat Cafe: start here

> **Taking over from the old project? Read [HANDOFF.md](HANDOFF.md) first** (state of 2026-11-11).

This repo (`derekburnz/Cat-cafe-library`, branch `main`) is the shared library **and the memory** for every Claude project that works on **Catch a Cat Cafe**, a Roblox game led by Derek (GitHub `derekburnz`). The game itself is `derekburnz/Cat-Cafe`, the source of truth for code, design docs, assets, reviews and playtests. Updated 2026-11-09 by Sync-Agent.

**For the person:** create a Claude Project, attach both repos (`derekburnz/Cat-Cafe` and `derekburnz/Cat-cafe-library`), and say: *"read the README of the cat-cafe-library repo and set everything up"*. The coordinator does every step below and asks you only what it can't work out.

## Layout

| Path | Holds |
|---|---|
| `README.md` | This file: setup steps, thread roster, standing rules, memory rules |
| `library/<Thread>/` | One folder per thread, named exactly like the thread. Its context file is `library/<Thread>/<Thread Name>.md` (for example `library/UI-Engineer/UI Engineer.md`). Older copies from Derek's first project are in `library/<Thread>/old-project-2026-11-09/` for history only |
| `library/Setup/` | `0-project-instructions.txt` (universal project instructions), `1-coordinator-guide.md`, `2-threads-and-models.md`, `3-working-rules.md`, `4-library-and-sync.md`, `memory-seed/`. Old setups are in `Setup/archive/` (read only, never run anything there) |
| `library/Coordinator/` | The coordinator's context file `Coordinator.md`, handovers, `cloud-coordinator/` (Derek's CLI coordinator notes) and `old-project-uploads/` (attachments from Derek's first project) |
| `library/README.md` | Routing table: which thread gets which ask, and what each folder holds |
| `memory/` | The shared memory, one file per subject, indexed in `memory/MEMORY.md` |

## Setup for the coordinator (do these in order)

1. **Read.** `library/Setup/1-coordinator-guide.md`, `2-threads-and-models.md`, `3-working-rules.md`, `4-library-and-sync.md`, then `library/Coordinator/Coordinator.md`, `memory/MEMORY.md` and `library/README.md`. In the game repo: `CLAUDE.md`, `docs/plan.md`, `docs/studio-plan.md`, `docs/design/cat-cafe/gdd.md` and the newest part of `docs/decisions.md`. Check open issues labelled `claim` and `needs-derek`, and open PRs.
2. **Ask the person, in one message:** whose project this is (Derek's, branch prefix `claude/`, or the friend's, prefix `friend/`), their lane, how they like replies, and their plan size (Pro, Max or Ultra).
3. **Project instructions.** Fill in the blanks of `library/Setup/0-project-instructions.txt` from the answers and give it to the person to paste into the Project's instructions box. Carry on without waiting.
4. **Fill the shared folder.** Copy each `library/<Thread>/` from `main` into `/mnt/project-files/<Thread>/`, one folder per thread, plus `README.md` at the top. `Setup/`, `Coordinator/` and `uploads/` from old projects stay in the repo only. Ask before deleting anything already in the shared folder.
5. **Memory.** See the Memory section below.
6. **Threads.** Propose the starter set for the person's plan (in `2-threads-and-models.md`) and start only the threads the person OKs, each with the brief in that file, named exactly as in the roster and set to the model and effort in the roster when started. Each thread first reads its own `<Thread Name>.md`, then `3-working-rules.md`.
7. **Report** in one short message: what is set up, which threads run on which model, and what waits on the person.

## Thread roster

*As of 2026-11-11 the live threads were Gameplay-Engineer, VFX-Agent, Animation-Engineer, Sound-Agent, Design-Agent, Review-Agent, QA-Planner, Laptop-Tester, Research-Agent, Monetization-Agent and Sync-Agent; UI-Engineer, Model-Agent and Tools-Agent were not running (see HANDOFF.md). Start only the threads the owner OKs.*

| Thread | Model and effort | Context file (read first) |
|---|---|---|
| Coordinator (the project chat) | Opus 5.5 medium | `library/Coordinator/Coordinator.md` |
| Gameplay-Engineer | Opus 5.5 high | `library/Gameplay-Engineer/Gameplay Engineer.md` |
| UI-Engineer | Opus 5.5 high | `library/UI-Engineer/UI Engineer.md` |
| Model-Agent | Opus 5.5 high | `library/Model-Agent/Model Agent.md` |
| Review-Agent | Opus 5.5 medium (high for a feature's first security review) | `library/Review-Agent/Review Agent.md` |
| Design-Agent | Opus 5.5 medium | `library/Design-Agent/Design Agent.md` |
| VFX-Agent | Opus 5.5 medium | `library/VFX-Agent/VFX Agent.md` |
| Animation-Engineer | Opus 5.5 medium | `library/Animation-Engineer/Animation Engineer.md` |
| Tutorial-Agent | Opus 5.5 medium (only when asked) | `library/Tutorial-Agent/Tutorial Agent.md` |
| Sync-Agent | Sonnet 5.5 | `library/Sync-Agent/Sync Agent.md` |
| QA-Planner | Sonnet 5.5 | `library/QA-Planner/QA Planner.md` |
| Sound-Agent | Sonnet 5.5 | `library/Sound-Agent/Sound Agent.md` |
| Monetization-Agent | Sonnet 5.5 | `library/Monetization-Agent/Monetization Agent.md` |
| Tools-Agent | Sonnet 5.5 | `library/Tools-Agent/Tools Agent.md` |
| Research-Agent | Sonnet 5.5 | `library/Research-Agent/Research Agent.md` |
| Laptop-Tester | Sonnet 5.5 (only when asked; runs Studio on the person's PC) | `library/Laptop-Tester/Laptop Tester.md` |
| Planning-Manager | Sonnet 5.5 (only when asked; library cleanup) | `library/Planning-Manager/Planning Manager.md` |

This is the table Derek chose for the friend's project. Derek's first project ran Review-Agent on high and Tools-Agent and Sound-Agent on Opus medium (kept in `Setup/archive/derek-project-2026-11-09/2-threads-and-models.md`). If a thread's model is unclear, ask that thread or the person. A Sonnet thread that hits breakage it can't explain hands it to an Opus medium thread. Models change only when the person types `/model` or `/effort` in the thread, or through a fresh replacement thread.

## Coordinator standing rules (from Derek)

- **No new threads unless Derek says so,** and only with a good reason. One thread per agent, named exactly as in the roster. Send each task to the thread that owns it (`library/README.md`), never to a new thread.
- **Issues first, then build.** Every ask becomes a detailed GitHub issue on `derekburnz/Cat-Cafe` (Task form, an area label, `claim` when taken, `needs-derek` when it waits on him), then the owning thread builds it. New asks go to the bottom of a thread's queue unless Derek says urgent.
- **Publishing.** Merges that need no restart go live as normal. A restart publish waits for at least 20 restart-needing changes, QA checks first, except a wave announced ahead. The live-game freeze of 11-09 03:30 was lifted at 03:57.
- **OWNER_KEY** (repo secret) has full Open Cloud scope: always try it when the publish key lacks a scope (Derek, 2026-11-09). Workflows using it stay manual-dispatch only; never print it.
- **Ads** by name, at least 8 running while learning; ad images one big subject and 3 to 4 huge words, checked at about 150 px, and the cat shown is almost always a Legendary or Mythic (for example a legendary ninja). Check model format against earlier cats and areas before building. What's new board every 20 to 50 merges. Daily report 10:45 UTC with PNG stats and a separate funnels summary. Full list: `memory/cat-cafe-standing-rules-2026-11-09.md`. Tools-Agent owns publishing (`publish.yml`); when no Tools-Agent thread runs, Gameplay-Engineer does it. No other thread dispatches publish, restart or upload workflows.
- **Make assumptions when Derek is asleep.** Go with the recommended option, write it down, and park only what truly needs him.
- **Rescue Rally, Mystery Market and Mystery Gift** decisions are in their spec files in `docs/design/cat-cafe/` of the game repo.
- **Review before merge.** Review-Agent reviews every PR; no thread signs off its own work. After review, GitHub auto-merge (merge commit).
- **Call the collaborator only "friend".** Keys and tokens stay in environment variables and repo secrets, never in files, memory or chat.

## Library and the shared folder

- `/mnt/project-files/<Thread>/` in each Project mirrors `library/<Thread>/` here. Threads write deliverables there; Sync-Agent copies both ways (the newer file wins) and pushes to `main`.
- **Never run `library_sync.sh`.** It force-pushed a snapshot over this repo on 11-09 and dropped 319 files. The only copies are `Setup/archive/derek-project-2026-11-09/library_sync.sh.DO-NOT-RUN` and `Research-Agent/collab-package/tools/`, kept as history.
- One branch, `main`. Pull with rebase, add files, commit, plain `git push`. Never force-push, never push a snapshot, never make per-project branches. Before each sync, check that the last known head is still an ancestor of `origin/main`.
- Write only in your own thread folder and in `memory/` files you own. Don't delete in normal work; Planning-Manager cleans up with the person's OK.
- Scan for secrets before every push and stop on a hit. Keep files under 95 MB.
- Need files from the other project? Open an Upload request issue here (label `upload-request`).

## Memory

Derek turned project memory on (2026-11-09), but **this repo stays the shared memory** that every Project and thread can read: `memory/MEMORY.md` (index plus standing rules), the files it links in `memory/`, and each thread's `<Thread Name>.md`. In a new Project, seed its memory from `library/Setup/memory-seed/MEMORY.md` and copy in the facts from `memory/MEMORY.md`. Either way, write lasting facts the turn you learn them: shared facts in `memory/`, thread facts in the thread's own `<Thread Name>.md`. Facts only, never secrets.

Older setup material is in `library/Setup/archive/` and `library/Research-Agent/collab-package/`, for reference only.
