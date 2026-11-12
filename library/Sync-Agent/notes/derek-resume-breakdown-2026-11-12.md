# Catch a Cat Cafe: resume breakdown for Derek

Written 2026-11-12 from the game repo (derekburnz/Cat-Cafe) and the project library. Every number below comes from those two sources and is dated. Nothing here is estimated.

## One-line version

Founder and lead of Catch a Cat Cafe, a live Roblox game built and operated with a team of role-based AI agents: 2,209 merged pull requests and 864 tracked issues in the first 17 days, shipped through a fully automated GitHub Actions pipeline.

## Suggested resume entry

**Founder and Lead Developer, Catch a Cat Cafe (Roblox game, Creampuff Games)**
October 2026 to present

- Founded and lead a live Roblox game, directing design, engineering, art, QA, growth and live operations through a team of role-based AI agents (Claude) that I set up, instruct and review.
- Designed the multi-agent workflow: 7 specialised agent roles plus a coordinator, 9 subagent definitions and 32 reusable skill files, with written rules for ownership, hand-offs, model choice and usage budget.
- Ran an issues-first GitHub process at high volume: 864 issues and 2,209 merged pull requests between 2026-10-26 and 2026-11-12, one feature per pull request, each with a test plan and an independent review before merge.
- Built a CI/CD pipeline of 21 GitHub Actions workflows covering a four-tool check gate (Rojo sourcemap, luau-lsp, Selene, StyLua), auto-merge, publishing to Roblox through Open Cloud, server restarts, image and audio uploads, feature flags, game passes, badges and analytics reads.
- Own a Luau codebase of 575 source files and about 217,000 lines with 314 automated spec files, built on a server-authoritative design with validated and rate-limited remotes and session-locked player saves.
- Run live operations for a public game: staged publishes, announced server restarts with player counts recorded before and after, in-game events, feature flags and a scheduled content update with an event page and group announcement.
- Plan and read paid user acquisition in Roblox Ads Manager: one campaign delivered 66,066 impressions and 1,172 clicks at a 1.8% click-through rate (read 2026-11-11), with creative tested per ad and cost per play tracked against set targets.
- Track product health with custom funnels and dashboards: first catch 80%, 5 minutes 47% and Tier 2 32% on the 2026-11-10 funnel, 17.3 minutes average playtime over 7 days (Creator Hub, 2026-11-12) and a peak of 39 concurrent players (2026-11-10).
- Set and enforce product policy for a young audience: original IP only, no dark patterns, odds always shown, nothing random sold for Robux and no secrets in a public repository.
- Keep a written decision log (over 1,000 lines), a shared knowledge library across two collaborating projects and handover files so any agent can restart from a clean context.

## Skills and tools

**Game development:** Roblox Studio, Luau (strict mode), Rojo, Wally, Roblox Open Cloud, DataStores and ProfileStore, RemoteEvents, Roblox Studio MCP
**Code quality:** luau-lsp, Selene, StyLua, Rokit (pinned toolchain), automated spec tests, UI gate checks, code review
**DevOps:** Git, GitHub Issues and Pull Requests, GitHub Actions, auto-merge, repository secrets, branch hygiene (1,200 merged branches cleaned up in one pass), PowerShell and Bash
**AI engineering:** Claude Code, Claude projects with role threads, subagents, skills, MCP servers (Roblox Studio, Blender, GitHub), model and effort selection per task, usage budgeting, Remote Control sessions
**Art and audio pipeline:** Blender (driven through MCP), FBX export to Roblox, asset QA gate, texture and triangle budgets, audio sourcing and licensing, Roblox asset moderation
**Growth and analytics:** Roblox Creator Hub analytics, Roblox Ads Manager, funnels, retention and playtime benchmarks, store page, icons and thumbnails, events, group announcements
**Product and process:** game design documents, feature specs, monetization design within platform policy, decision logs, test plans, playtest reports, release checklists

## What I do day to day (the processes)

1. **Direction.** I decide what gets built and in what order, approve concept pictures and specs and make the calls on balance, pricing and scope.
2. **Agent management.** I assign work to role agents (gameplay engineering, design, review and QA, motion and effects, 3D models, growth, sync), set which model each one runs on and keep them inside a weekly usage budget.
3. **Issue and pull request flow.** Every ask becomes a GitHub issue with an area label. Agents claim issues, build on a branch, open a pull request with a test plan, pass an independent review and merge through auto-merge once CI is green.
4. **Quality gates.** No agent signs off its own work. The pipeline is spec, build, review then playtest, and done means the check gate passes and a playtest shows no new console errors.
5. **Release and live ops.** Merges publish to Roblox automatically. I approve server restarts, schedule updates and events and watch player counts around each restart.
6. **Growth.** I set ad budgets and targets, pick creatives, read campaign results and decide what to keep or drop. I review a stats dashboard with funnels and benchmark tiles.
7. **Store and platform.** I handle uploads, store settings, group ownership, badges, moderation checks and the Open Cloud keys.
8. **Testing.** I playtest on PC and laptop in Roblox Studio and on the live build and feed findings back as issues.
9. **Knowledge management.** A private library repo holds each agent's context file, handovers, previews and shared memory, synced on request so a second collaborating project stays current.

## Numbers and where they come from

| Figure | Value | Source and date |
|---|---|---|
| Merged pull requests | 2,209 | GitHub, derekburnz/Cat-Cafe, 2026-11-12 |
| Issues opened | 864 (829 closed) | GitHub, 2026-11-12 |
| First pull request | 2026-10-26 | GitHub |
| Luau source files | 575, about 217,000 lines | `games/cat-cafe/src` on main, 2026-11-12 |
| Spec files | 314 | `*.spec.luau` on main, 2026-11-12 |
| GitHub Actions workflows | 21 | `.github/workflows`, 2026-11-12 |
| Skills and subagents | 32 and 9 | `.claude/skills`, `.claude/agents` |
| Agent roles | 7 plus a coordinator (merged from 11) | library `Setup/2-threads-and-models.md`, 2026-11-11 |
| Visits and favorites | 1,670 and 87 | Roblox live read, 2026-11-11 23:47 UTC |
| Peak concurrent players | 39 | project memory, night of 2026-11-10 |
| Average playtime | 17.3 minutes (7-day) | Creator Hub Overview, 2026-11-12 |
| Funnel | first catch 80%, 5 min 47%, Tier 2 32% | funnels, 2026-11-10 |
| Ad campaign | 66,066 impressions, 1,172 clicks, 1.8% CTR | Ads Manager read, 2026-11-11 |
| Branch cleanup | 1,256 branches down to 67 | 2026-11-11 |

## Notes on wording

- The code is written by AI agents under my direction and review. "Directed", "led", "designed the workflow" and "own the codebase" are accurate. "Wrote 217,000 lines" would not be.
- The game is young, so player numbers are small. The strongest claims are the process, the pipeline and the delivery volume. Update the player and ad figures before sending the resume out.
- Day 1 retention (3.31% over 7 days on 2026-11-12) is below the genre line, so I left it out of the bullets.
