---
name: claude-mods-verdict
description: 2026-11-01 Research-Agent verdict on Claude Code mods for this project (they draw nothing in project threads; Overview pane is the monitor); avoid re-researching
metadata:
  type: project
  modified: 2026-11-01T22:50:03.871Z
---

Derek asked 2026-10-29 whether Claude projects can use mods and which would help him watch threads without opening each or raising usage. Research-Agent answered 2026-11-01; write-up at /mnt/project-files/Research-Agent/claude-mods-2026-11-01.md.

Verdict: a project can load a plugin or mod (Project settings > Plugins, new cloud threads only; repo `.claude/settings.json` plugins, hooks, skills and `.mcp.json` do NOT load in project threads), and its hooks run, but per the Claude Code docs nothing a mod draws appears in a cloud session. Every mod watches only its own session; no mod found monitors several sessions or project threads. All nine on Derek's list skipped: Savvy Progress, Claude Skins, Filetree, Replay Theater, Terminal Browser (cosmetic or single-session, draw nothing in threads); You Should Know (built-in, side agent bills several thousand tokens per check); Cache Tax (keep-alive sends spend usage); Blast Radius (its Proceed/Cancel buttons can't show in a cloud thread, could stall it); Reflect (queue lost with the container; project memory covers it).

Monitoring at no extra usage: project Overview pane (threads grouped Ready for review, Waiting on you, Working, Landing, Idle, Resolved; Library; Pull requests tabs), desktop app notifications (project sidebar menu > Notifications), mobile app, Project settings > Usage (tokens per thread and model).

**Why:** Derek's test was "useful and no unnecessary usage increase"; none passed.
**How to apply:** if mods come up again, point to the write-up. Re-check only if Claude Code docs start listing cloud sessions as a place mods draw. Usage habits from the docs: a thread idle over an hour re-reads its whole context on the next message, so fresh threads can beat reviving big old ones; threads watching PRs wake on CI and comments. See [[thread-routing]], [[ai-tooling-survey]].
