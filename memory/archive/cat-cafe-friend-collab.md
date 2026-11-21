---
name: cat-cafe-friend-collab
description: How the friend works on Cat Cafe alongside Derek: research, the private library repo derekburnz/Cat-cafe-library, the two-way sync and the collaborator package (2026-11-02)
metadata:
  type: project
  modified: 2026-11-02T15:32:00.936Z
---

Research (11-02, Research-Agent/working-with-a-friend-2026-11-02.md): Claude Code Projects have one member on every plan and are not on Team yet; Team "shared projects" are claude.ai chat projects. Roblox group move keeps ids, but 118 assets uploaded as Derek (creator 40908216) may need re-permission.

Decisions: The friend uses their own Claude project (subscription from Derek; "don't worry about usage as much"). Library stays in /mnt/project-files, mirrored ONCE A DAY (Derek 14:34) to a private repo, 0 Actions minutes (git push from a session). Claim board on the game repo: CLAUDE.md rule 15, Claim work form, `claim` label (PR #845, label via issue #851). Upload requests (Derek 14:35): a thread needing newer files opens an issue in the private repo and works on something else until it closes.

Repo: Derek created **derekburnz/Cat-cafe-library** 11-02 15:18 (private, exact case), Claude app on all repos, nobody invited yet ("will add people later"). Sync of 350 MB takes about 2 min, later ones seconds. `upload-request` label made via closed issue #1. Never save this repo to the project (every thread would clone 350 MB); add_repo it per session with push access.
GitHub collaborator account: 2573351 (Derek 11-03 02:07), write on Cat-Cafe and Cat-cafe-library since 02:25 (#986 closed). Invites are Derek's clicks (Settings > Collaborators); no API tool here.

Package (Derek 15:14: README and package so the friend's project gets the exact same setup): /mnt/project-files/Research-Agent/collab-package/ and cat-cafe-collab-package.zip next to it (also on library main). README (setup steps), 1-project-instructions.txt, 2-coordinator-guide.md, 3-threads-and-roles.md, 4-working-rules.md, 5-sync-agent-guide.md, library-README.md, memory-seed/, tools/library_sync.sh.

Script: `library_sync.sh derekburnz/Cat-cafe-library main friend:Friend` (Derek) or `... friend main:Derek` (the friend). It imports the other branch into a read-only folder (Friend/ here), force-pushes a one-commit snapshot of library (minus imports and _to-delete) plus memory to its own branch, skips files over 95 MB, stops on anything that looks like a key, and writes the README and Upload request issue form. Plan: a small Sync-Agent thread in each project (Haiku or Sonnet) runs it and checks every 3 h (sync if a request for its files is open, its own request closed, or last sync over 20 h). The friend's branches friend/<topic> (permission line in his project instructions).

Sharing (Derek 15:34): "open to sharing everything with my collaborators as I know them irl", so the whole library and memory, money notes included, are mirrored as is; no filtering needed for people Derek invites. Open on Derek: invite the friend (Write) on Cat-Cafe and Cat-cafe-library. Derek's Sync-Agent started 15:35 (thread ...JvYW64iVRZpR9iPxjm9pRh, Sonnet): daily sync plus 3-hourly upload-request check.

RENAME (Derek 11-02 22:58): no names, just "friend". Library branch `friend`, import folder `Friend/` (none existed yet), game repo branch prefix `friend/`, claim form option "Friend's project" (PR #920, CLAUDE.md rule 15). Package now carries all five project instructions plus standing rules (4-working-rules.md: threads, studio, Derek's design, art and UI rules). Derek plans to provide the friend's GitHub account, laptop and Claude subscription.

**Why:** two projects on one repo collide without claims, and each library holds context the other needs.
**How to apply:** for anything about the friend's project or the mirror, start from the package; re-check whether Projects reached Team plans before suggesting a plan change. See [[cat-cafe-going-public]], [[claude-mods-verdict]], [[project-file-folders]].
