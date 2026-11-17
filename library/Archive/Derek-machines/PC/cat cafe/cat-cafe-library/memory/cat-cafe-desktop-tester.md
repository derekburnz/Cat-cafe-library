---
name: cat-cafe-desktop-tester
description: Studio testing moves from the laptop to Derek's desktop DESKTOP-DFOGFG7 (Set 5 Q12, 2026-11-01); setup checklist file and the open device questions
metadata:
  type: project
  modified: 2026-11-01T22:25:47.454Z
---

Derek answered Set 5 in the Google Doc (read 2026-11-01 22:23 UTC). Q12: "Switch to desktop for now as that will be my main development device". Q13, the carry pose check: "Will do just ask the tester agent".

- Desktop: DESKTOP-DFOGFG7. On 11-01 it served Remote Control only in `C:\Users\Derek\Downloads` and `Downloads\spotify app files`, so no tester can run there until Derek starts Remote Control in a clone folder.
- Laptop: LAPTOP-CPTIHNGV, clone `Documents\cat-cafe`. Offline since 10-27 23:52 with QA-Planner's held batch.
- Setup checklist: /mnt/project-files/Tools-Agent/desktop-tester-setup.md (Tools-Agent, 11-01). Each item has a check command: Git, a Cat-Cafe clone at Documents\cat-cafe, Rokit tools, Node, Python, Studio, the Studio MCP switch (Derek at the screen), helper scripts from /mnt/project-files/Laptop-Tester/ (studio_mcp.py, qa.py), a QA test place from tests.project.json, and Remote Control in the clone.
- Parked for Derek:
  - Is Studio installed and is the clone on the desktop?
  - Can he start Remote Control in the clone and flip the MCP switch?
  - Retire the laptop, or keep it as a second client for two-player tests?

**Why:** the tester thread refuses messages while parked, so the next tester session needs the checklist without asking Derek again.
**How to apply:** when Derek starts Remote Control on the desktop, give the tester the checklist and QA-Planner's current batch. Related: [[cat-cafe-qa-status]], [[thread-routing]].
