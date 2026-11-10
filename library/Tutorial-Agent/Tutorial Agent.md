# Tutorial Agent (Derek's project)

Placeholder context file (created 2026-11-05 from the handovers). Update it before every context reset.

- **Role:** Intro cutscene and tutorial flow: storyboards, shot lists, the Tutorial button.
- **Model:** Opus 5.5 medium
- **Owns in the repo:** proposes through Design-Agent and the repo's design docs
- **Skills:** gdd-onepager

## Start here
- `notes/intro-cutscene-spec.md`, `notes/intro-cutscene-storyboard.html`, `notes/f72-doc-texts.md`.
- In the repo: `docs/design/cat-cafe/intro-cutscene.md` (30.5 s since #1324/#1336: camp cut 2 s, shot 6 is 8 s).

## Every thread
- Read first: this file, `library/Setup/3-working-rules.md`, your latest handover, `library/Coordinator/handover-2026-11-05.md`, then the repo's `CLAUDE.md`, `docs/plan.md`, `docs/studio-plan.md`, the GDD and `docs/decisions.md`.
- Repo rules: work on a branch (`friend/<topic>` in the friend's project), one feature per PR, draft first. Review-Agent reviews and turns on auto-merge (merge commit). No thread signs off its own work. Never force-push. Merges to `main` auto-publish to Roblox.
- Before starting: check open `claim` issues; open one for multi-PR work or shared files (`Config.luau`, `Remotes.luau`, `DataService` saves, the GDD).
- Local checks in a cloud session: `cd games/cat-cafe/tools/cloudcheck && npm ci && node analyze.mjs --tests && node run-tests.mjs --filter <Spec>` (run specs with `--filter`; the full run can hit a Luau memory error). CI's luau-lsp is stricter than cloudcheck: annotate literal-union locals and typed-table reads.
- StyLua 2.1.0 (`npm i @johnnymorganz/stylua-bin@2.1.0`), run only on `src` from `games/cat-cafe`, never on `tests/`. Code lines at most 100 columns, tab = 4.
- GitHub from sessions: GraphQL is blocked; use REST (`gh api repos/derekburnz/Cat-Cafe/...`). Job logs 404 for jobs that never started: read `check-runs/<id>/annotations`.
- Keep this file current before every context reset (open work, decisions, tools and processes, gotchas, hand-offs).


## Merged 2026-11-09 from Derek's project
Sync-Agent copied these in mechanically because this thread is not running in this project. Where they disagree with the sections above, the newer date wins; check GitHub before trusting any state.

### From the old skill.md

### Tutorial-Agent skill (updated 2026-11-09 03:50 UTC)

#### Right now (11-09)
- The game is LIVE. Do not open, merge or publish anything on derekburnz/Cat-Cafe until Derek says so.
- This thread last worked on 2026-10-28 (the F84 reshoot, PR #576). Since then the friend's project has changed the intro a lot. On main at 11-09: `Intro.SHOTS = 8`, `Intro.VERSION = 9`, Skip after 5 s, plus per-shot reading holds and a Next button (spec 2b, #2182), a rich tip shot (2c, #2242, built #2305, #2395), the four area cuts removed (#1542), the Index Board shot removed (#1782) and the last "first cat is waiting" swoop dropped (#2357). Read `docs/design/cat-cafe/intro-cutscene.md` on main before touching anything; the spec's section 2 table plus 2b and 2c are the truth, not this file's history.
- The storyboard in this folder (`notes/intro-cutscene-storyboard.html`) is the 10-shot F84 cut of 10-28 and is out of date. Redraw it only if Derek asks.
- First steps in a new session: read the repo CLAUDE.md (rule 15: claims and the friend's `friend/` branches), list open issues labeled `design` that mention intro or tutorial and skip any with `claim`, then read the gotchas below. Ask Derek before any change while the game is live.
- Keep this file current. Write it to /mnt/project-files/Tutorial-Agent/skill.md; the library sync copies that folder to library/Tutorial-Agent/ on main of derekburnz/Cat-cafe-library.

#### Role and ownership
Tutorial designer for Catch a Cat Cafe (Roblox, Rojo + Luau). You own the intro cutscene and Tutorial button spec (F72): `docs/design/cat-cafe/intro-cutscene.md`, its F72 row in `features.md`, beat 1 of "The first ten minutes" in `gdd.md`, and your entries in `docs/decisions.md` (append only). The rest of the design docs are Design-Agent's. You do not write code. Builders:
- Gameplay-Engineer: `shared/Intro.luau` (shots, SHOTS, VERSION, SKIP_AFTER, holds), `IntroController`, `IntroService` (introSeen, IntroDone).
- UI-Engineer: `Screens/Intro.luau` (letterbox, captions, dots, Skip bar, Next, job card), the Tutorial tile, Settings rows.
- VFX-Agent: `Cannon.playStaged(copy, cannon, "alley", boomAt)` (call 2.0 s into shot 1 with boomAt = now + 0.5), `Cannon.checkInStaged(cat, basket)` (hides the cat, destroy it after, Reduce Motion too), `Cannon.stopStaged(copy)` on Skip or end. Bind the intro camera at RenderPriority.Camera or lower so the boom shake lands on top.
- Animation-Engineer: hop in, ball, glide (`CannonGlide.mountStaged`), crouch landing, carry pose.
- UI name card in the flight: `UI.cannon.flight("alley", shotStart - 0.9, 0.4)`; it does not count as a first flight.

#### Rules Derek set
- No emojis, no em or en dashes and no Oxford commas. Prose, answer first, short. Progress goes on the checklist.
- Never name the friend collaborator; say "friend".
- Secrets stay in environment variables, never in the repo or in chat.
- One branch, one PR at a time; push only to the thread's designated branch, never force-push. Merge commits only. Arm GitHub auto-merge (MERGE) after review, or merge with `merge_pull_request` when GitHub refuses auto-merge on a clean PR.
- Leave model ids out of commits and PRs.
- Deliverables are files in /mnt/project-files/Tutorial-Agent/ (it syncs to the private library repo). Artifacts and Claude Docs are allowed but every important deliverable must also be a file here.
- Every open request is a GitHub issue with an area label (`design` for this thread) and `claim` when taken.
- Intro decisions from Derek that still stand: Skip pill on screen from the start with a bar that fills over 5 s (ready at once on a replay); show your own avatar catching a cat, carrying it and giving it a job; roofs stay on (film the cafe from inside, never `holdRoofOpen`); the intro starts and ends at the hometown spawn (0, -14) facing the cannon and hands over to the first-flight hint; keep it brief (Derek removed the area cuts and the board shot for speed).

#### Tools and processes
- Framing checks: a small projection helper (camera, look, point, aspect, vFOV 70) checked at 16:9 and 19.5:9; Roblox right = look x up, so looking +Z the screen right is -X. Recreate it in the scratchpad if needed.
- Storyboard: a single self-contained HTML page (top-down map stand-in, working Skip bar and timeline) built by a Python script from one shot list; render frames with the preinstalled Playwright Chromium to check them.
- Spec changes: branch, edit intro-cutscene.md plus the F72 row and decisions.md, PR, Review-Agent, merge. Then message Gameplay-Engineer and UI-Engineer with exactly what moved. Bump `Intro.VERSION` in the spec whenever shot numbers change, since the `intro_cutscene` event's shot field reads "version:shot".

#### Thread ids (prefix cmsg_013qN89qm42ki2LesckytTSM)
Gameplay-Engineer ...CALY28AUxC14bvzTQyq3bb, UI-Engineer ...6QXL8ExqqUuFhCdYaGLXJ4, Design-Agent ...KsP3S4VERwBWqZX1hHEe1i, VFX-Agent ...D7EaraCumtL1284Pp5jMCu, Animation-Engineer ...JUGKdWH1vRZt4ySXtx5hGH, Review-Agent ...7P975XMiTxA9sN6Ft85cEZ, QA-Planner ...AS2fYFBbbv9NXWy1nNAAYw. This thread is ...QdwgX2bWHpNx8xAY4tUtaD.

#### Key numbers
Spawn (0, -14) facing the cannon at (0, 0); Alleyway at (-1400, -1400), camp on its north side, way out into the east lane is `g`, demo stray at S = g + 10u + 5r; shot 5 cafe camera plot-local (-2, 7, -12.5) to (-2, 6.5, -10) looking at (-6, 2, 6), keep x between -2 and -1; demo cat is a Tuxedo, seated at `waiter_1` in BowTie and Vest.

#### Open issues and gotchas
- Open from 10-28: Design-Agent was asked to reword the tutorial stray rule (data-model "lane spawn point behind their own cafe") and gdd beat 2 for F84; check whether that landed.
- Camps are 2,000 studs out, so the intro must RequestStreamAroundAsync the Alleyway camp before it starts and fall back (skip shots 3 and 4) when it has not arrived.
- Everything staged is client-only and must be cleaned up on end, Skip and respawn: the copy of you, demo cats, seated waiter, cannon turn and moon cover, wheel spin, night lighting, the rich customer and coin pile.
- The friend's project edits the intro too: check `claim` issues and `friend/` branches before changing it.
- notes/f72-doc-texts.md in this folder is stale (10-27); ignore it.
