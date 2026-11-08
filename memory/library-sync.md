---
name: library-sync
description: Derek's Sync-Agent: daily mirror command, 3-hourly check trigger id, last sync time, how to resume in a new session (2026-11-02)
metadata:
  type: project
  modified: 2026-11-02T15:39:00.094Z
---

Sync-Agent thread started 11-02 15:35 by the coordinator. First run 15:36 to 15:38 UTC: `bash /mnt/project-files/Research-Agent/collab-package/tools/library_sync.sh derekburnz/Cat-cafe-library main gavin:Gavin` pushed main with 699 files, 352 MB in 2 min 24 s.

CURRENT COMMAND (Derek 11-02 22:58, no names for the collaborator, just "friend"): `bash /mnt/project-files/Research-Agent/collab-package/tools/library_sync.sh derekburnz/Cat-cafe-library main friend:Friend`. The friend's project writes branch `friend`; Derek's library imports it as /mnt/project-files/Friend/. No gavin branch or Gavin/ folder ever existed. First run with it 11-02 23:08 UTC: pushed main, 759 files, 366 MB, 2 min 14 s, branch friend not in the repo yet. Use "friend" in all notes and replies.

Check trigger: `trig_01F49FbVQELiM7nttGWtVQk8`, cron `38 */3 * * *`, prompt "Sync check", fires into the Sync-Agent session. Next run 18:38 UTC.

Each check: add_repo derekburnz/Cat-cafe-library with push access (this session only, never save to project), list open `upload-request` issues, sync if a request asks for Derek's files, a request Derek's project opened was closed, or the last sync is over 20 hours old (Derek's rule is one sync per day). Comment with time and folder list and close the issue when answered. Say nothing when nothing happened; report to Derek only when a sync fails twice or a request needs him.

Usage rule (Derek 11-02 18:59): when Claude usage nears 95%, a full re-sync of files and memory is the priority. The coordinator messages "usage sync now"; run library_sync.sh at once, regardless of the 20 h rule, and report in one line. The rule is in the script's generated repo README, 5-sync-agent-guide.md and 2-coordinator-guide.md (synced 11-02 19:05, 721 files, 357 MB).

Warned-week rule (Research-Agent 11-02 19:05): cloud threads cannot see the usage percentage, only the flag. On each check call get_session (no arguments); if external_metadata.rate_limit_info has rateLimitType seven_day and status allowed_warning, run a full sync on that check (every 3 h) until resetsAt (Sun 2026-11-08 22:00 UTC). It read allowed_warning at 19:05 on 11-02. Back to once a day after the reset.

Usage file rule (Research-Agent relay 11-02 19:17, Derek OK'd 19:11 "most consistent cheapest token way"): Derek's PC (DESKTOP-DFOGFG7) writes C:\Users\Derek\Documents\cat-cafe-usage\usage.json (fields weekly_percent 0 to 100, weekly_utilization 0 to 1, checked_utc, ok, source; hourly once Derek registers the Windows task; first reading 75 at 19:15 UTC). At each check, if the file is readable, ok is true and checked_utc is under 3 h old: below 80 keep the daily rule, 80 or more sync on every check, 95 or more run a full usage sync at once and tell Derek in one line, once per week. If the file is stale, missing or the PC is unreachable, use the get_session warning-flag rule above. Reading it needs folder access: list_devices and connect_device refuse unless I am answering a message a person wrote, so ask Derek once and call again with his reply's message_id. Details: Research-Agent/usage-check-2026-11-02.md. Pace estimate: 95% could arrive about 00:00 to 01:00 UTC on 11-03, so expect to sync on every check until then.

Folder access to C:\Users\Derek\Documents\cat-cafe-usage granted 11-02 19:19 (connect_device purpose read, then device_request_folder_access; grants last for the session). Read with device_stage_files on usage.json, then cat /mnt/user-data/uploads/cat-cafe-usage/usage.json. First read 19:19 UTC: weekly_percent 75, ok true, so daily rule still applies (last sync 19:12).

Status 11-04 12:43 UTC: usage.json read 100% (checked 11-03 23:19 UTC; PC mostly unreachable since, so the file is stale). Library unchanged since 11-03 03:22 (964 files, friend branch 26 files) because Derek is capped until the weekly reset 11-08 22:00 UTC. Syncing every check anyway per the 80% rule; asked Derek whether to drop to daily until the reset.

DAILY MODE (coordinator 11-04 12:43, until the weekly reset Sun 2026-11-08 22:00 UTC): on each 3-hourly check only list upload requests; sync when the last sync is over 20 h old (last one 11-04 12:42 UTC, so next about 11-05 08:42 UTC or later), when a request asks for Derek's files, on any "usage sync now", or right after Derek posts anything. Import the friend's branch on each daily run. After the reset go back to syncing on every check per the 80% rule (re-read usage.json, or use the warning flag).

Notes live in /mnt/project-files/Sync-Agent/sync-log.md.

**Why:** keeps the friend's project and Derek's library in step with zero Actions minutes. Derek (15:34) allows sharing everything, so nothing is stripped.
**How to apply:** if the session was replaced, re-run add_repo, check `list_triggers` for the id above before creating another, then follow the guide in Research-Agent/collab-package/5-sync-agent-guide.md. See [[cat-cafe-friend-collab]].
