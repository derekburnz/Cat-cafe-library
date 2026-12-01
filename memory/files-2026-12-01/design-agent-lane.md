---
name: design-agent-lane
description: Design-Agent thread's open work, thread ids and Mouse Dash swap state as of 2026-11-12 00:05 UTC
metadata:
  type: project
  modified: 2026-11-12T01:07:37.677Z
---

Thread ids (project chan_01MCxxGJfsqHYWej39x2j9jk, prefix cmsg_01MCxxGJfsqHYWej39x2j9jk): Design-Agent ...PLZP7qMpebFMmjtM1UJtJw, Gameplay-Engineer ...RceKfPpTMbdcBeJfbWjUPf, Review-QA-Agent ...5SFFx6iyzrxqoPEvMMm1p5, setup thread ...Ecp1oR3DmQDkuH7RPeBGow. Branch for this thread is claude/project-thread-gmf5up; restart it from origin/main after each merged PR.

How a spec PR goes: push, open PR, assign derekburnz, subscribe to PR events, ask Review-QA-Agent, arm auto-merge (MERGE) after its pass. Asking derekburnz for a review fails (he is the PR author), skip it. Every ask for Derek's OK needs a picture in /mnt/project-files/Design-Agent/for-derek-<date>/ with the path given to the coordinator.

OPEN PR (2026-11-12 12:15 UTC): #3533 docs (Golden Pond trade guard, Secret art rule, Derek's 12:12 answers), arm after Review-QA PASS, not inside the 21:00 to 22:10 UTC merge freeze. #3522 merged. After-launch checklist #3497; Saturday contents #3523 (Derek yes). Open calls and Derek's answers are in [[design-agent-overnight-2026-11-12]]. Never stop on a timed step.

Derek's asks of 2026-11-12 (launch spec #3420, cutscene #3430, circles #3448, Town Square #3454, Rummage Bin #3458) are in [[design-agent-asks-2026-11-12]].

NO RESTART: Derek 2026-11-12 00:44 UTC "leave it out" dropped the local code checker plan, so no thread restart and no check.sh run; rely on the GitHub checks.

Mouse Dash (#3296): spec docs/design/cat-cafe/mouse-dash.md is merged and current (swap in for Circle Streak, `mouseDash` on and `circleStreak` off, Circle Streak vaulted). To do later: record as-built readings in 4a, tune speed (section 6) if numbers drop after the swap.

Done and merged 2026-11-11: #3363 rich money bags spec (build #3382, Tier 5 cost 390M), #3391, #3398 Mystic Pool look, #3402 and #3406 Mouse Dash specs, #3336.

Facts worth keeping: the Mystic Pool needs NO restart (trait save is version 48, live since 2026-11-11 19:13 UTC); only the `traits` LiveFlag gates it. Arcade save is its own DataStore.

Waiting: #2834 on a live walk and QA. Review the halved pity timers on 2026-11-16. Update the library's `Design Agent.md` before a context reset.

Related: [[cat-cafe-current-state]], [[cat-cafe-setup-2026-11-11]]

Station menu family (Derek 2026-11-12 12:46 UTC): he OK'd the Cat Arcade mock (#3553) and wants every station menu in that style and working on phone. Tracker #3558 (shared rules, four batches, Model-Agent mocks each batch for Derek first). Design-Agent ticks its boxes. Also filed from the Nov 11 funnel: #3554 Park gate trail, #3555 rank up spotlight (first rank up only, safe zone only), #3556 touch catch reach. Secret cats: glow #3544, roaming 9 and spawn call #3545.
Next docs PR (after #3533 merges) must fix update-2026-11-13.md section 2 stacking line: Swift Paws adds to walk and carry both (walk 20 + paws, carry 16 + paws), so with Speed Shoes carry is always 1 under the player's own walk and the limit never trims. Also fix #3523 comment wording if repeated. Add Featured order (#3562) to store-layout-v2.md when built.

**Branches (Derek 2026-11-14 00:57 UTC, "yes use extra branches"):** Design-Agent may push its own claude/<topic> branches, one feature per PR, besides its session branch. First used for #4092 (pop-ups) and #4093 (fish Store switch, stacked on GE's #4086).
Studio look checks (2026-11-14): Workspace attribute StationTest in Studio ("booth", "keep", "keephand", "fusion", "fusionrun", "fusiondone") opens that late station window with Components/StationFixtures views (#4103, #4107); add a value there for each new station window. Tier spots rule (03:45 UTC Nov 14): each tier opens the old pass pair for everyone and two new spots become pass-only; table in Library Design-Agent/notes/tier9-10-cafe-spots.md.
v49 chain (GE, 2026-11-14 02:36 UTC): #4086/#4088/#4089 stay unarmed until about 18:30 UTC Sun Nov 15, before the 20:00 UTC restart (save v49 must go live with a restart). #4093, #4096, #4103 and #4107 carry those commits, so arm them only after GE arms #4086. Local CI check: luau-lsp 1.70.1 + rojo 7.7.1 in scratchpad tools/ (lsp.sh); see [[ci-and-actions-traps]].
