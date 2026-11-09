---
name: ai-tooling-survey
description: 2026-10-26 survey of third-party Claude skills, MCP servers and CLIs for Cat Cafe (Blender, Luau, Studio MCP, tests, publishing, analytics) with the ranked verdicts
metadata:
  type: project
  modified: 2026-10-26T01:50:45.297Z
---

Survey written 2026-10-26 at `docs/tooling/skills-and-tools-survey.md` in repo derekburnz/purr-pot after Derek found EL4CTEO/blender-skills and asked for tools for every part of Roblox dev. Derek said go; everything marked install below, plus the cherry-picks and the build_all.py gates port, went into PR #2, merged to main by Derek on 2026-10-26 16:49 UTC. Still to do on Derek's PC: restart Claude Code in the repo root, check `/mcp` lists Roblox_Studio, blender and roblox_docs, run `/roblox-doctor` from Git Bash. Provenance and update rule: `.claude/skills/THIRD_PARTY.md` (never edit copies in place, re-copy from upstream at a new commit).

Ranked installs: 1 MSayib/roblox-dev-skill (Studio MCP tool signatures, split API reference, replaces the planned studio-mcp-playbook skill); 2 EL4CTEO/blender-skills (22 skills, headless, Blender 5.2+, use export, optimization, retopo-UV, QA only); 3 n4tivex/mcp-roblox-docs (`uvx mcp-roblox-docs`, no key, API and deprecation checks); 4 WojciechJelen/roblox-dev-kit (`/roblox:doctor`, blender-to-roblox, license-gated find-resources; 0 stars, review first; bundles Blender MCP, do not register twice).

Later by phase: ACT Blender add-on (hand edits), Asphalt (asset uploads with generated Luau IDs, Phase 2 to 3), Lune (PC test runner), rbxcloud (publish, Phase 4), Haydebug/Roblox-MCP-Analytics (Open Cloud analytics, Phase 4).

Borrow not install: ozanzeng/blender-LPM-skill (gate report, five-view inspection sheet to port into build_all.py), m4bwav/roblox-agent (JSON check report, GitHub Actions), AshExplained/roblox-skills (release and publishing checklists).

Verdicts to remember: Roblox/studio-rust-mcp-server archived 2026-04-03 (built-in Studio MCP is the route); boshyxd/robloxstudio-mcp archived, Chrrxs fork maintained (read-only Inspector edition could suit luau-reviewer); ahujasid/blender-mcp README says Blender 3.0 minimum and 5.x unconfirmed, set DISABLE_TELEMETRY=true; Script Sync is scripts only, keep Rojo; jest-lua runs only inside Roblox, keep TestKit; Zap mid-rewrite; Mantle and rbx-cli want a .ROBLOSECURITY cookie, avoid; paid Studio AI agents billed outside the Max plan.

**Why:** avoids re-researching the same tool landscape and records the reasons behind each skip.
**How to apply:** when the lead installs any of these, read the SKILL.md first, cherry-pick skills (context cost), one least-privilege Open Cloud key per tool in env vars. See [[cat-cafe-asset-pipeline]] and [[cloud-session-tooling-limits]].
