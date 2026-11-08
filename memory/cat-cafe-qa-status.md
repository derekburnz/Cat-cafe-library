---
name: cat-cafe-qa-status
description: Cat Cafe QA state (updated 2026-11-02): where specs and the test plan live, abuse client keys, pending abuse patches, what QA still owes
metadata:
  type: project
  modified: 2026-11-02T22:12:00.000Z
---

State 2026-11-02 ([[cat-cafe-bug-reports]], [[cat-cafe-world-scan]], [[cat-cafe-pace-spec]]):
- Specs: every tests/specs file should be named in the plan; after each merge run `npm run plancoverage` in tools/cloudcheck (QA PR #793; report only, never in the gate since other threads cannot write the plan; --rows drafts rows from spec headers). 3.1 feature table and A table are three cells each; S rows four. VFX/Animation specs land in docs/vfx/cat-cafe/specs; "for QA to move" means git mv into tests/specs plus a plan row (a merge adding one there gives a "file location" conflict: git add it at tests/specs). QA edges sit in a "<Name> edges (QA)" describe. Specs use a `fail(pattern, ...)` helper.
- Plan: docs/playtests/test-plan.md (S rows to S76, A to A24, 4.4 abuse table, section 8 item 7 owed hooks). S62 F93, S63 F94, S64 to S71 F95 to F102, S72 F87, S73 F88/F89, S74 F90, S75 F91, S76 F92; built rows updated (QA PRs #776 to #802). Asked GE: alpha save at v2 step 11 owning the bowl never logs bowl_bought.
- Analytics (11-02, QA PR #823): analytics.yml reads funnels and custom events since Tools-Agent #819. catch_attempt (GUID per attempt) and bait_cycle (per bait) count runs, not players. F93 renumbered catch_attempt at v87 under the same name, so windows holding 11-02 mix steps (yesterday table clean from the 11-04 run, 7-day from 11-10). onboarding_v2 first shows in the 11-03 run; alpha v1 baseline in fixing-phase.md section 4. A scheduled check-in at 11-03 10:40 UTC reads it for S72 check 10.
- QA PRs merged 11-01/02: #862 TradeBook, #870 F78-F86 rows, #873 Pace cannon, #896 F85 rows, #900 A25, #911 Lawn edges + keypad 3, #912 bait coat hook, #915 islands re-time (Pace WINDING long 1.1, alley 1.2), #916 LawnLogic edges, #919/#922 cafefit, #923 S77.
- Abuse keys: Home drop, End unequip, PageUp settings, PageDown savedSettings, J tipJar, K indexReward, L spinWheel, P fishMarket, T codes, R reportBug, / tackle, ] catLock, 2 far swing, [ second swing, I swing flood, O fresh catch. X tips (F87 part 3, merged QA PR #709). Z bellhop cat (F96 part 1, QA PR #736; skips until GE's #734 is in the build; Debug.starterCat resets a claim). Keypad 1 claimAll, 2 campExtras, 3 lawn. Avoid E F G H C B U Y N Q M Space WASD. Catch cases want setPhase("day").
- 11-03 handoff (usage nearly out, friend may take over): QA work tracked as GitHub issues #937 (hand checks v170: cafes, lawn, intro, long walk), #940 (S59 timing rerun), #945 (11-03 analytics read). Tickets: QA-Planner/studio-2026-11-03/tickets.md. 11-03 10:41: analytics.yml 403 (key lost universe.analytics:read, maybe group move); bug-reports OK, 0 reports; S72 check 10 blocked, #945 needs-derek.
- Facts: Debug.setSaveVersion(nil, 11) then rejoin reruns the v12 level remap. Debug hooks: setFish, spinSlice, freshCatch.
- Abuse client gates new remotes with table.find(Remotes.ClientToServer/ServerToClient, name) so it loads on older builds; QA PR #730 counts Decor pages with Crates.pageCount (16 on Classic) and IndexRewards.needs when present (#727).
- Owed by Gameplay-Engineer: set a crate piece's rarity (F89),  RallyForce, Rally laps, tradeMinTier 0. Done: Debug.toLuckyDay(lead?) (F88 #743), Debug.starterCat (F96 #734), D:Invoke("nextCoat", "rainbow") and a coat arg on spawnStray/spawnStuckCat/fillIndex (F99 #795).
- Cloudcheck: `npm run -s check` after merging latest main (CI tests the merge commit). `node analyze.mjs --tests` for the type check. Plan patch scripts in /mnt/project-files/QA-Planner/scripts/.

**Why:** a new QA thread should not rediscover the tests and what is owed.
**How to apply:** fetch and merge main before the last push; push HEAD:refs/heads/branch and confirm with git ls-remote; kill surviving mutants; merge own QA PRs on green ([[threads-merge-own-prs]], [[cloud-luau-testing]]).
