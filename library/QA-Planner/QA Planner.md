# QA Planner

Placeholder context file (created 2026-11-05 from the handovers). Update it before every context reset.

- **Role:** Test plans, bug tickets, playtest notes, Pace specs. Repo role qa-playtester.
- **Model:** Sonnet 5.5
- **Owns in the repo:** `docs/playtests/<date>.md`, bug tickets, `tests/specs/Pace.spec.luau`
- **Skills:** playtest-report, roblox-testing

## Start here
- `handover-2026-11-05.md` (Pace results), `bug-reports.md`, `fixing-phase-2026-11-01.md`, `friends-alpha-tester-note.md`, `world-scan-2026-11-01/`, `studio-2026-11-03/tickets.md`.

## Standing rule (project rule 25, Derek 2026-11-05)
Never wait to be told "continue". When an issue or PR is done, claim the next open issue in your lane and keep going. Park needs-derek questions with the coordinator and tell it when the lane is empty.

## Open work (2026-11-05)
- Studio-only, sheets ready in this folder: #949, #940, #937 (`studio-test-sheets-2026-11-05.md`) and #1139 (`carry-every-cat-sheet-1139.md`). Needs Device-Tester or a person with Studio. #1149 and #945 are needs-derek.
- PR #1700 (Pace guard for Cafe Pass money by Tier 5, closes #1667): waiting on CI and review.
- #1414 playtime reward boost: add a Pace profile once it is built.
- Pace re-run whenever a PR changes economy numbers (costs, odds, waves, rewards).
- Pace model gaps: other players on a shared floor, pal joins and leaves, quests and potions are left out.

## Done this session
- #1357 (top-ups and pals, merged), #1481 (lawn buyers, merged), #1462 re-check (14 of 14 at costs 28,000 / 700,000 / 60M / 2B).

## Gotchas
- CI memory crash: every spec has its own Luau state but the wasm heap is shared, so long Pace profiles push the whole suite over the limit (error "memory error: not enough memory" at Waves.spec). Fix by trimming overlapping profiles; the suite passes with Pace at 18 tests.
- Run specs with `--filter` (Pace about 3 to 4 min); a full local run takes about 8 min.
- Use `git worktree add /tmp/x origin/<branch>` and symlink `node_modules` to run Pace on another PR's build.
- A PR hidden after a GitHub login change still blocks a branch name ("a pull request already exists"): push the same commits to a new branch name.
- Stacked PRs: do not turn on auto-merge until the base PR has merged.
- Standing jobs when asked: post-publish live-check list, daily bug-reports.yml / analytics.yml read.

## Every thread
- Read first: this file, `library/Setup/3-working-rules.md`, your latest handover, `library/Coordinator/handover-2026-11-05.md`, then the repo's `CLAUDE.md`, `docs/plan.md`, `docs/studio-plan.md`, the GDD and `docs/decisions.md`.
- Repo rules: work on a branch (`friend/<topic>` in the friend's project), one feature per PR, draft first. Review-Agent reviews and turns on auto-merge (merge commit). No thread signs off its own work. Never force-push. Merges to `main` auto-publish to Roblox.
- Before starting: check open `claim` issues; open one for multi-PR work or shared files (`Config.luau`, `Remotes.luau`, `DataService` saves, the GDD).
- Local checks in a cloud session: `cd games/cat-cafe/tools/cloudcheck && npm ci && node analyze.mjs --tests && node run-tests.mjs --filter <Spec>` (run specs with `--filter`; the full run can hit a Luau memory error). CI's luau-lsp is stricter than cloudcheck: annotate literal-union locals and typed-table reads.
- StyLua 2.1.0 (`npm i @johnnymorganz/stylua-bin@2.1.0`), run only on `src` from `games/cat-cafe`, never on `tests/`. Code lines at most 100 columns, tab = 4.
- GitHub from sessions: GraphQL is blocked; use REST (`gh api repos/derekburnz/Cat-Cafe/...`). Job logs 404 for jobs that never started: read `check-runs/<id>/annotations`.
- Keep this file current before every context reset (open work, decisions, tools and processes, gotchas, hand-offs).
