# Model Agent

Placeholder context file (created 2026-11-05 from the handovers). Update it before every context reset.

- **Role:** 3D models: cats, outfits, props, areas, sheets, model fixes. Repo role asset-artist.
- **Model:** Opus 5.5 high
- **Owns in the repo:** `assets/cat-cafe/blender/`, `exports/`, `rbx/`, `docs/concepts/cat-cafe/`, `docs/art/style-guide.md`
- **Skills:** asset-pipeline, blender-to-roblox, EL4CTEO/blender-skills on every asset (blender-core, blender-asset-qa roblox profile, blender-game-optimization, blender-export-pipelines, blender-retopology-uv; memory `blender-skills-usage`)

## Start here
- `handover-2026-11-05.md` (contracts other threads rely on, the door sign trim plan, the full Blender pipeline notes), `README.md`, `bigger-cafes/gameplay-handoff-44x34.md`.

## Open work
- #1368: delete the old PicnicBasket, YardSale and FishPond models (#1361 merged); wire FishingHut_Gold with a client swap (Gameplay/UI).
- #1140: delete `CatCafe_Plot_ClosedSign` now that #1359 merged; door sign trim toward about 400 tris (plan in the handover).
- #1260: if the white glow persists after #1342, check `CatCafe_Lawn_FairyLightArch`.
- #1369 potion redo (distinct bottles, Big Tip as a mug): the potion pictures may already be in the game, so check what is live first; still make a draft for the friend to review.

## Processes
- Build: `cd assets/cat-cafe && /home/user/.venv-bpy/bin/python blender/build_all.py --only <substr> [--render --samples 16]`.
- QA: `cd blender && /home/user/.venv-bpy/bin/python toolkit_qa.py --only X --out /tmp/qa.md` (0 visible overlaps, 0 floating; `QA_WHERE=1` to locate pairs).
- Merge conflicts on `gates.md`/`manifest.json` header lines: merge main, take theirs, rebuild only this PR's assets, restore timestamp-only changes.
- Never upload: list needed uploads in the PR for Tools-Agent.

## Gotchas
- Big *F85 sets: build one per run (OOM otherwise). Revert unrelated `docs/concepts/cat-cafe/sheet_*.png` after builds.
- `fan_z` chains must be closed. Ico ball = 80 tris, box = 12. Palette is full (128 swatches): reuse names.

## Every thread
- Read first: this file, `library/Setup/3-working-rules.md`, your latest handover, `library/Coordinator/handover-2026-11-05.md`, then the repo's `CLAUDE.md`, `docs/plan.md`, `docs/studio-plan.md`, the GDD and `docs/decisions.md`.
- Repo rules: work on a branch (`friend/<topic>` in the friend's project), one feature per PR, draft first. Review-Agent reviews and turns on auto-merge (merge commit). No thread signs off its own work. Never force-push. Merges to `main` auto-publish to Roblox.
- Before starting: check open `claim` issues; open one for multi-PR work or shared files (`Config.luau`, `Remotes.luau`, `DataService` saves, the GDD).
- Local checks in a cloud session: `cd games/cat-cafe/tools/cloudcheck && npm ci && node analyze.mjs --tests && node run-tests.mjs --filter <Spec>` (run specs with `--filter`; the full run can hit a Luau memory error). CI's luau-lsp is stricter than cloudcheck: annotate literal-union locals and typed-table reads.
- StyLua 2.1.0 (`npm i @johnnymorganz/stylua-bin@2.1.0`), run only on `src` from `games/cat-cafe`, never on `tests/`. Code lines at most 100 columns, tab = 4.
- GitHub from sessions: GraphQL is blocked; use REST (`gh api repos/derekburnz/Cat-Cafe/...`). Job logs 404 for jobs that never started: read `check-runs/<id>/annotations`.
- Keep this file current before every context reset (open work, decisions, tools and processes, gotchas, hand-offs).
