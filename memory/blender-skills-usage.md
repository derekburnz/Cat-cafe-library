---
name: blender-skills-usage
description: Derek wants all Blender work to use the EL4CTEO/blender-skills toolkit in .claude/skills; how cloud threads run it headless and what it found
metadata:
  type: feedback
  modified: 2026-10-27T16:00:54.413Z
---

Derek 2026-10-27 15:59 (project chat): "confirm with the agents working with blender that it is using the github blender tool kit I sent before". He means EL4CTEO/blender-skills (copied 2026-10-26: blender-core, blender-export-pipelines, blender-game-optimization, blender-retopology-uv, blender-asset-qa; see .claude/skills/THIRD_PARTY.md). Until then the Model-Agent's builds and renders used only the repo's own generator in assets/cat-cafe/blender and never called those scripts.

The skill scripts expose `run(**kw)` and import fine in the cloud bpy pip module (Blender 5.2.3), no `blender` binary needed: put `.claude/skills/blender-asset-qa/scripts` and `.claude/skills/blender-game-optimization/scripts` on sys.path, then `qa_check.run(objects=[...], profile="roblox")` and `mesh_stats.run(objects=[...], budget="roblox")`. First run on the new A and B cat bodies: 630 to 730 tris, 1 material, budget fine; z-fighting in sit LegF1/LegF2 (5 pairs each), Sit Body vs Tail (3), walk LegB2 (2); back-to-back hidden faces on Eye1/Eye2/Head. "Zero-area UV faces" errors are by design (every face UV'd to a palette swatch centre) and are accepted, reported as such.

**Why:** Derek sent the toolkit so the asset work follows a known QA and export standard, and it catches overlaps the old gate missed.
**How to apply:** any thread building or editing meshes runs blender-asset-qa (roblox profile) and blender-game-optimization on each asset before calling it done, follows blender-core's bpy rules and checks FBX settings against the blender-export-pipelines `roblox` preset. ahujasid/blender-mcp is only for live Blender on Derek's PC. Pipeline details: [[cat-cafe-asset-pipeline]], bodies: [[cat-cafe-cat-bodies]].

Derek 16:01: keep using the toolkit on everything and re-check every model already made with it. Derek 16:02: for each model the toolkit fixes, render a before and after side by side (old left, fixed right, same camera, no placeholder figures), save under /mnt/project-files/Model-Agent/ and post it; the fix PRs stay unmerged (no automerge label) until Derek says better or worse.

2026-10-27 17:00 status: toolkit fixes for 33 non-cat models are in PR #258 (branch assets/toolkit-qa-fixes), held unmerged with no automerge label until Derek picks from the before/after sheets in /mnt/project-files/Model-Agent/toolkit-qa/. Repo tool assets/cat-cafe/blender/toolkit_qa.py (in #258) runs both toolkit scripts plus a locator that names the builder file:line per finding and writes exports/toolkit_qa.md; in the cloud bpy module import bpy before bmesh. Judging rule: a z-fight only matters between different colours that are not buried or on the floor; fix with a 0.01 stud move; floating gaps under 0.05 studs are invisible. All 80 new cat models (bodies PR, branch assets/cat-bodies-v2) pass with zero toolkit findings. If #258 merges after the bodies PR, rebase it and rerun its partial build (manifest, gates, sheets are generated and will conflict).


---

## Merged from branch `friend` (the friend's project), 2026-11-05

---
name: blender-skills-usage
description: Model-Agent (and anyone touching Blender) uses Derek's toolkit EL4CTEO/blender-skills for every asset; where the copies live and how to add missing skills
metadata:
  type: feedback
---

Every Blender task in this project uses the toolkit at https://github.com/EL4CTEO/blender-skills (Derek's rule since 2026-10-27, restated by the person here 2026-11-03).

- Copied into the game repo's `.claude/skills/`: blender-core (read first, it routes), blender-asset-qa, blender-export-pipelines, blender-game-optimization, blender-retopology-uv. Upstream commit and copy rules: `.claude/skills/THIRD_PARTY.md`.
- On every asset before calling it done: blender-asset-qa (`--profile roblox`) and blender-game-optimization (`roblox` budget), plus the asset-qa gate in `build_all.py` (`assets/cat-cafe/blender/toolkit_qa.py` runs both). Check FBX settings against the blender-export-pipelines `roblox` preset.
- Missing skill (rigging, PBR, baking, animation...): copy the whole folder from upstream, read its SKILL.md first, add a row to THIRD_PARTY.md, in a PR. Never edit a copied skill in place.
- In cloud sessions the scripts run in the bpy pip module (no Blender binary): put the skill `scripts/` folders on sys.path; import bpy before bmesh. Zero-area UV findings are by design (palette swatches).
- Upstream was at fb92cfb on 2026-11-03; our copies are from 71d031d (2026-10-16). Re-copy only after reading the new versions.

**Why:** Derek sent the toolkit so asset work follows a known QA and export standard; it catches overlaps the old gate missed.
**How to apply:** Model-Agent's brief names this file. Derek's fuller history: `git show origin/main:memory/blender-skills-usage.md`.
