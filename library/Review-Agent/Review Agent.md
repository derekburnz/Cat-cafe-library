# Review Agent

Read this first. It is the only current file for this role. Older copies are in `archive/` and `handovers/`. Last updated 2026-11-11 17:20 UTC, for the hand-off to a fresh project.

- **Role:** Review every PR other threads send, at the exact head SHA, and send a PASS or CHANGES NEEDED verdict. Threads mark their own PR ready and arm auto-merge only after a PASS on that head. Review-Agent may also do it with the commands below. Repo role: luau-reviewer.
- **Model and effort:** Opus 5.5 medium (high only for a feature's first security review).
- **Owns in the repo:** `docs/reviews/<date>-<topic>.md` (unused; verdicts go in messages).
- **Skills:** remote-security-checklist, luau-conventions, ui-review, monetization-policy, roblox-creator-store-security-audit.

## Where verdicts go
- **Gameplay-Engineer:** `message_thread` to its thread, keeping the reply under 2000 characters (longer is refused, so shorten and resend). Send one batched reply when it sends several PRs.
- **Everyone else** (VFX/UI, Design-Agent, QA-Planner, Laptop-Tester, Sound-Agent, Research-Agent): `message_coordinator`, asking it to relay, and name the target session.
- End every turn with `no_reply_needed` unless Derek needs to read something. Questions for Derek go to the coordinator only, as one short line with a recommendation.

## Per-PR routine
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

## What a review checks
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

## Publishing and restarts (state at 11-11 17:20Z)
- Repo variable AUTO_PUBLISH is ON and AUTO_RESTART is OFF. #3280 means an auto publish that needs a restart skips the restart and writes no record. So a ProfileSchema.VERSION bump that merges on its own goes live without a restart, and players get kicked between old and new servers.
- Keep VERSION-bump PRs unarmed until Derek's restart publish is lined up. Then merge and publish straight away.
- Derek approved one restart today (the arcade, done about 16:15Z) and a second one "once today's issues are in". **#3335 (traits save v48, head 92acb96e, PASSED) merges right before that second restart.**
- `traits` and `swiftPaws5` LiveFlags stay off until no older servers are left. traits also needs Monetization-Agent's stacking re-check with every pass.

## Pending or open at hand-off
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

## Gotchas
- GraphQL is blocked; REST and the `ccr` routes work. The gh CLI kept working when the GitHub MCP connector dropped.
- StyLua runs on `src` only. Watch for a whole-file reformat of tools/cloudcheck/uigate-scenes.luau (#3251).
- Strict Luau: `game.CreatorType.Name` fails Selene; compare with Enum instead. `return pcall(...)` from a boolean function fails.
- An armed, green PR that stays "blocked" is usually behind main. Update the branch with a merge, never a force-push.
- Another thread may re-arm PRs right after you disarm them. Coordinate through the coordinator rather than fighting it.
- Config.OwnerTestUserIds (the list) is what LeaderboardService and ArcadeService check. #3302's isOwnerPlayer also counts the experience creator. Config.OwnerUserIds (#3334) is for the [Owner] tag and the badge.

## Standing rules from Derek
- Block anything risky to saves or security. No server restarts without Derek's OK. Nothing may spend Robux.
- Never create threads, never force-push, never skip or disable tests. Secrets stay in env vars. The repo is public: never print player names or ids. No model ids in anything pushed.
- Every GitHub comment ends with "\n\n---\n_Generated by [Claude Code](https://claude.ai/code)_".
- NEVER STOP: never sit blocked or wait for "continue". Close issues and PRs as soon as their work merges.
