---
name: cat-cafe-v05-build
description: Engineer build state of design v0.5.1 rows F40 to F44 (chase, shove, shiny coats, shared dealer, night close) with the remote and attribute contracts other threads rely on (2026-10-27)
metadata:
  type: project
  modified: 2026-10-27T11:40:00.000Z
---

Build order from features.md 2c: F40, F41, F42, F43, F44, then F33 rename, tutorial, analytics, leaderboards.

- F40 chase after a miss: merged PR #130 (contract in [[cat-cafe-world-layout-v2]]).
- F41 Shove (absorbs F29 bumps): merged PR #139 (4019c7f) 2026-10-27. Remote `Bump(targetUserId)` up (2 per s), `ShoveResult(outcome "shove"|"loose"|"held"|"refused", shoverUserId, targetUserId, position?, direction?)` down to all (refused only to the shover). Pure rules in shared/Shove.luau, server ShoveService, CatService.tryKnockLoose. Client ShoveController drives the UI's Shove button (UI PR #131) and pushes the target's own character (characters are client-owned). Moments.Shove(role, position) then BumpLoose/BumpHeld, role "shover"|"target"|"bystander". Attributes: ShovedAt and ShovedBy on the shoved character; CarryStartedAt and BumpImmune on carriers; Dropped, DropOwner, DropOwnerUntil on a knocked-loose stray. Studio: CatCafeDebug:Invoke("shove", a, b, "loose"|"held"), Invoke("knockLoose").
- F42 shiny coats: merged PR #138 (549a8d2) 2026-10-27. AssetRegistry.cloneCat(catId, variant) picks CatCafe_Cat_X_Shiny (asset PR #136) with a base fallback; the stuck rescue cat stays base so the hidden shiny stays hidden (N30). ShinyChanceNet and ShinyChanceBait 0.05.
- F43 shared dealer stock: merged PR #141 (2dd4819). Dealer.stock(window) only; Catalog.dealerSlotWeights is one map 50/33/14/3.
- F44 night close: merged PR #144 (b559556) 2026-10-27; bowl prompt RequiresLineOfSight (N91). Customers day only (walk out at nightfall), CustomerSpawnSecondsNight removed, WorldBuilder.setClosedSign on owned cafes at night, BaitBowl/BaitCat anchors on the back step (plot-local -2.6/-1, z halfD+2.6). Working cats' night nap is Effects' (Cats.luau).

- F33 naming: merged PR #146 (2ed4dae) 2026-10-27. Remote RenameCat(uid, name); shared/CatName is an allow list; NameService filters lazily (shown cats first, then 1 per 5 s, max 50). Only filtered text reaches other clients. UI rename box merged in #152.
- Tutorial bowl beat: merged PR #147 (f2944e1). Leaderstats Tips/s, Cats, Cafe: merged PR #149 (0034a4c).
- F16 analytics: merged #155 (054e644) and #156 (36eb3d3) 2026-10-27. Telemetry service, shared/Onboarding in-order funnel, catch/bait/area_book funnels, custom events; client remote TelemetryReport("device"|"ui_opened", value) sent on the first ProfileSync, once per screen. Studio: CatCafeDebug:Invoke("telemetry", n), Invoke("onboarding").
- F25 role outfits (Derek 2026-10-27: outfits by role, no collars on any cat, owned cats included): merged PR #159 2026-10-27 (pieces and Outfit_ slots from asset PR #163, upright-aware idles from vfx PR #164). Server World/CatPose: upright(model, station) from manifest poses.upright times the model's Scale attribute, sets Pose = "upright"; dress(model, role) clones CatCafe_Accessory_<Piece> onto the cat's Outfit_<Piece> Attachment and tags parts Follows = Body or Head. Catalog.roleOutfits: barista Apron+BaristaCap, waiter BowTie+Vest, greeter Sash+Boater, entertainer PartyHat+Cape. Working cats also get the Role attribute.

- Derek's 2026-10-27 12:07 round (hold E catch, Drop cat, SAFE ZONE, uid fix): [[cat-cafe-catch-controls]].

**Why:** these contracts are shared by the UI, audio, VFX and QA threads; a later thread needs them without rereading the PRs.

**How to apply:** check the PR state on GitHub before relying on a row; update this file as each PR merges.
