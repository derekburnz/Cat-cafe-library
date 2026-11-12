# Desktop tester setup (moving Studio testing from the laptop)

> **2026-11-12 02:32 UTC (Derek):** everything that was in `Documents` on the desktop PC (DESKTOP-DFOGFG7) was moved into `C:\Users\Derek\Downloads\catch a cat cafe\`. Use only that folder going forward. `Documents` paths in this file are old; the exact new subfolder names are not checked yet.


Derek, Set 5 Q12 (Google Doc, read 2026-11-01 22:23 UTC): "Switch to desktop for now as that will be my main development device". Q13: "Will do just ask the tester agent" (the carry pose check).

The desktop is DESKTOP-DFOGFG7. On 2026-11-01 it serves Remote Control only in `C:\Users\Derek\Downloads` and `Downloads\spotify app files`, neither of which is a repo clone. The laptop (LAPTOP-CPTIHNGV, clone `Documents\cat-cafe`) has been offline since 10-27 23:52 with a held batch of checks.

## What the desktop needs

Most of this was set up on this PC during Phase 0 (docs/setup-guide.md steps 2 to 9) before testing moved to the laptop on 10-26. So the tester's first job is to check each item and fix only what is missing. Each line gives the check command.

| # | Item | Check (PowerShell) | If missing |
|---|---|---|---|
| 1 | Git | `git --version` | `winget install --id Git.Git -e` |
| 2 | Clone of Cat-Cafe at `Documents\cat-cafe` | `git -C $HOME\Documents\cat-cafe remote -v` should show `github.com/derekburnz/Cat-Cafe` | `cd ~\Documents; git clone https://github.com/derekburnz/Cat-Cafe.git cat-cafe`. The repo is public, so pulling needs no sign-in. An old `purr-pot` clone works too after `git remote set-url origin https://github.com/derekburnz/Cat-Cafe.git` |
| 3 | Rokit tools (Rojo 7.7.1, Selene, StyLua 2.1.0, luau-lsp 1.70.x) | `cd ~\Documents\cat-cafe; rokit install; rojo --version` | `winget install Rojo.Rokit`, `rokit self-install`, then `rokit install` in the repo root (setup-guide step 4) |
| 4 | Node LTS (unit specs in tools/cloudcheck) | `node --version` | `winget install OpenJS.NodeJS.LTS` |
| 5 | Python 3 (Studio MCP helpers) | `python --version` | `winget install Python.Python.3.12` |
| 6 | Roblox Studio, signed in | `Get-ChildItem $env:LOCALAPPDATA\Roblox\Versions\*\RobloxStudioBeta.exe` | Install from create.roblox.com. The Start menu entry can be the installer stub, so run it once |
| 7 | Studio as MCP server | `Get-ChildItem $env:LOCALAPPDATA\Roblox\Versions\*\StudioMCP.exe`, then `python studio_mcp.py tools` lists tools | **Derek at the screen**: Studio > Assistant > `...` > Manage MCP Servers > Enable Studio as MCP server |
| 8 | Helper scripts `studio_mcp.py` and `qa.py` | in a folder outside the repo, e.g. `Documents\cat-cafe-qa\` | copy from `/mnt/project-files/Laptop-Tester/` |
| 9 | Test place | `cd games\cat-cafe; rojo build tests.project.json -o QA-<sha>.rbxl`, open it by path in Studio | Local files run saves in mock mode. For DataStore rows (bug report S37), use a dev copy with Game Settings > Security > Enable Studio Access to API Services |
| 10 | Remote Control in the clone | the device list shows `Documents\cat-cafe` on DESKTOP-DFOGFG7 as served | **Derek**: start Remote Control in `Documents\cat-cafe` on the desktop, or approve the prompt when a tester thread asks |

House rules that carry over from the laptop:
- Test only in a local QA copy (`QA-<sha>.rbxl`), never the published place. Close Studio on the published place when you're done, because a Studio session holding it blocks the publish workflow ("Server is busy").
- Nobody clicks in the QA window while it plays itself.
- Pull main before each batch. Report results to QA-Planner and add them to `docs/playtests/<date>.md` through a PR.

## Held batch to run first (from the laptop, QA-Planner)

S41 to S43, abuse key T, A12, S37 and key R, `/` (tackle), `]` (catLock), the Home drop case and test plan 4.3 item 2 (two clients). New since then: the carry pose check (Set 5 Q13: catch a stray and walk with it). Derek said he would do it when the tester asks. Pull the latest list from QA-Planner first. Many rows changed with the Cat Cannon (F84) and the 10-30 fixes.

## Questions parked for Derek

1. Is Roblox Studio installed and signed in on the desktop, and is the Cat-Cafe clone at `Documents\cat-cafe` (or an old `purr-pot` folder somewhere else)?
2. When you're next at the desktop, can you start Remote Control in the clone folder (or approve the prompt) and turn on Studio's MCP server switch, so the tester can take over?
3. Should the laptop tester be retired, or kept as a second Studio client for two-player tests (test plan 4.3)?
