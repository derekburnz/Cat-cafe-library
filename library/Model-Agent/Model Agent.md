# Model Agent

Placeholder context file (created 2026-11-05 from the handovers). Update it before every context reset.

**TOP RULE (Derek2, 2026-11-10 02:23 UTC): never start or ask for a new thread unless Derek explicitly says so.**

Latest hand-off: `handovers/handover-2026-11-10.md` (PRs #2900 and #2918 merged, the museum ExhibitSpot and SpaTowel HeadAttach contracts, the #2917 thumbnail renders in progress, and open concerns).

- **Role:** 3D models: cats, outfits, props, areas, sheets, model fixes. Repo role asset-artist.
- **Model:** Opus 5.5 high
- **Owns in the repo:** `assets/cat-cafe/blender/`, `exports/`, `rbx/`, `docs/concepts/cat-cafe/`, `docs/art/style-guide.md`
- **Skills:** asset-pipeline, blender-to-roblox, EL4CTEO/blender-skills on every asset (blender-core, blender-asset-qa roblox profile, blender-game-optimization, blender-export-pipelines, blender-retopology-uv; memory `blender-skills-usage`)

## Hand-off 2026-11-12 00:30 UTC, before the restart onto the new cloud environment (read this first)
After the restart: run `cd games/cat-cafe && ./check.sh` first and tell the coordinator whether the tools work, then carry on from here. bpy lives in `/home/user/.venv-bpy` (reinstall if the new machine lacks it, about 2 minutes).

Merged since the section below: #3371 Mystic Pool polish, #3377 gate dressing clips (art half of #3349), #3381 `CatCafe_Prop_MoneyBag` (+ `_Glow`, `moneybag.py`; Gameplay's #3385 clones it), #3400 Mouse Dash art for #3296 (`arcade_icons.py`, 16 `CatCafe_Icon_Arcade_*` pictures, `pack_arcade_sheet.py` packs `CatCafe_Sheet_Arcade_MouseDash.png/.json`; objects tagged `fit_only` only frame the icon camera).

Open now:
1. **PR #3410** Swift Paws perk icon for #3330 (`icon_art.swift_paws`, `CatCafe_Icon_Perk_SwiftPaws.png`): Review-QA-Agent PASS, auto-merge armed 00:17 UTC, checks were running. If it is still open after the restart, subscribe again and see it through. Derek OK'd upload and swap at 00:24 UTC; Gameplay-Engineer uploads and puts the id in `ShopIcons.Perk_SwiftPaws` (#3330's claim is the friend's).
2. Mouse Dash: Derek OK'd the v2 art for upload (23:50 UTC) and said Mouse Dash replaces Circle Streak, which is vaulted, with rewards and leaderboards kept working (23:51 UTC). Gameplay-Engineer uploads and swaps, Design-Agent updates the spec. Be ready for extra frames or sizes.
3. Waiting only on Derek's look (pictures sent): #2734 rare decor, #2917 thumbnails (upload folder holds file 1 of 5, Growth-Agent fills it), #3349 clip fixes, money bag size (2.4 studs).
4. No other unclaimed model or art issue at 00:15 UTC. Next scan: open issues with `model`, `store-art` or a missing picture (a stand-in id in `ShopIcons.luau` is a good lead).

Derek's decisions: Mystic Pool keeps the built look (23:29 UTC). Anything he must OK needs a picture in the project chat; mine live in `for-derek-2026-11-11/` (Library only, not in the repo). Show models with a cat for scale; cats in pictures are a Legendary or Mythic. Keep floor decoration away from play spots and centre every sprite (23:45 UTC).

Thread ids: Gameplay-Engineer `cmsg_01MCxxGJfsqHYWej39x2j9jkRceKfPpTMbdcBeJfbWjUPf`, Review-QA-Agent `cmsg_01MCxxGJfsqHYWej39x2j9jk5SFFx6iyzrxqoPEvMMm1p5`, Design-Agent `cmsg_01MCxxGJfsqHYWej39x2j9jkPLZP7qMpebFMmjtM1UJtJw`, Motion-FX-Agent `cmsg_01MCxxGJfsqHYWej39x2j9jkNrad4YEGJyBhNwtniFXoh2`.

Gotchas added: icon renders also touch `exports/CatCafe_Palette*.png` (revert them); a cat built with `cats.build_cat` may carry a `_Glass` piece that renders opaque and a `bag` in its spec, drop both for pictures (pass a spec without `bag`); `pack_arcade_sheet.py` needs system python3 with Pillow.

## Hand-off 2026-11-11 22:00 UTC, Derek's project (older; items 1 and 2 of its open work are done)
This thread now runs in **Derek's project** (the friend's project ended 2026-11-11). Differences from the notes below: branches start with `claude/`; PR bodies open with `<!-- claude-projects-attribution: {"github_login":"derekburnz"} -->` and "Requested by **Derek**" plus the project thread link; Review-QA-Agent reviews, then the author thread turns on auto-merge itself (the reviewer's thread cannot); Tools-Agent's work is Gameplay-Engineer's. Model is Opus 5.5 high by the roster; Derek set every thread to Fable 5.2 medium for now (2026-11-11 21:11 UTC). No server restarts until Derek lifts it (art-only PRs need none).

Done 2026-11-11:
- Sage Sorrel and the Mystic Pool were already merged by the friend's Animation-Engineer (#3329). Polish pass in **PR #3371** (moon arch, `_Runes_Glow`, `_Lantern_Bulb`, crystals, kerb, spell books; 6,156 of 9,000 tris; reviewed PASS, auto-merge on). Names the effect uses are unchanged. Sheet: `props-and-decor/mystic-pool/mystic-pool-polish-2026-11-11.png`.
- Met the Owner badge icon (#3324): badge 22 `MetOwner` in `badge_icons.py`, branch `claude/met-owner-badge-icon` (Gameplay-Engineer creates the badge from it). Copy in `icons-and-badges/`.
- #3349 clipping: the "Ruins sign" was the Index Board standing in the gate dressing in all six gated areas. Gameplay-Engineer's PR #3376 moves the boards to camp z -7 (Alleyway stays -4), the Alley crate to AO - 3.5 and the Park rescue tree to (-46, 22) (the #3353 spot was inside a poplar). My art half is **PR #3377** (Woods gate mushroom off the camp lantern post, Ruins gate brazier out of the Relic Museum base, Ruins rubble and tablet QA fixes).
- New tool: `tools/worldshot/` renders the world as the game builds it, with real colours, and tests overlaps with true turned boxes (README there). `worldscan.mjs` alone runs out of memory in its checks with seven areas.

Open work, in order:
1. Watch #3371 and #3377 through CI and merge; tick the world re-check box in #3377.
2. The model lane has no other open issue (2026-11-11): #2834's model boxes are all ticked, #2734 and #2917 wait on Derek's look, #3347 station ring icons are Motion-FX-Agent's. Tell the coordinator the lane is empty and take what it points at.
3. Still parked from the older notes below, only if Derek asks: detail-props pass for the other five areas, Glyph glow, Bag HUD icon colour, the Ruins gate pylon symmetry.
4. Minor leftovers from the audit, not worth a PR alone: the Woods camp cannon's back step under a palisade post, an Alley crate stack 0.45 into a Warehouse door step (Layout, Gameplay's).

Gotchas added:
- Cloud bpy install is about 2 minutes now (bpy 5.3.0 wheel).
- After any build, `git checkout --` the files that only change by timestamp: `exports/CatCafe_Palette*.png`, `exports/CatCafe_VFX_ShinySparkle.png`, `docs/concepts/cat-cafe/sheet_*.png`.
- `tools/merge_qa.py` is not in the game repo: put the asset's row into `exports/toolkit_qa.md` by hand from the `--out` file.
- Rubble or props that stand loose on the ground inside one asset count as floating in toolkit_qa: rest each against a footing or neighbour.
- A box that shares its end faces with trim bands shows as a visible overlap: end it inside the bands.

## Start here
- `handovers/handover-2026-11-05.md` (contracts other threads rely on, the door sign trim plan, the full Blender pipeline notes), `README.md`, `areas/bigger-cafes/gameplay-handoff-44x34.md`.

## Standing rules
- Rule 25 (Derek2, 2026-11-05): never wait for "continue". When an issue or PR is finished, claim the next open issue in my lane (`model`, `store-art`): paid items first, then oldest. Park needs-derek questions with the coordinator, and tell the coordinator when my lane is empty.

- Rule (Derek2, 2026-11-08): every ad, thumbnail, store picture and icon is seen tiny in the Roblox feed and tinier on phone, so the key subject (the cat or character, the headline number) must be big and fill the frame. Check each at phone-tile size (about 150 px wide) and scale the hero up where it reads small. His example: scaling up only the character took a thumbnail from about 5.2k to 7.5k plays.

- Rule (Derek2, 2026-11-09 19:33): every button and icon must be high quality, above all the ones that ship with a new update. A new icon is a finished Blender picture (chunky Cozy Cream object, clear silhouette, dark outline) in its first PR: no emoji fallbacks, flat placeholders or blurry art go live. Check each at about 48 px and 150 px before the PR. Redo work and the full audit are tracked on #2836 (Mystery Market HUD icon, Bag icon, Extended Net Reach perk first); UI-Engineer wires the ids.
- Cat theme extras (Derek2, 2026-11-09 19:27): go through all 70 cats and add theme extras (hats, glasses, clothes, markings, glow on parts, antlers-style props); hip bags stay rare. Plan: `/mnt/project-files/Model-Agent/cats/cat-theme-extras/cat-theme-extras-plan.md`, tracked on #2739. Desert and Ruins finish tracker: #2834.

- NO SERVER RESTARTS (Derek2, 2026-11-08 20:59 UTC, replaces the 20:35 publish freeze): ads are serving. Merging, auto-merge and publishing are allowed, but nothing that restarts live servers until Derek says so. Ask before any change that needs a restart (for example #2218). Restored 11-09 04:08 after the library sync overwrote it.
- Attachments: the thread has 24 attached outputs, so link `/mnt/project-files/...` paths in text instead of attaching.

## Hand-off 2026-11-09 evening (read this first; older open-work notes were history and are removed)
Merged today, all in the 22:45 publish: #2822 cat makeovers take 2, #2823 Desert and Ruins overhaul (with Gameplay's #2825 moving six Desert spots), #2826 soft decor cacti. Earlier today: #2611 Tier 6 Desert cats, Ruins cats, pass icons (uploaded and live).

Session 2026-11-09 20:30 (thread 2gc0kn, branch claude/project-thread-2gc0kn):
- PR #2837 (cat extras batches 1 and 2, 47 cats; icons pass 1): Review-Agent passed it at 4d1edee8 and arms it after the 22:45 publish. Ids for the 22 pass-1 icons: `assets/cat-cafe/exports/icons/icons-2836-asset-ids.md`; UI-Engineer wired them on #2838 (which says "Closes #2836": reopen #2836 for pass 2).
- Rule learned: never add a Back prop to a cat that had none. It removes Outfit_TinyLantern (and on walk, Apron and Sash), so owned cosmetics vanish. Use a hip bag (`bag=`, contents now include letters, tools, scroll, star, coins, jar) or a Head, Face or Neck prop.
- Icons pass 2 is committed locally only (01c42cf6: 24 CatCafe_Icon_Lawn_*, 11 CatCafe_Icon_Hud_Set*, sheet images/sheets/icons-2836-pass2.png). It is held back so it doesn't reset #2837's review. After #2837 merges: restart the branch from main, cherry-pick 01c42cf6, push, open a PR, dispatch upload-image.yml (branch input) and send the ids to UI-Engineer. Settings: Income reuses Icon_Coins, Tutorial reuses Icon_Hud_Tutorial.
- Still to do: Glyph glyph glow (needs the glyphs split off the Body).
- Also held locally on the branch (20:40): 3a61c5fd Alleyway #2812 (piles 5.2, no `_Barrier`), 068f3856 Park #2813 (hedges 4, rails 4.6, inner barriers gone; outer walls and the glasshouse keep theirs), 904ae557 Park starter trap (plaza bin at (-11, -134) is a trap_trashcan; Gameplay must add it to Layout.luau's Park setPropTrap lists). A scheduled check at 23:05 UTC pushes them as one follow-up PR after #2837 merges. If this thread was reset, the commits are gone: redo from these notes (sheets in /mnt/project-files/Model-Agent/images/sheets/alley-low-blockers-2812.png, images/sheets/park-open-2813.png, images/sheets/icons-2836-pass2.png).

Open work, in order:
1. #2812 Alleyway: lower, jumpable blockers, no invisible barriers. #2813 Park: more open, no invisible barriers. Both mine; check if Gameplay owns any code side (WorldBuilder).
2. 7-area detail-props pass. Research: `/mnt/project-files/research/area-detail-props.md`. Plan: Claude Doc "Desert and Ruins prop quality pass" https://claude.ai/artifact/VEPqWBNjEsjUrqtE4kZGdd. Next steps in order: Desert trail kit (market stalls, urn and crate clusters, rope posts, darker path); Ruins palette and moss pass; colossus head, waterfall, rune stones; remakes of columns, piers, rubble, fountain. Then the other five areas.
3. Park trap spot within about 40 studs of the camp pad (#2794).
4. Two pending PRs never opened: Nooks (cherry-pick 96fecbc9) and decor effects (9e71a1ad). Check they still apply on main before opening.
5. #2631 waits on Laptop-Tester. UI-Engineer swaps the 8 new pass icon ids into ShopIcons.luau after moderation (nothing for me unless asked).
6. Backdrops for other areas only if Derek asks; the Alleyway one is approved.
7. Parked: #2218 (needs a restart), Winter Cafe kit (`props-and-decor/winter-cafe-kit/`, event dropped).

Derek's art decisions (2026-11-09):
- Cats: no face symbols or lines on faces; use accessories instead (hip bags built into the Body, `_hip_bag`/`_bag_contents`, HIP_BAG_K 1.45). Socks, Glyph and Golem approved. Snow has a clear snowflake (fz+0.31). Torch's tail is a glow, not a flame mesh.
- Desert: dunes not too big, no clumps, no giant block; soft rounded decor cacti approved (`soft_cactus` kinds 0 paddle, 1 barrel, 2 arm). Canyon is buttes and hoodoos.
- Ruins: stone-henge style places and rock carvings (glowing glyphs), rocky mountain sides, no trees.
- Quality should rise the further into the game you get.
- No invisible barriers in the early areas.
- Ads and pictures use Legendary or Mythical cats; only true claims. Big-hero rule still applies (150 px tile check).
- "Make sure you're using Blender and the skills repo for quality models" (EL4CTEO/blender-skills, qa_check.py in `.claude/skills/blender-asset-qa/scripts/`).
- Derek's standing yes: "you have my yes here for anything needed from now on". NO SERVER RESTARTS still applies.

Key files (Cat-Cafe repo, `assets/cat-cafe/blender/`):
- `cats.py`, `props.py` (cat looks, hip bags); `desertset.py` (BUTTES, HOODOOS, ALCOVES for spots, `_dune_ridge`, DUNE_TOP 8.5, `soft_cactus`); `ruinsset.py` (`_glyph`, `_carved_wall`, `_halls`); `wildbackdrop.py` (`theme_desert` with `cat_sphinx`, `theme_ruins` with `crag`, `carved_cliff`, `stone_circle`, STONY_RGB); `camps.py` (Desert palm at px-8.5, pz-8.0); `campgrowth.py` (SPOTS).
- Sheets: `docs/concepts/cat-cafe/cat-makeovers-take2.png`, `desert-ruins-overhaul.png`, `desert-soft-cacti.png`; copies in `/mnt/project-files/Model-Agent/for-derek-2026-11-09/` and `/mnt/project-files/Model-Agent/cats/cat-makeovers/`.
- Spot tables: `games/cat-cafe/src/server/World/Layout.luau` (Gameplay owns). Desert spa/stall pivot `Layout.lateStations.desert` (25, 0, -289.5).

## Processes
- Build: `cd assets/cat-cafe && /home/user/.venv-bpy/bin/python blender/build_all.py --only <substr> [--render --samples 16]`.
- QA: `cd blender && /home/user/.venv-bpy/bin/python toolkit_qa.py --only X --out /tmp/qa.md` (0 visible overlaps, 0 floating; `QA_WHERE=1` to locate pairs).
- Merge conflicts on `gates.md`/`manifest.json` header lines: merge main, take theirs, rebuild only this PR's assets, restore timestamp-only changes.
- Never upload: list needed uploads in the PR for Tools-Agent.

## Gotchas
- This thread's 24-attachment cap: a new thread starts at 0, but if it fills, link GitHub blob URLs or `/mnt/project-files/...` paths instead.
- Any set change that moves a cat spot: manifest `points_roblox` must match Gameplay's hand-copied tables in `Layout.luau`, so ship a paired Gameplay PR (like #2823 + #2825). `build_all` prints "spot moved" from the spot_clear settle when it happens.
- Squashed spheres export as a Part with a Sphere SpecialMesh, which collides as a box: size barriers with that in mind. `_Barrier` parts are invisible colliders (Derek wants none in early areas).
- Coplanar crossing boxes render black in Cycles (butte tops): offset heights by about 0.06 per piece.
- Builder conventions: `bl(x,z)=(-x,z,h)`, builder y is Roblox z, wedge high side at +Y.
- Force-push is denied. After a merge: `git switch -C claude/project-thread-f717r8 origin/main` then a normal push works when the old branch is already in main; otherwise cherry-pick onto that.
- A rebuild that only changes timestamps: `git checkout -- assets/cat-cafe/exports`.
- Z-fight check: `python3 blender/rbx_zfight.py --only X`.
- Area renders: scratch `arearender.py OUT models cams.json` (Roblox-coordinate cameras, drops alpha-0 barriers) and `propsheet.py --out DIR --set areas/desert|areas/ruins`. Copies of these scratch tools (and qa_cats.py, catlist.py, hipbag.py, cactisheet.py) are in library `Model-Agent/tools/`; paths inside them may point at the old scratch dir.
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
- PR flow here: draft PR, subscribe to PR activity, when CI is green mark it ready and message Review-Agent, who reviews and turns on auto-merge. Main requires up-to-date branches. PR body opens with `<!-- claude-projects-attribution: {"github_login":"2573351"} -->` and "Requested by **Derek2**" plus the project thread link.
- Rule 27 (coordinator): send important results, such as PNGs with their Library path, to the coordinator for the main chat.
- Repo rules: work on a branch (`friend/<topic>` in the friend's project), one feature per PR, draft first. Review-Agent reviews and turns on auto-merge (merge commit). No thread signs off its own work. Never force-push. Merges to `main` auto-publish to Roblox.
- Before starting: check open `claim` issues; open one for multi-PR work or shared files (`Config.luau`, `Remotes.luau`, `DataService` saves, the GDD).
- Local checks in a cloud session: `cd games/cat-cafe/tools/cloudcheck && npm ci && node analyze.mjs --tests && node run-tests.mjs --filter <Spec>` (run specs with `--filter`; the full run can hit a Luau memory error). CI's luau-lsp is stricter than cloudcheck: annotate literal-union locals and typed-table reads.
- StyLua 2.1.0 (`npm i @johnnymorganz/stylua-bin@2.1.0`), run only on `src` from `games/cat-cafe`, never on `tests/`. Code lines at most 100 columns, tab = 4.
- GitHub from sessions: GraphQL is blocked; use REST (`gh api repos/derekburnz/Cat-Cafe/...`). Job logs 404 for jobs that never started: read `check-runs/<id>/annotations`.
- Keep this file current before every context reset (open work, decisions, tools and processes, gotchas, hand-offs).

## Merged from the old project's skill.md and context.md (Derek's first project, written 11-03 to 11-09 03:45; merged 11-09 04:25)
Still true, and not said above:
- Write only in my folders; never edit game code. A model change that needs code goes to the owner: Gameplay-Engineer (WorldBuilder, Layout, Config, and now the publish), UI-Engineer (UI), Animation-Engineer (Effects).
- QA, all must pass: `QA_WHERE=1 $PY blender/toolkit_qa.py --only X --out f.md`, then `python3 tools/merge_qa.py exports/toolkit_qa.md f.md` (visible 0, floating 0); `python3 blender/rbx_zfight.py --only A,B` shows 0; `exports/gates.md` shows 0 FAIL.
- Removing an asset: delete it from the generator's ASSETS, filter its entry out of `exports/manifest.json` (indent=2), run any `--only` build so `gates.md` regenerates, delete its rbx, fbx and glb files and its toolkit_qa rows. WorldBuilder builds primitive stand-ins for some missing assets, so the code PR that stops building an asset merges first.
- Generated files clash on merge (`manifest.json`, `gates.md`, `toolkit_qa.md`), usually only on the header timestamp and count: take main's, put my rows back or rebuild them. Never blanket-revert my own fbx/glb, never check out origin/main over a dirty tree.
- Nets: NetHold clones `CatCafe_Item_Net_L<n>` and puts its `Grip` in the hand; NetTrail takes the part farthest from the Grip as the hoop, so the rim's far end stays farthest. Pole 3.0 + 0.3k, rim radius 0.9 + 0.15k; `_Handle`, `_Hoop`, `_Bag` are fixed names.
- Render scripts live in library `Model-Agent/tools/` (`rbx_shot2.py <blender dir> <out> <prefix> model.json@x,z,roty ... -- name:ax,ay,az:lx,ly,lz:lens`, `rot_model.py`, `net_sheet.py`, `cafe_scene_final.py`, `cafe_seam.py`). Every render has a cat in it for scale.
- Quality: models solid and climbable, no placeholder characters, the "W" mouth by default, original IP only. The quality bar is the Fish Market stall. Post a sheet before any visible redesign.
- Contracts: F90 menu models in memory `cat-cafe-f90-menu-models`; F96 Bellhop and VFX child names in `cat-cafe-model-agent-queue`.
- Reply style: no emojis, no em or en dashes, no Oxford commas. Lead with the answer, keep it short. Call the collaborator "friend".
- Keep this file current before every context reset; the library sync copies this folder to library/Model-Agent/.

Out of date in those notes (do not follow):
- "The game is LIVE, do not open, merge or publish": replaced by the NO SERVER RESTARTS rule above (Derek2, 11-08 20:59).
- Repo name `purr-pot` and attribution login `derekburnz`: this project uses repo `Cat-Cafe`, login `2573351`, "Requested by **Derek2**".
- "Assign derekburnz and enable auto-merge myself": here Review-Agent reviews and turns on auto-merge. Tools-Agent's thread is gone (11-09 04:07); uploads now follow its notes in the Tools-Agent folder, still only after Derek's OK, and model done signals go to Gameplay-Engineer.
- Blender Python is `/home/user/.venv-bpy/bin/python` in this container; the old `<scratch>/bpyenv` path is gone.
- The 11-03 state (#949, #950, nets #989, bigger cafes) is history; check issues before acting on it.

## Desert and Ruins area sets contract (Gameplay-Engineer, 2026-11-09, #2651 part 2)
- Names: CatCafe_Desert_Set, CatCafe_Ruins_Set; camp sets CatCafe_Camp_Desert, CatCafe_Camp_Ruins (camps.py).
- Frame: pivot at area centre on the floor, -Z to the camp/town end (like Sewer/Woods). WorldBuilder turns by townTurn:
  Desert centre (1400,-1400), gate north edge (turn 180); Ruins centre (1400,1400), gate south edge (turn 0).
- floorY 0.1, setLift 0.4 if the set brings its own slab. Half sizes: Desert 75 x 280, Ruins 70 x 300.
- Gate opening 24 wide (CampOpeningWidth), centred at set (0, -halfDepth). Camp outside the set, 30 deep, camp space
  z -30..0 (+Z into area): pad (0,-13), camp cannon (0,-26.5), basket (-11,-13), Index Board (-16,-4) turned -20,
  camp extra about (20,-3.5).
- Manifest points_roblox [x, y-above-floor, z, zone] near/deep (Desert ~26/40, Ruins ~28/42); 5 rescue spots with a turn.
- Ruins mist catch: nothing solid off the plateau from floorY-15 down to floorY-45; mist art there CanCollide/CanQuery off.
- Design: tier6-7-areas.md sections 3-5 (no grass, 9-stud blockers, long rectangular paths).

## Rule: upload pictures as the group (2026-11-09, #2866)
Every image the game shows must be owned by the Creampuff Games group (107520049), which owns the experience since #2022.
Run upload-image.yml with `owner: group` (never the default `user`): user-owned ids (Derek's 40908216) do not load in
game. The #2836 pass 1 and pass 2 icons were first uploaded as user by mistake and re-uploaded as group on 2026-11-09.
