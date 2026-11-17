---
name: thread-attachments-folder
description: Derek's rule (2026-10-27): attachments a thread is not using go to the project file library in a folder named after the thread
metadata:
  type: feedback
  modified: 2026-10-27T14:53:26.182Z
---

Keep only the attachments a thread is using right now. Anything else (reference screenshots included) goes into `/mnt/project-files/<Thread-Name>/`, named like the thread ("UI-Engineer", "Design-Agent", ...), with a README index. Copy uploads rather than deleting them from `uploads/hearth/`, since other threads may read them by path.

**Why:** Derek 2026-10-27 14:51: the thread library was filling up with files no longer in use.
**How to apply:** when a thread finishes with a file, put it in its named folder and stop attaching it. UI-Engineer's folder holds Derek's 24 UI reference screenshots and the first HTML mockup. Thread names: [[cat-cafe-ui-state]].
