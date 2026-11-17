---
name: cat-cafe-rewards-build
description: Engineer builds of 2026-10-27 afternoon: saved settings keys, Tip Jar (F47), Index rewards (F48, was Book), Spin Wheel station (F49), sound Moments and the new cat body contract
metadata:
  type: project
  modified: 2026-10-27T15:07:43.506Z
---

State at 2026-10-27 15:40 UTC (engineer thread Gameplay-Engineer). Merged: #211 Index, #215 settings, #223 spin server, #224 moments, #230 settings in world, #238 dealer wrong-food text, #239 night washout, #241 live sliders, #242 spin window wiring. #244 bigger Neighbourhood merged 15:44. Bodies #259 merged; PR #260 (merged 17:49, after VFX #262 made Pose "sit" doze with no drop at night) seats working cats on the _Sit body: AssetRegistry.cloneCat(catId, variant, sitting) -> (Model, seated), fallback Gold_Sit, Sit, Gold, base; CafeService sets Pose = "sit" (no more "upright", CatPose.upright removed). Everything else stays on walking body A. Docs say "sits on the seated body" since design PR #261.
- Settings #215: shared/Settings holds every saved key: music, sfx, musicVolume, sfxVolume (0..1, 0.01 steps), screenShake, lowPerformance (default false), showOtherCats, markers (the screen's Place icons). SetSetting(key, boolean | number) validates per key; no save bump. UIController reads music/sfx as the screen shows them, the rest from the last sync, and calls Audio.applySettings and Effects.applySettings. UI settings v2 (ui/settings-v2) adds rows and UI.settings.volume(key).
- Tip Jar F47 merged (#206): session in memory, TipJarState.claimed is a dense boolean array. Steps 11 and 12 carry spins = 1 (F49).
- Index rewards F48 #211 (Derek renamed Book to Index): profile.indexRewards, ClaimIndexReward, Catalog.indexMilestones and indexPrizes (frozen, never "indexRewards"), source "index", decor index_<area>[_gold], telemetry index_reward and area_index. Save v5. Final push after UI #210: claimIndexReward forwarding, indexRewards in UI.update, Moments.IndexReward.
- Spin Wheel F49 #223 (stacked on #211): shared/Spin, Catalog.spinWheel, SpinService SpinWheel() 14 studs, 4 s cooldown, SpinResult(slice, amount) (0, 0 refused), station LastSpinAt, save v6 spin { lastFreeDay (UTC day), banked <= 20 }. Station Workspace.World.SpinWheel in the street plaza (-7.5, 79), dealer cart now parks at (8, 79). Client wired in #242 (SpinPrompt by SpinWheel tag opens UI.spin.open). No Wheel Moments: the UI window plays its own sounds (#236).
- Sound Moments #224: CircleAppear, CatDrop, Travel, CatPlaced, UnplaceCat, TipJarClaim.
- Settings follow the screen (N139, #241): UIController reads UI.settings.volume/value for every key and re-applies on UI.settings.changed; WorldController reads lowPerformance and showOtherCats the same way.
- Night look (#239): night ExposureCompensation 0, pane/bulb/tube PointLight 0.8 Range 10, _Pane 0.3 transparent at night (style guide section 9 update sent to Model-Agent).
- Neighbourhood (#244): 140 x 140, center z 222.5, 18 spawns, AreaSpec.paths (Whisker Lane and loop) and nearWall = false (Square north wall runs full width, gate gap 24).
- UIController can only connect UI.events / UI members once the UI PR is on main (strict check), so server PRs go first.
- New cat bodies (asset thread, Derek's pick): CatCafe_Cat_<Name> is body A on all fours (walking, strays, carried), _Sit is body B for relaxing and working at stations, gold is _Gold and _Gold_Sit. Fallback order Gold_Sit, Sit, Gold, base. Manifest gives sit_height per cat. The upright station pose retires.

**Why:** a later thread picking up rewards, settings or spins needs the contracts and merge order without rereading PRs.
**How to apply:** check these PR numbers' state before building on them. Related: [[cat-cafe-gold-and-placement]], [[cat-cafe-ui-state]].

Later engineer builds (resting idle mix, bug reports, cafe sign cap): [[cat-cafe-alpha-build]].

