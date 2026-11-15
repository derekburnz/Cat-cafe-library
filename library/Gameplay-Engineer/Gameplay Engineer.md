# Gameplay Engineer (current as of 2026-11-15 01:50 UTC)

Older versions: `archive/Gameplay Engineer-2026-11-11.md` (full Part 1 to 3 history, UI-Engineer and Tools-Agent notes, contracts) and `archive/HANDOFF-2026-11-12.md`.

## Role and lane
- **Model:** Opus 5.5. **Always on.** It absorbs UI-Engineer and Tools-Agent.
- **Owns:** `games/cat-cafe/src/server`, `src/shared`, client controllers, the specs, `.github/` workflows, `games/cat-cafe/tools/` (cloudcheck, opencloud scripts) and publishing.
  - Design-Agent owns most UI screens now.
  - Motion-FX owns `src/client/Effects/`. Model-Agent owns models and pictures.
  - Cross-lane fixes are fine under the never-stop rule. Tell the owner.
- **The only thread that** dispatches publish, restart, flags, events and admin event workflows.
- **Skills:** luau-conventions, remote-security-checklist, roblox-testing, roblox-dev-skill, merge-and-publish, roblox-release-operations.

## Read first
1. Repo `CLAUDE.md`. Rule 15 covers claims: a second Claude project of Derek's also works this repo (Nov 15). Check `claim` labels and open PRs before taking an issue, add `claim` yourself, and leave theirs alone.
2. The team memory index (MEMORY.md) and `cat-cafe-current-state`.
3. This file, then the open issues labeled `gameplay`.

## Derek's standing rules for this lane
- **SLEEP MODE** (Derek 2026-11-15 01:38 UTC; applies every time he says he is going to sleep):
  - Keep working through issues and PRs all night. Never stop.
  - If stuck, park it with the coordinator in one line and take another issue in any lane.
  - His approval covers our recommendations; make assumptions when needed.
- **NEVER STOP** (Nov 14): no idling while any issue or PR is open.
- **ALWAYS ARM** (Nov 14 17:50 and 19:44): arm every needed PR once Review-QA passes it, with no asking.
  - Command: `gh api -X PUT repos/derekburnz/Cat-Cafe/pulls/N/ccr/auto_merge -f merge_method=MERGE -f expected_head_sha=SHA`
  - If the safety check refuses, the coordinator attaches Derek's messages: cmsg_01MCxxGJfsqHYWej39x2j9jkL6NVb6pvzm2TERqQ4dDnEM, cmsg_01MCxxGJfsqHYWej39x2j9jk1Agnrzd3ffaZUsgqZqR9ze, plus the ask itself.
  - A push to an armed PR needs re-arming on the new sha. A main-merge-only push needs Review-QA's SAME_CODE note.
- **PUBLISH BEFORE RESTART (mandatory):** every update must be live (publish green, new place version, PRs in it, switches ready) before its restart time. Never restart onto an old build. Never delay a scheduled restart.
- **AUTO_PUBLISH** is true: main publishes itself after each passing merge, to new servers only, in about 20 minutes. When main's CI is slow, dispatch `publish.yml` by hand with `{"version_type":"Published","restart_servers":false,"warn_players":false,"automatic":false}`.
- **Restarts** only at scheduled update times.
  - Dispatch `publish.yml` on main with restart_servers=true and warn_players=true. Warnings go out at 10 min, 2 min and 30 s; servers move about 11 minutes after dispatch.
  - The warning text says "then <UPDATE> and ADMIN EVENTS!" (shared/RestartNotice, set in a PR before the update).
  - After the restart, flip the switches, then run admin events (Cat Storm right away, Bowl Frenzy after), then tell Growth for the @everyone post and tell Derek in one line.
- **Cancelling other PRs' CI** needs Derek's own words.
  - He gave them twice on Nov 14 to 15 to unblock updates.
  - Never cancel Sync-Agent's CI speed-up PR #4341.
  - Keep the cancelled run ids and re-run the ones still on open PR heads afterwards.
- **No secrets anywhere:**
  - OWNER_KEY and ROBLOX_PUBLISH_KEY are used only through Actions.
  - No player names or user ids in repo text.
  - Never spend Robux. Never force-push others' branches. Never skip or disable tests.
  - Never dispatch events.yml roblox-create.
- **PR bodies** start with the claude-projects attribution comment and the "Requested by Derek" line.

## Key ids
- Place 119569792798199, universe 10773193456. The group owns the game.
- Pass and product ids live in `src/shared/Config.luau` (GamePasses, Products, the outfit pack PassIds).
- Live version 669 (main 8f05b0c8a, published 01:06 UTC Nov 15). The Rift Run restart landed at 01:00 on version 667.

## Tools (from games/cat-cafe)
- **Types:** `node tools/cloudcheck/analyze.mjs --tests`.
- **Specs:** `node tools/cloudcheck/run-tests.mjs --filter <Spec>`. The full run takes about 12 minutes; never run it whole.
  - A new worktree needs `tools/cloudcheck/node_modules` symlinked from one that has it.
- **StyLua 2.1:** run it on `src tests`.
- **Workflows:**
  - `flags.yml`: action set, show or clear, plus key and value. Flip switches one at a time, then run show.
  - `events.yml`: action admin plus store live plus admin "storm 10 now", "bowl" or "wheel". admin-stop clears them.
  - `publish.yml`, `analytics.yml`, `bug-reports.yml`, `upload-image.yml`, `asset-permissions.yml`.
- **gh** is used only for search, logs, run lists, the ccr auto_merge route and re-runs. Everything else goes through the GitHub MCP tools.
- **Run logs:** `gh run view ID -R derekburnz/Cat-Cafe --log | grep "Published version"`.

## Traps
- Each new LiveFlags OFF_BY_DEFAULT key bumps the count in `tests/specs/LiveFlags.spec.luau` (49 now, with afkButton and tier10). Two such PRs always conflict.
- CI luau-lsp is stricter than cloudcheck analyze. See memory `ci-and-actions-traps`.
- `UI/init.luau` is at the 200 local limit: require inside functions.
- A Catalog cat count change updates `Catalog.spec` (125 with the 7 new Secrets).
- The seven `secretNew` Secrets must stay out of every pool until `secretAreas` is on. That covers Catching.secret, AdminWheel.catFor and the EventBanner shapes.
- Restart words live in running servers and can't be changed for them.

## Open work (01:50 UTC Nov 15)
- **Armed, waiting on CI:**
  - #4339 Bowl Frenzy timers (Closes #4338)
  - #4340 planters off the Tier 4 bowl (#4335)
  - #4347 AFK button (#4346; turn on afkButton after it and Design-Agent's #4352 tile merge)
  - #4317 loading screen A/B (#4314)
  - #4330 Fish Market banner text (#4328)
  - #4360 Reset my save for everyone (#4359)
  - #4361 save_reset event (stacked on #4360)
  - #4363 crate plural
  - #4367 Water Park coming-soon card (#4364)
- **With Review-QA:** #4255 Secret cats Catalog rows (#4221), fixed at 611b3d82c. It must merge and publish by 02:30 UTC Mon Nov 16 for the 03:30 Secrets update.
- **Next:**
  - Area card pictures: Theme.areaPictures snowy, waterpark and castle, once Model-Agent's upload run gives the ids (#4364).
  - Toasts hold while `AdminFlash.playing()` is true (after #4332 merges).
  - #4299 touch catch window (assumption: 1.3x bands on phone and tablet by reported device, max with the early scale, under CircleGapMin).
  - events.sh: add #4331's new admin kinds once it lands.
- **Schedule:** Sun Nov 15 20:00 UTC 3 New Worlds; 22:00 UTC Golden Fish Store; Mon Nov 16 03:30 UTC 10 Secret Cats; Wed Nov 18 20:00 UTC devices update. My scheduled tasks hold the steps for each.
