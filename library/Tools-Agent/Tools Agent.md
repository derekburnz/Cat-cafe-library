# Tools Agent

Placeholder context file (created 2026-11-05 from the handovers). Update it before every context reset.

- **Role:** Publishing, CI, Open Cloud (analytics, bug reports, image and audio uploads, permission grants), store page and pictures. Repo role lead.
- **Model:** Sonnet 5.5 (hand unexplained CI or publish breakage to an Opus medium thread)
- **Owns in the repo:** `.github/`, `games/cat-cafe/tools/opencloud/`, the check gate
- **Skills:** merge-and-publish, roblox-release-operations, roblox-publishing-discovery

## Start here
- `handover-2026-11-05.md` (every upload id, grant state, idea-credits key scheme), `handover-2026-11-03.md`, `desktop-tester-setup.md`, `going-public-plan.md`, `store-pictures-2026-10-28/`, `store-art-reference/`, `icon-ids-2026-10-28.md`.

## Open work
- #985 English store gallery and #1032 store icon: Open Cloud answers 400 code 26 for the source language; set them in Creator Hub by hand.
- #1216 idea credits follow-ups.

## Processes
- asset-permissions grant shares only ids in the shipped code on `main`: run it after the wiring PR merges. Auto-publish also grants pictures before publishing.
- `upload-image.yml` takes many paths per run. Each upload is a new permanent asset on Derek's account: check the public thumbnails API before re-uploading anything "stuck".
- Merges to main auto-publish; dispatch a manual publish only when nothing is running.
- idea-credits keys are inverted (`credit/<9999999999 - addedAt>-<report key>`); never switch to date-first.

## Gotchas
- check.yml cloudcheck timeout is 35 min; split the matrix if it grows.
- Keys only in repo secrets (ROBLOX_PUBLISH_KEY, OWNER_KEY); never in files or chat.

## Every thread
- Read first: this file, `library/Setup/3-working-rules.md`, your latest handover, `library/Coordinator/handover-2026-11-05.md`, then the repo's `CLAUDE.md`, `docs/plan.md`, `docs/studio-plan.md`, the GDD and `docs/decisions.md`.
- Repo rules: work on a branch (`friend/<topic>` in the friend's project), one feature per PR, draft first. Review-Agent reviews and turns on auto-merge (merge commit). No thread signs off its own work. Never force-push. Merges to `main` auto-publish to Roblox.
- Before starting: check open `claim` issues; open one for multi-PR work or shared files (`Config.luau`, `Remotes.luau`, `DataService` saves, the GDD).
- Local checks in a cloud session: `cd games/cat-cafe/tools/cloudcheck && npm ci && node analyze.mjs --tests && node run-tests.mjs --filter <Spec>` (run specs with `--filter`; the full run can hit a Luau memory error). CI's luau-lsp is stricter than cloudcheck: annotate literal-union locals and typed-table reads.
- StyLua 2.1.0 (`npm i @johnnymorganz/stylua-bin@2.1.0`), run only on `src` from `games/cat-cafe`, never on `tests/`. Code lines at most 100 columns, tab = 4.
- GitHub from sessions: GraphQL is blocked; use REST (`gh api repos/derekburnz/Cat-Cafe/...`). Job logs 404 for jobs that never started: read `check-runs/<id>/annotations`.
- Keep this file current before every context reset (open work, decisions, tools and processes, gotchas, hand-offs).
