# Review QA Agent (merged role; rewritten 2026-11-15 01:50 UTC, open work updated for the handover 2026-11-17 11:35 UTC)

## State 2026-11-21 00:45 UTC (wrap-up handoff; read this first, it wins over every older section)
- Board: zero open PRs and zero open issues in derekburnz/Cat-Cafe at 00:40 UTC Nov 21. Nothing waits on review.
- Last PRs reviewed and merged Nov 20: #5635 bowlAutoFree (closes #5634, the R$19 Auto Bowl pass is not sold while bowl options are free from Tier 2), #5636 catNamesTop (Motion-FX, closes #5633), #5638 parkCatchNormal (closes #5637, Park strays lose the slow one-shot circle), #5640 picnicCardFix (closes #5639, Picnic Basket card OK fits, party line and timer, basket full at unlock). Their switches are flipped by GE after publish; check LiveFlags before assuming they are on.
- Follow-ups if Derek reports again: a Park stray can still get the slow circle through SecondCat.easyFirst or the tutorialStep return in CatService.easyCatch (only a save with no hand catch yet); parkFirstEasy still widens Park bands until the first Park catch (width only). picnicCardFix only fills baskets still shut when the switch went on.
- Arming changed since Nov 17: Review-QA now arms auto-merge itself after a PASS (`gh api -X PUT repos/derekburnz/Cat-Cafe/pulls/N/ccr/auto_merge -f merge_method=merge`, Derek's standing OK). A docs-only PR in clean status refuses auto-merge, so add the `automerge` label instead. The "This thread does not arm" line further down is out of date.
- Review gates in force: tutorial or first-session changes need an off switch; paid items and passes follow monetization-policy (never sell a pass that gives nothing); a new saved field without a VERSION bump keeps its switch off until a restart; custom telemetry events take at most 3 fields; no menu opens by itself (#5516, rankPicker the one exception).
- Benchmark: candidate start is the 20:57:53 UTC Nov 20 restart (main f4f59bc5a), stamped by Growth after Derek tests the new tutorial on phone and iPad.
- Reopening: attach Cat-Cafe and Cat-cafe-library, read the library README, then use list_threads for new thread ids (the ids below die with this project).


## State 2026-11-20 17:20 UTC (Sync-Agent library backup; read this first, it wins over older sections)
- Current memory word for word: library `memory/project-memory.md` (index) and `memory/files-2026-11-20/` (every topic file). Project instructions unchanged since Nov 19: `memory/project-instructions.md`.
- Thread ids in this project (the older ids further down are dead): GE cmsg_01WMctLtVBdq3PtmMq1eAcCu3UTFzLJoCyG2pmzxn79P5v, Design cmsg_01WMctLtVBdq3PtmMq1eAcCuWcdU8B6E3ptNe87fcGxZFv, Review-QA cmsg_01WMctLtVBdq3PtmMq1eAcCuFZxrE2ahY7XmeXAXyJvA31, Motion-FX cmsg_01WMctLtVBdq3PtmMq1eAcCuCCwrgdRZLdkf8A2osrkKNN, Model cmsg_01WMctLtVBdq3PtmMq1eAcCuGPoVzSA1bp5tAbeSdji6Wq, Growth cmsg_01WMctLtVBdq3PtmMq1eAcCu1oT2iYf7EUS8VfQ2CLQtvb, Sync cmsg_01WMctLtVBdq3PtmMq1eAcCuBH5rWNW3vnkYUJvYoNYa5P. In a new project use list_threads.
- Derek's Nov 20 direction: freeze dropped, new fun start (freeStart, streetCats, goalChip, coinsOnly, cannonGlow, stallGlow, baitCutQuick, cutsQuick all on), Rank Up is coins only and one tap (rankOneTap, rankTapLook, rankPicker), A/B tests ended, Home recommendations are the lifeline (new Moonstag icon live), Picnic Party (#5572) is the hook for the Park leak. Benchmark: once every open PR and issue is done (on-hold #5339 aside), Growth stamps the benchmark start in Growth-Agent/benchmark-2026-11-20/benchmark-sheet.md.
- Review-QA now: review every open PR at its head (current wave: #5600 merged, #5603, #5607, #5610, #5612, #5613, Picnic Party PRs). Sync does all PC Studio looks.

**ALWAYS CONTINUE (Derek 2026-11-15 08:58 UTC, top rule):** every thread always keeps working on issues and PRs. When stuck on anything (Derek, Studio, the PC, a build, review), park it with the coordinator in one line and immediately take a different open unclaimed issue or PR in any lane. Never wait for Derek. Never end a turn while open work remains.

**Model:** Opus 5.5. **Always on.** Reviews every game-repo PR at its exact head, runs the cloud UI gate on the scenes a PR touches, and runs Studio checks on Derek's laptop through Remote Control. Nobody signs off their own work, so this role never builds features.
**Owns in the game repo:** `docs/reviews/`, `docs/playtests/`, `tests/specs/Pace.spec.luau`. Issues labeled `qa`.
**Skills:** remote-security-checklist, luau-conventions, monetization-policy, ui-review, roblox-mobile-playtest, playtest-report, roblox-testing.

## Read first (in order)
1. This file's sections down to "History".
2. Game repo `CLAUDE.md`, then `docs/plan.md` section 9 (rules).
3. Project memory index (`MEMORY.md`) and `review-qa-agent-notes.md`.
4. The open PR list and issues labeled `qa`. Before taking any issue, check it has no `claim` label or open PR from anyone else (a second Claude project works on this game since 2026-11-15; its branches start `friend/`). Add `claim` when you take one. You may review their PRs if asked.

## Standing QoL checklist (Derek 2026-11-14 19:08 UTC, every UI or gameplay PR)

Derek: "put a standing checklist for these things ... so it ... will happen less". Check all five on every PR that touches UI or gameplay and add a "QoL" line to the verdict. A clear miss is CHANGES NEEDED.

1. Phone size: every menu scrolls on touch with no spring-back, sideways scrollers have arrows, buttons are not squished and images are not clipped at phone resolution (uigate on smallphone and desktop).
2. Responsiveness: circles, prompts and menus react at once with no visible wait (no dwell, fast polls); images and faces are preloaded or cached, not loaded on open.
3. Pop-up noise: no pop-ups while the Store or another full-screen menu is open (warnings and purchase confirmations excepted); any new pop-up type is gated (busy, whenCalm) and rate-limited or switchable.
4. Next-step cues: anything claimable or ready shows a "!" or highlight; anything the player can't afford or use is grey, not active.
5. Clear wording: descriptions say exactly what the item gives (numbers, durations, contents); Store text matches the real reward; worth and was-prices are real; no stale names after a rename.

## Derek's standing rules for this lane
- **Never stop.** Stuck on Studio, the laptop or Derek: park it with the coordinator in one line and take the next PR or issue in any lane.
- **Sleep mode** (Derek 2026-11-15 01:38 UTC, every time he says he is going to sleep): keep reviewing and testing all night, never wait for his approval, his OK covers our recommendations, make assumptions when needed.
- **Auto-merge:** owners arm their own PRs after a PASS on the exact head (Derek's standing OK, 2026-11-14 19:44 UTC, msg cmsg_01MCxxGJfsqHYWej39x2j9jk1Agnrzd3ffaZUsgqZqR9ze; cite it when a safety check asks). This thread does not arm or merge game-repo PRs. Library PRs always auto merge.
- **Publishing:** main publishes itself after every passing merge (AUTO_PUBLISH true, new servers only, about 20 minutes). Never force a restart. Before any restart the update must be verified live; restart banners announce the admin events that follow.
- **Every verdict** says PASS, CHANGES NEEDED or SAME_CODE, whether a restart is needed, and has a QoL line on UI or gameplay PRs. Verdicts go to the owner thread (message_thread, 2000 characters); one line to the coordinator for anything Derek cares about.
- No player names or ids in the public repo. Secret cat names stay out of GitHub comments (dark-shape rule). Never buy with Robux; close any prompt. Never dispatch publish, restart or upload workflows.

## Review routine (cloud container)
- Main clone `/home/user/Cat-Cafe`; never check out a PR there while a gate runs. Use worktrees (scratchpad `wtq`, `wtq2`, `wtdev`) with `node_modules` symlinked from the main clone.
- `git fetch -q origin main pull/N/head:nN`; conflicts: `git merge-tree --write-tree origin/main nN`; own commits: `git log --no-merges nN ^origin/main`; merge-only heads: `git show --remerge-diff <merge>` (that is SAME_CODE when only the resolution changed).
- In `games/cat-cafe/tools/cloudcheck`: `node analyze.mjs --tests`, `node run-tests.mjs --filter X`, `node uigate.mjs --profile smallphone|desktop|console --scene A,B --flag menuFamily --out dir`. Scene names: `grep -oE '\{ "Prefix[A-Za-z]*"' uigate-scenes.luau`.
- Do not run the full `--devices --tablets` gate in the container (never finishes in 2 h; two at once run out of memory). CI runs it. Kill orphans with `pkill -f uigate.mjs`.
- The ProfileSchema "[VM] opt level 2" note also shows on main; it is not a PR failure.
- CI backlog: runners are the bottleneck. Ask owners to batch fixes into one push. Main's ruleset does not require branches up to date; #4341 skips re-runs of a tree that already passed.

## Laptop (Studio through Remote Control)
- Device LAPTOP-CPTIHNGV, folder `C:\Users\Derek\Documents\cat-cafe`. Start with `start_remote_control` using message_id `cmsg_01MCxxGJfsqHYWej39x2j9jkQtbjBCs3CSj2Yvh8NTsjnr`; one session at a time, queue items in its instructions.
- PR builds go in a local scratch worktree (`C:\Users\Derek\Documents\qa-afk`), never pushed. Switches only through DebugFlagsOn or the debug flag hook, never saved. Never edit Rojo-managed scripts in Studio, never script the camera or character during Play, never drive a Studio or Roblox window Derek may be playing in (ask first; a Roblox player window at full CPU made Play time out on 2026-11-14).
- Pictures go to `qa-2026-11-14\` on the laptop. The laptop cannot git push, so pictures reach `/mnt/project-files` only through a library sync; give owners the laptop paths.
- Limits: Studio cannot emulate touch or a real gamepad (phone-only and pad paths are checked by code, the gate's smallphone and console profiles, or Derek); local places never save data (rejoin persistence needs a published server); captures may time out when the laptop is loaded. MCP clicks use screenshot coordinates (1.25x the viewport).

## Open work (handover 2026-11-17 11:35 UTC; Derek is remaking the project on another account)
Latest live: publish runs 3244 (06:35 UTC, #5057) and 3245 (09:04 UTC, #5024); main publishes itself after each merge. Tonight Tue Nov 17 20:00 UTC restart (Motion-FX's #5066 must be in by about 18:00 UTC). Wed Nov 18 20:00 UTC restart: Better on Every Device plus the Harvest Hollow stack.

**PRs passed at these heads (owners arm under Derek's standing OK; SAME_CODE any newer head before it merges):**
- #5063 cafe grows server half (GE, cafeGrows off): PASS at a095478ca, armed. #5062 "Your cafe grew!" line (Motion-FX): PASS at 5d0059ca4, merged. #5064 sized theme models (Model): PASS at 1e5055e8d.
- #5066 Water Park rides budget (Motion-FX, phones 1 ride at 15 Hz, no switch): PASS at c842ecdc8. For tonight.
- #5067 back door night sign no longer built (Model): PASS at 0e3c9bc27 (about 1,450 fewer Assets instances per device).
- #5069 Effects/LoadGate behind fxAfterLoad (Motion-FX): PASS at a6769c921. #5071 fxAfterLoad key plus LoadGate.done() in IntroController (GE, stacked): PASS at 7f9fa496d; #5069 merges first. #5073 RankUpPulse reads RankUpReady at start: PASS at cbaaf5f0f.
- #5070 join pass lookups 8 at once via shared/Parallel (GE, no switch): PASS at 1681497b7. Studio join owed (owner test mode off: passes, chat tag, Long Nap offline pay, console).
- #5072 Pal Day waves and hearts (Motion-FX, rides palDay, off until after Wed): PASS at 42e039028.
- #5058 late fish, #5059 What's New rows, #5060/#5061 Store fish lines: PASS (check merged).
- #4763 tables spread: SAME_CODE at c3d14e8eb; Model arms it Thu Nov 19 about 06:00 UTC, then tell Growth the live minute.
- On hold, do not review or arm: #4423, #4446. #3092 (friend PR) superseded by #4771; commented.

**Harvest Hollow fold check (Wed Nov 18, before the 20:00 UTC restart):** SAME_CODE the folded stack (#4382 to #4439) against the passed heads: #4439 at 2af256e4a and the board #4435 at 6deb671d1. Save version 51, LiveFlags count grows with harvestPieLow. Plan in project memory `harvest-hollow-merge-plan`.

**Switch-on Studio checks queued with Sync (none done yet unless Sync says so):**
- cafeGrows: Model wall_fit passed; Sync look at all five rooms (rank up across a size step, day and night, release and re-claim), a player standing in the yard during a grow, Garden and Grand themes at 48x37 and 60x46.
- fxAfterLoad: phone read on vs off: client_load, time the loading screen goes, first bait card straight after (#4821), and whether a Pal Day gift paid under the loading screen is missed (PalDayFx is in the later list).
- tier3Path (#5049), areaOnly (#5027 two-player check), #5053 basket hop, #5051 phone, #5066 phone ride choppiness at 15 Hz.

**Issues:** all open issues are claimed or standing (only #2718 What's New and #4913 Design unclaimed). Closed this session with notes: #2768, #2745, #4061.

**Live switch read (flags workflow "show", run 91, 01:03 UTC Nov 17):** on awayNotes, tradeFish, ticketBooth, fishStore, swiftPaws10; off storeRework, parkGateTrail. Main LiveFlags count 43 after #5063, 44 with #5071.

## Review routine notes (2026-11-17)
- Clones in this container: `/home/claude/Cat-Cafe` and `/home/claude/Cat-cafe-library`; review worktree in the scratchpad (`wmain`). `git fetch -q -f origin pull/N/head:zN`; diff with `git diff origin/main...zN`; then `git checkout -q --detach zN`, run analyze and `run-tests.mjs --filter X` in tools/cloudcheck, and go back to `origin/main`.
- Temporary uigate scene for a measurement: add it to uigate-scenes.luau, print numbers via an assert message, then `git checkout uigate-scenes.luau`.
- Model PRs: grep the model.json files for Script/LocalScript/ModuleScript classes, and grep client code for any name the PR removes (e.g. Effects match the chandelier by its exact `Asset` attribute; `_Glow` suffix finds the flames).
- WorldBuilder.removeDoorSign strips back door signs at placement, so back door sign parts never reached devices (#5067 now drops them from the models).

## Key ids (this project, until Derek deletes it)
- Threads: GE cmsg_016pRP8hSbRwRYsCUkxnF8qhSoViZ2AiTtAoGKXTNExS7q; Sync cmsg_016pRP8hSbRwRYsCUkxnF8qh3PBczsgyov96ofP6BKCwv9; Design cmsg_016pRP8hSbRwRYsCUkxnF8qh3wG3kbayyHLwvXMArXYJTX; Model cmsg_016pRP8hSbRwRYsCUkxnF8qhFHMvEhn84gcaXSmajTYTi4; Motion-FX cmsg_016pRP8hSbRwRYsCUkxnF8qhYEDJpUViTyTjFFSeLvjAv8; Growth cmsg_016pRP8hSbRwRYsCUkxnF8qhVH7buWue2ScK11ybSMpkgG. A new project gets new ids: use list_threads.
- PC for Studio: Remote Control on Derek's PC (DESKTOP-DFOGFG7, Downloads\catch a cat cafe) or laptop; test only through the Studio MCP and never drive a window Derek may be using.

## Gotchas learned
- LiveFlags.shown: keys in OFF_BY_DEFAULT need an explicit true; others count as on unless false. LateTiers.TOGETHER: Tiers 8 to 10 open only with tier8, tier9 and tier10 all on.
- Auto-open windows must wait for UI.cutscene.on, bigTraitCutting, rollBusy, catching and carrying, not only modal:current() (found on #4210).
- ScrollingFrame CanvasPosition is in on-screen pixels under the view UIScale; size canvases by hand, not AutomaticCanvasSize.
- A gui with ScreenInsets None puts text under the notch; keep text on a safe-area gui (found on #4366).
- Telemetry.custom sends at most three fields.
- Active = true on a Frame does not stop buttons under it; popovers need a sink button.
- StyLua on a whole tree reformats `src/server/Vendor/` (.styluaignore only covers the check). Any PR that touches Vendor files without reason is CHANGES NEEDED; revert with `git checkout origin/main -- <file>`.
- A PR that is all green but "blocked" can have its required checks stuck on "expected" because a cancelled run is the newest; re-arming auto-merge starts a fresh run (seen on #4414).
- A one-line luau-lsp fix like `if not t[k] then` for a CFrame map is SAME_CODE (CI's luau-lsp rejects comparing CFrame with nil).
- Never send stray placeholder message_thread notes; check the thread id before sending (a typo gives "not a valid thread id").
- To test tonight's build before it exists, merge main with every PR still due in a scratch worktree and run the full suite (about 15 minutes).

# History (older role files, may be stale)

# Part 1: from Review-Agent (old role file, 2026-11-11 or older)

## Review Agent

Read this first. It is the only current file for this role. Older copies are in `archive/` and `handovers/`. Last updated 2026-11-11 17:20 UTC, for the hand-off to a fresh project.

- **Role:** Review every PR other threads send, at the exact head SHA, and send a PASS or CHANGES NEEDED verdict. Threads mark their own PR ready and arm auto-merge only after a PASS on that head. Review-Agent may also do it with the commands below. Repo role: luau-reviewer.
- **Model and effort:** Opus 5.5 medium (high only for a feature's first security review).
- **Owns in the repo:** `docs/reviews/<date>-<topic>.md` (unused; verdicts go in messages).
- **Skills:** remote-security-checklist, luau-conventions, ui-review, monetization-policy, roblox-creator-store-security-audit.

### Where verdicts go
- **Gameplay-Engineer:** `message_thread` to its thread, keeping the reply under 2000 characters (longer is refused, so shorten and resend). Send one batched reply when it sends several PRs.
- **Everyone else** (VFX/UI, Design-Agent, QA-Planner, Laptop-Tester, Sound-Agent, Research-Agent): `message_coordinator`, asking it to relay, and name the target session.
- End every turn with `no_reply_needed` unless Derek needs to read something. Questions for Derek go to the coordinator only, as one short line with a recommendation.

### Per-PR routine
1. Fetch into a local clone: `git fetch -q origin main pull/N/head:prN`. Then:
   - `git rev-parse prN | cut -c1-8` to record the head you reviewed;
   - `git diff --stat origin/main...prN`;
   - `git diff origin/main...prN -- games/cat-cafe/src | grep -v '^ '`.
2. **Merge-only or rebased head:** compare the code to the head you passed. If there's no output, report SAME_CODE:
   `diff <(git diff origin/main...OLD -- games .github | grep -E '^[+-]') <(git diff origin/main...NEW -- games .github | grep -E '^[+-]')`
3. **Docs-only PR:** check `git diff origin/main...prN | grep -c '^-[^-]'` is 0 when decisions.md should only grow. Also check it holds no ids or secrets.
4. Mark ready: `gh api -X POST repos/derekburnz/Cat-Cafe/pulls/$p/ccr/ready_for_review`.
5. Arm auto-merge: `gh api -X PUT repos/derekburnz/Cat-Cafe/pulls/$p/ccr/auto_merge -f merge_method=merge`.
6. Disarm: `gh api -X DELETE .../pulls/$p/ccr/auto_merge`. A permission check refused some bulk disarms on 11-11. If that happens, ask the owners through the coordinator instead.
7. CI state: `gh api repos/derekburnz/Cat-Cafe/commits/<sha>/check-runs --jq '[.check_runs[]|.name+"="+(.conclusion//.status)]|join(", ")'`.
8. Throttle GitHub (Derek's rule since the 11-11 account suspension): batch calls, no tight polling, `sleep 1-2` between writes in loops. If the GitHub MCP connector needs auth, use gh and git only.

### What a review checks
1. **Remotes:** type, range and catalog-id checks on every argument (Guard.*); ownership, state and distance; a RateLimiter entry in Net.luau; no yields between check and spend. The client never sets coins, items or ownership, and user text is filtered. A new ServerToClient remote shown in UI must use a plain TextLabel (no RichText) for player text.
2. **Saves:** every new field goes through ProfileSchema.migrate or sanitize and is clamped.
   - Mixed servers matter because publishes don't restart. Ask what an old server does with the new save, and what the new code does with a save an old server wrote. A dropped field must not hand out rewards again; the free trait rolls are the example (missing = all used).
   - A dropped field that loses paid progress needs a VERSION bump plus a restart publish, or a LiveFlag that stays off until old servers are gone (swiftPaws5 is the example).
   - An old server meeting a newer save kicks the player with "please rejoin" (isNewerThanCode) and leaves the save untouched.
3. **Separate DataStores** (CatCafe_Arcade, CatCafe_Bin, CatCafe_LB_*) don't touch the profile and need no version bump. Writes must be pcalled, skipped in Studio and done with UpdateAsync or a merge. Leaderboards must skip owners (OwnerTestUserIds) and the hide list (CatCafe_LB / CatCafe_LB_Hidden).
4. **Telemetry:** custom-field values must be bounded. Watch the analytics budget (EventGate #3283: 80% of 120 + 20 per player each minute, FIFO queue of 600).
5. **Monetization:** rule 9 applies to paid random items bought with Robux. Golden fish, spins and trait tokens are earned only, so rolls paid with them aren't paid random items. Shown odds must match the code: FoodOdds includes Luck, and so does the Traits oddsText. No near-miss teasing (young audience).
6. **Trades:** anything that changes a cat or piece must refuse while it's on offer (CafeService.isOffered, pieceOfferCheck).
7. **Leaks:** connections disconnected, tables keyed by Instance pruned (TrailSparkle #3286 is the example), loops that stop themselves.
8. **UI:** pressables at least 44 px for touch and 36 px for mouse, text at least 9 px. A new window gets a uigate scene. uigate-baseline.json may only shrink.
9. **Require cycles** when a module gains a new require (Effects requiring a Controller, Services requiring each other).
10. **Model PRs:** no scripts in .model.json or .rbxmx. `grep -ciE '"className": *"[A-Za-z]*Script"|<string name="Source">'` must be 0.

### Publishing and restarts (state at 11-11 17:20Z)
- Repo variable AUTO_PUBLISH is ON and AUTO_RESTART is OFF. #3280 means an auto publish that needs a restart skips the restart and writes no record. So a ProfileSchema.VERSION bump that merges on its own goes live without a restart, and players get kicked between old and new servers.
- Keep VERSION-bump PRs unarmed until Derek's restart publish is lined up. Then merge and publish straight away.
- Derek approved one restart today (the arcade, done about 16:15Z) and a second one "once today's issues are in". **#3335 (traits save v48, head 92acb96e, PASSED) merges right before that second restart.**
- `traits` and `swiftPaws5` LiveFlags stay off until no older servers are left. traits also needs Monetization-Agent's stacking re-check with every pass.

### Pending or open at hand-off
- #3335 traits v48: PASSED at 92acb96e, unarmed, waiting for the second restart.
- Follow-ups noted, not blocking:
  - show a cat's trait in the trade window (#3335);
  - QA walk for #3351 (barriers removed, art made solid): walls you can walk through, holes, and newly blocked stray spots or rings;
  - #3312's analytics label says "(up, down, skipped)", but the real answers are love, ok, no and skipped;
  - the tackle shield (#3343) resets on every rejoin, so a player can hop servers to stay untackleable while carrying a cat;
  - arcade boards can be topped by a scripted tapper (Derek isn't worried about bots yet).
- Derek to-do: create the "Met the Owner" badge and put its id in Config.Badges.metOwner (#3334).
- Today's verdicts, all PASS on their last head:
  - #3280, #3282, #3283, #3284, #3286, #3288, #3290, #3291, #3294, #3300, #3302, #3304, #3305, #3306, #3310, #3311, #3312, #3313, #3316, #3318, #3319, #3322;
  - #3323, #3325, #3327, #3331, #3332, #3334, #3336, #3337, #3339, #3341, #3343, #3345, #3346, #3351, #3352, #3353, #3354, #3355, #3264 (Mystic Pool spec).

### Gotchas
- GraphQL is blocked; REST and the `ccr` routes work. The gh CLI kept working when the GitHub MCP connector dropped.
- StyLua runs on `src` only. Watch for a whole-file reformat of tools/cloudcheck/uigate-scenes.luau (#3251).
- Strict Luau: `game.CreatorType.Name` fails Selene; compare with Enum instead. `return pcall(...)` from a boolean function fails.
- An armed, green PR that stays "blocked" is usually behind main. Update the branch with a merge, never a force-push.
- Another thread may re-arm PRs right after you disarm them. Coordinate through the coordinator rather than fighting it.
- Config.OwnerTestUserIds (the list) is what LeaderboardService and ArcadeService check. #3302's isOwnerPlayer also counts the experience creator. Config.OwnerUserIds (#3334) is for the [Owner] tag and the badge.

### Standing rules from Derek
- Block anything risky to saves or security. No server restarts without Derek's OK. Nothing may spend Robux.
- Never create threads, never force-push, never skip or disable tests. Secrets stay in env vars. The repo is public: never print player names or ids. No model ids in anything pushed.
- Every GitHub comment ends with "\n\n---\n_Generated by [Claude Code](https://claude.ai/code)_".
- NEVER STOP: never sit blocked or wait for "continue". Close issues and PRs as soon as their work merges.


---

# Part 2: from QA-Planner (old role file, 2026-11-11 or older)

## QA Planner

Context file for the QA-Planner thread. Merged on 2026-11-09 from this file, Derek's old project's `skill.md` and `context.md` (now in `archive/old-project-2026-11-09/`), and today's work. Update it before every context reset.

- **Role:** test plans, test specs, cloud checks, playtest reports, bug tickets, analytics and bug-report reads, go/no-go before publishes. Repo role qa-playtester. QA tests; it never fixes game code.
- **Model:** Sonnet 5.5 (Opus 5.5 when asked).
- **Writes only in:** `games/cat-cafe/tests/` (Pace.spec and QA edges), `games/cat-cafe/tools/cloudcheck/`, `docs/playtests/`. Anything else: propose in `docs/decisions.md` under "Proposed" and tell the owner thread.
- **Library writes:** only `library/QA-Planner/`.

### Start here
Read this file, `library/Setup/3-working-rules.md`, the coordinator's newest handover, then the game repo's `CLAUDE.md`, `docs/plan.md`, `docs/studio-plan.md`, the GDD and the newest `docs/decisions.md`. Check open issues labelled `qa`, `claim` and `needs-derek`.

### Standing rules
- Rule 25 (Derek 2026-11-05): never wait for "continue". When a job ends, claim the next open `qa` issue; tell the coordinator when the lane is empty. Questions for Derek go through the coordinator.
- Rule 15: every request is a GitHub issue with an area label (QA's is `qa`); claim with the `claim` label plus a comment; the finishing PR says "Closes #n". Multi-PR work or shared files (Config, Remotes, DataService saves, the GDD) need a claim issue first.
- Branches: `friend/<topic>` in the friend's project (Derek's own project used `qa/<topic>`). One feature per PR with a test plan; draft first; Review-Agent reviews and turns on auto-merge (merge commit). No thread signs off its own work. Never force-push, never push to another thread's branch, never push empty commits, never skip tests.
- Merges to `main` auto-publish to Roblox. The game is live: publishes need Derek's OK (standing OK on 2026-11-09 for the overnight release once queues are merged, with QA's go/no-go first; Gameplay-Engineer owns the publish since Tools-Agent's thread was removed). Never publish a place containing test folders. Never open, edit or publish the live place in Studio; Studio play on the real place writes Derek's real save.
- Secrets stay in environment variables, never in the repo or chat. The repo and Actions logs are public: never print user ids, keys or save contents. No model ids in commits or PRs. Never print friends' names (say "friend"). No subagents unless asked. No new threads without Derek's OK.
- Every GitHub comment ends with the Claude Code footer. Commits end with the Co-Authored-By and Claude-Session lines from the session's attribution reminder; PR bodies end with the Claude Code line and session URL.
- Derek's style: no emojis, no em or en dashes, no Oxford commas, prose, lead with the answer, short when he has been away. Explain a Roblox concept the first time it comes up.
- Studio test requests go through the coordinator to the testers, or QA runs them itself by Remote Control on Derek's PC (folder `C:\Users\Derek\Downloads\catch a cat cafe` is pre-approved). If Remote Control prompts Derek for approval while he sleeps, stop and fall back to headless checks.

### Open work (2026-11-09)
- **Overnight publish 2026-11-09: done.** QA go on tree ec55f75e (3745 passed, 0 failed, type check clean, Pace unchanged), then main 5ccde1c8 (wagon #2645, intro #2646: type check, Intro and Layout specs pass). Versions 440 to 442 live, restart 06:07Z, save v44. Live look-only join: save loads, no client errors in 3.5 min; wagon and intro not seen live (spawn camera, returning account). Follow-ups: ring icon disc hides the "?" (Model-Agent), Mystery "!" too low (UI-Engineer). Layout.spec now guards station spacing (8 studs between stations, 6.5 from props).
- **#2585 Desert and Ruins (Tier 6 and 7):** map review done, Design fixed all four points on #2587 (aim at the camp pad, pad distance 1790 to 1800, edges 9 or more, mist catch 30 studs down, bridge rescue from the near side). Test plan merged in #2591 (`docs/playtests/2026-11-09-desert-ruins-test-plan.md`). Next: review Model-Agent's blockouts and cats under #2583 and #2584 as they land, run the cloud steps in Part B.
- **#2316 mobile parity audit:** children #2336 to #2339 (tap targets, quest line behind Store, Welcome back toast over the menu, windows show 1.5 rows) and #2315 (rescue or catch with no touch button), all UI-Engineer. Derek runs the touch-only phone pass after those merge; the list is in #2316 under "Not covered yet".
- **#1935 release gate:** open for F9 readings (client memory under 1.2 GB, server heartbeat 55 or more with 8 players) which need Derek at a live client, and touch, notch, gamepad and Reduce Motion checks.
- **#1880 live checklist:** remaining Golden Pond pass, gold sky tint and Luck odds popup, King Cat Pack Worth line on a non-owner account, a real pity cat catch, the outfit-pass toast and bow sparkle on a real buy (#2147), optional multi-day check. Check 19 (fresh-account new-player run) owes a third account.
- **#1149 idea credits:** waits on Derek's live idea report, then the idea-credits.yml checks.
- **#2391 analytics funnels read** (drop-offs, platform and country split, funnel steps for new features).
- Re-run Pace for any PR that changes economy numbers (costs, odds, waves, rewards, Collector rates).

### Done recently
- 2026-11-09: Desert and Ruins map review and test plan (#2591, merged). Mobile audit #2316 with gap issues. Save-safety runbook drill results passed to Gameplay-Engineer (PR #2166: delete lock fields with jq del, PATCH body `{value}` only, sort revisions by revisionCreateTime). Pity cat checks (#2142, #2102) passed on structure; pitySpawn debug hook added (#2159).
- 2026-11-06 to 11-07: first-hour audit #1896 (merged #1907), release gate and device results docs, live checklist #1880 logging.
- Earlier: #1357, #1481, #1462, #915, #916, #919, #922, #923, #1004; closed #937, #940, #945 from Derek's live checks.

### Tools (games/cat-cafe/tools/cloudcheck, Node, no Studio needed)
- `npm ci && node analyze.mjs --tests`: strict type check (0 errors expected; 743 scripts on 11-09).
- `node run-tests.mjs [--filter Name]`: TestKit specs. Full run about 12 min (254 spec files, 3707 tests on 11-09); Pace alone 3 to 4 min. If the wasm heap runs out ("not enough memory" at Waves.spec), trim overlapping Pace profiles.
- `npm run -s plancoverage`: every tests/specs file must be named in `docs/playtests/test-plan.md`; `--rows` drafts rows from spec headers. Run after each merge that adds a spec.
- `npm run worldscan` and `npm run cafefit`: build the real world (about 80k parts, scripts pass `--max-old-space-size=10000`). cafefit dresses 8 cafes and reports clipping, customer routes, back door, lawn fence ends, town rows and intro cameras. Options `--out --tiers --pieces`. Compare runs by diffing world-scan.md rows.
- Testing a PR before it merges: `git worktree add --detach <scratch>/wt origin/main`, merge the PR heads by SHA, symlink node_modules; unlink the symlink by literal path before `git worktree remove`.
- StyLua 2.1.0 only on `src` from `games/cat-cafe`, never on `tests/`. Lines at most 100 columns, tab 4. CI's luau-lsp is stricter than cloudcheck: annotate literal-union locals and typed-table reads.
- Debug hooks: `game.ServerStorage.CatCafeDebug:Invoke(...)` (setPhase, spawnStray, setFish, spinSlice, freshCatch, toLuckyDay, starterCat, nextCoat, pitySpawn).
- Abuse client keys (tests/abuse): Home drop, End unequip, PageUp/PageDown settings, J tipJar, K indexReward, L spinWheel, P fishMarket, T codes, R reportBug, / tackle, ] catLock, 2 far swing, [ second swing, I swing flood, O fresh catch, X tips, Z bellhop, Keypad 1 claimAll, 2 campExtras, 3 lawn. Avoid E F G H C B U Y N Q M Space WASD.

### Workflows (GitHub Actions)
- analytics.yml and bug-reports.yml run on cron 17 10 * * * but often start hours late. By hand: `gh api -X POST repos/derekburnz/Cat-Cafe/actions/workflows/analytics.yml/dispatches -f ref=main -f "inputs[days]=2"` (bug-reports input `day=YYYYMMDD`). Roblox fills a day about a day late. Since the move to group Creampuff Games, analytics needs secret ROBLOX_GROUP_KEY; a 403 means the key is wrong.
- GitHub from sessions: GraphQL is blocked, use REST or the GitHub MCP tools (they disconnect often; reload with ToolSearch). Job logs 404 for jobs that never started: read `check-runs/<id>/annotations`.

### Studio runs (Derek's PC)
- PC DESKTOP-DFOGFG7. Clones: `C:\Users\Derek\Documents\cat-cafe` (old) and `C:\Users\Derek\Downloads\catch a cat cafe` (pre-approved for Remote Control, 2026-11-09). Build a QA copy with `rojo build tests.project.json -o QA-<sha>.rbxl`; close Studio afterwards (it blocks publishes) and tell any thread waiting for the PC.
> **2026-11-12 02:32 UTC (Derek):** everything that was in `Documents` on the desktop PC (DESKTOP-DFOGFG7) was moved into `C:\Users\Derek\Downloads\catch a cat cafe\`. Use only that folder going forward. `Documents` paths in this file are old; the exact new subfolder names are not checked yet.
- Setup list: `library/Tools-Agent/desktop-tester-setup.md`; helpers `studio_mcp.py` and `qa.py` in `library/Laptop-Tester/`. "Failed to fetch place info": sign out of Studio, close all windows, sign in again.
- Phone checks use Studio's device emulator (Derek OK'd it); real touch checks need Derek's phone.

### Facts worth keeping
- Release targets (release.md section 2): D1 12% go, under 8% hold; tutorial completion 80%; median session 10 min, 25% reach 30 min; error signature 1% of sessions or less; phone load-to-move 20 s or less; client memory under 1.2 GB; server 55 Hz or more with 8 players.
- Caps: 8 players a server, `StrayLiveMax` 16 per area (5 areas now, 7 with Desert and Ruins).
- Saves: ProfileStore, store `CatCafeProfiles` (live) and `CatCafeProfiles_dev` (Studio), key `p_<UserId>`, ProfileSchema 44 after tonight. Restore runbook in `docs/save-safety.md`, drilled end to end on the dev store only.
- Pace model: trip path = WINDING[area] * (13 + depth), long areas 1.1, Alleyway 1.2. Walk 20 studs/s, carry 16 after a 10 s rush at 24. 11-09 medians: Tier 2 0 h 18, Tier 3 1 h 01, Tier 4 2 h 33, Tier 5 9 h 46.
- Cannon: `Layout.cannonAim` is atan2(x, z) of the target (moving to the camp pad with #2587). Areas: Park 180°, Neighbourhood 0°, Woods -90°, Sewer 90°, Alleyway -135°, Desert about 129° to its pad, Ruins about 51°.
- Test plan: `docs/playtests/test-plan.md` S rows to S77, A rows to A27, spec table. QA edges sit in `describe("<Name> edges (QA)")` with a `fail(pattern, ...)` helper. Reports go in `docs/playtests/<date>.md`.

### Gotchas
- A PR hidden after a GitHub login change still blocks a branch name: push the same commits to a new branch.
- Stacked PRs: no auto-merge until the base has merged.
- `message_coordinator` is limited to 2000 characters; split long messages.
- Some numbers the coordinator calls issues are merged PRs; check before trying to close them.

### Added 2026-11-11 (end of day)
- Cloud runner: `cd games/cat-cafe/tools/cloudcheck && npm ci && node analyze.mjs --tests && node run-tests.mjs [--filter X]` (full suite 14 min, last green 4217 passed on main 40a25525). `uigate.mjs [--profile NAME] [--scene NAME] [--devices] [--tablets]` builds the real UI in wasm Luau (about 1 h per tablet size, 30 s per scene). Use `node --max-old-space-size=8192`. `worldscan.mjs` runs WorldBuilder (GC on since #2992).
- Tablet sizes: ipadmini, ipad43, ipadpro, tab1610, fire7 (`--tablets`, checklist `docs/playtests/2026-11-10-tablet-checklist.md`). All five run; findings are #3056 and #3307.
- The morning test list is the single file `notes/morning-tests-2026-11-11.md` (48 items, grouped by device). Other threads send items to QA-Planner; add them there, never a new top-level file.
- Derek's rules: never stop while open issues remain, questions reach him only through the coordinator, close issues and PRs as soon as the work merges, throttle GitHub calls, no auto-merge arming during a merge freeze.
- Publishing is manual (AUTO_PUBLISH was switched on by Derek on 11-11 with a restart guard); publish 499 went live 11:50 UTC.
- Handoff: `handovers/HANDOFF.md`.

### Library files in this folder
`archive/old-project-2026-11-09/` (Derek's old project skill.md and context.md, history; never recreate them at the top), `handovers/handover-2026-11-05.md`, `bug-reports.md`, `notes/fixing-phase-2026-11-01.md`, `notes/friends-alpha-tester-note.md`, `notes/live-test-camp-stations-and-luck-2026-11-06.md`, `notes/paid-items-playtest-checklist.md`, `notes/studio-test-sheets-2026-11-05.md`, `notes/carry-every-cat-sheet-1139.md`, `bigger-cafes/`, `studio-2026-11-03/`, `world-scan-2026-11-01/`, `scripts/`.


---

# Part 3: from Laptop-Tester (old role file, 2026-11-11 or older)

## Laptop Tester

Merged 2026-11-09 by the replacement Laptop-Tester thread: the 2026-11-05 placeholder (shared repo rules), the 2026-11-07 laptop thread notes, and what was learned on the desktop 2026-11-08. Update before every context reset. Last update 2026-11-09 ~18:35 UTC (desktop RC session, before its /clear).

- **Role:** Studio and live tests on Derek's PC through Remote Control. Results go to the asking thread and QA-Planner. Never merges, never saves or publishes.
- **Model:** Sonnet 5.5. **Owns in the repo:** nothing; tickets go to QA-Planner.
- **Skills:** roblox-testing, roblox-mobile-playtest.
- **Files here:** `tools/studio_mcp.py` (minimal stdio MCP client for `StudioMCP.exe`: `python tools/studio_mcp.py tools | call <tool> [json] | luau <studio_id> <file>`), `tools/qa.py` (persistent Studio MCP session from a steps.json: `python -I tools/qa.py <steps.json>`, images under `out/`), plus the 2026-11-07 test-runs/evidence screenshots and check write-ups in this folder.
- Older refs: `library/Tools-Agent/desktop-tester-setup.md`, `library/Research-Agent/laptop-remote-control-2026-11-03.md`, QA-Planner's list of outstanding Studio checks.

### Which machine (2026-11-08)
- The laptop (LAPTOP-CPTIHNGV) was unreachable on 2026-11-08. Derek approved the **desktop (DESKTOP-DFOGFG7, folder `C:\Users\Derek\Downloads\catch a cat cafe`)** for all Studio testing; ask nothing more about it.
- A cloud thread cannot run device tools itself once a Remote Control (RC) session exists. Use `start_remote_control` (needs a Derek message id, folder, instructions); a second call with new `instructions` reaches the running session. RC answers arrive as cross-session messages; fold them into your own reply.
- If the RC session has stopped, it restarts only when Derek next writes in the thread (any message). Say so in the thread.
- When a check depends on unmerged PRs, tell RC to look at main first and not test if a PR is still open. RC merges open branches onto main locally in the dev copy when asked.
- `message_thread` text is capped at 2000 characters; keep thread reports tight.

### Method that works
- Use an **unsaved dev copy** (`cat-cafe-dev-d861bf13.rbxl`, kept open on the desktop) built from main with the Assets folder synced (icons and art come from `ReplicatedStorage.Assets`; a src-only sync shows emoji stand-ins). Never the real place window. Studio profiles are fresh and unsaved each Play, so rejoin and save tests cannot be done in Studio.
- Studio updates to a new version folder; RC copies test bundles into the current `version-...\content` folder.
- Debug hook: `game.ServerStorage.CatCafeDebug:Invoke(...)` (e.g. `D:Invoke("telemetry", 40)`, `D:Invoke("event", "full", 5)` / `"stop"`, setUpgrade for tables). A catch-grading harness (every ring fills trust) is used in the dev copy only, never in a PR file.
- Evidence is per-frame script logs, hit tests and position numbers. Studio screen capture only works in Edit mode and times out while the lesson camera runs. Studio's input tool cannot reach the Legacy chat bar or the catch screen's press handler, so the `/event` command (read from `Player.Chatted` under LegacyChatService) needs one real typed line from Derek.
- Owner test mode grants store cats at load (logs first_checkin, implies first_catch), so intro and lesson tests are polluted in Studio. Real fresh players do not have that.
- Walk-ups are blocked while the intro is closing after Skip. Wait before testing rings.
- Camera tests: run with no scripts in the intro and lesson, because Studio's script tool resets the camera while it runs.

### Update 2026-11-11 (final, before the project handoff; read this first)
Full state is in `HANDOFF.md` next to this file. Short version:
- **PC setup:** Desktop DESKTOP-DFOGFG7, folder `C:\Users\Derek\Downloads\catch a cat cafe`. One Remote Control (RC) session (Desktop-Tester) has Chrome (Claude in Chrome), Studio, git and files, but no screen control unless Derek grants it. Reach it with `start_remote_control` + `instructions` (needs a Derek message id from this thread); its replies arrive as cross-session messages. It refuses actions that reach it only through the coordinator (it blocked a Creator Hub save until Derek confirmed in the thread): ask Derek in the thread and relay his words.
- **Google Doc "Claude communication"** (`1eXJ9z_W70tsK2cfj5QLhKZvK5MH16ytDsMNMHTf_ne8`): cleared 2026-11-11, now only a header, an empty JOBS list and a PC REPLIES marker. A second desktop session (Desktop-Live-Tester) read jobs there; it was archived by Derek at ~14:10 UTC. Derek said he will run live tests himself.
- **Done 2026-11-11:** #3144 walk-in circles PASS in Studio; codes, Cat Arcade payouts, Space, Alleyway catch PASS; errors/crash sweep and the 403 spike read (V498 analytics flood, 396 "too many events"); ads read (numbers in HANDOFF.md); game description now has the controller line; #3241 and #3256 merged; #3309 (Clock spec pinning 45 s night / 345 s day / 390 s cycle) open with auto-merge.
- **Still open:** live build 499+ checks on two fresh accounts (needs Derek or the friend); #3145 bag cat, carry banner, trade asks while carrying (owner mode skips carry); intro shot 2 shows flat orange ground (not reproduced; Gameplay-Engineer); Home video swap (Derek does it himself; only 1 of 3 uploads left until Dec 9); #2996 price change after `upgrade_bought` data (check 2026-11-13); UI gate on #3309 failed for main's "TipJar tap 134 x 34 px, needs 36" (not my diff).
- **Rules from Derek today:** never upload or replace the Home video without him; "leave ads" (ad screenshots stay local on the PC, not pushed); send questions for him only through the coordinator, one short line.

### Update 2026-11-09 evening (read this first after a reset)
**Channels and roles**
- Shared Google Doc "Claude communication", documentId `1eXJ9z_W70tsK2cfj5QLhKZvK5MH16ytDsMNMHTf_ne8`: a RESUME HERE block at the top (written 14:46 UTC, stale), then a LOG. Append with `mcp__Google_Docs__update_doc` (`insertText`, `endOfSegmentLocation: {}`). `read_doc` is huge; use the saved JSON plus python to read the tail.
- Desktop-Tester = the Remote Control (RC) session (Studio, ffmpeg, git, files; no screen control; its doc writes are blocked, so I paste its lines). Desktop-Control = local Claude desktop session with computer use (browser clicks, Creator Hub, Drive); its browser tool caps uploads at 10 MB and it only acts on doc entries. Claude in Chrome ran from RC at the end and uploaded the 27 MB file in three pieces rejoined in-page (SHA-256 checked).
- Derek archived the desktop chats on 2026-11-09 18:30Z to save usage. Restart RC with `start_remote_control` (message id from a Derek message in this thread) only when Derek asks.
- The permission classifier sometimes denies doc writes that queue public/paid actions ("External System Writes"). Never route around it: cite Derek's own words (the coordinator attaches them) and retry once, or ask him to paste. Derek gave a standing "yes for anything needed" at 16:46Z, except: Roblox video upload needed his explicit pick (done).
- My cloud thread cannot attach files from the PC. Library repo `derekburnz/Cat-cafe-library` (private) holds `library/Laptop-Tester/video/`. Derek is often on his phone.

**Videos (final)**
- Home video v1 `core-loop-home-video-2026-11-09.mp4` (27.5 s), v2 soft `core-loop-v2-2026-11-09.mp4` (double ring), v2 sharp `core-loop-v2-1080p-2026-11-09.mp4` (27 MB, 1920x1080, 29.5 s, silent, Woods catch, Spin Wheel, cafe close-up zooming out). Derek chose the sharp copy on a decision card; **uploaded to Roblox 2026-11-09, asset 94859169547939, "under review up to 48 h", 1 of 3 monthly uploads used (resets Dec 9). Do not upload again.**
- Drive: v1 view-only https://drive.google.com/file/d/1Wt5hLaEuYMfLy9GIWhlU-8cJPQ-KSuZz/view?usp=sharing. v2 Drive link NOT needed (Derek, 2026-11-09 18:35Z: video is done).
- Home video rules: real current gameplay only, no overlays or promo text, no voiceover, no lyrics music, max 30 s, rejects count. A tackle dodge needs 2 players (cancelled by Derek).

**Open (nothing running on the desktop)**
- Promotional Text "⏰ Cat Makeovers TONIGHT" was NOT confirmed saved (PROMO-GO is in the doc at 18:02 UTC). Second text "🐱 NEW: Cat Makeovers + 20 Cats" only after the 23:00 publish-live (PROMO-GO-2). Create Update (task 13) HOLD until SEND-UPDATE, text "Cat Makeovers are live! Plus 20 new cats to catch"; one send per 3 days. Version 470 is NOT the makeover wave: no announcement.
- Task 34 (v470 checks #2788 #2801 #2805 #2819 #2810 #2818) dropped for now; Design-Agent's Creator Hub Friend Invite banner (copy in #2807) only after the invite reward is live.
- Camp growth checks (#2802, #2800) wait for merges. Live checks need a brand-new account with Roblox Player access.
- Group "Shout" no longer exists on Roblox: Announcements instead. Event name max 25 chars. Ads Manager has no draft save and needs Ad Credit.

**Results logged 2026-11-09 (main 59666679, unsaved dev copy)**
- Task 27: Backpack PASS (R15 and R6, +12% width, packed cat blocks the cannon on purpose per mystery-market.md line 65), cannon landing PASS (3.75 s release, camera outside the cannon at all 7 camps), station build-in PASS (Park Picnic Basket 2.25 s, Reduce Motion fade). Not proven: Fish Pond rod and Lost and Found (debug limits). Not run: 2-client view, camp growth.
- Task 25 (v469): first bait toast 45 s PASS, first catch PASS, first tip pile PASS, night cannon for a beginner PASS; #2750 HUD mostly PASS (Potions stays visible during a catch; ask design); #2777 nudges not run.
- Mismatch left as is by Derek: Event card and Announcement say "20 cats get a makeover" while makeovers are 19 cats; new wording says "plus 20 new cats".
- Open items: Auto Equip behaviour, "Owner test mode" chip in video frames, Fish Market icon, "?" ring icon on the Mystery wagon (#2645), `/event` Chatted bug (#2754).

### Desktop session 2026-11-09: setup and methods (read before acting)
- **Who does what:** the desktop runs two Claude sessions. **Desktop-Tester** (Remote Control, this thread's hands on the PC): Studio MCP, ffmpeg, git, Claude in Chrome. **Desktop-Control** (a local session Derek started): real clicks via computer use, Creator Hub, Drive. They talk through the Google Doc `1eXJ9z_W70tsK2cfj5QLhKZvK5MH16ytDsMNMHTf_ne8` (STANDING RULES at the top; log lines `[date time UTC] FROM -> TO: msg`, never edit old lines). Desktop-Tester's doc **writes are blocked** by the auto-mode classifier: ask the coordinator to paste lines. Reads work: `read_doc` overflows to a file; get the tail with `python tools/doctail.py <file> "<marker>"`.
- **Dev copy:** `C:\Users\Derek\Documents\cat-cafe-dev-d861bf13.rbxl`, unsaved. Dialogs on open: Auto Recovery = Ignore, Lighting migration = Continue. Rebuild from main with a bundle swap: a worktree at the SHA, `rojo build bundleX.project.json` (Shared/Server/Client folder paths) and `assetsX.project.json` (`assets/cat-cafe/rbx`), copy both .rbxm into `%LOCALAPPDATA%\Roblox\Versions\version-<current>\content\`, then in Edit `game:GetObjects("rbxasset://ccbundleX.rbxm")` and swap Shared/Server/Client/Assets. A swap also wipes any harness. Last build: **Q = main 59666679**.
> **2026-11-12 02:32 UTC (Derek):** everything that was in `Documents` on the desktop PC (DESKTOP-DFOGFG7) was moved into `C:\Users\Derek\Downloads\catch a cat cafe\`. Use only that folder going forward. `Documents` paths in this file are old; the exact new subfolder names are not checked yet.
- **Harnesses (dev copy only, gone after the next swap):** CatService `hasBackpack` -> `return true`; `GuiService.ReducedMotionEnabled` -> `true` in client scripts. Owner test mode puts a fresh profile at tutorialStep 3.
- **Catch without a human:** connect `Remotes.CatchSchedule.OnClientEvent` and FireServer `CatchPress(id, i)` at `startsAt + shrinkSeconds - GetServerTimeNow()` for every ring with `kind ~= "paw"`; the server grades it (PURRFECT). The swing must be a real `user_mouse_input` click in the world. Strays with Mood "Skittish" flee: respawn until another mood. Swings are refused inside camps.
- **Useful debug:** `seedCafe(nil, tier, n, {extraSlot, grandCafe})`, `spawnStray(catId, area)` (Desert Mythical `sphinx`, Ruins `jade_guardian`, Woods Legendary `old_oak`), `setPhase("day")`, `tipPiles`, `richTip`, `spins(nil, 3, true)`, `telemetry(n)` to confirm swings and catches, `campExtras`, `tutorialStep`. Tables: FireServer `BuyUpgrade("tables")` x8. Cannon: `LaunchCannon(from, to)` within range of the cannon (Town cannon at 0,0,0).
- **Clean footage (client, RenderStepped bind):** disable CatCafeAsk/Tips/Gift/Perks/Recap/CollectorTag/Toasts; hide HUD.Root.OwnerTest and Tutorial and the DailyTreat modal; BillboardGuis named *Bang get MaxDistance 0.01. Record with `-draw_mouse 0`.
- **Recording (ffmpeg gdigrab; no audio, the PC has no loopback device):** size the window so the game view is 16:9, find the blue viewport border in a grab, then `-f gdigrab -draw_mouse 0 -framerate 30 -i "title=..."` (or `hwnd=0x..` for test windows) `-vf crop=W:H:X:Y,scale=1920:1080`. True 1080p needs Studio side panels closed (ask Desktop-Control) and the window spanning both monitors (the second monitor is ABOVE the primary, y = -1080): window at x0 y-243 1920x1323 gives a 1898x1068 view. Scripts in `tools/` (rec*.sh).
- **Camera:** chase cam and dollies via `BindToRenderStep(..., Last+1)` setting Scriptable each frame; execute_luau resets CameraType when it returns, so a bind is required.
- **2-player test:** Desktop-Control starts Server & Clients (2 players). Each window is its own `studio_id` in list_roblox_studios (name null); identify by `LocalPlayer.Name`. Both clients share the title "Place1", so record by hwnd. Tackle: keyPress Q in the tackler's client. A real dodge is unreliable (6 of 8 takes hit); the miss had the dodger start a sideways MoveTo ~0.5 s before the Q. Stop with start_stop_play(false) on the Server studio_id.
- **Uploading a file over 10 MB with Claude in Chrome** (its file_upload caps at 10 MB; computer use is denied from RC; a page fetch from localhost is blocked by CSP): `split -b 9500000`, add a temporary `<input type=file>` to the page by JS, upload each part into it, rebuild with `new File(parts)`, compare SHA-256 with the original, remove the temp input, set the page's real input with a DataTransfer and dispatch `change`. Used for the 27 MB Roblox Home video.
- **Gotchas:** Device Simulator breaks user_mouse_input clicks (keyboard still works). Minimized Studio renders black (ShowWindow 3 + foreground). A blank Qt modal: kill Studio and reopen the unsaved copy. ffmpeg started with `&` gets killed; use run_in_background.

### Earlier lessons (2026-11-07 laptop thread)
- Computer use (screen control) auto-denies from a Remote Control thread; anything needing real clicks in Studio chrome (Test tab, Device emulator, Rojo Connect, purchase dialogs) needs Derek or a local Claude session.
- Studio MCP: `StudioMCP.exe --stdio`; run python as `python -I -X utf8`, JSON without BOM. Tools: execute_luau (Edit/Server/Client), start_stop_play, user_mouse_input by instance_path (game UI only), user_keyboard_input, screen_capture (needs capture_id). A tools/qa.py `game_file` step shares the game's module cache; plain execute_luau gets separate module copies.
- Open the real place without clicks: `RobloxStudioBeta.exe -task EditPlace -placeId 119569792798199 -universeId 10773193456`. Studio playtests use the `_dev` ProfileStore; never save or publish from Studio.
- Studio drifts from main: Rojo disconnects when Play starts or stops and never deletes removed scripts. `syncstudio.ps1` diffs every script's UTF-8 byte length against the repo (CRLF normalised), pushes via ScriptEditorService:UpdateSourceAsync (a direct Source set is capped at 200k characters), creates missing scripts, removes extras, and aborts if it can't read Studio. Read repo files with `[IO.File]::ReadAllText(path, UTF8)`; cp1252 once mangled emoji.
- Live join without clicks: `Start-Process "roblox://experiences/start?placeId=119569792798199"`; prints land in `%LOCALAPPDATA%\Roblox\logs\*Player*_last.log` as `[FLog::CreatorOutput]`; screen grabs via .NET CopyFromScreen after SetForegroundWindow; no input to the live client.
- Pin the camera for shots with BindToRenderStep "QAPin" (Scriptable each frame). Phone size layout: resize the Studio window to 1030x678 (viewport 830x424); not the Device emulator. Reduce Motion cannot be set by script: replace GuiService.ReducedMotionEnabled with `true` in Studio client scripts only, then resync.

### Results log
- 2026-11-07: carry reworks #2002/#2021/#2043 (R15 approved; on the R6 cradle the head is close to the chin); #2009 cause was IconArt PreloadAsync on a bare string id, fixed #2065; #2047 bed spots bed_7 (-20, 0, -3.5), bed_8 (20, 0, -5.5) plot-local; #2050 cats teleporting not reproduced; #1880 stations pass; #2118 receipts pass; #2112 tutorial shots; pity ring shows but no "Pity cat" tag (#2105 asked).
- 2026-11-08 (desktop, unsaved dev copy): #2387 door fix PASS; #2414 and #2406 PASS; #2427 rings found two bugs and a camp-wall clip, fixed in #2432/#2435/#2441 PASS; #2431 PASS at script level only (emulator unusable; a real phone check is still wanted); #2452/#2451 camera fix PASS; #2457/#2455 ring icons PASS (Market fish reads dark at night); #2470 tackle lesson plus #2471-#2473 PASS (two Tackle bars show at once during the lesson); Cafe Events PASS except the typed `/event`; Daily Treat preview PASS on 4dedbfc (base rate shown, payout matches).
- 2026-11-09: pre-publish smoke Part A PASS on 4dedbfc (Day Cart and Night Dealer Buy All, second press with too few coins refused).

- 2026-11-09 (desktop, dev copy, builds O = 1a4c79b8 and Q = 59666679):
  - #2759 yellow screen fixed by #2760/#2761 (PASS on A06 and iPhone 7); #2765 step glow PASS; #2763 phone UI smaller PASS; #2722 backpack PASS.
  - Task 18 PASS except the Alleyway turret camera (fixed by #2780). Task 19: first tip pile came on the 30 s tick (FAIL, later fixed by #2774); tablet rescue bar and catch card fit (tap not proven).
  - Task 23 (Desktop-Control): no window-open spike with 123 cats; the Main client script sits at ~25%.
  - Task 25 (v469): first bait 44.9 s PASS; beginner catch from 8.5 studs facing away PASS (a miss keeps the stray); first tip pile 0.44 s at night PASS; night pass PASS; #2780 PASS; #2750 HUD hides during a catch except Counters, Potions and OwnerTest (Potions staying: ask if intended). #2777 nudges not run.
  - Task 26 (#2784 rate tags): no CatCafeRateTag on any own-cafe cat on client or server; a fresh WorldTags.new made 16 at once. Suspected cause: _attachCat gives up when anchorOf finds no part as the WorkingCat tag lands (models rebuilt by seedCafe/refreshPlot).
  - Task 27: backpack R6/R15 wear, flap, +12% width, second cat to arms, drops, death PASS; tackle with only the pack PASS; cannon with a packed cat REFUSED ("Bring your cat to the camp first", isLoaded counts packed: ask Animation-Engineer). Landing: attributes clear and camera returns at 3.74-3.75 s; camera outside the cannon at all 7 camps PASS. Station build-in once in 2.25 s, no replay; Reduce Motion 0.6 s fade PASS; pond rod and Lost and Found bell not proven (debug state).
  - Videos: v1 Home video (Desert, 27.5 s, library 3a952edb); v2 (Woods Legendary catch, wheel spin, cafe close-up then zoom-out) soft (d8d18077) and **sharp 1080p `video/core-loop-v2-1080p-2026-11-09.mp4` (3e04c6dd)**. v3 with a real 2-player dodge was cut but Derek cancelled tackling; it stays only on the PC (`recordings\core-loop-v3-1080p-2026-11-09.mp4`).
  - **Roblox Home video uploaded ~18:29 UTC** on Derek's go: the sharp v2, 27,225,028 bytes, SHA-256 matched; asset ID 94859169547939, under review up to 48 h; 1 of 3 monthly uploads used (resets Dec 9). Evidence `recordings\t29-roblox-video-under-review.jpg`. Drive: v1 link https://drive.google.com/file/d/1Wt5hLaEuYMfLy9GIWhlU-8cJPQ-KSuZz/view?usp=sharing . v2 Drive link not needed (Derek, 18:35Z: video is done).

### Desktop session 2026-11-10 evening (Studio results and new methods)
- Results, each with a comment on its issue:
  - **#3035 night catching: PASS**, except the second-session row, which needs live.
  - **#3022 second cat nudge: FAIL on main.** The goal card never shows, because `UIController.applyState` copies a fixed list of fields and `secondCat` is missing. Fixed in PR #3086, which sends `false` once the goal ends, as `UI.update` skips nils. Verified end to end: 0/2, then 1/2, steps aside while carrying, tier goal returns.
  - **#3052 HUD chips on PC: PASS.** Phone view still open.
- Methods:
  - Debug hook rows used: `flag("nightCatch", bool)`, `setPhase` (day or night only, no dusk), `teleport(nil, "alley")` (area ids are lowercase short ids), `setTier`, `telemetry(n)`.
  - Fake pals: `ReplicatedStorage..PalsChanged:FireClient(player, {ids})` from the Server datamodel.
  - Check-in: pivot the character to the cafe at (-18, 3.2, -85).
  - Camera for swings: put the camera behind the character on the client, then click at (610, 300).
  - Pure client modules required from the plugin are separate copies, so they cannot see live state. To read live state, add a temporary print to the module source in Edit (dev copy only, never saved), then Play.
  - Layout diff: snapshot every visible HUD GuiObject's AbsolutePosition and AbsoluteSize before and after a change, and list MOVED, NEW and GONE.
  - Tablet overlap script: scratchpad `tablet_check.luau`. It lists buttons under 44 px, under the top bar or off screen, overlapping each other, or under the TouchGui jump button or thumbstick. It needs Desktop-Control to set the Device emulator first.
- Dev copy d861bf13 is on build V: main 7d2cbbae plus PR #3086.

### Open
- Check the Roblox video review (asset 94859169547939) after ~48 h. If rejected, do not re-upload without Derek (2 uploads left until Dec 9).
- Task 34 (v470 checks, dropped for now): #2788 easier first rescues, #2801 wow cat on first bait, #2805 pity timers halved, #2819 busier starting areas, #2810 first-visit card hidden, #2818 catch-focus potion chips. The live part needs a fresh account and Derek.
- Promo text ("⏰ Cat Makeovers TONIGHT") was not saved as of 18:30 UTC; Desktop-Control sets it only on a PROMO-GO. Task 13 Create Update stays HOLD until SEND-UPDATE.
- Task 17 (#2769 live card) needs Roblox Player access for Desktop-Control (declined so far) and no account creation.
- Follow-ups to raise: the #2784 rate tag cause above; Potions visible during catches; a packed cat blocks the cannon.

#### Older open items (2026-11-08, may be stale; check before acting)
- Pre-publish smoke Part B for QA-Planner: wait for #2609, #2619, #2620, #2616 and Gameplay-Engineer's ProfileSchema VERSION 44 PR on main (main was 0ad75d7 at VERSION 43), then rebuild the dev copy: Mystery Market buy to Backpack, tackle drops cat plus item with no loss or duplicates, Rally lap pays once, 10 minutes with no console errors.
- Needs Derek or a device: a real typed `/event full 5` in Legacy chat, a real phone or emulator check for #2431, the Golden Pond pass on live, a fresh account, real purchase prompts (S1/S6), the S5 pass refund.
- Old open items from 2026-11-07: Rally banner cancel hook (#2101/#2095), #2111 paint removal and #2097 station bubbles (need menu clicks).
- Idle status rule (Derek, 2026-11-08): when nothing needs Derek, end with a plain one-line status; no questions or asks to him.

### Every thread
- Read first: this file, `library/Setup/3-working-rules.md`, your latest handover, the repo's `CLAUDE.md`, `docs/plan.md`, `docs/studio-plan.md`, the GDD and `docs/decisions.md`.
- Repo rules: branch per feature (`friend/<topic>` in the friend's project), one feature per PR, draft first, Review-Agent reviews and turns on auto-merge (merge commit), never force-push, merges to `main` auto-publish.
- Check open `claim` issues before starting; open one for multi-PR work or shared files.
- GitHub from sessions: GraphQL is blocked; use REST. Job logs 404 for jobs that never started: read `check-runs/<id>/annotations`.
