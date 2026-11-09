# Running the friend's project without Claude Code Projects

Written 2026-11-03 in the friend's first Claude Code on the web session. The collaborator package assumes a Claude Code Project: a shared `/mnt/project-files` library, project memory, a coordinator chat and threads. This account doesn't have Projects yet, so this page maps each piece onto plain cloud sessions. Once Projects arrives, follow the package as written (`README.md` in this folder) and drop this page.

## What replaces what

| In a Project | Without Projects |
|---|---|
| `/mnt/project-files/` library | `library/` on branch **`friend`** of `derekburnz/Cat-cafe-library`. Each session's environment clones the repo, so the library is just a git checkout. |
| Project memory | `memory/` on the same `friend` branch. Start at `memory/MEMORY.md`. |
| `/mnt/project-files/Derek/` (Derek's copy, read only) | Branch **`main`** of the same repo. Read it straight from git (`git show origin/main:memory/MEMORY.md`, or a read-only worktree). Never commit to `main`. |
| Sync-Agent and `library_sync.sh` | Not needed on our side. Every session commits and pushes its own changes to `friend` before it ends. Derek's Sync-Agent imports `friend` into his `Friend/` folder on its own schedule. |
| Coordinator chat | One session titled **Coordinator**. It keeps `memory/MEMORY.md` and the routing table current and starts the other sessions. |
| Threads (Design-Agent, UI-Engineer, ...) | One cloud session per thread, titled with the thread name. The Coordinator starts it with the brief in `3-threads-and-roles.md` (via `create_session`), or the person starts it by hand. For a short job, a role subagent (`.claude/agents/*.md`) inside the Coordinator session uses less usage. |
| Upload requests | Mostly unnecessary, since `main` is always Derek's latest snapshot. Open one (library repo, Upload request form) only when Derek's newest work hasn't reached `main` yet. |

## Session start (paste into the first message of every session)

> You are **[Thread-Name]** in the friend's Cat Cafe project (no Projects, see `library/Setup/0-without-projects.md` on branch `friend` of derekburnz/Cat-cafe-library). First: in the library clone, `git fetch origin friend main` and check out `friend` in a worktree. Read `library/Setup/0-without-projects.md`, `library/Setup/4-working-rules.md`, `memory/MEMORY.md` (ours) and `git show origin/main:memory/MEMORY.md` (Derek's). Then: [task].

## Session end (every session, every time)

Cloud containers are thrown away, so anything not pushed is lost.

1. Save lasting facts in `memory/` (one file per subject plus a line in `MEMORY.md`) and deliverables in `library/<Thread-Name>/`.
2. `git pull --rebase origin friend`, then `git push origin HEAD:friend`. Never force-push `friend`: several sessions may push to it the same day. (`library_sync.sh` force-pushes, so don't use it alongside this.)
3. Code goes to `derekburnz/Cat-Cafe` on a `friend/<topic>` branch with a PR, as usual.

## Rules that still hold, unchanged

Everything in `4-working-rules.md` and the game repo's `CLAUDE.md`: claims on the game repo, `friend/` branches, review by a different session, auto-merge with a merge commit, no publishing, no keys, own folders only. Where those rules say `/mnt/project-files/X`, read `library/X` on `friend`. Where they say `Derek/`, read `origin/main`.

## Costs to know

- The library repo is about 800 MB with Derek's files, and every session in this environment clones it. That's fine for a few sessions a day. If it gets slow, take the library repo off the environment and clone only `friend` with `--depth 1 --single-branch` when needed.
- Sessions don't share memory automatically. A session knows only what it reads from `memory/`, so write things down.
