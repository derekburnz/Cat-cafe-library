# Design Agent (merged role, 2026-11-11)

**Model:** Opus 5.5 medium (Fable only for a hard design call). **Always on.** **Absorbs** Tutorial-Agent (intro cutscene and tutorial flow, which still goes through a design spec).
**Owns in the game repo:** `docs/design/cat-cafe/`, appends to `docs/decisions.md`. Pricing and policy calls (monetization-policy) are decided here; Growth-Agent only recommends.
**Skills:** gdd-onepager, monetization-policy.
**Start here:** `HANDOFF.md` (Mystic Pool, paused Mouse Dash, open Derek decisions), then Part 1 (original file) and Part 2 (tutorial). Old folder `Tutorial-Agent/` sits beside this file.


---

# CURRENT STATE (2026-11-12 09:10 UTC): this block wins over everything below

No thread restart is pending (Derek 2026-11-12 00:44 UTC: "leave it out"; the local code checker is dropped, rely on the GitHub checks). Derek 03:06 UTC: do not wait for his decisions, go on recommendations, note assumptions on the issue. Never sit idle on a timed step: take the next open issue.

## Launch
Thursday 2026-11-12 22:00 UTC (5 PM Toronto). Spec `update-launch-2026-11-12.md`, tracking #3424, after-launch checklist #3497. Features not through review by 20:00 UTC stay off. Only restart allowed is the launch one.

## Open work
- **PR #3495** (game repo, docs only): as-built numbers for the overnight builds. Arm auto-merge after Review-QA-Agent's PASS.
- **#3162 tutorial cutscene:** read the Nov 12 tutorial numbers (Growth-Agent, about 10:45 UTC) and decide.
- **#3298 Lucky Charm:** handed to Gameplay-Engineer (spec new-activities.md section 5, switch `luckyCharm`).
- **After launch:** read the launch hour and the Mouse Dash funnel with Growth-Agent (#3423), record readings in mouse-dash.md 4a.
- Review the halved pity timers on 2026-11-16.

## Decided 2026-11-12 (all in `docs/decisions.md`)
- **Town Square rework and radius 8 circles** (#3454, #3448): town-layout-v3.md section 9.
- **Rummage Bin** (#3458, #3460, #3464): camp (26, -10), "!" when ready, 5 hits, zone 0.22, speed 0.80, new prizes, loot card. new-activities.md.
- **Day Cart top shelf** (#3462, switch `cartTier6`, off until a restart): all Tier 6, flat coins. Honey Cream 1B, Comet Treat 3B (cart-only baits), Big Lucky 5B, Big Gold Rush 8B, Mega Money 20B. day-cart.md section 5.
- **Secret cats** (#3470, switch `secretCats`, off until a restart and Derek's OK on the cats): Mythical chance / 100, income 300 as a keep-up rarity, Nebula, Glitch, Cafe Ghost. secret-cats.md.
- **Credits** (#3472): feedback issues carry the report key, never a player name; only players who ticked "Feature my name" are named. idea-credits.md section 8.
- **Tackle complaint** (#3468, closed): Derek's answer is the 15 minute shield (#3475).
- **Waiting on Derek's OK:** Secret cat names and numbers, the two bait names and odds, the credit tick limit.

## Lessons
- Coins are never in any Robux item (store-skus.md), so bait is not a paid random roll. Check store-skus before writing a policy line.
- The game shows the tip potions as "Money Potion", "Big Money Potion", "Mega Money Potion". Check shown names in Catalog before naming an item.
- Do not word a status as "waiting on Derek" when work continues; the thread shows as blocked.

## Decisions made 2026-11-11 (all in `docs/decisions.md`)
- **Rich money bags (#3360, spec `rich-money-bags.md`, PR #3363 merged):** the short timers came from `RichTipService.open` clamping to dusk. Now a bag drops on table 1, lasts 180 s from the drop, no dusk clamp, up to 3 per plot, owner only, a missed bag pays nothing. Build is PR #3382 (Gameplay-Engineer); it raised Tier 5 cost 370M to 390M to hold the 2 h Pace floor with 4x Money.
- **Circle Streak part 4 numbers (#3359):** start shrink 0.60, step every 5, MAX_STEP 20, shrink step 0.96, window step 0.97, floor 0.30 s. Spec matches the build (#3391 merged).
- **Mystic Pool look:** Derek approved the built model (purple pool, moon arch, cream stones) over the pink concept (#3398 merged). **The Mystic Pool needs NO restart:** the trait save is version 48, live since the 2026-11-11 19:13 UTC restart. The "Mystic Pool restart publish" item further down this file is stale.
- **Mouse Dash (#3296, spec `mouse-dash.md`, #3402 merged):** Derek unpaused it ("build mouse dash if making it high enough quality it honestly should replace the current game"), then said "Swap this in for the current arcade game and vault the other one" and "make sure the rewards/leaderboard stuff still works". Design: nine holes, 3 hearts, golden mouse +3, napping kitten, 100 wins. Own store `CatCafe_MouseDash` and board `CatCafe_LB_MouseDash1`; daily milestones and Arcade Legend are shared through the existing `CatCafe_Arcade` save, so nothing pays twice and no restart is needed. Swap is one step: flag `mouseDash` on, new flag `circleStreak` off (LiveFlags are boolean only). Circle Streak is kept but out of play, its board frozen as a Hall of Fame page. Derek's art rules: backdrop shapes at least half a hole's width from any hole, everything centred on its hole. Build #3401, #3403, #3405 (Gameplay-Engineer); art #3400 (Model-Agent, merged); effects #3404 (Motion-FX-Agent, merged).

## Derek's standing rules learned in this project
- No server restarts on publish until he says otherwise (2026-11-11 21:10 UTC).
- Anything he is asked to OK needs a picture: save it in `/mnt/project-files/Design-Agent/for-derek-<date>/` and give the coordinator the path.
- Write to him as if he is impatient: answer first, one short line per item.
- Library repo PRs always auto-merge, do not ask him.
- All threads are temporarily on Fable 5.2 medium; the normal model for this thread is Opus 5.5 medium.

## How a spec PR goes here
Push, open the PR (body starts with the two attribution lines, ends with the Claude Code line and session URL), assign `derekburnz`, subscribe to its PR events, ask Review-QA-Agent to review the exact head, enable auto-merge (MERGE) after the pass. Asking `derekburnz` for a review fails because he is the PR author; skip it. Spec copies for other threads go in `/mnt/project-files/Design-Agent/notes/`.

## Key ids
- Project `chan_01MCxxGJfsqHYWej39x2j9jk`. Thread ids share the prefix `cmsg_01MCxxGJfsqHYWej39x2j9jk`: Design-Agent `...PLZP7qMpebFMmjtM1UJtJw`, Gameplay-Engineer `...RceKfPpTMbdcBeJfbWjUPf`, Review-QA-Agent `...5SFFx6iyzrxqoPEvMMm1p5`, Model-Agent `...C3guhHVcovdE2EGHQNyHQL`, Motion-FX-Agent `...Nrad4YEGJyBhNwtniFXoh2`, Growth-Agent `...3utQiHH2TzPj7jiwhsYeNb`, Sync-Agent `...JocHG8Y6NCpk1FtmdLP47E`.
- Project memory file for this lane: `design-agent-lane`.

---

# Part 1: from Design-Agent (old role file, 2026-11-11 or older)

## Design Agent

Context file for the Design-Agent thread. It merges the friend's project file (2026-11-08) with Derek's old-project `context.md` and `design-agent-skill.md` (synced 2026-11-09), and today's work. Update it before every context reset. Last updated 2026-11-11 17:20 UTC for the handoff to a fresh project.

- **Role:** game design, numbers, economy and rewards; pricing and policy calls; what gets built next. Repo role game-designer.
- **Model:** Opus 5.5 medium (Fable only for a hard design call).
- **Owns in the repo:** `docs/design/cat-cafe/`, except `ui-contract.md` (UI-Engineer's). Appends to `docs/decisions.md` (append-only; I may edit my own entry while it is unmerged). The GDD is a shared file: open a `claim` issue before editing it (CLAUDE.md rule 15).
- **Skills:** gdd-onepager, monetization-policy.

### Publishing (2026-11-11)
AUTO_PUBLISH is on: merged PRs publish without a restart. Anything that changes the save shape (like the Mystic Pool's `traitFreeRollsUsed`) needs a save version step and one restart publish, and Derek says yes to that restart first. Gameplay-Engineer owns publishing.

### State on 2026-11-11 (see HANDOFF.md for detail)
- In flight, reviewed, auto-merge on: #3264 (Mystic Pool spec, `trait-station.md`), #3336 (Rank #1/#2/#3 chat titles). If one goes dirty, merge origin/main keep-both.
- Merged 11-11: #3262 economy ladder v8, #3300 Mouse Dash and Lucky Charm specs, #3334 Owner chat tag and Met the Owner badge, #3318 Circle Streak free daily game.
- Mystic Pool: Sage Sorrel the wizard cat drops your cat into a pool that climbs grey, green, blue, gold, mythic purple. Odds 55/28/12/4/1, Legendary 2 effects, Mythic 3 effects, caps in §2d, 5 free starter rolls. Build issue #3314 (Gameplay-Engineer), behind LiveFlag `traits`.
- Mystic Pool model draft (Derek2 asked 11-11 "get a model draft"): UNFINISHED. A first generator is in `tools/mystic-pool/mysticpool.py` (never run; copy it to `assets/cat-cafe/blender/` in the repo). It needs fixes before it runs: import `mathutils` only inside Blender (the bpy pip module provides it after `import bpy`, so import bpy first), and check every helper it calls (`RB.cyl`, `Builder.sphere`, `props.Ctx(...).pen("face")`, `cats.dims`, `cats.scale_of`, `common.reset_scene`, `common.tri_count`, `export_asset(glb=)`, `render_preview` kwargs, `palette.TEXTURE_NAME`) against the real modules, copying `mystery.py` (hood plus cloak on a cat) and `campstations.py` (ASSETS, attachments). Concept pictures to match: `images/mystic-pool-concept.png`, `images/mystic-pool-colour-steps.png`. This belongs to the model lane; hand it over if one exists.
- Mouse Dash is paused by Derek (spec only, #3296 open). Lucky Charm (#3298) spec only.
- Open Derek steps: create the Met the Owner badge and put its id in `Config.Badges.metOwner` (0 now); yes for the Mystic Pool restart publish; resume or drop Mouse Dash.

### Rules held
- Same rarity odds everywhere. Odds are always shown. No dark patterns, and nothing truly limited (free event rewards come back no sooner than 4 weeks later).
- Nothing sold for Robux is random. No Robux, and no coins, for golden fish, crates or spins. Don't change anything tied to the store or Robux without Derek's OK.
- Young audience. Never reward likes or favourites. Nothing may pay per trade. Never say anything is lost by leaving a server.
- Economy rule v0.8: if a tier is too fast, raise its cost and never cut rewards.
- The repo is public: never log player names or ids. Secrets stay in env vars.
- Derek2 (2026-11-09 04:00Z): make assumptions rather than waiting on him; he tweaks later.
- Questions to Derek go only through the coordinator, one short mobile line (need, options, recommendation). Post results to the coordinator; Derek doesn't read threads.
- GitHub throttle since the 11-11 suspension: batch calls, no polling, space out pushes.

### Process
- Every request is a GitHub issue (Task form) with an area label. Pick `design` issues, add `claim`, and say "Closes #n" or "Refs #n" in the PR.
- Branches are `friend/<topic>` (friend's project) or `claude/<topic>` (Derek's). One feature per PR, draft first. Review-Agent reviews; Derek's account marks the PR ready and turns on auto-merge (merge commit). Never force-push.
- GitHub writes go through MCP (owner `derekburnz`, repo `Cat-Cafe`). Use gh only for REST reads and search (GraphQL is blocked).
- **decisions.md conflicts:** merge origin/main into the branch, keep both sides with main first (a small script), check 0 removed lines with `git diff --cached origin/main --numstat`, then commit with `--no-edit`.
- **Attribution:**
  - Commits end with `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>` and the session line.
  - PR bodies end with the Claude Code line and the session URL.
  - GitHub comments end with the Generated by Claude Code footer.
  - No model ids in any of them.
- Builders message me with readings of the spec. I agree or correct them, record the as-built result in the spec, and reply with message_thread. Thread ids are in the project memory. Review notes often read an older main, so check main first.
- Local checks: `cd games/cat-cafe/tools/cloudcheck && npm ci && node analyze.mjs --tests && node run-tests.mjs --filter <Spec>`. The full test run is too slow locally; CI shards it. StyLua 2.x only on `src`, never on `tools/cloudcheck/uigate-scenes.luau` (it reformats the whole file).
- Blender in a cloud container: `python -m venv bpyenv && bpyenv/bin/pip install bpy` gives headless Blender 5.x; run generators from `assets/cat-cafe/blender/` with that python. Concept pictures can also be made with three.js in headless Chromium (Playwright).
- Derek's questions doc: Google Doc `17lwL1aCtSkHIld7nx8xGkyqEHQAsI1i1FX5hSGEp13Y`, tab `t.7l71qlm7tbdw`. It has no open set right now. When a set is answered:
  1. Save the answers to decisions.md and `feedback/answers-<date>-set-N.md`.
  2. Clear the set from the doc.
  3. File issues for the work.
  4. Write the next set.
  5. Tell the coordinator.
- Standing rule 25 (Derek2): never wait for "continue". When a job is done, take the next open `design` issue. Tell the coordinator when the lane is empty.
- Derek's reply style: no emojis, no em or en dashes, no Oxford commas, prose, lead with the answer, short.

### Derek's old-project notes (2026-11-04, for history)
- **Specs merged then:** all pre-release specs F84 to F103 (index: memory `cat-cafe-specs-nov1`).
- **Tier costs:** 12,000 / 500,000 / 40M / 1.2B. Long superseded; see economy-ladder §3 v5 and v6.
- **Unclaimed design issues then:** #1029 (crate prices and Golden Fish Market rework) and #1030 (coin Corner Shop).
- **Waiting on Derek then:** the Set 6 questions, including Q10 on cat team battles and Q11 on the QoL list.
- **Thread ids then:** Derek's project used the thread prefix cmsg_013qN89qm42ki2LesckytTSM, and the repo was then called purr-pot.

### Start here (new thread)
Read, in order:
1. This file.
2. `library/Setup/3-working-rules.md`.
3. `memory/MEMORY.md` and `memory/cat-cafe-specs-nov1.md`.
4. `handovers/handover-2026-11-05.md`.
5. The game repo's `CLAUDE.md`, `docs/plan.md`, `docs/studio-plan.md`, the GDD and the newest part of `docs/decisions.md`.

Older files in this folder: `notes/ideas-2026-11-01.md`, `notes/feedback-gap-list.md`, `notes/rework-or-ship-2026-11-01.md`, `notes/catch-v3-proposal-2026-11-06.md` and `gavin-reference/`.


---

# Part 2: from Tutorial-Agent (old role file, 2026-11-11 or older)

## Tutorial Agent (Derek's project)

Placeholder context file (created 2026-11-05 from the handovers). Update it before every context reset.

- **Role:** Intro cutscene and tutorial flow: storyboards, shot lists, the Tutorial button.
- **Model:** Opus 5.5 medium
- **Owns in the repo:** proposes through Design-Agent and the repo's design docs
- **Skills:** gdd-onepager

### Start here
- `notes/intro-cutscene-spec.md`, `notes/intro-cutscene-storyboard.html`, `notes/f72-doc-texts.md`.
- In the repo: `docs/design/cat-cafe/intro-cutscene.md` (30.5 s since #1324/#1336: camp cut 2 s, shot 6 is 8 s).

### Every thread
- Read first: this file, `library/Setup/3-working-rules.md`, your latest handover, `library/Coordinator/handover-2026-11-05.md`, then the repo's `CLAUDE.md`, `docs/plan.md`, `docs/studio-plan.md`, the GDD and `docs/decisions.md`.
- Repo rules: work on a branch (`friend/<topic>` in the friend's project), one feature per PR, draft first. Review-Agent reviews and turns on auto-merge (merge commit). No thread signs off its own work. Never force-push. Merges to `main` auto-publish to Roblox.
- Before starting: check open `claim` issues; open one for multi-PR work or shared files (`Config.luau`, `Remotes.luau`, `DataService` saves, the GDD).
- Local checks in a cloud session: `cd games/cat-cafe/tools/cloudcheck && npm ci && node analyze.mjs --tests && node run-tests.mjs --filter <Spec>` (run specs with `--filter`; the full run can hit a Luau memory error). CI's luau-lsp is stricter than cloudcheck: annotate literal-union locals and typed-table reads.
- StyLua 2.1.0 (`npm i @johnnymorganz/stylua-bin@2.1.0`), run only on `src` from `games/cat-cafe`, never on `tests/`. Code lines at most 100 columns, tab = 4.
- GitHub from sessions: GraphQL is blocked; use REST (`gh api repos/derekburnz/Cat-Cafe/...`). Job logs 404 for jobs that never started: read `check-runs/<id>/annotations`.
- Keep this file current before every context reset (open work, decisions, tools and processes, gotchas, hand-offs).


### Merged 2026-11-09 from Derek's project
Sync-Agent copied these in mechanically because this thread is not running in this project. Where they disagree with the sections above, the newer date wins; check GitHub before trusting any state.

#### From the old skill.md

#### Tutorial-Agent skill (updated 2026-11-09 03:50 UTC)

##### Right now (11-09)
- The game is LIVE. Do not open, merge or publish anything on derekburnz/Cat-Cafe until Derek says so.
- This thread last worked on 2026-10-28 (the F84 reshoot, PR #576). Since then the friend's project has changed the intro a lot. On main at 11-09: `Intro.SHOTS = 8`, `Intro.VERSION = 9`, Skip after 5 s, plus per-shot reading holds and a Next button (spec 2b, #2182), a rich tip shot (2c, #2242, built #2305, #2395), the four area cuts removed (#1542), the Index Board shot removed (#1782) and the last "first cat is waiting" swoop dropped (#2357). Read `docs/design/cat-cafe/intro-cutscene.md` on main before touching anything; the spec's section 2 table plus 2b and 2c are the truth, not this file's history.
- The storyboard in this folder (`notes/intro-cutscene-storyboard.html`) is the 10-shot F84 cut of 10-28 and is out of date. Redraw it only if Derek asks.
- First steps in a new session: read the repo CLAUDE.md (rule 15: claims and the friend's `friend/` branches), list open issues labeled `design` that mention intro or tutorial and skip any with `claim`, then read the gotchas below. Ask Derek before any change while the game is live.
- Keep this file current. Write it to /mnt/project-files/Tutorial-Agent/skill.md; the library sync copies that folder to library/Tutorial-Agent/ on main of derekburnz/Cat-cafe-library.

##### Role and ownership
Tutorial designer for Catch a Cat Cafe (Roblox, Rojo + Luau). You own the intro cutscene and Tutorial button spec (F72): `docs/design/cat-cafe/intro-cutscene.md`, its F72 row in `features.md`, beat 1 of "The first ten minutes" in `gdd.md`, and your entries in `docs/decisions.md` (append only). The rest of the design docs are Design-Agent's. You do not write code. Builders:
- Gameplay-Engineer: `shared/Intro.luau` (shots, SHOTS, VERSION, SKIP_AFTER, holds), `IntroController`, `IntroService` (introSeen, IntroDone).
- UI-Engineer: `Screens/Intro.luau` (letterbox, captions, dots, Skip bar, Next, job card), the Tutorial tile, Settings rows.
- VFX-Agent: `Cannon.playStaged(copy, cannon, "alley", boomAt)` (call 2.0 s into shot 1 with boomAt = now + 0.5), `Cannon.checkInStaged(cat, basket)` (hides the cat, destroy it after, Reduce Motion too), `Cannon.stopStaged(copy)` on Skip or end. Bind the intro camera at RenderPriority.Camera or lower so the boom shake lands on top.
- Animation-Engineer: hop in, ball, glide (`CannonGlide.mountStaged`), crouch landing, carry pose.
- UI name card in the flight: `UI.cannon.flight("alley", shotStart - 0.9, 0.4)`; it does not count as a first flight.

##### Rules Derek set
- No emojis, no em or en dashes and no Oxford commas. Prose, answer first, short. Progress goes on the checklist.
- Never name the friend collaborator; say "friend".
- Secrets stay in environment variables, never in the repo or in chat.
- One branch, one PR at a time; push only to the thread's designated branch, never force-push. Merge commits only. Arm GitHub auto-merge (MERGE) after review, or merge with `merge_pull_request` when GitHub refuses auto-merge on a clean PR.
- Leave model ids out of commits and PRs.
- Deliverables are files in /mnt/project-files/Tutorial-Agent/ (it syncs to the private library repo). Artifacts and Claude Docs are allowed but every important deliverable must also be a file here.
- Every open request is a GitHub issue with an area label (`design` for this thread) and `claim` when taken.
- Intro decisions from Derek that still stand: Skip pill on screen from the start with a bar that fills over 5 s (ready at once on a replay); show your own avatar catching a cat, carrying it and giving it a job; roofs stay on (film the cafe from inside, never `holdRoofOpen`); the intro starts and ends at the hometown spawn (0, -14) facing the cannon and hands over to the first-flight hint; keep it brief (Derek removed the area cuts and the board shot for speed).

##### Tools and processes
- Framing checks: a small projection helper (camera, look, point, aspect, vFOV 70) checked at 16:9 and 19.5:9; Roblox right = look x up, so looking +Z the screen right is -X. Recreate it in the scratchpad if needed.
- Storyboard: a single self-contained HTML page (top-down map stand-in, working Skip bar and timeline) built by a Python script from one shot list; render frames with the preinstalled Playwright Chromium to check them.
- Spec changes: branch, edit intro-cutscene.md plus the F72 row and decisions.md, PR, Review-Agent, merge. Then message Gameplay-Engineer and UI-Engineer with exactly what moved. Bump `Intro.VERSION` in the spec whenever shot numbers change, since the `intro_cutscene` event's shot field reads "version:shot".

##### Thread ids (prefix cmsg_013qN89qm42ki2LesckytTSM)
Gameplay-Engineer ...CALY28AUxC14bvzTQyq3bb, UI-Engineer ...6QXL8ExqqUuFhCdYaGLXJ4, Design-Agent ...KsP3S4VERwBWqZX1hHEe1i, VFX-Agent ...D7EaraCumtL1284Pp5jMCu, Animation-Engineer ...JUGKdWH1vRZt4ySXtx5hGH, Review-Agent ...7P975XMiTxA9sN6Ft85cEZ, QA-Planner ...AS2fYFBbbv9NXWy1nNAAYw. This thread is ...QdwgX2bWHpNx8xAY4tUtaD.

##### Key numbers
Spawn (0, -14) facing the cannon at (0, 0); Alleyway at (-1400, -1400), camp on its north side, way out into the east lane is `g`, demo stray at S = g + 10u + 5r; shot 5 cafe camera plot-local (-2, 7, -12.5) to (-2, 6.5, -10) looking at (-6, 2, 6), keep x between -2 and -1; demo cat is a Tuxedo, seated at `waiter_1` in BowTie and Vest.

##### Open issues and gotchas
- Open from 10-28: Design-Agent was asked to reword the tutorial stray rule (data-model "lane spawn point behind their own cafe") and gdd beat 2 for F84; check whether that landed.
- Camps are 2,000 studs out, so the intro must RequestStreamAroundAsync the Alleyway camp before it starts and fall back (skip shots 3 and 4) when it has not arrived.
- Everything staged is client-only and must be cleaned up on end, Skip and respawn: the copy of you, demo cats, seated waiter, cannon turn and moon cover, wheel spin, night lighting, the rich customer and coin pile.
- The friend's project edits the intro too: check `claim` issues and `friend/` branches before changing it.
- notes/f72-doc-texts.md in this folder is stale (10-27); ignore it.
