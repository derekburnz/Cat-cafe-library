# Tools Agent

Update this file before every context reset (last updated 2026-11-05 22:45 UTC).

- **Role:** Publishing, CI, Open Cloud (analytics, bug reports, image and audio uploads, permission grants, game passes and developer products), store page and pictures. Repo role lead.
- **Model:** Sonnet 5.5 (hand unexplained CI or publish breakage to an Opus medium thread)
- **Owns in the repo:** `.github/`, `games/cat-cafe/tools/opencloud/`, the check gate
- **Skills:** merge-and-publish, roblox-release-operations, roblox-publishing-discovery

## Start here
- `handover-2026-11-05.md` (every upload id, grant state, idea-credits key scheme), `handover-2026-11-03.md`, `desktop-tester-setup.md`, `going-public-plan.md`, `store-pictures-2026-10-28/`, `store-art-reference/`, `icon-ids-2026-10-28.md`.

## Standing rule from Derek2 (2026-11-05, until the game goes public)
Only Derek2 plays during the playtest. Publish whenever there is something new, restarts are fine, no warning countdown. Report each build when it is live, with a list of what to test.

## Open work
- #1627 regional pricing: Open Cloud ignores `isRegionalPricingEnabled` (tested on Second Bait Bowl, alone and with a price; success reply, nothing changed). The 11 passes other than the 2x/3x/4x Money passes need the switch by hand in Creator Hub. Derek2 knows.
- Golden Pond's live description differs from passes.json; `set` cannot change names or descriptions, so edit it in Creator Hub.
- #985 English store gallery and #1032 store icon: Open Cloud answers 400 code 26 for the source language; set them in Creator Hub by hand. #988 trailer upload waits for the cut.
- #945 analytics read posted 2026-11-05 (only 2 players in the v2 funnel); recheck at 20 or more players. #1149 and #1216 idea-credits follow-ups.
- Run the asset-permissions grant after PR #1666 (Spin 8-slice icon 87782756235790) and the Store tab icon wiring (#1679 ids below) merge; an automatic publish also grants.
- Store tab icons uploaded 2026-11-05 (run 42123273598): Featured 112716091687324, Passes 89112668522346, Cats 82565222378487, Potions 93258406405370, Codes 84291555132213.
- Store icons: all 14 passes and 6 products have their icons set on Roblox (#1623 closed). Market tab, Spin and Night Market icons are in #1648 (on main).

## Processes
- Grant: asset-permissions grant shares only ids in the shipped code on `main`: run it after the wiring PR merges.
- `upload-image.yml` takes space-separated paths in `path` (not `paths`), an optional `branch` (images can come from an unmerged branch) and `name` (single image only). Each upload is a new permanent asset on Derek's account; the id is in the job log, moderation shows Reviewing for a few minutes.
- `game-passes.yml` / `dev-products.yml`: `set` changes only price, forSale, regional (does nothing) and icon (path from the repo root). PR #1647 (draft) adds a `batch` input (entries `name-or-id|changes` separated by `;`); until it merges, one run changes one item.
- Publishing: automatic publish waits for a passed check on the tip and starves while merges keep landing (GitHub keeps one pending run per group). Fix: dispatch publish.yml by hand on main with `restart_servers=true`, `warn_players=false`. A manual run skips the asset grant, so run asset-permissions grant first. A manual run with restart_servers writes the published-build record.
- Save version: `ProfileSchema.VERSION` is 36 on main as of 667c341 (live). If it changed since the last build, restart servers.
- idea-credits keys are inverted (`credit/<9999999999 - addedAt>-<report key>`); never switch to date-first.

## Gotchas
- check.yml cloudcheck timeout is 35 min; split the matrix if it grows.
- Keys only in repo secrets (ROBLOX_PUBLISH_KEY, OWNER_KEY); never in files or chat.
- The GitHub, remote-devices and claude-code-remote tools disconnect now and then; reload with ToolSearch.

## Every thread
- Read first: this file, `library/Setup/3-working-rules.md`, your latest handover, `library/Coordinator/handover-2026-11-05.md`, then the repo's `CLAUDE.md`, `docs/plan.md`, `docs/studio-plan.md`, the GDD and `docs/decisions.md`.
- Repo rules: work on a branch (`friend/<topic>` in the friend's project), one feature per PR, draft first. Review-Agent reviews and turns on auto-merge (merge commit). No thread signs off its own work. Never force-push. Merges to `main` auto-publish to Roblox.
- Before starting: check open `claim` issues; open one for multi-PR work or shared files (`Config.luau`, `Remotes.luau`, `DataService` saves, the GDD).
- Local checks in a cloud session: `cd games/cat-cafe/tools/cloudcheck && npm ci && node analyze.mjs --tests && node run-tests.mjs --filter <Spec>` (run specs with `--filter`; the full run can hit a Luau memory error). CI's luau-lsp is stricter than cloudcheck: annotate literal-union locals and typed-table reads.
- StyLua 2.1.0 (`npm i @johnnymorganz/stylua-bin@2.1.0`), run only on `src` from `games/cat-cafe`, never on `tests/`. Code lines at most 100 columns, tab = 4.
- GitHub from sessions: GraphQL is blocked; use REST (`gh api repos/derekburnz/Cat-Cafe/...`). Job logs 404 for jobs that never started: read `check-runs/<id>/annotations`.
- Keep this file current before every context reset (open work, decisions, tools and processes, gotchas, hand-offs).
