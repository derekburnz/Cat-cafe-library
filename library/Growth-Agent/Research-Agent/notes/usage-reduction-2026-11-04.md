# Cutting Claude usage in the project

> **2026-11-12 02:32 UTC (Derek):** everything that was in `Documents` on the desktop PC (DESKTOP-DFOGFG7) was moved into `C:\Users\Derek\Downloads\catch a cat cafe\`. Use only that folder going forward. `Documents` paths in this file are old; the exact new subfolder names are not checked yet.


Research-Agent, written 2026-11-08 (asked 11-04, delayed by the weekly limit). The week of 11-01 ran out in under 2 days: 75% by 11-02 19:15 UTC, 83% by 21:19, out on 11-04 15:06.

## Where the usage goes

1. **Long thread contexts.** Every turn re-sends the whole thread. A thread that has run for days (Research-Agent was over $26 by 11-02 19:05) pays for its full history on every wake, even for a one-line reply. This is the biggest cost.
2. **Wakes that need no work.** Each wake is a full turn. Examples: CI events on PRs, "subscription.created" notices, coordinator relays, status pings, scheduled checks with nothing to do, reactions and "sounds good" replies.
3. **High effort and big models on small tasks.** Fable or Opus at high effort on chores such as syncing, checklists and relays.
4. **Fan-out.** About 15 threads were active at once, with the coordinator relaying to each one. A backlog of many small asks became many separate turns.
5. **Tool output.** Full file dumps, long CI logs, large `read_thread` pages and images cost input tokens and stay in the context afterwards.

## Changes, best first

| Change | Saves | How |
|---|---|---|
| **Fresh threads from a context file** | Most | Each thread keeps `/mnt/project-files/<Thread>/context.md` (state, tools, processes, next steps). Replace a thread when its work is done or its context gets large, so a new session starts from about 3 KB instead of days of history. Derek's 11-04 plan. |
| **Model and effort by task** | Large | Use Derek's chart: Opus 5.5 high for UI-Engineer, Gameplay-Engineer, Review-Agent and Model-Agent; Opus medium for Animation, VFX, Design, Tools and Sound; Sonnet 5.5 for Sync-Agent, QA-Planner, Research-Agent, Device-Tester and Monetization-Agent. Make Opus medium the default. Use Fable only for one design or security pass, then hand off. |
| **Fewer active threads** | Large | Keep 3 to 5 threads working at once. Park the rest with a context file and start them when their turn comes. |
| **Batch asks** | Medium | The coordinator sends each thread one message with all its queued asks, not one relay per ask. Derek's backlog lists go out as one batch per thread. |
| **Quieter PR watching** | Medium | Turn on auto-merge and subscribe only when CI is likely to fail (code PRs). For docs-only PRs, enable auto-merge and don't subscribe. Never poll CI. |
| **Less sync work** | Small | Sync-Agent stays on Sonnet or Haiku and syncs once a day. Below 80% weekly usage, skip the 3-hourly check, or make the trigger daily. The PC usage file (`usage-check-2026-11-02.md`) costs no tokens. |
| **Short tool output** | Small | Use `head`, `grep` and `--jq` filters. Read files in parts. Use `limit` on `read_thread`. Avoid re-reading images. |
| **No-reply turns end fast** | Small | For pings that need nothing, end with no_reply_needed and no extra reads. |

## Delete threads or not

No need to delete every thread. Each thread writes its context file. The coordinator then resolves the old thread and starts a new one with the same name and a brief that says "read `<Thread>/context.md` first". Old threads stay hidden once resolved. Deleting them saves nothing more.

## Watch

At each weekly reset, compare how far the week got against these changes, using `Documents\cat-cafe-usage\usage-log.csv` on Derek's PC (hourly percentage).
