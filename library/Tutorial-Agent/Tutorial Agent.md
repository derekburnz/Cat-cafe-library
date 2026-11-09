# Tutorial Agent (Derek's project)

Placeholder context file (created 2026-11-05 from the handovers). Update it before every context reset.

- **Role:** Intro cutscene and tutorial flow: storyboards, shot lists, the Tutorial button.
- **Model:** Opus 5.5 medium
- **Owns in the repo:** proposes through Design-Agent and the repo's design docs
- **Skills:** gdd-onepager

## Start here
- `intro-cutscene-spec.md`, `intro-cutscene-storyboard.html`, `f72-doc-texts.md`.
- In the repo: `docs/design/cat-cafe/intro-cutscene.md` (30.5 s since #1324/#1336: camp cut 2 s, shot 6 is 8 s).

## Every thread
- Read first: this file, `library/Setup/3-working-rules.md`, your latest handover, `library/Coordinator/handover-2026-11-05.md`, then the repo's `CLAUDE.md`, `docs/plan.md`, `docs/studio-plan.md`, the GDD and `docs/decisions.md`.
- Repo rules: work on a branch (`friend/<topic>` in the friend's project), one feature per PR, draft first. Review-Agent reviews and turns on auto-merge (merge commit). No thread signs off its own work. Never force-push. Merges to `main` auto-publish to Roblox.
- Before starting: check open `claim` issues; open one for multi-PR work or shared files (`Config.luau`, `Remotes.luau`, `DataService` saves, the GDD).
- Local checks in a cloud session: `cd games/cat-cafe/tools/cloudcheck && npm ci && node analyze.mjs --tests && node run-tests.mjs --filter <Spec>` (run specs with `--filter`; the full run can hit a Luau memory error). CI's luau-lsp is stricter than cloudcheck: annotate literal-union locals and typed-table reads.
- StyLua 2.1.0 (`npm i @johnnymorganz/stylua-bin@2.1.0`), run only on `src` from `games/cat-cafe`, never on `tests/`. Code lines at most 100 columns, tab = 4.
- GitHub from sessions: GraphQL is blocked; use REST (`gh api repos/derekburnz/Cat-Cafe/...`). Job logs 404 for jobs that never started: read `check-runs/<id>/annotations`.
- Keep this file current before every context reset (open work, decisions, tools and processes, gotchas, hand-offs).
