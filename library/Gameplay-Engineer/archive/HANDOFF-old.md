# Gameplay-Engineer handoff (2026-11-12, 00:35 UTC)

Written for the fresh project that takes over from Derek2's old one. Read `Gameplay Engineer.md` (this folder) for the role, and `notes/publish-rules.md` for the publish rules. This file is the latest state and wins wherever they differ.

## NO RESTARTS for now (Derek, 2026-11-11 21:10 UTC)
Lots of players are on. Merges still auto-publish to new servers, but no restart, countdown or migrate step until Derek lifts it. A change that needs a restart merges only if it is safe unrestarted, otherwise hold it and tell the coordinator. The restart steps below are for when he lifts it.

## Restarts (Derek2, 2026-11-11)
- Derek2: "do one restart after arcade is fixed and working and one after all issues". Warnings at 10 min, 2 min and 30 s (publish.yml `warn_players`).
- **Restart 1 is DONE.** The arcade redo #3345 (main c7df4347) went live at 16:37, and every server restarted at 16:47 (publish run 43054696819).
- **Restart 2 is DONE** (2026-11-11). #3335 (trait save v48) merged at 18:51 UTC. The restart publish (run 43083226473, main 2d7dcfc7) warned from 19:03 and every server restarted at 19:13 UTC. Players: 13 before the countdown, 8 at 45-53 s after, 9 at about 3 minutes after. The "Welcome Back Party" event (id restart-1111-1915) ran 19:15-19:25 UTC. swiftPaws5 was set true right after (flags run succeeded).
- **How to run the next approved restart** (same steps): read the player count (`curl -s "https://games.roblox.com/v1/games?universeIds=10773193456"`, field `playing`) and tell the coordinator; dispatch `publish.yml` on main with version_type=Published, restart_servers=true, warn_players=true; when the "Warn players in game" step starts, add a 10-minute `events.yml` event (action add, store live, id `restart-<MMDD-HHMM>`, start = restart moment + 1 minute, minutes 10); read the count again 30-60 s after the "Restart running servers" step finishes and send both numbers to the coordinator.
- **Gotcha: a dispatched publish can be cancelled before it starts.** publish.yml has `concurrency: publish` and GitHub keeps only one waiting run, so every finished main CI run (each fires an automatic publish) replaces a waiting dispatch. Wait until main has no queued `check` runs, then dispatch once.
- AUTO_PUBLISH=true and AUTO_RESTART stays unset. Merges auto-publish to new servers only. Never restart except by those two approved runs.
- Main's CI queue was over an hour behind today. A dispatched publish waited 32 minutes for a runner. Don't cancel other PRs' CI to speed it up.

## State at 2026-11-12 00:35 UTC (written before Derek's "restart all" onto the new cloud environment)
**First thing after the restart:** `cd games/cat-cafe && ./check.sh`, tell the coordinator whether the tools work, then carry on from here. If luau-lsp works locally, CI fix 3 (below) is mostly done by that: just add a line to `tools/cloudcheck/README.md` saying to run `./check.sh` before pushing.

### Mouse Dash (#3296, claimed; Derek: build it, swap it in for Circle Streak, vault Circle Streak, rewards and leaderboard must keep working)
Spec: project Library `Design-Agent/notes/mouse-dash-spec-3296.md` (section 8 is the swap, section 9 the test plan). All PRs are stacked, base main, each branch holds the ones before it.
- #3401 step 1 rules (`claude/mouse-dash-rules`, head dd15a69e), #3403 step 2 server (`claude/mouse-dash-server`, b11c2935), #3405 step 3 window and swap switch (`claude/mouse-dash-window`, 5c7dc8e0): all PASS and SAME_CODE, auto-merge armed.
- #3412 step 4a (`claude/mouse-dash-polish`, bc0ba50b): real pictures, taps on press, close puts the board away. PASS at bc0ba50b; arm it (MERGE) once #3405 has merged, after checking the head with `git ls-remote`. Review-QA's notes to do in step 4b: put the moderation check result for the sheet and the floor on the PR and log both ids where image ids are logged; skip the MouseDash sound moments in UIController when `UI.mouseDash.playing()` is false.
- #3413 step 4b part 1 (`claude/mouse-dash-swap`, 0925fece): arcade_v1 funnel and arcade events in Mouse Dash with the game as last field. NOT yet sent to Review-QA; needs subscribe_pr_activity, assignee derekburnz, labels ui/gameplay.
- Flags: `mouseDash` (off by default), `circleStreak` (on by default; false vaults Circle Streak). `mouseDashMain` no longer exists.
- Art: Model-Agent's sheet and cellar floor (#3400) are uploaded (group owned, Derek's OK). Ids and cells are in `UI/Components/MouseDashLogic.luau` (SHEET, BACKDROP, CELLS). The UI gate cannot draw uploaded pictures.
- Motion-FX-Agent's hooks (`Effects/MouseDashFx`, sound moments) are on main (#3404, #3411) and fit the window as is.
- **Step 4b still to build** (on `claude/mouse-dash-swap` or a branch from it): (1) Circle Streak Hall of Fame page in the Mouse Dash card's Leaderboard tab (frozen ArcadeBoard top 10 and own best; send it in MouseDashState); (2) `ArcadeService.showServerBest` (cabinet prompt line) shows Mouse Dash's server best when `circleStreak` is off; (3) specs proving prizes pay once across both games (paid 10 and 20 in Circle Streak, Mouse Dash pays from 30) and Arcade Legend from either game; the service has no spec runner, so test the shared pure functions `claimAndPay` leans on, or pull that logic into shared; (4) What's New line and cabinet sign "New game: Mouse Dash". Nothing else reads the arcade board (checked with grep: only ArcadeService and Telemetry's `arcade_board_top`).
- **Before `mouseDash` goes on:** Review-QA's Studio run of spec section 9, a real screenshot or clip for Derek (picture rule), the Mouser chat title check against older servers, and tell Derek the swap reaches everyone only as old servers empty (no restarts).
- Pictures so far: project Library `gameplay/mouse-dash/`.

### Failing PR checks (#3408, claimed; Derek: "look in to the issues that pr's keep failing with")
- Fix 1 #3407 (`claude/ci-check-once`, 5cf2bbde): arming auto-merge no longer cancels the running check; a tree that already passed is skipped by a cache mark. PASS, armed. **Owed:** read its second run (the `auto_merge_enabled` one) and tell Review-QA whether every job showed "Already passed?" as a hit and ended in about a minute. Its decisions.md entry may conflict with #3406: merge main, keep both.
- Fix 2 #3409 (`claude/ci-spec-size-guard`, d58f13ac): spec files over 100,000 bytes fail in analyze.mjs. PASS, armed. Follow-up: split ProfileSchema.spec (87,729 bytes).
- Fix 3: local checks did not match CI's luau-lsp. Running a downloaded installer was blocked in the old container; the new environment is meant to have the tools. Patterns CI rejects that analyze.mjs passes: an unannotated local holding a singleton union from a function call (annotate it: `local x: Kind = f()`), and `UI.<name>.key` used above where the keys are added in `UI/init.luau` (use `(UI :: any).<name>`).
- Fix 5 (decisions.md conflicts) needs the lead's OK; not started.

### Swift Paws icon (#3330; Derek's "ok" 2026-11-12 00:24 UTC covers upload and swap)
Upload run 43127260151 (upload-image.yml, path `assets/cat-cafe/exports/icons/CatCafe_Icon_Perk_SwiftPaws.png`, branch `claude/swift-paws-icon`, owner group) was still queued at 00:35. Read its job log for the id, put it in `ShopIcons.Perk_SwiftPaws` (replaces the paw cookie stand-in, comment #3063) in a small PR, check its moderation, and tell Model-Agent. If the run never ran, dispatch it again once #3410 is on main. Do not upload twice.

### Mystic Pool (#3196, #3314)
#3399 part 2 (the screen) was PASS and armed; check it merged. Part 3 owed: open from the station ring (StationOpens, Cannon menu) and hook `UI.mysticPool.play` / `far` to `Effects/MysticPool.roll`. The `traits` switch stays off until then.

### Thread ids
Review-QA-Agent cmsg_01MCxxGJfsqHYWej39x2j9jk5SFFx6iyzrxqoPEvMMm1p5, Design-Agent cmsg_01MCxxGJfsqHYWej39x2j9jkPLZP7qMpebFMmjtM1UJtJw, Model-Agent cmsg_01MCxxGJfsqHYWej39x2j9jkC3guhHVcovdE2EGHQNyHQL, Motion-FX-Agent cmsg_01MCxxGJfsqHYWej39x2j9jkNrad4YEGJyBhNwtniFXoh2.

### Local tool notes
- `cd games/cat-cafe/tools/cloudcheck`: `node analyze.mjs --tests`, `node run-tests.mjs --filter <Name>` (the whole suite takes over 280 s, use filters), `node uigate.mjs --scene <Name> [--profile phone|smallphone|tablet] --out <dir>`.
- In uigate scenes use `FindFirstChild("Name")` (`.Name` is the instance name) and `UIShim.fire(UIShim.eventOf(button, "MouseButton1Down"))` for press events; `press()` fires Activated only.
- Offsets are in UIScale units: divide AbsoluteSize by `Scale.get()`; button heights need `Scale.tapHeight`.

## Gotchas
- **Config.spec** keeps an `expected` table of every top-level Config number (around line 360) plus a `known` table. A new Config number needs a row there AND in data-model.md section 17, or the spec fails with "not in data-model section 17".
- **Pinned save version.** RummageBin.spec and ProfileSchema.spec both pin `ProfileSchema.VERSION`. Bump both when the save version moves.
- **Stale uigate findings.** The uigate merge job reuses old shards, so re-running failed jobs on a stale PR repeats a stale finding (for example "desktop TipJar tap 134x34"). The fix is to merge main into the branch, push, get a re-pass and re-arm. Disable auto-merge before pushing to an armed PR.
- **Arming order:** Review-Agent passes the exact head, then `git ls-remote` to check the head, then draft false, then enable auto-merge (MERGE).
- **worldscan.mjs shim** doesn't wire `CollectionService:HasTag`, so camp baskets show as doubled clipping rows. Ignore them.
- **Barriers (#3351):** inner `*_Barrier` parts in area sets are removed at build. Their art piece gets CanCollide when it's solid, opaque and at least 1 stud tall. For QA (Review-Agent's note): check that newly solid art doesn't block stray spots, landing pads or walk-in rings.
- **Tackle shield:** for 300 s after joining (`Config.TackleShieldSeconds`), nobody can tackle you. Your own tackle ends it early. The chip is in TackleBar.
- **Quick Bait and Big Quick Bait share one timer** (the 1440-minute cap), on purpose. A refused size gets a toast saying so.
- **CI's luau-lsp is stricter than the local analyze** (see fix 3 above for two more patterns). It rejects `pcall(fn, args...)` when fn returns nothing (wrap it in a closure) and `tbl[key] == nil` when the value type is Model or Vector3 (write `not tbl[key]`).
- **UI timing changes** need their scene in `tools/cloudcheck/uigate-scenes.luau` updated or uigate fails.
- **Intro.luau keeps its own copy of the Index Board numbers** from Layout. Change both or Intro.spec fails.
- **decisions.md appends conflict between PRs.** Merge main in and keep both entries.
- **Analytics custom fields** go through `Util/FieldText.clean` (#3375). A comma or slash in a field made Roblox reject the event.
- **Review-QA-Agent cannot arm.** Arm after its PASS on the exact head, and disable auto-merge before any push to an armed PR.
- Never put player names, user ids or model ids in repo, PR or Library text. Secrets stay in repo secrets only.

## Local worktrees (lost with the container)
Everything that matters is pushed. Branches: claude/mouse-dash-rules, -server, -window, -polish, -swap, claude/ci-check-once, claude/ci-spec-size-guard, claude/mystic-pool-screen.
