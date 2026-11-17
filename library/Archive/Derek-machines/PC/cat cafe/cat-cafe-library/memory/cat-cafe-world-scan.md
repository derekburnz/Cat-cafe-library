---
name: cat-cafe-world-scan
description: QA cloud world scan (floating, seams, clipping) and the pre-ads fixing-phase plan, 2026-11-01; what it found and who owns the fixes
metadata:
  type: project
  modified: 2026-11-02T01:14:44.140Z
---

2026-11-01 (from Derek's 10-30 reports of floating, gapped and clipping models and his 10-31 research notes on ads):

- Tool: games/cat-cafe/tools/cloudcheck/worldscan.mjs (`npm run worldscan`, about 150 s). It runs the real WorldBuilder.build() on world-shim.luau with all assets, dresses cafes at Tier 5, then checks every drawn part as an oriented box (worldscan-checks.mjs). Output defaults to the OS temp dir. PR #606 (auto-merge on). The F84 cannon, camps and moved areas are not built into the world yet, so their models are only checked on their own.
- First run: /mnt/project-files/QA-Planner/world-scan-2026-11-01/, with fix-list.md (rows M1 to M12 for Model-Agent, G1 to G6 for Gameplay-Engineer), world-scan.md, CSVs and world-parts.tsv. Handed off 22:48.
- Main finding: CatCafe_Plot_Interior does not fit the cafe shells. Its wall pieces stand 0.15 or 0.37 off the wallpaper, its window frames 0.47 to 0.57 inside the glass and its trim 0.47 under the roof. The shell's walls also stand 0.2 above the grass. The alley dumpster's lid is in a Grocer frame (Layout.luau:535; Derek's screenshot 3).
- Fixing phase: docs/playtests/fixing-phase.md, copied to QA-Planner/fixing-phase-2026-11-01.md. It covers stop-the-line rules, the ready-for-ads gate, the 15-minute smoke test, the morning read (analytics.yml, bug-reports.yml, quit_point) and the day file docs/playtests/fixing/<date>.md. The rules are proposed in decisions.md. It builds on F87 easy-start.md (funnel v2, context tips, feedback faces), the Feedback tile #594 and quit_point (Gameplay-Engineer).
- G1 to G6 ride in the F84 PR (Gameplay-Engineer 22:48); re-scan that PR. QA PRs #607 (S23, S61, tackle knockback) and #611 (S62 F93, S63 F94; a Debug hook forcing a wheel slice is owed) merged.
- Daily reads (Tools-Agent #618): analytics.yml and bug-reports.yml run at 10:17 UTC; find the newest with actions_list list_workflow_runs (resource_id the yml, workflow_runs_filter event schedule, perPage 1). Scheduled bug logs are masked; run by hand for full names. Analytics fails until Derek adds universe.analytics:read (setup step 20). First run 11-02. Plan updated in QA PR #624.
- Derek 22:59: everything queued ships before release, ads start the same day. QA PR #628 adds rows S64 to S71 (F95 to F102); hooks owed by Gameplay-Engineer: force rainbow stray, RallyForce, Rally laps, tradeMinTier 0 (the wheel hook came as Debug.spinSlice in #672).
- Recheck after Model-Agent #630 (23:40): floating 87 to 8 rows (only F84-doomed gates); M1 jambs 0.15 off wallpaper, M2 jambs 0.57 behind glass, M3 trim under roof, M5 side Paint 0.2 over grass still open, sent back; Model-Agent #641 (scanned on its branch 11-02 00:05) closed M1, M2 and M5, and the rest is by design (curtain poles, string light strand, tie beams). Model rows done except the gates, which go with F84; files in recheck-after-630/. UI-Engineer #635 adds a UI gate (uigate*.mjs, ui-shim.luau) to tools/cloudcheck and to npm run check.
- Pace.spec re-timed to F95 on 11-02 (#664): see [[cat-cafe-pace-spec]]. Still owed: cloud odds specs on the F99 rainbow and F100 Lost and Found PRs.
- 11-02 bigger cafes: scans need --max-old-space-size=10000 (~80k parts; in npm scripts). `npm run cafefit` (#919, intro cameras #922) dresses all 8 cafes in full: clashes, customer routes, back door, lawn fence, intro cameras. PASSED on #917 (7ca58476) + #921 (211ed94e): 29 clashes to 0, nothing new vs main; sent 23:30; live v170 (a090c2a1, code identical to tested). Plan row S77 (#923). Files QA-Planner/bigger-cafes/.

**Why:** the next QA thread needs to know the scan exists and what is still open.
**How to apply:** re-run the scan after Model-Agent's fixes and compare with the 11-01 CSVs; follow [[cat-cafe-qa-status]] for the git flow.
