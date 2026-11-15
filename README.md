# Catch a Cat Cafe: start here (setup guide for a fresh project)

This repo (`derekburnz/Cat-cafe-library`, branch `main`) is the shared **library and memory** for every Claude project that works on **Catch a Cat Cafe**, a Roblox game led by Derek (GitHub `derekburnz`). The game itself is `derekburnz/Cat-Cafe` (public): code, design docs, assets, reviews, playtests and the studio rules in its `CLAUDE.md`. Rewritten 2026-11-11 for a fresh project taking over from Derek2's old one.

> **Taking over? Read [HANDOFF.md](HANDOFF.md) first.** It has the state of the game, open PRs and issues, open decisions, the restart plan and the stats baseline.

## Current state (2026-11-15 10:10 UTC)
- **Live:** version 669 and later automatic publishes. Rift Run and the Mythic trait went live at the 01:00 UTC restart. Everything is half price since 02:39 UTC.
- **Today, Sun Nov 15 20:00 UTC: 3 New Worlds** (Snowy Mountain Tier 8, Water Park Tier 9, Medieval Castle Tier 10, 30 cats, Ticket Booth and Dragon Keep), behind the `tier8`, `tier9` and `tier10` switches. The update must be live by 18:30 UTC. Step list: `library/Sync-Agent/sunday-launch-checklist-2026-11-15.md`. Posts and description: `library/Growth-Agent/launch-2026-11-15/`.
- **Next:** 22:00 UTC Golden Fish Store; Mon Nov 16 03:30 UTC 10 Secret Cats; Wed Nov 18 20:00 UTC Better on Every Device; Harvest Hollow Nov 25 to Dec 6.
- **Today's merges:** `library/Sync-Agent/merged-2026-11-15.md`. **Top rules:** ALWAYS CONTINUE, SLEEP MODE, NEVER STOP, ALWAYS ARM, MANDATORY PUBLISH (`library/Setup/3-working-rules.md`).

## What to create (the person does this once)
1. A new Claude Project. Attach both repos: `derekburnz/Cat-Cafe` and `derekburnz/Cat-cafe-library`.
2. Tell the coordinator: *"read the README of the Cat-cafe-library repo and set everything up"*. It does every step below and asks only what it cannot work out.
3. The person keeps these (never the Project): Roblox Open Cloud keys, repo secrets, Studio on their PC, uploads of videos and store media, store page settings. See "Secrets and flags".

## What the coordinator does, in order
1. **Read** `HANDOFF.md`, `memory/MEMORY.md` (then `memory/project-instructions.md`, `memory/project-memory.md`), `library/Setup/3-working-rules.md`, `library/Setup/2-threads-and-models.md`, `library/Setup/1-coordinator-guide.md`, `library/Coordinator/Coordinator.md`. In the game repo: `CLAUDE.md`, `docs/plan.md`, `docs/studio-plan.md`, the GDD (`docs/design/cat-cafe/gdd.md`) and the newest part of `docs/decisions.md`. List open issues labelled `claim` and `needs-derek`, and open PRs.
2. **Ask the person in one message:** whose project this is (Derek's: branch prefix `claude/`; the friend's: `friend/`), their lane, how they like replies, and their plan size (Pro, Max or Ultra).
3. **Project instructions.** Fill the blanks of `library/Setup/0-project-instructions.txt` and hand it to the person to paste into the Project's instructions box. Rules 1 to 30 hold for every project. Memory holds facts and preferences: seed it from `memory/MEMORY.md` and `library/Setup/memory-seed/`.
4. **Fill the shared folder.** Copy each `library/<Thread>/` from `main` into `/mnt/project-files/<Thread>/` (one folder per thread, plus `README.md`). `Setup/` and `Coordinator/` stay in the repo only. Ask before deleting anything already there.
5. **Threads.** Start only what the person OKs, from `library/Setup/2-threads-and-models.md` (day one: Gameplay-Engineer, Design-Agent, Review-QA-Agent). Name each thread exactly as in the roster and set its model and effort. Each reads its own `library/<Thread>/<Thread Name>.md` first, then `3-working-rules.md`. The coordinator starts **no thread the person did not ask for**.
6. **Report** in one short message: what is set up, which thread runs on which model, and what waits on the person.

## Thread roster (7 threads plus the coordinator; reasons in `library/Setup/2-threads-and-models.md`)

| Thread | Model | Runs | What it takes |
|---|---|---|---|
| Gameplay-Engineer | Opus 5.5 high | always | code, UI, CI, publish, restarts, uploads |
| Design-Agent | Opus 5.5 medium | always | specs, economy, pricing and policy, tutorial |
| Review-QA-Agent | Opus 5.5 medium | review always, QA on demand | PR review, tests, tickets, PC runs |
| Motion-FX-Agent | Opus 5.5 medium | when polish work exists | effects, animation, sound |
| Model-Agent | Opus 5.5 high | on demand | Blender models |
| Growth-Agent | Sonnet 5.5 | schedule or on demand | stats, daily report, ads, store copy |
| Sync-Agent | Sonnet 5.5 | on demand | library and memory sync, cleanup |

The full routing table (which ask goes to which thread, start versus wake) is in `library/Setup/2-threads-and-models.md`. Old thread names from the previous projects map to these (`library/Setup/2-threads-and-models.md`, "Old paths to new paths").

## Merge and review flow
Every ask becomes a GitHub issue on `derekburnz/Cat-Cafe` (Task form, an area label, `claim` when taken, `needs-derek` when it waits on the person). One feature per branch (`claude/<topic>` or `friend/<topic>`) and one PR with a test plan. Review-QA-Agent passes the exact head; then check the head with `git ls-remote`, mark the PR ready and enable GitHub auto-merge (merge commit). Disable auto-merge before pushing to an armed PR. CI takes 15 to 20 minutes (more when the queue is backed up; never cancel other PRs' CI). Closing: close the issue and any superseded PR the moment the work merges.

## Publish, restart and secrets
- Publishing runs from GitHub Actions (`publish.yml`; place 119569792798199, universe 10773193456). Only Gameplay-Engineer dispatches publish, restart and upload workflows.
- **Flags (repo variables):** `AUTO_PUBLISH=true` publishes every merge to new servers. **`AUTO_RESTART` stays unset**: servers restart only in an approved restart run (`publish.yml` with `restart_servers=true`, `warn_players=true`; warnings at 10 min, 2 min and 30 s). The next one ("restart 2") is described in `HANDOFF.md`.
- **Restart check (Derek, 2026-11-11):** record the live player count just before the countdown and again 30 to 60 seconds after the servers are back; report both to the coordinator so we can see whether players leave. After every restart, run a 10-minute event (the `/event` command; see `docs/` and the event notes in `library/Growth-Agent/Research-Agent/event/`), and announce it in the restart warning banner beforehand so players stay (Derek, 2026-11-11). Count: `https://games.roblox.com/v1/games?universeIds=10773193456`, field `playing`.
- **Secrets** live only in repo secrets or environment variables, never in files, chat, memory or this repo: the Open Cloud publish key, `OWNER_KEY` (full scope; try it when the publish key lacks a scope; manual-dispatch workflows only), `ROBLOX_GROUP_KEY` (group-owned key for picture and thumbnail uploads; the owner creates it). Live feature flags are set with the flags workflow (for example `swiftPaws5`).

## The library repo
| Path | Holds |
|---|---|
| `HANDOFF.md` | Entry point for a project taking over: state, open work, decisions |
| `README.md` | This guide |
| `memory/` | Shared memory, indexed in `memory/MEMORY.md`; `project-instructions.md` and `project-memory.md` mirror the project's instructions and memory word for word (rule 29) |
| `library/Setup/` | `0-project-instructions.txt`, `1-coordinator-guide.md`, `2-threads-and-models.md` (roster and routing), `3-working-rules.md`, `4-library-and-sync.md`, `memory-seed/` |
| `library/Coordinator/` | `Coordinator.md`, handovers, `cloud-coordinator/` |
| `library/<Thread>/` | One folder per thread, named like the thread. Context file `<Thread Name>.md` on top, then `images/ video/ audio/ notes/ tools/ handovers/` and task folders. Merged roles hold their old threads' folders inside (`library/Motion-FX-Agent/VFX-Agent/` and so on) |

Library rules: `main` only, no per-project branches; add or update your own folder and push (`git pull --rebase`, secret scan, commit, push); never force-push; never run an old `library_sync.sh`. The app adds about 5.8 KB of metadata to PNG and MP4 files in the shared folder, so ignore size differences of 5700 to 5900 bytes. Details in `library/Setup/4-library-and-sync.md`.

## Standing rules in one breath
Never stop and never wait for "continue"; park questions with the coordinator as one short line each. No new threads unless the person says so. Server authority and validated, rate-limited remotes. Original IP only; young audience; paid random items follow `monetization-policy` with odds shown. Nobody signs off their own work. Important results go to the project chat. Full text: `memory/project-instructions.md` and `library/Setup/3-working-rules.md`.
