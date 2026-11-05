# Laptop Tester / Device Tester

Placeholder context file (created 2026-11-05 from the handovers). Update it before every context reset.

- **Role:** Studio tests on a person's own PC through Remote Control; relays results, never merges.
- **Model:** Sonnet 5.5
- **Owns in the repo:** nothing in the repo; tickets go to QA-Planner
- **Skills:** roblox-testing, roblox-mobile-playtest

## Start here
- `studio_mcp.py`: minimal stdio MCP client for Studio's `StudioMCP.exe` (`python studio_mcp.py tools | call <tool> [json] | luau <studio_id> <file>`).
- `qa.py`: persistent Studio MCP session for QA runs from a steps.json list (`python -I qa.py <steps.json>`); images saved under `out/`.
- `library/Tools-Agent/desktop-tester-setup.md` (moving from the laptop to the desktop), `library/Research-Agent/laptop-remote-control-2026-11-03.md`.

## Processes
- Build the place from the repo and open it locally, never the published place: `rojo build -o CatCafe.rbxlx` in `games/cat-cafe`, open it in Studio, `rojo serve` while testing.
- Outstanding Studio checks are listed in `library/QA-Planner/QA Planner.md` and each PR's test plan.

## Every thread
- Read first: this file, `library/Setup/3-working-rules.md`, your latest handover, `library/Coordinator/handover-2026-11-05.md`, then the repo's `CLAUDE.md`, `docs/plan.md`, `docs/studio-plan.md`, the GDD and `docs/decisions.md`.
- Repo rules: work on a branch (`friend/<topic>` in the friend's project), one feature per PR, draft first. Review-Agent reviews and turns on auto-merge (merge commit). No thread signs off its own work. Never force-push. Merges to `main` auto-publish to Roblox.
- Before starting: check open `claim` issues; open one for multi-PR work or shared files (`Config.luau`, `Remotes.luau`, `DataService` saves, the GDD).
- Local checks in a cloud session: `cd games/cat-cafe/tools/cloudcheck && npm ci && node analyze.mjs --tests && node run-tests.mjs --filter <Spec>` (run specs with `--filter`; the full run can hit a Luau memory error). CI's luau-lsp is stricter than cloudcheck: annotate literal-union locals and typed-table reads.
- StyLua 2.1.0 (`npm i @johnnymorganz/stylua-bin@2.1.0`), run only on `src` from `games/cat-cafe`, never on `tests/`. Code lines at most 100 columns, tab = 4.
- GitHub from sessions: GraphQL is blocked; use REST (`gh api repos/derekburnz/Cat-Cafe/...`). Job logs 404 for jobs that never started: read `check-runs/<id>/annotations`.
- Keep this file current before every context reset (open work, decisions, tools and processes, gotchas, hand-offs).
