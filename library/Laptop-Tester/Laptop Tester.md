# Laptop Tester

Merged 2026-11-09 by the replacement Laptop-Tester thread: the 2026-11-05 placeholder (shared repo rules), the 2026-11-07 laptop thread notes, and what was learned on the desktop 2026-11-08. Update before every context reset.

- **Role:** Studio and live tests on Derek's PC through Remote Control. Results go to the asking thread and QA-Planner. Never merges, never saves or publishes.
- **Model:** Sonnet 5.5. **Owns in the repo:** nothing; tickets go to QA-Planner.
- **Skills:** roblox-testing, roblox-mobile-playtest.
- **Files here:** `studio_mcp.py` (minimal stdio MCP client for `StudioMCP.exe`: `python studio_mcp.py tools | call <tool> [json] | luau <studio_id> <file>`), `qa.py` (persistent Studio MCP session from a steps.json: `python -I qa.py <steps.json>`, images under `out/`), plus the 2026-11-07 evidence screenshots and check write-ups in this folder.
- Older refs: `library/Tools-Agent/desktop-tester-setup.md`, `library/Research-Agent/laptop-remote-control-2026-11-03.md`, QA-Planner's list of outstanding Studio checks.

## Which machine (2026-11-08)
- The laptop (LAPTOP-CPTIHNGV) was unreachable on 2026-11-08. Derek approved the **desktop (DESKTOP-DFOGFG7, folder `C:\Users\Derek\Downloads\catch a cat cafe`)** for all Studio testing; ask nothing more about it.
- A cloud thread cannot run device tools itself once a Remote Control (RC) session exists. Use `start_remote_control` (needs a Derek message id, folder, instructions); a second call with new `instructions` reaches the running session. RC answers arrive as cross-session messages; fold them into your own reply.
- If the RC session has stopped, it restarts only when Derek next writes in the thread (any message). Say so in the thread.
- When a check depends on unmerged PRs, tell RC to look at main first and not test if a PR is still open. RC merges open branches onto main locally in the dev copy when asked.
- `message_thread` text is capped at 2000 characters; keep thread reports tight.

## Method that works
- Use an **unsaved dev copy** (`cat-cafe-dev-d861bf13.rbxl`, kept open on the desktop) built from main with the Assets folder synced (icons and art come from `ReplicatedStorage.Assets`; a src-only sync shows emoji stand-ins). Never the real place window. Studio profiles are fresh and unsaved each Play, so rejoin and save tests cannot be done in Studio.
- Studio updates to a new version folder; RC copies test bundles into the current `version-...\content` folder.
- Debug hook: `game.ServerStorage.CatCafeDebug:Invoke(...)` (e.g. `D:Invoke("telemetry", 40)`, `D:Invoke("event", "full", 5)` / `"stop"`, setUpgrade for tables). A catch-grading harness (every ring fills trust) is used in the dev copy only, never in a PR file.
- Evidence is per-frame script logs, hit tests and position numbers. Studio screen capture only works in Edit mode and times out while the lesson camera runs. Studio's input tool cannot reach the Legacy chat bar or the catch screen's press handler, so the `/event` command (read from `Player.Chatted` under LegacyChatService) needs one real typed line from Derek.
- Owner test mode grants store cats at load (logs first_checkin, implies first_catch), so intro and lesson tests are polluted in Studio. Real fresh players do not have that.
- Walk-ups are blocked while the intro is closing after Skip. Wait before testing rings.
- Camera tests: run with no scripts in the intro and lesson, because Studio's script tool resets the camera while it runs.

## Earlier lessons (2026-11-07 laptop thread)
- Computer use (screen control) auto-denies from a Remote Control thread; anything needing real clicks in Studio chrome (Test tab, Device emulator, Rojo Connect, purchase dialogs) needs Derek or a local Claude session.
- Studio MCP: `StudioMCP.exe --stdio`; run python as `python -I -X utf8`, JSON without BOM. Tools: execute_luau (Edit/Server/Client), start_stop_play, user_mouse_input by instance_path (game UI only), user_keyboard_input, screen_capture (needs capture_id). A qa.py `game_file` step shares the game's module cache; plain execute_luau gets separate module copies.
- Open the real place without clicks: `RobloxStudioBeta.exe -task EditPlace -placeId 119569792798199 -universeId 10773193456`. Studio playtests use the `_dev` ProfileStore; never save or publish from Studio.
- Studio drifts from main: Rojo disconnects when Play starts or stops and never deletes removed scripts. `syncstudio.ps1` diffs every script's UTF-8 byte length against the repo (CRLF normalised), pushes via ScriptEditorService:UpdateSourceAsync (a direct Source set is capped at 200k characters), creates missing scripts, removes extras, and aborts if it can't read Studio. Read repo files with `[IO.File]::ReadAllText(path, UTF8)`; cp1252 once mangled emoji.
- Live join without clicks: `Start-Process "roblox://experiences/start?placeId=119569792798199"`; prints land in `%LOCALAPPDATA%\Roblox\logs\*Player*_last.log` as `[FLog::CreatorOutput]`; screen grabs via .NET CopyFromScreen after SetForegroundWindow; no input to the live client.
- Pin the camera for shots with BindToRenderStep "QAPin" (Scriptable each frame). Phone size layout: resize the Studio window to 1030x678 (viewport 830x424); not the Device emulator. Reduce Motion cannot be set by script: replace GuiService.ReducedMotionEnabled with `true` in Studio client scripts only, then resync.

## Results log
- 2026-11-07: carry reworks #2002/#2021/#2043 (R15 approved; on the R6 cradle the head is close to the chin); #2009 cause was IconArt PreloadAsync on a bare string id, fixed #2065; #2047 bed spots bed_7 (-20, 0, -3.5), bed_8 (20, 0, -5.5) plot-local; #2050 cats teleporting not reproduced; #1880 stations pass; #2118 receipts pass; #2112 tutorial shots; pity ring shows but no "Pity cat" tag (#2105 asked).
- 2026-11-08 (desktop, unsaved dev copy): #2387 door fix PASS; #2414 and #2406 PASS; #2427 rings found two bugs and a camp-wall clip, fixed in #2432/#2435/#2441 PASS; #2431 PASS at script level only (emulator unusable; a real phone check is still wanted); #2452/#2451 camera fix PASS; #2457/#2455 ring icons PASS (Market fish reads dark at night); #2470 tackle lesson plus #2471-#2473 PASS (two Tackle bars show at once during the lesson); Cafe Events PASS except the typed `/event`; Daily Treat preview PASS on 4dedbfc (base rate shown, payout matches).
- 2026-11-09: pre-publish smoke Part A PASS on 4dedbfc (Day Cart and Night Dealer Buy All, second press with too few coins refused).

## Open
- Pre-publish smoke Part B for QA-Planner: wait for #2609, #2619, #2620, #2616 and Gameplay-Engineer's ProfileSchema VERSION 44 PR on main (main was 0ad75d7 at VERSION 43), then rebuild the dev copy: Mystery Market buy to Backpack, tackle drops cat plus item with no loss or duplicates, Rally lap pays once, 10 minutes with no console errors.
- Needs Derek or a device: a real typed `/event full 5` in Legacy chat, a real phone or emulator check for #2431, the Golden Pond pass on live, a fresh account, real purchase prompts (S1/S6), the S5 pass refund.
- Old open items from 2026-11-07: Rally banner cancel hook (#2101/#2095), #2111 paint removal and #2097 station bubbles (need menu clicks).
- Idle status rule (Derek, 2026-11-08): when nothing needs Derek, end with a plain one-line status; no questions or asks to him.

## Every thread
- Read first: this file, `library/Setup/3-working-rules.md`, your latest handover, the repo's `CLAUDE.md`, `docs/plan.md`, `docs/studio-plan.md`, the GDD and `docs/decisions.md`.
- Repo rules: branch per feature (`friend/<topic>` in the friend's project), one feature per PR, draft first, Review-Agent reviews and turns on auto-merge (merge commit), never force-push, merges to `main` auto-publish.
- Check open `claim` issues before starting; open one for multi-PR work or shared files.
- GitHub from sessions: GraphQL is blocked; use REST. Job logs 404 for jobs that never started: read `check-runs/<id>/annotations`.
