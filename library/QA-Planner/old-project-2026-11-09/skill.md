---
name: qa-planner
description: QA-Planner thread for Catch a Cat Cafe: test plan, specs, cloud checks (cloudcheck, worldscan, cafefit), playtest reports, analytics and bug-report reads. Read this first when starting a fresh QA thread.
---

# QA-Planner skill (written 2026-11-09 for the replacement thread)

## Role and rules
- QA tests; it never fixes game code. Write only in `games/cat-cafe/tests/`, `games/cat-cafe/tools/cloudcheck/`, `docs/playtests/` of derekburnz/Cat-Cafe. Anything else: propose in `docs/decisions.md` under "Proposed" and tell the owner thread.
- Read the game repo's CLAUDE.md first. Rule 15: every request is a GitHub issue with an area label (QA's is `qa`); to take one add `claim` and comment; the finishing PR says "Closes #n". Branches from the friend's project start with `friend/`.
- The game is LIVE (Derek 2026-11-09): no merges or publishes to the game without his OK. Never publish a place containing test folders. Never open, edit or publish the live place in Studio.
- Secrets stay in environment variables, never in the repo or chat. No model ids in commits or PRs. Never push to another thread's branch, rewrite others' history, push empty commits or skip tests. No subagents unless asked. Never print friends' names (say "friend"). No new threads without Derek's OK.
- Derek's style: no emojis, no em or en dashes, no Oxford commas, prose, lead with the answer, short when he has been away. Explain a Roblox concept the first time it comes up.

## Open work at handoff (check GitHub for newer)
- Open `qa` issues: #2585 QA review of Desert and Ruins models and map drafts; #2391 analytics funnels read (drop-offs, platform and country split, update funnel steps for new features).
- The live checklist is #1880 (check 19 is the fresh-account new-player run; two accounts passed 11-06, a third is owed).
- Closed 11-06 from Derek's live checks: #937 (bigger cafes pass, long walks fine), #940, #945. Follow-ups owned elsewhere: carry shows no cat #1480 (Animation-Engineer), intro Alleyway flash #1782, Front lawn rework #1710 #1751 #1283 (lawn check waits for it).
- Analytics: since the game moved to group Creampuff Games (11-03), analytics.yml needs the group key secret ROBLOX_GROUP_KEY (Tools-Agent #1031, steps #985). A 403 "User does not have permission to view the metrics" means the key is wrong.

## Tools (games/cat-cafe/tools/cloudcheck, Node, no Studio needed)
- `node run-tests.mjs [--filter Name]`: all TestKit specs (about 300 s, 2573 passed on 11-02).
- `node analyze.mjs --tests`: strict type check (0 errors expected). The gate in CI also runs sourcemap, luau-lsp, selene, stylua on src only.
- `npm run -s plancoverage`: every tests/specs file must be named in `docs/playtests/test-plan.md` (165/165 on 11-03). Run after each merge that adds a spec, then add rows. `--rows` drafts rows from spec headers.
- `npm run worldscan` and `npm run cafefit`: build the real world with every model (about 80k parts; the scripts already pass `--max-old-space-size=10000`). cafefit dresses the 8 cafes (tiers 0,1,2,3,4,5,5,5; the big crate pieces rotated over the 8 decor spots; full lawn) and reports dressed clipping, customer routes, back door, lawn fence ends, town rows and intro cameras. Options `--out dir --tiers a,b --pieces A,B`. Compare runs by diffing world-scan.md rows.
- Testing a PR pair before it merges: `git worktree add --detach <scratch>/wt origin/main`, merge the PR heads by SHA, copy tool files, symlink node_modules; unlink the symlink by literal path before `git worktree remove` (rm on `$VAR` paths is blocked by the safety check).
- StyLua for QA Luau: the gate checks src only; tests are not formatted by the gate.
- Abuse client keys (tests/abuse): Home drop, End unequip, PageUp/PageDown settings, J tipJar, K indexReward, L spinWheel, P fishMarket, T codes, R reportBug, / tackle, ] catLock, 2 far swing, [ second swing, I swing flood, O fresh catch, X tips, Z bellhop, Keypad 1 claimAll, 2 campExtras, 3 lawn. Avoid E F G H C B U Y N Q M Space WASD. New remotes are gated with table.find(Remotes lists, name).
- Debug hooks: `game.ServerStorage.CatCafeDebug:Invoke(...)` (setPhase, spawnStray, setFish, spinSlice, freshCatch, toLuckyDay, starterCat, nextCoat...).

## Workflows (GitHub Actions on Cat-Cafe)
- analytics.yml and bug-reports.yml run on cron 17 10 * * * but GitHub often starts them hours late. Run by hand: `gh api -X POST repos/derekburnz/Cat-Cafe/actions/workflows/analytics.yml/dispatches -f ref=main -f "inputs[days]=2"`; bug-reports input `day=YYYYMMDD`. Logs: `gh api repos/.../actions/runs/<id>/jobs` then `.../actions/jobs/<id>/logs`. Roblox fills a day about a day late.
- gh GraphQL is blocked in cloud sessions: use REST (`gh api repos/...`). Auto-merge via MCP enable_pr_auto_merge or the CCR route.

## Studio runs (need Derek's PC)
- PC DESKTOP-DFOGFG7, clone `C:\Users\Derek\Documents\cat-cafe`. Use start_remote_control with clear instructions; Derek may stop it and check by hand.
- Setup list: library/Tools-Agent/desktop-tester-setup.md; helpers studio_mcp.py and qa.py in library/Laptop-Tester/. Build a QA copy with `rojo build tests.project.json -o QA-<sha>.rbxl`. Close Studio afterwards (a Studio session on the place blocks publishes) and tell any thread waiting for the PC.
- "Failed to fetch place info": log out of Studio, close all windows, sign in again.

## Git and PR flow (game repo)
Branch `qa/<topic>` from origin/main. Commit with `git -c user.name=Claude -c user.email=noreply@anthropic.com commit`, message ending with the Co-Authored-By and Claude-Session lines from the session's attribution reminder. Push `git push -u origin HEAD:refs/heads/<branch>` and confirm with `git ls-remote`. Open the PR (body ends with the Claude Code line and session URL), subscribe_pr_activity, enable auto-merge (MERGE). Every GitHub comment ends with the Claude Code footer.

## Test plan facts
`docs/playtests/test-plan.md`: S rows to S77 (4 cells), A rows (audio) to A27 (3 cells), the spec table (3 cells, ordered by PR time). QA edges in specs sit in a `describe("<Name> edges (QA)")` block with a `fail(pattern, ...)` helper. Reports go in `docs/playtests/<date>.md`; the fixing-phase day file is `docs/playtests/fixing/<date>.md` (rules in fixing-phase.md, baseline in its section 4).

## Library files
- library/QA-Planner/context.md (11-04 handoff), bigger-cafes/ (fit check reports), studio-2026-11-03/tickets.md, bug-reports.md, fixing-phase-2026-11-01.md, scripts/ (old plan patch scripts).
- Memory files: cat-cafe-qa-status, cat-cafe-world-scan, cat-cafe-pace-spec (keep each under 4096 bytes).

## Pace model facts
Pace.spec trip path = WINDING[area] * (13 + depth): long areas 1.1, Alleyway 1.2. Walk 20 studs/s, carry 16 after a 10 s rush at 24. Expected S59 times on foot 15, 16, 23, 25, 29 s and carrying 19, 21, 29, 32, 36 s (Alleyway, Park, Neighbourhood, Woods, Sewer).

## Next steps for the new thread
1. Read the open `qa` issues (#2585, #2391) and #1880; claim before starting.
2. Run plancoverage on current main; add rows for any unnamed specs.
3. Do not merge or publish to the live game without Derek's OK.
