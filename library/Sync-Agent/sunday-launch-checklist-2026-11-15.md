# Sunday launch checklist: 3 New Worlds, Sun 2026-11-15 20:00 UTC (3 PM ET)

Written by Sync-Agent at 10:10 UTC (switch rules added 11:15 UTC) from the thread files, Growth's launch pack
(`library/Growth-Agent/launch-2026-11-15/3-new-worlds-launch-pack.md`) and the standing rules. Owner of every
Actions step: Gameplay-Engineer. The coordinator tells Derek before the countdown.

## Before (the build)
- [ ] 16:00 UTC: last call for PRs in this update. #4136 Fusion server (save version 50) goes in only if Review-QA's
      version 50 check on a real save copy passed and the `fusion` switch stays off. Otherwise it waits.
- [ ] What's New rows for the 3 worlds (Growth's table, after #4418) merged in the pre-restart build. #4323 merges only
      after the update is live.
- [ ] RestartNotice text says "then 3 NEW WORLDS and ADMIN EVENTS!" (shared/RestartNotice, in a PR before the update).
- [ ] CI freeze 18:30 to 20:30 UTC: no CI change merges. Mass-cancel queued PR checks only if main's check is late,
      and never main's own run.
- [ ] **18:30 UTC at the latest: the update is live** (MANDATORY PUBLISH, at least 90 minutes before the restart):
      publish green, new place version number, the update's PRs in it. If main's check is slow, Gameplay-Engineer
      dispatches `publish.yml` by hand (Published, no restart).
- [ ] 18:00 and 19:00 UTC: the coordinator checks the live version (2 h and 1 h before).
- [ ] Hourglass countdown icons on since 20:00 UTC Sat (24 h before); they stay on until 21:00 UTC.

## Restart (20:00 UTC)
- [ ] CCU just before the countdown: `https://games.roblox.com/v1/games?universeIds=10773193456`, field `playing`.
- [ ] Dispatch `publish.yml` on main: `restart_servers=true`, `warn_players=true` (warnings at 10 min, 2 min, 30 s;
      servers move about 11 minutes after dispatch, so dispatch at about 19:49 UTC). `AUTO_RESTART` stays unset.
- [ ] CCU again 30 to 60 s after the servers are back. Send both numbers to the coordinator.

## Right after (switches and events)
- [ ] Switches on and read back (Review-QA's rules):
  - `tier8`, `tier9` and `tier10` go on together after the restart, never one alone.
  - `ticketBooth` and `dragonKeep` go on only if #4096, #4103, #4414 and #4421 are all in the build published by 18:30.
  - `fishStore` (22:00 UTC) goes on only if #4093 is in a published build.
  - Otherwise those three stay off. `secretAreas` stays off until Mon 03:30 UTC. `fusion` stays off unless the
    16:00 check passed.
- [ ] Admin events (Actions, events workflow, #4350): Cat Storm right away, then Bowl Frenzy. The 30 minute event runs
      right after the restart.
- [ ] Live check (RESTART RULE 2): publish green, new version, switches on. Only then:
- [ ] Growth: @everyone group post with the 3 New Worlds poster and code UPDATE5; game description NEW and NEXT lines
      from 20:05 UTC.
- [ ] From 20:10 UTC: Notify Me prompts for the next update (Golden Fish Store 22:00 UTC, 10 Secret Cats Mon 03:30
      UTC) on every surface.
- [ ] Merge #4323 (What's New Sunday rows) now that the update is live.
- [ ] Tell Derek in one line: live version, CCU before and after, switches on, events running.

## Later today
- 22:00 UTC: Golden Fish Store (switch on, @everyone post, description NEXT line). No forced restart.
- Mon 03:30 UTC: 10 Secret Cats (`secretAreas` on, @everyone post).
- Wed Nov 18 20:00 UTC: Better on Every Device. The Harvest Hollow server chain (#4382, save version 50) stays unarmed
  until just before that restart.
