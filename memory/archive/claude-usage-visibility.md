---
name: claude-usage-visibility
description: How threads can (and can't) read Derek's weekly Claude usage for the 95% re-sync rule: get_session warning flag, PC-side exact % options (2026-11-02)
metadata:
  type: reference
---

> **2026-11-12 02:32 UTC (Derek):** everything that was in `Documents` on the desktop PC (DESKTOP-DFOGFG7) was moved into `C:\Users\Derek\Downloads\catch a cat cafe\`. Use only that folder going forward. `Documents` paths in this file are old; the exact new subfolder names are not checked yet.


Derek 2026-11-02 18:59: at ~95% weekly usage the coordinator makes a full library re-sync the priority ("usage sync now" to Sync-Agent); rule written into collab-package 2-coordinator-guide.md and 5-sync-agent-guide.md (Sync-Agent, 19:05). He asked whether threads can see usage (74% of the week at 19:01).

Tested 19:05 by Research-Agent: cloud threads cannot read the percentage. `get_session` (no args) returns `external_metadata.rate_limit_info` = {rateLimitType: seven_day, status: allowed_warning, resetsAt: 1794175200 (Sun 2026-11-08 22:00 UTC), isUsingOverage: false}. Status values allowed / allowed_warning / rejected; it already said allowed_warning at 74%, so the flag can't tell 75% from 95%. The `utilization` field exists in Claude Code's SDK schema but is absent there; nothing in the container caches it. `usage.cost_usd` in get_session is per-session cost, not plan %.

Exact % lives on the PC side: the Claude Code status line gets `rate_limits.seven_day.used_percentage` (Pro/Max/Ultra, after the first reply); headless `claude -p --output-format stream-json --verbose` emits `rate_limit_event` messages (TESTED 19:12 via Remote Control on DESKTOP-DFOGFG7, Claude Code 2.1.292: one rate_limit_event with utilization 0.74 = 74%, fraction 0 to 1, at top level and unifiedWindows.seven_day; command `claude -p "Reply with OK." --model haiku --system-prompt "Reply with OK." --tools "" --no-session-persistence --output-format stream-json --verbose`, add --strict-mcp-config to skip the Studio MCP). `claude -p "/usage"` works headless for 0 tokens (found 19:15). Computer control of claude.ai Settings > Usage works but costs thousands of tokens per check. An unofficial OAuth usage endpoint exists in community tools; not recommended (secret handling).

SET UP 19:15 via Remote Control: C:\Users\Derek\Documents\cat-cafe-usage\ holds check-usage.ps1 (main method `claude -p "/usage"` = 0 tokens; fallback Haiku stream-json call ~1,070 tokens), run-hidden.vbs, usage.json (ok, weekly_percent, weekly_utilization 0-1, weekly_resets_at text, status not_reported on /usage path, source, checked_utc), usage-log.csv. First reading 75% at 19:15. Hourly task "CatCafe Usage Check" REGISTERED 19:19 UTC (first run result 0, 75%, runs hourly while Derek is logged in). Claude Code auto mode on the PC blocked it as "unauthorized persistence" until Derek explicitly asked the session to run it (19:18). Undo: Unregister-ScheduledTask "CatCafe Usage Check", delete folder.

Sync-Agent rule (sent 19:17): read usage.json via folder access at each 3-hourly check; if ok and under 3 h old: below 80 daily, 80+ every check, 95+ usage sync at once and tell Derek once per week; stale/missing/PC off -> flag rule (sync every check while allowed_warning). 80 not 90 because the week ran ~3.5%/h (75% in 21 h) and threads can't sync after the limit. Same section in collab-package 5-sync-agent-guide.md. PC app at 19:15 showed weekly all models 75%, Fable 49%, plan shown as Pro with extra usage off, but Derek says he is on ULTRA (19:18), so trust Derek. Derek 19:18 also asked the PC session to register the task itself (he was away from the PC).

**Why:** avoid re-researching usage visibility each time the limit comes up.
**How to apply:** for usage questions start here; re-check get_session fields, since the metadata may gain utilization later. See [[cat-cafe-friend-collab]].
