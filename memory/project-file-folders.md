---
name: project-file-folders
description: Layout and rules of the /mnt/project-files library: one folder per thread named after the thread, root README, no repo copies (cleaned 2026-10-27)
metadata:
  type: feedback
  modified: 2026-10-27T15:13:31.245Z
---

Derek (2026-10-27 14:51): any thread attachment not in current use moves out of the thread library into the project file library, in a folder named after the thread or agent (QA-Planner/, Sound-Agent/ and so on). New files a thread writes for others go in that folder too. Derek 14:53: "the naming conventions can be fixed one is “asset artist” but we dont have that thread", so folder names are thread names (Design-Agent, Model-Agent, UI-Engineer), never role names like asset-artist. Derek 14:54: clean the library, remove old setup files, old sketches and mockups, make it easy to navigate.

Cleanup by Planning-Manager, 2026-10-27 ~15:05: the old repo mirror /mnt/project-files/cat-cafe/ is retired (every file was in git or a superseded draft; Model-Agent cleared its uncommitted exports). Root holds only README.md (layout and rules), uploads/, and thread folders: Design-Agent (round3-pictures/, round3-shiny-options.png, gavin-reference/ with Gavin's two Model Concept images, which exist nowhere else), Model-Agent (stray/worker/themed drafts, cat_poses_1/2, wip/), UI-Engineer (24 reference screenshots + README), Sound-Agent (current previews only), Laptop-Tester (studio_mcp.py, qa.py), QA-Planner (empty, kept for handoffs), Planning-Manager (offline copy of the Three Game Sketches page). The README also indexes published artifacts by owner: the UI plan is current; Three Game Sketches was deleted; Purr Pot UI Mockups is retired and waits on Derek to delete it from a computer (the delete prompt can't be approved on his phone). Since 19:50 the README is also the thread routing guide ([[thread-routing]]). By 19:50 Tools-Agent and Animation-Engineer had folders too; repo-only threads (Gameplay-Engineer, VFX-Agent, Review-Agent) have none, and a thread gets a folder only once it has files. uploads/hearth/6ece5e83-... is roblox-dev-plan.md.

**Why:** the thread libraries were filling up with stale copies that the repo already holds.
**How to apply:** nothing loose at the root; don't copy repo files into the library, link the repo. Put handoffs in /mnt/project-files/<Thread-Name>/ and delete or retire them when stale. Leave uploads/hearth/ in place since threads read it by path. Permanent folder deletes on the mount get blocked by the auto-mode safety check unless Derek OKs them directly, so move stale files into one holding folder (_to-delete/) and ask him with a decision card. See [[cat-cafe-qa-status]].

UPDATE 2026-11-02 19:05 (Derek): artifacts and Claude Docs are allowed again, but every important deliverable must ALSO be a file in /mnt/project-files/<Thread-Name>/ so it syncs to the private library repo (derekburnz/Cat-cafe-library) for Gavin's project; an artifact alone is not enough. Earlier rule, kept for history: Derek 2026-10-27 21:53: no more artifacts or Claude Docs. Every thread keeps pages, plans and previews as files in its own folder and updates the file instead of publishing. By 21:57 all project artifacts were deleted; their content lives on as files: VFX-Agent/effect-drafts.html, Tutorial-Agent/intro-cutscene-storyboard.html, Planning-Manager/three-game-sketches-2026-10-25.html. The UI plan (a Claude Doc) was lost in the cleanup; UI-Engineer rebuilt it word for word at 22:11 as UI-Engineer/ui-plan.md plus ui-plan-hud-layout.svg. Dead artifact .link files were removed.


---

## Merged from branch `friend` (the friend's project), 2026-11-05

---
name: project-file-folders
description: Rules for the /mnt/project-files library: one folder per thread named after the thread, root README, Derek/ is read only, artifacts only alongside a file
metadata:
  type: feedback
---

Copied from Derek's project rules (2026-10-27) when this project was set up. Without Projects, /mnt/project-files/ means library/ on branch friend and Derek/ means branch main (library/Setup/0-without-projects.md).
- Each thread keeps its files in /mnt/project-files/<Thread-Name>/, named exactly like the thread. A thread gets a folder once it has files. Nothing loose at the root except README.md.
- Previews, sheets, plans and write-ups are files in the thread folder, updated in place, linked by path. Artifacts and Claude Docs are allowed (Derek 2026-11-02) but never alone: the same content is saved as a file in the folder, because only the library syncs to the other project.
- A thread keeps only the attachments it is using and moves the rest into its folder.
- Don't copy repo files into the library; link the repo.
- Stale files: the owner moves them into _to-delete/ and asks the person once before deleting.
- Derek/ is Derek's project, replaced by each sync: read only. Setup/ is the collaborator package.
- Everything else is copied to Derek's project daily, so no secrets and nothing private.

**Why:** thread libraries filled up with stale copies; the library is also the other project's view of our work.
**How to apply:** put every handoff in the thread's own folder; see [[thread-routing]], [[cat-cafe-collab]].
