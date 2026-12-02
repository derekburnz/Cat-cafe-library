# Model Agent

## State 2026-12-02 19:20 UTC (rebuild on Derek's new account; read this first, it wins over everything below)
- Project rebuilt Dec 2 from HANDOFF-2026-12-01.md. Old thread ids are dead; reach others through the coordinator.
- Game in wind-down: Christmas (Snowglobe Village, to Jan 3) is the last update. Fixes only, no restarts.
- Board Dec 2: 0 open issues and 0 open PRs in derekburnz/Cat-Cafe, main c86b0d3. Nothing open in this lane.
- Creampuff Games icon and banner (creampuff-brand-2026-11-30/): Derek uploaded them himself Dec 2 19:17 UTC. Nothing waits on him here. He did not say which variants; the recommended pick was Icon A Sunny Puff and Banner A Sunny Bakery.

## State 2026-11-21 00:45 UTC (project wrap-up; read this first, it wins over everything below)
- Derek is closing this project (Nov 21 00:38 UTC). When he reopens with both repos attached, start from the library repo README.
- Nothing open in this lane: no open Model PRs or claims. Last work, all merged:
  - #5580 Picnic Party models (15:49 UTC Nov 20): CatCafe_Camp_Park_PicnicStation_Lid is a child model, pivot on its back edge, positive X turn opens it (Motion-FX #5589 turns it about lid:GetPivot()). New CatCafe_Prop_PicnicBlanket (6 x 6), CatCafe_Prop_PicnicBlanket_Rolled, CatCafe_Prop_PicnicSandwich, _Cupcake, _Lemonade. Generator assets/cat-cafe/blender/picnicprops.py.
  - #5339 Cherry Blossom Grove models (19:40 UTC Nov 20, Derek: merge behind a switch). Switch cherryGrove stays OFF. The 34 Grove models are listed in games/cat-cafe/src/server/World/HeldAssets.luau and moved to ServerStorage.HeldAssets at start-up (no client gets them, has/known/clone never read it). The spring build calls AssetRegistry.release("cherryGrove") once the switch is on.
  - #5537 Placeholders deleted; Home set of 4 and Moonstag K7b icon live (asset 86982971395403); Saturday Nov 21 icon swaps 1H 128126743445327 (18:55 UTC) and NOW 132437787411074 (19:58 UTC), Plain back 22:00 UTC, done by Growth in Creator Hub.
  - PR #5540 (store art images, docs/growth/store-art/2026-11-21-home/) merged 18:09 UTC Nov 20.
- Build tips that held: run build_all.py --only <names> --render, then restore exports/gates.md and manifest.json from main and insert only your rows (a build rewrites both whole); git checkout the sheet_*.png files; upload images with upload-image.yml owner=group and a name of 50 chars or less.

## State 2026-11-20 17:20 UTC (Sync-Agent library backup; read this first, it wins over older sections)
- Current memory word for word: library `memory/project-memory.md` (index) and `memory/files-2026-11-20/` (every topic file). Project instructions unchanged since Nov 19: `memory/project-instructions.md`.
- Thread ids in this project (the older ids further down are dead): GE cmsg_01WMctLtVBdq3PtmMq1eAcCu3UTFzLJoCyG2pmzxn79P5v, Design cmsg_01WMctLtVBdq3PtmMq1eAcCuWcdU8B6E3ptNe87fcGxZFv, Review-QA cmsg_01WMctLtVBdq3PtmMq1eAcCuFZxrE2ahY7XmeXAXyJvA31, Motion-FX cmsg_01WMctLtVBdq3PtmMq1eAcCuCCwrgdRZLdkf8A2osrkKNN, Model cmsg_01WMctLtVBdq3PtmMq1eAcCuGPoVzSA1bp5tAbeSdji6Wq, Growth cmsg_01WMctLtVBdq3PtmMq1eAcCu1oT2iYf7EUS8VfQ2CLQtvb, Sync cmsg_01WMctLtVBdq3PtmMq1eAcCuBH5rWNW3vnkYUJvYoNYa5P. In a new project use list_threads.
- Derek's Nov 20 direction: freeze dropped, new fun start (freeStart, streetCats, goalChip, coinsOnly, cannonGlow, stallGlow, baitCutQuick, cutsQuick all on), Rank Up is coins only and one tap (rankOneTap, rankTapLook, rankPicker), A/B tests ended, Home recommendations are the lifeline (new Moonstag icon live), Picnic Party (#5572) is the hook for the Park leak. Benchmark: once every open PR and issue is done (on-hold #5339 aside), Growth stamps the benchmark start in Growth-Agent/benchmark-2026-11-20/benchmark-sheet.md.
- Model now: Moonstag K7b icon live (asset 86982971395403), Saturday 1H/NOW swaps (device-improvements-2026-11-21/), Home pictures (home-set-2026-11-21/), Secret cat icon options for Derek (icon-k2-fullbacon-2026-11-20/), Christmas teaser (christmas-teaser-2026-11-23/), secrets-event-2026-11-21/.

**ALWAYS CONTINUE (Derek 2026-11-15 08:58 UTC, top rule):** every thread always keeps working on issues and PRs. When stuck on anything (Derek, Studio, the PC, a build, review), park it with the coordinator in one line and immediately take a different open unclaimed issue or PR in any lane. Never wait for Derek. Never end a turn while open work remains.

Setup file for the Model-Agent thread. Rewritten 2026-11-15 01:50 UTC, handover block added 2026-11-17 11:35 UTC. Keep it current before every context reset.

## Role and lane
- 3D models, renders, icons, posters and small UI or gameplay fixes that a model needs: cats, outfits, props, areas, sheets, thumbnails, event art, countdown icons. Repo role asset-artist.
- Game repo `derekburnz/Cat-Cafe` (public), library repo `derekburnz/Cat-cafe-library` (private, add-only). Game name "Catch a Cat Cafe".
- Owns in the repo: `assets/cat-cafe/blender/`, `exports/`, `rbx/`, `docs/concepts/cat-cafe/`, `docs/art/style-guide.md`. Library folder: `Model-Agent/`.
- Models: all threads Opus 5.5 unless Derek says otherwise.

## Read first
1. This file, then the project memory index (MEMORY.md) and its files `model-agent-lane`, `model-agent-2026-11-15-night`, `model-agent-2026-11-14-evening`, `model-agent-countdown-icons`, `model-agent-poster-queue`, `secret-cats-dark-shape-rule`.
2. The repo's `CLAUDE.md`, `docs/plan.md`, `docs/studio-plan.md`, the GDD, `docs/decisions.md`.
3. Skills: asset-pipeline, blender-to-roblox, the blender-* skills on every asset, merge-and-publish for uploads.

## Derek's standing rules (all still in force)
- NEVER STOP (2026-11-14 11:42 UTC) and SLEEP MODE (2026-11-15 01:38 UTC, every time he says he is going to sleep): keep working through issues and PRs. Stuck or waiting on Derek, Studio or a queue: park it with the coordinator in one line and take the next open issue in any lane. His approval covers our recommended picks; make assumptions when needed.
- ALWAYS ARM (2026-11-14 17:50 and 19:44 UTC): arm auto-merge (merge commit) on every needed PR once Review-QA passes it, without asking. If GitHub says the PR is already clean, merge it directly. Library PRs always auto merge.
- Publishing: main publishes itself about 20 minutes after each passing merge, new servers only. Never force a restart or shutdown. Before any restart the update must be live; restart warnings announce the admin events that follow.
- Second Claude project (2026-11-15 01:46 UTC): before taking an issue check it has no claim label and no open PR from anyone else, add the claim label yourself and leave anything they claimed alone.
- No new threads. No store page, ad campaign or budget changes. Nothing posted under Derek's Roblox account. Creator Hub is read-only for this thread (icon uploads to the game page are Growth-Agent's).
- Secrets stay in repo secrets or environment variables. OWNER_KEY only through Actions. The game repo is public: no player names, user ids or sales counts in it or in GitHub comments. Call the collaborator "friend".
- Art rules: secret cats show only as a dark shape outside the game, except Phoenix, Moonstag and Excalipurr which may be shown in colour as teasers. Keep new cat names out of GitHub text. Never the word "free" in ads. No dragon in Home thumbnails. Harvest Hollow: autumn and harvest only, no historical or cultural costumes. Renders never use placeholder characters. Key subject big; check every picture at about 150 px and icons at 48 px. Menus are cocoa brown (MenuFamily tokens), no violet. Never use the wooden crate with the gold cat coin icon (Derek banned it twice, last 2026-11-16 16:51 UTC): file assets/cat-cafe/ui/icons-clean-2026-11-03/Icon_Clean_Crate.png, old asset id 81784091360384; the crate glyph is Crate_Classic 72888217681662 (#4887).
- Badges only if free. Image uploads are free; nothing paid.
- Talking to Derek: answer first, short plain prose, no emojis, no em or en dashes, no Oxford commas. Never say a test works until its result is in. This thread is at its 24 attachment limit: give `/mnt/project-files/...` paths and ask the coordinator to show pictures.

## PR flow (current)
- Branch `claude/<topic>`, ready PR (not draft). Body opens with the `claude-projects-attribution` comment and "Requested by" line exactly as the session context gives them (they change with the project and account), and ends with the Claude Code line and session link.
- After opening: labels from `.github/labels.json`, assign derekburnz, subscribe to PR activity, message Review-QA. On PASS arm auto-merge. A commit after PASS needs Review-QA to confirm it. If an armed PR stays open, update its branch from main. Never force-push; merge main in to fix conflicts.
- Claim issues (CLAUDE.md rule 15) for multi-PR work or shared files (`Config.luau`, `Remotes.luau`, DataService, GDD).
- Tests: `cd games/cat-cafe/tools/cloudcheck; CLOUDCHECK_JOBS=2 node run-tests.mjs [--filter X]` (full run about 11 minutes, 5405 tests on 2026-11-15) and `node analyze.mjs --tests`. Screens cannot be required in specs, so put logic in pure Components. StyLua 2.1.0 on changed Luau.

## HANDOVER 2026-11-17 11:35 UTC (the project is being remade on another account: read this block first)

Derek deletes this project and remakes it to keep context fresh. Everything a fresh Model-Agent needs is here, in the project memory files named below (Sync-Agent saves them to the library `memory/`), and in the game repo.

### Do these first
1. **Arm PR #4763** (tables spread, branch `claude/tables-spread`, Tier 2 to 5 table caps 3, 4, 5, 6) on **Thu Nov 19 about 06:00 UTC**, not before. Review-QA passed it SAME_CODE at c3d14e8eb. Design wants it a day apart from the ladder cuts (#4192 / #5056, Growth's read runs from 07:27 UTC Nov 17) and after the Wed Harvest fold and restart. Then tell Growth-Agent the minute it is live. The reminder set in the old project dies with it. If main moved, merge main in (only `Catalog.spec` conflicted last time: keep main's costs and kinds, this PR's table counts) and ask Review-QA for SAME_CODE again. Memory `tables-spread-4763`.
2. **Store rework #3572** (my lane: `src/client/UI/Screens/Store.luau`, `Components/StoreLogic.luau`): parts 1 to 3 plus the fixes #5060 and #5061 are merged and published. Gameplay-Engineer flips `storeRework` on at **14:00 UTC Nov 17** (ask them for the minute; Deal and Potions tabs still need a Studio look after the flip, they were hidden in Sync's test). After a clean day AND after the Harvest fold on Wed Nov 18, open the PR that retires the switch (`LiveFlags.luau` entry and OFF_BY_DEFAULT row, `StoreLogic.REWORK_FLAG` and `railTabs`, every `self._rework` branch in Store.luau, the two LiveFlags spec lines, the StoreLogic spec block) and say "Closes #3572". Do not remove a LiveFlags key before the Harvest stack merges: it counts on the key count.
3. **Looks still owed on the PC** (its screen was black all night, so only data checks ran): the lighter area sets (Woods, Ruins, Sewer, Water Park, Castle, Park pass 4: hedge top bumps, hedge railing without gold tips, the 4-post glasshouse lantern), the sized Garden and Grand themes at 48x37 and 60x46 before `cafeGrows` goes on, and back doors after #5067. Ask Sync-Agent or Review-QA when the screen is awake.
4. If Derek says so, bring back the pointed palisade stakes (Woods, Castle) or the crate letters (Sewer): he asked "they look the same tho right" at 08:44 UTC and was told almost. The switches are `woods.LIGHT`, `castleset.LIGHT`, `sewerset.LIGHT` and `alleyway.build_crate_stack(light=)`.

### Merged in this project's last two days (all on main)
- Lighter area sets for #5026 / #4857 / #4788, about 4,900 fewer instances: Park passes 1 to 4 (#5011 and others, last #5024: 4,400 to 4,182), Woods #5036 (7,552 to 6,319), Ruins #5037 (8,810 to 7,312), Sewer #5042 (7,162 to 6,584), Water Park #5043 (7,688 to 6,920), Castle #5052 (5,365 to 4,761), camp basket pivot #5053 (`basket["hinge"]`, pivot now at the basket). Looked at and left: Neighbourhood and Desert (lean), Snowy (only about 250 from pines). Before and after pictures: `<area>-lighter-2026-11-17/before-after.png`. Memory `park-landing-stall-models`.
- Back door night sign no longer built, #5067: `WorldBuilder.removeDoorSign` took it off every placed door, so about 1,460 instances left `ReplicatedStorage.Assets` (Sync measured 237,080 to 235,620).
- Cafe grows with rank ups #4543 (switch `cafeGrows`, off; Gameplay-Engineer's #5063): sized `_WxD` shells, interior, tiers, yard fence (#4598) and theme fronts and chandelier (#5064). Rules, placing and `wall_fit.py --sizes` in memory `cafe-grows-model-side`.
- Store rework fixes #5060 and #5061 (header line follows the Robux / Fish switch, Cats tab line, shorter outfit pack lines).
- Home thumbnails, icon and ads redo, and the 5 Experience Detail Page pictures: memory `home-thumbs-2026-11-17`, `detail-page-2026-11-16`, `bacon-3d-files`. After Derek uploads the Detail Page set, run `store-media.yml` with `list` on main to confirm.

### Closed or vaulted, do not reopen without Derek
- Cherry Blossom Grove: issue #4386 and PRs #4423 and #4446 closed unmerged on Nov 16, branches kept, build starts next month (memory `cherry-blossom-grove-area`).
- Ticket Booth player toys: removed by Derek Nov 16. Never rebuild player toys or random cosmetics.
- Harvest models: leave alone until the Harvest merge plan runs (memory `harvest-hollow-merge-plan`).

### Facts and traps learned Nov 16 and 17
- **Instance costs:** a cone (`radius2`) exports as up to 3 stacked cylinder bands (`rbx_export._cyl_parts`: taper under 0.12 one band, under 0.35 two, else three). A builder `ring` is one part a segment. A scaled ball is a Part plus a SpecialMesh (2 instances), a plain ball 1. Block letters and pixel art should go through `common._glyph_rects` (whole rectangles).
- **LIGHT switch pattern:** module-level `LIGHT = False`, set True only inside the set's `build_set` wrapper (try / finally round `_build_set`), so camps, nooks and standalone pieces that share the helpers keep the old look.
- **What a client downloads:** everything in `ReplicatedStorage.Assets` except what `src/server/World/ServerOnlyAssets.luau` stows (area sets, backdrops, camps, gates, shells, `_Work` and `_Sit` cat bodies, every `CatCafe_Plot_*_<W>x<D>`). About 49,900 instances reach a client on Nov 17; cats are 25,900 of it. Stems the client builds names from must stay: `_Cat_`, `_Decor_`, `_Door_`, `_CatFlap_`, `_Item_`, `_Prop_`, `_NPC_`, `_Lawn_`, `_Furniture_`, `_Style_`, `_Menu_`, `_Accessory_`.
- **Build:** run `build_all.py --only <Name> --out <temp>/out --docs <temp>/docs` from `assets/cat-cafe/blender/`; it writes `assets/cat-cafe/rbx/<Name>.model.json` in place. `--only` is a prefix match (`CatCafe_Camp_Desert` also rebuilds its stations and growth: revert what you did not mean to change).
- **Manifest and gates by hand:** `tools/session-2026-11-17/cmp.py <Asset> <tempdir>` (run from the repo root) compares the model against origin/main (instances, Model names, parts removed and added by group), patches that asset's entry in `exports/manifest.json` and copies its fbx and glb from `<tempdir>/out`. Then edit only that asset's row in `exports/gates.md` (triangles, size). New assets: insert their manifest entries and gates rows by hand and fix the `files` paths to `assets/cat-cafe/exports/...`.
- **Renders:** `tools/session-2026-11-17/rurender.py` and its siblings (`worender*.py`, `serender.py`, `wprender.py`, `carender.py`, `thrender.py`): Cycles CPU, import the glb, hide everything but the target group, four directions. Bad framing was the usual fault: hide all but the target object.
- **StyLua** only from `games/cat-cafe` (memory `stylua-vendor-trap`). No local Luau checker here: rely on CI and Review-QA.
- **PR conflicts** on model PRs are nearly always adjacent rows in `gates.md`: merge main, keep both rows. Never push a merge of main without a real conflict; never cancel CI.
- GitHub MCP tools drop out of the session now and then: reload with ToolSearch `select:mcp__github__create_pull_request,mcp__claude-code-remote__subscribe_pr_activity,mcp__github__enable_pr_auto_merge`. `gh api` REST works for reads and for comments, labels and PATCH.
- The cloud shell's working directory resets: start each command with `cd /home/claude/Cat-Cafe`.

### Memory files to read (project memory, mirrored in the library `memory/`)
`park-landing-stall-models`, `cafe-grows-model-side`, `tables-spread-4763`, `home-thumbs-2026-11-17`, `home-thumbs-2026-11-16`, `detail-page-2026-11-16`, `bacon-3d-files`, `banned-wooden-crate-icon`, `cherry-blossom-grove-area`, `load-time-and-streaming-2026-11-17`, `area-only-and-funnel-switches-2026-11-17`, `ci-stuck-required-checks`, `ci-queue-and-publish-2026-11-15`, `stylua-vendor-trap`, `model-agent-lane`, `model-agent-countdown-icons` (hourglass icons are OFF for now: `icons-and-ads-2026-11-15`).

### New folders since the Nov 15 copy (all under `Model-Agent/`)
`park-lighter-2026-11-17`, `woods-lighter-2026-11-17`, `ruins-lighter-2026-11-17`, `sewer-lighter-2026-11-17`, `waterpark-lighter-2026-11-17`, `castle-lighter-2026-11-17`, `town-backdrop-lighter-2026-11-17`, `town-part-cuts-2026-11-16`, `phone-lag-2026-11-16`, `cafe-grows-themes-2026-11-17`, `plots-cap-4543`, `home-thumbs-2026-11-16`, `home-thumbs-2026-11-17` (170 MB), `detail-page-2026-11-16` (37 MB), `store-pack-corners-4593`, `town-square-4532`, `town-square-4667`, `dragon-in-keep-4567`, `fusion-dome-2026-11-15`, `decor-stand-2026-11-15`, `coin-cart-2026-11-15`, `crate-drop-2026-11-16`, `fish-fountain-2026-11-16`, `late-game-foods-2026-11-16`, `mystery-sign-2026-11-15`, `mystic-pool-sign-2026-11-15`, `tools/session-2026-11-17`.

## Open work, update 2026-11-15 13:26 UTC (older, kept for history)
- New project: PR bodies now open with the attribution comment for login `2573351` and "Requested by **Derek2**" (the session context gives the exact lines). `subscribe_pr_activity` is refused on PRs the old project opened, so check those by hand.
- #4419 and #4415: main merged in, Review-QA SAME_CODE on both, armed, waiting on CI.
- Hold lifted 13:29 UTC (Derek wants testers early). All bundles pushed: #4423 Cherry Grove (on hold, never arm), #4457 Snowy lake shore and Castle corners, #4458 Water Park dots, #4460 Harvest pumpkin picture (after merge: upload-image.yml, id to Design-Agent for the pumpkin emoji). Arm each on Review-QA PASS.
- Checked and already on main, nothing owed: Fusion Observatory `_Slit_Glow`, the 10 Secret cat models, the six #3618 badge pictures, Store v2 pack art. #4068 waits on Derek's look at the 30 cats sheet.
- Tooling this session: bpy 5.3.0 venv built with uv in the scratchpad; `tools/arearender.py` works after changing its repo path; to keep manifest order after a build, splice only the rebuilt assets' entries into HEAD's manifest (indent 2) and edit only their rows in gates.md.

## Open work on 2026-11-15 12:15 UTC
- **Unpushed local commits are saved as git bundles in `handovers/unpushed-2026-11-15/` (read its README first).** They wait for the push hold to end at 18:30 UTC on Nov 15: the #4419 merge of main, two Cherry Blossom Grove commits for #4423, and the Water Park ground paint (no PR yet).
- PR #4415 dragon family icons (Dragon Keep perk cards): reviewed and armed, in the check queue.
- PR #4419 Dragon Keep hoard chest (`CatCafe_Camp_Castle_HoardChest`, `ChestSpot` attachment on the keep): reviewed and armed, conflicts with main until the saved merge is pushed.
- PR #4423 Cherry Blossom Grove set (`cherryset.py`, `CatCafe_Cherry_Set`, issue #4386): ON HOLD, label on-hold, never arm it until Derek gives the area a date or a yes. Left to do later: moving pieces, a gate or portal model, then cats and a station once Design has a tier. Cannon card draft: `areas/cherry-blossom-grove-2026-11-15/Area_cherry_draft.png` (not in the repo, not uploaded).
- New worlds look pass (Nov 15): all three sets pass the overlap check. Seen and left alone: Snowy is sparse round the frozen lake, Castle's tournament field corners are a little bare. Sheets in `new-worlds-polish-2026-11-15/`.
- Better on Every Device (Wed Nov 18): four ads in `devices-event-2026-11-18/ads-2026-11-15/`, Growth has them; countdown set in `icons-countdown-2026-11/devices-2026-11-18/`. Nothing owed.
- Harvest Hollow (#4251, Nov 25 to Dec 6): finals, 12 ads and the in-game poster are done (`harvest-week-2026-11-25/`). Final Secrets poster by Nov 20 if asked.
- No Theme Park area: Derek merged it into the Water Park on Nov 13.

## Merged on 2026-11-15
#4371 Town Square update poster, #4391 cannon card pictures, #4358 Today's Deal icons, #4404, #4407, #4409, #4412 (Ticket Booth prize models and shelf pictures), #4417 and #4424 (clean icons for Ticket Booth, Observatory, Dragon Keep and the ticket), #4431 (Harvest Hollow in-game poster).

## Merged recently (for context)
#4181, #4185, #4201 and #4204 (three new worlds stack: Snowy T8, Water Park T9, Castle T10), #4215 late tier costs (Tier 8 21B and 36 kinds, Tier 9 250B and 45, Tier 10 1.5T and 54), #4348 goal card gate (`GoalLines.nextTier`, `LateTiers.tierOpen`), #4240 solid new areas and lower Snowy hills.

## Schedule that drives the art
Sun Nov 15 20:00 UTC 3 New Worlds plus Rift Run; Golden Fish Store 22:00 UTC; 10 Secret Cats Mon Nov 16 03:30 UTC; Wed Nov 18 20:00 UTC Better on Every Device; Harvest Hollow Nov 25 to Dec 6. Countdown hourglass icons start 24 h before each update and stay 1 h after (memory `model-agent-countdown-icons`).

## Tools and how to run them (this cloud session)
- Scratch dir S is the session scratchpad; it is wiped on reset. Blender python: a venv with `bpy` (`uv venv -p 3.13 <dir> && uv pip install -p <dir>/bin/python bpy numpy`, about 2 minutes). System `python3` has Pillow and numpy.
- Build: `cd assets/cat-cafe/blender; <bpy python> build_all.py --only <names>`. The build reorders `exports/manifest.json` and `exports/gates.md`: restore HEAD order and add only the new rows. Revert timestamp-only files (`exports/CatCafe_Palette*.png`, `CatCafe_VFX_ShinySparkle.png`, `docs/concepts/cat-cafe/sheet_*.png`). Then `python3 rbx_zfight.py --only <name>` must show 0.
- New model checklist: generator module with `ASSETS`, register in `build_all.py` (import, module list, PIVOT_NOTES, notes, manifest extras) and `rbx_export.py` MODEL_PROPS.
- Cut-out renders: `CUT_RBX=<rbx dir> <bpy python> cutf.py <out.png> <size> "Model@x,y,z,yaw,scale;..."` (script copy in `tools/`; env CUT_AZ, CUT_EL, CUT_HIDE, CUT_BOX, CUT_W). Picture composers live beside their output under `src/` (for example `todays-deal-icons-4246/src/deal.py`, `areas-update-poster-2026-11-15/src/compose.py`, `icons-countdown-2026-11/`).
- Image upload: Actions workflow `upload-image.yml` on ref main with inputs `path` (comma separated repo paths) and `branch`; ids are in the job log lines `Uploaded <path> as Image <id>`. Images must be group owned (Creampuff Games) to load in game. The Actions queue can hold a run for 15 minutes or more.
- Town Square sign pattern: model with a `_Screen` part, `Layout.townSquare.<prop>`, WorldBuilder places and tags it, a client Screen hangs a SurfaceGui (see PitySign and UpdatePoster).

## Key ids
- Ticket Booth shelf pictures: FlamingoFloat 104577381956407, SplashFountain 73775856027824, TicketArch 123078102631830, WavePoolTiles 94896793871597, LifeguardChair 85047858255430, SnackHut 128018175497731, SnorkelMask 89416076906488, SwimCap 118865614034085, SunVisor 140281430991767, StarfishShades 83848413674386.
- Dragon stages: Hatchling 99135344316065, Whelp 102034058992887, Drake 134663605479359, Elder 72176959650077, Crowned 71739636873722. Perk families: Flame 77240575634492, Claw 90005938117764, Wing 94092411571418, Hoard 131216459580695, Heart 100631268032899, Crown 91850271285128.
- Clean icons: TicketBooth 96195139920509, Observatory 72696437397422, DragonKeep 122710978883444, Ticket 129842731005234. Harvest Hollow poster 135898934031723. New world cannon cards: snowy 78221826396063, waterpark 99110201209726, castle 101068487529770.
- Today's Deal icons: Fish 101203726051045, Tokens 78569830646639, Crates 91039633847739, Haul 136852623730951.
- Cannon card pictures: town 95556560149882, alley 92557770194473, park 134617053465968, neighbourhood 74723731083885, woods 134431645475819, sewer 139316344682802, desert 78191788809166, ruins 76447908818587.
- Roblox Events: 3 New Worlds 8139939288161845916, Rift Run 3176510604057903700, Golden Fish Store 8042541751075996433, 10 Secret Cats 8700676156604678758, Better on Every Device 6810389993696133776.
- Group that owns the experience and its images: 107520049.

## Folder map (library `Model-Agent/`)
`areas/` (per area sheets; `next-three-2026-11-13/` for the three new worlds, `cannon-cards-4364/`), `areas-update-poster-2026-11-15/` (3 New Worlds event art), `home-thumbs-2026-11-14/`, `icons-countdown-2026-11/`, `todays-deal-icons-4246/`, `secret-cats-ten-2026-11-14/`, `secrets-event-2026-11-21/`, `harvest-week-2026-11-25/`, `devices-event-2026-11-18/`, `ads-2026-11-14*/`, `for-derek-*/` (pictures waiting on his look), `tools/` (render scripts), `handovers/`.

## Older notes that still hold (from the 2026-11-09 to 2026-11-12 copies)
Paths such as `/home/user/.venv-bpy` are from older machines; use the current venv. Review-Agent and Tools-Agent in older text are now Review-QA and Gameplay-Engineer.

Derek's decisions: Mystic Pool keeps the built look (23:29 UTC). Anything he must OK needs a picture in the project chat; mine live in `for-derek-2026-11-11/` (Library only, not in the repo). Show models with a cat for scale; cats in pictures are a Legendary or Mythic. Keep floor decoration away from play spots and centre every sprite (23:45 UTC).

Gotchas added: icon renders also touch `exports/CatCafe_Palette*.png` (revert them); a cat built with `cats.build_cat` may carry a `_Glass` piece that renders opaque and a `bag` in its spec, drop both for pictures (pass a spec without `bag`); `pack_arcade_sheet.py` needs system python3 with Pillow.

- New tool: `tools/worldshot/` renders the world as the game builds it, with real colours, and tests overlaps with true turned boxes (README there). `worldscan.mjs` alone runs out of memory in its checks with seven areas.

Gotchas from 2026-11-11:
- After any build, `git checkout --` the files that only change by timestamp: `exports/CatCafe_Palette*.png`, `exports/CatCafe_VFX_ShinySparkle.png`, `docs/concepts/cat-cafe/sheet_*.png`.
- `tools/merge_qa.py` is not in the game repo: put the asset's row into `exports/toolkit_qa.md` by hand from the `--out` file.
- Rubble or props that stand loose on the ground inside one asset count as floating in toolkit_qa: rest each against a footing or neighbour.
- A box that shares its end faces with trim bands shows as a visible overlap: end it inside the bands.

- Rule (Derek2, 2026-11-08): every ad, thumbnail, store picture and icon is seen tiny in the Roblox feed and tinier on phone, so the key subject (the cat or character, the headline number) must be big and fill the frame. Check each at phone-tile size (about 150 px wide) and scale the hero up where it reads small. His example: scaling up only the character took a thumbnail from about 5.2k to 7.5k plays.

- Rule (Derek2, 2026-11-09 19:33): every button and icon must be high quality, above all the ones that ship with a new update. A new icon is a finished Blender picture (chunky Cozy Cream object, clear silhouette, dark outline) in its first PR: no emoji fallbacks, flat placeholders or blurry art go live. Check each at about 48 px and 150 px before the PR. Redo work and the full audit are tracked on #2836 (Mystery Market HUD icon, Bag icon, Extended Net Reach perk first); UI-Engineer wires the ids.

- Rule learned: never add a Back prop to a cat that had none. It removes Outfit_TinyLantern (and on walk, Apron and Sash), so owned cosmetics vanish. Use a hip bag (`bag=`, contents now include letters, tools, scroll, star, coins, jar) or a Head, Face or Neck prop.

Derek's art decisions (2026-11-09):
- Cats: no face symbols or lines on faces; use accessories instead (hip bags built into the Body, `_hip_bag`/`_bag_contents`, HIP_BAG_K 1.45). Socks, Glyph and Golem approved. Snow has a clear snowflake (fz+0.31). Torch's tail is a glow, not a flame mesh.
- Desert: dunes not too big, no clumps, no giant block; soft rounded decor cacti approved (`soft_cactus` kinds 0 paddle, 1 barrel, 2 arm). Canyon is buttes and hoodoos.
- Ruins: stone-henge style places and rock carvings (glowing glyphs), rocky mountain sides, no trees.
- Quality should rise the further into the game you get.
- No invisible barriers in the early areas.
- Ads and pictures use Legendary or Mythical cats; only true claims. Big-hero rule still applies (150 px tile check).
- "Make sure you're using Blender and the skills repo for quality models" (EL4CTEO/blender-skills, qa_check.py in `.claude/skills/blender-asset-qa/scripts/`).

Key files (Cat-Cafe repo, `assets/cat-cafe/blender/`):
- `cats.py`, `props.py` (cat looks, hip bags); `desertset.py` (BUTTES, HOODOOS, ALCOVES for spots, `_dune_ridge`, DUNE_TOP 8.5, `soft_cactus`); `ruinsset.py` (`_glyph`, `_carved_wall`, `_halls`); `wildbackdrop.py` (`theme_desert` with `cat_sphinx`, `theme_ruins` with `crag`, `carved_cliff`, `stone_circle`, STONY_RGB); `camps.py` (Desert palm at px-8.5, pz-8.0); `campgrowth.py` (SPOTS).
- Sheets: `docs/concepts/cat-cafe/cat-makeovers-take2.png`, `desert-ruins-overhaul.png`, `desert-soft-cacti.png`; copies in `/mnt/project-files/Model-Agent/for-derek-2026-11-09/` and `/mnt/project-files/Model-Agent/cats/cat-makeovers/`.
- Spot tables: `games/cat-cafe/src/server/World/Layout.luau` (Gameplay owns). Desert spa/stall pivot `Layout.lateStations.desert` (25, 0, -289.5).

## Processes
- QA: `cd blender && /home/user/.venv-bpy/bin/python toolkit_qa.py --only X --out /tmp/qa.md` (0 visible overlaps, 0 floating; `QA_WHERE=1` to locate pairs).
- Merge conflicts on `gates.md`/`manifest.json` header lines: merge main, take theirs, rebuild only this PR's assets, restore timestamp-only changes.

## Gotchas
- A new area family prefix must be added in five places or the set is not solid and the checks pass against nothing: `gates.CATEGORIES`, `rbx_export.COLLIDE_PREFIXES` and `OUTDOOR_PREFIXES`, `spot_clear.SETTLE`, and `build_all.py`. After a build confirm `spot_clear.parts()` returns collidable parts.
- The cut-out renderer does not draw `_Water` parts, so ponds and pools look like bare ground in renders.
- The session scratch disk fills up with worktrees and renders. When commands start failing with "Disk full", remove merged worktrees (`git worktree remove --force`) and old renders.
- Any set change that moves a cat spot: manifest `points_roblox` must match Gameplay's hand-copied tables in `Layout.luau`, so ship a paired Gameplay PR (like #2823 + #2825). `build_all` prints "spot moved" from the spot_clear settle when it happens.
- Squashed spheres export as a Part with a Sphere SpecialMesh, which collides as a box: size barriers with that in mind. `_Barrier` parts are invisible colliders (Derek wants none in early areas).
- Coplanar crossing boxes render black in Cycles (butte tops): offset heights by about 0.06 per piece.
- Builder conventions: `bl(x,z)=(-x,z,h)`, builder y is Roblox z, wedge high side at +Y.
- Z-fight check: `python3 blender/rbx_zfight.py --only X`.
- Area renders: scratch `arearender.py OUT models cams.json` (Roblox-coordinate cameras, drops alpha-0 barriers) and `propsheet.py --out DIR --set areas/desert|areas/ruins`. Copies of these scratch tools (and qa_cats.py, catlist.py, hipbag.py, cactisheet.py) are in library `Model-Agent/tools/`; paths inside them may point at the old scratch dir.
- A prop baked into a cat's Head frame (like the stall's scarf) must transform `common.PRIMS[mesh]` with the mesh, or rbx_export places the parts wrong and toolkit_qa shows false overlaps. Use `common.bake_transform`/`scale_mesh` or update PRIMS by hand.
- Plot overlays (snow, bunting) are QA'd alone, so icicles or frost that only touch the cafe count as floating: hang them off the overlay's own snow instead.
- Scale renders: write a scratch script that builds cats with `cats.build_cat`, moves them with `matrix_world`, dresses them with `poses.accessory_copies`, then calls `common.render_preview`. Prefix context objects with `_v_` so they stay visible but stay out of the framing.
- Overlapping same-depth boxes or a stem as deep as its leaf can share vertices. `remove_doubles` then merges them, normals flip and Cycles renders black slivers. Give each piece its own depth (the Roblox parts are fine either way).
- An accessory slot added to HEAD_LOOKS rebuilds every cat: `build_all --only CatCafe_Cat_` takes about 2 minutes. Then restore the cat fbx/glb files, which only change timestamps.
- Big *F85 sets: build one per run (OOM otherwise). Revert unrelated `docs/concepts/cat-cafe/sheet_*.png` after builds.
- `fan_z` chains must be closed. Ico ball = 80 tris, box = 12. Palette is full (128 swatches): reuse names.

## Still true from the first project's notes
- QA, all must pass: `QA_WHERE=1 $PY blender/toolkit_qa.py --only X --out f.md`, then `python3 tools/merge_qa.py exports/toolkit_qa.md f.md` (visible 0, floating 0); `python3 blender/rbx_zfight.py --only A,B` shows 0; `exports/gates.md` shows 0 FAIL.
- Removing an asset: delete it from the generator's ASSETS, filter its entry out of `exports/manifest.json` (indent=2), run any `--only` build so `gates.md` regenerates, delete its rbx, fbx and glb files and its toolkit_qa rows. WorldBuilder builds primitive stand-ins for some missing assets, so the code PR that stops building an asset merges first.
- Generated files clash on merge (`manifest.json`, `gates.md`, `toolkit_qa.md`), usually only on the header timestamp and count: take main's, put my rows back or rebuild them. Never blanket-revert my own fbx/glb, never check out origin/main over a dirty tree.
- Nets: NetHold clones `CatCafe_Item_Net_L<n>` and puts its `Grip` in the hand; NetTrail takes the part farthest from the Grip as the hoop, so the rim's far end stays farthest. Pole 3.0 + 0.3k, rim radius 0.9 + 0.15k; `_Handle`, `_Hoop`, `_Bag` are fixed names.
- Render scripts live in library `Model-Agent/tools/` (`rbx_shot2.py <blender dir> <out> <prefix> model.json@x,z,roty ... -- name:ax,ay,az:lx,ly,lz:lens`, `rot_model.py`, `net_sheet.py`, `cafe_scene_final.py`, `cafe_seam.py`). Every render has a cat in it for scale.
- Quality: models solid and climbable, no placeholder characters, the "W" mouth by default, original IP only. The quality bar is the Fish Market stall. Post a sheet before any visible redesign.
- Contracts: F90 menu models in memory `cat-cafe-f90-menu-models`; F96 Bellhop and VFX child names in `cat-cafe-model-agent-queue`.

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

