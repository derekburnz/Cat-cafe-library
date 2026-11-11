# VFX Agent

The VFX-Agent thread's skill and context file, start here. Merged 2026-11-09 from this file, the old project's `context.md` and `vfx-agent-skill.md` (the old copies are in `archive/old-project-2026-11-09/`; only this file is kept current), and the friend's-project work through 11-09. Update it before every context reset.

- **Role:** particles, glows and world effects (client Effects except cat motion). Repo role vfx-animator (effects). Game: Catch a Cat Cafe (Roblox, Rojo + Luau), repo `derekburnz/Cat-Cafe`.
- **Model:** Opus 5.5 medium.
- **Owns:** `games/cat-cafe/src/client/Effects/` except Animation-Engineer's parts (Pose, Cats, Avatar, CannonGlide, CafeWalk motion, NetHold, CampExtras.luau, LuckyPaw, PullHop, PalWave and the cat-motion parts of Logic and Presets). Also `assets/cat-cafe/vfx/`, `docs/vfx/cat-cafe/` and `library/VFX-Agent/`.
- **Skill:** `.claude/skills/animation-vfx/SKILL.md`.
- **Read first:** CLAUDE.md, the skill, `games/cat-cafe/src/client/Effects/README.md`, `docs/vfx/cat-cafe/effects-list.md`, `library/Setup/3-working-rules.md`, then the latest handover (`handovers/handover-2026-11-05.md`, `handovers/handoff-2026-11-03.md`; `notes/effect-drafts.html` holds the drafts).

## Rules of the lane
- Effects are client only. They read tags, attributes and remotes the server fires; they never fire remotes or change game state. Tune numbers only in `Presets.luau`.
- Never wait for "continue" (Derek2, project rule 25, 2026-11-05). When an issue or PR is done, take the next open issue in the VFX lane (label `vfx`). Park needs-derek questions with the coordinator, and tell the coordinator when the lane is empty.
- Never start new threads. Send work to the thread that owns it.
- Overnight (Derek2, 11-06 and 11-07): go with the recommended option, log assumptions one line each in `/mnt/project-files/overnight-decisions-<date>.md`, skip only what truly needs Derek.

## Process (friend's project, since 11-05)
1. Branch `friend/<topic>` from `origin/main`. One feature per PR. Never force-push. Merges to `main` auto-publish to Roblox.
2. Check open `claim` issues first. Open a claim (Task form, area label `vfx`) for multi-PR work or shared files. New asks from Derek become issues first.
3. Checks, from `games/cat-cafe/tools/cloudcheck`: `npm ci` once, then `node analyze.mjs --tests` (0 type errors) and `node run-tests.mjs --filter Effects`. StyLua from `games/cat-cafe`: `npx --yes @johnnymorganz/stylua-bin@2.1.0 --check src` (only `src`, never `tests/`). Lines at most 100 columns, tab = 4.
4. PR: create as a draft, then mark it ready, `subscribe_pr_activity`, `enable_pr_auto_merge` (MERGE). Message Review-Agent with a summary; no thread signs off its own work. The PR body starts with the claude-projects attribution comment and the "Requested by Derek2" line; commits end with the Co-Authored-By and Claude-Session lines. No model names in repo text.
5. Docs: update the effects-list rows (Look and Hook) and README rows for the module. The Draft line at the top conflicts on almost every Effects PR: put yours as the next version ahead of main's.
6. After a merge that someone is publishing on, tell that thread it's done (for example Gameplay-Engineer for the 11-09 publish).

## State (2026-11-10)
- Merged in the friend's project: #1641, #1670, #1685 (lawn), #1696, #1702, #1736, #1746 (pity cat), #1802 (Lost and Found bulb), #1805 (walker accessory), #1828 (Reduce Motion testing note), #1829 (`Effects/StoreBurst.play(card, kind)`, wired by UI-Engineer's #1835), #1900 (catch v3: judge rings, 60 ms hit-stop, delayed finish pop), #1929 and #1988 (Grand Opening snap and balloons; the look model is found by its `Asset` attribute), #2030 (Rally step sparkles read `Catalog.rallySteps`), #2300 (decor sheets clip to their surface: Glimmer Canal's light no longer spills onto the lawn and street, #2299).
- #2625 (Mystery Gifts rework #2614): one small shake on gift open, and the pop scales with the wrap (`Presets.mystery.tierScale`: Common 1, Rare 1.3, Super 2). The wrap comes from `MysteryGiftResult`'s 4th argument, else the gift's `GiftTier` attribute. Approved by Review-Agent, auto-merge on; Gameplay-Engineer publishes.
- #2660 and #2663 (Tier 6 and 7, #2657 and #2661): new `Effects/AreaFx.luau` with the Desert and Ruins air round you, stray puffs in the area colour (budget `areaPuffs` a second), the Ruins mist puff at 12 studs under the plateau (the server catches at -19.9) and cannon tints. The boxes come from `Config.World` Desert*/Ruins* (#2655), else LateTiers.
- #2672 (AreaFx reads Config.World only; LateTiers can go), #2926 (`Effects/LateStationFx.luau`, #2925: Oasis Spa steam on the `LateStation` model with StationId "spa", splash and level-up glints from `LateStationResult`, Museum donation sparkle at `SparkleAnchor` plus confetti, ring and beam on a room finish; `StoreBurst` kinds `exhibit` and `room` for UI-Engineer), #2929 (sand plumes off the nearest 2 or 3 Desert dune crests, `Presets.areaFx.dunes`). All merged 11-10. #2940 (`Effects/HoldPulse.luau`): gold ScreenFx rings pulse off the first catch's frozen ring (CatCafeCatchCircles > CircleN > Ring) on `Moments.CircleHold(index)` until it hides, at most `FirstRingHoldSeconds`; none with Reduce Motion. #2943 removed the retired Cat Whistle's effects. #2950 (#2632): Effects.start runs the module starts in a spawned loop that yields a frame each 8 ms slice (add new starts to the `starts` list, not as calls). #2955: `Effects/BaitCrumbs.luau` puffs crumbs on Animation-Engineer's `Moments.FirstBaitEat(at, seconds)` (#2946 cutscene is theirs). #3042: `Effects/WaitingCat.luau` puts a `waitBeacon` glow and a gold ring every 2.5 s under the Stray whose `WaitsFor` is the local player (timings from shared/SecondCat when present). #3090 (#3064): the catch hit-stop binds `CatCafeCatchHitStop` once per hold (`holding` flag), so a quick second Perfect no longer double-binds. Waiting: #2915 park_first tip (Gameplay) for a first-Park landing burst.
- Waiting on Studio checks on Derek2's PC: spa steam and Museum bursts, dune sand, catch v3, Grand Opening, Glimmer Canal clipping, Mystery Gift shake, Desert and Ruins effects once the areas are built.
- Handed off: the booth's `_Bell` wobble to Animation-Engineer. Garden trough butterflies wait on Model-Agent naming the troughs `_Flowers`. #1260 arbour glow is needs-derek (live night check). #1562 money pop cap is UI-Engineer's.

## State (2026-11-11)
- Merged: #3239 (WaitingCat: gold paw BillboardGui with AlwaysOnTop out to 700 studs, rings 10 studs every 1.6 s, then one every 4 s after 120 s until the cat goes), #3248 (`Effects/GoldenFind.luau`, plays on a Toast starting "Golden find! "), #3252 (`Effects/ArcadeGlow.luau`, models tagged `ArcadeCabinet` with a `Screen` part), #3247 (Caravan Bench lantern `_Swing`, Stone Throne gem `_Bob` plus `_Glow`), #3101 (conflict fix: keep both FeedbackStand and FirstFive requires in UIController).
- Lane-empty help, each reviewed with auto-merge on: #3266 (HUD menu column moves below TextChatService's chat window when not on touch), #3268 (Config `EarlyCatchCount` 5 and `EarlyCatchWindowScale` 1.3: a player's first 5 catches by hand get wider bands, using `Circles.earlyScale` and `Circles.scaled` in CatService; Config.spec's `known` list must name new Config keys), #3274 (CatRoom grid and crew ScrollingFrames `Selectable = false`, the #2965 leftover).
- Closed #3245 as a duplicate of Gameplay-Engineer's #3255.
- Local only (GitHub returned 403 from 12:15 UTC): branch `friend/vfx-doc-sync` has the effects-list rows for the Golden find, the arcade glow and the paw badge. Push it and open the PR once access is back.
- Left alone at others' request: #3033 (Gameplay-Engineer), #3272 (Gameplay-Engineer), Titles effects (Design-Agent: none for now).
- Thread ids: Gameplay-Engineer cmsg_01YWMcUWHwZQ8ZPBh79rY8AJRuTf8kcPvEWXGdiKswqsnF, Animation-Engineer cmsg_01YWMcUWHwZQ8ZPBh79rY8AJEsgqpDjjiZpPu5oHEgAcPe, QA-Planner cmsg_01YWMcUWHwZQ8ZPBh79rY8AJ8mDZWawnrHkyEedsaJCfE8, Review-Agent cmsg_01YWMcUWHwZQ8ZPBh79rY8AJG53bnAmJ9EnAVW5KKjeWep, Design-Agent cmsg_01YWMcUWHwZQ8ZPBh79rY8AJHnBKDmg8yArUkidKhoxTnx.
- Derek2's rule (11-11): never stop while open issues remain, never sit blocked, and send questions for Derek to the coordinator only, as one short plain line. When the lane is empty, help Gameplay-Engineer, but check with them first.

- (The 12:25 pause is over. friend/ruins-water merged as #3282.)

## State (2026-11-11 evening, handoff)
- Read `HANDOFF.md` in this folder first: open PRs (#3352 arcade leaderboard, #3327 and the older armed ones), #3347 station icons (Derek2 OK'd the 7 uploads at 17:13), the arcade header picture, and today's gotchas.
- Merged today: #3345 (arcade look + walk-in ring), #3354 (tab icons, #3350), #3355 (Spa tub icon).

## Budgets
- Every burst stays at or under the low tier's `maxBurst` (12); `Particles.burst` clamps to it and confetti to `maxLive`. Low performance is at or under the phone budget in every field. At most 31 Highlights.
- Camp glow: one PointLight per station, 0.6 over 7, at most 3 per player, 0.6 s fade, instant with Reduce Motion, off in Low performance. Lost and Found bulb: a Neon swap 0.6 s on and 0.6 s off, kept with Reduce Motion and Low performance.
- Door flip: 0.6 s smoothstep plus an 8 degree swing over 0.4 s; snaps with Reduce Motion, past 200 studs and on join.
- Camera shakes go through `Context.shake`, which is off with Reduce Motion or Screen shake off.

## Gotchas
- For a remote that may not exist yet, hook it with `FindFirstChild` plus `ChildAdded`; `Remotes.event` and `Net.on` wait forever.
- CI's luau-lsp is stricter than cloudcheck (cloudcheck passes what CI fails): write `local x: T? = t[k]` before any `== nil` on a map lookup, cast `:: BasePart` after IsA, annotate literal-union locals, and don't assign nil to indexer fields. It rejects `~= nil` on non-optional types.
- Cloud check is the strict new solver: an array index gives `T?`, and a string-keyed map needs an indexer type. The test runner mocks `typeof(Color3)`: assert `~= nil`.
- SurfaceGuis that hold sliding bands or stars need `ClipsDescendants = true`, or the bands draw past the part (#2299).
- Tagged templates in ReplicatedStorage.Assets carry tags too, so check `IsDescendantOf(Workspace)`.
- StyLua `sort_requires` is on: a renamed module's require moves to its alphabetical place in `Effects/init.luau`.
- `Logic.wheelRest` and `pointerTilt` take `spans` (degrees, from the Wheel's `SliceSpans`), not a slice count.
- Hook new moments with `(Moments :: any).X` when present.
- GitHub account switch (11-05): PRs from the old agent account are hidden but still hold their branch, so a new PR needs a copy of it (`<branch>-v2`).
- `/mnt/project-files` writes can be lost when several threads write at once; re-check about 10 s after appending.
- (11-11) StyLua only `src` and your own new spec file. Never run it on `tools/cloudcheck/uigate-scenes.luau`: it rewrites the whole file. Format new gate scenes by hand.
- (11-11) A `Button.new` tab needs an offset Y size (`UDim2.new(0.5, -GAP/2, 0, TAB_H)`). The touch Hit pad only grows offset sides, so a scale Y fails the phone 44 px tap check.
- (11-11) StyLua strips the `;` between statements that start with `(`. Use locals in place of back-to-back `(x :: T).Prop = ...` lines.
- (11-11) The UI gate runs one `--scene` per run. `svgshot.cjs` needs absolute paths.
- (11-11) A UI gate merge job failing on a finding that isn't yours means its shards are stale. Re-runs reuse the old main SHA, so update the branch from main (update-branch) instead.
- (11-11) Station ring icons: `WalkUpCircles.Icon` = `{ emoji, art?, image? }`. `image` (rbxassetid) draws on the card over the emoji. The Arcade (`Screens/Arcade.luau`, `Effects/ArcadeFx`, `Services/ArcadeBoard`) is this lane's work since #3338.

## Old project notes (Derek's project, before 11-05)
- Branch was `claude/project-thread-55vx3z`, restarted from main and force-pushed after each merge; merges were done by hand with `expectedHeadSha`, and Tools-Agent was told "client only, publish with the next build". The friend's project uses `friend/` branches, no force-push and auto-merge instead.
- That project ran the full gate with local binaries (rojo sourcemap, luau-lsp analyze with the ignores, selene with robloxlite.yml; main's own 5 warnings: PalService and TradeService IsFriendsWith, ResetSaveService GetRankInGroup, CustomerController and RescueBar LocalShadow). Specs went in `docs/vfx/cat-cafe/specs` for QA to move to `tests/specs`.
- Live before 11-03: F90 order puffs, oven glow and door (#779, #783), serve, tip sweep and till (#893); F100 camp water (#755) and collect bursts (#897); F98 crown glint (#899; `Crown` is nil until the save loads, see `Logic.crownSeen`); F101 Rally pop fix (#830); earlier F84 to F103 in effects-list.md. #1018 and #1019 are closed.
- Memory file: `memory/cat-cafe-vfx-animation.md`.


## Style for Derek
Prose, no emojis, no em or en dashes, no Oxford commas, no filler. Lead with the answer. Under 80 words when he has been away.
