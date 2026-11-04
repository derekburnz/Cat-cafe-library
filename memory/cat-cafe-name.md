---
name: cat-cafe-name
description: FINAL NAME "Catch a Cat Cafe" (Derek 2026-11-02 18:42, no hyphens); history from Purr Pot and the "Cat Cafe" placeholder, and the code names that stay on the cat-cafe slug
metadata:
  type: project
---

On 2026-10-27 Derek said "change everywhere it says purrpot to cat cafe as the place holder for now". PR #157 (merged, main 1ac4eba) did it: in-game Alley mural reads CAT CAFE, all docs, CLAUDE.md, agents, skills and comments say Cat Cafe. Code names now follow the permanent `cat-cafe` slug: Studio debug bridge `game.ServerStorage.CatCafeDebug:Invoke(...)` (PurrPotDebug is gone), `_G.CatCafeAbuse`, log prefix `[CatCafe]`, DataStore `CatCafeProfiles` (`CatCafeProfiles_dev` in Studio; old PurrPotProfiles_dev data left untouched). Kept: past decisions.md entries and Gavin's feedback records. Derek then renamed the GitHub repo to `derekburnz/Cat-Cafe` (git push shows the redirect, 2026-10-27 12:37 UTC). Cloud threads whose allow-list still says `derekburnz/purr-pot` can push and call GitHub tools with repo `purr-pot` (redirect), but `subscribe_pr_activity` gets no events, so check CI with get_check_runs; subscribing with `Cat-Cafe` is refused.

Name research 2026-11-02 (Research-Agent/game-names-2026-11-02.md, 81 names vs Roblox search and 326 chart games; rerun tool Research-Agent/name-check/name_search.py). Shortlist was Catch-a-Cat Cafe, Build a Catfe, Catch Every Cat. Dropped: Build a Catfe/Build a Cat Cafe (pun too subtle for kids, "Build a" promises construction, two games use "Build a Cat Cafe": ByteSpell 84075780019538 dead, "Erm I am Group" 127375628152144 decorating tycoon 5.4k visits), Steal a Cat (taken, misleading), Lucky Cat Cafe (Big Hero 6), Meowtown, Mew and Brew, Purrista, Catfe (real cafes). Roblox search treats hyphens as spaces (tested). DECIDED 2026-11-02 18:42 (Derek, after friends' poll feedback): **Catch a Cat Cafe**, written without hyphens, plain "Cafe". Rechecked 18:44: still no Roblox game with the name (nearest: "Catch a Cat! 🐱", 25 playing). Title on Roblox with a tag, e.g. "[🐾 NEW] Catch a Cat Cafe"; first description line keeps "cat cafe" and "catch cats". Handed to Tools-Agent (store page, thumbnails) and the coordinator (decisions.md, CLAUDE.md working title, mural via Model-Agent) 18:45.

Tools-Agent PR #881 (11-02 18:55): decisions.md entry, CLAUDE.md name line, store-page.yml (show | set the experience name and description from games/cat-cafe/tools/opencloud/store-page.txt; Roblox keeps them on the root place, Places PATCH, universe.place:write), CATCH A CAT CAFE logo on Home test pictures N and P.

Derek 19:30 (Model-Agent thread): in-world signs, "Cat Cafe Town" and the Alley mural KEEP the Cat Cafe wording; sign rename #885 closed. Recorded in decisions.md and CLAUDE.md (#890).

**Why:** "Cat Cafe" is crowded on Roblox search (growth comps.md), so a real name is still to come; slug-based code names survive that rename.

**How to apply:** player-facing text uses "Catch a Cat Cafe" from 11-02; until the rename lands, docs may still say "Cat Cafe". Write and CatCafe* in new identifiers; never reintroduce Purr Pot. When the final name lands, only prose and the mural label change. The mural's FBX/GLB exports still show PURR POT until the asset-artist re-runs Blender (the Rojo model.json is already fixed). Related: [[cat-cafe-scaffold]], [[cat-cafe-design]].
