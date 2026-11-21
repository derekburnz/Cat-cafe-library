# Gameplay-Engineer handoff, Nov 21 2026 00:40 UTC

## State
The board is clear. There are no open PRs or issues in derekburnz/Cat-Cafe, and nothing from this thread is in flight. Everything below is merged, published and switched on (new servers).

The benchmark start is Nov 20 22:39 UTC (main after #5638). The last full restart was Nov 20 20:57:53 UTC (restart-servers run 44815794343).

Switches this thread turned on on Nov 20 (UTC):

| Switch | On at | Source |
|---|---|---|
| spawnAlley | 18:28:13 | #5618 |
| tier3Up (Tier 3 = 25,000) | 18:28:57 | #5619 |
| secondCatQuiet | 18:29:42 | #5621 |
| catNamesLow | 18:31:08 | #5621 |
| spotHeld | 18:42:54 | #5623 |
| bowlPassOptions | 18:44:08 | |
| padSkip | 19:16:14 | #5627, PS4 X skips |
| padHud | 19:17:08 | #5627, Triangle jumps to the HUD |
| rankLeftLog | 19:41:24 | #5628, event rank_ready_left with funded or short |
| bowlAutoFree | 21:46:21 | #5635, Auto refill and Auto claim free from Tier 2; Auto Bowl pass not sold |
| picnicCardFix | 22:17:39 | #5640 |
| parkCatchNormal | 22:39:07 | #5638, no slow one-shot circle on any Park cat |

Three more changes published without a switch of their own:
- #5629: Mystic Pool scene holds the pad selection, under padSkip.
- #5632: Device Improvements was removed from the poster and Notify Me, so they show Christmas only. The Creator Hub event card 8108785197822116451 is Growth's and is deleted by hand.
- #5614: Picnic Party part 2.

## Scheduled task (recreate in the new project if this one is deleted first)
- **Restart done:** Nov 21 01:28:03 UTC (run 44849268408), every server on main 8eb118371. No scheduled tasks left from this thread.
  - **Action:** dispatch `.github/workflows/restart-servers.yml` on main with inputs `warn_players=true` and `warnings="600 120 30 0"`. Players get the warning from about 05:50, and the servers restart at about 06:00 UTC (1:00 AM ET).
  - **After it runs:** take the Restart step's completed_at, tell Derek in ET, and tell Growth for the benchmark sheet.
  - **Where it lives:** this project's session trigger `trig_01DqPobWUpTSmPnoAUocBivS`. Deleting the project before 05:49 UTC likely kills it, so either run it by hand from the Actions tab or recreate it.

## Pending reads (Growth owns them)
- **Rank Up split**, Sat 11 AM ET: rank_ready to tier_2 before and after 18:43 UTC, plus rank_ready_left funded against short. The 21:30 UTC first read was 55% before and 65% after.
- **If Park catch rates fall after 22:39 UTC**, it is parkCatchNormal working as asked.
- **Open question from Review-QA:** SecondCat.easyFirst and the tutorialStep path can still give the slow circle in the Park, but only to a save that has never caught a cat by hand. Look there first if Derek still sees one-shot catches.

## How this thread worked (scripts/ here)
- **Every Derek ask:**
  1. A GitHub issue.
  2. A branch `claude/<topic>`.
  3. A change behind its own LiveFlag.
  4. Local checks:
     - In `games/cat-cafe/tools/cloudcheck`: `node analyze.mjs` and `node run-tests.mjs --filter X`.
     - Stylua on changed files only: `node_modules/@johnnymorganz/stylua-bin/bin/stylua $(git diff --name-only --relative)`.
  5. A PR.
  6. Review-QA reviews it and arms auto-merge.
  7. The waiter flips the switch.
- **Adding a LiveFlag:**
  - Put the key in LiveFlags.KEYS, in the ON table (`= true`) and in the `or key ==` list in tests/specs/LiveFlags.spec.luau.
  - LiveFlags conflicts with other PRs happen all the time. Merge origin/main and run `python3 scripts/union.py <file>`, which keeps both sides.
- **Waiting and flipping:**
  - `scripts/waitflip2.sh PR FLAG` waits for the merge and for a publish run that contains it, then calls `flipall.sh FLAG` (flags.yml set true).
  - `scripts/waitpub.sh PR x` only waits.
  - Run them as background tasks with a long timeout; nohup processes died.
  - Set SCRATCH and REPO env vars.
- **CI catches what the local analyzer misses:**
  - Unions in tables need tostring.
  - A comparison like `item.key == "x"` narrows the field's type for the rest of the function, so compare a local string instead.
  - Selene if_same_then_else.
  - The UI gate counts visible TextLabels.
- **Rules:**
  - Publishing is silent.
  - No restarts without Derek.
  - Never open a menu by itself; players tap every step.
  - No save version bump.
  - No model ids in commits or PRs.
  - Never touch friend/ branches.
  - Off unless Derek says so: autoRankUp, harvestHollow, catchFirst, firstFlightDirect, nightCatch, rally, nightLine, bowlOptionsList, parkFirstCalm.
  - PR #5339 (Cherry Blossom) stays unmerged.
