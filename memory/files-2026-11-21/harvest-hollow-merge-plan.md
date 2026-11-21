---
name: harvest-hollow-merge-plan
description: Harvest Hollow PR stack (#4382 to #4439) merge plan for the Wed Nov 18 2026 20:00 UTC restart, save 51, LiveFlags count main plus 1
metadata:
  type: project
  modified: 2026-11-16T08:44:47.504Z
---
Harvest Hollow (#4251) stack, all 8 PRs have Review-QA code PASS as of 2026-11-16 08:44 UTC:
main <- #4382 harvest-service <- #4397 harvest-world <- #4401 harvest-pie; harvest-pie <- #4420 cats <- #4428 strays <- #4433 reward <- #4439 owned; harvest-pie <- #4435 board.
Server parts are Gameplay-Engineer's; client branches (cats, strays, reward, owned, board) are being kept up by Design-Agent.

- Save goes to version 51, so nothing merges to main until just before the Wed Nov 18 20:00 UTC restart (live by 18:30 UTC).
- LiveFlags count: recount from main at the fold (toys was removed by #4768).
- Wed: fold the stack top down into harvest-service, then #4382 to main as one merge (one check, one publish), SAME_CODE check, takes the flag queue slot.
- 2026-11-16 12:17 UTC: Sync Studio rerun PASS on all 7 steps. Then owned got 6c24f7f87 (TravelService gives the +10 as a harvest trip lands; PivotTo fires no Touched), Review-QA PASS. Tue SAME_CODE check: fold head against owned 6c24f7f87 plus board fbc1f082. Sync Studio PASS on 6c24f7f87 12:23 UTC (+10 once a day by Travel; pie gives exactly 1 spin, the other came at join).
- Full steps: https://github.com/derekburnz/Cat-Cafe/issues/4251#issuecomment-6911649969
- harvestHollow is an on-by-default kill switch; the area opens on its dates (Nov 25 to Dec 6).

**Why:** a newer save on an older server kicks the player, so the save bump must ride a restart.
**How to apply:** do not arm any stack PR before Wed; check the count and the publish version before the restart. See [[cat-cafe-current-state]].

Nov 17 02:30 UTC: Design pushed #5025 phone gap fixes on owned (push only on top of stack branches, never rebase).

Nov 17 05:20 UTC (GE): step 1 done. main 35576125d (incl. #5027 areaOnly) merged into owned (1c441e255) and board (6deb671d1); main retired spawnQueue and checkInCalm, stack keeps harvestHollow and harvestPieLow. LiveFlags.spec count 43 (main 42 plus harvestPieLow); recheck on Wed fold if main gains keys. Save 51 vs main 50. Sync's Studio run uses test-only branch claude/harvest-run ea786cbcd (owned plus board, no PR). 5975 cloud tests pass.
Nov 17 05:40 UTC (GE): Sync's run found a Harvest catch could never go home (no camp, busyReason blocks travel while carrying). Fix on owned 6bbac57bc: CatService M.homeFromCampless checks in 1 s after a net catch or pick-up in an added area with camp nil. Run branch now cabad0a4d. Review-QA PASS; nit added at owned b2a2ad4a2 (areaGates guard). Then 2af256e4a: caught hooks skip a recaught stray (double pumpkins on drop and re-catch). Wed SAME_CODE check against owned 2af256e4a (or later) plus board 6deb671d1.
Nov 17 05:32 UTC Sync run ba4545e34: carry fix, arch, pumpkins, board, pie, save 50 to 51 PASS, 0 errors. Open (with GE): no "+N pumpkins" toast, "baked" toast unseen, scripted dropped-cat pick-up said "It got away!" (hand check), board prompt one side only, Stall Buy click untested.
Nov 17 12:50 UTC (Motion-FX, GE OK): main 2b3cb5f5 merged into owned (bf049f9e) and board (88d0a21a), pushed on top. LiveFlags.spec count 45 (main 44 incl. cafeGrows, fxAfterLoad, plus harvestPieLow). Fold rule: Types.luau PlayerProfile.harvest conflict at harvest-pie, keep owned's (pieReward). Combined tree full suite 6007 pass. Comment on #4251 6948263071.
Nov 17 12:56 UTC (Review-QA, new project): owned #4439 PASS at 6e9d5c979 (closed Index note 9d18ba14, main merge SAME_CODE, count 45). After #5079 tomorrowCard merges the fold count is 46. Fold test plan: /mnt/project-files/Review-QA-Agent/harvest-fold-test-plan-2026-11-18.md (Sync queued its Studio section for Wed 13:00 UTC).
- 13:40 UTC Nov 17 (Motion-FX): regrow spots PR #5089 (claude/harvest-sprout, base claude/harvest-owned): soil mound, shoot and ring filling toward RegrowAt, max 12, no particles. Design asked after regrow went to 300 s / 150 s busy. Sync's Harvest FX checklist on owned+board: no fails; flag Spin Wheel pill overlaps the Harvest sign from the cannon pad (passed to coordinator).
- 13:48 UTC: Sync Studio PASS for #5089 regrow spots on owned e6e2fd55 (ground level, fill grows, all cleared on Ready). Note: soil mound near ground colour, reads as dark patch; fine for now.
Nov 17 15:12 UTC: #5109 (cannonCue into OFF_BY_DEFAULT) puts main at 46, so the Harvest fold count is 47 (harvestPieLow). #4439 needs a main merge resolving the spec to 47.
Nov 17 15:45 UTC: Derek changed the plan: merge ALL Harvest PRs (and #4763) TODAY behind off switches to clear the board (msg cmsg_01WMctLtVBdq3PtmMq1eAcCuULKQLwQZWvSrifoTVLctN6). Trap: VERSION 50 to 51 + silent publish = DataService kicks players matched to old v50 servers until a restart. Review-QA asked GE to keep VERSION 50 (optional fields) and bump later on a restart, or land the publish right before the 20:00 UTC restart.

- UPDATE 2026-11-17 20:57 UTC: Derek ("maybe just restart so people don't get kicked"): #5126 save version 51 armed by Review-QA at db881557; it merges and publishes, then one restart (GE runs it). After it, VERSION is 51 on main.
