---
name: cat-cafe-v03-build
description: How the engineer builds design v0.3 (Gavin's mechanics, F22 to F33) for Cat Cafe: build order, merged and paused PRs, handoff with UI and QA, and the playable-draft pause (updated 2026-10-26 22:15 UTC)
metadata:
  type: project
  modified: 2026-10-26T22:05:59.371Z
---

Build order (features.md section 1), one feature per branch and PR: F22 data v3, F26 net circles, F23 clock 300/300 and five areas, F24 tiers and RankUp, F25 roles, F28 bait bowl, F27 rescue minigames, F30 shiny, F29 bumps, F31 night income, F32 dealer, F33 names, then tutorial, analytics, leaderboards.

State 2026-10-26 22:15 UTC. PAUSED by Derek (21:56): playable Studio draft first. Main (921e564 and later) is the draft build (catch with circles, carry home, check in, place, earn, buy tables and espresso). Resume F25 onward only when Derek resumes threads.
- Merged: F22 #38 (46f9199, ProfileSchema v3, isNewerThanCode guard), F26 #40 (e6fe7c5, shared/Circles.luau pure, server judges in CatService; end-of-catch out of range forfeits, per player retry and cooldown, one catch at a time). UI #43 (circles screen, rank up card) merged. QA's F26 specs and abuse cases #49 (main fa20123, tests only; QA's versions replaced the engineer's interim specs).
- Open, paused, green, include main fa20123: #47 F23 (clock 300/300, waveSize 10 per area in Catalog, Layout.AreaSpec/areas, graybox Neighbourhood, Woods, Sewer, World.gates with RequiresTier attr, Debug.teleport). #48 F24 on top of #47, merge #47 first (Economy.rankUpBlocker, RankUp remote 1 per 2 s, plot Tier attribute, back door and four graybox expansions). No rankUpBlocker spec yet.
- Draft playtest fixes #50 (main 921e564, 2026-10-26 22:37): carry clears in ProfileSync on check-in; Studio-only `ServerStorage.CatCafeDebug:Invoke("<hook>", ...)` bridge runs Debug hooks on live services (a command-bar require gets a fresh unstarted copy); plot Tier attribute. Night tips chip and HUD cat count sent to the UI thread.
- #53 (main 002c409): a/an in announce and carry toast; one lock label per role (next locked slot), 200x24, MaxDistance 20. Reviewer note for F33: the announce keeps the species name, never a custom cat name.
- With QA paused the coordinator let the engineer edit tests/specs (Config, Catching, Circles, Catalog). QA owns them again once it resumes.

Handoff per feature PR: engineer pushes shared and server on `engineer/v0.3-<feature>`; UI thread pushes a `src/client/UI`-only commit onto it when shared types change; QA pushes specs; reviewer reviews; engineer merges on green CI with latest main. Send QA new pure function names.

Reviewer checklist (docs/reviews/2026-10-26-design-v0.3.md): S25/S26/N29 bump, S27 dealer, S28 rescue, S29 rich tip, S30 rename, S31 save, N30 reveal still to come. QA hook wishlist in PR #34.

F25 asset data (asset PR #37): uniforms `CatCafe_Accessory_Apron/_BowTie/_Sash/_PartyHat`, manifest `role_uniforms` (barista Apron, waiter BowTie, greeter Sash, entertainer PartyHat), per cat `scale` and `uniform_attachments`; PartyHat rides the Head; scale 1.2 for Ragdoll and MaineCoon.

**Why:** several threads touch one game; shared type renames break other threads' code unless commits land together.
**How to apply:** a later feature branch may open its PR against main while the earlier one is open, titled "merge after #N" (never base it on the feature branch). See [[cat-cafe-engineering-state]], [[cat-cafe-pr-stack]], [[cat-cafe-ui-state]].
