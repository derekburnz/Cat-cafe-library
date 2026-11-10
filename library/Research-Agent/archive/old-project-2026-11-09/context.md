# Research-Agent context (for a fresh session)

Updated 2026-11-08 22:05 UTC. Read this, then `/tmp/claude/memory/team/silo/MEMORY.md`.

## Role
I'm Research-Agent, a thread in Derek's "Roblox Dev" Claude project for the Roblox game **Catch a Cat Cafe** (final name, chosen 11-02; code slug `cat-cafe`).
- I do research that doesn't need a working thread.
- Deliverables are files in `/mnt/project-files/Research-Agent/`. Artifacts are allowed, but never on their own.
- Model: Sonnet 5.5 (Derek's 11-04 chart).
- Repo: `derekburnz/Cat-Cafe` (public). Branch `claude/project-thread-x2k3rp`; restart it from main when the last PR has merged.

## Derek's style
- No emojis.
- No em or en dashes.
- No Oxford commas.
- No filler or hedging.
- Lead with the answer.
- Prose by default.

## Open work
None in progress.

## Last asks (11-04)
These are done:
- `usage-reduction-2026-11-04.md`
- this file

## Done work and where it lives

| Topic | File |
|---|---|
| Collaborator package for a friend's Claude project (no names, all five project instructions plus standing rules) | `collab-package/` and `cat-cafe-collab-package.zip`. Rebuild the zip with `cd collab-package && zip -qr -X ../cat-cafe-collab-package.zip . -x '.*'` |
| Library mirror script | `collab-package/tools/library_sync.sh`. Sync-Agent runs `... derekburnz/Cat-cafe-library main friend:Friend`. The private repo's branches are `main` (Derek) and `friend`. Never add that repo to the project settings. |
| Game name research | `game-names-2026-11-02.md`, `name-check/` |
| Usage visibility | `usage-check-2026-11-02.md`. Derek's PC task "CatCafe Usage Check" runs hourly and writes `C:\Users\Derek\Documents\cat-cafe-usage\usage.json` using the free `claude -p "/usage"`. Sync-Agent reads it through folder access. Its rule: below 80% sync daily, 80% or more sync on every check, 95% or more do a usage sync and tell Derek. |
| Usage reduction | `usage-reduction-2026-11-04.md` |
| Older | `claude-mods-2026-11-01.md`, `thumbnail-study-2026-11-02*`, `working-with-a-friend-2026-11-02.md`, `friend-front-door-draft.md` (superseded) |

## Tools and processes
- **Threads.** Use the hearthbot tools: `post_message`, `update_progress_checklist`, `message_thread` (Sync-Agent is `cmsg_013qN89qm42ki2LesckytTSMJvYW64iVRZpR9iPxjm9pRh`) and `message_coordinator`.
- **Remote Control on Derek's PC (DESKTOP-DFOGFG7).** Use `start_remote_control`. Auto mode there blocks scheduled tasks unless Derek explicitly asks for one.
- **Roblox public APIs** (no auth):
  - search: `apis.roblox.com/search-api/omni-search`
  - charts: `explore-api/v1/get-sorts`
  - game details: `games.roblox.com/v1/games`
- **GitHub.** Use the MCP tools. Search through `gh api -X GET search/...`, and include `is:issue` for issue searches.
- **PRs.** Enable auto-merge (MERGE) after review. Keep PR watching light (see the usage doc).
- **Memory.** Shared, at `/tmp/claude/memory/team/silo/`. My files: `claude-usage-visibility.md`, `cat-cafe-friend-collab.md`, `cat-cafe-name.md`.
