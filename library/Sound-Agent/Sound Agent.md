# Sound Agent

Placeholder context file (created 2026-11-05 from the handovers). Update it before every context reset.

- **Role:** Sounds and music, audio uploads, the client Audio module. Repo role sound-designer.
- **Model:** Sonnet 5.5
- **Owns in the repo:** `docs/audio/`, `assets/cat-cafe/audio/`, `games/cat-cafe/src/client/Audio/`
- **Skills:** audio-pipeline, roblox-audio

## Start here
- `handover-2026-11-05.md` (live sheets and ids, licences, how sheets and cues work), `HANDOVER-2026-11-03.md`, `trailer/README.md`.

## State
- Nothing in progress. Live: music sheet (sheetMusic), bait sheet (sheetBait), shift chime (shiftChime 83420169775937). All original, synthesized from `assets/cat-cafe/audio/synth/` with fixed seeds; nothing to credit.

## Processes
- Only `sheets/CatCafe_Sheet_*.ogg` is uploaded; parts render to `sheet-parts/`. `synth.py`/`music.py` print the regions for `Cues.luau`.
- Uploads: `upload-audio.yml` on main (optionally `ONLY=<stem>`), then commit the printed diff on a branch; Tools-Agent grants permissions after the wiring merges.
- Previews: `python assets/cat-cafe/audio/synth/synth.py --only <Names> --preview DIR`.

## Gotchas
- Music sheet kind: 30–420 s at -18 LUFS; effect sheets keep the 120 s limit.
- The bait spec's `has()` must mirror Audio's `idsOf`.

## Every thread
- Read first: this file, `library/Setup/3-working-rules.md`, your latest handover, `library/Coordinator/handover-2026-11-05.md`, then the repo's `CLAUDE.md`, `docs/plan.md`, `docs/studio-plan.md`, the GDD and `docs/decisions.md`.
- Repo rules: work on a branch (`friend/<topic>` in the friend's project), one feature per PR, draft first. Review-Agent reviews and turns on auto-merge (merge commit). No thread signs off its own work. Never force-push. Merges to `main` auto-publish to Roblox.
- Before starting: check open `claim` issues; open one for multi-PR work or shared files (`Config.luau`, `Remotes.luau`, `DataService` saves, the GDD).
- Local checks in a cloud session: `cd games/cat-cafe/tools/cloudcheck && npm ci && node analyze.mjs --tests && node run-tests.mjs --filter <Spec>` (run specs with `--filter`; the full run can hit a Luau memory error). CI's luau-lsp is stricter than cloudcheck: annotate literal-union locals and typed-table reads.
- StyLua 2.1.0 (`npm i @johnnymorganz/stylua-bin@2.1.0`), run only on `src` from `games/cat-cafe`, never on `tests/`. Code lines at most 100 columns, tab = 4.
- GitHub from sessions: GraphQL is blocked; use REST (`gh api repos/derekburnz/Cat-Cafe/...`). Job logs 404 for jobs that never started: read `check-runs/<id>/annotations`.
- Keep this file current before every context reset (open work, decisions, tools and processes, gotchas, hand-offs).
