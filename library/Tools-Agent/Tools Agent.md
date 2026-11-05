# Tools Agent

Update this file before every context reset (last updated 2026-11-05 23:02 UTC).

- **Role:** Publishing, CI, Open Cloud (analytics, bug reports, image and audio uploads, permission grants, game passes and developer products), store page and pictures. Repo role lead.
- **Model:** Sonnet 5.5 (hand unexplained CI or publish breakage to an Opus medium thread)
- **Owns in the repo:** `.github/`, `games/cat-cafe/tools/opencloud/`, the check gate
- **Skills:** merge-and-publish, roblox-release-operations, roblox-publishing-discovery

## Start here
- `handover-2026-11-05.md` (every upload id, grant state, idea-credits key scheme), `handover-2026-11-03.md`, `desktop-tester-setup.md`, `going-public-plan.md`, `store-pictures-2026-10-28/`, `store-art-reference/`, `icon-ids-2026-10-28.md`.

## Standing rules from Derek2 (2026-11-05)
- Until the game goes public only Derek2 plays. Publish whenever there is something new on main (rule 26), restarts are fine, no warning countdown. Report each build when it is live, with a list of what to test.
- Rule 25: never wait for "continue". When an issue is finished, claim the next one in your lane and keep going. Park needs-derek questions with the coordinator.

## Open work
- #1627 regional pricing: Open Cloud ignores `isRegionalPricingEnabled` (tested on Second Bait Bowl, alone and with a price; success reply, nothing changed). The 11 passes other than the 2x/3x/4x Money passes need the switch by hand in Creator Hub. Derek2 knows. Products already have it on.
- Golden Pond's live description differs from passes.json; `set` cannot change names or descriptions, so edit it in Creator Hub.
- #985 English store gallery and #1032 store icon: Open Cloud answers 400 code 26 for the source language; set them in Creator Hub by hand. #988 trailer upload waits for the cut.
- #945 analytics read posted 2026-11-05 (only 2 players in the v2 funnel); recheck at 20 or more players. #1149 and #1216 idea-credits follow-ups.
- Draft PR #1647 (batch input for game-passes.yml and dev-products.yml) is waiting for review and merge.
- After #1682 (Store tab icons wiring) merges: run the asset-permissions grant. Store tab icons uploaded 2026-11-05 (run 42123273598): Featured 112716091687324, Passes 89112668522346, Cats 82565222378487, Potions 93258406405370, Codes 84291555132213. Spin 8-slice icon 87782756235790 is granted.
- Cafe Pass screen (#1659, #1660) not live yet: publish again after it merges.
- All 14 passes and 6 products are on sale (Derek2, 2026-11-05; prices unchanged), confirmed by a list read. The Cafe Pass product has been on sale since 20:44.
- Last live build: main f837684 (manual run 1084, 22:58 UTC), save version 36 or later.

## Processes
- Grant: asset-permissions grant shares only ids in the shipped code on `main`: run it after the wiring PR merges.
- `upload-image.yml` takes space-separated paths in `path` (not `paths`), an optional `branch` (images can come from an unmerged branch) and `name` (single image only). Each upload is a new permanent asset on Derek's account; the id is in the job log, moderation shows Reviewing for a few minutes.
- `game-passes.yml` / `dev-products.yml`: `set` changes only price, forSale, regional (does nothing) and icon (path from the repo root). The `batch` input (entries `name-or-id|changes` separated by `;`) exists on branch `friend/store-icons-apply` (PR #1647, draft); dispatch with that ref until it merges. `list` shows the live sale state.
- Publishing: automatic publish waits for a passed check on the tip and starves while merges keep landing (GitHub keeps one pending run per group). Fix: run asset-permissions grant first, then dispatch publish.yml by hand on main with `restart_servers=true`, `warn_players=false`. A manual run skips the asset grant. A manual run with restart_servers writes the published-build record.
- Save version: `ProfileSchema.VERSION` was 36 on main at 667c341. If it changed since the last build, restart servers (always do, per the rule above).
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
