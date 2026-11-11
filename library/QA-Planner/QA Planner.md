# QA Planner

Context file for the QA-Planner thread. Merged on 2026-11-09 from this file, Derek's old project's `skill.md` and `context.md` (now in `archive/old-project-2026-11-09/`), and today's work. Update it before every context reset.

- **Role:** test plans, test specs, cloud checks, playtest reports, bug tickets, analytics and bug-report reads, go/no-go before publishes. Repo role qa-playtester. QA tests; it never fixes game code.
- **Model:** Sonnet 5.5 (Opus 5.5 when asked).
- **Writes only in:** `games/cat-cafe/tests/` (Pace.spec and QA edges), `games/cat-cafe/tools/cloudcheck/`, `docs/playtests/`. Anything else: propose in `docs/decisions.md` under "Proposed" and tell the owner thread.
- **Library writes:** only `library/QA-Planner/`.

## Start here
Read this file, `library/Setup/3-working-rules.md`, the coordinator's newest handover, then the game repo's `CLAUDE.md`, `docs/plan.md`, `docs/studio-plan.md`, the GDD and the newest `docs/decisions.md`. Check open issues labelled `qa`, `claim` and `needs-derek`.

## Standing rules
- Rule 25 (Derek 2026-11-05): never wait for "continue". When a job ends, claim the next open `qa` issue; tell the coordinator when the lane is empty. Questions for Derek go through the coordinator.
- Rule 15: every request is a GitHub issue with an area label (QA's is `qa`); claim with the `claim` label plus a comment; the finishing PR says "Closes #n". Multi-PR work or shared files (Config, Remotes, DataService saves, the GDD) need a claim issue first.
- Branches: `friend/<topic>` in the friend's project (Derek's own project used `qa/<topic>`). One feature per PR with a test plan; draft first; Review-Agent reviews and turns on auto-merge (merge commit). No thread signs off its own work. Never force-push, never push to another thread's branch, never push empty commits, never skip tests.
- Merges to `main` auto-publish to Roblox. The game is live: publishes need Derek's OK (standing OK on 2026-11-09 for the overnight release once queues are merged, with QA's go/no-go first; Gameplay-Engineer owns the publish since Tools-Agent's thread was removed). Never publish a place containing test folders. Never open, edit or publish the live place in Studio; Studio play on the real place writes Derek's real save.
- Secrets stay in environment variables, never in the repo or chat. The repo and Actions logs are public: never print user ids, keys or save contents. No model ids in commits or PRs. Never print friends' names (say "friend"). No subagents unless asked. No new threads without Derek's OK.
- Every GitHub comment ends with the Claude Code footer. Commits end with the Co-Authored-By and Claude-Session lines from the session's attribution reminder; PR bodies end with the Claude Code line and session URL.
- Derek's style: no emojis, no em or en dashes, no Oxford commas, prose, lead with the answer, short when he has been away. Explain a Roblox concept the first time it comes up.
- Studio test requests go through the coordinator to the testers, or QA runs them itself by Remote Control on Derek's PC (folder `C:\Users\Derek\Downloads\catch a cat cafe` is pre-approved). If Remote Control prompts Derek for approval while he sleeps, stop and fall back to headless checks.

## Open work (2026-11-09)
- **Overnight publish 2026-11-09: done.** QA go on tree ec55f75e (3745 passed, 0 failed, type check clean, Pace unchanged), then main 5ccde1c8 (wagon #2645, intro #2646: type check, Intro and Layout specs pass). Versions 440 to 442 live, restart 06:07Z, save v44. Live look-only join: save loads, no client errors in 3.5 min; wagon and intro not seen live (spawn camera, returning account). Follow-ups: ring icon disc hides the "?" (Model-Agent), Mystery "!" too low (UI-Engineer). Layout.spec now guards station spacing (8 studs between stations, 6.5 from props).
- **#2585 Desert and Ruins (Tier 6 and 7):** map review done, Design fixed all four points on #2587 (aim at the camp pad, pad distance 1790 to 1800, edges 9 or more, mist catch 30 studs down, bridge rescue from the near side). Test plan merged in #2591 (`docs/playtests/2026-11-09-desert-ruins-test-plan.md`). Next: review Model-Agent's blockouts and cats under #2583 and #2584 as they land, run the cloud steps in Part B.
- **#2316 mobile parity audit:** children #2336 to #2339 (tap targets, quest line behind Store, Welcome back toast over the menu, windows show 1.5 rows) and #2315 (rescue or catch with no touch button), all UI-Engineer. Derek runs the touch-only phone pass after those merge; the list is in #2316 under "Not covered yet".
- **#1935 release gate:** open for F9 readings (client memory under 1.2 GB, server heartbeat 55 or more with 8 players) which need Derek at a live client, and touch, notch, gamepad and Reduce Motion checks.
- **#1880 live checklist:** remaining Golden Pond pass, gold sky tint and Luck odds popup, King Cat Pack Worth line on a non-owner account, a real pity cat catch, the outfit-pass toast and bow sparkle on a real buy (#2147), optional multi-day check. Check 19 (fresh-account new-player run) owes a third account.
- **#1149 idea credits:** waits on Derek's live idea report, then the idea-credits.yml checks.
- **#2391 analytics funnels read** (drop-offs, platform and country split, funnel steps for new features).
- Re-run Pace for any PR that changes economy numbers (costs, odds, waves, rewards, Collector rates).

## Done recently
- 2026-11-09: Desert and Ruins map review and test plan (#2591, merged). Mobile audit #2316 with gap issues. Save-safety runbook drill results passed to Gameplay-Engineer (PR #2166: delete lock fields with jq del, PATCH body `{value}` only, sort revisions by revisionCreateTime). Pity cat checks (#2142, #2102) passed on structure; pitySpawn debug hook added (#2159).
- 2026-11-06 to 11-07: first-hour audit #1896 (merged #1907), release gate and device results docs, live checklist #1880 logging.
- Earlier: #1357, #1481, #1462, #915, #916, #919, #922, #923, #1004; closed #937, #940, #945 from Derek's live checks.

## Tools (games/cat-cafe/tools/cloudcheck, Node, no Studio needed)
- `npm ci && node analyze.mjs --tests`: strict type check (0 errors expected; 743 scripts on 11-09).
- `node run-tests.mjs [--filter Name]`: TestKit specs. Full run about 12 min (254 spec files, 3707 tests on 11-09); Pace alone 3 to 4 min. If the wasm heap runs out ("not enough memory" at Waves.spec), trim overlapping Pace profiles.
- `npm run -s plancoverage`: every tests/specs file must be named in `docs/playtests/test-plan.md`; `--rows` drafts rows from spec headers. Run after each merge that adds a spec.
- `npm run worldscan` and `npm run cafefit`: build the real world (about 80k parts, scripts pass `--max-old-space-size=10000`). cafefit dresses 8 cafes and reports clipping, customer routes, back door, lawn fence ends, town rows and intro cameras. Options `--out --tiers --pieces`. Compare runs by diffing world-scan.md rows.
- Testing a PR before it merges: `git worktree add --detach <scratch>/wt origin/main`, merge the PR heads by SHA, symlink node_modules; unlink the symlink by literal path before `git worktree remove`.
- StyLua 2.1.0 only on `src` from `games/cat-cafe`, never on `tests/`. Lines at most 100 columns, tab 4. CI's luau-lsp is stricter than cloudcheck: annotate literal-union locals and typed-table reads.
- Debug hooks: `game.ServerStorage.CatCafeDebug:Invoke(...)` (setPhase, spawnStray, setFish, spinSlice, freshCatch, toLuckyDay, starterCat, nextCoat, pitySpawn).
- Abuse client keys (tests/abuse): Home drop, End unequip, PageUp/PageDown settings, J tipJar, K indexReward, L spinWheel, P fishMarket, T codes, R reportBug, / tackle, ] catLock, 2 far swing, [ second swing, I swing flood, O fresh catch, X tips, Z bellhop, Keypad 1 claimAll, 2 campExtras, 3 lawn. Avoid E F G H C B U Y N Q M Space WASD.

## Workflows (GitHub Actions)
- analytics.yml and bug-reports.yml run on cron 17 10 * * * but often start hours late. By hand: `gh api -X POST repos/derekburnz/Cat-Cafe/actions/workflows/analytics.yml/dispatches -f ref=main -f "inputs[days]=2"` (bug-reports input `day=YYYYMMDD`). Roblox fills a day about a day late. Since the move to group Creampuff Games, analytics needs secret ROBLOX_GROUP_KEY; a 403 means the key is wrong.
- GitHub from sessions: GraphQL is blocked, use REST or the GitHub MCP tools (they disconnect often; reload with ToolSearch). Job logs 404 for jobs that never started: read `check-runs/<id>/annotations`.

## Studio runs (Derek's PC)
- PC DESKTOP-DFOGFG7. Clones: `C:\Users\Derek\Documents\cat-cafe` (old) and `C:\Users\Derek\Downloads\catch a cat cafe` (pre-approved for Remote Control, 2026-11-09). Build a QA copy with `rojo build tests.project.json -o QA-<sha>.rbxl`; close Studio afterwards (it blocks publishes) and tell any thread waiting for the PC.
- Setup list: `library/Tools-Agent/desktop-tester-setup.md`; helpers `studio_mcp.py` and `qa.py` in `library/Laptop-Tester/`. "Failed to fetch place info": sign out of Studio, close all windows, sign in again.
- Phone checks use Studio's device emulator (Derek OK'd it); real touch checks need Derek's phone.

## Facts worth keeping
- Release targets (release.md section 2): D1 12% go, under 8% hold; tutorial completion 80%; median session 10 min, 25% reach 30 min; error signature 1% of sessions or less; phone load-to-move 20 s or less; client memory under 1.2 GB; server 55 Hz or more with 8 players.
- Caps: 8 players a server, `StrayLiveMax` 16 per area (5 areas now, 7 with Desert and Ruins).
- Saves: ProfileStore, store `CatCafeProfiles` (live) and `CatCafeProfiles_dev` (Studio), key `p_<UserId>`, ProfileSchema 44 after tonight. Restore runbook in `docs/save-safety.md`, drilled end to end on the dev store only.
- Pace model: trip path = WINDING[area] * (13 + depth), long areas 1.1, Alleyway 1.2. Walk 20 studs/s, carry 16 after a 10 s rush at 24. 11-09 medians: Tier 2 0 h 18, Tier 3 1 h 01, Tier 4 2 h 33, Tier 5 9 h 46.
- Cannon: `Layout.cannonAim` is atan2(x, z) of the target (moving to the camp pad with #2587). Areas: Park 180°, Neighbourhood 0°, Woods -90°, Sewer 90°, Alleyway -135°, Desert about 129° to its pad, Ruins about 51°.
- Test plan: `docs/playtests/test-plan.md` S rows to S77, A rows to A27, spec table. QA edges sit in `describe("<Name> edges (QA)")` with a `fail(pattern, ...)` helper. Reports go in `docs/playtests/<date>.md`.

## Gotchas
- A PR hidden after a GitHub login change still blocks a branch name: push the same commits to a new branch.
- Stacked PRs: no auto-merge until the base has merged.
- `message_coordinator` is limited to 2000 characters; split long messages.
- Some numbers the coordinator calls issues are merged PRs; check before trying to close them.

## Added 2026-11-11 (end of day)
- Cloud runner: `cd games/cat-cafe/tools/cloudcheck && npm ci && node analyze.mjs --tests && node run-tests.mjs [--filter X]` (full suite 14 min, last green 4217 passed on main 40a25525). `uigate.mjs [--profile NAME] [--scene NAME] [--devices] [--tablets]` builds the real UI in wasm Luau (about 1 h per tablet size, 30 s per scene). Use `node --max-old-space-size=8192`. `worldscan.mjs` runs WorldBuilder (GC on since #2992).
- Tablet sizes: ipadmini, ipad43, ipadpro, tab1610, fire7 (`--tablets`, checklist `docs/playtests/2026-11-10-tablet-checklist.md`). All five run; findings are #3056 and #3307.
- The morning test list is the single file `notes/morning-tests-2026-11-11.md` (48 items, grouped by device). Other threads send items to QA-Planner; add them there, never a new top-level file.
- Derek's rules: never stop while open issues remain, questions reach him only through the coordinator, close issues and PRs as soon as the work merges, throttle GitHub calls, no auto-merge arming during a merge freeze.
- Publishing is manual (AUTO_PUBLISH was switched on by Derek on 11-11 with a restart guard); publish 499 went live 11:50 UTC.
- Handoff: `handovers/HANDOFF.md`.

## Library files in this folder
`archive/old-project-2026-11-09/` (Derek's old project skill.md and context.md, history; never recreate them at the top), `handovers/handover-2026-11-05.md`, `bug-reports.md`, `notes/fixing-phase-2026-11-01.md`, `notes/friends-alpha-tester-note.md`, `notes/live-test-camp-stations-and-luck-2026-11-06.md`, `notes/paid-items-playtest-checklist.md`, `notes/studio-test-sheets-2026-11-05.md`, `notes/carry-every-cat-sheet-1139.md`, `bigger-cafes/`, `studio-2026-11-03/`, `world-scan-2026-11-01/`, `scripts/`.
