---
name: model-agent-2026-11-14-sunday-areas
description: Model-Agent state 14:25 UTC Nov 14: three new areas ship together Sun Nov 15 20:00 UTC; poster, swing pieces PR #4212, Tier 8 to 10 cost refit, PR stack order
metadata:
  type: project
  modified: 2026-11-14T14:17:18.607Z
---

Model-Agent, 2026-11-14 about 14:25 UTC. Follows [[model-agent-2026-11-14-afternoon]].

**Derek 13:45 UTC** (cited by the coordinator): "no finish all of the area's and related stuff we will put an event poster for just them since its a big update hopefully for this sunday". Snowy Mountain, Water Park and Medieval Castle release together Sun Nov 15 20:00 UTC.

**Poster** (done, sent to Growth-Agent and the coordinator): `/mnt/project-files/Model-Agent/areas-update-poster-2026-11-15/` CatCafe_Event_3NewWorlds_1920x1080.png and _1200x1200.png, sources in `src/` (compose.py, cuts.sh). Growth's plan: `/mnt/project-files/Growth-Agent/weekend-2026-11-14/sunday-new-worlds-event.md`.

**Swing pieces and smoke** PR #4212 (branch claude/area-swing-pieces, stacked on #4187, models only): child Models `_BannerPole_Swing`, `_SummitFlag_Swing`, `_PennantTower_Swing`, `_BalloonBunch_Swing` with pivot on the hinge and Angle and Seconds attributes (areakit.py `hinge()`, `SWING`), Attachment "Smoke" on the Cocoa Lodge chimney and four Castle timber houses (areakit.py `smoke()`, `SMOKE`). Motion-FX does the Effects side.

**Tier 8 to 10 cost refit** (#4192, asked by Gameplay-Engineer; branch claude/late-tier-costs, stacked on #4201 with #4199 merged in): 120B, 1.2T, 11.5T. Pace with all late tiers open (4 runs): Tier 7 at 7 h 41, then +6 h 35, +11 h 49, +21 h 32. A run to Tier 10 costs about 3 minutes of test time, so the test uses 2 runs. Upgrade levels 8 to 10 left as they are (about 10% of the tier cost, same share Tier 7 has after #4189). Open question for Design: Tier 8 needs 56 kinds while Tier 7 now needs 38.

**Stack order**: #4187 Castle Crate (armed) then #4212. #4181 (Motion-FX Tier 9) then #4201 (Tier 10, PASS at 76b6fc664, arm after a Studio look) then the cost refit. #4202 (Motion-FX admin banner) then #4204 (Admin Wheel server, PASS and Studio PASS, arm after #4202) then Design-Agent's #4210 (wheel window, draws its own slices from AdminWheel.PRIZES order: keep that order fixed). No wheel model in the world for Sunday.

**Parked**: skip building switched-off areas (WorldBuilder.build runs before LiveFlagService.start; after Sunday), #3990 menu overlap audit, #4179 "view" telemetry.

**This thread cannot attach files any more** (24 attachment limit): give Library paths and ask the coordinator to show pictures.

**Update 15:15 UTC.** #4212 (swings, smoke) Studio PASS and armed. #4215 is the cost refit, redone easier at Gameplay-Engineer's ask: Tiers 8, 9, 10 cost 42B, 500B, 3T and ask 47, 56, 65 kinds, upgrade levels 8 to 10 at about 10%; Pace 3 h 53, 6 h 28, 7 h 51, Tier 10 at 26 h; PASS at 0d288bb4b, arms after #4201. Until 22:00 UTC Nov 14 batch pushes (Actions queue is backed up).

**10 Secret cats** (Derek 15:03 UTC: "finish with drafting the 10 secrets and make sure they are super cool and special"; issue #4221, own update event Sat Nov 21 20:00 UTC): sheet sent, folder `/mnt/project-files/Model-Agent/secret-cats-ten-2026-11-14/` (README, sheet, cut-outs, `src/secret-cats-ten.diff` for cats.py and props.py; local worktree branch claude/secret-cats-ten is NOT pushed, new names stay out of the public repo until they ship). Roster: Cafe Ghost, Lucky Clover, Glitch, Moonstag, Ooze, Djinn, Phoenix, Nebula, Abyss, Excalipurr. Deadlines: 7 models with gold and rainbow merged Thu Nov 19; event poster Fri Nov 20 (all 10 as black shapes with a "?", brief in Growth-Agent/copy-2026-11-14/secrets-update-event-plan.md). Waiting on Derek's look at the sheet.

Later updates: [[model-agent-2026-11-14-evening]].
