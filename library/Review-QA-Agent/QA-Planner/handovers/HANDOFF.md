# QA-Planner handoff (2026-11-11)

Role: qa-playtester. Owns `docs/playtests/`, bug tickets, `games/cat-cafe/tests/` (Pace.spec and QA edges) and
`games/cat-cafe/tools/cloudcheck/`. Tests, does not fix. Role notes: `QA Planner.md` (this folder).

## Test plans written (all merged in docs/playtests/)
- `2026-11-10-desert-ruins-review.md`: model files, specs, world scan. Result: no blockers; wagon and canopy gaps are #2990.
- `2026-11-10-qa-plan-new-builds.md`: rows for trade fish and crates (#2745), early upgrades (#2996), Saturday gift (#2997), away notifications (#2768), Codes spot (#3000), bigger Town Square (#3001).
- `2026-11-10-tablet-checklist.md`: five tablet sizes, cloud results and Studio rows.
- `notes/morning-tests-2026-11-11.md`: 48 items for Derek, by device, with steps. Publish 499 is live; items for #3253 (45 s nights), #3266, #3268, #3021, #3316, #3322, #3327, #3331, #3337 need later publishes.

## Open issues in this lane
- #3024 tablets: all five sizes run in the cloud. Findings: #3056 (Cats search box, Index badge clip), #3307 (iPad Pro and 16:10 HUD counters, Tutorial x 36.8 px at 4:3, four scenes fail at big sizes; #3325 fixes the scenes and GE #3311 the HUD offset; rerun `--profile ipadpro` and `tab1610` after both merge). Real-device rows and Research's Nov 11+ read decide whether it closes.
- #3144 walk-in circles (#3143): cloud half passes; needs a Derek or PC session (morning items 1, 3, 6).
- #2871 console epic: gamepad gaps 1 to 5 fixed and live; real Xbox or PlayStation run (#2875) needs Derek's console. Suggested store line: "Controller supported."
- #2585 Desert and Ruins: cloud half done; Studio rows (cannon visuals, edge walks, phone camera, stress test) need a PC session.
- #2391 analytics and #3098 funnel: read the analytics.sh output after PR #3101 (done, merged) has a day of data.

## Open PR checks I was running
Cloud suites on #3302, #3284, #3294, #3304, #3283, #3289 (script in the old scratchpad, not saved). Rerun with the commands above if still open.

## Rules I followed
Branches `friend/<topic>`; one feature per PR with a test plan; no secrets, user ids or save contents in files or chat; every GitHub comment ends with the Claude Code footer; commits end with the Co-Authored-By and Claude-Session lines.
