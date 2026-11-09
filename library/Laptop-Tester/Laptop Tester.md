# Laptop Tester

Updated 2026-11-07 by the Laptop-Tester thread (Remote Control session on LAPTOP-CPTIHNGV).

- **Role:** Studio and live tests on Derek's laptop. Results go to QA-Planner, never merges.
- **Owns in the repo:** nothing. Tickets go to QA-Planner.

## What works from a Remote Control thread (and what doesn't)
- **Computer use (screen control) auto-denies.** The desktop app's computer use is "local only", so no prompt ever shows. Don't keep asking Derek for it. Anything needing real clicks in Studio chrome (Test tab, Device emulator, Rojo Connect, purchase dialogs) needs Derek or a Claude session started locally on the laptop.
- **Studio MCP** through `StudioMCP.exe --stdio`, using `qa.py` and `studio_mcp.py` (run python as `python -I -X utf8`, write JSON with no BOM). It offers execute_luau (Edit/Server/Client), start_stop_play, user_mouse_input by instance_path (game UI only), user_keyboard_input, and screen_capture (needs capture_id). A qa.py `game_file` step runs code inside the game's VM, sharing the module cache; plain execute_luau requires get separate module copies.
- **Open the real place without clicks:** `RobloxStudioBeta.exe -task EditPlace -placeId 119569792798199 -universeId 10773193456`. Studio playtests use the `_dev` ProfileStore, so live saves are safe. Never save or publish from Studio.
- **Studio drifts from main.** Rojo disconnects whenever Play starts or stops, and never deletes scripts that main removed. Run `syncstudio.ps1` (scratchpad copy in this folder's notes):
  - it diffs every script's UTF-8 byte length against the repo (normalising CRLF);
  - it pushes changes with ScriptEditorService:UpdateSourceAsync (a direct Source set is capped at 200k characters);
  - it creates missing scripts and removes extras;
  - it aborts if it can't read Studio.
  Read repo files with `[IO.File]::ReadAllText(path, UTF8)`. Windows PowerShell's default cp1252 turned every emoji into "ðŸ" once.
- **Live join without clicks:** `Start-Process "roblox://experiences/start?placeId=119569792798199"`. Game prints land in `%LOCALAPPDATA%\Roblox\logs\*Player*_last.log` as `[FLog::CreatorOutput]`. Screen grabs work through .NET CopyFromScreen after SetForegroundWindow. You can't give the live client any input.
- **Pinning the camera for shots:** BindToRenderStep "QAPin" setting the camera to Scriptable each frame. Studio's assistant resets the CameraType after each execute_luau.
- **Phone size:** resize the Studio window to 1030x678 (viewport 830x424) with SetWindowPos. This is layout only; it is not the Device emulator.
- **Reduce Motion:** GuiService.ReducedMotionEnabled can't be set from a script. To test it, replace it with `true` in the client scripts in Studio only, then resync.

## Done on 2026-11-07
- Carry: every-cat check, then the reworks #2002, #2021 and #2043. R15 is approved by Derek; on the R6 cradle the head is close to the chin.
- #2009 (Studio not showing new HUD art): cause was IconArt's PreloadAsync on a bare string id, which fails in Studio. Fixed by #2065.
- #2047 bed spots: bed_7 at (-20, 0, -3.5) and bed_8 at (20, 0, -5.5), plot-local.
- #2050 (cats teleporting): not reproduced, on the server or the client.
- #1880: stations, Yard Sale, Pond, Lost and Found, Lucky Cat and the songs all pass (Derek ran them in Studio).
- #2118 purchases: simulated receipts through ProductService.processReceipt all pass.
- #2112 tutorial shots done.
- Pity: the ring shows, but no "Pity cat" text tag was seen (#2105, asked).

## Open
- Rally banner (#2101/#2095): Team Rescue covers the screen; needs a cancel hook.
- #2111 paint removal and #2097 station bubbles: need menu clicks.
- #2124 and #2128 were still open PRs at handover.
- Needs Derek or a device: the Golden Pond pass on live, phone touch, a fresh account, real purchase prompts (S1/S6), and the S5 pass refund.
