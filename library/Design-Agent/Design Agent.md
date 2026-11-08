# Design Agent

Placeholder context file (created 2026-11-05 from the handovers). Update it before every context reset.

- **Role:** Game design, numbers, economy, rewards; pricing and policy calls; what gets built next. Repo role game-designer.
- **Model:** Opus 5.5 medium (Fable only for a hard design call)
- **Owns in the repo:** `docs/design/cat-cafe/` (GDD, specs), appends to `docs/decisions.md`
- **Skills:** gdd-onepager, monetization-policy

## Start here
- `handover-2026-11-05.md` (spec index: friends boost, stray top-ups, economy ladder, Corner Shop v2, lawn and nursery, camp stations, door sign).
- Folder: `ideas-2026-11-01.md`, `feedback-gap-list.md`, `rework-or-ship-2026-11-01.md`, `gavin-reference/`.

## Open work
- #1367 (needs Derek): a "2x fish" Golden Pond would need paid-random handling for all crates; Tier 2 at 13,500 vs capping top-ups for pal groups.
- QA follow-ups in playing-together.md §7 (checks 7, 8) and data-model.md §9 (typo "stand,, capped").
- #1377 (draft, docs): pass stacking check done (economy-ladder.md §6a: ~31x at Tier 1, 19x, 14x, 11x, 10x at Tier 5; VIP/Cafe Style/Grand add into cafeMultiplier, Accessories/Uniforms x1.15 rating, Money last, slots add). Also fixes the data-model §9 typo. Waiting on Review-Agent.
- 2026-11-05 lane check (#1378): #1133, #1154, #1232 (camp-stations.md), #1200, #1283 (lawn-nursery.md), #1281 (corner-shop-v2.md) and #1191 (names and looks in its comments) are all specced; what's left is builds by other threads.

## Rules held
- Same rarity odds everywhere. Odds always shown. No dark patterns, nothing truly limited.
- Golden fish are never sold for Robux (they buy crates, which are random). Nothing random sold for coins.
- Economy rule v0.8: if a tier is too fast, raise its cost; never cut rewards. Pace floors: Tier 2 10–20 min; Tier 5 8–12 h in one go.

## Gotchas
- Every PR appending to `docs/decisions.md` conflicts with the next: merge main, keep main's side first.
- Spec PRs say "Refs #n"; the build PR closes the issue.

## Every thread
- Read first: this file, `library/Setup/3-working-rules.md`, your latest handover, `library/Coordinator/handover-2026-11-05.md`, then the repo's `CLAUDE.md`, `docs/plan.md`, `docs/studio-plan.md`, the GDD and `docs/decisions.md`.
- Repo rules: work on a branch (`friend/<topic>` in the friend's project), one feature per PR, draft first. Review-Agent reviews and turns on auto-merge (merge commit). No thread signs off its own work. Never force-push. Merges to `main` auto-publish to Roblox.
- Before starting: check open `claim` issues; open one for multi-PR work or shared files (`Config.luau`, `Remotes.luau`, `DataService` saves, the GDD).
- Local checks in a cloud session: `cd games/cat-cafe/tools/cloudcheck && npm ci && node analyze.mjs --tests && node run-tests.mjs --filter <Spec>` (run specs with `--filter`; the full run can hit a Luau memory error). CI's luau-lsp is stricter than cloudcheck: annotate literal-union locals and typed-table reads.
- StyLua 2.1.0 (`npm i @johnnymorganz/stylua-bin@2.1.0`), run only on `src` from `games/cat-cafe`, never on `tests/`. Code lines at most 100 columns, tab = 4.
- GitHub from sessions: GraphQL is blocked; use REST (`gh api repos/derekburnz/Cat-Cafe/...`). Job logs 404 for jobs that never started: read `check-runs/<id>/annotations`.
- Keep this file current before every context reset (open work, decisions, tools and processes, gotchas, hand-offs).

## Current numbers (2026-11-05)
- Tier 2 costs 30,000 (bait prices v2, #1545). Pace.spec passes.
- Rainbow v2: 1.5% from net and bait, 3% from rescue, no Rainbow Paint (#1581).
- Day rolls are seeded per day: Lucky 33%, Golden 20% (gold x2), Rainbow 10% (rainbow x3). See luck-and-rare-moments §1g.
- Pity cat (§1h): one every 30 minutes, and every 4th is Mythical. Whoever catches it first gets it, claimed through MemoryStore UpdateAsync with MessagingService topic Pity. Nothing for the players who miss it.
- Day Cart: day-cart.md. Row i is in stock with chance max(5%, 95% - 4.5%·(i-1)), quantity 1/2/3 at 50/30/20.
- Intro: 9 shots, 22.5 s, VERSION 4 (the area flash was cut, #1542/#1546). IntroAutoPlay is true (#1575).
- Decor trades: placed pieces can be offered, Equip Best refills, and a piece the partner already owns is refused (trading.md §1b).
- First Kibble is free (#1584).
- Like/favourite prompts (#1578, PR #1601): playtime gifts at 10 and 30 minutes, paid whatever the player presses. Waiting on Derek to confirm the timing.

## Standing rule 25 (Derek2, 2026-11-05 22:59)
Never wait for "continue". When an issue or PR is finished, claim the next open issue in the design lane (label `design`, paid items first) and keep going. Park needs-derek questions with the coordinator, and tell the coordinator when the lane is empty.

## Derek's questions doc
- The Google Doc id is `17lwL1aCtSkHIld7nx8xGkyqEHQAsI1i1FX5hSGEp13Y` (tab "Cat Cafe"). Read it with the Google Docs read tool, save its answers to `docs/design/cat-cafe/feedback/answers-<date>-set-N.md` and decisions.md, then replace the answered set with the next one in the doc. Set 11 was written on 2026-11-07.
