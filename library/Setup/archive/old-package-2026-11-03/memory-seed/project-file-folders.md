---
name: project-file-folders
description: Rules for the /mnt/project-files library: one folder per thread named after the thread, root README, Derek/ is read only, artifacts only alongside a file
metadata:
  type: feedback
---

Copied from Derek's project rules (2026-10-27) when this project was set up.
- Each thread keeps its files in /mnt/project-files/<Thread-Name>/, named exactly like the thread. A thread gets a folder once it has files. Nothing loose at the root except README.md.
- Previews, sheets, plans and write-ups are files in the thread folder, updated in place, linked by path. Artifacts and Claude Docs are allowed (Derek 2026-11-02) but never alone: the same content is saved as a file in the folder, because only the library syncs to the other project.
- A thread keeps only the attachments it is using and moves the rest into its folder.
- Don't copy repo files into the library; link the repo.
- Stale files: the owner moves them into _to-delete/ and asks the person once before deleting.
- Derek/ is Derek's project, replaced by each sync: read only. Setup/ is the collaborator package.
- Everything else is copied to Derek's project daily, so no secrets and nothing private.

**Why:** thread libraries filled up with stale copies; the library is also the other project's view of our work.
**How to apply:** put every handoff in the thread's own folder; see [[thread-routing]], [[cat-cafe-collab]].
