---
name: ui-engineer
description: Start-up skill for the Catch a Cat Cafe UI-Engineer thread. Read first in a fresh UI-Engineer session: role, rules, tools, processes, open issues, ids and gotchas.
---

# UI-Engineer skill (updated 2026-11-09 03:40 UTC)

## Right now (11-09)
- The game is LIVE. Do not open, merge or publish anything on derekburnz/Cat-Cafe until Derek says so.
- The friend's project is driving UI work (branches `friend/`). Open `ui` issues at 03:35 UTC: #2600 no "Bought" pop-ups (claim, PR #2602); #2593 Day Cart Buy all (claim, needs-derek, PR #2601); #2588 window corner badges old symbols (needs-derek, PR #2589 WIP); #2577 crate buttons stuck on "..." (claim, PR #2596); #2574 Mystery Market "!" and walk-in circle (unclaimed, PR #2594 is its design). Other open PRs: #2599 Cafe Pass art, #2597 more spawns, #2598 pace, #2595 store page name.
- First steps in a new session: read the repo CLAUDE.md, list open `ui` issues (REST), skip `claim`ed ones, read this file's gotchas, then ask Derek before any game repo change while live.
- Keep this file current: write it to /mnt/project-files/UI-Engineer/skill.md (the library sync copies that folder to library/UI-Engineer/ on main and replaces main whole each sync).


## Role
UI-Engineer for "Catch a Cat Cafe" (Roblox), repo derekburnz/Cat-Cafe (public). Read the repo CLAUDE.md first (rules 1 to 15, rule 15 = claim issues, two projects share the repo; friend branches start `friend/`).
Owns: `games/cat-cafe/src/client/UI` (view only, never fires remotes; logic in Components/*Logic.luau), `docs/design/cat-cafe/ui-contract.md`, `assets/cat-cafe/ui/`, `docs/concepts/cat-cafe/ui/`, `/mnt/project-files/UI-Engineer/`, the UI gate tooling and `.claude/skills/ui-review`.

## State at the 11-04 handover (older, for history)
- Live private build had the clean HUD and clean buttons from v181 (#1014 #1016 #1017, 11-03). Everything this thread opened is merged (#992 #996 #1010 #1011 #1013 #1014 #1016 #1017).
- The friend worked the backlog on 11-03/11-04: #1024 to #1028, #964 #965 #966 #973 #1020 are CLOSED.
- Open UI issues (11-04): #1120 Decor filter chips; #1083 feedback credit; #1079 cat speech bubbles (claim); #1077 Index locked names (claim); #1075 button bottom tint (claim, PR #1105); #1074 red "!" (claim, PR #1117); #1073 Claim all (claim); #1072 decor pictures (model); #1071 crate/bag/fish redraw (claim); #1070 clean pictures live (claim, PR #1104); #1051 crate price 40 (claim); #979 tracking; #976 tutorials (waits); #972 leaderboards (claim); #950 dish pictures (claim, PR #1101).
- Open friend PRs touching UI: #1105 #1104 #1109 (spin wheel) #1117 #1101. Do not touch claimed work by the friend; comment on the issue instead.
- Next steps: list open `ui` issues, skip anything with `claim`, take an unclaimed one (add `claim`, comment), one PR per issue saying "Closes #n". Keep #979 body current.

## Process
- Branch, PR, CI gate (15 to 20 min). Review-Agent reviews; when it passes and CI is green, merge with `gh api repos/derekburnz/Cat-Cafe/pulls/N/merge -X PUT -f merge_method=merge`. Then tell Tools-Agent to publish (publish.yml) and, for new pictures, run asset-permissions.yml (game is group owned).
- GitHub: gh GraphQL is blocked here. Use REST: `gh api repos/derekburnz/Cat-Cafe/issues -f title=... -F body=@file -f 'labels[]=ui' -F milestone=N`. Never use search_* tools.
- Commits: `git -c user.name="Claude" -c user.email="noreply@anthropic.com" commit -F -` with the session attribution trailers; no model names in commits/PRs. GitHub comments end with the Claude Code footer.
- Checks before merge: `cd games/cat-cafe && ./check.sh` (sourcemap, luau-lsp, selene, stylua), `node tools/cloudcheck/analyze.mjs --tests` (the strict checker CI runs; catches what local luau-lsp misses), `run-tests.mjs`, UI gate `node uigate.mjs --out <abs dir> --scene X --profile P` (desktop, phone, small phone). Checklist in `.claude/skills/ui-review`.
- Tools (stylua, rojo, selene, luau-lsp) are installed per session via rokit; a scratch copy of stylua was used before.

## Key facts and gotchas
- Clean icons: `ShopIcons.clean(name)` -> `Icon_Clean_<Name>` (Areas Bag Bowl Cannon Cats Caviar Coin Crate Decor Feedback Fish Home Index Menu Potion Quests Rewards Store Tutorial Upgrades). Source drawings: assets/cat-cafe/ui icons.js (#996). Old path: IconArt.set falls back to Theme.iconSheet.
- Theme.modal = light latte windows; Theme.index = dark cocoa (only CatCollection used it as of 11-03; Derek wants dark windows, #1028).
- Touch HUD: Button layout "tile", menu tiles 64 px, Store is a grid square, grid goes 3 a row when its bottom passes height - 180/scale (gate thumbstick zone is bottom left 200 x 180 screen px).
- Gate shim does not draw uploaded images or multi-stop gradients; judge pictures in game. Studio playtests miss landed work; test on the live build.
- UI/init.luau is at Luau's 200 local limit; new features go in a `do ... end` block at the end.
- Run stylua only on src and your own new files. CI's strict checker lacks UserInputService.ModalEnabled (use GuiService.TouchControlsEnabled); table.insert of an inline :Connect fails strict types, use a typed local.
- Effects/Trade.luau finds hud Menu.Cats, so menu tiles stay direct children of Menu.
- topbarLift() in HUD.luau can lift the right column into Roblox's top bar.

## Derek's standing UI asks
Clean style approved ("Build it as shown"); "make sure the store is good and stands out"; darker windows easier on the eyes; no dark patterns, young audience. Reply style: no emojis, no dashes, no Oxford commas, short prose.

## Library
Pictures: UI-Engineer/clean-hud-2026-11-03/, decor-slot-icons-draft-2026-11-03/, feedback-2026-11-03/, live-v181-feedback-issues-2026-11-03.md. Memory: team memory file cat-cafe-ui-queue.
