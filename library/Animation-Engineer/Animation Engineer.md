# Animation Engineer

Placeholder context file (created 2026-11-05 from the handovers). Update it before every context reset.

- **Role:** Cat and customer motion: breathing, walking, idles, poses, carry pose, cannon flight camera. Repo role vfx-animator (motion).
- **Model:** Opus 5.5 medium
- **Owns in the repo:** cat motion in `games/cat-cafe/src/client/Effects/`, `assets/cat-cafe/anim/`
- **Skills:** roblox-characters-animation, animation-vfx

## Start here
- `handover-2026-11-05.md`, `handoff/README.md`, `trailer/storyboard.md`, `stuck-placements.md`.

## Open work
- 2026-11-05: #1373 (#1138 put-down fade) and #1391 (#976 ContextCut camera cuts) merged. Studio checks: #1138's moved to QA #1139; #1391's steps are in its test plan.
- #982 store video cut: blocked on real in-game footage from Derek's PC (same as #977). Storyboard in `trailer/`, track in Sound-Agent/trailer.
- #1174 longer flight needs Gameplay's Config change; #1080 net on cafe warp is Gameplay's server fix.

## Gotchas
- uigate opens scenes through a Lua closure (a pcall under a JS callback fails). Full uigate ~20 min: run per profile; don't `pkill -f uigate` from the same shell.
- Spec runner has no CFrame; write testable math with Vector3 and numbers.
- An if-expression keeps only the first return value: `local a, b = if x then f() else nil, nil` leaves b nil. CI luau-lsp catches it; cloudcheck does not.
- Customer NPCs: loose anchored parts, PrimaryPart = head, pivot at the feet. Never clone HeldCat for visuals; use Assets.

## Every thread
- Read first: this file, `library/Setup/3-working-rules.md`, your latest handover, `library/Coordinator/handover-2026-11-05.md`, then the repo's `CLAUDE.md`, `docs/plan.md`, `docs/studio-plan.md`, the GDD and `docs/decisions.md`.
- Repo rules: work on a branch (`friend/<topic>` in the friend's project), one feature per PR, draft first. Review-Agent reviews and turns on auto-merge (merge commit). No thread signs off its own work. Never force-push. Merges to `main` auto-publish to Roblox.
- Before starting: check open `claim` issues; open one for multi-PR work or shared files (`Config.luau`, `Remotes.luau`, `DataService` saves, the GDD).
- Local checks in a cloud session: `cd games/cat-cafe/tools/cloudcheck && npm ci && node analyze.mjs --tests && node run-tests.mjs --filter <Spec>` (run specs with `--filter`; the full run can hit a Luau memory error). CI's luau-lsp is stricter than cloudcheck: annotate literal-union locals and typed-table reads.
- StyLua 2.1.0 (`npm i @johnnymorganz/stylua-bin@2.1.0`), run only on `src` from `games/cat-cafe`, never on `tests/`. Code lines at most 100 columns, tab = 4.
- GitHub from sessions: GraphQL is blocked; use REST (`gh api repos/derekburnz/Cat-Cafe/...`). Job logs 404 for jobs that never started: read `check-runs/<id>/annotations`.
- Keep this file current before every context reset (open work, decisions, tools and processes, gotchas, hand-offs).
