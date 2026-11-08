# Model Agent

Placeholder context file (created 2026-11-05 from the handovers). Update it before every context reset.

- **Role:** 3D models: cats, outfits, props, areas, sheets, model fixes. Repo role asset-artist.
- **Model:** Opus 5.5 high
- **Owns in the repo:** `assets/cat-cafe/blender/`, `exports/`, `rbx/`, `docs/concepts/cat-cafe/`, `docs/art/style-guide.md`
- **Skills:** asset-pipeline, blender-to-roblox, EL4CTEO/blender-skills on every asset (blender-core, blender-asset-qa roblox profile, blender-game-optimization, blender-export-pipelines, blender-retopology-uv; memory `blender-skills-usage`)

## Start here
- `handover-2026-11-05.md` (contracts other threads rely on, the door sign trim plan, the full Blender pipeline notes), `README.md`, `bigger-cafes/gameplay-handoff-44x34.md`.

## Open work (2026-11-07)
- #2181 King Cat pass icon MERGED 11-07 17:48 (#2180): `store_icons.king_cat`, `CatCafe_Icon_Pass_KingCat`. Upload to pass 2074682301 waits for Derek2's OK (Tools-Agent). Files: `/mnt/project-files/Model-Agent/king-cat-pass/`.
- #2155 Tail Bow MERGED 11-07 15:58 (#2109): `CatCafe_Accessory_TailBow` (sit/work) and `_TailBow_Walk`, `Outfit_TailBow` in the Tail part of all 375 cats (accessories.tail_bow_slot, TAIL_LOOKS). Gameplay's #2144 adds the Looks entry and Follows = "Tail". Sheet: `tail-bow-sheet.jpg`.
- Lane empty as of 02:25 UTC. Merged 11-06/07: #1921 Cafe Pass 31 to 34 (Maple set), #1928 Grand Opening ribbon and bunting (#1922), #1941 all 20 badge icons (#1934). Branch `claude/project-thread-f717r8` sits at main after #1941; restart it from origin/main for new work.
- Winter Cafe kit (#1949) PARKED: Derek's Set 11 answers dropped the event for launch (PR #1958). Everything is in `winter-cafe-kit/` (patch against ce542575, `winter.py`, renders, sheet, README with restore steps and what is left). Never opened as a PR. Pick it up only if the event comes back.

## Standing rules
- Rule 25 (Derek2, 2026-11-05): never wait for "continue". When an issue or PR is finished, claim the next open issue in my lane (`model`, `store-art`): paid items first, then oldest. Park needs-derek questions with the coordinator, and tell the coordinator when my lane is empty.

- Rule (Derek2, 2026-11-08): every ad, thumbnail, store picture and icon is seen tiny in the Roblox feed and tinier on phone, so the key subject (the cat or character, the headline number) must be big and fill the frame. Check each at phone-tile size (about 150 px wide) and scale the hero up where it reads small. His example: scaling up only the character took a thumbnail from about 5.2k to 7.5k plays.

## Processes
- Build: `cd assets/cat-cafe && /home/user/.venv-bpy/bin/python blender/build_all.py --only <substr> [--render --samples 16]`.
- QA: `cd blender && /home/user/.venv-bpy/bin/python toolkit_qa.py --only X --out /tmp/qa.md` (0 visible overlaps, 0 floating; `QA_WHERE=1` to locate pairs).
- Merge conflicts on `gates.md`/`manifest.json` header lines: merge main, take theirs, rebuild only this PR's assets, restore timestamp-only changes.
- Never upload: list needed uploads in the PR for Tools-Agent.

## Gotchas
- A prop baked into a cat's Head frame (like the stall's scarf) must transform `common.PRIMS[mesh]` with the mesh, or rbx_export places the parts wrong and toolkit_qa shows false overlaps. Use `common.bake_transform`/`scale_mesh` or update PRIMS by hand.
- Plot overlays (snow, bunting) are QA'd alone, so icicles or frost that only touch the cafe count as floating: hang them off the overlay's own snow instead.
- Cloud bpy: no venv is preinstalled; `uv venv -p 3.13 /home/user/.venv-bpy && uv pip install -p /home/user/.venv-bpy/bin/python bpy numpy` (about 10 minutes).
- Scale renders: write a scratch script that builds cats with `cats.build_cat`, moves them with `matrix_world`, dresses them with `poses.accessory_copies`, then calls `common.render_preview`. Prefix context objects with `_v_` so they stay visible but stay out of the framing.
- Overlapping same-depth boxes or a stem as deep as its leaf can share vertices. `remove_doubles` then merges them, normals flip and Cycles renders black slivers. Give each piece its own depth (the Roblox parts are fine either way).
- An accessory slot added to HEAD_LOOKS rebuilds every cat: `build_all --only CatCafe_Cat_` takes about 2 minutes. Then restore the cat fbx/glb files, which only change timestamps.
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
