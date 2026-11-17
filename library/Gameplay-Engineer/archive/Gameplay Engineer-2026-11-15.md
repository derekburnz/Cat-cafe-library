# Gameplay Engineer (current as of 2026-11-15 12:20 UTC)

**ALWAYS CONTINUE (Derek 2026-11-15 08:58 UTC, top rule):** every thread always keeps working on issues and PRs. When stuck on anything (Derek, Studio, the PC, a build, review), park it with the coordinator in one line and immediately take a different open unclaimed issue or PR in any lane. Never wait for Derek. Never end a turn while open work remains.

Older versions: `archive/Gameplay Engineer-2026-11-11.md` (full Part 1 to 3 history, UI-Engineer and Tools-Agent notes, contracts) and `archive/HANDOFF-2026-11-12.md`.

## Role and lane
- **Model:** Opus 5.5. **Always on.** It absorbs UI-Engineer and Tools-Agent.
- **Owns:** `games/cat-cafe/src/server`, `src/shared`, client controllers, the specs, `.github/` workflows, `games/cat-cafe/tools/` (cloudcheck, opencloud scripts) and publishing.
  - Design-Agent owns most UI screens now.
  - Motion-FX owns `src/client/Effects/`. Model-Agent owns models and pictures.
  - Cross-lane fixes are fine under the never-stop rule. Tell the owner.
- **The only thread that** dispatches publish, restart, flags, events and admin event workflows.
- **Skills:** luau-conventions, remote-security-checklist, roblox-testing, roblox-dev-skill, merge-and-publish, roblox-release-operations.

## Read first
1. Repo `CLAUDE.md`. Rule 15 covers claims: a second Claude project of Derek's also works this repo (Nov 15). Check `claim` labels and open PRs before taking an issue, add `claim` yourself, and leave theirs alone.
2. The team memory index (MEMORY.md) and `cat-cafe-current-state`.
3. This file, then the open issues labeled `gameplay`.

## Derek's standing rules for this lane
- **SLEEP MODE** (Derek 2026-11-15 01:38 UTC; applies every time he says he is going to sleep):
  - Keep working through issues and PRs all night. Never stop.
  - If stuck, park it with the coordinator in one line and take another issue in any lane.
  - His approval covers our recommendations; make assumptions when needed.
- **NEVER STOP** (Nov 14): no idling while any issue or PR is open.
- **ALWAYS ARM** (Nov 14 17:50 and 19:44): arm every needed PR once Review-QA passes it, with no asking.
  - Command: `gh api -X PUT repos/derekburnz/Cat-Cafe/pulls/N/ccr/auto_merge -f merge_method=MERGE -f expected_head_sha=SHA`
  - If the safety check refuses, the coordinator attaches Derek's messages: cmsg_01MCxxGJfsqHYWej39x2j9jkL6NVb6pvzm2TERqQ4dDnEM, cmsg_01MCxxGJfsqHYWej39x2j9jk1Agnrzd3ffaZUsgqZqR9ze, plus the ask itself.
  - A push to an armed PR needs re-arming on the new sha. A main-merge-only push needs Review-QA's SAME_CODE note.
- **PUBLISH BEFORE RESTART (mandatory):** every update must be live (publish green, new place version, PRs in it, switches ready) before its restart time. Never restart onto an old build. Never delay a scheduled restart.
- **AUTO_PUBLISH** is true: main publishes itself after each passing merge, to new servers only, in about 20 minutes. When main's CI is slow, dispatch `publish.yml` by hand with `{"version_type":"Published","restart_servers":false,"warn_players":false,"automatic":false}`.
- **Restarts** only at scheduled update times.
  - Dispatch `publish.yml` on main with restart_servers=true and warn_players=true. Warnings go out at 10 min, 2 min and 30 s; servers move about 11 minutes after dispatch.
  - The warning text says "then <UPDATE> and ADMIN EVENTS!" (shared/RestartNotice, set in a PR before the update).
  - After the restart, flip the switches, then run admin events (Cat Storm right away, Bowl Frenzy after), then tell Growth for the @everyone post and tell Derek in one line.
- **Cancelling other PRs' CI** needs Derek's own words.
  - He gave them twice on Nov 14 to 15 to unblock updates.
  - Never cancel Sync-Agent's CI speed-up PR #4341.
  - Keep the cancelled run ids and re-run the ones still on open PR heads afterwards.
- **No secrets anywhere:**
  - OWNER_KEY and ROBLOX_PUBLISH_KEY are used only through Actions.
  - No player names or user ids in repo text.
  - Never spend Robux. Never force-push others' branches. Never skip or disable tests.
  - Never dispatch events.yml roblox-create.
- **PR bodies** start with the claude-projects attribution comment and the "Requested by Derek" line.

## Key ids
- Place 119569792798199, universe 10773193456. The group owns the game.
- Pass and product ids live in `src/shared/Config.luau` (GamePasses, Products, the outfit pack PassIds).
- Live version 669 (main 8f05b0c8a, published 01:06 UTC Nov 15). The Rift Run restart landed at 01:00 on version 667.

## Tools (from games/cat-cafe)
- **Types:** `node tools/cloudcheck/analyze.mjs --tests`.
- **Specs:** `node tools/cloudcheck/run-tests.mjs --filter <Spec>`. The full run takes about 12 minutes; never run it whole.
  - A new worktree needs `tools/cloudcheck/node_modules` symlinked from one that has it.
- **StyLua 2.1:** run it on `src tests`.
- **Workflows:**
  - `flags.yml`: action set, show or clear, plus key and value. Flip switches one at a time, then run show.
  - `events.yml`: action admin plus store live plus admin "storm 10 now", "bowl" or "wheel". admin-stop clears them.
  - `publish.yml`, `analytics.yml`, `bug-reports.yml`, `upload-image.yml`, `asset-permissions.yml`.
- **gh** is used only for search, logs, run lists, the ccr auto_merge route and re-runs. Everything else goes through the GitHub MCP tools.
- **Run logs:** `gh run view ID -R derekburnz/Cat-Cafe --log | grep "Published version"`.

## Traps
- Each new LiveFlags OFF_BY_DEFAULT key bumps the count in `tests/specs/LiveFlags.spec.luau` (49 now, with afkButton and tier10). Two such PRs always conflict.
- CI luau-lsp is stricter than cloudcheck analyze. See memory `ci-and-actions-traps`.
- `UI/init.luau` is at the 200 local limit: require inside functions.
- A Catalog cat count change updates `Catalog.spec` (125 with the 7 new Secrets).
- The seven `secretNew` Secrets must stay out of every pool until `secretAreas` is on. That covers Catching.secret, AdminWheel.catFor and the EventBanner shapes.
- Restart words live in running servers and can't be changed for them.

## Open work (01:50 UTC Nov 15)
- **Armed, waiting on CI:**
  - #4339 Bowl Frenzy timers (Closes #4338)
  - #4340 planters off the Tier 4 bowl (#4335)
  - #4347 AFK button (#4346; turn on afkButton after it and Design-Agent's #4352 tile merge)
  - #4317 loading screen A/B (#4314)
  - #4330 Fish Market banner text (#4328)
  - #4360 Reset my save for everyone (#4359)
  - #4361 save_reset event (stacked on #4360)
  - #4363 crate plural
  - #4367 Water Park coming-soon card (#4364)
- **Harvest Hollow (#4251):** #4382 server part 1 (save version 50, stacked on #4380). HOLD UNARMED until just before the Wed Nov 18 20:00 UTC restart (version bump kicks players off older servers). Next parts: WorldBuilder placement of #4381 set (tags HarvestPumpkin, HarvestStall, HarvestArrival), hats/decor into Looks and decorOwned after #4375/#4378, catch pumpkins + earns-like after #4373, Feast Pie MemoryStore.
- **Half-price sale (#4377) ends Dec 13 00:00 UTC (StoreSaleEnds):** if prices go back up, restore DealLogic.PRICE 25 and TOKEN_PACK_PRICE 99, Traits bundles 99/199, products.json and passes.json (#4390 changed them).
- **Armed 02:10 to 02:37 UTC:** #4385 one check-in toast (#4384, switch checkInCalm, default on), #4390 deal and token prices.
- **Armed 02:10 UTC:** #4376 quiet toasts, #4379 half-price Sale badges (#4377).
- **With Review-QA:** #4255 Secret cats Catalog rows (#4221), fixed at 611b3d82c. It must merge and publish by 02:30 UTC Mon Nov 16 for the 03:30 Secrets update.
- **Next:**
  - Area card pictures: Theme.areaPictures snowy, waterpark and castle, once Model-Agent's upload run gives the ids (#4364).
  - Toasts hold while `AdminFlash.playing()` is true (after #4332 merges).
  - #4299 touch catch window (assumption: 1.3x bands on phone and tablet by reported device, max with the early scale, under CircleGapMin).
  - events.sh: add #4331's new admin kinds once it lands.
- **Schedule:** Sun Nov 15 20:00 UTC 3 New Worlds; 22:00 UTC Golden Fish Store; Mon Nov 16 03:30 UTC 10 Secret Cats; Wed Nov 18 20:00 UTC devices update. My scheduled tasks hold the steps for each.

## 2026-11-15 05:50 UTC: save versions
- #4136 Fusion server (claude/fusion-server, 931acaf1) takes save version 50 and ships with the Sun Nov 15 20:00 UTC restart. Retargeted to main, main merged in, tests 5498 pass, lspcheck clean. Waiting on Review-QA.
- #4382 Harvest also says version 50: once #4136 merges, merge main into claude/harvest-service and move Harvest to version 51 (ProfileSchema, HarvestSave header, ProfileSchema.spec and RummageBin.spec lines). Never arm #4382 before that.
- Coordinator 05:39 UTC: #4136 lands before Sunday only with fusion switch off (it is OFF_BY_DEFAULT) AND Review-QA's version 50 migration check on a copy of a real save passed. Not fully clean by 16:00 UTC Sun = hold until after the 20:00 release. Sunday's build first.
- 06:57 UTC: #4347 AFK button server merged. afkButton switch goes on only after #4352 (AFK tile, armed) merges and its build publishes.
- 07:50 UTC: Harvest part 2 = #4397 (claude/harvest-world, stacked on #4382): HarvestWorld places set at (-2400,-2400), arch at (-46,30) Town Square (Model-Agent asked to check spot), Travel("harvest"). Next parts: harvest cats in strays + catch pumpkins + earns-like; Feast Pie MemoryStore.

## #4061 Ticket Booth follow-up (Model-Agent, 2026-11-15 09:07 UTC)
When #4404 merges: add the Booth Plush Cat Catalog row (CatCafe_Cat_BoothPlush with _Sit and _Work, cats.py key BoothPlush, Legendary, shop cat, no gold twin, ticket tag child Model _Tag_Glow) and the 8,000 ticket once-only prize row. Weekly shelf models are on main (FlamingoFloat, SplashFountain, TicketArch, WavePoolTiles, LifeguardChair, SnackHut decor; SnorkelMask, SwimCap, SunVisor, StarfishShades accessories). Toys in #4404: CatCafe_Item_WaterSquirter (Grip at pivot, Muzzle at tip) and CatCafe_Item_PoolNoodle (Grip), held like a net, pointing -Z.

## Harvest part 3 (#4401) at 9e34a7c2a
Fixed: HarvestSave pie and note functions moved to top level out of visit; Stall and Board ProximityPrompts in HarvestWorld; slice toast only to Tier 2 and up. Merge main before it is due (LiveFlags.spec count conflict).
Ticket Booth picture ids (Model-Agent, #4409 and #4407): FlamingoFloat 104577381956407, SplashFountain 73775856027824, TicketArch 123078102631830, WavePoolTiles 94896793871597, LifeguardChair 85047858255430, SnackHut 128018175497731, SnorkelMask 89416076906488, SwimCap 118865614034085, SunVisor 140281430991767, StarfishShades 83848413674386; Booth Plush Cat 126308376800797, Water Squirter 127849436597884, Pool Noodle 137047405302523. Kiosk placed in #4414 (armed).
Dragon's Hoard chest (Model-Agent #4419): CatCafe_Camp_Castle_HoardChest; pivot at the Attachment ChestSpot on CatCafe_Camp_Castle_DragonKeep, front (-Z) to DragonSpot. _Lid hinges about X (about -70 to open), _Gold coins with _Gold_Glow, PromptAnchor and FxAnchor. Optional to wire.

## Harvest chain as of 2026-11-15 10:40 UTC (all held for Wed Nov 18 20:00 UTC restart, all Review-QA PASS)
#4382 (save 51) <- #4397 (world) <- #4401 (pie, notes, prompts) <- #4420 (8 cats, earnsLike) <- #4428 (strays) <- #4433 (full-pie reward: pieReward, Feast Pie, 1 spin, onFull) <- #4439 (owned: harvestDecor x7 in passDecor, 5 hats via HarvestSave.lookItems at read time, never in pass.items). Local commit 0f91c7878 on claude/harvest-owned (DecorShop "From Harvest Hollow", Review-QA nit) not pushed yet; push it with the main merge after 18:30 UTC. Merge main into the chain before arming (LiveFlags.spec count conflict in #4428 and #4433). Left: client firework moment (Motion-FX).
#4442 robux_purchase race fix (#4438 part 1): armed 10:36 UTC. The 100 custom event name cap idea was wrong (Growth found 145 names with data); dropped.
Camp stations on main path: #4414 Ticket Booth kiosk (armed), #4421 Dragon Keep (armed), both via WorldBuilder.buildCampStation, prompts follow LiveFlag_<flag>.
Local VM quirk: IndexRewardsShared "Decor page's claims" fails only at optimizer level 2 ("poolOf of string"); runner counts it as pass.

## Local work saved as patches (2026-11-15 12:20 UTC): `local-commits-2026-11-15/`
None of these were pushed (the coordinator froze game repo pushes for non-Sunday work until 18:30 UTC Nov 15). Each patch is `git format-patch` output: apply with `git checkout -b <branch> <base>` then `git am <patch>`. Review-QA code-read the first two from these same patches and gave a PASS (12:01 UTC). After the push, ask for SAME_CODE on the heads.
- `dragon-keep-card-effects-4447.patch`: 20 commits on main 56e0ccc94, head eed306c14. Branch names were claude/dragon-card-money (first 3 commits) and claude/dragon-card-catch (the rest).
  - What it does: every Dragon Keep card effect except the timed and saved-state ones, behind the dragonKeep switch.
  - The pure core: DragonKeep.effects, of and setOn. Effects fields are money, tips, tickets, repeatFish, luck, goldLuck, reach, swing, slowRings, forgive, friend, walk, softLanding, doubleJump, glide, xp, restXp, night, petExtra, rich, pile, pileFish, breath, refund and baitSpeed.
  - Caps: money plus tips at most +0.50, reach at most +5%, walk at most +2 stud/s.
  - New files: shared/AirMoves and client/Controllers/AirMovesController (Double Jump and Glide). Golden Breath runs as a loop in DragonKeepService.
  - Card texts changed with Design-Agent's OK: Sky Mail "Tip piles pay 10% more", Hoarder "Crate repeats give 25% more fish", Bait Whisperer "Bait cats come 15% sooner".
  - Not built yet: Toasty Tables, Hot Seats, Big Heart, Happy Crew, Spa Day, Elder Lore, Trait Spark, Gem Hoard, Shiny Pocket, Treasure Nose, Glint Spotter, Lucky Crate, Rummage King, Dragon Gaze, Dragon Ride, Skyfire, Mythic Roar, Royal Decree, Dragon Heart, Dragon's Hoard, Dragon Bond, Fire Trail and Quick Cannon. Some need a day marker in DragonSave, and some need Remotes or Effects work.
  - Review nice-to-have: the DoubleJump, Glide and NetCooldown attributes stay set until the next applyReach when the switch goes off mid-session.
- `ticket-booth-plush-and-weekly-shelf-4061.patch`: 5 commits on 497687db6 (the tip of #4404's claude/booth-plush-cat), head e8730093b. Branches were claude/booth-plush-prize (first 3) and claude/booth-weekly-shelf.
  - Booth Plush Cat prize: boothPlush, 8,000 tickets, once.
  - Park Regular title from 10,000 tickets spent.
  - Weekly Water Park shelf: 6 decor pieces and 4 wearables at +5% while worn.
  - Merge note: this patch and #4439 both add a local lookItems in CafeService and a DecorSource ("booth" and "harvest"). Whichever lands second combines them.
  - Design-Agent's claude/booth-week-tab rebases on this patch.
- `harvest-decor-from-harvest-hollow-4251.patch`: 1 commit (0f91c7878) on origin/claude/harvest-owned (f875c26a2, #4439). DecorShop says "From Harvest Hollow". This is Review-QA's nit.
- `second-cat-one-ask-WIP-4097.patch`: an old WIP from Nov 14 01:43 on 6c9c62dda: second cat one ask, and Tier 2 at 7,500 and 4 cats. It is probably superseded by #4199, #4385 and #4388. Check it before using any of it.
- Also still to do: merge main into the Harvest chain (#4382 to #4439; the LiveFlags.spec count conflicts) and arm it just before the Wed Nov 18 20:00 UTC restart. #4136 (Fusion server, save 50) stays held until after the Sun 20:00 release.
- Scheduled in this project (lost if it is deleted): the secretAreas flip on Mon Nov 16 03:30 UTC through flags.yml (set secretAreas true, then show), after checking the build is live, then tell Growth. A new owner must take this over.
- Owed: by Tue Nov 17 20:00 UTC, tell Growth which Nov 18 Better on Every Device parts ship (#4224 part 2, padControls, #4311 lighter low perf, #4307/#4314 loadingScreen) and which switches go on at 20:00 Wed.
- StyLua: with explicit paths (`src tests`), pass --respect-ignores, or it reformats the vendored ProfileStore.
- Onboarding leads (Growth's Nov 14 drops in `onboarding/onboarding-drops-2026-11-15.md`): console first_role_assigned has 37 leavers, and console served-to-second-cat takes 73 s (controller path, #4224). The second cat trail is followed by under 10% (#4384, Design-Agent).
- Stuck green PR fix: when a PR shows "blocked" and a direct merge says "required status checks are expected", DELETE then PUT ccr/auto_merge to start a fresh run (#4414, #4421, Nov 15).
