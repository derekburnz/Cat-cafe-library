---
name: cat-cafe-anim-issues-nov3
description: Animation-Engineer GitHub issues filed 2026-11-03 and their PR state (work from issues; friend may take over when Derek's usage runs out)
metadata:
  type: project
  modified: 2026-11-03T01:56:02.338Z
---

Derek 2026-11-03 01:14: usage nearly out, file detailed issues for every open request and work from them; the friend takes over on GitHub. Animation-Engineer issues on derekburnz/Cat-Cafe:
- #951 carried cat not in arms (claim; PR #952 copy-based Carry, CI green 01:42, waiting on Review-Agent)
- #956 smoother net swing: PR #1005 MERGED 02:09 (919ea1ee); told GE to merge #991. Review nit N347: tie EffectsNetHold landing check to Config.NetSmackDelay in the drift guard spec PR. Derek 01:23 "much better swing" approved rise 0.14 land 0.22 hold 0.05 settle by 0.62. Committed locally (branch swing-local, lost with the container; diff in library Animation-Engineer/net-swing/). Pairs with GE's Config PR #991 (NetSmackDelay 0.22); push after #952 merges.
- #954 + #955 cannon flight and hero landing: 4 s timeline, boom 0.5, soar ~200 studs out, into clouds 2.0, back over pad 3.0 (45 up, 30 behind, feet first), touch 3.5, kneel, stand 4.0. Committed locally (cannon-local; diff in library Animation-Engineer/cannon-flight/cannon-flight.diff, clips there too). Pairs with GE Config PR #1002 (CannonLaunchSeconds 4.0, Teleport 2.6, CannonCloudsAt 2.0, CannonTouchdownAt 3.5, Intro.STAND_AT 2.05). VFX-Agent agreed its Presets.cannon/clouds.cannon beats go in this PR; UI-Engineer follows with card times 2.2/2.6/3.0/3.2 (card at top, #992); Sound-Agent's #1003 MERGED (reads CannonCloudsAt/CannonTouchdownAt from #1002; any order, no PR number needed). Waiting on Derek's OK of the preview (posted 01:49).
- #957 net away in Town Square: GE sets NetHidden server side
- #958 intro location cuts smoother (GE owns IntroController/shared/Intro). GE fires Moments.IntroCut(at) 0.2 s before each far jump (none into the cannon shot). My Effects/IntroCut.luau plays a quick off-white cloud dip and stops on IntroEnd; committed locally (intro-local 586af946; patch in library Animation-Engineer/intro-cut/intro-cloud-dip.patch). GE's hook PR #1007 sends (at, nextSeconds); my dip shrinks each side around cuts under 1.1 s (Logic.introDip; commit 92f43562). Listener guarded, either merge order works.
- #968 Bellhop: the side to side was the CARD picture (UI CatPortrait 20 degree sway), not the stand. Effects/Portrait.luau (Portrait.play, Logic.portrait, Presets.portrait) PR #1009 (02:12; type fix 0581ac59 pushed 02:20, Review-Agent re-checks; loop also stops when model leaves frame). UI-Engineer switches it on for every whole-body portrait right after my PR merges (send them the number).
- #977 store video recording, ON HOLD until Derek says go

Only one push branch (claude/project-thread-jtze4u), so PRs go one at a time: #952, #1005 (merged), #1009 portrait, then cannon (local branch cannon-local2 5ffb7fc3, rebased on main, all 2592 tests pass; patch library cannon-flight/cannon-flight-on-main.patch; needs effects-list entry after #1009 merges), then intro dip (intro-local2 273fdeaf, rebased on #1007, guard dropped; needs effects-list + README row), then drift guard spec. Going ahead with cannon without waiting longer for Derek's clip OK (his 01:11 asks define it; changes welcome after). Strict type check = `node analyze.mjs --tests` in tools/cloudcheck (luau-lsp locally misses it). Send GE/UI/Sound the PR numbers as they go up.

HANDOFF 2026-11-03 02:32 (Derek at 97% usage: finish current task only, rest to the friend): Derek thumbs-upped the cannon clips 02:27. Cannon + intro dip are a 2-patch series in library Animation-Engineer/handoff/ (README has steps; built on #1009, verified clean vs main 02:30). Issues #954 #955 #958 #968 #977 got handoff comments and the claim label; new issue #1021 drift guard spec (milestone number 1). GE stopped too: #1002 (reviewed) merges right after the cannon PR. #1009 MERGED 02:33 (0966853a). Cannon + intro pushed as DRAFT PR #1022 (not subscribed; friend drives it). #1002 comment: merge right after #1022 cannon.

**How to apply:** claim before starting, link PRs with "Fixes #N". Lune 0.10 CFrame.lookAt is reversed along Z: the preview harness uses its own lookAt. See [[cat-cafe-store-video]], [[cat-cafe-anim-carry-stuck]].
