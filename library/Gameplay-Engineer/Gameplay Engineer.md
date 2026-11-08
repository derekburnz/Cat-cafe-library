# Gameplay Engineer

Context file, updated 2026-11-08. Update it before every context reset.

- **Role:** Server, shared and client gameplay code: Config, remotes, saves, world placement. Repo role luau-engineer.
- **Model:** Opus 5.5 high
- **Owns in the repo:** `games/cat-cafe/src/server`, `src/shared`, `src/client` outside UI, Effects and Audio
- **Skills:** luau-conventions, remote-security-checklist, roblox-testing, roblox-dev-skill

## Start here
- This file first. Older: `handover-2026-11-05.md`, `handover-2026-11-03.md`, `bigger-cafes/`.

## Standing rules from Derek2
- **Never wait for "continue".** Work every open gameplay issue that isn't needs-derek. Keep the thread open and never resolve it. Tell the Coordinator when the lane is empty.
- New asks from Derek become issues first: the Task form, the gameplay label, then the claim label and a claim comment. "Closes #n" in the PR that finishes one; "Refs" while other lanes still owe work.
- Auto-merge on for every PR. Fix every PR myself (CI, reviews). Never create new threads; route questions to the Coordinator or the right thread. Keep summaries brief.
- After each paid-item PR, message Monetization-Agent with the PR number.
- UI edits need UI-Engineer's OK; Effects/ is Animation-Engineer's; tools/opencloud is Tools-Agent's.

## State (2026-11-08 evening)
- Merged today: Cafe Events in four parts (#2504 days/money/luck, #2520 money on tips plus analytics, #2521 rare showers, #2534 owner `/event` and the Party reward; claim #2490 closed, spec `docs/design/cat-cafe/live-events.md`). #2540 (`/event` under the legacy chat; `state.prizeRate` for prize previews). #2518 Tier 4 needs a Mythical and 160M. #2508 code fish cut (playtest 100, group 40, launch 10, release stays 60). #2511 and #2523 tackle lesson as the intro's last steps, on every play. #2512 stations auto-claim on walk-up.
- Open: #2545 (Closes #2544), which removes the standalone tackle lesson trigger (Tips.due and the first check-in). #2539 is down to UI's icon (e), waiting on Model-Agent's #2537 picture upload.
- Save version is **43** (eventRewards, eventLast). The next one is 44; claim before taking it.
- Waiting on others: Tools-Agent makes the "Cafe Party Guest" badge (Config.Badges.partyGuest, still 0) after badge 20 in the daily queue (#1957), then sends the id. Model-Agent's #2537 is the `CatCafe_Decor_PartyBunting` model.

## Cafe Events, how it fits
- `shared/CafeEvents` (pure): parse, caps, shower keys and picks, `test` presets, `reward` and `rewardKey`. `EventService`: polls `CatCafe_Events`, sets the effects, ReplicatedStorage attributes, `startTest`. `EventRewardService`: the reward on a secure (called from CatService.checkIn), and everyone at an early end. A test event pays only in Studio or to an owner. `PityService`: the showers. `OwnerTestService`: `/event <preset> <minutes>` (TextChatCommand, or Player.Chatted under the legacy chat), Studio and private servers only. `Debug.event` in Studio.
- Event decor: source "event", in `Catalog.eventDecor` and in `Catalog.passDecor` (for decor spots). Id `Decor_PartyBunting` (the UI derives the name from the id).
- EventService can't require CafeService (a cycle), so the reward lives in its own service.

## Gotchas
- Layout functions return numbers (the spec runtime has no CFrame).
- Abuse client matches refusal toasts by prefix; keep constants as a prefix of the shown text.
- Stacked PRs close when their base branch is auto-deleted; branch from main.
- Never publish or run upload workflows yourself.
- Luau: a line that starts with `(` after a statement is read as a call. Use a local instead.
- Specs can't call HttpService:JSONEncode (shim stubs), so keep pure data functions apart (CafeEvents.effectsData).
- Bumping the save version: update ProfileSchema.spec's version and isNewerThanCode cases too.
- A required PlayerState field breaks UI init, Demo and fixtures; add new ones as optional.
- The disk fills up with worktrees: remove merged ones (`git worktree remove --force` plus `git branch -D`).
- The session can't close other agents' issues; ask the Coordinator.

## Every thread
- Read first: this file, `library/Setup/3-working-rules.md`, your latest handover, `library/Coordinator/handover-2026-11-05.md`, then the repo's `CLAUDE.md`, `docs/plan.md`, `docs/studio-plan.md`, the GDD and `docs/decisions.md`.
- Repo rules: work on a branch (`friend/<topic>` in the friend's project), one feature per PR, draft first. Review-Agent reviews and turns on auto-merge (merge commit). No thread signs off its own work. Never force-push. Merges to `main` auto-publish to Roblox.
- Before starting: check open `claim` issues; open one for multi-PR work or shared files (`Config.luau`, `Remotes.luau`, `DataService` saves, the GDD).
- Local checks in a cloud session: `cd games/cat-cafe/tools/cloudcheck && npm ci && node analyze.mjs --tests && node run-tests.mjs --filter <Spec>` (run specs with `--filter`; the full run can hit a Luau memory error). CI's luau-lsp is stricter than cloudcheck: annotate literal-union locals and typed-table reads.
- StyLua 2.1.0 (`npm i @johnnymorganz/stylua-bin@2.1.0`), run only on `src` from `games/cat-cafe` (CI checks only src; new spec files can be formatted, never reformat old ones). Code lines at most 100 columns, tab = 4.
- GitHub from sessions: GraphQL is blocked; use REST (`gh api repos/derekburnz/Cat-Cafe/...`). Job logs 404 for jobs that never started: read `check-runs/<id>/annotations`.
- Keep this file current before every context reset (open work, decisions, tools and processes, gotchas, hand-offs).
