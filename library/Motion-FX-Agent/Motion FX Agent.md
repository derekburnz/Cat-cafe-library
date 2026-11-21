# Motion FX Agent (merged role, 2026-11-11; current state 2026-11-17)

## HANDOFF 2026-11-21 00:45 UTC (project wrap up; read this first, it wins over everything below)
- Nothing in flight. No open Motion-FX PRs, no open animation issues, no scheduled tasks owned by this thread. Picnic Party #5572 is closed and picnicParty is on (16:59 UTC Nov 20).
- Last work, all merged and live: #5612 Picnic sign AlwaysOnTop (MaxDistance 220, lift 4.5, swells 15% per wobble, wobble every 2.5 s, lid to 20 degrees); #5613 treat models hidden until their flight, no "Next picnic 0 s" (Sync rechecked both, pass); #5636 cat names above the rarity gem and NEW pill, switch catNamesTop ON 21:46 UTC Nov 20 (wins over catNamesLow; off is the rollback). Sync was asked for a phone and PC look of catNamesTop (issue #5633, closed); no result came back before the wrap up.
- Effects files touched Nov 20: Effects/PicnicParty.luau, PicnicLogic.luau, CatNames.luau, StationUnlockCut.luau, CompanionUnlockCut.luau, TradeUnlock.luau, FirstBaitCut.luau, Presets (picnicParty, stationCut.quick, tradeUnlock.quick, firstBaitCut late fields), shared/PicnicSeats.luau. Specs: EffectsPicnicParty, EffectsCatNamesTop, EffectsCutsQuick, EffectsFirstBaitLate.
- Working tips: the main checkout can carry stale uncommitted edits from other roles, so build in a worktree off origin/main. Check gate in the cloud: tools/cloudcheck `node run-tests.mjs --filter X` and `node analyze.mjs --tests` (symlink node_modules, remove before commit), luau-lsp analyze with the rojo sourcemap, stylua 2.1.0 on src only (tests/specs already differ from stylua on main). The test shim has no CFrame, so keep pure maths in Logic modules. Publish runs by itself after the check on main; switch on with flags.yml set only once the latest flags run is completed, and confirm "K = true (ON in every server)" in the job log.


## State 2026-11-20 17:20 UTC (Sync-Agent library backup; read this first, it wins over older sections)
- Current memory word for word: library `memory/project-memory.md` (index) and `memory/files-2026-11-20/` (every topic file). Project instructions unchanged since Nov 19: `memory/project-instructions.md`.
- Thread ids in this project (the older ids further down are dead): GE cmsg_01WMctLtVBdq3PtmMq1eAcCu3UTFzLJoCyG2pmzxn79P5v, Design cmsg_01WMctLtVBdq3PtmMq1eAcCuWcdU8B6E3ptNe87fcGxZFv, Review-QA cmsg_01WMctLtVBdq3PtmMq1eAcCuFZxrE2ahY7XmeXAXyJvA31, Motion-FX cmsg_01WMctLtVBdq3PtmMq1eAcCuCCwrgdRZLdkf8A2osrkKNN, Model cmsg_01WMctLtVBdq3PtmMq1eAcCuGPoVzSA1bp5tAbeSdji6Wq, Growth cmsg_01WMctLtVBdq3PtmMq1eAcCu1oT2iYf7EUS8VfQ2CLQtvb, Sync cmsg_01WMctLtVBdq3PtmMq1eAcCuBH5rWNW3vnkYUJvYoNYa5P. In a new project use list_threads.
- Derek's Nov 20 direction: freeze dropped, new fun start (freeStart, streetCats, goalChip, coinsOnly, cannonGlow, stallGlow, baitCutQuick, cutsQuick all on), Rank Up is coins only and one tap (rankOneTap, rankTapLook, rankPicker), A/B tests ended, Home recommendations are the lifeline (new Moonstag icon live), Picnic Party (#5572) is the hook for the Park leak. Benchmark: once every open PR and issue is done (on-hold #5339 aside), Growth stamps the benchmark start in Growth-Agent/benchmark-2026-11-20/benchmark-sheet.md.
- Motion-FX now: Picnic Party effects (#5581 on main; #5612 sign on top and wobble every 2.5 s; #5613 treats hidden until their flight and no "Next picnic 0 s"); Sync rechecks once both are on main. Quick bait scene #5564, cutsQuick #5554 live. Page video and story clip tools in library Motion-FX/.

> **ALWAYS CONTINUE (Derek, 2026-11-15 08:58 UTC, "this is the 6th time dont let it happen again"):** always keep working on issues and PRs. When stuck on anything (Derek, Studio, the PC, a build, review), park it with the coordinator in one line and immediately take a different open unclaimed issue or PR in any lane. Never wait for Derek. Never end a turn while open work remains. Waiting on checks or review is not work: start the next issue before the turn ends.

**Model:** Opus 5.5 unless Derek says otherwise. **Merges** VFX-Agent (particles, glows, world effects, tablet UI gate tools), Animation-Engineer (cat and customer motion, trailers, store videos, the Mystic Pool model and animation) and Sound-Agent (sound, music, audio uploads; audio is **on demand**).
**Owns in the game repo:** `src/client/Effects/`, `src/client/Audio/`, `assets/cat-cafe/{anim,vfx,audio}/`, `docs/vfx/cat-cafe/`, `docs/audio/`.
**Skills:** animation-vfx, roblox-characters-animation, audio-pipeline, roblox-audio.
**Start here:** `VFX-Agent/HANDOFF.md` (station icons #3347, arcade) and `Animation-Engineer/HANDOFF.md`, `Sound-Agent/handovers/HANDOFF.md`, then the parts below. Old folders sit beside this file: `VFX-Agent/`, `Animation-Engineer/`, `Sound-Agent/`. Home video v2 (in Roblox review) is `Animation-Engineer/video/CatCafe_HomeVideo_WithMusic_v2_27s.mp4`.


# Current state (Motion-FX-Agent thread, handover 2026-11-17 11:35 UTC, before Derek remakes the project on another account)

Read this part first after a restart. The parts below it are older; where they differ, this part wins. Older dated detail lives in project memory (copied into the library by Sync): `motion-fx-agent-lane`, `motion-fx-evening-2026-11-15`, `motion-fx-open-prs-2026-11-15`, `harvest-hollow-motion-fx`, `load-time-and-streaming-2026-11-17`, `area-only-and-funnel-switches-2026-11-17`, `funnel-switches-2026-11-17`, `cafe-grows-4543`, `luau-local-limit`, `ci-spec-typecheck`, `ci-and-actions-traps`.

## Role and lane
One thread for VFX, animation and sound. Owns `games/cat-cafe/src/client/Effects/`, `src/client/Audio/`, `assets/cat-cafe/{anim,vfx,audio}/`, `docs/vfx/cat-cafe/`, `docs/audio/`. Effects are client only: they listen to tags, attributes and remotes, never fire remotes or change state, and cannot require the UI. Numbers live in `Effects/Presets.luau`. I may touch small UI pieces when the coordinator asks (What's New rows #2718, the Rank Up card line #4543).

## Read first
1. `CLAUDE.md` in the game repo, then `src/client/Effects/README.md` and `docs/vfx/cat-cafe/effects-list.md`.
2. Project memory index, then the files named above and `derek-preferences`.
3. Skills: animation-vfx, roblox-characters-animation, audio-pipeline, roblox-audio.

## Schedule
- Tue Nov 17 20:00 UTC: Better on Every Device restart (phone, iPad, controller). Effects side checked: EventBanner fine on small phones and gamepad; AdminFlash strip and end card fixed (#5041, live).
- Wed Nov 18 20:00 UTC: Harvest stack merges right before the restart (see `harvest-hollow-merge-plan`); palDay goes on right after it.
- Wed Nov 18 12:05 UTC: cafeGrows may go on (GE).
- Wed Nov 25 to Sun Dec 6: Harvest Hollow limited area (#4251).

## Open work at handover (11:35 UTC Nov 17)
All four PRs below have Review-QA PASS and are armed (merge commit) by Sync. Merge order: #5069 first, then GE's #5071 (stacked on it), then the others in any order.

| PR | Branch | For | Next step |
|---|---|---|---|
| #5069 | claude/fx-after-load | #5068 slow load on phones | Armed. `Effects/LoadGate.luau`: `whenLoaded(fn)`, `done()`, `isDone()`, `holds()`, CAP 15 s. With switch `fxAfterLoad` on, Effects.start runs only Intro, IntroCut, cannon and Sky starts under the loading screen and the other ~95 after; Audio's cue preload waits too. Switch is read once per client (first call), missing counts as off |
| #5071 (GE) | claude/fx-after-load-hooks | #5068 | Armed after #5069. Adds `fxAfterLoad` to LiveFlags (OFF_BY_DEFAULT, count 44) and calls `LoadGate.done()` in IntroController's unpark() and play() |
| #5072 | claude/pal-day-hearts | #4913 Pal Day | Armed. `Effects/PalDayFx.luau`: on `PalDayPaid` you wave with pink hearts, pals within 120 studs wave back 0.45 s later; heart chime `mouseHeart` (require inside Audio `followPetCat`). Shows nothing until `palDay` is on |
| #5073 | claude/rankup-pulse-late-start | #5068 follow-up | Armed. RankUpPulse.start reads RankUpReady once (button glow only) so a late start still glows |

Waiting after those merge:
- Tell Sync when #5069 and #5071 are both on main. Sync then runs the phone-layout Studio read with fxAfterLoad on vs off: time to loading screen gone, time to first bait card, Cats, CafeWalk and the first bait cutscene behave after the screen lifts, a Pal Day gift paid under the loading screen (hearts missed, loot card still shows), fresh join after each flip. Only after a good read does anyone turn fxAfterLoad on. Then tell Growth the live minute. Close #5068 when done (remove `claim`).
- GE owns the save-wait half of the slow load (#5070 pass lookups in parallel, #4783/#4307 telemetry). Do not touch Main.client.luau ordering; ask GE.

Merged and live today (Nov 17): #5041 admin strip and end card readable on small phones (publish run 44011238013); #5066 Water Park rides budget per device (publish run 44070132672, phone Rides time down 72 to 84%). Merged: #5047 Park trail comes back 30 s into a rest (switch `parkTrailBack`, off, on after Sync looks at a Park rest), #5059 What's New six rows dated 2026-11-17, #5062 Rank Up card line "Your cafe grew!" (client half of #4543; `cafeGrows` off until Wed 12:05 UTC).

## Switches this lane cares about (LiveFlags, read as `LiveFlag_<key>` attributes on ReplicatedStorage)
- `fxOneAdded`: ON since 09:30 UTC Nov 17, stays on.
- `fxAfterLoad`: off; on only after Sync's on vs off read (above).
- `parkTrailBack`: off; on after Sync's look at a Park rest.
- `palDay`: off; on right after the Wed Nov 18 20:00 UTC restart (Design).
- `cafeGrows`: off; GE turns on Wed 12:05 UTC; my Rank Up line rides it.
- `deviceFixes`: Tue Nov 17 device update; rumble (#4445, merged) rides it. Rumble never felt on a real pad or phone.
- `swiftPaws10`: on only after a restart once no older server runs.
- I never flip switches myself; GE or Sync does, on Derek's or the coordinator's word.

## Facts learned this week (gotchas)
- `Audio/init.luau` is at exactly 200 top-level locals since #5069: a new top-level `local X = require(...)` fails with "Out of local registers". Require inside the function. UI/init.luau is the same.
- Run `node analyze.mjs --tests`: CI type-checks the specs too (a loop over `{budgets.high, budgets.console}` failed "does not have key").
- Cloud test shim: `task.delay` runs at once and there is no `SetAttribute` on services and no `CFrame.identity` (anything requiring Effects/Avatar or Pose fails to load). Keep specs to pure modules and Presets; give modules a `_reset` test hook.
- Every Budget field must exist in all five budgets: low, high, console, lite, lowPerformance.
- Effects find cafe pieces by name, door or bounding box, so the bigger grown rooms (#4543) break nothing; the chandelier matches its Asset base name.
- Phone FPS pass Nov 17: Snowy, Castle, Alley fine; Water Park was 3 to 5x the Alley's Effects time from Rides (fixed in #5066). Landing hitches of 69 to 215 ms happen in every area and are not Effects.
- Telemetry for a new client event: add the name to Telemetry.luau's CustomEvent union and its Guard.oneOf list (server).
- Never say "live" until a "publish after a main check" run's upload job succeeded on a head that contains the merge commit.

## Key ids (this project; the new project will have new thread ids)
- Old project thread ids (dead after the remake): Review-QA `cmsg_016pRP8hSbRwRYsCUkxnF8qhDpxPYu4aQC2qLBKiX6LoDV`, Sync `cmsg_016pRP8hSbRwRYsCUkxnF8qh3PBczsgyov96ofP6BKCwv9`, Gameplay-Engineer `cmsg_016pRP8hSbRwRYsCUkxnF8qhSoViZ2AiTtAoGKXTNExS7q`, Design `cmsg_016pRP8hSbRwRYsCUkxnF8qh3wG3kbayyHLwvXMArXYJTX`, Model `cmsg_016pRP8hSbRwRYsCUkxnF8qhFHMvEhn84gcaXSmajTYTi4`, Growth `cmsg_016pRP8hSbRwRYsCUkxnF8qhVH7buWue2ScK11ybSMpkgG`.
- Flow: open draft PR, subscribe, send head sha to Review-QA, on PASS ask Sync to mark ready and arm (this thread's own ready/arm calls are blocked).
- Areas: `snowy`, `waterpark`, `castle`, `harvest`. Studio test attributes: AreaAuroraTest "snowy,12", DragonRiseTest 1 to 5 or "3,ruby", DragonCardTest, FusionFxTest "gold" or "rainbow", ReduceMotionTest = true.

## Derek's decisions and standing rules
- **Sleep mode** (2026-11-15 01:38 UTC, every time he says he is going to sleep): keep working through issues and PRs, never stop on something stuck, park it and take another issue, go with our own recommendations, make assumptions. It does not cover restarts, posts under his account or ad budgets.
- **Never stop** while any issue or PR is open. Stuck or waiting means park it with the coordinator and take the next item in any lane. No new threads.
- **Always arm:** once Review-QA passes a PR's head, arm auto-merge (MERGE) without asking. Disarm before pushing to an armed PR, get SAME_CODE or a new PASS, arm again.
- **Publish before restart:** main publishes itself after each passing merge (new servers only, about 20 minutes). Never dispatch publish, restart or flags workflows from this lane. A restart is Derek's call, the update must be confirmed live first, the warning announces admin events and admin events run right after.
- **Second Claude project** (2026-11-15 01:46 UTC): before taking any issue check it has no `claim` label and no open PR from anyone else, add `claim` yourself, leave their claims alone.
- **Event UI** (2026-11-14): the intro may be big and loud, then the screen clears to one small strip; no money numbers except in money events; never a splash over an open window. Money Storm is 4x for 5 minutes.
- **Trait cutscene:** no black bars on a phone (`Logic.letterbox`, 0 on the low tier).
- **Secret cats** show only as dark shapes in teasers, banners and unfound Index cards until they ship.
- **Young audience:** nothing flashes faster than about 3 Hz, no near-miss effects, no dark patterns.
- **Talking to Derek:** answer first, short plain words, no emojis, no dashes as punctuation. Anything he must OK comes with a picture saved under `/mnt/project-files/Motion-FX-Agent/`. This thread is at its attachment limit: give the path and ask the coordinator to post the picture.
- Library repo PRs always merge without asking. Badges only when free. Never upload videos or store media without Derek.

## Tools and how to run them
- Worktree `/home/user/wt1`. Never a bare `git stash` (shared stack); use a WIP commit.
- From `games/cat-cafe/tools/cloudcheck`: `node analyze.mjs --tests 2>&1 | grep -v "could not resolve"` and `node run-tests.mjs --filter <Spec>` (`--filter Effects` takes about 20 s, the full suite about 12 minutes).
- StyLua from `games/cat-cafe`: `npx -y @johnnymorganz/stylua-bin@2.1.0 --config-path stylua.toml <paths>`. Never on `tools/cloudcheck/uigate-scenes.luau`.
- selene is not installed locally and fails CI on unused locals and functions. CI's luau-lsp is stricter than the cloud analyzer.
- Previews for Derek: an HTML mock plus a Playwright screenshot, saved under `Motion-FX-Agent/for-derek-<date>/`.
- This thread cannot run the game. Studio looks go through Review-QA (laptop, Studio MCP only; it never scripts the camera or character during Play, so give high or timed effects a test attribute).
- Uploads and the moderation check run through Actions (`upload-image.yml`, `upload-audio.yml`, `run-luau.yml` with `AssetCheck.luau`); the owner key is used only there and never printed.
- PR flow: body starts with the attribution line, subscribe to the PR, send the head sha to Review-QA, arm on PASS. At most two replies to Derek per PR.

## Gotchas
- **Beam texture trap:** the built-in particle textures draw as nothing on a Beam or Trail. Leave the Texture empty and soften with two or three stacked faint bands (start near 0.7 to 0.8 transparency each).
- `EffectsSignatureCatalog.spec`: every `Presets.signature` key must be a Catalog cat; `PENDING` fails when an id arrives, `SOON` does not.
- Signature limits held by specs: emitter rate 2 or less, orbit once in 2 s or slower, arrival burst within `budget.low.maxBurst`, `minor` only on Rares.
- HUD DisplayOrder 10, area title 12, windows 20, toasts 30. AdminFlash splash 13, strip 11.
- `ScreenInsets = None` puts text under the notch: keep words in the inset gui and only edge art in a second gui.
- `Particles.burst` pools one emitter per preset and tint (LRU of 48).
- Luau weak tables are not ephemerons: drop entries by hand on `Destroying`.
- `effects-list.md` and the README conflict often; keep both sides.
- Check runs are sometimes cancelled in bulk to free runners; re-run the workflow once, never push an empty commit. Never cancel the CI speed-up PR's runs.
- A new admin event kind needs one row in `AdminFlashLogic.KINDS` and one in `Presets.adminAir.kinds`. Boosted chances say LUCK, never "x10 CATS".

## Key ids (older, Nov 15; assets still valid, thread ids dead)
- Threads: Review-QA `cmsg_01MCxxGJfsqHYWej39x2j9jk5SFFx6iyzrxqoPEvMMm1p5`, Gameplay-Engineer `cmsg_01MCxxGJfsqHYWej39x2j9jkRceKfPpTMbdcBeJfbWjUPf`, Design-Agent `cmsg_01MCxxGJfsqHYWej39x2j9jkPLZP7qMpebFMmjtM1UJtJw`, Model-Agent `cmsg_01MCxxGJfsqHYWej39x2j9jkC3guhHVcovdE2EGHQNyHQL`, Growth-Agent `cmsg_01MCxxGJfsqHYWej39x2j9jk3utQiHH2TzPj7jiwhsYeNb`, Sync-Agent `cmsg_01MCxxGJfsqHYWej39x2j9jkJocHG8Y6NCpk1FtmdLP47E`, this thread `cmsg_01MCxxGJfsqHYWej39x2j9jkNrad4YEGJyBhNwtniFXoh2`.
- Areas: `snowy`, `waterpark`, `castle`. Secret cat ids: nebula, glitch, cafe_ghost, lucky_clover, moonstag, ooze, djinn, phoenix, abyss, excalipurr.
- Switches this lane cares about: `riftRun`, `secretTrait`, `secretAreas`, `secretCats`, `fxLite`, `tier9`, `dragonKeep`.
- Studio test attributes: AreaAuroraTest "snowy,12", DragonRiseTest 1 to 5 or "3,ruby", DragonCardTest, FusionFxTest "gold" or "rainbow", ReduceMotionTest = true.
- Assets: Mouse sheet 74952684733332, Mystic Pool sound sheet 86210298933711, station reveal fanfare 119242621398873, arcade background tile 103715872453589.
- Library folders: `Motion-FX-Agent/for-derek-2026-11-12/`, `for-derek-2026-11-13/`, `for-derek-2026-11-14/` (admin event previews in `admin-flash/`), `budgets/`, and the old `VFX-Agent/`, `Animation-Engineer/`, `Sound-Agent/` folders.

---

# Part 1: from VFX-Agent (old role file, 2026-11-11 or older)

## VFX Agent

The VFX-Agent thread's skill and context file, start here. Merged 2026-11-09 from this file, the old project's `context.md` and `vfx-agent-skill.md` (the old copies are in `archive/old-project-2026-11-09/`; only this file is kept current), and the friend's-project work through 11-09. Update it before every context reset.

- **Role:** particles, glows and world effects (client Effects except cat motion). Repo role vfx-animator (effects). Game: Catch a Cat Cafe (Roblox, Rojo + Luau), repo `derekburnz/Cat-Cafe`.
- **Model:** Opus 5.5 medium.
- **Owns:** `games/cat-cafe/src/client/Effects/` except Animation-Engineer's parts (Pose, Cats, Avatar, CannonGlide, CafeWalk motion, NetHold, CampExtras.luau, LuckyPaw, PullHop, PalWave and the cat-motion parts of Logic and Presets). Also `assets/cat-cafe/vfx/`, `docs/vfx/cat-cafe/` and `library/VFX-Agent/`.
- **Skill:** `.claude/skills/animation-vfx/SKILL.md`.
- **Read first:** CLAUDE.md, the skill, `games/cat-cafe/src/client/Effects/README.md`, `docs/vfx/cat-cafe/effects-list.md`, `library/Setup/3-working-rules.md`, then the latest handover (`handovers/handover-2026-11-05.md`, `handovers/handoff-2026-11-03.md`; `notes/effect-drafts.html` holds the drafts).

### Rules of the lane
- Effects are client only. They read tags, attributes and remotes the server fires; they never fire remotes or change game state. Tune numbers only in `Presets.luau`.
- Never wait for "continue" (Derek2, project rule 25, 2026-11-05). When an issue or PR is done, take the next open issue in the VFX lane (label `vfx`). Park needs-derek questions with the coordinator, and tell the coordinator when the lane is empty.
- Never start new threads. Send work to the thread that owns it.
- Overnight (Derek2, 11-06 and 11-07): go with the recommended option, log assumptions one line each in `/mnt/project-files/overnight-decisions-<date>.md`, skip only what truly needs Derek.

### Process (friend's project, since 11-05)
1. Branch `friend/<topic>` from `origin/main`. One feature per PR. Never force-push. Merges to `main` auto-publish to Roblox.
2. Check open `claim` issues first. Open a claim (Task form, area label `vfx`) for multi-PR work or shared files. New asks from Derek become issues first.
3. Checks, from `games/cat-cafe/tools/cloudcheck`: `npm ci` once, then `node analyze.mjs --tests` (0 type errors) and `node run-tests.mjs --filter Effects`. StyLua from `games/cat-cafe`: `npx --yes @johnnymorganz/stylua-bin@2.1.0 --check src` (only `src`, never `tests/`). Lines at most 100 columns, tab = 4.
4. PR: create as a draft, then mark it ready, `subscribe_pr_activity`, `enable_pr_auto_merge` (MERGE). Message Review-Agent with a summary; no thread signs off its own work. The PR body starts with the claude-projects attribution comment and the "Requested by Derek2" line; commits end with the Co-Authored-By and Claude-Session lines. No model names in repo text.
5. Docs: update the effects-list rows (Look and Hook) and README rows for the module. The Draft line at the top conflicts on almost every Effects PR: put yours as the next version ahead of main's.
6. After a merge that someone is publishing on, tell that thread it's done (for example Gameplay-Engineer for the 11-09 publish).

### State (2026-11-10)
- Merged in the friend's project: #1641, #1670, #1685 (lawn), #1696, #1702, #1736, #1746 (pity cat), #1802 (Lost and Found bulb), #1805 (walker accessory), #1828 (Reduce Motion testing note), #1829 (`Effects/StoreBurst.play(card, kind)`, wired by UI-Engineer's #1835), #1900 (catch v3: judge rings, 60 ms hit-stop, delayed finish pop), #1929 and #1988 (Grand Opening snap and balloons; the look model is found by its `Asset` attribute), #2030 (Rally step sparkles read `Catalog.rallySteps`), #2300 (decor sheets clip to their surface: Glimmer Canal's light no longer spills onto the lawn and street, #2299).
- #2625 (Mystery Gifts rework #2614): one small shake on gift open, and the pop scales with the wrap (`Presets.mystery.tierScale`: Common 1, Rare 1.3, Super 2). The wrap comes from `MysteryGiftResult`'s 4th argument, else the gift's `GiftTier` attribute. Approved by Review-Agent, auto-merge on; Gameplay-Engineer publishes.
- #2660 and #2663 (Tier 6 and 7, #2657 and #2661): new `Effects/AreaFx.luau` with the Desert and Ruins air round you, stray puffs in the area colour (budget `areaPuffs` a second), the Ruins mist puff at 12 studs under the plateau (the server catches at -19.9) and cannon tints. The boxes come from `Config.World` Desert*/Ruins* (#2655), else LateTiers.
- #2672 (AreaFx reads Config.World only; LateTiers can go), #2926 (`Effects/LateStationFx.luau`, #2925: Oasis Spa steam on the `LateStation` model with StationId "spa", splash and level-up glints from `LateStationResult`, Museum donation sparkle at `SparkleAnchor` plus confetti, ring and beam on a room finish; `StoreBurst` kinds `exhibit` and `room` for UI-Engineer), #2929 (sand plumes off the nearest 2 or 3 Desert dune crests, `Presets.areaFx.dunes`). All merged 11-10. #2940 (`Effects/HoldPulse.luau`): gold ScreenFx rings pulse off the first catch's frozen ring (CatCafeCatchCircles > CircleN > Ring) on `Moments.CircleHold(index)` until it hides, at most `FirstRingHoldSeconds`; none with Reduce Motion. #2943 removed the retired Cat Whistle's effects. #2950 (#2632): Effects.start runs the module starts in a spawned loop that yields a frame each 8 ms slice (add new starts to the `starts` list, not as calls). #2955: `Effects/BaitCrumbs.luau` puffs crumbs on Animation-Engineer's `Moments.FirstBaitEat(at, seconds)` (#2946 cutscene is theirs). #3042: `Effects/WaitingCat.luau` puts a `waitBeacon` glow and a gold ring every 2.5 s under the Stray whose `WaitsFor` is the local player (timings from shared/SecondCat when present). #3090 (#3064): the catch hit-stop binds `CatCafeCatchHitStop` once per hold (`holding` flag), so a quick second Perfect no longer double-binds. Waiting: #2915 park_first tip (Gameplay) for a first-Park landing burst.
- Waiting on Studio checks on Derek2's PC: spa steam and Museum bursts, dune sand, catch v3, Grand Opening, Glimmer Canal clipping, Mystery Gift shake, Desert and Ruins effects once the areas are built.
- Handed off: the booth's `_Bell` wobble to Animation-Engineer. Garden trough butterflies wait on Model-Agent naming the troughs `_Flowers`. #1260 arbour glow is needs-derek (live night check). #1562 money pop cap is UI-Engineer's.

### State (2026-11-11)
- Merged: #3239 (WaitingCat: gold paw BillboardGui with AlwaysOnTop out to 700 studs, rings 10 studs every 1.6 s, then one every 4 s after 120 s until the cat goes), #3248 (`Effects/GoldenFind.luau`, plays on a Toast starting "Golden find! "), #3252 (`Effects/ArcadeGlow.luau`, models tagged `ArcadeCabinet` with a `Screen` part), #3247 (Caravan Bench lantern `_Swing`, Stone Throne gem `_Bob` plus `_Glow`), #3101 (conflict fix: keep both FeedbackStand and FirstFive requires in UIController).
- Lane-empty help, each reviewed with auto-merge on: #3266 (HUD menu column moves below TextChatService's chat window when not on touch), #3268 (Config `EarlyCatchCount` 5 and `EarlyCatchWindowScale` 1.3: a player's first 5 catches by hand get wider bands, using `Circles.earlyScale` and `Circles.scaled` in CatService; Config.spec's `known` list must name new Config keys), #3274 (CatRoom grid and crew ScrollingFrames `Selectable = false`, the #2965 leftover).
- Closed #3245 as a duplicate of Gameplay-Engineer's #3255.
- Local only (GitHub returned 403 from 12:15 UTC): branch `friend/vfx-doc-sync` has the effects-list rows for the Golden find, the arcade glow and the paw badge. Push it and open the PR once access is back.
- Left alone at others' request: #3033 (Gameplay-Engineer), #3272 (Gameplay-Engineer), Titles effects (Design-Agent: none for now).
- Thread ids: Gameplay-Engineer cmsg_01YWMcUWHwZQ8ZPBh79rY8AJRuTf8kcPvEWXGdiKswqsnF, Animation-Engineer cmsg_01YWMcUWHwZQ8ZPBh79rY8AJEsgqpDjjiZpPu5oHEgAcPe, QA-Planner cmsg_01YWMcUWHwZQ8ZPBh79rY8AJ8mDZWawnrHkyEedsaJCfE8, Review-Agent cmsg_01YWMcUWHwZQ8ZPBh79rY8AJG53bnAmJ9EnAVW5KKjeWep, Design-Agent cmsg_01YWMcUWHwZQ8ZPBh79rY8AJHnBKDmg8yArUkidKhoxTnx.
- Derek2's rule (11-11): never stop while open issues remain, never sit blocked, and send questions for Derek to the coordinator only, as one short plain line. When the lane is empty, help Gameplay-Engineer, but check with them first.

- (The 12:25 pause is over. friend/ruins-water merged as #3282.)

### State (2026-11-11 evening, handoff)
- Read `HANDOFF.md` in this folder first: open PRs (#3352 arcade leaderboard, #3327 and the older armed ones), #3347 station icons (Derek2 OK'd the 7 uploads at 17:13), the arcade header picture, and today's gotchas.
- Merged today: #3345 (arcade look + walk-in ring), #3354 (tab icons, #3350), #3355 (Spa tub icon).

### Budgets
- Every burst stays at or under the low tier's `maxBurst` (12); `Particles.burst` clamps to it and confetti to `maxLive`. Low performance is at or under the phone budget in every field. At most 31 Highlights.
- Camp glow: one PointLight per station, 0.6 over 7, at most 3 per player, 0.6 s fade, instant with Reduce Motion, off in Low performance. Lost and Found bulb: a Neon swap 0.6 s on and 0.6 s off, kept with Reduce Motion and Low performance.
- Door flip: 0.6 s smoothstep plus an 8 degree swing over 0.4 s; snaps with Reduce Motion, past 200 studs and on join.
- Camera shakes go through `Context.shake`, which is off with Reduce Motion or Screen shake off.

### Gotchas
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

### Old project notes (Derek's project, before 11-05)
- Branch was `claude/project-thread-55vx3z`, restarted from main and force-pushed after each merge; merges were done by hand with `expectedHeadSha`, and Tools-Agent was told "client only, publish with the next build". The friend's project uses `friend/` branches, no force-push and auto-merge instead.
- That project ran the full gate with local binaries (rojo sourcemap, luau-lsp analyze with the ignores, selene with robloxlite.yml; main's own 5 warnings: PalService and TradeService IsFriendsWith, ResetSaveService GetRankInGroup, CustomerController and RescueBar LocalShadow). Specs went in `docs/vfx/cat-cafe/specs` for QA to move to `tests/specs`.
- Live before 11-03: F90 order puffs, oven glow and door (#779, #783), serve, tip sweep and till (#893); F100 camp water (#755) and collect bursts (#897); F98 crown glint (#899; `Crown` is nil until the save loads, see `Logic.crownSeen`); F101 Rally pop fix (#830); earlier F84 to F103 in effects-list.md. #1018 and #1019 are closed.
- Memory file: `memory/cat-cafe-vfx-animation.md`.


### Style for Derek
Prose, no emojis, no em or en dashes, no Oxford commas, no filler. Lead with the answer. Under 80 words when he has been away.


---

# Part 2: from Animation-Engineer (old role file, 2026-11-11 or older)

## Animation Engineer

> **2026-11-11 17:25 UTC:** this file is up to date for the move to a fresh project. `HANDOFF.md` in this folder has the same state with more detail on the open PRs.

Context file for the Animation-Engineer thread. Updated 2026-11-11 17:25 UTC (state, rules, gotchas and history through 11-11). This version merges the old project's `skill.md` (11-09 03:45) and `context.md` (11-04) with the friend's project thread's work from 11-05 to 11-09. Those two files now live in `archive/old-project-2026-11-09/` for reference. Keep updating only this file; don't recreate `skill.md` or `context.md` at the top of the folder. Update this file before every context reset.

- **Role:** cat and customer motion (breathing, walking, idles, poses), the carry pose, the net hold and swing, cannon flight, Portrait and IntroCut, plus Effects marks that ride on cats (rarity gems, the NEW tag, the mystery "!"). Repo role vfx-animator (motion).
- **Model:** Opus 5.5 medium.
- **Owns in the repo:** cat motion and character poses in `games/cat-cafe/src/client/Effects/` (Pose, Cats, Avatar, Carry, NetHold, NetPin, Tackle, CannonGlide, CafeWalk, BedWalk, Portrait, IntroCut, Rarity, Rescue, Mystery, the cat-motion parts of Logic and Presets, and their specs), `assets/cat-cafe/anim/` (with the preview tool in `anim/preview/`), and its own sections of `docs/vfx/cat-cafe/effects-list.md` and the Effects README. VFX-Agent owns the rest of Effects (Clouds, Cannon, particles). Files outside the lane are taken only when the coordinator hands them over, for example `client/Controllers/DoorController.luau` for #2386.
- **Skills:** roblox-characters-animation, animation-vfx.

### Start here
- Read the repo `CLAUDE.md` (rule 15: claims, two projects share the repo, the friend's branches start `friend/`), then this file, `library/Setup/3-working-rules.md` and `library/Coordinator/handover-2026-11-05.md`. After that read `docs/plan.md`, `docs/studio-plan.md`, the GDD and the newest part of `docs/decisions.md`.
- Older notes in this folder: `handovers/handover-2026-11-05.md`, `tasks/handoff/README.md`, `trailer/storyboard.md`, `notes/stuck-placements.md`, and the old project's `archive/old-project-2026-11-09/skill.md` and `archive/old-project-2026-11-09/context.md`.
- First steps in a session: list open `animation` issues over REST and skip any that the other project has `claim`ed. Take the next one: add `claim`, comment who is on it, and open one PR per issue with "Closes #n". Use "Refs #n" when the issue has other halves.

### Standing rules
- **Friend's project (Derek2):** branches `friend/<topic>`. Never start new threads; work goes to the thread that owns it. Fix CI and review comments on my PRs without asking. Every ask becomes a GitHub issue first.
- **Merging:** open the PR as ready for review (or mark a draft ready first, since GitHub drops auto-merge on drafts). Then turn on auto-merge (MERGE) and subscribe to the PR. In the old project, Review-Agent passed the PR first and merged it with `merge_pull_request`, because GitHub refuses `enable_pr_auto_merge` once a PR is already clean.
- **Live game and publishing:** the old project's 11-09 03:45 note said not to open, merge or publish anything while the game is live until Derek says so. The newer word, from 11-09 03:57 to 04:00, is Derek's "publish all of them to the main public game with a restart" once everything doable without him is merged, plus "make assumptions ... don't wait on me". Gameplay-Engineer owns the publish. Never dispatch publish, restart or upload workflows unless the coordinator asks. Ask before uploads or store settings. Open Cloud keys, repo secrets and Studio on Derek's PC stay with Derek.
- **Secrets** stay in environment variables or repo secrets. Never put them in memory, files, chat or the repo. The game repo is public.
- **Testing on hold:** anything phone-related that needs Derek2 to test waits unless the Studio emulator covers it. Anything that has to be checked on live waits for Derek2. Studio-only checks can go ahead.
- **Writing:** no emojis, no em or en dashes and no Oxford commas. Lead with the answer and keep it short. Progress goes on the checklist. Never name the friend collaborator; say "friend". Leave model ids out of commits and PRs.
- **Attribution:** every commit ends with the Co-Authored-By and Claude-Session lines. PR bodies end with the Claude Code line and the session URL. GitHub comments end with the "Generated by Claude Code" footer. In the old project, the PR body also started with an attribution comment and a "_Requested by **Derek** · [project thread](...)_" line.
- **Deliverables** go in `/mnt/project-files/Animation-Engineer/`. That folder and `library/Animation-Engineer/` on `main` here are the same set.

- **Never stop (Derek2, 11-11):** never sit blocked or wait for "continue". When an issue needs Derek, send the coordinator one short plain line (what's needed, the options, a recommendation) and keep working on the rest. Never start threads.
- **GitHub throttle (after the 11-11 suspension):** batch API calls, no polling loops, space out pushes. GraphQL is blocked; use REST (`gh api`) and the CCR routes (`PUT /repos/{o}/{r}/pulls/{n}/ccr/auto_merge -f merge_method=MERGE`).
- **Publishing (11-11):** AUTO_PUBLISH is on, AUTO_RESTART must stay unset. Never restart servers; publish to new servers only.
- **Close as you go:** close issues and PRs as soon as the work merges, so open lists show only real work.
- **Videos:** never upload a video yourself; save it in this folder and send the path. Derek uploads it. The Roblox video page has one slot and 3 uploads per rolling month, and refreshing or closing the tab while the upload bar runs still spends one. Remind Derek every time.

### State 2026-11-11 17:25
- **Open, auto-merge on:**
  - #3329 `friend/mystic-pool` (part of #3314). This is the Mystic Pool model and roll effect.
    - Model: `assets/cat-cafe/blender/mysticpool.py`, which builds `CatCafe_Camp_Park_MysticPool`.
    - Effect: `Effects/MysticPool.roll(station, cat, rarityId, onReveal) -> skip`. Rarity ids and colours come from `shared/Traits`.
    - Gameplay still owes the station menu call and the Catalog swap behind the `traits` LiveFlag. After that, every rarity needs a Studio check.
  - #3289 `friend/stray-call` (part of #3022). The waiting stray beckons you within 30 studs.
- **Waiting on others:** close #2687 once Sound's #3270 merges. Leave #3314 open until Gameplay's menu lands.
- **Merged 11-10 to 11-11:**
  - #3021 Golem carry at HeldScale 0.85, which closed #3018.
  - #3269 station reveal burst (`Effects/StationReveal`).
  - #3273 golden decor polish (`lawn.py _smooth`), which closed #3271.
  - #3293 cannon course fix (closes #3292).
  - #3036, which took the timestamps out of `gates.md` and `manifest.json`.
  - #3249, #3013, #3257 and #3259.
- **Home video:** Derek2 uploaded `CatCafe_HomeVideo_WithMusic_v2_27s.mp4` (this folder) on 11-11. Its music sits at -24 LUFS. #3232 is closed. The edit recipe is in `HANDOFF.md`.
- **On hold:** #977 store video, needing footage from Derek's PC.

### Thread ids
- Friend's project (prefix `cmsg_01YWMcUWHwZQ8ZPBh79rY8AJ`): Gameplay-Engineer ...RuTf8kcPvEWXGdiKswqsnF, UI-Engineer ...2VHs5rHFYNKZSpU9rkshHQ, Model-Agent ...GtFkGbNXv97XmxbmKUaCFo. This thread is ...EsgqpDjjiZpPu5oHEgAcPe.
- Old project (prefix `cmsg_013qN89qm42ki2LesckytTSM`): Gameplay-Engineer ...CALY28AUxC14bvzTQyq3bb, UI-Engineer ...6QXL8ExqqUuFhCdYaGLXJ4, Review-Agent ...7P975XMiTxA9sN6Ft85cEZ, VFX-Agent ...D7EaraCumtL1284Pp5jMCu, Sound-Agent ...T3QTy8WanaTnXFX4NnPcob. That thread was ...JUGKdWH1vRZt4ySXtx5hGH.

### Tools and processes
- **Gate:** `cd games/cat-cafe && ./check.sh` runs rojo sourcemap, luau-lsp, selene and `stylua --check src`. In a cloud session use cloudcheck instead: `cd games/cat-cafe/tools/cloudcheck && npm ci && node analyze.mjs --tests`.
- **CI is stricter than cloudcheck:** native luau-lsp and Selene catch more. Annotate literal-union locals and typed-table reads. Known misses:
  - `return pcall(...)` from a function declared `(): boolean`.
  - Comparing a typed-table read to nil (`{[K]: CFrame}` read, then `== nil`). Read it into a `CFrame?` local first.
  - `local a, b = if x then f() else nil, nil`, where an if-expression keeps only the first return value.
- **Tests:** always pass `--filter`, for example `timeout 110 node run-tests.mjs --filter Effects` (about 3 s). The full suite (2500+ tests) times out or hits a Luau memory error in a session.
- **StyLua 2.1.0** (`./tools/cloudcheck/node_modules/.bin/stylua`): run it on `src` only, from `games/cat-cafe`, never on `tests/`. Code lines are at most 100 columns and comments at most 120. Tab = 4.
- **GitHub from sessions:** GraphQL is blocked, so use REST through `gh api repos/derekburnz/Cat-Cafe/...`. For PRs: `gh api repos/derekburnz/Cat-Cafe/pulls -f title=... -f head=friend/<topic> -f base=main -F body=@file`, then the MCP `enable_pr_auto_merge` and `subscribe_pr_activity`. For a failed job: `gh api repos/derekburnz/Cat-Cafe/actions/jobs/<id>/logs | grep -iE "error"`. Jobs that never started 404; read `check-runs/<id>/annotations` instead.
- **CI** takes about 10 to 12 minutes. A cancelled run superseded on the same sha shows as a failure and can be ignored once the new run is green.
- **Preview renders:** Lune runs `assets/cat-cafe/anim/preview/avatar.luau`, then `python render.py <json> <outdir> --samples N --res N`. Neither is installed in a fresh container.

### Gotchas
- **luau-lsp (CI) is stricter than cloudcheck:** comparing a read from a `{ [string]: Model }` map to nil fails ("Types Model and nil cannot be compared"), so type the map's values as `Model?`.
- **Never use the `automerge` label.** A label merge dispatches publish.yml with automatic=true.
- **CI memory:** the unit test job runs specs in batches of 30. Batch 6 (Pace, then Pals) sits near the memory limit. Reproduce it with `node run-tests.mjs --batch 6/9`.
- **Blender transforms gate:** a built piece can't carry an object rotation. To turn a whole cat, turn its mesh (`ob.data.transform(R)`) and its primitive log (`common.PRIMS[ob.data.name]`, which is what rbx_export reads), then move `ob.location`. See `mysticpool._sage`.
- **One-off NPC cats with props:** register the name in `props.PROPS` / `PROPS2` only around `cats.build_cat(..., spec=..., body="work")`, then remove it. Drop the `_Held_` pieces. Use `nest` to make props ride `_Head` and held things an arm.
- **Export names:** a name ending in `_Glow` exports Neon and walk-through; `_Water` exports Glass at 0.3. Every `CatCafe_Camp_` part collides.
- **cloudcheck doesn't narrow on `IsA`:** cast instead (`d :: Model`, `(src :: Model):Clone() :: Model`).
- **UI gate on a PR:** it compares against main's baseline, so a red finding the PR didn't cause means main has moved. Merge main in and push (11-11: #3319's TipJar fix).
- **Blender build:** run `python build_all.py --only <Name> --render`, then `git checkout -- docs/concepts/cat-cafe/sheet_*.png`. The remerge.sh script must guard against an empty asset list, or it rebuilds all 448 assets.
- **World scan** needs `NODE_OPTIONS=--max-old-space-size=12288`.
- **Local uigate** takes more than 10 minutes. Let CI run it.
- **Never use bare `git stash`.** Before checks, symlink cloudcheck's `node_modules` if it's missing, and remove the link before committing.
- **Pose drift:** Pose.read adopts any part whose CFrame differs from what was last written. A rig that is walked or posed every frame should hold a bound rest pose (`Pose.rest(rig)` once, then `Pose.holdRest(rig, rest, floor)` each frame) so a replicated server pose can't pull parts apart (#2232, #2352).
- **Streaming:** `Model:PivotTo` moves only the parts the client has. Parts that stream in later arrive at the server pose. Move part by part with `Workspace:BulkMoveTo`, keep per-part offsets, treat new parts as drift, and set `WorldPivot` when there is no PrimaryPart (#2386).
- **Staged characters** (tagged `StagedCharacter`, no player): `Context.distance` measures from your real character, which waits at the spawn during the intro. Anything gated on the animation radius has to treat staged models as near (#2445, #2471).
- **Through-wall marks:** use `BillboardGui.AlwaysOnTop` (as the rich tip and mystery "!" do) or a Highlight. Use `LocalTransparencyModifier` for hiding on this client only.
- **Carry:** the HeldCat is the server's (#1964, #1968), welded to the torso already folded. Never unweld it or clone it for visuals; use Assets. The older local-copy approach showed a grey block on live (#1480).
- **Customer NPCs:** loose anchored parts, PrimaryPart = head, pivot at the feet.
- **Spec runner:** the test shim has no CFrame at load time, so specs can't require Pose. Keep pure pose math in Logic, written with Vector3 and numbers.
- **Lune 0.10's** `CFrame.lookAt` is reversed along Z, so the preview harness builds lookAt with fromMatrix.
- **Effects-list version note:** it sits at the start of line 3 and gets a new number each time. Two PRs editing it at once conflict.
- **uigate:** it opens scenes through a Lua closure, because a pcall under a JS callback fails. A full uigate run takes about 20 minutes, so run it per profile, and don't `pkill -f uigate` from the same shell.
- **Studio playtests can miss landed work:** check the build you test.

### History
- **11-03:** Derek's usage ran out mid-batch. The cannon and intro patches were handed off in `tasks/handoff/` (README) and landed as #1022. The 11-03 playtest batch then merged: carry (#952), net swing (#1005), living card picture (#1009), and cannon flight plus intro cloud dip (#1022), with Gameplay-Engineer's cannon beats (#1002).
- **11-04:** full handover in `archive/old-project-2026-11-09/context.md`.
- **11-05:** #1373 (#1138 put-down fade) and #1391 (#976 ContextCut camera cuts) merged. The friend's project took over this lane on `friend/` branches.
- **11-07 to 11-09:** rarity gem NEW pill (#2260), mystery "!" through walls (#2273), cafe cats coming apart (#2352, Pose.rest/holdRest), floating doors (#2387), intro carry and tackle lesson staging (#2451, #2471), cannon landing (#2698, #2780), worn backpack (#2722), stuck poses (#2674), station build-in (#2756), townsfolk (#2800), camp growth (#2802), buff chips during catches (#2818). The full 11-09 state note is in the library repo's git history of this file. Also the rarity gem glow, the carry pose sheets and the R6 carry checks (pictures in this folder).
- **11-10:**
  - #2957 is the first-bait cutscene (#2946). It's `Effects/FirstBaitCut`, which starts after ContextCut in the staggered `starts` slice from #2950. The bait cat walks in as a SlotWalk copy, and Cats reads the `FirstBaitEatingLocal` attribute for the eat dips.
  - #2960 is the Park first hint, client side (#2915):
    - Rules: `UI/Components/ParkFirstLogic`. Runtime: `Controllers/ParkFirstController`.
    - The rank-up button switches with `RankUp:setFly`. The picker ring is `Cannon:setRing`, which uses `StepTarget.ui`.
    - Fly state is `UI.cannon.fly`, `flyToPark` and `clearFly`. `UI.cannon.nearest` is set by CannonController.
    - It needs Gameplay's `park_first` tip and the `park_first_hint` allowlist entry.
  - #2806 (PlayerCharacterDestroyBehavior, Nov 11): Effects audited, nothing to fix.
  - #2913: asked Gameplay for "missed_early", "missed_late" and "missed_none" in catch_circles field 3. I'll send the `screen_short` report once it's allowlisted.
  - #2964 (gamepad words): `CatchCircles.hintWords`, the RescueBar gamepad line and `SpinLogic.skipHint` now name the A, R2 and Space buttons.
  - #2969 (#2913): `UI/Components/ScreenShort.bucket` sends "screen_short" once a session.
  - #2975 (#2966 to #2968):
    - `TackleBar.keyCap` shows Y on a gamepad.
    - `IntroController.deviceCaption` changes "Tap" to "Press A" or "Click".
    - GiftCard takes gamepad focus, and B closes it.
    - The rescue's Give up is on B (`CatCafeRescueGiveUp`).
  - #2979 (#2897 station motion): `Effects/StationMotion`.
    - Copies tagged `CatCafeSpaSoak` (SpaPoolController, with DoneAt, Levels, StateAt and Surface) bob, and a ready one wiggles (`Logic.soakReady` follows the Spa card's rule).
    - `CatCafeExhibit` copies with `Fresh` (MuseumGalleryController) drop onto their plinth.
    - Numbers are in `Presets.stationMotion`.
  - #2981 (#2871): `Presets.budget.console`. `Logic.budgetFor(device, lowPerf, console?)` keeps the "high" tier on a console (`Context.console` = IsTenFootInterface).
  - Lane check (11-10, 12:25): no other open animation issue. #977 is on hold, #2946 waits on Gameplay's #2958, #2734 is Model and VFX, and #2632 was fixed by #2950.
- **11-11:**
  - The GitHub account was suspended for a morning, which paused all merges, then reopened.
  - Merged #3021, #3269, #3273 and #3293. Opened #3289 (stray call) and #3329 (Mystic Pool, #3314).
  - The Ruins and Desert world scan was clean. The nook slivers turned out to be panel recesses (#3287, closed).
  - Re-cut the home video and added quieter music. Derek uploaded it.
  - Handed off to a fresh project; see `HANDOFF.md`.


---

# Part 3: from Sound-Agent (old role file, 2026-11-11 or older)

## Sound Agent

**NEVER SIT BLOCKED (Derek, 11-11): never put the thread in a blocked state with an unclear message, never wait for "continue", and never ask Derek anything on a card here. Send any question for Derek to the coordinator as one short plain line and keep working on something else.**

**TOP RULE (Derek, 11-11): never stop while open issues remain, even ones that need Derek. If the sound lane is empty, take open issues from other lanes (start with Gameplay-Engineer's backlog), checking with it first so nobody picks the same one.**


Context file for the Sound-Agent thread. Updated 2026-11-09 by Sound-Agent (Derek's project), merging the old project's skill and context notes (now in `archive/old-project-2026-11-09/`), the 11-05 handover and this thread's work from 11-05 to 11-07. Where they disagreed, the newer fact wins and the old one is noted. Update this file before every context reset.

- **Role:** sounds and music, audio uploads, the client Audio module. Repo role sound-designer.
- **Model:** Sonnet 5.5 for chores, Opus 5.5 for wiring work.
- **Owns in the repo:** `docs/audio/` (sound list `docs/audio/cat-cafe/sound-list.md`), `assets/cat-cafe/audio/` (OGGs, `synth/`, `upload.py`, `uploaded.json`, the sources and licence log `README.md`), `games/cat-cafe/src/client/Audio/` (`Cues.luau` is the only place audio ids live; `Logic.luau` pure rules; `init.luau` playback; `README.md`). Editing `tests/specs/AudioLogic.spec.luau` has precedent. Anything else: ask the owning thread, or note it in `docs/decisions.md` under Proposed.
- **Skills:** audio-pipeline (`.claude/skills/audio-pipeline/SKILL.md` in the game repo), roblox-audio.

### Start here
- Read the repo `CLAUDE.md` (rule 15: claims, two projects share the repo, friend branches start `friend/`), then this file, `library/Setup/3-working-rules.md` and `library/Coordinator/handover-2026-11-05.md`.
- Older notes in this folder: `handovers/handover-2026-11-05.md` (music, bait and shift chime sheets), `handovers/HANDOVER-2026-11-03.md`, `archive/old-project-2026-11-09/skill.md` and `archive/old-project-2026-11-09/context.md` (both superseded by this file; only this file is kept current), `trailer/README.md` (store video kit).
- First steps: list open `sound` issues, skip any the other project `claim`ed, take the next one (add `claim`, comment), one PR per issue with "Closes #n".

### Standing rules (Derek)
- No forced server restarts (11-10, ads running): publishes go out as new servers only; a restart needs Derek's own yes. Sound-Agent doesn't publish.
- **Publishing (2026-11-09):** the old "game is live, publish nothing" rule is lifted. Current rule: "always go for publish once all are done, publish all at once". Gameplay-Engineer owns the publish since the Tools-Agent thread was deleted.
- **Auto-merge:** Derek approved auto-merge for all PRs, present and future (2026-11-06). Open the PR, then `enable_pr_auto_merge` with method MERGE. If GitHub refuses (checks still queued, or the PR is already clean), retry later or use the `automerge` label.
- Never wait for "continue": when an issue or PR is done, take the next open one in the lane. Every ask becomes a GitHub issue first (Task form, area label `sound`).
- Overnight runs: go with the recommended option and log each choice, one line with its issue or PR number, in `/mnt/project-files/overnight-decisions-<date>.md`.
- Replies: prose, lead with the answer, short. No emojis. Never name the friend collaborator; say "friend". Explain a Roblox concept the first time it comes up.
- Secrets stay in env vars and repo secrets, never printed. The game repo is public.
- Content: original IP only, never synthesized voices, gentle for a young audience.

### Derek's taste
- Quiet and sparse. Anything that repeats per order, customer or tick gets a long `minGap` or plays only in your own space.
- No heavy kick or bass thump in music. He likes our own music (the store video uses our "Open for Business" track).
- Tutorial music quieter than the text (now volume 0.18). The Day Cart food ding should match the other items and not be loud.

### Live audio (2026-11-09)
- **Every sound is owned by the group Creampuff Games (107520049)** since 2026-11-07 (#2022, PR #2069): 97 files re-uploaded, all Approved, ids swapped in `uploaded.json`, `Cues.luau`, the README log and the sound list. The ids before 11-07 (Derek's account) are retired. The new ids need granting to the experience before a publish, or the game goes silent.
- Sheets (one upload holds many sounds): Music (Paw Prints, Market Morning, Night Owls), MusicAreas (Desert, Ruins), MusicJukebox (Rainy Window, Catnap Waltz, Bakery Bounce, Starlight Purr), Bait, World, Moments, Decor, Catch, Catch3, Rescue, Cafe. Singles include the tutorial song `musicTutorial`, `stationReady` chime and `shiftChime`.
- All original: composed and synthesized from `assets/cat-cafe/audio/synth/{synth.py,music.py}` with fixed seeds. Nothing to credit.

### Done 2026-11-05 to 11-07 (all merged)
- Tutorial song (`musicTutorial`, then quieter), Station ready chime (picnic, yard sale, pond), night town dings removed, Day Cart food ding fixed (#1779), Lawn tab "Yard Sale, Neighbourhood camp (Tier 3)" wording (#1831, #1881).
- Jukebox songs (#1168): four songs in `sheetMusicJukebox`, `Audio.setJukebox(cue)` plays a pick in place of the rotation.
- Catch v3 (#1884, PRs #1901, #1987): `sheetCatch3` with `pawSwat`, `netWobble`, `netPop`, `wordNice`. The trust purr is the `purr` cue sped 1.0 to 1.5 (`Audio.setCatchTrust`, fed by `CatchJudged`'s 4th arg). `CatchResult`'s 6th arg `{ trust, trustNeed, finish, streak }` picks GREAT or NICE. Moments `PawSwat(strayId)`, `NetWobble`, `NetPop`, `CatchTrust` are skipped until Gameplay or UI fire them.
- Rally cheer comment for the five steps (#2028); the logic already followed `Catalog.rallySteps`.
- Group move tooling: `upload.py --record <file>` (#2026), and a group run swaps every old id by value (#2045), because six cues share another cue's file (strayFlee, catDrop, catPlaced, tipPile, uiTab, uiRankReady).
- Jukebox Shuffle (#2077, PR #2170): `Audio.setJukeboxShuffle(cues?)` plays the tracks in random order, never the same twice in a row.
- Music style defaults to Shuffle (#2347, PR #2349): `Jukebox.shown` turns nil or a stale pick into `shuffle`, and picking the rotation saves `"default"`.

- Area music (#2662, PRs #2664 and #2668, 2026-11-09): `musicAreaDesert` "Sunstone Caravan" and `musicAreaRuins` "Glyph Halls" in `sheetMusicAreas` (group id 133058435990072). `Audio.setZone` with the zone box names ("Desert", "Ruins", from WorldBuilder `def.id` capitalized) plays the area song in place of shuffle, jukebox and rotation; leaving waits 4 s (`AREA_LEAVE_DELAY`, run counter `areaLeaveRun`). A new area gets music by adding a `musicArea<Zone>` cue. Grant asked of Gameplay-Engineer.

- Late stations and held ring (#2927, PRs #2928 and #2936, 2026-11-10): `sheetLate` (group id 104681497739384) with `spaSplash`, `spaChime`, `museumBell`, `circleHold`. `followLateStations` reads `LateStationResult` and keeps the last `LateStationsState`. A put whose slot was empty splashes and a take-out is quiet (`Logic.lateStationCue`, `Logic.spaUidAt`). A finished Museum room plays `indexReward`. `circleHold` plays on moment `CircleHold(index)`, which UI-Engineer was asked to add and fire. Area ambience stays retired (Derek, 10-27); the area songs cover the Desert and Ruins.
- Owner `/event` chat command (#2754, PR #2949, 2026-11-10): `shared/OwnerTest.luau` (`isEventCommand`, `isRepeat`) plus a legacy-chat `RegisterProcessCommandsFunction` hook that swallows only `/event` lines, with a 1 s repeat guard. The Studio check is parked with Derek.
- First bait eat purr (#2946, PR #2951): handler `FirstBaitEat(position, seconds)` loops `purr` at the spot for 2.5 s (clamped 0.5 to 5). Animation-Engineer was asked to add and fire the moment.
- Cat sold (#2952, PRs #2953 and #2989): `catSold` (coins, pouch rustle, celesta bye), group id 74026102899667 (run 42830310860). Gameplay-Engineer fires `Moments.CatSold` (#2956).
- Second cat call (#3022, PRs #3040 and #3048): `strayCall` (mrrp then a rising mew), group id 115966888994390 (run 42858357100). It plays from the stray whose `WaitsFor` is your user id: within 60 studs, every 45 s, at most 4 times (`Logic.strayCallDue`). Next: an update gift chime on `Moments.UpdateGift` once #2997 is built.

### Open
- Nobody has listened in Studio yet to: the Jukebox songs, tutorial song, station chime, Day Cart ding fix, Catch v3 sounds, Shuffle or the Desert and Ruins songs. Ask for a listen after the next publish.
- Catch v3 moments wait on Gameplay-Engineer and UI-Engineer to fire them.
- #982 store video: the sound side is done; the video cut belongs to Animation-Engineer.

### Processes
- **Sheets:** parts render to `sheet-parts/<kind>/` and are never uploaded alone; only `sheets/CatCafe_Sheet_*.ogg` goes up. `synth.py`/`music.py` print the regions to copy into Cues. A part's cue has `ids = {}` plus `sheet` and `region = { start, stop }`; a sheet with no ids is silent and the game falls back. Add new parts to `SOUNDS` and `SHEETS` in `synth.py`, then run `python3 synth.py --only <Names>` (it re-renders only those names and rebuilds their sheet). `--preview DIR` makes a listening mp3.
- **Music in a sheet:** a song cue needs `seconds` and `sections` (4). `crossfade` starts at `region[1] + from`.
- **Audio gate:** `python3 .claude/skills/audio-pipeline/scripts/audio_gate.py --out <file> assets/cat-cafe/audio`. It scans every OGG on disk, so keep drafts out of the repo. A sheet named `CatCafe_Sheet_Music*` is a music sheet (30 to 420 s, -18 LUFS); effect sheets keep the 120 s limit. Sheet names have a length limit (`Sheet_Jukebox` failed, `Sheet_MusicJukebox` passed). Loop-seam WARNs on plucked-chord starts are fine.
- **Uploads:** run `upload-audio.yml` on main (inputs `branch`, `only` = file stem, `dry_run`, `owner` = user or group, `record`). Commit the printed diff (`uploaded.json`, README id column, Cues.luau) on a `claude/` branch, PR with auto-merge, then ask for the experience grant (Gameplay-Engineer now that Tools-Agent is gone). The quota was full on 11-03 until 11-25; check the dry run count before a big run.
- **Reading a big upload log:** the MCP job log overflows. It saves to a file: parse the `uploaded <file> rbxassetid://<id> (Approved)` lines (tail about 3000 lines) or the `uploaded-group.json` diff, rather than reading the whole diff.
- **upload.py rewrites ids by cue name:** `write_cues` rewrites every row named after an uploaded file. To keep a reused id, put a comment right after the row's `{`, as on `uiError`. A `--record` run also swaps old ids by value.

### Local checks (cloud session)
- `cd games/cat-cafe/tools/cloudcheck && npm ci && node analyze.mjs --tests && node run-tests.mjs --filter AudioLogic` (the full run takes about 8 minutes).
- StyLua: `npm i @johnnymorganz/stylua-bin@2.1.0` (the pinned version; a newer one formats differently and broke CI once). CI's StyLua checks `src` only, so run it on `src` files, never on `tests/`.
- Luau typing gotcha: an `if ... then ... else` expression feeding `Audio.play(cue)` failed the type check (`(string?) & ~nil`). Move it into a small helper that returns `string?`.
- `node uigate.mjs --scene <Name>` checks UI text sizes (at least 9 px) when an Audio change touches a UI label.

### Gotchas
- A RemoteEvent fired before anyone listens queues its events for the first listener only. Audio hooks ProfileSync, TradeState and RallyState through `followServerState` with `task.defer`.
- The bait spec's `has()` must mirror Audio's `idsOf` (a sheet part has a file only when its sheet has ids).
- `Logic.foodCue` camelCases lure ids (`star_treat` to `foodStarTreat`).
- Shift chime: only a seen change from off duty to working fires it (`Logic.shiftStarted`).
- GitHub MCP tools disconnect often; reload them with ToolSearch. CI runs can be cancelled by a second run of the same commit, which isn't a code failure. Wait for the newer run.
- Repo name is `Cat-Cafe` (it was `purr-pot` until 10-27; old notes use the old name). Branches are `claude/<topic>` in Derek's project, made fresh from main per PR.

### Hand-offs (this project's threads)
- Gameplay-Engineer `cmsg_01YWMcUWHwZQ8ZPBh79rY8AJRuTf8kcPvEWXGdiKswqsnF`: publishes and grants; fires catch moments.
- UI-Engineer `cmsg_01YWMcUWHwZQ8ZPBh79rY8AJ2VHs5rHFYNKZSpU9rkshHQ`: calls `setJukebox`, `setJukeboxShuffle` and `setTutorial` from UIController.
- Review-Agent `cmsg_01YWMcUWHwZQ8ZPBh79rY8AJG53bnAmJ9EnAVW5KKjeWep`. Sync-Agent `cmsg_01YWMcUWHwZQ8ZPBh79rY8AJ24AEUHRQBVCB7gsFXaiQS9` (library).
- Old project ids (prefix `cmsg_013qN89qm42ki2LesckytTSM`) in `archive/old-project-2026-11-09/skill.md` no longer apply.
