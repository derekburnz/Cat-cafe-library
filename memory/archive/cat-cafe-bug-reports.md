---
name: cat-cafe-bug-reports
description: How friends-alpha testers report bugs in Cat Cafe (tester note, Settings Report a bug, DataStore BugReports_v1 r_/s_ keys, how to read reports, QA checks)
metadata:
  type: project
  modified: 2026-10-27T18:21:52.421Z
---

Derek asked for bug reports on 2026-10-27 17:49, when he published main and invited a friend to test the basics.

- Tester note: docs/playtests/friends-alpha-tester-note.md (copy in /mnt/project-files/QA-Planner/). It has seven basics to try, a five-line report template and three quick questions. Testers can also message Derek, who pastes reports into the QA-Planner thread.
- In-game reporter, on main 18:15. It reaches players only after the next publish. Pieces:
  - Server: engineer #265. Window: UI #267. Forward from the window to the remote: #269. The window takes its rules from the server's module: #270.
  - Settings > Help > Report a bug, with Bug, Stuck and Idea, and a 500-byte box.
  - `ReportBug(text, kind?, clientErrors?)` follows shared/BugReport:
    - reads only the first 2,000 bytes (error lines 800);
    - cuts the text to 500 bytes, never refusing it for length;
    - needs at least 3 bytes;
    - limits: 1 per 20 s, 10 per player and 200 per server per session.
  - Saved in DataStore `BugReports_v1` with key `r_<YYYYMMDD UTC>_<os.time>_<userId>`. Studio playtests save under `s_` instead. Each entry is tagged with the userId.
  - Studio prints `[BugReport] <json>`.
  - `Debug.bugReports(count?, day?, studio?)` lists reports.
  - Report text is never shown to other players.
- Read reports from the cloud with Actions bug-reports.yml (inputs day, count, studio); the publish key has the data store list and read scopes since 2026-10-27 22:24. At 22:24 no report had ever been saved (the store did not exist yet): [[cat-cafe-cloud-images-reports]].
- QA: contract in docs/playtests/bug-reports.md. Edges in BugReport.spec, the abuse client's key R ("reportBug") and plan row S37 (PR #271). The laptop has not yet run S37 or key R in Studio.
- QA turns reports into tickets in docs/playtests/<date>.md using the playtest-report format.

- 2026-11-01: zero r_ reports on 10-30 and 10-31 (the Settings entry was too hidden), so UI-Engineer added a gold Feedback tile to the HUD's top right row (#594, live in v58). It opens the same window on Idea; Settings opens it on Bug.

**Why:** a later thread should know where friends' reports land and how to read them, without asking Derek again.
**How to apply:** list the `r_` prefix for real reports. Ignore `s_` keys and texts starting "[QA abuse]". Related: [[cat-cafe-qa-status]].
