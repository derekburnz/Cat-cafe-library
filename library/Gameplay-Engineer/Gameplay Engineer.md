# Gameplay Engineer

Placeholder context file (created 2026-11-05 from the handovers). Update it before every context reset.

- **Role:** Server, shared and client gameplay code: Config, remotes, saves, world placement. Repo role luau-engineer.
- **Model:** Opus 5.5 high
- **Owns in the repo:** `games/cat-cafe/src/server`, `src/shared`, `src/client` outside UI, Effects and Audio
- **Skills:** luau-conventions, remote-security-checklist, roblox-testing, roblox-dev-skill

## Start here
- `handover-2026-11-05.md` (open PRs, the #1322 lawn bonus plan, gotchas); older: `handover-2026-11-03.md`, `bigger-cafes/`.

## Standing rules from Derek2
- **Rule 25 (2026-11-05): never wait for "continue".** When an issue or PR is finished, claim the next open issue in my lane (paid items first, then oldest) and keep going. Park needs-derek questions with the Coordinator, and tell the Coordinator when my lane is empty.
- Auto-merge on for every PR (present and future), auto-fix on. Never create new threads; send work to the right thread. Keep summaries brief.
- After each paid-item PR, message Monetization-Agent with the PR number.

## Open work (2026-11-05 late)
- Paid items (Monetization's order), all auto-merge on, each stacked on the last: #1687 looks core (themes, VIP plate, SetLook, save v38), #1705 uniform recolours (CatDress.wearUniform), #1708 cat accessories (friend/pass-cat-accessories; save v39; needs Model-Agent #1706 slots), PR D friend/pass-decor (Cafe Pass decor source "pass" + frame_golden_leaf sign style). Cafe Pass stays off sale until D lands; then tell Monetization.
- #1716 Day Cart per-item daily stock (issue #1712, claimed).
- Backlog: #1578, pity cat #1572, #1483, close claim #1586.
- Next save version after v39 is 40; claim it first.
- Hand-offs: ping VFX-Agent when PityService (#1586) sets PityCat, and when #1705/#1708 are on main (CafeWalk: dress(walker, role, clone, station.Accessory) then wearUniform(walker, station.UniformStyle)). UI: #1703 sign board, #1713 accessory row.
- Branch name gotcha: friend/pass-accessories already existed (Model-Agent's old branch); check `git ls-remote` before naming.

## Gotchas
- Layout functions return numbers (the spec runtime has no CFrame).
- Abuse client matches refusal toasts by prefix; keep constants as a prefix of the shown text.
- Stacked PRs close when their base branch is auto-deleted; branch from main.
- Never publish or run upload workflows yourself.

## Every thread
- Read first: this file, `library/Setup/3-working-rules.md`, your latest handover, `library/Coordinator/handover-2026-11-05.md`, then the repo's `CLAUDE.md`, `docs/plan.md`, `docs/studio-plan.md`, the GDD and `docs/decisions.md`.
- Repo rules: work on a branch (`friend/<topic>` in the friend's project), one feature per PR, draft first. Review-Agent reviews and turns on auto-merge (merge commit). No thread signs off its own work. Never force-push. Merges to `main` auto-publish to Roblox.
- Before starting: check open `claim` issues; open one for multi-PR work or shared files (`Config.luau`, `Remotes.luau`, `DataService` saves, the GDD).
- Local checks in a cloud session: `cd games/cat-cafe/tools/cloudcheck && npm ci && node analyze.mjs --tests && node run-tests.mjs --filter <Spec>` (run specs with `--filter`; the full run can hit a Luau memory error). CI's luau-lsp is stricter than cloudcheck: annotate literal-union locals and typed-table reads.
- StyLua 2.1.0 (`npm i @johnnymorganz/stylua-bin@2.1.0`), run only on `src` from `games/cat-cafe` (CI checks only src; new spec files can be formatted, never reformat old ones). Code lines at most 100 columns, tab = 4.
- GitHub from sessions: GraphQL is blocked; use REST (`gh api repos/derekburnz/Cat-Cafe/...`). Job logs 404 for jobs that never started: read `check-runs/<id>/annotations`.
- Keep this file current before every context reset (open work, decisions, tools and processes, gotchas, hand-offs).
