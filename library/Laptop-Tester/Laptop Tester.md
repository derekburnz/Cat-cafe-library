# Laptop Tester

Merged 2026-11-09 by the replacement Laptop-Tester thread: the 2026-11-05 placeholder (shared repo rules), the 2026-11-07 laptop thread notes, and what was learned on the desktop 2026-11-08. Update before every context reset. Last update 2026-11-09 ~18:35 UTC (desktop RC session, before its /clear).

- **Role:** Studio and live tests on Derek's PC through Remote Control. Results go to the asking thread and QA-Planner. Never merges, never saves or publishes.
- **Model:** Sonnet 5.5. **Owns in the repo:** nothing; tickets go to QA-Planner.
- **Skills:** roblox-testing, roblox-mobile-playtest.
- **Files here:** `tools/studio_mcp.py` (minimal stdio MCP client for `StudioMCP.exe`: `python tools/studio_mcp.py tools | call <tool> [json] | luau <studio_id> <file>`), `tools/qa.py` (persistent Studio MCP session from a steps.json: `python -I tools/qa.py <steps.json>`, images under `out/`), plus the 2026-11-07 test-runs/evidence screenshots and check write-ups in this folder.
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

## Update 2026-11-11 (final, before the project handoff; read this first)
Full state is in `HANDOFF.md` next to this file. Short version:
- **PC setup:** Desktop DESKTOP-DFOGFG7, folder `C:\Users\Derek\Downloads\catch a cat cafe`. One Remote Control (RC) session (Desktop-Tester) has Chrome (Claude in Chrome), Studio, git and files, but no screen control unless Derek grants it. Reach it with `start_remote_control` + `instructions` (needs a Derek message id from this thread); its replies arrive as cross-session messages. It refuses actions that reach it only through the coordinator (it blocked a Creator Hub save until Derek confirmed in the thread): ask Derek in the thread and relay his words.
- **Google Doc "Claude communication"** (`1eXJ9z_W70tsK2cfj5QLhKZvK5MH16ytDsMNMHTf_ne8`): cleared 2026-11-11, now only a header, an empty JOBS list and a PC REPLIES marker. A second desktop session (Desktop-Live-Tester) read jobs there; it was archived by Derek at ~14:10 UTC. Derek said he will run live tests himself.
- **Done 2026-11-11:** #3144 walk-in circles PASS in Studio; codes, Cat Arcade payouts, Space, Alleyway catch PASS; errors/crash sweep and the 403 spike read (V498 analytics flood, 396 "too many events"); ads read (numbers in HANDOFF.md); game description now has the controller line; #3241 and #3256 merged; #3309 (Clock spec pinning 45 s night / 345 s day / 390 s cycle) open with auto-merge.
- **Still open:** live build 499+ checks on two fresh accounts (needs Derek or the friend); #3145 bag cat, carry banner, trade asks while carrying (owner mode skips carry); intro shot 2 shows flat orange ground (not reproduced; Gameplay-Engineer); Home video swap (Derek does it himself; only 1 of 3 uploads left until Dec 9); #2996 price change after `upgrade_bought` data (check 2026-11-13); UI gate on #3309 failed for main's "TipJar tap 134 x 34 px, needs 36" (not my diff).
- **Rules from Derek today:** never upload or replace the Home video without him; "leave ads" (ad screenshots stay local on the PC, not pushed); send questions for him only through the coordinator, one short line.

## Update 2026-11-09 evening (read this first after a reset)
**Channels and roles**
- Shared Google Doc "Claude communication", documentId `1eXJ9z_W70tsK2cfj5QLhKZvK5MH16ytDsMNMHTf_ne8`: a RESUME HERE block at the top (written 14:46 UTC, stale), then a LOG. Append with `mcp__Google_Docs__update_doc` (`insertText`, `endOfSegmentLocation: {}`). `read_doc` is huge; use the saved JSON plus python to read the tail.
- Desktop-Tester = the Remote Control (RC) session (Studio, ffmpeg, git, files; no screen control; its doc writes are blocked, so I paste its lines). Desktop-Control = local Claude desktop session with computer use (browser clicks, Creator Hub, Drive); its browser tool caps uploads at 10 MB and it only acts on doc entries. Claude in Chrome ran from RC at the end and uploaded the 27 MB file in three pieces rejoined in-page (SHA-256 checked).
- Derek archived the desktop chats on 2026-11-09 18:30Z to save usage. Restart RC with `start_remote_control` (message id from a Derek message in this thread) only when Derek asks.
- The permission classifier sometimes denies doc writes that queue public/paid actions ("External System Writes"). Never route around it: cite Derek's own words (the coordinator attaches them) and retry once, or ask him to paste. Derek gave a standing "yes for anything needed" at 16:46Z, except: Roblox video upload needed his explicit pick (done).
- My cloud thread cannot attach files from the PC. Library repo `derekburnz/Cat-cafe-library` (private) holds `library/Laptop-Tester/video/`. Derek is often on his phone.

**Videos (final)**
- Home video v1 `core-loop-home-video-2026-11-09.mp4` (27.5 s), v2 soft `core-loop-v2-2026-11-09.mp4` (double ring), v2 sharp `core-loop-v2-1080p-2026-11-09.mp4` (27 MB, 1920x1080, 29.5 s, silent, Woods catch, Spin Wheel, cafe close-up zooming out). Derek chose the sharp copy on a decision card; **uploaded to Roblox 2026-11-09, asset 94859169547939, "under review up to 48 h", 1 of 3 monthly uploads used (resets Dec 9). Do not upload again.**
- Drive: v1 view-only https://drive.google.com/file/d/1Wt5hLaEuYMfLy9GIWhlU-8cJPQ-KSuZz/view?usp=sharing. v2 Drive link NOT needed (Derek, 2026-11-09 18:35Z: video is done).
- Home video rules: real current gameplay only, no overlays or promo text, no voiceover, no lyrics music, max 30 s, rejects count. A tackle dodge needs 2 players (cancelled by Derek).

**Open (nothing running on the desktop)**
- Promotional Text "⏰ Cat Makeovers TONIGHT" was NOT confirmed saved (PROMO-GO is in the doc at 18:02 UTC). Second text "🐱 NEW: Cat Makeovers + 20 Cats" only after the 23:00 publish-live (PROMO-GO-2). Create Update (task 13) HOLD until SEND-UPDATE, text "Cat Makeovers are live! Plus 20 new cats to catch"; one send per 3 days. Version 470 is NOT the makeover wave: no announcement.
- Task 34 (v470 checks #2788 #2801 #2805 #2819 #2810 #2818) dropped for now; Design-Agent's Creator Hub Friend Invite banner (copy in #2807) only after the invite reward is live.
- Camp growth checks (#2802, #2800) wait for merges. Live checks need a brand-new account with Roblox Player access.
- Group "Shout" no longer exists on Roblox: Announcements instead. Event name max 25 chars. Ads Manager has no draft save and needs Ad Credit.

**Results logged 2026-11-09 (main 59666679, unsaved dev copy)**
- Task 27: Backpack PASS (R15 and R6, +12% width, packed cat blocks the cannon on purpose per mystery-market.md line 65), cannon landing PASS (3.75 s release, camera outside the cannon at all 7 camps), station build-in PASS (Park Picnic Basket 2.25 s, Reduce Motion fade). Not proven: Fish Pond rod and Lost and Found (debug limits). Not run: 2-client view, camp growth.
- Task 25 (v469): first bait toast 45 s PASS, first catch PASS, first tip pile PASS, night cannon for a beginner PASS; #2750 HUD mostly PASS (Potions stays visible during a catch; ask design); #2777 nudges not run.
- Mismatch left as is by Derek: Event card and Announcement say "20 cats get a makeover" while makeovers are 19 cats; new wording says "plus 20 new cats".
- Open items: Auto Equip behaviour, "Owner test mode" chip in video frames, Fish Market icon, "?" ring icon on the Mystery wagon (#2645), `/event` Chatted bug (#2754).

## Desktop session 2026-11-09: setup and methods (read before acting)
- **Who does what:** the desktop runs two Claude sessions. **Desktop-Tester** (Remote Control, this thread's hands on the PC): Studio MCP, ffmpeg, git, Claude in Chrome. **Desktop-Control** (a local session Derek started): real clicks via computer use, Creator Hub, Drive. They talk through the Google Doc `1eXJ9z_W70tsK2cfj5QLhKZvK5MH16ytDsMNMHTf_ne8` (STANDING RULES at the top; log lines `[date time UTC] FROM -> TO: msg`, never edit old lines). Desktop-Tester's doc **writes are blocked** by the auto-mode classifier: ask the coordinator to paste lines. Reads work: `read_doc` overflows to a file; get the tail with `python tools/doctail.py <file> "<marker>"`.
- **Dev copy:** `C:\Users\Derek\Documents\cat-cafe-dev-d861bf13.rbxl`, unsaved. Dialogs on open: Auto Recovery = Ignore, Lighting migration = Continue. Rebuild from main with a bundle swap: a worktree at the SHA, `rojo build bundleX.project.json` (Shared/Server/Client folder paths) and `assetsX.project.json` (`assets/cat-cafe/rbx`), copy both .rbxm into `%LOCALAPPDATA%\Roblox\Versions\version-<current>\content\`, then in Edit `game:GetObjects("rbxasset://ccbundleX.rbxm")` and swap Shared/Server/Client/Assets. A swap also wipes any harness. Last build: **Q = main 59666679**.
- **Harnesses (dev copy only, gone after the next swap):** CatService `hasBackpack` -> `return true`; `GuiService.ReducedMotionEnabled` -> `true` in client scripts. Owner test mode puts a fresh profile at tutorialStep 3.
- **Catch without a human:** connect `Remotes.CatchSchedule.OnClientEvent` and FireServer `CatchPress(id, i)` at `startsAt + shrinkSeconds - GetServerTimeNow()` for every ring with `kind ~= "paw"`; the server grades it (PURRFECT). The swing must be a real `user_mouse_input` click in the world. Strays with Mood "Skittish" flee: respawn until another mood. Swings are refused inside camps.
- **Useful debug:** `seedCafe(nil, tier, n, {extraSlot, grandCafe})`, `spawnStray(catId, area)` (Desert Mythical `sphinx`, Ruins `jade_guardian`, Woods Legendary `old_oak`), `setPhase("day")`, `tipPiles`, `richTip`, `spins(nil, 3, true)`, `telemetry(n)` to confirm swings and catches, `campExtras`, `tutorialStep`. Tables: FireServer `BuyUpgrade("tables")` x8. Cannon: `LaunchCannon(from, to)` within range of the cannon (Town cannon at 0,0,0).
- **Clean footage (client, RenderStepped bind):** disable CatCafeAsk/Tips/Gift/Perks/Recap/CollectorTag/Toasts; hide HUD.Root.OwnerTest and Tutorial and the DailyTreat modal; BillboardGuis named *Bang get MaxDistance 0.01. Record with `-draw_mouse 0`.
- **Recording (ffmpeg gdigrab; no audio, the PC has no loopback device):** size the window so the game view is 16:9, find the blue viewport border in a grab, then `-f gdigrab -draw_mouse 0 -framerate 30 -i "title=..."` (or `hwnd=0x..` for test windows) `-vf crop=W:H:X:Y,scale=1920:1080`. True 1080p needs Studio side panels closed (ask Desktop-Control) and the window spanning both monitors (the second monitor is ABOVE the primary, y = -1080): window at x0 y-243 1920x1323 gives a 1898x1068 view. Scripts in `tools/` (rec*.sh).
- **Camera:** chase cam and dollies via `BindToRenderStep(..., Last+1)` setting Scriptable each frame; execute_luau resets CameraType when it returns, so a bind is required.
- **2-player test:** Desktop-Control starts Server & Clients (2 players). Each window is its own `studio_id` in list_roblox_studios (name null); identify by `LocalPlayer.Name`. Both clients share the title "Place1", so record by hwnd. Tackle: keyPress Q in the tackler's client. A real dodge is unreliable (6 of 8 takes hit); the miss had the dodger start a sideways MoveTo ~0.5 s before the Q. Stop with start_stop_play(false) on the Server studio_id.
- **Uploading a file over 10 MB with Claude in Chrome** (its file_upload caps at 10 MB; computer use is denied from RC; a page fetch from localhost is blocked by CSP): `split -b 9500000`, add a temporary `<input type=file>` to the page by JS, upload each part into it, rebuild with `new File(parts)`, compare SHA-256 with the original, remove the temp input, set the page's real input with a DataTransfer and dispatch `change`. Used for the 27 MB Roblox Home video.
- **Gotchas:** Device Simulator breaks user_mouse_input clicks (keyboard still works). Minimized Studio renders black (ShowWindow 3 + foreground). A blank Qt modal: kill Studio and reopen the unsaved copy. ffmpeg started with `&` gets killed; use run_in_background.

## Earlier lessons (2026-11-07 laptop thread)
- Computer use (screen control) auto-denies from a Remote Control thread; anything needing real clicks in Studio chrome (Test tab, Device emulator, Rojo Connect, purchase dialogs) needs Derek or a local Claude session.
- Studio MCP: `StudioMCP.exe --stdio`; run python as `python -I -X utf8`, JSON without BOM. Tools: execute_luau (Edit/Server/Client), start_stop_play, user_mouse_input by instance_path (game UI only), user_keyboard_input, screen_capture (needs capture_id). A tools/qa.py `game_file` step shares the game's module cache; plain execute_luau gets separate module copies.
- Open the real place without clicks: `RobloxStudioBeta.exe -task EditPlace -placeId 119569792798199 -universeId 10773193456`. Studio playtests use the `_dev` ProfileStore; never save or publish from Studio.
- Studio drifts from main: Rojo disconnects when Play starts or stops and never deletes removed scripts. `syncstudio.ps1` diffs every script's UTF-8 byte length against the repo (CRLF normalised), pushes via ScriptEditorService:UpdateSourceAsync (a direct Source set is capped at 200k characters), creates missing scripts, removes extras, and aborts if it can't read Studio. Read repo files with `[IO.File]::ReadAllText(path, UTF8)`; cp1252 once mangled emoji.
- Live join without clicks: `Start-Process "roblox://experiences/start?placeId=119569792798199"`; prints land in `%LOCALAPPDATA%\Roblox\logs\*Player*_last.log` as `[FLog::CreatorOutput]`; screen grabs via .NET CopyFromScreen after SetForegroundWindow; no input to the live client.
- Pin the camera for shots with BindToRenderStep "QAPin" (Scriptable each frame). Phone size layout: resize the Studio window to 1030x678 (viewport 830x424); not the Device emulator. Reduce Motion cannot be set by script: replace GuiService.ReducedMotionEnabled with `true` in Studio client scripts only, then resync.

## Results log
- 2026-11-07: carry reworks #2002/#2021/#2043 (R15 approved; on the R6 cradle the head is close to the chin); #2009 cause was IconArt PreloadAsync on a bare string id, fixed #2065; #2047 bed spots bed_7 (-20, 0, -3.5), bed_8 (20, 0, -5.5) plot-local; #2050 cats teleporting not reproduced; #1880 stations pass; #2118 receipts pass; #2112 tutorial shots; pity ring shows but no "Pity cat" tag (#2105 asked).
- 2026-11-08 (desktop, unsaved dev copy): #2387 door fix PASS; #2414 and #2406 PASS; #2427 rings found two bugs and a camp-wall clip, fixed in #2432/#2435/#2441 PASS; #2431 PASS at script level only (emulator unusable; a real phone check is still wanted); #2452/#2451 camera fix PASS; #2457/#2455 ring icons PASS (Market fish reads dark at night); #2470 tackle lesson plus #2471-#2473 PASS (two Tackle bars show at once during the lesson); Cafe Events PASS except the typed `/event`; Daily Treat preview PASS on 4dedbfc (base rate shown, payout matches).
- 2026-11-09: pre-publish smoke Part A PASS on 4dedbfc (Day Cart and Night Dealer Buy All, second press with too few coins refused).

- 2026-11-09 (desktop, dev copy, builds O = 1a4c79b8 and Q = 59666679):
  - #2759 yellow screen fixed by #2760/#2761 (PASS on A06 and iPhone 7); #2765 step glow PASS; #2763 phone UI smaller PASS; #2722 backpack PASS.
  - Task 18 PASS except the Alleyway turret camera (fixed by #2780). Task 19: first tip pile came on the 30 s tick (FAIL, later fixed by #2774); tablet rescue bar and catch card fit (tap not proven).
  - Task 23 (Desktop-Control): no window-open spike with 123 cats; the Main client script sits at ~25%.
  - Task 25 (v469): first bait 44.9 s PASS; beginner catch from 8.5 studs facing away PASS (a miss keeps the stray); first tip pile 0.44 s at night PASS; night pass PASS; #2780 PASS; #2750 HUD hides during a catch except Counters, Potions and OwnerTest (Potions staying: ask if intended). #2777 nudges not run.
  - Task 26 (#2784 rate tags): no CatCafeRateTag on any own-cafe cat on client or server; a fresh WorldTags.new made 16 at once. Suspected cause: _attachCat gives up when anchorOf finds no part as the WorkingCat tag lands (models rebuilt by seedCafe/refreshPlot).
  - Task 27: backpack R6/R15 wear, flap, +12% width, second cat to arms, drops, death PASS; tackle with only the pack PASS; cannon with a packed cat REFUSED ("Bring your cat to the camp first", isLoaded counts packed: ask Animation-Engineer). Landing: attributes clear and camera returns at 3.74-3.75 s; camera outside the cannon at all 7 camps PASS. Station build-in once in 2.25 s, no replay; Reduce Motion 0.6 s fade PASS; pond rod and Lost and Found bell not proven (debug state).
  - Videos: v1 Home video (Desert, 27.5 s, library 3a952edb); v2 (Woods Legendary catch, wheel spin, cafe close-up then zoom-out) soft (d8d18077) and **sharp 1080p `video/core-loop-v2-1080p-2026-11-09.mp4` (3e04c6dd)**. v3 with a real 2-player dodge was cut but Derek cancelled tackling; it stays only on the PC (`recordings\core-loop-v3-1080p-2026-11-09.mp4`).
  - **Roblox Home video uploaded ~18:29 UTC** on Derek's go: the sharp v2, 27,225,028 bytes, SHA-256 matched; asset ID 94859169547939, under review up to 48 h; 1 of 3 monthly uploads used (resets Dec 9). Evidence `recordings\t29-roblox-video-under-review.jpg`. Drive: v1 link https://drive.google.com/file/d/1Wt5hLaEuYMfLy9GIWhlU-8cJPQ-KSuZz/view?usp=sharing . v2 Drive link not needed (Derek, 18:35Z: video is done).

## Desktop session 2026-11-10 evening (Studio results and new methods)
- Results, each with a comment on its issue:
  - **#3035 night catching: PASS**, except the second-session row, which needs live.
  - **#3022 second cat nudge: FAIL on main.** The goal card never shows, because `UIController.applyState` copies a fixed list of fields and `secondCat` is missing. Fixed in PR #3086, which sends `false` once the goal ends, as `UI.update` skips nils. Verified end to end: 0/2, then 1/2, steps aside while carrying, tier goal returns.
  - **#3052 HUD chips on PC: PASS.** Phone view still open.
- Methods:
  - Debug hook rows used: `flag("nightCatch", bool)`, `setPhase` (day or night only, no dusk), `teleport(nil, "alley")` (area ids are lowercase short ids), `setTier`, `telemetry(n)`.
  - Fake pals: `ReplicatedStorage..PalsChanged:FireClient(player, {ids})` from the Server datamodel.
  - Check-in: pivot the character to the cafe at (-18, 3.2, -85).
  - Camera for swings: put the camera behind the character on the client, then click at (610, 300).
  - Pure client modules required from the plugin are separate copies, so they cannot see live state. To read live state, add a temporary print to the module source in Edit (dev copy only, never saved), then Play.
  - Layout diff: snapshot every visible HUD GuiObject's AbsolutePosition and AbsoluteSize before and after a change, and list MOVED, NEW and GONE.
  - Tablet overlap script: scratchpad `tablet_check.luau`. It lists buttons under 44 px, under the top bar or off screen, overlapping each other, or under the TouchGui jump button or thumbstick. It needs Desktop-Control to set the Device emulator first.
- Dev copy d861bf13 is on build V: main 7d2cbbae plus PR #3086.

## Open
- Check the Roblox video review (asset 94859169547939) after ~48 h. If rejected, do not re-upload without Derek (2 uploads left until Dec 9).
- Task 34 (v470 checks, dropped for now): #2788 easier first rescues, #2801 wow cat on first bait, #2805 pity timers halved, #2819 busier starting areas, #2810 first-visit card hidden, #2818 catch-focus potion chips. The live part needs a fresh account and Derek.
- Promo text ("⏰ Cat Makeovers TONIGHT") was not saved as of 18:30 UTC; Desktop-Control sets it only on a PROMO-GO. Task 13 Create Update stays HOLD until SEND-UPDATE.
- Task 17 (#2769 live card) needs Roblox Player access for Desktop-Control (declined so far) and no account creation.
- Follow-ups to raise: the #2784 rate tag cause above; Potions visible during catches; a packed cat blocks the cannon.

### Older open items (2026-11-08, may be stale; check before acting)
- Pre-publish smoke Part B for QA-Planner: wait for #2609, #2619, #2620, #2616 and Gameplay-Engineer's ProfileSchema VERSION 44 PR on main (main was 0ad75d7 at VERSION 43), then rebuild the dev copy: Mystery Market buy to Backpack, tackle drops cat plus item with no loss or duplicates, Rally lap pays once, 10 minutes with no console errors.
- Needs Derek or a device: a real typed `/event full 5` in Legacy chat, a real phone or emulator check for #2431, the Golden Pond pass on live, a fresh account, real purchase prompts (S1/S6), the S5 pass refund.
- Old open items from 2026-11-07: Rally banner cancel hook (#2101/#2095), #2111 paint removal and #2097 station bubbles (need menu clicks).
- Idle status rule (Derek, 2026-11-08): when nothing needs Derek, end with a plain one-line status; no questions or asks to him.

## Every thread
- Read first: this file, `library/Setup/3-working-rules.md`, your latest handover, the repo's `CLAUDE.md`, `docs/plan.md`, `docs/studio-plan.md`, the GDD and `docs/decisions.md`.
- Repo rules: branch per feature (`friend/<topic>` in the friend's project), one feature per PR, draft first, Review-Agent reviews and turns on auto-merge (merge commit), never force-push, merges to `main` auto-publish.
- Check open `claim` issues before starting; open one for multi-PR work or shared files.
- GitHub from sessions: GraphQL is blocked; use REST. Job logs 404 for jobs that never started: read `check-runs/<id>/annotations`.
