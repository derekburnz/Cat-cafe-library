# UI-Engineer context (for a fresh session, written 2026-11-04 15:10 UTC)

## Role
UI-Engineer for "Catch a Cat Cafe" (Roblox), repo derekburnz/Cat-Cafe (public). Read the repo CLAUDE.md first (rules 1 to 15, rule 15 = claim issues, two projects share the repo; friend branches start `friend/`).
Owns: `games/cat-cafe/src/client/UI` (view only, never fires remotes; logic in Components/*Logic.luau), `docs/design/cat-cafe/ui-contract.md`, `assets/cat-cafe/ui/`, `docs/concepts/cat-cafe/ui/`, `/mnt/project-files/UI-Engineer/`, the UI gate tooling and `.claude/skills/ui-review`.

## State at handover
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
