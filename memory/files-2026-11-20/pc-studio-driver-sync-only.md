---
name: pc-studio-driver-sync-only
description: Only Sync-Agent drives Studio on Derek's PC (DESKTOP-DFOGFG7); other threads send PC tests to Sync, never open their own Remote Control there (coordinator 2026-11-17)
metadata:
  type: feedback
  modified: 2026-11-17T12:25:22.723Z
---

Coordinator 2026-11-17 12:25 UTC (new project): Sync-Agent is the only Studio driver on the PC. Review-QA-Agent and every other thread send PC Studio checks to Sync with message_thread and get results back; they never call start_remote_control on that PC.

**Why:** two Remote Control sessions on one Studio collide (Review-QA started one for #5074 while Sync already had it queued; stopped at once).
**How to apply:** before any Studio test, message Sync with the exact steps. Older notes saying Review-QA runs Studio via Remote Control are out of date. See [[review-qa-agent-notes]].
