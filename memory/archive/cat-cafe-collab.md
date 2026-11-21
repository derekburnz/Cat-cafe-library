---
name: cat-cafe-collab
description: How this project shares Cat Cafe with Derek's project: repos, branches, claim board, upload requests, daily library sync, what stays with Derek
metadata:
  type: project
---

Since 2026-11-02 two Claude projects build Cat Cafe: Derek's (the original, coordinator plus about fifteen Category-Agent threads) and the friend's (this one, same setup from Derek's collaborator package in /mnt/project-files/Setup/). Projects can't message each other; everything goes through GitHub or through the two people.

- Game repo derekburnz/Cat-Cafe (public, source of truth). CLAUDE.md rule 15 is the two-project rule. Our branches start with friend/, Derek's with claude/. Pull requests are reviewed by a thread that didn't write them, then GitHub auto-merge (merge commit).
- Claim board: open `claim` issues on the game repo (Claim work form). Check before every feature; open one for multi-PR work or shared files (Config.luau, Remotes.luau, DataService.luau, the GDD); close when the last PR merges.
- NO PROJECTS (2026-11-03): this account has no Claude Code Projects, so the library is library/ and memory is memory/ on branch friend, read and pushed directly by every session (no Sync-Agent on our side, no force-push). Derek's copy is branch main. See library/Setup/0-without-projects.md.
- Library repo derekburnz/Cat-cafe-library (private, Derek owns it). Derek's project writes branch main, ours writes branch friend. Sync-Agent runs tools/library_sync.sh daily (and every 3 hours when an upload request is open): imports main into /mnt/project-files/Derek/ (read only) and pushes our library plus memory to friend as one snapshot commit. 0 Actions minutes. Files over 95 MB are skipped.
- Upload requests: issue form on the library repo (whose files, which folders, link to the claim). The owner's Sync-Agent syncs, comments and closes; ours imports on its next run.
- Derek's project only: publishing (publish.yml, restart-servers.yml), Open Cloud keys and secrets, audio and image uploads (Derek's Roblox account), experience and store settings, game passes and prices, the Roblox group, Studio on Derek's PC. Our merges go live with Derek's next publish; a save version bump says so in the PR's first line.
- Studio for us: the friend's own laptop with a local place built by Rojo, never Derek's published place.

**Why:** two projects on one repo collide without claims, and each project's library and memory hold context the other needs.
**How to apply:** check claims before work; read Derek/ for state; ask through an upload request when the daily copy is too old; never edit Derek/ or push to main of the library repo.
