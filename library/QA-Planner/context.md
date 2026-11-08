# QA-Planner context (handoff 2026-11-04)

Role: qa-playtester for "Catch a Cat Cafe" (repo derekburnz/Cat-Cafe, public, source of truth). QA tests; it never fixes game code. Write only in games/cat-cafe/tests/, games/cat-cafe/tools/cloudcheck/, docs/playtests/. Anything else: propose in docs/decisions.md "Proposed". Read CLAUDE.md first (rule 15: every request is a GitHub issue with an area label; QA's label is `qa`; claim with `claim` label + comment; PR says "Closes #n").

## Open work (GitHub issues, label qa)
- #937 hand checks on v170 (bigger cafes S77, Front lawn S75, intro shots 1 and 5, one long-area walk). Derek started 11-03 01:01; no findings reported yet. Write docs/playtests/2026-11-03.md from his findings.
- #940 S59 long-area timing rerun (v167+). Expected on foot 15/16/23/25/29 s, carrying 19/21/29/32/36 s (Alleyway, Park, Neighbourhood, Woods, Sewer).
- #945 11-03 analytics read, S72 check 10 (onboarding_v2 steps 1..25 non-increasing; custom events new_player_left, quit_point, intro_choice, stuck_nudge, tip_shown, net_swing). BLOCKED: analytics.yml 403 since the game moved to group Creampuff Games (~11-03 02:03). Tools-Agent PR #1031 makes analytics.yml use secret ROBLOX_GROUP_KEY; Derek must create the group key (steps in #985). Labelled needs-derek. bug-reports.yml works (0 reports 11-02, 11-03).
- Tickets 11-03 (owners filed/handle): carry shows cat ~0.5 s then it flashes and teleports away (Animation-Engineer; Set 5 Q13 carry check FAIL); carry card circle is a plain rarity Frame, no cat picture (HUD.luau _carryArt, UI-Engineer); tutorial yellow guide trail dots (GuideTrail, UI-Engineer). Notes: /mnt/project-files/QA-Planner/studio-2026-11-03/tickets.md.

## Done recently
#915 islands re-time (Pace.spec WINDING per area: long 1.1, alley 1.2), #916 LawnLogic edges, #919 cafefit tool, #922 intro camera check, #923 S77 + StoreLogic row, #1004 A26 music rotation/quieter cafe (#995) + A27 cannon flight sounds (#1003; runs once #1002 and Animation's arc PR are live). Bigger cafes (#917+#921) passed cafefit, live v170 (main a090c2a1). Report: /mnt/project-files/QA-Planner/bigger-cafes/fit-check-2026-11-02.md.

## Tools (games/cat-cafe/tools/cloudcheck, Node)
- `node run-tests.mjs [--filter X]` (all specs ~300 s, 2573 pass), `node analyze.mjs --tests` (0 type errors expected), `npm run -s plancoverage` (every tests/specs file must be named in docs/playtests/test-plan.md; 165/165).
- `npm run worldscan` and `npm run cafefit` (both need --max-old-space-size=10000, set in scripts; ~80k parts). cafefit dresses 8 cafes (tiers 0,1,2,3,4,5,5,5, big crate pieces rotated over 8 decor spots, full lawn) and reports dressed clipping, customer routes, back door, lawn fence ends, town rows, intro cameras. Options --out --tiers --pieces. Compare two runs by diffing world-scan.md rows.
- To test a PR pair: git worktree at origin/main, merge the PR heads, copy tool files, symlink node_modules (unlink symlink with literal path before `git worktree remove`; rm on $VAR paths is blocked).
- StyLua: the gate checks src only; QA Luau in tools is formatted with the WASM stylua (scratchpad, may be gone).
- Studio runs need Derek's PC (DESKTOP-DFOGFG7, clone C:\Users\Derek\Documents\cat-cafe) via start_remote_control; setup list /mnt/project-files/Tools-Agent/desktop-tester-setup.md; helpers studio_mcp.py/qa.py in /mnt/project-files/Laptop-Tester/. Test only a QA copy (rojo build tests.project.json), never publish, close Studio after; tell Animation-Engineer when the PC is free (it wanted it for the store video).
- Workflows: analytics.yml and bug-reports.yml (cron 10:17 UTC, often hours late); run by hand with `gh api -X POST repos/derekburnz/Cat-Cafe/actions/workflows/<yml>/dispatches -f ref=main -f "inputs[days]=2"` (bug-reports input `day` YYYYMMDD). gh GraphQL is blocked: use REST (`gh api repos/...`).

## Git/PR flow
Branch qa/<topic> from origin/main; commit with `git -c user.name=Claude -c user.email=noreply@anthropic.com commit`, message ending with Co-Authored-By and Claude-Session lines from the session reminder; push `git push -u origin HEAD:refs/heads/<branch>`, verify with git ls-remote; create PR (body ends with the Claude Code line + session URL), subscribe_pr_activity, enable auto-merge (MERGE). No model ids in commits/PRs. Never push to other threads' branches.

## Test plan facts
docs/playtests/test-plan.md: S rows to S77 (4 cells), A rows to A27 (3 cells), spec table rows (3 cells). Memory files: cat-cafe-qa-status, cat-cafe-world-scan, cat-cafe-pace-spec (keep each under 4096 bytes).

## Style
Derek: no emojis, no em/en dashes, no Oxford commas, prose, lead with the answer, short when he has been away. Never print friends' names.

## Next steps
1. When Derek reports #937 findings, write docs/playtests/2026-11-03.md (PR, Closes #937 when done).
2. When ROBLOX_GROUP_KEY exists, run analytics.yml (days 2) and do S72 check 10 (#945).
3. After each merge adding a spec, run plancoverage and add plan rows; add A/S rows when other threads send test rows.
